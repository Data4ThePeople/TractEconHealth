"""Claude's tie-out for the Owsley County story-first numbers (2026-12-06).

Recomputes every new number in posts/spotlight-owsley-county/POST_v2.md and its chart labels from the raw files, with
separate parsing from scripts 99ea-99ee: BEA zips read with pandas (data/raw/bea), NASS JSON responses
(data/raw/nass/owsley_*.json), and the ACS pulled again from the Census API with its own cell sums.
Output: analysis/spotlight/tieout_owsley.csv (claim, expected as written, computed, pass)
"""
import json, sys, zipfile
from pathlib import Path
import numpy as np, pandas as pd, requests
sys.path.insert(0, str(Path.home() / ".claude/d4tp-process"))
from d4tp_env import read_env_file
ROOT = Path(__file__).resolve().parents[1]; BEA = ROOT / "data/raw/bea"


def bea(table, fips, line):
    z = zipfile.ZipFile(BEA / f"{table}.zip")
    name = [n for n in z.namelist() if n.startswith(f"{table}_{'US' if fips == '00000' else 'KY'}_") and n.endswith(".csv")][0]
    d = pd.read_csv(z.open(name), encoding="latin-1", dtype=str)
    d["GeoFIPS"] = d.GeoFIPS.str.replace('"', "").str.strip()
    r = d[(d.GeoFIPS == fips) & (d.LineCode.str.strip() == str(line))].iloc[0]
    return {int(c): float(r[c]) for c in d.columns if c.strip().isdigit() and r[c].strip() not in ("(NA)", "(D)", "(NM)", "(L)")}


rows = []
def chk(claim, expected, computed, tol):
    rows.append(dict(claim=claim, expected=expected, computed=round(computed, 3), pass_=abs(computed - expected) <= tol))

PI = {f: bea("CAINC30", f, 10) for f in ("21189", "21000", "00000")}
TR = {f: bea("CAINC30", f, 50) for f in ("21189", "21000", "00000")}
share = lambda f, y: 100 * TR[f][y] / PI[f][y]
for y, e in ((1969, 34), (1990, 48), (2004, 50), (2014, 59), (2025, 64)): chk(f"Owsley transfers share {y} (%)", e, share("21189", y), 0.5)
for y, e in ((2013, 54), (2019, 59), (2020, 65)): chk(f"Owsley transfers share {y} (%) (jumps in 2014 and 2020)", e, share("21189", y), 0.5)
for f, nm, pairs in (("21000", "Kentucky", ((1969, 10), (2025, 27))), ("00000", "U.S.", ((1969, 8), (2025, 19)))):
    for y, e in pairs: chk(f"{nm} transfers share {y} (%)", e, share(f, y), 0.5)
CR = bea("CAINC45", "21189", 60)
for y, e in ((1969, 14), (1990, 6), (2000, 3)): chk(f"Crop sales share of personal income {y} (%)", e, 100 * CR[y] / PI["21189"][y], 0.5)
chk("Crop sales share 2005 under 1% (value)", 1, 1.0 if 100 * CR[2005] / PI["21189"][2005] < 1 else 0, 0)
chk("Crop sales 2004 ($ millions)", 1.3, CR[2004] / 1e3, 0.05); chk("Crop sales 2005 ($ millions)", 0.8, CR[2005] / 1e3, 0.05)
chk("Personal income 2004-2005 ('about $90 million')", 90, (PI["21189"][2004] + PI["21189"][2005]) / 2e3, 1)
chk("Crop sales share of personal income 2004 (%)", 1.5, 100 * CR[2004] / PI["21189"][2004], 0.05)
MED = bea("CAINC35", "21189", 2220); EPW = bea("CAINC30", "21189", 180)
for y, e in ((1990, 4.4), (2013, 22.3), (2014, 32.4), (2022, 56.5)): chk(f"Medicaid payments {y} ($M)", e, MED[y] / 1000, 0.05)
for y, e in ((1990, 12.8), (2014, 30.1), (2022, 39.8)): chk(f"Earnings by place of work {y} ($M)", e, EPW[y] / 1000, 0.05)
first = min(y for y in MED if MED[y] > EPW[y]); chk("First year Medicaid > earnings at work in county", 2014, first, 0)
chk("Medicaid > earnings every year 2014-2022 (1 = yes)", 1, float(all(MED[y] > EPW[y] for y in range(2014, 2023))), 0)
chk("Medicaid share of personal income 2022 (%)", 30, 100 * MED[2022] / PI["21189"][2022], 0.5)
chk("Government share of transfer receipts 2022 (%)", 98, 100 * bea("CAINC35", "21189", 2000)[2022] / bea("CAINC35", "21189", 1000)[2022], 0.5)

