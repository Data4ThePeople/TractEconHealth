"""Clarksdale (Coahoma County, MS, FIPS 28027) story-first analyses, 2026-12-06.

1. Land vs. jobs, 1969-2022 (BEA): crop cash receipts and hired farm labor expenses (CAINC45 lines 60 and 210),
   farm employment (CAEMP25S line 70, 1969-2000; CAEMP25N line 70, 2001-2022). Dollars converted to 2022 dollars with
   the annual average of CPI-U, not seasonally adjusted (FRED series CPIAUCNS). BEA files are the vintage the BEA site
   serves (released Nov. 16, 2023), data through 2022.
   Plus 1949 value of all crops sold (1950 Census of Agriculture, NHGIS 1950_cPHA NT50), converted the same way.
2. Farms, tenure and croppers, 1900-1950 (NHGIS county agriculture tables), and cotton acres 1929 and 1934.
3. Population by race, 1900-2020 (NHGIS decennial county tables 1900-1960; NHGIS time series B18 for 1970-2020).
4. Jobs by industry, 1969-2000 (SIC, CAEMP25S) and 2001-2022 (NAICS, CAEMP25N), kept as separate series.
5. Health care jobs by owner, 2014-2024 (BLS QCEW county files): private, local, state and federal.

Outputs (analysis/spotlight/): land_jobs_clarksdale.csv, farms_tenure_clarksdale.csv, race_county_clarksdale.csv,
industry_jobs_clarksdale.csv, health_jobs_clarksdale.csv
"""
import csv, glob, io, sys, zipfile
from pathlib import Path
import pandas as pd
sys.path.insert(0, str(Path(__file__).parent))
from common import ROOT, RAW

A = ROOT / "analysis/spotlight"; B = RAW / "bea"; NH = RAW / "nhgis/extract_clarksdale"; FIPS = "28027"; GJ = "G2800270"


def bea(zipname, member):
    rows = list(csv.reader(io.StringIO(zipfile.ZipFile(B / zipname).read(member).decode("latin1"))))
    h = [c.strip() for c in rows[0]]; yrs = [c for c in h if c.isdigit()]
    out = []
    for r in rows[1:]:
        if len(r) < len(h) or r[0].strip().strip('"') != FIPS: continue
        d = dict(zip(h, r))
        for y in yrs:
            v = d[y].strip()
            out.append(dict(line=int(d["LineCode"]), desc=d["Description"].strip(), year=int(y),
                            value=float(v) if v.lstrip("-").isdigit() else None, flag=None if v.lstrip("-").isdigit() else v))
    return pd.DataFrame(out)


inc = bea("CAINC45.zip", "CAINC45_MS_1969_2022.csv")
sic = bea("CAEMP25S.zip", "CAEMP25S_MS_1969_2000.csv"); sic["system"] = "SIC"
nai = bea("CAEMP25N.zip", "CAEMP25N_MS_2001_2022.csv"); nai["system"] = "NAICS"

cpi = pd.read_csv(B / "cpi.csv", parse_dates=["observation_date"])
cpi = cpi.groupby(cpi.observation_date.dt.year).CPIAUCNS.mean()
to22 = lambda y: cpi[2022] / cpi[y]

# 1. land vs jobs
crop = inc[inc.line == 60].set_index("year").value * 1000
hired = inc[inc.line == 210].set_index("year").value * 1000
farmjobs = pd.concat([sic[sic.line == 70], nai[nai.line == 70]]).set_index("year").value
L = pd.DataFrame({"crop_receipts": crop, "hired_farm_labor": hired, "farm_jobs": farmjobs})
L["cpi_u"] = [cpi[y] for y in L.index]
L["crop_receipts_2022usd"] = [crop[y] * to22(y) for y in L.index]
L["hired_farm_labor_2022usd"] = [hired[y] * to22(y) for y in L.index]


def nh(year_tag, col):
    f = [p for p in NH.rglob("*.csv") if year_tag in p.name and "codebook" not in p.name][0]
    d = pd.read_csv(f, encoding="latin1", skiprows=[1], dtype=str).set_index("GISJOIN")
    v = d.loc[GJ, col]
    return float(v) if isinstance(v, str) and v.strip() not in ("",) else None


