"""Farm tenure by race of operator, 1900-1935, for Phillips County, AR (Helena and Elaine, R030), its Delta neighbors
and Arkansas; plus nonwhite farm operators 1940 and 1950, and Phillips County population by race, 1900-2020.

The question: did Black farm families own a smaller share of their farms in Phillips County than in neighboring Delta
counties, and did that share change after the 1919 Elaine massacre?

Census of Agriculture county tables via NHGIS:
  1900  ds31  AZO007-012 (colored owner, part owner, owner and tenant, manager, cash tenant, share tenant)
  1910  ds36  A1S003 (Negro/nonwhite farmers), A1T003 (owners), A1V003 (tenants)
  1920  ds210 AB3R004 (Negro/nonwhite farmers), AB38003 (owners), AB38006 (tenants)
  1925  ds211 AB7N010-017 (colored operators, full owners, part owners, managers, all tenants, cash, croppers, other)
  1930  ds212 AB96010-017 (same layout)
  1935  ds213 ACIJ006-010 (colored full owners, part owners, managers, croppers, other tenants)
  1940  ds78  BY2002 (nonwhite operators); 1950 ds84 B32002 (nonwhite operators)
"Owners" = full owners plus part owners (1900 also "owner and tenant"). Managers are counted in operators, not owners.
The census term is "colored" (1900, 1925-1935), "Negro/non-white" (1910, 1920) or "non-white" (1940, 1950); in these
counties nearly all were Black, but the counts are not Black alone.
Population by race: decennial county tables 1900-1960 (NHGIS) and time series B18 1970-2020, as in
scripts/99bb_land_jobs_race_clarksdale.py.
Inputs: data/raw/nhgis/extract_clarksdale (all U.S. counties) and data/raw/nhgis/extract_helena (scripts/99ga).
Output: analysis/spotlight/farms_tenure_helena.csv, race_county_helena.csv
"""
import sys
from pathlib import Path
import pandas as pd
sys.path.insert(0, str(Path(__file__).parent))
from common import ROOT, RAW

A = ROOT / "analysis/spotlight"
N1 = RAW / "nhgis/extract_clarksdale"; N2 = RAW / "nhgis/extract_helena"
AREAS = {"Phillips County, AR": ["05107"],
         "Arkansas Delta neighbors": ["05077", "05095", "05123", "05035", "05041", "05017"],  # Lee, Monroe, St. Francis, Crittenden, Desha, Chicot
         "Coahoma and Tunica, MS": ["28027", "28143"],
         "Arkansas": "05"}
_cache = {}


def table(tag):
    if tag not in _cache:
        f = [p for d in (N1, N2) for p in d.rglob("*.csv") if tag in p.name and "codebook" not in p.name][0]
        d = pd.read_csv(f, encoding="latin1", skiprows=[1], dtype=str)
        d["fips"] = d.GISJOIN.str[1:3] + d.GISJOIN.str[4:7]
        _cache[tag] = d.set_index("fips")
    return _cache[tag]


def val(tag, cols, fips):
    d = table(tag)
    d = d[d.index.str[:2] == fips] if isinstance(fips, str) else d.loc[[f for f in fips if f in d.index]]
    return float(sum(pd.to_numeric(d[c], errors="coerce").fillna(0).sum() for c in cols))