# NASS
def nass(name):
    return [x for x in json.loads((ROOT / f"data/raw/nass/owsley_{name}.json").read_text())["data"] if x["domain_desc"] == "TOTAL"]
num = lambda v: float(v.replace(",", ""))
lb = {int(x["year"]): num(x["Value"]) for x in nass("tobacco") if x["short_desc"] == "TOBACCO, AIR-CURED LIGHT BURLEY (TYPE 31) - PRODUCTION, MEASURED IN LB"}
for y, e in ((1972, 2.0), (1982, 2.6), (1999, 1.6), (2000, 0.9)): chk(f"Burley pounds {y} (millions)", e, lb[y] / 1e6, 0.05)
for y, e in ((2005, 205), (2014, 215)): chk(f"Burley pounds {y} (thousands)", e, lb[y] / 1e3, 0.5)
chk("Burley peak year 1972-2014", 1982, max(lb, key=lb.get), 0)
chk("Burley low 1972-1999 (millions)", 1.2, min(v for y, v in lb.items() if y <= 1999) / 1e6, 0.05)
chk("Burley high 1972-1999 (millions)", 2.6, max(v for y, v in lb.items() if y <= 1999) / 1e6, 0.05)
chk("Burley first year in Quick Stats", 1972, min(lb), 0); chk("Burley last year in Quick Stats", 2014, max(lb), 0)
farms = {int(x["year"]): num(x["Value"]) for x in nass("farms") if x["source_desc"] == "CENSUS"}
tob = {int(x["year"]): num(x["Value"]) for x in nass("tobacco") if x["source_desc"] == "CENSUS" and x["short_desc"] == "TOBACCO - OPERATIONS WITH AREA HARVESTED"}
for y, e in ((1997, 260), (2002, 227), (2007, 195), (2012, 163), (2017, 153), (2022, 84)): chk(f"All farms {y}", e, farms[y], 0)
for y, e in ((1997, 222), (2002, 163), (2007, 26), (2012, 15)): chk(f"Farms growing tobacco {y}", e, tob[y], 0)
chk("Share of farms growing tobacco 1997 (%)", 85, 100 * tob[1997] / farms[1997], 0.5)
chk("No census tobacco rows 2017 or 2022 (count)", 0, sum(1 for x in nass("tobacco") if x["year"] in ("2017", "2022")), 0)
ts = {int(x["year"]): num(x["Value"]) for x in nass("tobacco") if x["short_desc"] == "TOBACCO - SALES, MEASURED IN $"}
chk("Tobacco sales 1997 ($M)", 2.4, ts[1997] / 1e6, 0.05)
chk("Tobacco sales share of personal income 1997 (%)", 3, 100 * (ts[1997] / 1000) / PI["21189"][1997], 0.5)

# ACS, pulled again
K = read_env_file(Path.home() / ".claude/d4tp-process/.env")["CENSUS_API_KEY"]
def acs(vars_, geo, within=None):
    p = {"get": ",".join(vars_), "for": geo, "key": K}
    if within: p["in"] = within
    j = requests.get("https://api.census.gov/data/2024/acs/acs5", params=p, timeout=120).json()
    return {k: float(v) for k, v in zip(j[0], j[1]) if k in vars_}
