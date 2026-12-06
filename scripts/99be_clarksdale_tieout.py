"""Claude's tie-out for the Clarksdale story-first numbers (2026-12-06).

Recomputes every number proposed in analysis/spotlight/story_first/clarksdale_edits.md straight from the raw files
(BEA zips, NHGIS extract, QCEW county files, FRED CPI), with its own parsing, and compares each with the value the
edits state. Writes analysis/spotlight/tieout_clarksdale.csv and prints pass/fail.
"""
import glob, sys, zipfile
from pathlib import Path
import pandas as pd
sys.path.insert(0, str(Path(__file__).parent))
from common import ROOT, RAW

B = RAW / "bea"; NH = RAW / "nhgis/extract_clarksdale"


def bea_series(zp, member, line):
    with zipfile.ZipFile(B / zp) as z:
        d = pd.read_csv(z.open(member), encoding="latin1", dtype=str, skipfooter=4, engine="python")
    d = d[d.GeoFIPS.str.strip().str.strip('"') == "28027"]
    r = d[d.LineCode.astype(str).str.strip() == str(line)].iloc[0]
    return {int(c): float(r[c]) for c in d.columns if c.strip().isdigit() and str(r[c]).strip().lstrip("-").isdigit()}


crop = bea_series("CAINC45.zip", "CAINC45_MS_1969_2022.csv", 60)
hired = bea_series("CAINC45.zip", "CAINC45_MS_1969_2022.csv", 210)
s = lambda line: bea_series("CAEMP25S.zip", "CAEMP25S_MS_1969_2000.csv", line)
n = lambda line: bea_series("CAEMP25N.zip", "CAEMP25N_MS_2001_2022.csv", line)
farm = s(70) | n(70)
cpi = pd.read_csv(B / "cpi.csv"); cpi["y"] = cpi.observation_date.str[:4].astype(int); cpi = cpi.groupby("y").CPIAUCNS.mean()
real = lambda v, y: v * cpi[2022] / cpi[y]


def nh(tag, col):
    f = [p for p in NH.rglob(f"*{tag}*.csv") if "codebook" not in p.name][0]
    d = pd.read_csv(f, encoding="latin1", dtype=str, skiprows=[1])
    return float(d.loc[d.GISJOIN == "G2800270", col].iloc[0])


ts = pd.read_csv(list(NH.rglob("*ts_nominal_county.csv"))[0], encoding="latin1", dtype=str, skiprows=[1]).set_index("GISJOIN").loc["G2800270"]
blk = {1900: nh("ds31_1900", "AZ3003") + nh("ds31_1900", "AZ3004"), 1940: nh("ds78_1940", "BYA003"),
       1950: nh("ds84_1950", "B3P003") + nh("ds84_1950", "B3P007"), 1970: float(ts.B18AB1970), 2020: float(ts.B18AB2020)}
wht = {1960: nh("ds91_1960", "B5S001") + nh("ds91_1960", "B5S008"), 1990: float(ts.B18AA1990), 2020: float(ts.B18AA2020)}
tot = {1900: float(ts.A00AA1900), 2020: float(ts.A00AA2020)}

q = []
for f in sorted(glob.glob(str(RAW / "qcew/coahoma/*.csv"))):
    d = pd.read_csv(f, dtype=str)
    if "industry_code" in d.columns: q.append(d)
Q = pd.concat(q); Q["emp"] = Q.annual_avg_emplvl.astype(int); Q["yr"] = Q.year.astype(int)
hc = lambda y: int(Q[(Q.yr == y) & (Q.industry_code == "62") & Q.own_code.isin(["1", "2", "3", "5"])].emp.sum())
hosp_local = lambda y: int(Q[(Q.yr == y) & (Q.industry_code == "622") & (Q.own_code == "3")].emp.sum())

