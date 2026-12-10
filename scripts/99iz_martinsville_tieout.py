"""Claude's tie-out for posts/spotlight-martinsville-henry/POST.md (2026-12-07).

Recomputes each number in the post from the source with separate code from the analysis scripts: fresh BLS API pulls
(LAUS and CES), fresh Census API pulls (ACS 2008-2012 and 2020-2024), the BEA zip files read with the csv module, the
census county counts and population estimates, and the County Health Rankings file. Tract history numbers (1980-2020
population, low income, vacancy) and the key table are checked against the series outputs, which
scripts/79_spotlight_tieout.py ties out from NHGIS. Each check also confirms the exact phrase is in the post.
At the end it lists every number in the post body that no check covers.
Output: analysis/spotlight/tieout_martinsville.csv
"""
import csv, io, re, sys, zipfile
from pathlib import Path
import pandas as pd, requests
sys.path.insert(0, str(Path.home() / ".claude/d4tp-process"))
from d4tp_env import read_env_file
ROOT = Path(__file__).resolve().parents[1]; RAW = ROOT / "data/raw"; A = ROOT / "analysis/spotlight"
ENV = read_env_file(Path.home() / ".claude/d4tp-process/.env")
POST = (ROOT / "posts/spotlight-martinsville-henry/POST.md").read_text()
rows = []


def check(item, computed, shown, text, tol=0.5):
    inp = text in POST
    rows.append(dict(item=item, computed=round(float(computed), 3), shown=shown, text=text, in_post=inp, ok=inp and abs(computed - shown) <= tol))


pct = lambda a, b: 100 * (b / a - 1)

# ---------- LAUS: fresh pull, city + county summed ----------
ids = {f"LAUCN{f}000000000{k}": (f, m) for f in ("51690", "51089") for k, m in (("4", "u"), ("5", "e"), ("6", "lf"), ("3", "r"))}
ids["LNU04000000"] = ("us", "r")
L = {}
for y0, y1 in ((1990, 2009), (2010, 2025)):
    j = requests.post("https://api.bls.gov/publicAPI/v2/timeseries/data/", timeout=120, json={
        "seriesid": list(ids), "startyear": str(y0), "endyear": str(y1), "annualaverage": True, "registrationkey": ENV["BLS_API_KEY"]}).json()
    assert j["status"] == "REQUEST_SUCCEEDED"
    for s in j["Results"]["series"]:
        for d in s["data"]:
            if d["period"] == "M13": L[(ids[s["seriesID"]], int(d["year"]))] = float(d["value"])
tot = lambda m, y: L[(("51690", m), y)] + L[(("51089", m), y)]
rate = lambda y: 100 * tot("u", y) / tot("lf", y)
check("LAUS rate 2009", rate(2009), 15.0, "was 15.0%, compared with 9.3%", 0.05)
check("US rate 2009", L[(("us", "r"), 2009)], 9.3, "compared with 9.3% for the country", 0.05)
check("city rate 2009", L[(("51690", "r"), 2009)], 19.5, "it was 19.5%", 0.05)
check("LAUS rate 2025", rate(2025), 4.9, "the rate for the two together had declined to 4.9%", 0.05)
check("US rate 2025", L[(("us", "r"), 2025)], 4.3, "U.S. rate of 4.3%", 0.05)
check("unemployed drop 2009-25", tot("u", 2009) - tot("u", 2025), 3537, "fell by 3,537", 0)
check("employed drop 2009-25", tot("e", 2009) - tot("e", 2025), 2407, "It fell by 2,407, or 9%", 0)
check("employed drop % 2009-25", -pct(tot("e", 2009), tot("e", 2025)), 9, "It fell by 2,407, or 9%")
check("LF drop 2009-25", tot("lf", 2009) - tot("lf", 2025), 5944, "fell by 5,944, or 18%", 0)
check("LF drop % 2009-25", -pct(tot("lf", 2009), tot("lf", 2025)), 18, "fell by 5,944, or 18%")
check("employed drop % 1990-2025", -pct(tot("e", 1990), tot("e", 2025)), 32, "32% fewer people")
for y, lf, e in ((1990, 40340, 37091), (2009, 32367, 27525), (2025, 26423, 25118)):
    check(f"LF {y} (alt)", tot("lf", y), lf, f"{lf:,}", 0); check(f"employed {y} (alt)", tot("e", y), e, f"{e:,}", 0)
check("LAUS rate 1990 (alt)", rate(1990), 8.1, "8.1% in 1990", 0.05)
yrs = range(2010, 2026); sh = {y: 100 * L[(("51690", "e"), y)] / tot("e", y) for y in yrs}
check("city share employed 2015", sh[2015], 19, "jumps from 19% to 22%"); check("city share employed 2016", sh[2016], 22, "jumps from 19% to 22%")

