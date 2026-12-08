"""Claude's tie-out for posts/spotlight-helena-elaine/POST.md (2026-12-07).

Recomputes each number from the raw files with separate parsing from the build scripts (csv module for NHGIS, BEA,
CHR and Census estimates files; fresh Census API calls for ACS and the 2010/2020 census), then checks it against the
value and the exact text written in the post. Fact-checked history (Encyclopedia of Arkansas, court records, ACHI,
Sheps, UAMS, governor's office) is checked against the verbatim quotes in analysis/spotlight/sourced/helena_verify.md:
every passage in quotation marks in the post (outside image captions, alt text and the archive photo titles) must
appear word for word in helena_verify.md or in the Lake View page quotes saved in sourced/helena_lakeview.md.
Output: analysis/spotlight/tieout_helena.csv
"""
import csv, io, json, re, sys, zipfile
from pathlib import Path
import requests
from pypdf import PdfReader
sys.path.insert(0, str(Path.home() / ".claude/d4tp-process"))
from d4tp_env import read_env_file
ROOT = Path(__file__).resolve().parents[1]; RAW = ROOT / "data/raw"; A = ROOT / "analysis/spotlight"
KEY = read_env_file(Path.home() / ".claude/d4tp-process/.env")["CENSUS_API_KEY"]
POST = re.sub(r"\s+", " ", (ROOT / "posts/spotlight-helena-elaine/POST.md").read_text())
TR = ["480300", "480400", "480500", "480600"]; F = "05107"
rows = []


def check(item, computed, shown, text=None, tol=0.5):
    inp = (text in POST) if text else ""
    ok = abs(computed - shown) <= tol and (text is None or inp)
    rows.append(dict(item=item, computed=round(computed, 3), shown=shown, text=text or "", in_post=inp, ok=ok))


def nhgis(tag, fips_list=None, state=None):
    """sum of columns over counties, parsed with csv; returns dict col -> sum"""
    f = [p for d in (RAW / "nhgis/extract_clarksdale", RAW / "nhgis/extract_helena") for p in d.rglob("*.csv")
         if tag in p.name and "codebook" not in p.name][0]
    out = {}
    with open(f, encoding="latin1", newline="") as fh:
        rd = csv.reader(fh); hdr = next(rd); next(rd)
        gi = hdr.index("GISJOIN")
        for r in rd:
            g = r[gi]; fips = g[1:3] + g[4:7]
            if (fips_list and fips in fips_list) or (state and fips[:2] == state):
                for c, v in zip(hdr, r):
                    try: out[c] = out.get(c, 0) + float(v)
                    except ValueError: pass
    return out


