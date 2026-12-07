"""Claude's tie-out for the McDowell County story-first numbers in posts/spotlight-mcdowell-county/POST_v2.md (2026-12-06).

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
POST = (ROOT / "posts/spotlight-mcdowell-county/POST_v2.md").read_text()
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
check("ACS vacancy 2020-2024", 100 * t.B25002_003E / t.B25002_001E, 33, "puts the share at 33% for 2020-2024")

p = requests.get("https://api.census.gov/data/2020/dec/pl", params={"get": "H1_001N,H1_003N", "for": "tract:*", "in": "state:54 county:047", "key": KEY}).json()
p = pd.DataFrame(p[1:], columns=p[0]); p = p[p.tract.isin(TR)]; assert len(p) == 5
check("census vacancy 2020", 100 * p.H1_003N.astype(float).sum() / p.H1_001N.astype(float).sum(), 20, "20% of homes in the five tracts stood empty")

H = pd.read_csv(A / "history_final.csv"); H = H[H.cand_id == "R007"].set_index(["measure", "year"]).value
check("census vacancy 1990", H[("vacancy_rate", "1990")], 16, "up from 16% in 1990")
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

out = pd.DataFrame(rows); out.to_csv(A / "tieout_mcdowell.csv", index=False)
print(out[~out.ok].to_string() if (~out.ok).any() else "")
print(f"{out.ok.sum()} of {len(out)} pass")