# ---------- CES: fresh pull ----------
ces = {"CEU3231500001": "app", "CEU3231300001": "tex", "CEU3133700001": "fur", "CEU3000000001": "mfg"}
C = {}
for y0, y1 in ((1990, 2009), (2010, 2025)):
    j = requests.post("https://api.bls.gov/publicAPI/v2/timeseries/data/", timeout=120, json={
        "seriesid": list(ces), "startyear": str(y0), "endyear": str(y1), "annualaverage": True, "registrationkey": ENV["BLS_API_KEY"]}).json()
    for s in j["Results"]["series"]:
        for d in s["data"]:
            if d["period"] == "M13": C[(ces[s["seriesID"]], int(d["year"]))] = float(d["value"])
check("US apparel drop", -pct(C[("app", 1990)], C[("app", 2025)]), 91, "apparel jobs fell 91%")
check("US textile drop", -pct(C[("tex", 1990)], C[("tex", 2025)]), 83, "textile mill jobs fell 83%")
fpk = max(range(1990, 2026), key=lambda y: C[("fur", y)])
check("US furniture peak year", fpk, 2000, "from their peak in 2000", 0)
check("US furniture drop from peak", -pct(C[("fur", fpk)], C[("fur", 2025)]), 50, "50% from their peak in 2000")
check("US furniture drop 1990-2025", -pct(C[("fur", 1990)], C[("fur", 2025)]), 44, "Furniture jobs fell 44% from 1990 to 2025")
check("US all mfg drop", -pct(C[("mfg", 1990)], C[("mfg", 2025)]), 29, "fell 29% over the same years")
for k, y, v in (("app", 1990, 902.8), ("app", 2025, 79.0), ("tex", 1990, 491.8), ("tex", 2025, 82.0), ("fur", 1990, 601.7), ("fur", 2000, 680.1), ("fur", 2025, 337.8)):
    check(f"CES {k} {y} (alt)", C[(k, y)], v, f"{v} thousand", 0.05)


# ---------- BEA: csv module ----------
def bea(zname, member, fips, line):
    with zipfile.ZipFile(RAW / "bea" / zname) as Z:
        for r in csv.DictReader(io.TextIOWrapper(Z.open(member), encoding="latin1")):
            r = {k.strip(): v for k, v in r.items() if k}
            if r["GeoFIPS"].replace('"', "").strip() == fips and r["LineCode"].strip() == str(line):
                return {int(k): float(v) for k, v in r.items() if k.isdigit() and v.strip().replace(".", "").replace("-", "").isdigit()}


ms = bea("CAEMP25S.zip", "CAEMP25S_VA_1969_2000.csv", "51929", 400); ts = bea("CAEMP25S.zip", "CAEMP25S_VA_1969_2000.csv", "51929", 10)
mn = bea("CAEMP25N.zip", "CAEMP25N_VA_2001_2022.csv", "51929", 500); tn = bea("CAEMP25N.zip", "CAEMP25N_VA_2001_2022.csv", "51929", 10)
pk = max(ms, key=ms.get)
check("mfg peak year", pk, 1987, "the most in any year on record", 0)
check("mfg 1987", ms[1987], 28994, "In 1987, 28,994 jobs", 0)
check("mfg 2000", ms[2000], 15438, "By 2000 there were 15,438", 0)
check("mfg 2022", mn[2022], 5395, "by 2022 there were 5,395", 0)
check("mfg drop 1987-2022", -pct(ms[1987], mn[2022]), 81, "5,395, 81% fewer than in 1987")
check("all jobs 1990", ts[1990], 49408, "from 49,408 in 1990", 0)
check("all jobs 2022", tn[2022], 33334, "to 33,334 in 2022", 0)
check("all jobs drop", -pct(ts[1990], tn[2022]), 33, "a drop of 33%")
check("mfg 1969 (alt)", ms[1969], 23136, "23,136 in 1969", 0); check("mfg 1990 (alt)", ms[1990], 24880, "24,880 in 1990", 0)
check("other 1969 (alt)", ts[1969] - ms[1969], 16170, "16,170 in 1969", 0); check("other 2022 (alt)", tn[2022] - mn[2022], 27939, "27,939 in 2022", 0)
inc = {(f, l): bea("CAINC4.zip", "CAINC4__ALL_AREAS_1969_2025.csv", f, l) for f in ("51929", "00000") for l in (10, 30, 47, 50)}
sh = lambda f, l, y: 100 * inc[(f, l)][y] / inc[(f, 10)][y]
check("wages 1969", sh("51929", 50, 1969), 87, "made up 87% of personal income")
check("transfers 1969", sh("51929", 47, 1969), 6, "made up 6%")
cross = min(y for y in range(1969, 2026) if sh("51929", 47, y) > sh("51929", 50, y))
check("first year transfers > wages", cross, 2020, "In 2020, government payments passed wages for the first time", 0)
check("wages > transfers in 2024", float(sh("51929", 50, 2024) > sh("51929", 47, 2024)), 1, "wages were slightly higher in 2024", 0)
check("transfers 2025", sh("51929", 47, 2025), 40, "made up 40% of the area's income")
check("US transfers 2025", sh("00000", 47, 2025), 19, "compared with 19% for the country")
check("per capita % of US 2025", 100 * inc[("51929", 30)][2025] / inc[("00000", 30)][2025], 70, "Income per person was 70%")
for l, y, v in ((50, 1969, 87.0), (50, 1990, 64.9), (50, 2010, 40.4), (50, 2025, 37.5), (47, 1969, 5.7), (47, 1990, 14.2), (47, 2010, 33.4), (47, 2025, 40.0)):
    check(f"income line {l} {y} (alt)", sh("51929", l, y), v, f"{v}% in {y}", 0.05)