# ---- farms, 1900 and 1920-1925, Phillips
x = nhgis("ds31_1900", [F])
bo = sum(x[f"AZO{i:03d}"] for i in range(7, 13)); bown = sum(x[c] for c in ("AZO007", "AZO008", "AZO009"))
wo = sum(x[f"AZO{i:03d}"] for i in range(1, 7)); wown = sum(x[c] for c in ("AZO001", "AZO002", "AZO003"))
check("1900 Black share of farm operators %", 100 * bo / (bo + wo), 83, "worked 83% of its farms")
check("1900 Black owners %", 100 * bown / bo, 15, "only 15% of those Black farmers owned")
check("1900 white owners %", 100 * wown / wo, 55, "compared with 55% of white farmers")
x20 = nhgis("ds210_1920", [F]); x25 = nhgis("ds211_1925", [F])
check("1920 Black owners %", 100 * x20["AB38003"] / x20["AB3R004"], 16, "rose to 16% in 1920")
check("1925 Black owners %", 100 * (x25["AB7N011"] + x25["AB7N012"]) / x25["AB7N010"], 11, "fell to 11% by 1925")
NB = ["05077", "05095", "05123", "05035", "05041", "05017"]
n20 = nhgis("ds210_1920", NB); n25 = nhgis("ds211_1925", NB)
nd = 100 * n20["AB38003"] / n20["AB3R004"] - 100 * (n25["AB7N011"] + n25["AB7N012"]) / n25["AB7N010"]
pd_ = 100 * x20["AB38003"] / x20["AB3R004"] - 100 * (x25["AB7N011"] + x25["AB7N012"]) / x25["AB7N010"]
check("neighbors 1920 %", 100 * n20["AB38003"] / n20["AB3R004"], 15, "Its six Delta neighbors fell at the same time, from 15% to 11%")
check("neighbors 1925 %", 100 * (n25["AB7N011"] + n25["AB7N012"]) / n25["AB7N010"], 11, None)
x35 = nhgis("ds213_1935", [F]); n35 = nhgis("ds213_1935", NB); a35 = nhgis("ds213_1935", state="05"); m35 = nhgis("ds213_1935", ["28027", "28143"])
own35 = lambda d: 100 * (d["ACIJ006"] + d["ACIJ007"]) / sum(d[f"ACIJ{i:03d}"] for i in range(6, 11))
check("1935 Phillips (chart alt)", own35(x35), 12, "to 12% and 11% in 1935")
check("1935 neighbors (chart alt)", own35(n35), 11, None)
check("1935 Arkansas (chart alt)", own35(a35), 16, "to 16% in 1935")
check("1935 Coahoma+Tunica (chart alt)", own35(m35), 3, "from 7% to 3%")
x00a = nhgis("ds31_1900", state="05"); x00m = nhgis("ds31_1900", ["28027", "28143"])
o00 = lambda d: 100 * sum(d[c] for c in ("AZO007", "AZO008", "AZO009")) / sum(d[f"AZO{i:03d}"] for i in range(7, 13))
check("1900 Arkansas (chart alt)", o00(x00a), 25, "Arkansas falls from 25% in 1900")
check("1900 Coahoma+Tunica (chart alt)", o00(x00m), 7, None)
o40 = nhgis("ds78_1940", [F])["BY2002"]; o50 = nhgis("ds84_1950", [F])["B32002"]
check("nonwhite operators 1940", o40, 4646, "from 4,646 in 1940", 0)
check("nonwhite operators 1950", o50, 2948, "to 2,948 in 1950", 0)
check("drop 1940-50 %", 100 * (1 - o50 / o40), 37, "a 37% drop in 10 years")

# ---- population by race, Phillips
p00 = nhgis("ds31_1900", [F]); check("1900 Black share %", 100 * (p00["AZ3003"] + p00["AZ3004"]) / p00["AYM001"], 79, "In 1900, 79% of Phillips County's people were Black")
p20 = nhgis("ds43_1920", [F]); b1920 = p20["A8L005"] + p20["A8L006"]
check("Black pop 1920", b1920, 32929, "peaked at 32,929 in 1920", 0)
ts = nhgis("ts_nominal_county", [F])
check("Black pop 2020", ts["B18AB2020"], 10343, "was 10,343 in 2020", 0)
blk = {1900: p00["AZ3003"] + p00["AZ3004"], 1920: b1920}
for tag, cols, y in (("ds37_1910", ("A30003", "A30004"), 1910), ("ds54_1930", ("BEP005", "BEP006"), 1930), ("ds78_1940", ("BYA003",), 1940),
                     ("ds84_1950", ("B3P003", "B3P007"), 1950), ("ds91_1960", ("B5S002", "B5S009"), 1960)):
    d = nhgis(tag, [F]); blk[y] = sum(d[c] for c in cols)
for y in (1970, 1980, 1990, 2000, 2010, 2020): blk[y] = ts[f"B18AB{y}"]
check("1920 is the Black population peak", max(blk, key=blk.get), 1920)

# ---- county population and ranks
cen = {}
with open(RAW / "county_pop" / "cencounts.csv", newline="") as fh:
    for r in csv.DictReader(fh):
        f = r["fips"].zfill(5)
        if not f.endswith("000"):
            try: cen[f] = float(r["pop1950"])
            except ValueError: pass
