"""Butte spotlight (M002), data for analyses 2-4 and 6-8 (Eric accepted all 8, 2026-12-10).

Outputs in analysis/spotlight/butte/:
  population.csv   Silver Bow County, 1900-2020: NBER copy of Census county counts (1900-1990), Census 2000-2020.
  mining_jobs.csv  BEA CAEMP25S (SIC, 1969-2000) and CAEMP25N (NAICS, 2001-2022), jobs located in Silver Bow County:
                   mining (line 200), total (line 10). (D) = suppressed by BEA, left blank.
  poverty.csv      Share of people below the poverty line: old tract 1 (2020 tracts 1.01 + 1.02, history_final.csv),
                   Silver Bow County and the U.S. 1990 and 2000 county and U.S. values sum every nominal tract in the
                   NHGIS time-series file (CL6AA below poverty / AX6AA poverty universe), the same fields 74_history.py
                   uses for the tract. 2008-2012 and 2020-2024: ACS 5-year B17001 via the Census API.
  health.csv       CDC PLACES 2025 tract estimates for tracts 1.01 and 1.02, and a matched comparison: U.S. tracts
                   whose adult smoking rate is within 2 points of tract 1.02 and whose share of people at or above
                   200% of poverty is within 5 points (medians). PLACES is a model; it uses smoking, age, sex and
                   race inputs, so this asks whether 1.02 stands out from tracts like it, not why.
  deaths.csv       Age-adjusted death rate 2020-2024 for Silver Bow County, Montana's counties and the U.S. county
                   median (analysis/spotlight/pr/aadr_county_2020_2024.csv, 99prc_pr_health.py), and USALEEP 2010-2015
                   life expectancy for the county's 2010 tracts.
  medicaid.csv     ACS 2020-2024 C27007, all ages, with Medicaid or other means-tested coverage: tracts 1.01, 1.02,
                   the pair, Silver Bow County, Montana, U.S.
"""
import os, sys
from pathlib import Path
import numpy as np, pandas as pd, requests, zipfile
sys.path.insert(0, str(Path(__file__).parent)); sys.path.insert(0, os.path.expanduser("~/.claude/d4tp-process"))
from common import RAW, PROC, ROOT
from d4tp_env import get_key, load_env
load_env(); KEY = get_key("CENSUS_API_KEY")
A = ROOT / "analysis/spotlight"; OUT = A / "butte"; OUT.mkdir(exist_ok=True)
TR = ["30093000101", "30093000102"]

def api(year, ds, get, geo_for, geo_in=None):
    p = {"get": get, "for": geo_for, "key": KEY}
    if geo_in: p["in"] = geo_in
    r = requests.get(f"https://api.census.gov/data/{year}/{ds}", params=p, timeout=120); r.raise_for_status()
    j = r.json(); d = pd.DataFrame(j[1:], columns=j[0])
    for c in get.split(","):
        if c != "NAME": d[c] = pd.to_numeric(d[c], errors="coerce")
    return d

# ---------- population ----------
cc = pd.read_csv(RAW / "county_pop/cencounts.csv", dtype={"fips": str}).set_index("fips").loc["30093"]
pop = {int(k[3:]): int(cc[k]) for k in cc.index if k.startswith("pop")}
c2 = pd.read_csv(RAW / "county_pop/county_pop_2000_2020.csv", dtype={"fips": str})
pop.update({int(r.year): int(r["pop"]) for _, r in c2[c2.fips == "30093"].iterrows()})
P = pd.Series(pop).sort_index(); P.index.name = "year"; P.rename("pop").to_csv(OUT / "population.csv")
print("population", P.to_dict())

# ---------- mining jobs ----------
rows = []
for z, rng in (("CAEMP25S", "1969_2000"), ("CAEMP25N", "2001_2022")):
    d = pd.read_csv(zipfile.ZipFile(RAW / f"bea/{z}.zip").open(f"{z}_MT_{rng}.csv"), encoding="latin-1", dtype=str)
    d = d[d.GeoFIPS.str.replace('"', "").str.strip() == "30093"]
    for ln, nm in (("10", "total"), ("200", "mining")):
        r = d[d.LineCode.str.strip() == ln].iloc[0]
        for y in [c for c in d.columns if c.strip().isdigit()]:
            rows.append({"year": int(y), "series": nm, "system": z[-1] == "S" and "SIC" or "NAICS",
                         "jobs": pd.to_numeric(r[y], errors="coerce")})
M = pd.DataFrame(rows).pivot_table(index=["year", "system"], columns="series", values="jobs").reset_index()
M.to_csv(OUT / "mining_jobs.csv", index=False)
print("mining peak", M.loc[M.mining.idxmax(), ["year", "mining"]].to_dict(), "1984", M[M.year == 1984].mining.iloc[0], "2022", M[M.year == 2022].mining.iloc[0])

# ---------- poverty ----------
H = pd.read_csv(A / "history_final.csv", dtype={"year": str})
h = H[(H.cand_id == "M002") & (H.measure == "poverty_rate") & (H.fit.isna() | (H.fit >= 0.8))].set_index("year").value
nt = pd.read_csv(RAW / "nhgis/extract/nhgis0010_csv/nhgis0010_ts_nominal_tract.csv", encoding="latin-1", low_memory=False,
                 usecols=lambda c: c in ("GJOIN1990", "GJOIN2000", "STATEFP", "COUNTYFP", "STATE", "COUNTY") or c[:5] in ("CL6AA", "AX6AA"))