# ---------- population and components ----------
cc = pd.read_csv(RAW / "county_pop" / "cencounts.csv", dtype=str).set_index("fips")
num = lambda x: 0.0 if x in (".", "", None) or pd.isna(x) else float(x)
pop = {y: num(cc.loc["51089", f"pop{y}"]) + num(cc.loc["51690", f"pop{y}"]) for y in range(1900, 1991, 10)}
e = pd.read_csv(RAW / "county_pop" / "county_pop_2000_2020.csv", dtype=str); e["fips"] = e.fips.str.zfill(5)
for y in (2000, 2010, 2020): pop[y] = sum(float(e[(e.year == str(y)) & (e.fips == f)]["pop"].iloc[0]) for f in ("51089", "51690"))
check("pop 1900", pop[1900], 19265, "had 19,265 people in 1900", 0); check("pop 1950", pop[1950], 48470, "48,470 in 1950", 0)
check("pop peak 1980", pop[1980], 75803, "75,803 in 1980, the peak", 0); check("peak is max", max(pop, key=pop.get), 1980, "75,803 in 1980, the peak", 0)
check("pop 2020", pop[2020], 64433, "the count was 64,433", 0); check("pop drop from peak", -pct(pop[1980], pop[2020]), 15, "15% below the peak")
check("pop 2000 (alt)", pop[2000], 73346, "73,346 in 2000", 0)
comp = {}
for tag, f, ys in (("2000s", "co-est2009-alldata.csv", range(2000, 2010)), ("2010s", "co-est2020-alldata.csv", range(2010, 2021))):
    with open(RAW / "popest" / f, encoding="latin1") as fh:
        rr = [r for r in csv.DictReader(fh) if r["STATE"].zfill(2) == "51" and r["COUNTY"].zfill(3) in ("089", "690")]
    comp[tag] = {k: sum(int(r[f"{k}{y}"]) for r in rr for y in ys) for k in ("BIRTHS", "DEATHS", "DOMESTICMIG")}
check("net domestic 2000s", -comp["2000s"]["DOMESTICMIG"], 4700, "about 4,700 more people moved out", 50)
check("net domestic 2010s", -comp["2010s"]["DOMESTICMIG"], 2400, "the number was about 2,400", 50)
check("deaths > births 2000s", float(comp["2000s"]["DEATHS"] > comp["2000s"]["BIRTHS"]), 1, "In both decades, more people died than were born", 0)
check("deaths - births 2010s", comp["2010s"]["DEATHS"] - comp["2010s"]["BIRTHS"], 3182, "deaths outnumbered births by 3,182", 0)


# ---------- ACS: fresh Census API ----------
def acs(year, cells, geo, within=None, tracts=None):
    p = {"get": ",".join(cells), "for": geo, "key": ENV["CENSUS_API_KEY"]}
    if within: p["in"] = within
    r = requests.get(f"https://api.census.gov/data/{year}/acs/acs5", params=p, timeout=120).json()
    d = pd.DataFrame(r[1:], columns=r[0])
    if tracts: d = d[d.tract.isin(tracts)]; assert len(d) == len(tracts)
    return d[cells].astype(float).sum()


def tracts8(year, cells):
    return (acs(year, cells, "tract:*", "state:51 county:089", ["010100", "010800", "011000", "011200"])
            + acs(year, cells, "tract:*", "state:51 county:690", ["000100", "000200", "000300", "000400"]))


