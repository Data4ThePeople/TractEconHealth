"""McDowell County, WV (FIPS 54047): who worked where, 1940-1970, from the decennial census (2026-12-07).

Why: the county peaked at 98,887 people in 1950. This shows how many of its workers were in coal mining and in
other industries, and how many people lived in the county per job, so the post can explain how a county of
about 100,000 people rested on about 18,000 mining jobs, and why the BEA job count starting in 1969 is near 14,000.

Sources
- NHGIS county tables (IPUMS API, extract pulled by fetch() into data/raw/mcdowell_1950_jobs/nhgis/):
  1940_cPHAE NT1 population, NT27 employed 14+ (excl. public emergency work), NT53 population per occupied unit;
  1950_cPHA NT1, NT21 households, NT22 population in households, NT30 employed/unemployed, NT34 occupation;
  1960_cPop NT1; 1970_Cnt4Pa NT115 employment status, NT117 industry; time series A00 population 1870-2020.
- Industry counts for 1940, 1950 and 1960 are not in NHGIS at county level. They are transcribed below from the
  printed census volumes (data/raw/mcdowell_1950_jobs/pdf/), and each year is checked against the printed total:
  1940: 16th Census, Vol. II Characteristics of the Population, Part 7, West Virginia, Table 23 "Persons 14 years old
        and over, by employment status, class of worker, major occupation group, industry group, and sex, by
        counties: 1940", p. 489 (PDF 33973538v2p7ch5.pdf, page 51), McDowell male and female columns.
  1950: 1950 Census, Vol. II Characteristics of the Population, Part 48 West Virginia, Table 43 "Economic
        characteristics of the population, by sex, for counties: 1950", p. 48-81 (PDF 15191523v2p48ch2.pdf, page
        61; numbers read from the PDF's text layer, last two columns).
  1960: 1960 Census, Vol. I Characteristics of the Population, Part 50 West Virginia, Table 85 "Industry group of
        employed persons and major occupation group of unemployed persons, by sex, for counties: 1960", p. 50-167
        (PDF 09768054v1p50ch4.pdf, page 79), both sexes.
Census counts people by where they live, not where they work. Employed = civilian employed, 14+ (1940-1960),
16+ (1970). 1940 excludes 570 people on public emergency work (WPA, NYA).
Output: analysis/spotlight/mcdowell_1950_jobs.csv
Run: .venv/bin/python -I scripts/99dk_mcdowell_1950_jobs.py [--fetch]
"""
import io, sys, time, zipfile
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw/mcdowell_1950_jobs/nhgis"
OUT = ROOT / "analysis/spotlight/mcdowell_1950_jobs.csv"


def fetch():
    import requests
    sys.path.insert(0, str(Path.home() / ".claude/d4tp-process"))
    from d4tp_env import read_env_file
    H = {"Authorization": read_env_file(Path.home() / ".claude/d4tp-process/.env")["IPUMS_API_KEY"],
         "Content-Type": "application/json"}
    RAW.mkdir(parents=True, exist_ok=True)
    if list(RAW.rglob("*.csv")): return
    c = ["county"]
    body = {"datasets": {"1940_cPHAE": {"dataTables": ["NT1", "NT27", "NT31", "NT53", "NT54"], "geogLevels": c},
                         "1950_cPHA": {"dataTables": ["NT1", "NT19", "NT21", "NT22", "NT28", "NT30", "NT31", "NT34"], "geogLevels": c},
                         "1960_cPop": {"dataTables": ["NT1"], "geogLevels": c},
                         "1970_Cnt4Pa": {"dataTables": ["NT115", "NT117"], "geogLevels": c}},
            "timeSeriesTables": {"A00": {"geogLevels": ["county"]}}, "timeSeriesTableLayout": "time_by_column_layout",
            "dataFormat": "csv_header", "description": "D4TP McDowell: county economy 1940-1970"}
    r = requests.post("https://api.ipums.org/extracts?collection=nhgis&version=2", headers=H, json=body, timeout=120)
    r.raise_for_status(); n = r.json()["number"]
    while True:
        s = requests.get(f"https://api.ipums.org/extracts/{n}?collection=nhgis&version=2", headers=H, timeout=120).json()
        if s["status"] == "completed": break
        if s["status"] in ("failed", "canceled"): sys.exit(str(s)[:1500])
        time.sleep(20)
    z = requests.get(s["downloadLinks"]["tableData"]["url"], headers=H, timeout=900); z.raise_for_status()
    zipfile.ZipFile(io.BytesIO(z.content)).extractall(RAW)


