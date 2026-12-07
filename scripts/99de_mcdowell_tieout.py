"""Claude's tie-out for the McDowell County story-first numbers in posts/spotlight-mcdowell-county/POST.md (2026-12-06).

Recomputes each new number from the raw files with separate parsing (openpyxl for the coal workbook, the csv module
for BEA files, fresh Census API calls), then checks it against the value written in the post.
Numbers carried over unchanged from the Nov. 19 draft (county population, pills, floods, overdose) were tied out then.
Output: analysis/spotlight/tieout_mcdowell.csv
"""
import csv, io, sys, zipfile
from pathlib import Path
import openpyxl, requests, pandas as pd
sys.path.insert(0, str(Path.home() / ".claude/d4tp-process"))
from d4tp_env import read_env_file
ROOT = Path(__file__).resolve().parents[1]; RAW = ROOT / "data/raw"; A = ROOT / "analysis/spotlight"
KEY = read_env_file(Path.home() / ".claude/d4tp-process/.env")["CENSUS_API_KEY"]
POST = (ROOT / "posts/spotlight-mcdowell-county/POST.md").read_text()
TR = ["953600", "953800", "954200", "954501", "954504"]
rows = []


def check(item, computed, shown, text=None, tol=0.5):
    ok = abs(computed - shown) <= tol and (text is None or text in POST)
    rows.append(dict(item=item, computed=round(computed, 3), shown=shown, text=text or "", in_post=(text in POST) if text else "", ok=ok))


# coal: openpyxl, header row scan
wb = openpyxl.load_workbook(RAW / "wv_coal" / "Coal Production in WV 1883-2021.xlsx", read_only=True, data_only=True)
ws = wb["1883-2008"]; it = ws.iter_rows(values_only=True); hdr = next(it)
ci = hdr.index("County"); ycols = {h: i for i, h in enumerate(hdr) if isinstance(h, int)}
tons = {y: 0.0 for y in ycols}
for r in it:
    if r[ci] and str(r[ci]).strip().upper() == "MCDOWELL":
        for y, i in ycols.items():
            v = r[i]
            if isinstance(v, (int, float)): tons[y] += v
check("tons 1957 (M)", tons[1957] / 1e6, 20.24, "20.24 million tons in 1957", 0.005)
check("tons 1958 (M)", tons[1958] / 1e6, 14.57, "14.57 million tons in 1958", 0.005)
check("tons drop 1957-58 %", 100 * (1 - tons[1958] / tons[1957]), 28, "fell 28% in one year")
check("tons 1980 (M)", tons[1980] / 1e6, 9.2, "from 9.2 million tons", 0.05)
check("tons 1990 (M)", tons[1990] / 1e6, 7.3, "to 7.3 million", 0.05)
check("tons drop 1980-90 %", 100 * (1 - tons[1990] / tons[1980]), 21, "fell 21%")
check("tons 1950 (M, chart)", tons[1950] / 1e6, 20.8, "20.8 million tons in 1950", 0.05)
check("tons 2008 (M, chart)", tons[2008] / 1e6, 3.0, "3.0 million in 2008", 0.05)


def bea_rows(zname, member, fips, line):
    with zipfile.ZipFile(RAW / "bea" / zname) as Z:
        rd = csv.DictReader(io.TextIOWrapper(Z.open(member), encoding="latin1"))
        for r in rd:
            if r["GeoFIPS"].replace('"', "").strip() == fips and r["LineCode"].strip() == str(line):
                return {int(k): float(v) for k, v in r.items() if k and k.strip().isdigit() and v and v.strip().replace(".", "").isdigit()}


j = bea_rows("CAEMP25S.zip", "CAEMP25S_WV_1969_2000.csv", "54047", 200)
j.update(bea_rows("CAEMP25N.zip", "CAEMP25N_WV_2001_2022.csv", "54047", 200))
check("mining jobs 1969 (chart)", j[1969], 6465, "6,465 in 1969", 0)
check("mining jobs peak 1976", j[1976], 9523, "peak of 9,523 in 1976", 0)
check("1976 is the max", max(j, key=j.get), 1976)
check("mining jobs 1980", j[1980], 7601, "from 7,601 to 1,676", 0)
check("mining jobs 1990", j[1990], 1676, None, 0)
check("mining jobs drop 1980-90 %", 100 * (1 - j[1990] / j[1980]), 78, "Mining jobs fell 78%")
check("mining jobs 2022 (chart)", j[2022], 823, "823 in 2022", 0)

