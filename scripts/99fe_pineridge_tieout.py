"""Claude's tie-out for the Pine Ridge story-first numbers (2026-12-06).

Recomputes each new number in posts/spotlight-pine-ridge/POST_v2.md from the raw files with separate parsing (csv module,
pypdf text, a second Census API query, the treaty and law text), then checks that the rounded value appears in the post.
Output: analysis/spotlight/tieout_pineridge.csv
"""
import csv, math, re, sys
from pathlib import Path
import requests, pypdf
sys.path.insert(0, str(Path.home() / ".claude/d4tp-process"))
from d4tp_env import read_env_file
ROOT = Path(__file__).resolve().parents[1]; R = ROOT / "data/raw/pineridge"
POST = (ROOT / "posts/spotlight-pine-ridge/POST_v2.md").read_text()
KEY = read_env_file(Path.home() / ".claude/d4tp-process/.env")["CENSUS_API_KEY"]
rows = []


def chk(name, value, text):
    ok = text in POST
    rows.append(dict(check=name, value=value, post_text=text, in_post=ok))


def r0(x): return int(math.floor(x + 0.5))


# farms
ag = {}
with open(R / "amindian2022.csv", encoding="latin1") as f:
    for row in csv.DictReader(f):
        if row["Tribe"] == "Pine Ridge": ag[row["Characteristic"]] = row
g = lambda k, c: float(ag[k][c].replace(",", ""))
chk("farms all", g("Farms", "All"), "271 farms")
chk("farms native", g("Farms", "Native"), "Of those, 158")
chk("farms native share", 100 * g("Farms", "Native") / g("Farms", "All"), f"farms {r0(100 * g('Farms', 'Native') / g('Farms', 'All'))}%")
ra = "Reservation acres on farm - acres"
chk("reservation acres native share", 100 * g(ra, "Native") / g(ra, "All"), f"farmland, {r0(100 * g(ra, 'Native') / g(ra, 'All'))}% of it")
s = "Market value of agricultural products sold (000s $)"
chk("sales native share", 100 * g(s, "Native") / g(s, "All"), f"{r0(100 * g(s, 'Native') / g(s, 'All'))}% of all sales")
cs = "Market value of Crops, including nursery and greenhouse crops sold (000s $)"
chk("crop sales native share", 100 * g(cs, "Native") / g(cs, "All"), f"crop sales {r0(100 * g(cs, 'Native') / g(cs, 'All'))}%")
ls = "Market value of Livestock, poultry, and their products sold (000s $)"
chk("livestock share of sales (most)", 100 * g(ls, "All") / g(s, "All"), "Most farm sales here come from livestock")
chk("livestock native share (alt)", 100 * g(ls, "Native") / g(ls, "All"), f"livestock sales {r0(100 * g(ls, 'Native') / g(ls, 'All'))}%")
la = "Land in farm - acres"
chk("other land off reservation", 100 * g(ra, "Non_Native") / g(la, "Non_Native"), f"Most of the other farms' land, {r0(100 - 100 * g(ra, 'Non_Native') / g(la, 'Non_Native'))}%, is off the reservation")
chk("sales per acre other", 1000 * g(s, "Non_Native") / g(la, "Non_Native"), f"about ${r0(1000 * g(s, 'Non_Native') / g(la, 'Non_Native'))} for every acre")
chk("sales per acre native", 1000 * g(s, "Native") / g(la, "Native"), f"compared with about ${r0(1000 * g(s, 'Native') / g(la, 'Native'))} for Native-run farms")
chk("hired labor native $M", g("Hired farm labor (000s $)", "Native") / 1000, f"${g('Hired farm labor (000s $)', 'Native') / 1000:.1f} million for hired farm labor")

# people
def pep(f, fips, years):
    with open(R / f, encoding="latin1") as fh:
        for row in csv.DictReader(fh):
            if row["STATE"] == "46" and row["COUNTY"] == fips:
                return {y: dict(b=int(row[f"BIRTHS{y}"]), d=int(row[f"DEATHS{y}"]), m=int(row[f"NETMIG{y}"])) for y in years}, row
