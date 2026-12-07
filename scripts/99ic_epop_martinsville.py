"""Share of adults working, and share in the labor force, for the 8 tracts (T05), Martinsville city, Henry County,
Virginia and the U.S.: ACS 5-year 2008-2012 vs. 2020-2024, table B23025 (employment status, population 16 and over).

  employment-to-population = civilian employed (B23025_004) / population 16+ (B23025_001)
  labor force participation = labor force (B23025_002) / population 16+
  unemployment rate         = unemployed (B23025_005) / civilian labor force (B23025_003)
The 8 tracts have the same codes in 2010 and 2020 (checked below: every code is present in both years).
Tract counts are summed; margins of error by root sum of squares, then the Census proportion formula.
Output: analysis/spotlight/epop_martinsville.csv
"""
import sys
from pathlib import Path
import numpy as np, pandas as pd, requests
sys.path.insert(0, str(Path.home() / ".claude/d4tp-process"))
from d4tp_env import read_env_file
ROOT = Path(__file__).resolve().parents[1]
KEY = read_env_file(Path.home() / ".claude/d4tp-process/.env")["CENSUS_API_KEY"]
T = pd.read_csv(ROOT / "analysis/spotlight/final_sets.csv", dtype={"tracts": str}).set_index("cand_id").loc["T05"].tracts.split(";")
CELLS = ["B23025_001", "B23025_002", "B23025_003", "B23025_004", "B23025_005"]
GET = ",".join(c + s for c in CELLS for s in "EM")


def get(year, geo, within=None):
    p = {"get": GET, "for": geo, "key": KEY}
    if within: p["in"] = within
    r = requests.get(f"https://api.census.gov/data/{year}/acs/acs5", params=p, timeout=120); r.raise_for_status(); j = r.json()
    d = pd.DataFrame(j[1:], columns=j[0])
    for c in CELLS:
        for s in "EM": d[c + s] = pd.to_numeric(d[c + s]).clip(lower=0)
    return d


def ratio(d, num, den):
    n, dd = d[num + "E"].sum(), d[den + "E"].sum()
    mn, md = np.sqrt((d[num + "M"] ** 2).sum()), np.sqrt((d[den + "M"] ** 2).sum())
    p = n / dd; inside = mn ** 2 - p ** 2 * md ** 2
    moe = np.sqrt(inside if inside > 0 else mn ** 2 + p ** 2 * md ** 2) / dd
    return round(100 * p, 2), round(100 * moe, 2)


rows = []
for year in (2012, 2024):
    tr = pd.concat([get(year, "tract:*", f"state:51 county:{c}") for c in ("089", "690")])
    tr["g"] = tr.state + tr.county + tr.tract
    missing = sorted(set(T) - set(tr.g)); assert not missing, (year, missing)
    areas = [("The 8 tracts", tr[tr.g.isin(T)]), ("Martinsville city", get(year, "county:690", "state:51")),
             ("Henry County", get(year, "county:089", "state:51")), ("Virginia", get(year, "state:51")), ("United States", get(year, "us:1"))]
    for name, d in areas:
        e, em = ratio(d, "B23025_004", "B23025_001"); l, lm = ratio(d, "B23025_002", "B23025_001"); u, um = ratio(d, "B23025_005", "B23025_003")
        rows.append(dict(period=f"{year - 4}-{year}", area=name, pop16=int(d.B23025_001E.sum()), employed=int(d.B23025_004E.sum()),
                         labor_force=int(d.B23025_002E.sum()), epop=e, epop_moe=em, lfpr=l, lfpr_moe=lm, unemp=u, unemp_moe=um))
o = pd.DataFrame(rows); o.to_csv(ROOT / "analysis/spotlight/epop_martinsville.csv", index=False)
pd.set_option("display.width", 200); print(o.to_string(index=False))