inc = {}
for f in ("54047", "00000"):
    for line in (10, 47, 50):
        inc[(f, line)] = bea_rows("CAINC4.zip", "CAINC4__ALL_AREAS_1969_2025.csv", f, line)
sh = lambda f, line, y: 100 * inc[(f, line)][y] / inc[(f, 10)][y]
for y, w, t in ((1969, 74, 19), (1981, 64, 31), (1989, 39, 40), (2025, 35, 55)):
    check(f"wages share {y}", sh("54047", 50, y), w, f"{w}%")
    check(f"transfers share {y}", sh("54047", 47, y), t, f"{t}%")
check("US transfers share 2025", sh("00000", 47, 2025), 19, "compared with 19% for the country")
check("text: wages 64% to 39%", 0, 0, "made up 64% of all personal income in McDowell. By 1989, they made up 39%")
check("text: transfers 31% to 40%", 0, 0, "rose from 31% of income to 40%")


def acs(cells, geo, within=None):
    p = {"get": ",".join(cells), "for": geo, "key": KEY}
    if within: p["in"] = within
    r = requests.get("https://api.census.gov/data/2024/acs/acs5", params=p, timeout=120).json()
    d = pd.DataFrame(r[1:], columns=r[0])
    if "tract" in d: d = d[d.tract.isin(TR)]; assert len(d) == 5
    return d[cells].astype(float).sum()


c = ["B19055_001E", "B19055_002E", "B19056_001E", "B19056_002E", "C27007_006E", "C27007_007E", "C27007_016E", "C27007_017E",
     "B27010_018E", "B27010_033E", "B27010_034E", "B27010_050E", "B25002_001E", "B25002_003E"]
t = acs(c, "tract:*", "state:54 county:047"); us = acs(c, "us:1"); wv = acs(c, "state:54"); co = acs(c, "county:047", "state:54")
check("Social Security households tracts", 100 * t.B19055_002E / t.B19055_001E, 54, "54% of households get Social Security")
check("Social Security households US", 100 * us.B19055_002E / us.B19055_001E, 31, "compared with 31% nationwide")
check("SSI households tracts", 100 * t.B19056_002E / t.B19056_001E, 18, "18% get Supplemental Security Income")
check("SSI households US", 100 * us.B19056_002E / us.B19056_001E, 5, "compared with 5% nationwide")
med = lambda d: 100 * (d.C27007_007E + d.C27007_017E) / (d.C27007_006E + d.C27007_016E)
check("Medicaid 19-64 tracts", med(t), 53, "53% of people ages 19 to 64")
check("Medicaid 19-64 county", med(co), 50, "McDowell County 50%")
check("Medicaid 19-64 WV", med(wv), 24, "compared with 24% in West Virginia")
check("Medicaid 19-64 US", med(us), 16, "16% nationwide")
uni = lambda d: 100 * (d.B27010_033E + d.B27010_050E) / (d.B27010_018E + d.B27010_034E)
check("uninsured 19-64 tracts", uni(t), 15, "About 15% of adults in that age group")
check("uninsured 19-64 US", uni(us), 12, "compared with 12% nationwide")
check("ACS vacancy 2020-2024", 100 * t.B25002_003E / t.B25002_001E, 33, "puts the share of empty homes at 33% for 2020-2024")

p = requests.get("https://api.census.gov/data/2020/dec/pl", params={"get": "H1_001N,H1_003N", "for": "tract:*", "in": "state:54 county:047", "key": KEY}).json()
p = pd.DataFrame(p[1:], columns=p[0]); p = p[p.tract.isin(TR)]; assert len(p) == 5
check("census vacancy 2020", 100 * p.H1_003N.astype(float).sum() / p.H1_001N.astype(float).sum(), 20, "16% in 1990 and 20% in 2020")