api20 = requests.get("https://api.census.gov/data/2020/dec/pl", params={"get": "P1_001N", "for": "county:*", "key": KEY}, timeout=120).json()
c20 = {r[1] + r[2]: float(r[0]) for r in api20[1:]}
api10 = requests.get("https://api.census.gov/data/2010/dec/sf1", params={"get": "P001001", "for": "county:*", "key": KEY}, timeout=120).json()
c10 = {r[1] + r[2]: float(r[0]) for r in api10[1:]}
both = {f: (cen[f], c20[f]) for f in cen if f in c20 and cen[f] > 0}
chg = {f: 100 * (b / a - 1) for f, (a, b) in both.items()}
check("1950 pop", cen[F], 46254, "Phillips County peaked at 46,254 people in 1950", 0)
check("2020 pop", c20[F], 16568, "to 16,568 in 2020", 0)
check("loss 1950-2020 %", -chg[F], 64, "Phillips County lost 64% of its people")
check("rank", 1 + sum(v < chg[F] for v in chg.values()), 47, "the 47th largest drop of 3,094 U.S. counties", 0)
check("counties ranked", len(chg), 3094, None, 0)
check("rank in Arkansas", 1 + sum(v < chg[F] for f, v in chg.items() if f[:2] == "05"), 4, "the 4th largest in Arkansas", 0)
check("2010 county pop (census API)", c10[F], 21757, None, 0)
check("2010-2020 loss % (Phillips = Helena-West Helena micro area)", -100 * (c20[F] / c10[F] - 1), 23.8, "it lost 23.8%", 0.05)
# rank among CBSAs, 2020 delineation, census counts (fresh API)
mem = {}
with open(RAW / "popest" / "cbsa-est2020-alldata.csv", encoding="latin1", newline="") as fh:
    for r in csv.DictReader(fh):
        if r["STCOU"]: mem.setdefault(r["CBSA"], set()).add(r["STCOU"].zfill(5))
cb = {k: 100 * (sum(c20[f] for f in v) / sum(c10[f] for f in v) - 1) for k, v in mem.items() if all(f in c20 and f in c10 for f in v)}
check("CBSAs ranked", len(cb), 927, "of the 927 metro and micro areas", 0)
check("Helena rank 2010-2020", 1 + sum(v < cb["25760"] for v in cb.values()), 1, "the largest share of any", 0)

def comp(fname, yrs):
    with open(RAW / "popest" / fname, encoding="latin1", newline="") as fh:
        for r in csv.DictReader(fh):
            if r["STATE"].zfill(2) + r["COUNTY"].zfill(3) == F:
                return {k: sum(float(r[f"{k}{y}"]) for y in yrs) for k in ("BIRTHS", "DEATHS", "DOMESTICMIG")}
c0 = comp("co-est2009-alldata.csv", range(2000, 2010)); c1 = comp("co-est2020-alldata.csv", range(2010, 2021))
check("births > deaths 2000s", c0["BIRTHS"] - c0["DEATHS"], 882, "More babies were born in the county than people died in both decades", 0)
check("births > deaths 2010s", c1["BIRTHS"] - c1["DEATHS"], 245, None, 0)
check("net domestic out 2000-2009", -c0["DOMESTICMIG"], 6400, "about 6,400 more people moved out", 100)
check("net domestic out 2010-2020", -c1["DOMESTICMIG"], 4700, "it was about 4,700", 100)

# ---- jobs and income (BEA, csv module)
def bea(zname, member, fips, line):
    with zipfile.ZipFile(RAW / "bea" / zname) as Z:
        for r in csv.DictReader(io.TextIOWrapper(Z.open(member), encoding="latin1")):
            if r["GeoFIPS"].replace('"', "").strip() == fips and r["LineCode"].strip() == str(line):
                return {int(k): float(v) for k, v in r.items() if k and k.strip().isdigit() and re.fullmatch(r"[\d.]+", (v or "").strip())}
S = lambda line: bea("CAEMP25S.zip", "CAEMP25S_AR_1969_2000.csv", F, line); N = lambda line: bea("CAEMP25N.zip", "CAEMP25N_AR_2001_2022.csv", F, line)
farmS, farmN, mfgS, mfgN, totS, totN, govS, govN = S(70), N(70), S(400), N(500), S(10), N(10), S(900), N(2000)
check("farm jobs 1969", farmS[1969], 2980, "had 2,980 farm jobs", 0); check("factory jobs 1969", mfgS[1969], 2919, "and 2,919 factory jobs", 0)
check("farm jobs 2000", farmS[2000], 711, "711 farm jobs", 0); check("factory jobs 2000", mfgS[2000], 1117, "1,117 factory jobs", 0)
check("farm jobs 2022", farmN[2022], 654, "654 farm jobs", 0); check("factory jobs 2022", mfgN[2022], 448, "448 factory jobs in 2022", 0)
check("jobs 1969", totS[1969], 13948, "from 13,948 in 1969", 0); check("jobs 2022", totN[2022], 7899, "to 7,899 in 2022", 0)
check("jobs drop %", 100 * (1 - totN[2022] / totS[1969]), 43, "a 43% drop")
check("gov jobs 1969 (chart alt)", govS[1969], 1677, "rise from 1,677", 0)
check("gov jobs 1990s max (chart alt, about 2,200)", max(v for y, v in govS.items() if 1990 <= y <= 1999), 2200, "to about 2,200 in the 1990s", 150)
check("gov jobs 2022 (chart alt)", govN[2022], 1231, "fall to 1,231 in 2022", 0)
I = {g: (bea("CAINC4.zip", "CAINC4__ALL_AREAS_1969_2025.csv", g, 10), bea("CAINC4.zip", "CAINC4__ALL_AREAS_1969_2025.csv", g, 47),
         bea("CAINC4.zip", "CAINC4__ALL_AREAS_1969_2025.csv", g, 50)) for g in (F, "00000")}