b = ["B23025_001E", "B23025_002E", "B23025_004E", "B23025_005E", "B23025_003E"]
t12, t24, u24 = tracts8(2012, b), tracts8(2024, b), acs(2024, b, "us:1")
ur = lambda d: 100 * d.B23025_005E / d.B23025_003E
check("tract unemp 2008-12", ur(t12), 15, "the survey put unemployment at 15%")
check("tract unemp 2020-24", ur(t24), 4, "it put the rate at 4%")
check("tract unemp 2020-24 exact", ur(t24), 3.6, "The tract unemployment rate for 2020-2024 is 3.6%", 0.05)
check("US unemp 2020-24", ur(u24), 5, "below the U.S. rate of 5%")
check("16+ drop", -pct(t12.B23025_001E, t24.B23025_001E), 13, "people 16 and older fell 13%")
check("LF drop tracts", -pct(t12.B23025_002E, t24.B23025_002E), 15, "the labor force fell 15%")
check("employed change tracts (about 3% down)", -pct(t12.B23025_004E, t24.B23025_004E), 3, "people working fell slightly, by about 3%", 0.6)
check("LFPR tracts", 100 * t24.B23025_002E / t24.B23025_001E, 51, "about 51% of people 16 and older")
check("EPOP tracts", 100 * t24.B23025_004E / t24.B23025_001E, 49, "about 49% are working")
check("LFPR US", 100 * u24.B23025_002E / u24.B23025_001E, 63, "those shares are 63% and 60%")
check("EPOP US", 100 * u24.B23025_004E / u24.B23025_001E, 60, "those shares are 63% and 60%")

c = ["C27007_006E", "C27007_007E", "C27007_016E", "C27007_017E", "B27010_018E", "B27010_020E", "B27010_033E", "B27010_034E", "B27010_036E", "B27010_050E",
     "B19051_001E", "B19051_002E", "B19055_001E", "B19055_002E", "B19056_001E", "B19056_002E", "B22003_001E", "B22003_002E"]
t, us = tracts8(2024, c), acs(2024, c, "us:1")
va, he, mv = acs(2024, c, "state:51"), acs(2024, c, "county:089", "state:51"), acs(2024, c, "county:690", "state:51")
med = lambda d: 100 * (d.C27007_007E + d.C27007_017E) / (d.C27007_006E + d.C27007_016E)
check("Medicaid 19-64 tracts", med(t), 34, "the eight tracts 34%"); check("Medicaid 19-64 city", med(mv), 31, "Martinsville city 31%")
check("Medicaid 19-64 Henry", med(he), 27, "Henry County 27%"); check("Medicaid 19-64 VA", med(va), 12, "Virginia 12%")
check("Medicaid 19-64 US", med(us), 16, "United States 16%"); check("Medicaid title", med(t), 34, "About 34% of working-age adults")
emp = lambda d: 100 * (d.B27010_020E + d.B27010_036E) / (d.B27010_018E + d.B27010_034E)
uni = lambda d: 100 * (d.B27010_033E + d.B27010_050E) / (d.B27010_018E + d.B27010_034E)
check("employer only tracts", emp(t), 38, "38% of people ages 19 to 64 have health coverage only through an employer")
check("employer only US", emp(us), 57, "compared with 57% nationwide"); check("uninsured tracts", uni(t), 13, "Another 13% have no health insurance")
hh = lambda d, k: 100 * d[f"{k}_002E"] / d[f"{k}_001E"]
check("earnings hh tracts", hh(t, "B19051"), 64, "64% of households have income from work"); check("earnings hh US", hh(us, "B19051"), 77, "compared with 77% nationwide")
check("SS hh tracts", hh(t, "B19055"), 39, "39% get Social Security"); check("SS hh US", hh(us, "B19055"), 31, "compared with 31%")
check("SSI hh tracts", hh(t, "B19056"), 9, "About 9% get Supplemental"); check("SSI hh US", hh(us, "B19056"), 5, "compared with 5%")
check("SNAP hh tracts", hh(t, "B22003"), 24, "24% get SNAP food aid"); check("SNAP hh US", hh(us, "B22003"), 12, "compared with 12% (")

# ---------- CHR life expectancy ----------
with open(RAW / "chr/analytic_supplement_20260325.csv", encoding="latin1") as fh:
    R = list(csv.DictReader(fh))
le = {r["fipscode"]: float(r["v147_rawvalue"]) for r in R if r.get("v147_rawvalue") not in ("", None) and re.fullmatch(r"[\d.]+", r["v147_rawvalue"])}
cty = {k: v for k, v in le.items() if not k.endswith("000")}
vaq = sorted((v, k) for k, v in cty.items() if k.startswith("51"))
check("Martinsville LE", le["51690"], 66.6, "Martinsville at 66.6 years", 0.05)
check("Martinsville VA rank", [k for v, k in vaq].index("51690") + 1, 3, "third lowest of Virginia's 133", 0)
check("VA count", len(vaq), 133, "Virginia's 133 counties and cities", 0)
check("VA lowest two", float({k for v, k in vaq[:2]} == {"51730", "51720"}), 1, "after Petersburg and Norton", 0)
check("Martinsville US pct lower", 100 * sum(v < le["51690"] for v in cty.values()) / len(cty), 1, "Only about 1% of U.S. counties were lower")
check("US county count", len(cty), 3066, "3,066 U.S. counties", 0)
check("Henry LE", le["51089"], 71.2, "life expectancy was 71.2 years", 0.05)
check("VA LE", le["51000"], 77.8, "Virginia's figure was 77.8", 0.05); check("US LE", le["00000"], 77.6, "the country's was 77.6", 0.05)