H = pd.read_csv(A / "history_final.csv"); H = H[H.cand_id == "R007"].set_index(["measure", "year"]).value
check("census vacancy 1990", H[("vacancy_rate", "1990")], 16, "follow the county closely: 16% in 1990")
check("ACS vacancy 2008-2012", H[("vacancy_rate", "2008-2012")], 26, "put vacancy at 26%")
check("census vacancy 2010", H[("vacancy_rate", "2010")], 18, "the 2010 census counted 18%")
check("tract population 1990", H[("population", "1990")], 21885, "21,885 people in 1990", 1)
check("tract population 2020", H[("population", "2020")], 10469, "10,469 in 2020", 0)
check("tract population drop %", 100 * (1 - H[("population", "2020")] / H[("population", "1990")]), 52, "52% fewer")
B = pd.read_csv(A / "below200.csv"); b = B[B.area == "R007"].value
check("low income min 1990-2024", b.min(), 65, "near two in three since 1990", 1)
check("low income max 1990-2024", b.max(), 67, None, 0.5)
K = pd.read_csv(A / "key_measures.csv"); K = K[K.cand_id == "R007"].set_index("measure")
check("fair or poor health", K.loc["Fair or poor health (%)", "value"], 39, "39% of adults say their health is fair or poor")
check("fair or poor US", K.loc["Fair or poor health (%)", "us_value"], 20, "compared with 20% nationwide")
check("diabetes", K.loc["Diabetes (%)", "value"], 23, "23% have diabetes")
check("diabetes US", K.loc["Diabetes (%)", "us_value"], 12, "compared with 12%")


# ---- Steel driver, jobs outside mining, decade drops, pills (2026-12-06, second pass) ----
# These numbers are proposed in analysis/spotlight/story_first/mcdowell_edits.md; text is checked there until applied.
EDITS = (ROOT / "analysis/spotlight/story_first/mcdowell_edits.md").read_text()


def check2(item, computed, shown, text, tol=0.5):
    ok = abs(computed - shown) <= tol and (text in POST or text in EDITS)
    rows.append(dict(item=item, computed=round(computed, 3), shown=shown, text=text, in_post=(text in POST or text in EDITS), ok=ok))


# EIA MER table 6.2 via the csv module (separate parsing from 99dg's pandas pivot)
eia = {}
with open(RAW / "eia/MER_T06.02.csv", newline="") as fh:
    for r in csv.DictReader(fh):
        if r["YYYYMM"].endswith("13") and r["Value"] not in ("", "Not Available"):
            eia[(r["MSN"], int(r["YYYYMM"][:4]))] = float(r["Value"])
ck = lambda y: eia[("CLKCPUS", y)] / 1e3; ep = lambda y: eia[("CLEIPUS", y)] / 1e3
check2("coke coal 1973 (M st)", ck(1973), 94, "from 94 million tons", 0.5)
check2("coke coal 1982 (M st)", ck(1982), 41, "to 41 million", 0.5)
check2("coke coal drop 1973-82 %", 100 * (1 - ck(1982) / ck(1973)), 57, "fell 57%")
check2("coke coal drop 1973-2020 %", 100 * (1 - ck(2020) / ck(1973)), 85, "fell 85% from 1973 to 2020")
for y, v in ((1950, 104), (2000, 29), (2020, 14)): check2(f"coke coal {y}", ck(y), v, f"{v} in {y}")
check2("power coal 1950", ep(1950), 92, "92 in 1950")
check2("power coal 1973", ep(1973), 389, "389 in 1973")
check2("power coal 1982", ep(1982), 594, "594 in 1982")
check2("power coal 2007", ep(2007), 1045, "1,045 in 2007")
check2("power coal 2020", ep(2020), 436, "436 in 2020")
peak = max((ep(y), y) for y in range(1949, 2025) if ("CLEIPUS", y) in eia)[1]
check2("power coal peak year", peak, 2007, "kept rising until 2007", 0)

# USGS DS140 via openpyxl: imports / apparent consumption
wb2 = openpyxl.load_workbook(RAW / "usgs/ds140-iron-steel-2021.xlsx", read_only=True, data_only=True)
st = {}
hdr = None
for r in wb2["Steel"].iter_rows(values_only=True):
    if r and r[0] == "Year": hdr = list(r); continue
    if hdr and isinstance(r[0], (int, float)): st[int(r[0])] = dict(zip(hdr, r))
imp = lambda y: 100 * st[y]["Imports"] / st[y]["Apparent consumption"]
check2("steel imports share 1973", imp(1973), 13, "13% of the steel the country used in 1973")
check2("steel imports share 1982", imp(1982), 20, "to 20% in 1982")

# BEA jobs outside mining (csv module)
def bea_rows(zipname, member):
    rr = list(csv.reader(io.StringIO(zipfile.ZipFile(RAW / "bea" / zipname).read(member).decode("latin1"))))
    h = [c.strip() for c in rr[0]]; out = {}
    for r in rr[1:]:
        if len(r) >= len(h) and r[0].strip().strip('"') == "54047":
            d = dict(zip(h, r)); out[int(d["LineCode"])] = d
    return out