med_n, med_d = ["C27007_007E", "C27007_017E"], ["C27007_006E", "C27007_016E"]
uni_n, uni_d = ["B27010_033E", "B27010_050E"], ["B27010_018E", "B27010_034E"]
grp = [24, 31, 38, 45, 110, 117, 124, 131]
job_d = [f"B23001_{g:03d}E" for g in grp]; job_n = [f"B23001_{g + k:03d}E" for g in grp for k in (2, 4)]
for nm, geo, w, exp in (("Owsley", "county:189", "state:21", (57, 8, 57)), ("Kentucky", "state:21", None, (24, 8, 76)), ("U.S.", "us:1", None, (16, 12, 79))):
    a = acs(med_n + med_d + uni_n + uni_d, geo, w); b = acs(job_n + job_d, geo, w)
    chk(f"{nm} Medicaid 19-64 (%)", exp[0], 100 * sum(a[v] for v in med_n) / sum(a[v] for v in med_d), 0.5)
    chk(f"{nm} uninsured 19-64 (%)", exp[1], 100 * sum(a[v] for v in uni_n) / sum(a[v] for v in uni_d), 0.5)
    chk(f"{nm} employed 25-54 (%)", exp[2], 100 * sum(b[v] for v in job_n) / sum(b[v] for v in job_d), 0.5)
    wa = [10, 17, 24, 31, 38, 45, 52, 59, 66, 96, 103, 110, 117, 124, 131, 138, 145, 152]
    wd = [f"B23001_{g:03d}E" for g in wa]; wn = [f"B23001_{g + k:03d}E" for g in wa for k in (2, 4)]
    c = acs(wn[:30], geo, w); c.update(acs(wn[30:] + wd, geo, w))
    chk(f"{nm} employed 20-64 (%)", {"Owsley": 43, "Kentucky": 71, "U.S.": 75}[nm], 100 * sum(c[v] for v in wn) / sum(c[v] for v in wd), 0.5)

# Key measures fixes from the independent tie-out: published county median and PLACES 2024 U.S. values
km = pd.read_csv(ROOT / "analysis/spotlight/key_measures.csv"); km = km[km.cand_id == "R004"].set_index("measure")
cm = acs(["B19013_001E"], "county:189", "state:21")["B19013_001E"]
chk("Owsley median household income, B19013 ($)", 22188, cm, 0.5)
chk("Median as % of U.S. B19013 (%)", 27, 100 * cm / km.loc["Median household income", "us_value"], 0.5)
for lab, e in (("Fair or poor health (%)", 19), ("Diabetes (%)", 12), ("High blood pressure (%)", 33), ("Frequent mental distress (%)", 17)):
    chk(f"U.S. {lab} PLACES 2024 (table)", e, km.loc[lab, "us_value"], 0.5)

# Owsley's rank among counties, 2020-2024 (added 2026-12-11): fresh API pull of every county, Puerto Rico excluded
j = requests.get("https://api.census.gov/data/2024/acs/acs5", params={"get": "B19013_001E,B19013_001M", "for": "county:*", "key": K}, timeout=120).json()
cty = pd.DataFrame(j[1:], columns=j[0]); cty = cty[cty.state != "72"]
for c in ("B19013_001E", "B19013_001M"): cty[c] = pd.to_numeric(cty[c])
cty = cty[cty.B19013_001E > 0]
ow = cty[(cty.state == "21") & (cty.county == "189")].iloc[0]
chk("Counties in the 50 states and D.C. with a median", 3143, len(cty), 0)
chk("Owsley rank, lowest median household income (1 = lowest)", 1, int((cty.B19013_001E < ow.B19013_001E).sum()) + 1, 0)
chk("Next lowest county median ($)", 28380, cty.B19013_001E.nsmallest(2).iloc[1], 0)
chk("Owsley median margin of error ($)", 9297, ow.B19013_001M, 0)