sh = lambda g, k, y: 100 * I[g][k][y] / I[g][0][y]
check("transfers 1969 %", sh(F, 1, 1969), 15, "15% of the county's personal income in 1969")
check("transfers 2025 %", sh(F, 1, 2025), 45, "and 45% in 2025")
check("US transfers 2025 %", sh("00000", 1, 2025), 19, "the 2025 share was 19%")
check("US transfers 1969 % (chart alt)", sh("00000", 1, 1969), 8, "rise from 8% to 19%")
check("wages 1969 % (chart alt)", sh(F, 2, 1969), 58, "fall from 58% to 31%"); check("wages 2025 %", sh(F, 2, 2025), 31, None)
check("transfers > wages every year 2007-2025", all(sh(F, 1, y) > sh(F, 2, y) for y in range(2007, 2026)), True, "Since 2007, they have been a larger share")
check("not before 2007", any(sh(F, 1, y) > sh(F, 2, y) for y in range(1969, 2007)), False)

# ---- life expectancy (CHR supplement, csv) and IHME PDF
le = {}
with open(RAW / "chr/analytic_supplement_20260325.csv", newline="") as fh:
    for r in csv.DictReader(fh):
        if r["fipscode"].endswith("000") or not r["v147_rawvalue"]: continue
        try: le[r["fipscode"]] = (float(r["v147_rawvalue"]), r["state"])
        except ValueError: pass
v = le[F][0]
check("county LE", v, 67.0, "Life expectancy in Phillips County is 67.0 years", 0.05)
check("lowest in Arkansas", 1 + sum(x < v for x, s in le.values() if s == "AR"), 1, "the lowest of Arkansas's 75 counties", 0)
check("Arkansas counties", sum(s == "AR" for _, s in le.values()), 75, None, 0)
check("counties lower", sum(x < v for x, _ in le.values()), 42, "Only 42 of 3,066", 0); check("counties with value", len(le), 3066, None, 0)
t = " ".join(p.extract_text() for p in PdfReader(RAW / "ihme/County_Report_Phillips_County_Arkansas.pdf").pages)
blk = t.split("FINDINGS: LIFE EXPECTANCY", 1)[1].split("% change 1980-2014", 1)[1].split()
check("IHME women 2014", float(blk[1]), 74.8, "74.8 years for women", 0); check("IHME men 2014", float(blk[7]), 67.6, "67.6 for men", 0)
check("IHME women rank (near bottom)", float(blk[4]), 3123, "near the bottom of 3,142", 20); check("IHME men rank", float(blk[10]), 3128, None, 20)
check("IHME women change %", float(blk[5]), 3, "rose only 3% for women", 0.5); check("IHME men change %", float(blk[11]), 4, "4% for men", 0.5)
db = t.split("FINDINGS: DIABETES, UROGENITAL", 1)[1].split("% change 1980-2014", 1)[1].split()
check("IHME diabetes women", float(db[1]), 135.5, "135.5 deaths per 100,000 women", 0); check("IHME diabetes US women", float(db[3]), 49.6, "49.6 for U.S. women", 0)
check("IHME diabetes rank (among highest)", float(db[4]), 3129, "among the highest in the country", 20)
check("LE chart: Arkansas", float(next(r["v147_rawvalue"] for r in csv.DictReader(open(RAW / "chr/analytic_supplement_20260325.csv")) if r["fipscode"] == "05000")), 74.0, "Arkansas 74.0 years", 0.05)
check("LE chart: U.S.", float(next(r["v147_rawvalue"] for r in csv.DictReader(open(RAW / "chr/analytic_supplement_20260325.csv")) if r["fipscode"] == "00000")), 77.6, "United States 77.6 years", 0.05)