SPEC = {  # year: (tag, operators, owners, tenants, croppers)
    1900: ("ds31_1900", [f"AZO{i:03d}" for i in range(7, 13)], ["AZO007", "AZO008", "AZO009"], ["AZO011", "AZO012"], None),
    1910: ("ds36_1910", ["A1S003"], ["A1T003"], ["A1V003"], None),
    1920: ("ds210_1920", ["AB3R004"], ["AB38003"], ["AB38006"], None),
    1925: ("ds211_1925", ["AB7N010"], ["AB7N011", "AB7N012"], ["AB7N014"], ["AB7N016"]),
    1930: ("ds212_1930", ["AB96010"], ["AB96011", "AB96012"], ["AB96014"], ["AB96016"]),
    1935: ("ds213_1935", [f"ACIJ{i:03d}" for i in range(6, 11)], ["ACIJ006", "ACIJ007"], ["ACIJ009", "ACIJ010"], ["ACIJ009"]),
    1940: ("ds78_1940", ["BY2002"], None, None, None),
    1950: ("ds84_1950", ["B32002"], None, None, None),
}
WHITE = {1900: ("ds31_1900", [f"AZO{i:03d}" for i in range(1, 7)], ["AZO001", "AZO002", "AZO003"]),
         1910: ("ds36_1910", ["A1S001", "A1S002"], ["A1T001", "A1T002"]),
         1920: ("ds210_1920", ["AB3R001"], ["AB38001", "AB38002"]),
         1925: ("ds211_1925", ["AB7N002"], ["AB7N003", "AB7N004"]),
         1930: ("ds212_1930", ["AB96002"], ["AB96003", "AB96004"]),
         1935: ("ds213_1935", [f"ACIJ{i:03d}" for i in range(1, 6)], ["ACIJ001", "ACIJ002"])}
rows = []
for area, fips in AREAS.items():
    for y, (tag, op, own, ten, crop) in SPEC.items():
        r = dict(area=area, year=y, nonwhite_operators=val(tag, op, fips))
        if own: r.update(nonwhite_owners=val(tag, own, fips), nonwhite_tenants=val(tag, ten, fips))
        if crop: r["nonwhite_croppers"] = val(tag, crop, fips)
        if y in WHITE:
            t2, wop, wown = WHITE[y]; r.update(white_operators=val(t2, wop, fips), white_owners=val(t2, wown, fips))
        rows.append(r)
F = pd.DataFrame(rows)
F["nonwhite_owner_pct"] = 100 * F.nonwhite_owners / F.nonwhite_operators
F["white_owner_pct"] = 100 * F.white_owners / F.white_operators
F["nonwhite_share_of_operators"] = 100 * F.nonwhite_operators / (F.nonwhite_operators + F.white_operators)
F.to_csv(A / "farms_tenure_helena.csv", index=False)

# Phillips County population by race (Black and white), 1900-2020
G = "05107"
def nh(tag, col): return val(tag, [col], [G])
R = {
    1900: (nh("ds31_1900", "AYM001"), nh("ds31_1900", "AZ3003") + nh("ds31_1900", "AZ3004")),
    1910: (None, nh("ds37_1910", "A30003") + nh("ds37_1910", "A30004")),
    1920: (nh("ds43_1920", "A7L001"), nh("ds43_1920", "A8L005") + nh("ds43_1920", "A8L006")),
    1930: (nh("ds54_1930", "BDP001"), nh("ds54_1930", "BEP005") + nh("ds54_1930", "BEP006")),
    1940: (nh("ds78_1940", "BV7001"), nh("ds78_1940", "BYA003")),
    1950: (None, nh("ds84_1950", "B3P003") + nh("ds84_1950", "B3P007")),
    1960: (nh("ds91_1960", "B5O001"), nh("ds91_1960", "B5S002") + nh("ds91_1960", "B5S009")),
}
ts = table("ts_nominal_county").loc[G]
for y in (1970, 1980, 1990, 2000, 2010, 2020): R[y] = (float(ts[f"A00AA{y}"]), float(ts[f"B18AB{y}"]))
for y in R:
    if R[y][0] is None: R[y] = (float(ts[f"A00AA{y}"]), R[y][1])
RC = pd.DataFrame([dict(year=y, total=t, black=b) for y, (t, b) in sorted(R.items())]).set_index("year")
RC["black_pct"] = 100 * RC.black / RC.total; RC["not_black"] = RC.total - RC.black
RC.to_csv(A / "race_county_helena.csv")

pd.set_option("display.width", 220)
print(F.pivot(index="year", columns="area", values="nonwhite_owner_pct").round(1).to_string())
print(F[F.area == "Phillips County, AR"].round(1).to_string(index=False))
print(RC.round(1).to_string())