# ---------- series outputs (tied out from NHGIS in 79_spotlight_tieout.py) ----------
H = pd.read_csv(A / "history_final.csv"); H = H[H.cand_id == "T05"]
hv = lambda m, y: float(H[(H.measure == m) & (H.year == y)].value.iloc[0])
for y, v in (("1980", 32700), ("1990", 29949), ("2000", 29543), ("2010", 26358), ("2020-2024", 23837)):
    check(f"tract pop {y}", hv("population", y), v, f"{v:,}", 0.5)
check("tract pop drop since 1980", -pct(hv("population", "1980"), hv("population", "2020-2024")), 27, "27% fewer people than in 1980")
check("about 23,800 people", hv("population", "2020-2024"), 23800, "About 23,800 people live there", 50)
B = pd.read_csv(A / "below200.csv"); bv = lambda a, y: float(B[(B.area == a) & (B.year == y)].value.iloc[0])
check("below200 1990", bv("T05", "1990"), 40, "In 1990, 40% of people"); check("below200 2020-24", bv("T05", "2020-2024"), 56, "By 2020-2024, it was 56%")
check("US below200 1990", bv("US", "1990"), 31, "went from 31% to 28%"); check("US below200 2020-24", bv("US", "2020-2024"), 28, "went from 31% to 28%")
check("below200 2000 (alt)", bv("T05", "2000"), 44, "44% in 2000"); check("below200 2008-12 (alt)", bv("T05", "2008-2012"), 55, "55% in 2008-2012")
check("vacancy 1990 (alt)", hv("vacancy_rate", "1990"), 7, "7% in 1990"); check("vacancy 2000 (alt)", hv("vacancy_rate", "2000"), 9, "9% in 2000")
check("vacancy 2010 (alt)", hv("vacancy_rate", "2010"), 15, "15% in 2010"); check("vacancy 2020-24 (alt)", hv("vacancy_rate", "2020-2024"), 19, "19% in 2020-2024")
check("vacancy 2020 census", hv("vacancy_rate", "2020"), 16, "The 2020 census count was 16%")
check("USALEEP fit", 100 * float(H[H.measure == "life_expectancy"].fit.iloc[0]), 87, "holding 87% of the 2010 population")
K = pd.read_csv(A / "key_measures.csv"); K = K[K.cand_id == "T05"].set_index("measure")
check("median income", K.loc["Median household income", "value"], 43100, "about $43,100", 50)
check("income % of US", 100 * K.loc["Median household income", "value"] / K.loc["Median household income", "us_value"], 53, "53% of the U.S. figure")
for m, v, w in (("Fair or poor health (%)", 33, 20), ("High blood pressure (%)", 48, 34)):
    check(m, K.loc[m, "value"], v, f"{v}% of adults" if "Fair" in m else f"{v}% have high blood pressure"); check(m + " US", K.loc[m, "us_value"], w, f"compared with {w}%")
check("diabetes (alt)", K.loc["Diabetes (%)", "value"], 21, "the eight tracts 21%")
check("tract LE (table)", K.loc["Life expectancy (years)", "value"], 73.0, "73.0 vs. 78.7", 0.05)

for m, txt in (("Median household income", "$43,100 vs. $80,700"), ("Poverty rate (%)", "people in poverty 24% vs. 12%"),
               ("Households on SNAP (%)", "households on SNAP 24% vs. 12%"), ("Homes vacant (%)", "homes vacant 19% vs. 10%"),
               ("Frequent mental distress (%)", "frequent mental distress 20% vs. 17%"), ("Unemployment rate (%)", "unemployment 4% vs. 5%"),
               ("Diabetes (%)", "diabetes 21% vs. 12%"), ("High blood pressure (%)", "high blood pressure 48% vs. 34%"),
               ("Fair or poor health (%)", "fair or poor health 33% vs. 20%"), ("Life expectancy (years)", "73.0 vs. 78.7 years")):
    a, b = [float(x.replace(",", "")) for x in re.findall(r"[\d,]+\.?\d*", txt.split(" vs. ")[0])[-1:] + re.findall(r"[\d,]+\.?\d*", txt.split(" vs. ")[1])[:1]]
    tol = 50 if a > 1000 else 0.5 if "73.0" not in txt else 0.05
    check(f"table {m}", K.loc[m, "value"], a, txt, tol); check(f"table {m} US", K.loc[m, "us_value"], b, txt, tol)