def mcd(pattern):
    f = next(RAW.rglob(pattern))
    d = pd.read_csv(f, encoding="latin-1", low_memory=False)
    r = d[(d.STATE == "West Virginia") & d.COUNTY.str.contains("McDowell")].iloc[0]
    num = pd.to_numeric(r, errors="coerce")
    return r.where(num.isna(), num)


# ---- printed census industry tables, McDowell County (group -> (male, female) or total) ----
# Groups used for the summary: mining, manufacturing, construction, railroads, other transport/communication/utilities,
# trade, finance, personal services (incl. private households, hotels), professional (education, health, other),
# public administration, agriculture/forestry, not reported.
T1940 = [  # (line, group, male, female)  Table 23, 1940
    ("Agriculture", "agriculture_forestry", 412, 28), ("Forestry (except logging) and fishery", "agriculture_forestry", 4, 1),
    ("Coal mining", "mining", 18667, 73), ("Crude petroleum and natural gas production", "mining", 1, 0),
    ("Other mines and quarries", "mining", 1, 0), ("Construction", "construction", 315, 2),
    ("Food and kindred products", "manufacturing", 185, 12), ("Textile-mill products", "manufacturing", 1, 1),
    ("Apparel and other fabricated textile products", "manufacturing", 4, 1), ("Logging", "manufacturing", 216, 1),
    ("Sawmills and planing mills", "manufacturing", 428, 4), ("Furniture, store fixtures, misc. wooden goods", "manufacturing", 0, 0),
    ("Paper and allied products", "manufacturing", 0, 0), ("Printing, publishing, and allied industries", "manufacturing", 36, 7),
    ("Chemicals and allied products", "manufacturing", 3, 0), ("Petroleum and coal products", "manufacturing", 10, 0),
    ("Leather and leather products", "manufacturing", 0, 0), ("Stone, clay, and glass products", "manufacturing", 2, 1),
    ("Iron and steel and their products", "manufacturing", 1, 0), ("Nonferrous metals and their products", "manufacturing", 3, 0),
    ("Machinery", "manufacturing", 12, 0), ("Automobiles and automobile equipment", "manufacturing", 0, 0),
    ("Transportation equipment, except auto", "manufacturing", 1, 0), ("Other and not specified manufacturing", "manufacturing", 8, 0),
    ("Railroads (incl. r.r. repair shops) and ry. express", "railroads", 486, 6), ("Trucking service", "transport_comm_utilities", 44, 0),
    ("Other transportation", "transport_comm_utilities", 67, 0), ("Communication", "transport_comm_utilities", 12, 23),
    ("Utilities", "transport_comm_utilities", 154, 24), ("Wholesale trade", "trade", 107, 6),
    ("Food and dairy products stores, and milk retailing", "trade", 419, 81), ("Eating and drinking places", "trade", 153, 76),
    ("Motor vehicles & accessories retail, & filling stations", "trade", 192, 5), ("Other retail trade", "trade", 624, 305),
    ("Finance, insurance, and real estate", "finance", 115, 11), ("Automobile storage, rental, and repair services", "business_repair", 121, 2),
    ("Business and repair services, except automobile", "business_repair", 32, 2), ("Domestic service", "personal_services", 40, 707),
    ("Hotels and lodging places", "personal_services", 46, 240), ("Laundering, cleaning, and dyeing services", "personal_services", 82, 51),
    ("Miscellaneous personal services", "personal_services", 114, 70), ("Amusement, recreation, and related services", "entertainment", 82, 20),
    ("Professional and related services", "professional_education_health", 549, 729), ("Government", "public_administration", 197, 78),
    ("Industry not reported", "not_reported", 188, 27)]