a, _ = pep("co-est2009-alldata.csv", "113", range(2001, 2010))
b, _ = pep("co-est2020-alldata.csv", "102", range(2011, 2021))
c, rc = pep("co-est2024-alldata.csv", "102", range(2021, 2025))
avg = lambda d, k: sum(v[k] for v in d.values()) / len(d)
chk("births avg 2001-09", avg(a, "b"), f"about {r0(avg(a, 'b'))} births, {r0(avg(a, 'd'))} deaths and {r0(-avg(a, 'm'))} more people moving out")
chk("births avg 2021-24", avg(c, "b"), f"about {r0(avg(c, 'b'))} births, {r0(avg(c, 'd'))} deaths and {r0(-avg(c, 'm'))} more people moving out")
chk("births change", 100 * (avg(c, "b") / avg(a, "b") - 1), f"Births fell {r0(-100 * (avg(c, 'b') / avg(a, 'b') - 1))}%")
chk("deaths change", 100 * (avg(c, "d") / avg(a, "d") - 1), f"deaths rose {r0(100 * (avg(c, 'd') / avg(a, 'd') - 1))}%")
allm = {**a, **b, **c}; pos = [y for y, v in allm.items() if v["m"] > 0]
chk("years with net in-moves", len(pos), "in all but two of the years with estimates since 2001")
chk("estimate base 2020", int(rc["ESTIMATESBASE2020"]), f"from {int(rc['ESTIMATESBASE2020']):,} in April 2020")
chk("estimate 2024", int(rc["POPESTIMATE2024"]), f"to {int(rc['POPESTIMATE2024']):,} in July 2024")
chk("births 2001 (chart label)", a[2001]["b"], f"Births: {a[2001]['b']} in 2001")
chk("births 2024 (chart label)", c[2024]["b"], f"falling to {c[2024]['b']} in 2024")
chk("deaths 2001 (chart label)", a[2001]["d"], f"Deaths: {a[2001]['d']} in 2001")
chk("deaths 2024 (chart label)", c[2024]["d"], f"{c[2024]['d']} in 2024")

# population by race (99ff)
RC = {int(r["year"]): r for r in csv.DictReader(open(ROOT / "analysis/spotlight/race_pineridge.csv"))}
chk("AI 1920", int(RC[1920]["american_indian"]), f"In 1920 the census counted {int(RC[1920]['american_indian']):,} American Indian people")
chk("AI 2020", int(RC[2020]["american_indian"]), f"in 2020 it counted {int(RC[2020]['american_indian']):,}")
chk("everyone else max <= 1,250", max(int(r["everyone_else"]) for r in RC.values()), "never passed about 1,250")
chk("AI share 1930", float(RC[1930]["ai_pct"]), f"from {r0(float(RC[1930]['ai_pct']))}% in 1930 to {r0(float(RC[2020]['ai_pct']))}% in 2020")
chk("everyone else 2020 (alt)", int(RC[2020]["everyone_else"]), f"and is {int(RC[2020]['everyone_else'])} in 2020")
chk("ICT Star Comes Out quote", "We will never sell out our holy lands" in (ROOT / "analysis/spotlight/sourced/pineridge_verify.md").read_text(), "We will never sell out our holy lands, the Black Hills, to the United States for monetary compensation")

# coverage: second query, group-free, tract by tract
T = ["46102941000", "46102941100", "46102941200", "46071941200", "46007941200"]
num = den = 0
for t in T:
    j = requests.get("https://api.census.gov/data/2024/acs/acs5", params={"get": "B27010_033E,B27010_050E,B27010_018E,B27010_034E",
                     "for": f"tract:{t[5:]}", "in": f"state:{t[:2]} county:{t[2:5]}", "key": KEY}, timeout=60).json()
    v = [int(x) for x in j[1][:4]]; num += v[0] + v[1]; den += v[2] + v[3]
chk("uninsured 19-64 five tracts", 100 * num / den, f"{r0(100 * num / den)}% of adults ages 19 to 64 in these tracts show as uninsured")
for geo, lab in (("state:46", "SD"), ("us:1", "US")):
    j = requests.get("https://api.census.gov/data/2024/acs/acs5", params={"get": "B27010_033E,B27010_050E,B27010_018E,B27010_034E", "for": geo, "key": KEY}, timeout=60).json()
    v = [int(x) for x in j[1][:4]]
    chk(f"uninsured 19-64 {lab}", 100 * (v[0] + v[1]) / (v[2] + v[3]), "compared with 12% in South Dakota and the country")