E = pd.read_csv(A / "epop_martinsville.csv").set_index(["period", "area"]); Q = pd.read_csv(A / "coverage_supports_martinsville.csv").set_index(["area", "measure"])
check("tract unemp MOE (99ic output)", E.loc[("2020-2024", "The 8 tracts"), "unemp_moe"], 1.8, "plus or minus 1.8 points", 0.05)
check("Medicaid MOE (99ig output)", Q.loc[("The 8 tracts", "medicaid_19_64_pct"), "moe_pts"], 4, "margin of error of about 4 points")

# ---------- why-check edits (2026-12-09): new numbers, from the 99ii, 99ik and 99il outputs and the fresh LAUS pull ----------
r02 = 100 * tot("u", 2002) / tot("lf", 2002)
check("LAUS 2002 combined rate (fresh)", r02, 10.5, "reached 10.5%, compared with 5.8% for the country", 0.05)
check("LAUS 2002 U.S. rate (fresh)", L[(("us", "r"), 2002)], 5.8, "reached 10.5%, compared with 5.8% for the country", 0.05)
jb = pd.read_csv(A / "jobs_martinsville.csv").set_index("year")
check("factory jobs 1987-1993 (BEA)", -pct(jb.manufacturing[1987], jb.manufacturing[1993]), 23, "Factory jobs fell 23% from 1987 to 1993")
W = pd.read_csv(A / "why_martinsville.csv"); w = lambda g, y, m: float(W[(W.geography.str.startswith(g)) & (W.year.astype(str) == str(y)) & (W.measure == m)].value.iloc[0])
H_ = "Henry County + Martinsville (BEA"
check("2020 transfers w/o pandemic lines", w(H_, 2020, "transfers_pct_PI_drop_all_2400_2700"), 37.4, "government payments were 37.4% of 2020 income", 0.05)
check("2020 wages w/o pandemic lines", w(H_, 2020, "wages_pct_PI_drop_all_2400_2700"), 38.6, "and wages 38.6%", 0.05)
check("wages ahead 1969 (pts)", -w(H_, 1969, "transfers_minus_wages_pts"), 81, "wages were 81 percentage points ahead")
check("wages ahead 2019 (pts)", -w(H_, 2019, "transfers_minus_wages_pts"), 3, "and in 2019, 3 points")
check("U.S. transfers 1969", w("United States", 1969, "transfers_pct_of_personal_income"), 8, "government payments made up 8% of income in 1969 and 19% in 2025")
check("U.S. transfers 2025", w("United States", 2025, "transfers_pct_of_personal_income"), 19, "government payments made up 8% of income in 1969 and 19% in 2025")
AG = pd.read_csv(A / "age_martinsville.csv").set_index("year")
check("25-54 peak year", AG.age_25_54.idxmax(), 1995, "People ages 25 to 54 peaked at 32,259 in 1995", 0)
check("25-54 peak", AG.age_25_54.max(), 32259, "People ages 25 to 54 peaked at 32,259 in 1995", 0)
check("25-54 2024", AG.age_25_54[2024], 20968, "By 2024 there were 20,968, 35% fewer", 0)
check("25-54 change", -pct(AG.age_25_54.max(), AG.age_25_54[2024]), 35, "By 2024 there were 20,968, 35% fewer")
check("65+ 1969", AG.age_65_plus[1969], 4085, "People 65 and older rose from 4,085 in 1969 to 14,945 in 2024", 0)
check("65+ 2024", AG.age_65_plus[2024], 14945, "People 65 and older rose from 4,085 in 1969 to 14,945 in 2024", 0)
check("65+ share 1969", AG.share_65_plus[1969], 6, "from 6% of residents to 24%")
check("65+ share 2024", AG.share_65_plus[2024], 24, "from 6% of residents to 24%")
MD = pd.read_csv(A / "medicare_duals_martinsville.csv"); md = lambda a, m: float(MD[(MD.area == a) & (MD.measure == m)].value.iloc[0])
MH = "Martinsville + Henry"
check("CMS Medicare 2025", md(MH, "cms_tot_benes"), 19100, "about 19,100 people in Martinsville and Henry County together had Medicare", 50)
check("CMS Medicare share", md(MH, "cms_medicare_pct_of_population"), 30, "about 30% of residents")
for g, v in (("Virginia", 20), ("United States", 20)):
    check(f"CMS Medicare share {g}", md(g, "cms_medicare_pct_of_population"), v, "compared with about 20% for Virginia and the country", 0.6)
check("duals 2025", md(MH, "cms_dual_tot_benes"), 4000, "About 4,000 of them, or 21%", 50)
check("dual share", md(MH, "cms_dual_pct_of_medicare"), 21, "About 4,000 of them, or 21%")
check("dual share VA", md("Virginia", "cms_dual_pct_of_medicare"), 12, "compared with 12% statewide and 17% nationwide")
check("dual share US", md("United States", "cms_dual_pct_of_medicare"), 17, "compared with 12% statewide and 17% nationwide")
check("full duals", md(MH, "cms_full_dual_tot_benes"), 2400, "For about 2,400 of them", 50)
check("partial duals", md(MH, "cms_part_dual_tot_benes"), 1600, "For about 1,600", 50)
check("tract Medicare share (ACS)", md("The 8 tracts", "medicare_pct_all_people"), 26, "puts the share of people with Medicare at 26%, compared with 18% nationwide")
check("U.S. Medicare share (ACS)", md("United States", "medicare_pct_all_people"), 18, "puts the share of people with Medicare at 26%, compared with 18% nationwide")