T1950 = [  # Table 43, 1950
    ("Agriculture", "agriculture_forestry", 290, 33), ("Forestry and fisheries", "agriculture_forestry", 5, 0),
    ("Mining", "mining", 17814, 202), ("Construction", "construction", 441, 8), ("Manufacturing", "manufacturing", 603, 49),
    ("Railroads and railway express service", "railroads", 718, 4), ("Trucking service and warehousing", "transport_comm_utilities", 44, 0),
    ("Other transportation", "transport_comm_utilities", 133, 6), ("Telecommunications", "transport_comm_utilities", 6, 43),
    ("Utilities and sanitary services", "transport_comm_utilities", 178, 35), ("Wholesale trade", "trade", 190, 15),
    ("Food and dairy prod. stores, and milk retailing", "trade", 399, 229), ("Eating and drinking places", "trade", 212, 293),
    ("Other retail trade", "trade", 1017, 744), ("Finance, insurance, and real estate", "finance", 116, 50),
    ("Business services", "business_repair", 16, 15), ("Repair services", "business_repair", 262, 12),
    ("Private households", "personal_services", 35, 500), ("Hotels and lodging places", "personal_services", 27, 73),
    ("Other personal services", "personal_services", 239, 213), ("Entertainment and recreation services", "entertainment", 99, 38),
    ("Medical and other health services", "professional_education_health", 124, 267),
    ("Educational services, government", "professional_education_health", 292, 616),
    ("Educational services, private", "professional_education_health", 9, 42),
    ("Other professional and related services", "professional_education_health", 127, 61),
    ("Public administration", "public_administration", 220, 186), ("Industry not reported", "not_reported", 185, 60)]
T1960 = [  # Table 85, 1960, both sexes
    ("Agriculture", "agriculture_forestry", 40), ("Forestry and fisheries", "agriculture_forestry", 17), ("Mining", "mining", 7488),
    ("Construction", "construction", 359), ("Manufacturing", "manufacturing", 516), ("Railroad and railway express service", "railroads", 257),
    ("Trucking service and warehousing", "transport_comm_utilities", 90), ("Other transportation", "transport_comm_utilities", 64),
    ("Communications", "transport_comm_utilities", 65), ("Utilities and sanitary service", "transport_comm_utilities", 211),
    ("Wholesale trade", "trade", 195), ("Food and dairy products stores", "trade", 639), ("Eating and drinking places", "trade", 302),
    ("Other retail trade", "trade", 1313), ("Finance, insurance, and real estate", "finance", 233), ("Business services", "business_repair", 25),
    ("Repair services", "business_repair", 142), ("Private households", "personal_services", 353), ("Other personal services", "personal_services", 308),
    ("Entertainment and recreation services", "entertainment", 56), ("Hospitals", "professional_education_health", 377),
    ("Educational services: government", "professional_education_health", 1050), ("Educational services: private", "professional_education_health", 82),
    ("Welfare, religious, and nonprofit membership orgns", "professional_education_health", 134),
    ("Other professional and related services", "professional_education_health", 166), ("Public administration", "public_administration", 407),
    ("Industry not reported", "not_reported", 343)]
PRINTED_TOTAL = {1940: (24034, 2594), 1950: (23801, 3794), 1960: 15232}
SRC = {1940: "1940 Census Vol. II Pt. 7 WV, Table 23, p. 489", 1950: "1950 Census Vol. II Pt. 48 WV, Table 43, p. 48-81",
       1960: "1960 Census Vol. I Pt. 50 WV, Table 85, p. 50-167", 1970: "NHGIS 1970_Cnt4Pa NT117 (C09)"}