# state Medicaid records (pypdf, own regex)
for yr in (2024, 2025):
    t = "\n".join(p.extract_text() or "" for p in pypdf.PdfReader(R / f"sd_{yr}_medicaid_report.pdf").pages)
    m = re.search(r"Oglala Lakota\s+([\d,]+)\s+([\d,]+)\s+([\d.]+)%", t)
    n, d = int(m[1].replace(",", "")), int(m[2].replace(",", ""))
    if yr == 2025:
        chk("SFY25 enrolled count", n, f"an average of {n:,} people in Oglala Lakota County")
        chk("SFY25 enrolled share", 100 * n / d, f"{r0(100 * n / d)}% of the county's estimated population")
        chk("SFY25 statewide", float(re.search(r"entire state of South Dakota, (\d+)%", t)[1]), "Statewide, the share was 16%")
        chk("expansion date", "July 1st 2023" in t, "on July 1, 2023, under Constitutional Amendment D")
        q = "While Indian Health Services (IHS) is responsible for providing health care to American Indians, South Dakota Medicaid serves as the safety net for this population"
        chk("SD Medicaid quote verbatim", q in re.sub(r"\s+", " ", t), "\"serves as the safety net for this population,\"")
        chk("SD Medicaid pays for IHS care", "reimburse services accessed through the IHS system" in re.sub(r"\s+", " ", t), "pays for care people get through the Indian Health Service")
    else:
        chk("SFY24 enrolled share (alt)", 100 * n / d, f"Oglala Lakota County {r0(100 * n / d)}% in July 2023 to June 2024")

# treaty and law text
tr = re.sub(r"\s+", " ", re.sub("<[^>]+>", " ", (R / "nara_ftlaramie.html").read_text(errors="ignore")))
q = "The United States hereby agrees to furnish annually, to the Indians, the Physician, Teachers, Carpenter, Miller, Engineer, Farmer, and Blacksmiths"
chk("Article XIII quote verbatim", q in tr, q)
chk("Article IX ten thousand dollars", "ten thousand dollars per annum shall be devoted to the education" in tr, "$10,000 a year on education")
law = re.sub(r"\s+", " ", re.sub("<[^>]+>", " ", (R / "plaw119-21.htm").read_text(errors="ignore")))
chk("71119 Indian exclusion", bool(re.search(r"SEC\. 71119.*?is an Indian or an Urban Indian", law)), "section 71119")
chk("10102 SNAP Indian exception", bool(re.search(r"SEC\. 10102.*?an Indian or an Urban Indian", law)), "(section 10102)")

vf_all = (ROOT / "analysis/spotlight/sourced/pineridge_verify.md").read_text()
# gunnery range, Kneip acreage, IBIA wording (quotes in pineridge_verify.md)
chk("Meadows 2,486 acres Bouquet Table", "except for 2,486 acres on Bouquet Table" in vf_all, "except for 2,486 acres on Bouquet Table, which the Air Force kept")
chk("Meadows 1942 341,726 on the reservation", "In 1942, the U.S. Department of War and Army Air Force took possession of 341,726 acres of land on the Pine Ridge Reservation" in vf_all, "In 1942, the military took 341,726 acres on the Pine Ridge Reservation")
chk("Kneip 7.5 million acres", "in 1877 approximately 7.5 million acres" in vf_all, "about 7.5 million acres")
chk("IBIA do not dispute", "do not dispute that the Pine Ridge Reservation was judicially diminished and that Bennett County was removed" in vf_all, '"do not dispute" that it was removed from the reservation')

# Black Hills award not accepted (quotes in analysis/spotlight/sourced/pineridge_verify.md)
vf = (ROOT / "analysis/spotlight/sourced/pineridge_verify.md").read_text()
chk("PBS 2011 quote verbatim", "The Sioux never wanted the money because the land was never for sale." in vf, "The Sioux never wanted the money because the land was never for sale")
chk("PBS 2011 fund over $1 billion", "worth more than a billion dollars" in vf, "the fund was worth more than $1 billion")
chk("ICT 2025 not accepted", "have informed the United States since 1980" in vf, "The Sioux nations have not taken the money")

# maps
import geopandas as gpd
ai = gpd.read_file(f"zip://{R / 'tl_2024_us_aiannh.zip'}"); pl = gpd.read_file(f"zip://{R / 'cb_2020_46_place_500k.zip'}").to_crs(5070)
d = pl[pl.NAME == "Pine Ridge"].geometry.iloc[0].centroid.distance(pl[pl.NAME == "Rapid City"].geometry.iloc[0].centroid) / 1609.344
chk("Pine Ridge to Rapid City miles", d, "about 80 miles to the northwest")

import pandas as pd
out = pd.DataFrame(rows); out.to_csv(ROOT / "analysis/spotlight/tieout_pineridge.csv", index=False)
print(out.to_string(index=False))
print(f"\n{out.in_post.sum()} of {len(out)} pass")
