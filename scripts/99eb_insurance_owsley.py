"""Owsley County coverage and work, ages 19 to 64 and 25 to 54 (2026-12-06, story-first analysis A2 for R004).

ACS 2020-2024 5-year, same cells and method as scripts/99aj_insurance_five_cities.py:
  Medicaid or other means-tested public coverage, 19-64: C27007 cells 007 + 017 over 006 + 016.
  No health insurance, 19-64: B27010 cells 033 + 050 over 018 + 034.
  Share of people 25 to 54 with a job (civilian employed plus armed forces): B23001, as in scripts/99e_labor_spotlight.py.
Owsley's two tracts (21189930100, 21189930200) are the whole county, so the county row is used.
Margins of error: root sum of squares and the Census proportion formula.
Output: analysis/spotlight/insurance_owsley.csv
"""
import sys
from pathlib import Path
import numpy as np, pandas as pd, requests
sys.path.insert(0, str(Path.home() / ".claude/d4tp-process"))
from d4tp_env import read_env_file
ROOT = Path(__file__).resolve().parents[1]
KEY = read_env_file(Path.home() / ".claude/d4tp-process/.env")["CENSUS_API_KEY"]
M = {"medicaid_19_64_pct": (["C27007_007", "C27007_017"], ["C27007_006", "C27007_016"]),
     "uninsured_19_64_pct": (["B27010_033", "B27010_050"], ["B27010_018", "B27010_034"])}
PR = [24, 31, 38, 45, 110, 117, 124, 131]
b = lambda i: f"B23001_{i:03d}"
prime_tot = [b(x) for x in PR]; prime_emp = [b(x + k) for x in PR for k in (2, 4)]
M["employed_25_54_pct"] = (prime_emp, prime_tot)
# Ages 20 to 64, the closest B23001 age bands to the 19-64 work rule (16-19 is one band) (added 2026-12-11)
WA = [10, 17, 24, 31, 38, 45, 52, 59, 66, 96, 103, 110, 117, 124, 131, 138, 145, 152]
M["employed_20_64_pct"] = ([b(x + k) for x in WA for k in (2, 4)], [b(x) for x in WA])
cells = sorted({x for n, d in M.values() for x in n + d})


def get(geo, within=None):
    out = []
    for i in range(0, len(cells), 24):
        part = cells[i:i + 24]
        p = {"get": ",".join(x + s for x in part for s in "EM"), "for": geo, "key": KEY}
        if within: p["in"] = within
        r = requests.get("https://api.census.gov/data/2024/acs/acs5", params=p, timeout=120); r.raise_for_status(); j = r.json()
        d = pd.DataFrame(j[1:], columns=j[0])
        out.append(d[[x + s for x in part for s in "EM"]])
    d = pd.concat(out, axis=1)
    return d.apply(pd.to_numeric).clip(lower=0)


def rate(d, num, den):
    n = d[[x + "E" for x in num]].sum().sum(); dd = d[[x + "E" for x in den]].sum().sum()
    mn = np.sqrt((d[[x + "M" for x in num]] ** 2).sum().sum()); md = np.sqrt((d[[x + "M" for x in den]] ** 2).sum().sum())
    p = n / dd; inner = mn ** 2 - p ** 2 * md ** 2
    moe = np.sqrt(inner if inner >= 0 else mn ** 2 + p ** 2 * md ** 2) / dd
    return round(n), round(dd), round(100 * p, 3), round(100 * moe, 2)


rows = []
for area, geo, within in (("Owsley County", "county:189", "state:21"), ("Kentucky", "state:21", None), ("United States", "us:1", None)):
    d = get(geo, within)
    for m, (num, den) in M.items():
        n, dd, p, moe = rate(d, num, den)
        rows.append(dict(area=area, measure=m, num=n, den=dd, pct=p, moe_pts=moe))
out = pd.DataFrame(rows); out.to_csv(ROOT / "analysis/spotlight/insurance_owsley.csv", index=False)
print(out.to_string(index=False))