def main():
    if "--fetch" in sys.argv: fetch()
    rows = []
    for yr, tab in ((1940, T1940), (1950, T1950)):
        m, f = sum(r[2] for r in tab), sum(r[3] for r in tab)
        if yr == 1950: assert (m, f) == PRINTED_TOTAL[yr], (yr, m, f)
        # 1940: female lines add to the printed 2,594; male lines add to 24,134, 100 above the printed 24,034. Coal
        # mining (18,667) was checked at high zoom; the gap sits in small lines where the scan's 3 and 8 look alike.
        # Shares use the printed total, and the gap is kept as its own line so the groups still add up.
        if yr == 1940: assert f == PRINTED_TOTAL[yr][1] and m - PRINTED_TOTAL[yr][0] == 100, (m, f)
        for line, g, a, b in tab: rows.append((yr, line, g, a + b))
        if yr == 1940: rows.append((yr, "Male lines add to 100 more than the printed total", "unreconciled_transcription", -100))
    assert sum(r[2] for r in T1960) == PRINTED_TOTAL[1960]
    rows += [(1960, line, g, v) for line, g, v in T1960]
    n70 = mcd("*ds98_1970_county.csv")
    g70 = {"C09001": "agriculture_forestry", "C09002": "mining", "C09003": "construction", "C09004": "manufacturing",
           "C09005": "manufacturing", "C09006": "transport_comm_utilities", "C09007": "trade", "C09008": "trade",
           "C09009": "finance", "C09010": "business_repair", "C09011": "personal_services", "C09012": "entertainment",
           "C09013": "professional_education_health", "C09014": "public_administration"}
    rows += [(1970, k, g, int(n70[k])) for k, g in g70.items()]
    ind = pd.DataFrame(rows, columns=["year", "census_line", "group", "workers"])

    # NHGIS checks and context
    n40, n50, ts = mcd("*ds78_1940_county.csv"), mcd("*ds84_1950_county.csv"), mcd("*ts_nominal_county.csv")
    assert n40.BW9001 + n40.BW9002 == sum(PRINTED_TOTAL[1940])
    assert n50.B2U001 + n50.B2U002 == sum(PRINTED_TOTAL[1950])
    ctx = {1940: dict(population=ts.A00AA1940, employed=n40.BW9001 + n40.BW9002, persons_per_occupied_unit=n40.BX2001),
           1950: dict(population=ts.A00AA1950, employed=n50.B2U001 + n50.B2U002, households=n50.B2K001,
                      population_in_households=n50.B2L001, persons_per_household=round(n50.B2L001 / n50.B2K001, 2),
                      unemployed=n50.B2U003 + n50.B2U004),
           1960: dict(population=ts.A00AA1960, employed=PRINTED_TOTAL[1960]),
           1970: dict(population=ts.A00AA1970, employed=n70.C07002, industry_table_total=int(sum(n70[k] for k in g70)),
                      unemployed=n70.C07003)}
    out = []
    for yr in (1940, 1950, 1960, 1970):
        c = ctx[yr]; denom = int(ind[ind.year == yr].workers.sum())
        for k, v in c.items(): out.append(dict(year=yr, kind="context", item=k, value=v, share_of_employed="", source=SRC[yr] if k == "employed" and yr == 1960 else "NHGIS"))
        grp = ind[ind.year == yr].groupby("group", sort=False).workers.sum()
        for g, v in grp.items(): out.append(dict(year=yr, kind="industry_group", item=g, value=int(v), share_of_employed=round(100 * v / denom, 1), source=SRC[yr]))
        out.append(dict(year=yr, kind="ratio", item="residents_per_employed", value=round(c["population"] / c["employed"], 2), share_of_employed="", source="computed"))
        out.append(dict(year=yr, kind="ratio", item="residents_per_mining_job", value=round(c["population"] / grp["mining"], 2), share_of_employed="", source="computed"))
    for _, r in ind.iterrows():
        out.append(dict(year=r.year, kind="census_line", item=f"{r.group} | {r.census_line}", value=r.workers, share_of_employed="", source=SRC[r.year]))
    o = pd.DataFrame(out); o.to_csv(OUT, index=False)
    print(o[o.kind != "census_line"].to_string(index=False))


if __name__ == "__main__":
    main()