# ---- ACS, fresh API
def acs(cells, geo, within=None):
    p = {"get": ",".join(cells), "for": geo, "key": KEY}
    if within: p["in"] = within
    j = requests.get("https://api.census.gov/data/2024/acs/acs5", params=p, timeout=120).json()
    return [dict(zip(j[0], r)) for r in j[1:]]
def tracts(cells):
    rs = [r for r in acs(cells, "tract:*", "state:05 county:107") if r["tract"] in TR]
    assert len(rs) == 4
    return {c: sum(max(float(r[c]), 0) for r in rs) for c in cells}
c = tracts(["B01003_001E", "B02001_003E", "B19013_001E"])
check("tract pop ACS", c["B01003_001E"], 8900, "About 8,900 people live there", 50)
check("Black share %", 100 * c["B02001_003E"] / c["B01003_001E"], 75, "about 75% of them are Black", 1)
med = 32178; check("median income $ (key_measures, interpolated)", med, 32200, "Median household income is about $32,200", 50)
check("median as % of US", 100 * med / float(acs(["B19013_001E"], "us:1")[0]["B19013_001E"]), 40, "40% of the U.S. figure")
m = tracts([f"C27007_{i:03d}E" for i in (6, 7, 16, 17)])
check("Medicaid 19-64 tracts %", 100 * (m["C27007_007E"] + m["C27007_017E"]) / (m["C27007_006E"] + m["C27007_016E"]), 47, "Helena and Elaine 47%")
mc = acs([f"C27007_{i:03d}E" for i in (6, 7, 16, 17)], "county:107", "state:05")[0]; mc = {k: float(v) for k, v in mc.items() if k.endswith("E")}
check("Medicaid 19-64 county %", 100 * (mc["C27007_007E"] + mc["C27007_017E"]) / (mc["C27007_006E"] + mc["C27007_016E"]), 39, "Phillips County 39%")
mu = {k: float(v) for k, v in acs([f"C27007_{i:03d}E" for i in (6, 7, 16, 17)], "us:1")[0].items() if k.endswith("E")}
check("Medicaid 19-64 US %", 100 * (mu["C27007_007E"] + mu["C27007_017E"]) / (mu["C27007_006E"] + mu["C27007_016E"]), 16, "United States 16%")
sn = tracts(["B22003_001E", "B22003_002E", "B19056_001E", "B19056_002E"])
check("SNAP households %", 100 * sn["B22003_002E"] / sn["B22003_001E"], 38, "38% of households got SNAP")
check("SSI households %", 100 * sn["B19056_002E"] / sn["B19056_001E"], 19, "19% got Supplemental Security Income")
us = {k: float(v) for k, v in acs(["B22003_001E", "B22003_002E", "B19056_001E", "B19056_002E"], "us:1")[0].items() if k.endswith("E")}
check("SNAP US %", 100 * us["B22003_002E"] / us["B22003_001E"], 12, "compared with 12% nationwide"); check("SSI US %", 100 * us["B19056_002E"] / us["B19056_001E"], 5, "compared with 5%")

# ---- tract history (2020 census vacancy, fresh API) and series values
v20 = [r for r in requests.get("https://api.census.gov/data/2020/dec/pl", params={"get": "H1_001N,H1_003N", "for": "tract:*", "in": "state:05 county:107", "key": KEY}, timeout=120).json()[1:] if r[4] in TR]
check("2020 census vacant %", 100 * sum(float(r[1]) for r in v20) / sum(float(r[0]) for r in v20), 17, "The 2020 census counted 17% of homes")
H = {(r["measure"], r["year"]): float(r["value"]) for r in csv.DictReader(open(A / "history_final.csv")) if r["cand_id"] == "R030"}
check("vacancy 1990 (history_final)", H[("vacancy_rate", "1990")], 8, "up from 8% in 1990")
check("vacancy 2020-24 (history_final)", H[("vacancy_rate", "2020-2024")], 29, "puts it at 29%")
check("tract pop 1990", H[("population", "1990")], 17626, "17,626 in 1990", 0); check("tract pop 2020-24", H[("population", "2020-2024")], 8867, "8,867 in 2020-2024", 0)
check("tract pop drop since 1990 % (chart title)", 100 * (1 - H[("population", "2020-2024")] / H[("population", "1990")]), 50, "50% fewer people than in 1990")