crops_sold_1949 = nh("ds84_1950", "B3F001")
L.loc[1949, ["crop_receipts", "cpi_u", "crop_receipts_2022usd"]] = [crops_sold_1949, cpi[1949], crops_sold_1949 * to22(1949)]
L = L.sort_index(); L.index.name = "year"
L["source"] = ["1950 Census of Agriculture, value of all crops sold (NHGIS)" if y == 1949 else "BEA CAINC45/CAEMP25" for y in L.index]
L.to_csv(A / "land_jobs_clarksdale.csv")

# 2. farms, tenure, croppers
F = [
    dict(year=1900, farms=nh("ds31_1900", "AZN001") + nh("ds31_1900", "AZN002"), nonwhite_operated=nh("ds31_1900", "AZN002"),
         nonwhite_full_owner=nh("ds31_1900", "AZO007"), croppers=None, tenants=sum(nh("ds31_1900", c) for c in ("AZO005", "AZO006", "AZO011", "AZO012"))),
    dict(year=1910, farms=nh("ds37_1910", "A4T001"), nonwhite_operated=None, nonwhite_full_owner=None, croppers=None, tenants=nh("ds37_1910", "A4X002")),
    dict(year=1920, farms=nh("ds43_1920", "A8G001"), nonwhite_operated=None, nonwhite_full_owner=None, croppers=nh("ds43_1920", "A8W002"), tenants=nh("ds43_1920", "A8Q003")),
    dict(year=1930, farms=nh("ds212_1930", "AB96001"), nonwhite_operated=nh("ds212_1930", "AB96010"), nonwhite_full_owner=nh("ds212_1930", "AB96011"),
         croppers=nh("ds212_1930", "AB96008") + nh("ds212_1930", "AB96016"), tenants=nh("ds212_1930", "AB96006") + nh("ds212_1930", "AB96014")),
    dict(year=1935, farms=nh("ds213_1935", "ACH3001"), nonwhite_operated=sum(nh("ds213_1935", f"ACIJ{i:03d}") for i in range(6, 11)),
         nonwhite_full_owner=nh("ds213_1935", "ACIJ006"), croppers=nh("ds213_1935", "ACIJ004") + nh("ds213_1935", "ACIJ009"), tenants=nh("ds213_1935", "ACH5004")),
    dict(year=1940, farms=nh("ds78_1940", "BY1001"), nonwhite_operated=nh("ds78_1940", "BY2002"), nonwhite_full_owner=None,
         croppers=None, tenants=nh("ds78_1940", "BY8004")),
    dict(year=1950, farms=nh("ds84_1950", "B3Z001"), nonwhite_operated=nh("ds84_1950", "B32002"), nonwhite_full_owner=None,
         croppers=nh("ds84_1950", "B34004"), tenants=nh("ds84_1950", "B33004")),
]
F = pd.DataFrame(F).set_index("year")
F["tenant_pct"] = 100 * F.tenants / F.farms
F["cropper_pct"] = 100 * F.croppers / F.farms
F["cotton_acres"] = pd.Series({1930: nh("ds212_1930", "ACBD002"), 1935: nh("ds213_1935", "ACIY001")})  # crop years 1929, 1934
F["cotton_crop_year"] = pd.Series({1930: 1929, 1935: 1934})  # census of 1930 and 1935 report the prior year's crop
# nonwhite_operated: NHGIS "Colored" farm operators (1900, 1930, 1935) and "Non-white" (1940, 1950); not Black alone.
# nonwhite_full_owner: full owners only; part owners are excluded.
F.to_csv(A / "farms_tenure_clarksdale.csv")