pv = []
for y in ("1990", "2000"):
    gj = nt[f"GJOIN{y}"].fillna("")
    cty = nt[gj.str.startswith("G3000930")]
    us = nt[gj != ""]
    for nm, d in (("Silver Bow County", cty), ("United States", us)):
        pv.append({"year": y, "area": nm, "value": 100 * pd.to_numeric(d[f"CL6AA{y}"], errors="coerce").sum() / pd.to_numeric(d[f"AX6AA{y}"], errors="coerce").sum()})
for y, lab in ((2012, "2008-2012"), (2024, "2020-2024")):
    for nm, gf, gi in (("Silver Bow County", "county:093", "state:30"), ("United States", "us:1", None)):
        d = api(y, "acs/acs5", "B17001_001E,B17001_002E", gf, gi)
        pv.append({"year": lab, "area": nm, "value": 100 * d.B17001_002E.sum() / d.B17001_001E.sum()})
    if y == 2024:
        d = api(y, "acs/acs5", "B17001_001E,B17001_002E", "tract:000102", "state:30 county:093")
        pv.append({"year": lab, "area": "Tract 1.02", "value": 100 * d.B17001_002E.sum() / d.B17001_001E.sum()})
pv += [{"year": y, "area": "Uptown and South Central Butte", "value": v} for y, v in h.items()]
PV = pd.DataFrame(pv); PV.to_csv(OUT / "poverty.csv", index=False); print(PV.pivot(index="year", columns="area", values="value").round(1))

# ---------- health, matched ----------
t = pd.read_parquet(PROC / "tracts.parquet")
HM = ["copd", "diabetes", "fair_poor_health", "smoking", "high_bp", "mental_distress", "obesity"]
x = t.loc["30093000102"]
m = t[(t.smoking - x.smoking).abs().le(2) & (t.pct_above_200fpl - x.pct_above_200fpl).abs().le(5) & (t.index != "30093000102")]
hr = []
for g in TR: hr += [{"area": f"Tract {g[-4:-2].lstrip('0')}.{g[-2:]}", "measure": k, "value": t.loc[g, k]} for k in HM]
hr += [{"area": f"Matched U.S. tracts (n={len(m)})", "measure": k, "value": m[k].median()} for k in HM]
hr += [{"area": "Matched tracts, share with a higher value than 1.02", "measure": k, "value": 100 * (m[k] > x[k]).mean()} for k in HM]
hr += [{"area": "U.S. tract median", "measure": k, "value": t[k].median()} for k in HM]
HH = pd.DataFrame(hr); HH.to_csv(OUT / "health.csv", index=False)
print(HH.pivot(index="measure", columns="area", values="value").round(1).to_string())

# ---------- deaths ----------
r = pd.read_csv(A / "pr/aadr_county_2020_2024.csv", dtype={"fips": str}).set_index("fips")
us = r[~r.index.str.startswith("72")]; mt = r[r.index.str.startswith("30")]
le = pd.read_csv(RAW / "usaleep/US_A.CSV", dtype={"Tract ID": str})
le["g"] = le["Tract ID"].str.zfill(11); le = le[le.g.str.startswith("30093")]
D = pd.DataFrame([
    {"measure": "aadr_2020_2024", "area": "Silver Bow County", "value": r.loc["30093", "aadr"]},
    {"measure": "aadr_2020_2024", "area": "U.S. county median", "value": us.aadr.median()},
    {"measure": "aadr_2020_2024", "area": "Montana county median", "value": mt.aadr.median()},
    {"measure": "aadr_us_pct", "area": "Silver Bow County", "value": r.loc["30093", "aadr_us_pct"]},
    {"measure": "aadr_rank_mt", "area": "Silver Bow County", "value": int((mt.aadr >= r.loc["30093", "aadr"]).sum())},
    {"measure": "mt_counties", "area": "Montana", "value": len(mt)},
    {"measure": "aadr_u75_2020_2024", "area": "Silver Bow County", "value": r.loc["30093", "aadr_u75"]},
    {"measure": "aadr_u75_us_pct", "area": "Silver Bow County", "value": r.loc["30093", "aadr_u75_us_pct"]},
] + [{"measure": "life_expectancy_2010_2015", "area": f"2010 tract {g[-6:]}", "value": v} for g, v in zip(le.g, le["e(0)"])])
D.to_csv(OUT / "deaths.csv", index=False); print(D.round(1).to_string(index=False))

# ---------- Medicaid ----------
# all ages (C27007 "with" cells) and ages 19 to 64 (the group the 2027 federal work rule can reach)
ALL = [f"C27007_{i:03d}E" for i in (4, 7, 10, 14, 17, 20)]; WK = ["C27007_007E", "C27007_017E"]; WD = ["C27007_006E", "C27007_016E"]
g = ",".join(["C27007_001E"] + ALL + WD)
md = []
def add(nm, d):
    md.append({"area": nm, "num": d[ALL].sum().sum(), "den": d.C27007_001E.sum(), "num_19_64": d[WK].sum().sum(), "den_19_64": d[WD].sum().sum()})
d = api(2024, "acs/acs5", g, "tract:000101,000102", "state:30 county:093")
for _, row in d.iterrows(): add(f"Tract 1.{row.tract[-2:]}", d[d.tract == row.tract])
add("Uptown and South Central Butte", d)
for nm, gf, gi in (("Silver Bow County", "county:093", "state:30"), ("Montana", "state:30", None), ("United States", "us:1", None)):
    add(nm, api(2024, "acs/acs5", g, gf, gi))
MD = pd.DataFrame(md); MD["pct"] = 100 * MD.num / MD.den; MD["pct_19_64"] = 100 * MD.num_19_64 / MD.den_19_64
MD.to_csv(OUT / "medicaid.csv", index=False); print(MD.round(1).to_string(index=False))