# Tobacco money section (drafted 2026-12-11): 1997 farm census sales and acres; BEA realized net farm income
c97 = {x["short_desc"]: num(x["Value"]) for x in nass("tobacco") if x["source_desc"] == "CENSUS" and str(x["year"]) == "1997" and "(D)" not in x["Value"]}
chk("1997 tobacco acres per tobacco farm", 4.0, c97["TOBACCO - ACRES HARVESTED"] / c97["TOBACCO - OPERATIONS WITH AREA HARVESTED"], 0.05)
chk("1997 tobacco sales ($M)", 2.4, c97["TOBACCO - SALES, MEASURED IN $"] / 1e6, 0.05)
chk("1997 tobacco sales per tobacco farm ($)", 10900, c97["TOBACCO - SALES, MEASURED IN $"] / c97["TOBACCO - OPERATIONS WITH AREA HARVESTED"], 50)
rni = bea("CAINC45", "21189", 290)
avg = lambda a, b: sum(rni[y] for y in range(a, b + 1)) / (b - a + 1)
chk("Realized net farm income, average 1978-82 ($M)", 1.3, avg(1978, 1982) / 1000, 0.05)
chk("Realized net farm income, average 1988-92 ($K)", 217, avg(1988, 1992), 0.5)
chk("Realized net farm income below zero 1987-89 (count of years)", 3, sum(rni[y] < 0 for y in (1987, 1988, 1989)), 0)
chk("Realized net farm income, average 1995-99 ($K)", 673, avg(1995, 1999), 0.5)
chk("Realized net farm income per farm, 1995-99 average over 1997 farms ($)", 2600, avg(1995, 1999) * 1000 / farms[1997], 50)

# 1930-1940 farm setup (added 2026-12-11): raw NHGIS CSVs re-read with the csv module, separately from 99ek
import csv as _csv
def _nh(fname, col):
    with open(ROOT / "data/raw/nhgis/extract_owsley/nhgis0033_csv" / fname, encoding="latin-1") as fh:
        r = _csv.DictReader(fh); next(r)
        return [float(x[col]) for x in r if x["STATE"] == "Kentucky" and x["COUNTY"] == "Owsley"][0]
chk("1930 share of people living on farms (%)", 94, 100 * _nh("nhgis0033_ds55_1930_county.csv", "BFY001") / 7223, 0.5)
chk("1930 farm plus rural nonfarm equals county count", 7223, _nh("nhgis0033_ds55_1930_county.csv", "BFY001") + _nh("nhgis0033_ds55_1930_county.csv", "BFY002"), 0)
chk("1940 share of people living on farms (%)", 92, 100 * _nh("nhgis0033_ds78_1940_county.csv", "BWX002") / 8957, 0.5)
chk("1930 farms", 1351, _nh("nhgis0033_ds212_1930_county.csv", "AB95001"), 0)
chk("1929 farms growing tobacco", 336, _nh("nhgis0033_ds212_1930_county.csv", "ACBC006"), 0)
chk("1929 share of farms growing tobacco (%)", 25, 100 * 336 / 1351, 0.5)
chk("1929 farms growing potatoes", 1134, _nh("nhgis0033_ds212_1930_county.csv", "ACBC007"), 0)

# 2027 section (added 2026-12-11): coverage by job status (B27011) and the high-unemployment exception (BLS LAUS)
for nm, geo, w, e in (("Owsley", "county:189", "state:21", 49), ("Kentucky", "state:21", None, 17)):
    v = [f"B27011_{i:03d}E" for i in (1, 11, 16)]; x = acs(v, geo, w)
    chk(f"{nm} 19-64 no job and on public coverage (%)", e, 100 * (x["B27011_011E"] + x["B27011_016E"]) / x["B27011_001E"], 0.5)