S1 = bea_rows("CAEMP25S.zip", "CAEMP25S_WV_1969_2000.csv"); S2 = bea_rows("CAEMP25N.zip", "CAEMP25N_WV_2001_2022.csv")
job = lambda src, line, y: float(src[line][str(y)])
other = lambda src, y: job(src, 10, y) - job(src, 200, y)
check2("other jobs 1969", other(S1, 1969), 7541, "7,541 in 1969", 0)
check2("other jobs 1980", other(S1, 1980), 8203, "had 8,203 jobs outside mining", 0)
check2("other jobs 1990", other(S1, 1990), 6296, "By 1990 it had 6,296", 0)
check2("other jobs 2022", other(S2, 2022), 4071, "by 2022 it had 4,071", 0)
check2("other jobs 2022 (closing)", other(S2, 2022), 4071, "4,071 jobs of any other kind", 0)
check2("mining jobs 2022", job(S2, 200, 2022), 823, "823 mining jobs", 0)
check2("other jobs peak year 1969-2000", max((other(S1, y), y) for y in range(1969, 2001))[1], 1980, "In 1980, the county had 8,203", 0)

# decade drops, NBER county counts (csv module)
with open(RAW / "county_pop/cencounts.csv", newline="") as fh:
    cc = next(r for r in csv.DictReader(fh) if r.get("fips", "").zfill(5) == "54047")
pop = lambda y: float(cc[f"pop{y}"])
check2("drop 1980s %", 100 * (1 - pop(1990) / pop(1980)), 29, "lost 29% of its people", 0.5)
check2("drop 1960s %", 100 * (1 - pop(1970) / pop(1960)), 29, "about the same share it lost in the 1960s", 0.5)

# 2000-2010 population and housing units (Census API, SF1)
def sf1(y, var):
    r = requests.get(f"https://api.census.gov/data/{y}/dec/sf1", params={"get": var, "for": "county:047", "in": "state:54", "key": KEY}).json()
    return float(r[1][0])
check2("pop drop 2000-10 %", 100 * (1 - sf1(2010, "P001001") / sf1(2000, "P001001")), 19, "population fell 19%")
check2("housing units drop 2000-10 %", 100 * (1 - sf1(2010, "H001001") / sf1(2000, "H001001")), 17, "housing units fell 17%")

# pills, WaPo ARCOS county_annual14 + pop_counties_20062014, 2006-2012 (csv module)
pills, popn = {}, {}
with open(RAW / "arcos/county_annual14.csv", newline="") as fh:
    for r in csv.DictReader(fh):
        y = int(r["year"])
        if 2006 <= y <= 2012 and r["countyfips"] not in ("", "NA"):
            pills[(r["countyfips"].zfill(5), y)] = float(r["DOSAGE_UNIT"])
with open(RAW / "arcos/pop_counties_20062014.csv", newline="") as fh:
    for r in csv.DictReader(fh):
        y = int(r["year"])
        if 2006 <= y <= 2012: popn[(r["countyfips"].zfill(5), y)] = float(r["population"])
tot = {}
for k, v in pills.items():
    if k in popn:
        t = tot.setdefault(k[0], [0.0, 0.0]); t[0] += v; t[1] += popn[k]
rate = {f: a / b for f, (a, b) in tot.items()}
rk = 1 + sum(1 for v in rate.values() if v > rate["54047"])
check2("pills 2006-12 (M)", tot["54047"][0] / 1e6, 15.2, "about 15.2 million opioid pills", 0.05)
check2("pills per resident per year", rate["54047"], 96, "about 96 pills per resident each year")
check2("pill rank", rk, 66, "66th highest rate", 0)
check2("counties ranked", len(rate), 3034, "of 3,034 counties", 0)

# Life expectancy rank (edit 15): County Health Rankings 2026 supplement, v147, counties with a value
with open(RAW / "chr/analytic_supplement_20260325.csv", newline="") as fh:
    le = {}
    for r in csv.DictReader(fh):
        f = r["fipscode"]
        if f.endswith("000") or not r["v147_rawvalue"]: continue
        try: le[f] = (float(r["v147_rawvalue"]), r["state"])
        except ValueError: pass