# 3. population by race (Black and white; 1900 white = total minus all "colored")
R = {
    1900: (nh("ds31_1900", "AYM001"), nh("ds31_1900", "AZ3003") + nh("ds31_1900", "AZ3004"),
           nh("ds31_1900", "AYM001") - nh("ds31_1900", "AZ3001") - nh("ds31_1900", "AZ3002")),
    1910: (None, nh("ds37_1910", "A30003") + nh("ds37_1910", "A30004"), nh("ds37_1910", "A30001") + nh("ds37_1910", "A30002")),
    1920: (nh("ds43_1920", "A7L001"), nh("ds43_1920", "A8L005") + nh("ds43_1920", "A8L006"), sum(nh("ds43_1920", f"A8L00{i}") for i in range(1, 5))),
    1930: (nh("ds54_1930", "BDP001"), nh("ds54_1930", "BEP005") + nh("ds54_1930", "BEP006"), sum(nh("ds54_1930", f"BEP00{i}") for i in range(1, 5))),
    1940: (nh("ds78_1940", "BV7001"), nh("ds78_1940", "BYA003"), nh("ds78_1940", "BYA001") + nh("ds78_1940", "BYA002")),
    1950: (None, nh("ds84_1950", "B3P003") + nh("ds84_1950", "B3P007"), sum(nh("ds84_1950", c) for c in ("B3P001", "B3P002", "B3P005", "B3P006"))),
    1960: (nh("ds91_1960", "B5O001"), nh("ds91_1960", "B5S002") + nh("ds91_1960", "B5S009"), nh("ds91_1960", "B5S001") + nh("ds91_1960", "B5S008")),
}
ts = pd.read_csv(list(NH.rglob("*ts_nominal_county.csv"))[0], encoding="latin1", skiprows=[1], dtype=str).set_index("GISJOIN").loc[GJ]
for y in (1970, 1980, 1990, 2000, 2010, 2020):
    R[y] = (float(ts[f"A00AA{y}"]), float(ts[f"B18AB{y}"]), float(ts[f"B18AA{y}"]))
for y in R:
    if R[y][0] is None: R[y] = (float(ts[f"A00AA{y}"]), R[y][1], R[y][2])
RC = pd.DataFrame([dict(year=y, total=t, black=b, white=w) for y, (t, b, w) in sorted(R.items())]).set_index("year")
RC["black_pct"] = 100 * RC.black / RC.total; RC["white_pct"] = 100 * RC.white / RC.total
RC.to_csv(A / "race_county_clarksdale.csv")

# 4. jobs by industry (separate SIC and NAICS series; no splice)
keep = {("SIC", 70): "Farm", ("SIC", 400): "Manufacturing", ("SIC", 620): "Retail trade (SIC, includes restaurants)",
        ("SIC", 800): "Services (SIC, includes health care)", ("SIC", 900): "Government", ("SIC", 10): "Total",
        ("NAICS", 70): "Farm", ("NAICS", 500): "Manufacturing", ("NAICS", 700): "Retail trade",
        ("NAICS", 1600): "Health care and social assistance (private)", ("NAICS", 1800): "Accommodation and food services",
        ("NAICS", 2000): "Government", ("NAICS", 2012): "Local government", ("NAICS", 10): "Total"}
E = pd.concat([sic, nai])
E = E[[(s, l) in keep for s, l in zip(E.system, E.line)]].copy()
E["industry"] = [keep[(s, l)] for s, l in zip(E.system, E.line)]
E[["system", "line", "industry", "year", "value", "flag"]].rename(columns={"value": "jobs"}).to_csv(A / "industry_jobs_clarksdale.csv", index=False)

# 5. health care jobs by owner, QCEW (own_code 1 federal, 2 state, 3 local, 5 private)
Q = []
for f in sorted(glob.glob(str(RAW / "qcew/coahoma/*.csv"))):
    d = pd.read_csv(f, dtype=str)
    if "industry_code" not in d.columns: continue
    d = d[d.industry_code.isin(["62", "621", "622", "623", "624"]) & (d.agglvl_code.str.len() > 0)]
    for _, r in d.iterrows():
        Q.append(dict(year=int(r.year), own_code=int(r.own_code), naics=r.industry_code, disclosure=r.disclosure_code if isinstance(r.disclosure_code, str) else "",
                      estabs=int(r.annual_avg_estabs), jobs=int(r.annual_avg_emplvl)))
Q = pd.DataFrame(Q); Q.to_csv(A / "health_jobs_clarksdale.csv", index=False)

pd.set_option("display.width", 200)
print(L.round(0).to_string())
print(F.round(1).to_string()); print(RC.round(1).to_string())
q62 = Q[Q.naics == "62"].pivot_table(index="year", columns="own_code", values="jobs", aggfunc="sum")
qd = Q[Q.naics == "62"].pivot_table(index="year", columns="own_code", values="disclosure", aggfunc="first")
print(q62.join(qd, rsuffix="_disc").to_string())
print(Q[Q.naics == "622"].pivot_table(index="year", columns="own_code", values="jobs", aggfunc="sum").to_string())