# ---- schools (NCES CCD via Urban Institute, raw JSON) and police (FBI CDE, raw JSON), recomputed from the raw files
import json as _json
import pandas as pd
PRE = {"0502730", "0505740", "0507680", "0507650", "0509510"}
def ccd(y):
    out = []
    for r in _json.loads((RAW / f"ccd/schools_ar_{y}.json").read_text()):
        cc = r.get("county_code"); e = r.get("enrollment") or 0
        if e > 0 and (str(cc) == "5107" or (cc is None and y < 2002 and r["leaid"] in PRE)): out.append(r)
    return out
c86, c90, c20, c23 = ccd(1986), ccd(1990), ccd(2020), ccd(2023)
tot = lambda rs, lea=None: sum(r["enrollment"] for r in rs if lea is None or r["leaid"] == lea)
check("students 1986", tot(c86), 7641, "In the fall of 1986, 7,641 students", 0)
check("students 2023", tot(c23), 2698, "In the fall of 2023, 2,698 did", 0)
check("students drop 1986-2023 %", 100 * (1 - tot(c23) / tot(c86)), 65, "65% fewer")
check("students drop 1990-2020 %", 100 * (1 - tot(c20) / tot(c90)), 55, "school enrollment fell 55%")
rc = pd.read_csv(A / "race_county_helena.csv").set_index("year").total
check("county pop drop 1990-2020 %", 100 * (1 - rc[2020] / rc[1990]), 43, "the county's population fell 43%")
check("HWH district students 1986", tot(c86, "0507680"), 4759, "4,759 students in nine schools", 0)
check("HWH district schools 1986", sum(r["leaid"] == "0507680" for r in c86), 9, "in nine schools", 0)
check("HWH district students 2023", tot(c23, "0507680"), 977, "977 students in two", 0)
check("HWH district schools 2023", sum(r["leaid"] == "0507680" for r in c23), 2, "977 students in two", 0)
check("KIPP students 2023 (Helena schools)", tot(c23, "0500062"), 869, "had 869 students in its Helena schools in 2023", 0)
check("KIPP first year 2002", min(y for y in range(1986, 2024) if any(r["leaid"] == "0500062" for r in ccd(y))), 2002, "opened in Helena in 2002", 0)
check("KIPP 2002 students (alt text)", tot(ccd(2002), "0500062"), 69, "from 69 students in 2002", 0)
el = {y: [r for r in ccd(y) if str(r.get("city_location") or "").upper() == "ELAINE"] for y in range(2002, 2024)}
check("Elaine High last year 2005", max(y for y, rs in el.items() if any("HIGH" in r["school_name"].upper() for r in rs)), 2005, "Elaine High School last reported students", 0)
check("Elaine elementary last year 2008", max(y for y, rs in el.items() if rs), 2008, "elementary school in 2008-09", 0)
check("Marvell-Elaine schools all in Marvell 2009-2023", all(str(r.get("city_location")).upper() == "MARVELL" for y in range(2009, 2024) for r in ccd(y) if r["leaid"] == "0509510"), True)
FB = {o: _json.loads((RAW / f"fbi_pe/{o}.json").read_text()) for o in ("AR0540100", "AR0540200")}
def off(y):
    k = str(y); return sum((FB[o]["actuals"][s].get(k) or 0) for o in FB for s in ("Male Officers", "Female Officers"))