mc = le["54047"][0]
lower = sum(1 for v, _ in le.values() if v < mc)
check2("LE pct of counties at or below McDowell", 100 * (lower + 1) / len(le), 1.0, "among the lowest 1% of U.S. counties", 0.3)
wv = sorted((v, f) for f, (v, s) in le.items() if s == "WV")
check2("LE rank in WV", 1 + sum(1 for v, f in wv if v < mc), 1, "the lowest in West Virginia", 0)
check2("Mingo LE", le["54059"][0], 65.7, "Mingo County close behind", 0.05)

# Empty homes over time (edits 16-17): NHGIS extract 26, parsed with the csv module (separate from 99di's pandas code)
VX = next((RAW / "nhgis/extract_vacancy_mcdowell").rglob("nhgis0026_csv"))
def rows_of(name):
    with open(VX / name, newline="", encoding="latin-1") as fh:
        rd = csv.reader(fh); head = next(rd); next(rd)
        for r in rd: yield dict(zip(head, r))
cty = next(r for r in rows_of("nhgis0026_ts_nominal_county.csv") if r["STATEFP"] == "54" and r["COUNTYFP"] == "047")
usr = next(rows_of("nhgis0026_ts_nominal_nation.csv"))
vp = lambda r, y: 100 * float(r[f"A43AB{y}"]) / (float(r[f"A43AA{y}"]) + float(r[f"A43AB{y}"]))
c40 = next(r for r in rows_of("nhgis0026_ds78_1940_county.csv") if r["STATEA"] == "540" and r["COUNTYA"] == "0470")
check2("vacant 1940 county", 100 * (float(c40["BXR001"]) - float(c40["BXS001"])) / float(c40["BXR001"]), 1, "In 1940, the census counted 1% of the county's homes as vacant")
check2("vacant 1980 county", vp(cty, 1980), 7, "In 1980 it was 7%")
check2("vacant 1970 county", vp(cty, 1970), 7, "7% in 1970 and 1980")
check2("vacant 1980 U.S.", vp(usr, 1980), 9, "below the U.S. share of 9%")
check2("vacant 1990 county", vp(cty, 1990), 16, "By 1990 it was 16%")
check2("vacant 2020 county", vp(cty, 2020), 20, "by 2020 it was 20%")
check2("vacant 2020 U.S.", vp(usr, 2020), 10, "compared with 10% nationwide")
check2("vacant 1970 U.S.", vp(usr, 1970), 8, "8% in 1970 and 10% in 2020")
rel = {}
with open(ROOT / "data/raw/xwalk/tab20_tract20_tract10_natl.txt", newline="", encoding="utf-8-sig") as fh:
    for r in csv.DictReader(fh, delimiter="|"):
        if r["GEOID_TRACT_20"][:5] == "54047" and r["GEOID_TRACT_20"][5:] in TR:
            t = rel.setdefault(r["GEOID_TRACT_10"], [0.0, float(r["AREALAND_TRACT_10"])]); t[0] += float(r["AREALAND_PART"])
s10 = {k for k, (a, b) in rel.items() if a / b >= 0.5}
trs = [r for r in rows_of("nhgis0026_ts_geog2010_tract.csv") if r["STATEA"] + r["COUNTYA"] + r["TRACTA"] in s10]
assert len(trs) == len(s10)
tv = lambda y: 100 * sum(float(r[f"CM9AB{y}"]) for r in trs) / sum(float(r[f"CM9AA{y}"]) + float(r[f"CM9AB{y}"]) for r in trs)
check2("vacant 1990 tracts", tv(1990), 16, "16% in 1990 and 20% in 2020")
check2("vacant 2020 tracts", tv(2020), 20, "16% in 1990 and 20% in 2020")
check2("vacant 2010 tracts", tv(2010), 18, "when the 2010 census counted 18%")
vac = sum(float(r[f"CN0{k}2020"]) for r in trs for k in ("AA", "AB", "AC", "AD", "AE", "AF"))
check2("other vacant share 2020", 100 * sum(float(r["CN0AF2020"]) for r in trs) / vac, 57, "57% of the empty homes in the five tracts")
check2("seasonal share 2020", 100 * sum(float(r["CN0AD2020"]) for r in trs) / vac, 14, "Another 14% were seasonal homes")
check2("1980s rise title", vp(cty, 1990), 16, "rose from 7% to 16% in the 1980s")

out = pd.DataFrame(rows); out.to_csv(A / "tieout_mcdowell.csv", index=False)
print(out[~out.ok].to_string() if (~out.ok).any() else "")
print(f"{out.ok.sum()} of {len(out)} pass")