# ---------- care jobs (edits 17-19, 2026-12-09): 99im output ----------
CJ = pd.read_csv(A / "care_jobs_martinsville.csv"); cj = lambda g, y, m: float(CJ[(CJ.geography == g) & (CJ.year == y) & (CJ.measure == m)].value.iloc[0])
MHc, RGc = "Martinsville + Henry County", "Southwest Virginia nonmetropolitan area (OEWS 5100001)"
check("62412 jobs 2007", cj(MHc, 2007, "qcew_private_62412_employment"), 72, "rose from 72 in 2007 to 1,215 in 2025, 6% of private jobs", 0)
check("62412 jobs 2025", cj(MHc, 2025, "qcew_private_62412_employment"), 1215, "rose from 72 in 2007 to 1,215 in 2025, 6% of private jobs", 0)
check("62412 share 2025", cj(MHc, 2025, "qcew_private_62412_pct_of_private_employment"), 6, "rose from 72 in 2007 to 1,215 in 2025, 6% of private jobs")
check("62412 share VA", cj("Virginia", 2025, "qcew_private_62412_pct_of_private_employment"), 1, "That share was 1% in Virginia and 2% in the U.S.")
check("62412 share US", cj("United States", 2025, "qcew_private_62412_pct_of_private_employment"), 2, "That share was 1% in Virginia and 2% in the U.S.")
check("62412 pay 2025", cj(MHc, 2025, "qcew_private_62412_avg_annual_pay"), 28344, "These jobs paid an average of $28,344 in 2025", 0)
check("mfg pay 2025", cj(MHc, 2025, "qcew_private_31-33_avg_annual_pay"), 55838, "average factory pay here of $55,838", 0)
check("62412 pay about half", 100 * cj(MHc, 2025, "qcew_private_62412_avg_annual_pay") / cj(MHc, 2025, "qcew_private_31-33_avg_annual_pay"), 50, "about half the average factory pay", 2)
check("OEWS region share of people", cj(RGc, 2025, "pct_of_population_in_martinsville_plus_henry"), 18, "Martinsville and Henry County hold 18% of its people")
for g, mm, vv in ((RGc, "", 34), ("Virginia", "", 17), ("United States", "_derived", 28)):
    check(f"aides per 1,000 {g[:20]}", cj(g, 2025, "oews_home_health_and_personal_care_aides_employment_per_1000_jobs" + mm), vv,
          f"for every 1,000 jobs, May 2025", 0.5)
check("aide median pay", cj(RGc, 2025, "oews_home_health_and_personal_care_aides_annual_median_wage"), 27780, "earned $27,780 a year in May 2025", 0)
check("aide vs production gap", cj(RGc, 2025, "oews_production_occupations_annual_median_wage") - cj(RGc, 2025, "oews_home_health_and_personal_care_aides_annual_median_wage"),
      17180, "$17,180 less than the median factory production worker", 0)
check("aide 38% less (chart title)", 100 * (1 - cj(RGc, 2025, "oews_home_health_and_personal_care_aides_annual_median_wage") / cj(RGc, 2025, "oews_production_occupations_annual_median_wage")),
      38, "Home health aides here earn 38% less than factory workers")
check("production median (chart)", cj(RGc, 2025, "oews_production_occupations_annual_median_wage"), 44960, "$44,960 for factory production workers", 0)
check("aide median VA", cj("Virginia", 2025, "oews_home_health_and_personal_care_aides_annual_median_wage"), 30300, "$30,300 in Virginia", 0)
check("aide median US", cj("United States", 2025, "oews_home_health_and_personal_care_aides_annual_median_wage"), 35800, "$35,800 in the U.S.", 0)
check("region aides count (alt)", cj(RGc, 2025, "oews_home_health_and_personal_care_aides_employment"), 3950, "The region had about 3,950 aides", 0)
check("nursing homes", cj(MHc, 2026, "cms_nursing_homes"), 4, "four nursing homes with 592 beds", 0)
check("beds", cj(MHc, 2026, "cms_certified_beds"), 592, "four nursing homes with 592 beds", 0)
check("beds per 1,000 65+", cj(MHc, 2026, "cms_certified_beds_per_1000_age65plus"), 37, "37 beds for every 1,000 residents 65 and older")
check("beds per 1,000 65+ VA", cj("Virginia", 2026, "cms_certified_beds_per_1000_age65plus"), 20, "Virginia has 20 per 1,000.")
check("occupancy", cj(MHc, 2026, "cms_occupancy_pct"), 70, "About 70% of the beds here were filled, compared with 87% statewide")
check("occupancy VA", cj("Virginia", 2026, "cms_occupancy_pct"), 87, "About 70% of the beds here were filled, compared with 87% statewide")