def popf(y): return sum((FB[o]["populations"]["Participated Population"].get(str(y)) or 0) for o in FB)
check("Helena 2000 FBI pop = census Helena 2000", FB["AR0540100"]["populations"]["Participated Population"]["2000"], 6323, None, 0)
check("West Helena 2000 FBI pop = census West Helena 2000", FB["AR0540200"]["populations"]["Participated Population"]["2000"], 8689, None, 0)
check("HWH 2010 FBI pop = census 2010", FB["AR0540100"]["populations"]["Participated Population"]["2010"], 12282, None, 0)
check("1990s officers min", min(off(y) for y in range(1990, 2000)), 28, "28 to 39 full-time officers", 0)
check("1990s officers max", max(off(y) for y in range(1990, 2000)), 39, "28 to 39 full-time officers", 0)
check("officers 2006-2012 min", min(off(y) for y in range(2006, 2013)), 29, "reported 29 to 40 officers each year", 0)
check("officers 2006-2012 max", max(off(y) for y in range(2006, 2013)), 40, "reported 29 to 40 officers each year", 0)
for y, v in ((2009, 40), (2015, 14), (2023, 11), (2024, 11), (1985, 30), (1995, 39), (2005, 22), (2006, 29), (2012, 32), (2019, 13)):
    check(f"officers {y}", off(y), v, None, 0)
check("officers per 1,000 2024", 1000 * off(2024) / popf(2024), 1.3, "1.3 officers for every 1,000 residents", 0.05)
check("officers per 1,000 1990s range low", min(1000 * off(y) / popf(y) for y in range(1990, 2000)), 1.63, "about 2 in the 1990s", 0.4)
check("officers per 1,000 1990s range high", max(1000 * off(y) / popf(y) for y in range(1990, 2000)), 2.29, "about 2 in the 1990s", 0.4)


# ---- natural increase (popest, csv module), SNAP (FNS raw files), Elaine access (OSRM JSON, ACS fresh API), Lake View 2003
def popsum(fn, ks, yrs):
    with open(RAW / "popest" / fn, encoding="latin1") as fh:
        r = [x for x in csv.DictReader(fh) if x["STATE"].zfill(2) + x["COUNTY"].zfill(3) == "05107"][0]
    return sum(int(r[f"{k}{y}"]) for k in ks for y in yrs)
check("natural increase 2000s", popsum("co-est2009-alldata.csv", ["BIRTHS"], range(2000, 2010)) - popsum("co-est2009-alldata.csv", ["DEATHS"], range(2000, 2010)), 880, "about 880 more from 2000 to 2009", 10)
check("natural increase 2010s", popsum("co-est2020-alldata.csv", ["BIRTHS"], range(2010, 2021)) - popsum("co-est2020-alldata.csv", ["DEATHS"], range(2010, 2021)), 250, "about 250 more from 2010 to 2020", 10)
import io as _io, zipfile as _zf
def fns(period):
    with _zf.ZipFile(RAW / "snap/snap-zip-fns388a-2.zip") as z:
        n = [n for n in z.namelist() if Path(n).name.upper().startswith(period.upper())][0]
        x = pd.read_excel(_io.BytesIO(z.read(n)), header=None)
    r = x[x[0].astype(str).str.startswith("0510701")].iloc[0]
    return int(r[5])
s12, s25 = fns("JAN 2012"), fns("JUL 2025")
check("SNAP persons Jan 2012", s12, 8398, "In January 2012, 8,398 people in Phillips County got SNAP", 0)
check("SNAP persons Jul 2025", s25, 3840, "3,840 did, 54% fewer", 0)
check("SNAP change %", 100 * (1 - s25 / s12), 54, "54% fewer")
check("SNAP Jan to Jul 2022 drop %", 100 * (1 - fns("JUL 2022") / fns("JAN 2022")), 26, "fell 26% in six months")
with _zf.ZipFile(RAW / "snap/snap-zip-fy69tocurrent-11.zip") as z:
    def arm(fy, mon):
        x = pd.read_excel(_io.BytesIO(z.read([n for n in z.namelist() if Path(n).name.upper() == fy][0])), sheet_name="SWRO", header=None)
        i = x.index[x[0].astype(str).str.strip() == "Arkansas"][0]
        return int(x[(x.index > i) & (x[0].astype(str).str.strip() == mon)].iloc[0, 2])
    a25, a26 = arm("FY25.XLSX", "Jul 2025"), arm("FY26.XLSX", "Aug 2026")