pct = lambda a, b: round(100 * (b - a) / a)
farms30, crop30 = nh("ds212_1930", "AB96001"), nh("ds212_1930", "AB96008") + nh("ds212_1930", "AB96016")
farms50, crop50 = nh("ds84_1950", "B3Z001"), nh("ds84_1950", "B34004")
checks = [
    # population by race
    ("Black residents 1940 (peak)", 37267, blk[1940]),
    ("Black residents 1950", 35531, blk[1950]),
    ("Black residents 1970", 26013, blk[1970]),
    ("Black residents 2020", 16281, blk[2020]),
    ("Black residents change 1940-1970 (%)", -30, pct(blk[1940], blk[1970])),
    ("White residents 1960 (peak)", 14630, wht[1960]),
    ("White residents 1990", 11001, wht[1990]),
    ("White residents 2020", 4312, wht[2020]),
    ("White residents change 1960-2020 (%)", -71, pct(wht[1960], wht[2020])),
    ("White residents change 1990-2020 (%)", -61, pct(wht[1990], wht[2020])),
    ("Black share 1900 (%)", 88, round(100 * blk[1900] / tot[1900])),
    ("Black share 2020 (%)", 76, round(100 * blk[2020] / tot[2020])),
    # farms
    ("Farms 1930", 9319, farms30),
    ("Sharecropper farms 1930", 7640, crop30),
    ("Sharecropper share of farms 1930 (%)", 82, round(100 * crop30 / farms30)),
    ("Black-operated farms 1930", 8440, nh("ds212_1930", "AB96010")),
    ("Black full owners 1930", 114, nh("ds212_1930", "AB96011")),
    ("Sharecropper farms 1920", 5377, nh("ds43_1920", "A8W002")),
    ("Farms 1950", 6411, farms50),
    ("Sharecropper farms 1950", 4971, crop50),
    ("Sharecropper share of farms 1950 (%)", 78, round(100 * crop50 / farms50)),
    # land vs jobs
    ("Crop sales 1969, $M 2022 dollars", 199, round(real(crop[1969] * 1000, 1969) / 1e6)),
    ("Crop sales 2022, $M", 195, round(crop[2022] * 1000 / 1e6)),
    ("Crop sales low year", 2001, min((real(v * 1000, y), y) for y, v in crop.items())[1]),
    ("Crop sales 2001, $M 2022 dollars", 89, round(real(crop[2001] * 1000, 2001) / 1e6)),
    ("Crops sold 1949, $M 2022 dollars", 221, round(real(nh("ds84_1950", "B3F001"), 1949) / 1e6)),
    ("Farm jobs 1969", 3404, farm[1969]),
    ("Farm jobs 2022", 521, farm[2022]),
    ("Farm jobs change 1969-2022 (%)", -85, pct(farm[1969], farm[2022])),
    ("Farm jobs 1990", 1010, farm[1990]),
    ("Farm jobs change 1969-1990 (%)", -70, pct(farm[1969], farm[1990])),
    ("Hired farm labor 1969, $M 2022 dollars", 52, round(real(hired[1969] * 1000, 1969) / 1e6)),
    ("Hired farm labor 2022, $M", 9.8, round(hired[2022] / 1000, 1)),
    ("Hired farm labor change 1969-2022 (%)", -81, pct(real(hired[1969], 1969), hired[2022])),
    # jobs by industry
    ("Total jobs 1969", 15429, s(10)[1969]),
    ("Total jobs 2022", 10894, n(10)[2022]),
    ("Total jobs change 1969-2022 (%)", -29, pct(s(10)[1969], n(10)[2022])),
    ("Manufacturing jobs 1969", 1674, s(400)[1969]),
    ("Manufacturing jobs 1995", 1730, s(400)[1995]),
    ("Manufacturing jobs 2000", 1295, s(400)[2000]),
    ("Manufacturing jobs 2001 (NAICS)", 1169, n(500)[2001]),
    ("Manufacturing jobs 2022", 562, n(500)[2022]),
    ("Manufacturing change 2001-2022 (%)", -52, pct(n(500)[2001], n(500)[2022])),
    ("Government jobs 1969", 2781, s(900)[1969]),
    ("Government jobs 2022", 2237, n(2000)[2022]),
    ("Accommodation and food jobs 2001", 1602, n(1800)[2001]),
    ("Accommodation and food jobs 2022", 964, n(1800)[2022]),
    ("Accommodation and food change 2001-2022 (%)", -40, pct(n(1800)[2001], n(1800)[2022])),
    ("Retail jobs 2001 (NAICS)", 1554, n(700)[2001]),
    ("Retail jobs 2022", 1090, n(700)[2022]),
    ("Retail change 2001-2022 (%)", -30, pct(n(700)[2001], n(700)[2022])),
    # health care check
    ("BEA private health care jobs 2019", 1864, n(1600)[2019]),
    ("BEA private health care jobs 2022", 1203, n(1600)[2022]),
    ("BEA local government jobs 2020", 1524, n(2012)[2020]),
    ("BEA local government jobs 2022", 1939, n(2012)[2022]),
    ("QCEW hospital jobs, local government, 2022", 471, hosp_local(2022)),
    ("QCEW health care jobs, all owners, 2021", 1618, hc(2021)),
    ("QCEW health care jobs, all owners, 2022", 1567, hc(2022)),
    ("QCEW health care jobs, all owners, 2023", 1494, hc(2023)),
    ("QCEW health care jobs, all owners, 2024", 1216, hc(2024)),
    ("Tenant share of farms 1930 (%)", 96, round(100 * (nh("ds212_1930", "AB96006") + nh("ds212_1930", "AB96014")) / farms30)),
    ("Manufacturing low 1969-1995", 1327, min(v for y, v in s(400).items() if y <= 1995)),
    ("Manufacturing high 1969-1995", 1960, max(v for y, v in s(400).items() if y <= 1995)),
    ("BEA private health care change 2019-2022 (%)", -35, int(100 * (n(1600)[2022] - n(1600)[2019]) / n(1600)[2019])),
    ("BEA local government jobs change 2020-2022", 415, n(2012)[2022] - n(2012)[2020]),
]
T = pd.DataFrame(checks, columns=["item", "stated", "recomputed"])
T["pass"] = [abs(float(a) - float(b)) < 1e-6 for a, b in zip(T.stated, T.recomputed)]
T.to_csv(ROOT / "analysis/spotlight/tieout_clarksdale.csv", index=False)
print(T.to_string()); print(f"{int(T['pass'].sum())}/{len(T)} pass")