lj = json.loads((ROOT / "data/raw/bls/laus_owsley_us_2025_2026.json").read_text())["Results"]["series"]
ser = {z["seriesID"]: {(int(q["year"]), int(q["period"][1:])): float(q["value"]) for q in z["data"] if q["period"] != "M13" and q["value"] != "-"} for z in lj}
win = [(2025, m) for m in range(2, 13)] + [(2026, 1)]
ow_u = [ser["LAUCN211890000000003"][k] for k in win if k in ser["LAUCN211890000000003"]]
us_u = [ser["LNU04000000"][k] for k in win if k in ser["LNU04000000"]]
chk("Owsley unemployment, Feb 2025-Jan 2026 average (%)", 5.6, sum(ow_u) / len(ow_u), 0.05)
chk("1.5 x U.S. unemployment, same months (%)", 6.5, 1.5 * sum(us_u) / len(us_u), 0.05)
chk("Months available in the window (Oct 2025 not published)", 11, len(ow_u), 0)
lat = [ser["LAUCN211890000000003"][k] for k in [(2025, 11), (2025, 12)] + [(2026, m) for m in range(1, 11)]]
chk("Owsley unemployment, Nov 2025-Oct 2026 average (%, 'near 5%')", 5.0, sum(lat) / len(lat), 0.05)
WA2 = [10, 17, 24, 31, 38, 45, 52, 59, 66, 96, 103, 110, 117, 124, 131, 138, 145, 152]
for nm, geo, w, e in (("Owsley", "county:189", "state:21", 52), ("Kentucky", "state:21", None, 26)):
    x = acs([f"B23001_{g:03d}E" for g in WA2], geo, w); x.update(acs([f"B23001_{g + 6:03d}E" for g in WA2], geo, w))
    nilf = sum(x[f"B23001_{g + 6:03d}E"] for g in WA2); pop = sum(x[f"B23001_{g:03d}E"] for g in WA2)
    chk(f"{nm} 20-64 not in labor force (%)", e, 100 * nilf / pop, 0.5)
    if nm == "Owsley": chk("Owsley 20-64 not in labor force (count, 'about 1,200')", 1200, nilf, 50)

# Life expectancy, County Health Rankings 2026 supplement v147, 2021-2023 (added 2026-12-11, edits 100-101)
cr = pd.read_csv(ROOT / "data/raw/chr/analytic_supplement_20260325.csv", dtype={"fipscode": str}, low_memory=False).set_index("fipscode")
for c in ("v147_rawvalue", "v147_cilow", "v147_cihigh"): cr[c] = pd.to_numeric(cr[c], errors="coerce")
ole, usle = cr.loc["21189", "v147_rawvalue"], cr.loc["00000", "v147_rawvalue"]
kyc = cr[(cr.state == "KY") & ~cr.index.str.endswith("000")].dropna(subset=["v147_rawvalue"])
chk("Owsley life expectancy 2021-2023 (years)", 64.9, ole, 0.05)
chk("U.S. life expectancy, same source (years)", 77.6, usle, 0.05)
chk("Years below U.S. ('about 13')", 13, usle - ole, 0.5)
chk("Owsley rank among Kentucky counties, lowest first", 1, (kyc.v147_rawvalue < ole).sum() + 1, 0)
chk("Kentucky counties with a value", 120, len(kyc), 0)
chk("Owsley range low ('about 62')", 62, cr.loc["21189", "v147_cilow"], 0.5)
chk("Owsley range high ('about 68')", 68, cr.loc["21189", "v147_cihigh"], 0.5)
km = pd.read_csv(ROOT / "analysis/spotlight/key_measures.csv")
kle = km[(km.cand_id == "R004") & (km.measure == "Life expectancy (years)")].iloc[0]
chk("Key table life expectancy matches", 64.9, kle.value, 0.05); chk("Key table U.S. life expectancy", 77.6, kle.us_value, 0.05)

out = pd.DataFrame(rows).rename(columns={"pass_": "pass"}); out.to_csv(ROOT / "analysis/spotlight/tieout_owsley.csv", index=False)
print(out.to_string(index=False)); print(f"{out['pass'].sum()}/{len(out)} pass")