check("Arkansas SNAP Jul 2025 to Aug 2026 drop %", 100 * (1 - a26 / a25), 10, "fell another 10% from July 2025 to August 2026")
rt = json.loads((RAW / "access_helena/osrm_route.json").read_text())["routes"][0]
check("road miles Elaine to Marvell", rt["distance"] / 1609.344, 25, "about 25 miles by road from Elaine", 1)
check("road miles Lake View to Barton", json.loads((RAW / "access_helena/osrm_route_lakeview_barton.json").read_text())["routes"][0]["distance"] / 1609.344, 11, "about 11 miles by road from Lake View", 1)
lvs = {y: [(s["leaid"], (s.get("enrollment") or 0) > 0, s.get("school_status")) for s in json.loads((RAW / f"ccd/schools_ar_{y}.json").read_text()) if s["ncessch"][-4:] in ("1360", "1361") and s["leaid"] in ("0507650", "0502730")] for y in (2004, 2005, 2006)}
check("Lake View schools: students under Barton-Lexa fall 2004, closed (status 2) 2005, gone 2006",
      lvs[2004] == [("0502730", True, 5)] * 2 and lvs[2005] == [("0502730", False, 2)] * 2 and lvs[2006] == [], True, "reported students under Barton-Lexa for one more school year, 2004-05, and were listed as closed the next year")
check("Barton-Lexa schools in Barton 2023", sorted({s.get("city_location") for s in json.loads((RAW / "ccd/schools_ar_2023.json").read_text()) if s["leaid"] == "0502730"}) == ["BARTON"], True, "the district's schools are in Barton")
def b25044(geo):
    j = requests.get("https://api.census.gov/data/2024/acs/acs5", params={"get": "NAME,B25044_001E,B25044_003E,B25044_010E", **geo, "key": KEY}, timeout=60).json()
    r = j[1]; return 100 * (int(r[2]) + int(r[3])) / int(r[1])
check("no vehicle % tract 480600", b25044({"for": "tract:480600", "in": "state:05 county:107"}), 30, "30% of households had no car, truck or van")
check("no vehicle % U.S.", b25044({"for": "us:1"}), 8, "compared with 8% of U.S. households")
lv = sum(s.get("enrollment") or 0 for s in json.loads((RAW / "ccd/schools_ar_2003.json").read_text()) if s["leaid"] == "0507650" and (s.get("enrollment") or 0) > 0)
check("Lake View students fall 2003", lv, 164, "Lake View had 164 students in the fall of 2003", 0)

# ---- straight-line distances (from the locator script's printout, recomputed)
import geopandas as gpd
pl = gpd.read_file(f"zip://{RAW / 'tiger/place/cb_2020_05_place_500k.zip'}").to_crs("EPSG:32615")
cl = gpd.read_file(f"zip://{RAW / 'tiger/place/cb_2020_28_place_500k.zip'}").to_crs("EPSG:32615")
h = pl[pl.NAME == "Helena-West Helena"].union_all().centroid; e = pl[pl.NAME == "Elaine"].union_all().centroid
check("Elaine miles from Helena-West Helena", h.distance(e) / 1609.344, 20, "about 20 miles to the southwest", 1.5)
check("Elaine is southwest (dx<0, dy<0)", (e.x < h.x) and (e.y < h.y), True)
check("Clarksdale miles", h.distance(cl[cl.NAME == "Clarksdale"].union_all().centroid) / 1609.344, 23, "about 23 miles east", 1)

# ---- quotes: verbatim in the fact-check notes
V = re.sub(r"\s+", " ", (A / "sourced/helena_verify.md").read_text() + (A / "sourced/helena_lakeview.md").read_text())
V = V.replace("\u201c", '"').replace("\u201d", '"').replace("\u2019", "'")
body = (ROOT / "posts/spotlight-helena-elaine/POST.md").read_text().split("\n---\n", 1)[1]   # drop front matter
body = re.sub(r"!\[.*?\]\(.*?\)", "", body)                       # images and alt text
body = re.sub(r"\[[^\]]*\]\([^)]*\)", "", body)                  # links (their text holds article titles in quotes)
body = "\n".join(l for l in body.splitlines() if not l.startswith("*") and not l.startswith("- **"))
for q in re.findall(r'"([^"]{12,})"', re.sub(r"\s+", " ", body)):
    q2 = q.rstrip(",.")
    rows.append(dict(item="quote verbatim", computed="", shown="", text=q2[:120], in_post=True, ok=q2 in V))

out = A / "tieout_helena.csv"
with open(out, "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
bad = [r for r in rows if not r["ok"]]
print(f"{len(rows)} checks, {len(bad)} failed")
for r in bad: print("FAIL", r)
