"""Who pays for care on Pine Ridge (2026-12-06).

1. ACS 2020-2024 5-year, five Pine Ridge tracts (final_sets.csv, R046), Oglala Lakota County, South Dakota and the U.S.:
   - no coverage, ages 19-64: B27010 033 + 050 over 018 + 034
   - Medicaid or other means-tested public coverage (alone or with other coverage), ages 19-64: C27007 007 + 017 over 006 + 016
   - no coverage, under 19: B27010 017 over 002
   Same cells and method as scripts/99aj_insurance_five_cities.py; tract counts summed, margins of error by root sum of
   squares and the Census proportion formula. The ACS counts a person whose only coverage is the Indian Health Service as
   uninsured (Census Bureau, Health Insurance Glossary), so "no coverage" here includes people who use IHS.
   These survey years run 2020-2024; South Dakota's Medicaid expansion began July 1, 2023, so most of the survey predates it.
2. South Dakota Department of Social Services, Medicaid Report, SFY 2024 and SFY 2025, Appendix A (average monthly people
   enrolled in medical services by county, over the Census county population estimate). Copies in data/raw/pineridge/.
   SFY 2024 = July 2023-June 2024, the first year of expansion.
Output: analysis/spotlight/coverage_pineridge.csv
"""
import re, sys
from pathlib import Path
import numpy as np, pandas as pd, requests
sys.path.insert(0, str(Path.home() / ".claude/d4tp-process"))
from d4tp_env import read_env_file
ROOT = Path(__file__).resolve().parents[1]; RAW = ROOT / "data/raw/pineridge"
KEY = read_env_file(Path.home() / ".claude/d4tp-process/.env")["CENSUS_API_KEY"]
T = pd.read_csv(ROOT / "analysis/spotlight/final_sets.csv", dtype={"tracts": str}).set_index("cand_id").loc["R046"].tracts.split(";")
M = {"uninsured_19_64_pct": (["B27010_033", "B27010_050"], ["B27010_018", "B27010_034"]),
     "medicaid_19_64_pct": (["C27007_007", "C27007_017"], ["C27007_006", "C27007_016"]),
     "uninsured_under19_pct": (["B27010_017"], ["B27010_002"])}
cells = sorted({x for n, d in M.values() for x in n + d})


def get(geo, within=None):
    p = {"get": ",".join(x + s for x in cells for s in "EM"), "for": geo, "key": KEY}
    if within: p["in"] = within
    r = requests.get("https://api.census.gov/data/2024/acs/acs5", params=p, timeout=120); r.raise_for_status(); j = r.json()
    d = pd.DataFrame(j[1:], columns=j[0])
    for x in cells:
        for s in "EM": d[x + s] = pd.to_numeric(d[x + s]).clip(lower=0)
    return d


def rate(d, num, den):
    n = d[[x + "E" for x in num]].sum().sum(); dd = d[[x + "E" for x in den]].sum().sum()
    mn = np.sqrt((d[[x + "M" for x in num]] ** 2).sum().sum()); md = np.sqrt((d[[x + "M" for x in den]] ** 2).sum().sum())
    p = n / dd; inner = mn ** 2 - p ** 2 * md ** 2
    moe = np.sqrt(inner if inner >= 0 else mn ** 2 + p ** 2 * md ** 2) / dd
    return round(n), round(dd), round(100 * p, 3), round(100 * moe, 2)


tr = pd.concat([get("tract:*", f"state:46 county:{c}") for c in sorted({t[2:5] for t in T})])
tr = tr[(tr.state + tr.county + tr.tract).isin(T)]; assert len(tr) == len(T)
areas = [("Pine Ridge (five tracts)", tr), ("Oglala Lakota County", get("county:102", "state:46")),
         ("South Dakota", get("state:46")), ("United States", get("us:1"))]
rows = []
for name, d in areas:
    for m, (num, den) in M.items():
        n, dd, p, moe = rate(d, num, den)
        rows.append(dict(source="ACS 2020-2024", area=name, measure=m, num=n, den=dd, pct=p, moe_pts=moe))

# 2. state enrollment records
for yr in (2024, 2025):
    t = (RAW / f"sd_{yr}_medicaid_report.txt").read_text()
    for cty in ("Oglala Lakota", "Bennett", "Jackson"):
        m = re.search(rf"{cty}\s+([\d,]+)\s+([\d,]+)\s+([\d.]+)%", t)
        n, dd, p = int(m[1].replace(",", "")), int(m[2].replace(",", "")), float(m[3])
        rows.append(dict(source=f"SD DSS Medicaid Report SFY {yr}", area=f"{cty} County", measure="medicaid_enrolled_all_ages_pct",
                         num=n, den=dd, pct=p, moe_pts=np.nan))
    s = re.search(r"entire state of South Dakota, (\d+)% of the\s+population", t)
    rows.append(dict(source=f"SD DSS Medicaid Report SFY {yr}", area="South Dakota", measure="medicaid_enrolled_all_ages_pct",
                     num=np.nan, den=np.nan, pct=float(s[1]), moe_pts=np.nan))
out = pd.DataFrame(rows); out.to_csv(ROOT / "analysis/spotlight/coverage_pineridge.csv", index=False)
print(out.to_string(index=False))
