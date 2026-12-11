"""Owsley County farm population, farms and tobacco farms, 1930-1950, from the NHGIS extract (99ej).

Writes analysis/spotlight/farms_owsley_1930_1950.csv.
Population totals for the shares come from the Census county counts (data/raw/county_pop/cencounts.csv).
"""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
X = ROOT / "data/raw/nhgis/extract_owsley/nhgis0033_csv"


def owsley(fname, cols):
    d = pd.read_csv(X / fname, encoding="latin-1", skiprows=[1], low_memory=False)
    o = d[(d.STATE == "Kentucky") & (d.COUNTY == "Owsley")]
    assert len(o) == 1
    return {c: int(o[c].iloc[0]) for c in cols}


p30 = owsley("nhgis0033_ds55_1930_county.csv", ["BFY001", "BFY002"])
a30 = owsley("nhgis0033_ds212_1930_county.csv", ["AB95001", "ACBC006", "ACBC007"])
p40 = owsley("nhgis0033_ds78_1940_county.csv", ["BWX002", "BY1001"])
f50 = owsley("nhgis0033_ds84_1950_county.csv", ["B3H001"])

cc = pd.read_csv(ROOT / "data/raw/county_pop/cencounts.csv", header=None, dtype=str)
row = cc[cc[10] == "21189"].iloc[0]
pop = {1930: int(row[3]), 1940: int(row[4])}

rows = [
    ("1930", "people", pop[1930]),
    ("1930", "people living on farms", p30["BFY001"]),
    ("1930", "share living on farms (%)", round(100 * p30["BFY001"] / pop[1930], 1)),
    ("1930", "rural people not on farms", p30["BFY002"]),
    ("1940", "people", pop[1940]),
    ("1940", "people living on farms (rural farm)", p40["BWX002"]),
    ("1940", "share living on farms (%)", round(100 * p40["BWX002"] / pop[1940], 1)),
    ("1930", "farms", a30["AB95001"]),
    ("1929", "farms growing tobacco", a30["ACBC006"]),
    ("1929", "share of farms growing tobacco (%)", round(100 * a30["ACBC006"] / a30["AB95001"], 1)),
    ("1929", "farms growing potatoes", a30["ACBC007"]),
    ("1940", "farms", p40["BY1001"]),
    ("1950", "farms", f50["B3H001"]),
]
out = pd.DataFrame(rows, columns=["year", "measure", "value"])
out.to_csv(ROOT / "analysis/spotlight/farms_owsley_1930_1950.csv", index=False)
print(out.to_string(index=False))
