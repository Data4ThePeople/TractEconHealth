"""McDowell County (R007): vacancy by census count vs survey, and who pays for care (2026-12-06, story-first).

Vacancy
- Census counts: 2020 redistricting file (PL 94-171) table H1 (H1_001N occupancy universe, H1_003N vacant), pulled
  for the five 2020 tracts. 1990, 2000 and 2010 census counts fitted to today's tracts are read from
  analysis/spotlight/history_final.csv (NHGIS standardized), as in the series.
- Survey: ACS 5-year B25002 (001 total, 003 vacant), 2008-2012 (from history_final.csv) and 2020-2024 (pulled), and
  B25004 (vacancy status; 008 = "other vacant") for 2020-2024.
  The key measures panel at the top of every spotlight uses ACS 2020-2024 B25002 (scripts/78_key_measures.py, line 67).

Care and income support (ACS 2020-2024 5-year), five tracts summed, McDowell County, West Virginia, U.S.
- Medicaid or other means-tested public coverage, all ages: C27007 cells 004+007+010+014+017+020 over 001.
- Same, ages 19-64: C27007 (007+017)/(006+016). No health insurance, ages 19-64: B27010 (033+050)/(018+034).
- Households with SSI: B19056_002/001. Households with Social Security: B19055_002/001.
Margins of error by root sum of squares and the Census proportion formula (as in scripts/99aj_insurance_five_cities.py).
Outputs: analysis/spotlight/vacancy_mcdowell.csv, analysis/spotlight/care_mcdowell.csv
"""
import sys
from pathlib import Path
import numpy as np, pandas as pd, requests
sys.path.insert(0, str(Path.home() / ".claude/d4tp-process"))
from d4tp_env import read_env_file
ROOT = Path(__file__).resolve().parents[1]
KEY = read_env_file(Path.home() / ".claude/d4tp-process/.env")["CENSUS_API_KEY"]
A = ROOT / "analysis/spotlight"
T = pd.read_csv(A / "final_sets.csv", dtype={"tracts": str}).set_index("cand_id").loc["R007"].tracts.split(";")


def api(url, cells, geo, within=None, moe=True):
    get = ",".join(x + s for x in cells for s in (("E", "M") if moe else ("",)))
    p = {"get": get, "for": geo, "key": KEY}
    if within: p["in"] = within
    r = requests.get(url, params=p, timeout=120); r.raise_for_status(); j = r.json()
    d = pd.DataFrame(j[1:], columns=j[0])
    for c in d.columns:
        if c[:1] in "BCH" and c[1:2].isdigit(): d[c] = pd.to_numeric(d[c]).clip(lower=0)
    return d


def five(d):
    d = d[(d.state + d.county + d.tract).isin(T)]; assert len(d) == 5, len(d); return d


# --- vacancy
pl = five(api("https://api.census.gov/data/2020/dec/pl", ["H1_001N", "H1_003N"], "tract:*", "state:54 county:047", moe=False))
acs_url = "https://api.census.gov/data/2024/acs/acs5"
vac = five(api(acs_url, ["B25002_001", "B25002_003", "B25004_001", "B25004_008"], "tract:*", "state:54 county:047"))
H = pd.read_csv(A / "history_final.csv")
H = H[(H.cand_id == "R007") & (H.measure == "vacancy_rate")].set_index("year").value
V = pd.DataFrame([
    dict(period="1990", source="census count", vacant_pct=float(H["1990"])),
    dict(period="2000", source="census count", vacant_pct=float(H["2000"])),
    dict(period="2010", source="census count", vacant_pct=float(H["2010"])),
    dict(period="2020", source="census count (PL H1, pulled)", vacant_pct=100 * pl.H1_003N.sum() / pl.H1_001N.sum(),
         units=pl.H1_001N.sum(), vacant=pl.H1_003N.sum()),
    dict(period="2008-2012", source="ACS survey", vacant_pct=float(H["2008-2012"])),
    dict(period="2020-2024", source="ACS survey (B25002, pulled)", vacant_pct=100 * vac.B25002_003E.sum() / vac.B25002_001E.sum(),
         units=vac.B25002_001E.sum(), vacant=vac.B25002_003E.sum()),
    dict(period="2020-2024", source="ACS survey: other vacant share of vacant (B25004_008)",
         vacant_pct=100 * vac.B25004_008E.sum() / vac.B25004_001E.sum()),
])
V.to_csv(A / "vacancy_mcdowell.csv", index=False)

# --- care
M = {"medicaid_all_ages_pct": (["C27007_004", "C27007_007", "C27007_010", "C27007_014", "C27007_017", "C27007_020"], ["C27007_001"]),
     "medicaid_19_64_pct": (["C27007_007", "C27007_017"], ["C27007_006", "C27007_016"]),
     "uninsured_19_64_pct": (["B27010_033", "B27010_050"], ["B27010_018", "B27010_034"]),
     "households_ssi_pct": (["B19056_002"], ["B19056_001"]),
     "households_social_security_pct": (["B19055_002"], ["B19055_001"])}
cells = sorted({x for n, d in M.values() for x in n + d})


def rate(d, num, den):
    n = d[[x + "E" for x in num]].sum().sum(); dd = d[[x + "E" for x in den]].sum().sum()
    mn = np.sqrt((d[[x + "M" for x in num]] ** 2).sum().sum()); md = np.sqrt((d[[x + "M" for x in den]] ** 2).sum().sum())
    p = n / dd; inner = mn ** 2 - p ** 2 * md ** 2
    moe = np.sqrt(inner if inner >= 0 else mn ** 2 + p ** 2 * md ** 2) / dd
    return round(n), round(dd), round(100 * p, 3), round(100 * moe, 2)


areas = [("Five tracts", five(api(acs_url, cells, "tract:*", "state:54 county:047"))),
         ("McDowell County", api(acs_url, cells, "county:047", "state:54")),
         ("West Virginia", api(acs_url, cells, "state:54")),
         ("United States", api(acs_url, cells, "us:1"))]
rows = []
for name, d in areas:
    for m, (num, den) in M.items():
        n, dd, p, moe = rate(d, num, den)
        rows.append(dict(area=name, measure=m, num=n, den=dd, pct=p, moe_pts=moe))
Cr = pd.DataFrame(rows); Cr.to_csv(A / "care_mcdowell.csv", index=False)

if __name__ == "__main__":
    print(V.round(2).to_string(index=False))
    print(Cr.pivot_table(index="measure", columns="area", values="pct").round(1).to_string())
    print(Cr[Cr.area == "Five tracts"][["measure", "pct", "moe_pts"]].to_string(index=False))