# ---------- heyday employers (2026-12-10): fact present in the saved source text and in the post ----------
SRC = A / "sourced/martinsville_context"
def srcfact(item, fname, src_text, post_text):
    t = re.sub(r"\s+", " ", (SRC / fname).read_text())
    ok = src_text in t and post_text in POST
    rows.append(dict(item=item, computed=1.0 if src_text in t else 0.0, shown=1, text=post_text, in_post=post_text in POST, ok=ok))
srcfact("American plant 1906-2010", "CardinalNews_2025-09-29_AmericanOfMartinsville_Plant10.txt", "The plant opened in 1906 and closed in 2010", "opened in 1906 and closed in 2010")
srcfact("Marshall Field mill 1916", "EdWeek_2002-11-13_ASmallWorld_HenryCounty.txt", "Marshall Field, who in 1916 started to build a mill on a rough stretch of land along the Smith River", "In 1916, Marshall Field started building a mill on the Smith River")
srcfact("Fieldcrest towels", "EdWeek_2002-11-13_ASmallWorld_HenryCounty.txt", "would later become Fieldcrest Cannon, began churning out towels", "It made towels and later became Fieldcrest Cannon")
srcfact("Tultex 1937", "RoanokeTimes_1996-02-04_TultexTale.txt", "founded in 1937", "sweatshirt maker founded in 1937")
srcfact("Bassett 3,500 at 10 plants 1974", "MHCHistoricalSociety_LookingBack_Oct28.txt", "50 years ago – 1974 Bassett Furniture Industries employed 3,500 at 10 manufacturing plants in Martinsville and Henry County", "In 1974, it employed 3,500 people at 10 plants in Martinsville and Henry County")
srcfact("DuPont 4,600 largest", "RoanokeTimes_1996-06-27_DuPontPlantInDanger.txt", "largest work force ever at the plant totaled 4,600 people about 20 years ago", "the plant employed 4,600 people")

# ---------- U.S. clothing prices, chart 06b-prices (2026-12-10): fresh BLS pull ----------
cp = {}
for y0, y1 in ((1990, 2009), (2010, 2025)):
    j = requests.post("https://api.bls.gov/publicAPI/v2/timeseries/data/", timeout=120, json={
        "seriesid": ["CUUR0000SAA", "CUUR0000SA0"], "startyear": str(y0), "endyear": str(y1), "annualaverage": True, "registrationkey": ENV["BLS_API_KEY"]}).json()
    for s_ in j["Results"]["series"]:
        for d in s_["data"]:
            if d["period"] == "M13": cp[(s_["seriesID"], int(d["year"]))] = float(d["value"])
ix = lambda sid, y: 100 * cp[(sid, y)] / cp[(sid, 1990)]
check("clothing prices +6% 1990-2025", pct(cp[("CUUR0000SAA", 1990)], cp[("CUUR0000SAA", 2025)]), 6, "U.S. prices for clothing rose 6%")
check("all prices +146% 1990-2025", pct(cp[("CUUR0000SA0", 1990)], cp[("CUUR0000SA0", 2025)]), 146, "prices for all goods and services rose 146%")
check("clothing high 1993 (alt)", ix("CUUR0000SAA", 1993), 108, "a high of 108 in 1993")
check("clothing 2025 (alt)", ix("CUUR0000SAA", 2025), 106, "106 in 2025")
check("all prices 2000 (alt)", ix("CUUR0000SA0", 2000), 132, "132 in 2000")
check("all prices 2025 (alt)", ix("CUUR0000SA0", 2025), 246, "246 in 2025")

# ---------- coverage: numbers in the body that no check covers ----------
body = POST.split("::: blurb")[1].split(":::", 1)[1]
body = re.sub(r"\]\([^)]*\)", "]", body)  # drop link URLs
covered = " ".join(r["text"] for r in rows)
nums = sorted(set(re.findall(r"\$?\d[\d,]*\.?\d*%?", body)))
skip = {str(y) for y in range(1900, 2031)}
loose = [n for n in nums if n.strip("$%") not in skip and n not in covered and n.rstrip(".") not in covered]
out = pd.DataFrame(rows); out.to_csv(A / "tieout_martinsville.csv", index=False)
pd.set_option("display.width", 250); pd.set_option("display.max_colwidth", 70)
print(out[~out.ok].to_string() if (~out.ok).any() else "")
print(f"{out.ok.sum()} of {len(out)} pass")
print("numbers in the post not covered by a check:", loose)
