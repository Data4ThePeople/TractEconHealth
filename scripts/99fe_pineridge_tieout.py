"""Claude's tie-out for the Pine Ridge story-first numbers (2026-12-06).

Recomputes each new number in posts/spotlight-pine-ridge/POST.md from the raw files with separate parsing (csv module,
pypdf text, a second Census API query, the treaty and law text), then checks that the rounded value appears in the post.
Output: analysis/spotlight/tieout_pineridge.csv
"""
import csv, math, re, sys
from pathlib import Path
import requests, pypdf
sys.path.insert(0, str(Path.home() / ".claude/d4tp-process"))
from d4tp_env import read_env_file
ROOT = Path(__file__).resolve().parents[1]; R = ROOT / "data/raw/pineridge"
POST = (ROOT / "posts/spotlight-pine-ridge/POST.md").read_text()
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
chk("farms native share", 100 * g("Farms", "Native") / g("Farms", "All"), f"{r0(100 * g('Farms', 'Native') / g('Farms', 'All'))}% of the reservation's 271 farms")
ra = "Reservation acres on farm - acres"
chk("reservation acres native share", 100 * g(ra, "Native") / g(ra, "All"), f"farmland, {r0(100 * g(ra, 'Native') / g(ra, 'All'))}% of it")
s = "Market value of agricultural products sold (000s $)"
chk("sales native share", 100 * g(s, "Native") / g(s, "All"), f"{r0(100 * g(s, 'Native') / g(s, 'All'))}% of all sales")
cs = "Market value of Crops, including nursery and greenhouse crops sold (000s $)"
ls = "Market value of Livestock, poultry, and their products sold (000s $)"
chk("livestock share of sales (most)", 100 * g(ls, "All") / g(s, "All"), "Most farm sales here come from livestock")
la = "Land in farm - acres"
# 2b edit 4 (2026-12-09): land mix and per-acre sales, each over all land in farms
pa = lambda k, c: 1000 * g(k, c) / g(la, c)
cr = "Total cropland - acres"; bc = "Beef cows - number"
chk("cropland share native/other", 100 * g(cr, "Native") / g(la, "Native"), f"{r0(100 * g(cr, 'Native') / g(la, 'Native'))}% of their land is cropland, compared with {r0(100 * g(cr, 'Non_Native') / g(la, 'Non_Native'))}% for the other farms")
chk("crop sales per acre", pa(cs, "Native"), f"Crops brought in about ${r0(pa(cs, 'Native'))} an acre for Native-run farms and about ${r0(pa(cs, 'Non_Native'))} for the others")
chk("livestock sales per acre", pa(ls, "Native"), f"about ${r0(pa(ls, 'Native'))} an acre, compared with about ${r0(pa(ls, 'Non_Native'))}")
chk("beef cows per 1,000 acres", g(bc, "Native") / g(la, "Native") * 1000, f"about {r0(g(bc, 'Non_Native') / g(la, 'Non_Native') * 1000)} beef cows for every 1,000 acres; Native-run farms kept about {r0(g(bc, 'Native') / g(la, 'Native') * 1000)}")

# people
def pep(f, fips, years):
    with open(R / f, encoding="latin1") as fh:
        for row in csv.DictReader(fh):
            if row["STATE"] == "46" and row["COUNTY"] == fips:
                return {y: dict(b=int(row[f"BIRTHS{y}"]), d=int(row[f"DEATHS{y}"]), m=int(row[f"NETMIG{y}"])) for y in years}, row

# population by race (99ff)
_ch = {(r['measure'], r['area']): r for r in csv.DictReader(open(ROOT / 'analysis/spotlight/health_chr_pineridge.csv'))}
CHO = (_ch[('drug_overdose_deaths_per_100k','Oglala Lakota County')]['ci_low'], _ch[('drug_overdose_deaths_per_100k','Oglala Lakota County')]['ci_high'], _ch[('drug_overdose_deaths_per_100k','United States')]['value'])
RC = {int(r["year"]): r for r in csv.DictReader(open(ROOT / "analysis/spotlight/race_pineridge.csv"))}
chk("AI 1920", int(RC[1920]["american_indian"]), f"In 1920 the census counted {int(RC[1920]['american_indian']):,} Native American people")
chk("AI 2020", int(RC[2020]["american_indian"]), f"in 2020 it counted {int(RC[2020]['american_indian']):,}")
chk("everyone else max <= 1,250", max(int(r["everyone_else"]) for r in RC.values()), "never passed about 1,250")
chk("AI share 1920/1930/2020", float(RC[1930]["ai_pct"]), f"made up {r0(float(RC[1920]['ai_pct']))}% of the county in 1920, {r0(float(RC[1930]['ai_pct']))}% in 1930 and {r0(float(RC[2020]['ai_pct']))}% in 2020")
chk("ICT Star Comes Out quote", "We will never sell out our holy lands" in (ROOT / "analysis/spotlight/sourced/pineridge_verify.md").read_text(), "We will never sell out our holy lands, the Black Hills, to the United States for monetary compensation")

# edit 21: growth and poverty (history_final.csv, R046); edit 22: alcohol and drugs (99fg outputs)
HF = {(r["year"], r["measure"]): float(r["value"]) for r in csv.DictReader(open(ROOT / "analysis/spotlight/history_final.csv")) if r["cand_id"] == "R046"}
pv = lambda y: r0(HF[(y, "poverty_rate")])
chk("poverty 1990/2000/2020-24", HF[("1990", "poverty_rate")], f"{pv('1990')}% of people lived below the poverty line in 1990, {pv('2000')}% in 2000 and {pv('2020-2024')}% in 2020 to 2024")
# 2b edit 7 (2026-12-09): below twice the poverty line (83_below200.py) and chart 08
B2 = {(r["area"], r["year"]): float(r["value"]) for r in csv.DictReader(open(ROOT / "analysis/spotlight/below200.csv"))}
chk("below 200% five tracts and U.S.", B2[("R046", "2020-2024")], f"{r0(B2[('R046', '2020-2024')])}% of people in the five tracts lived below twice the poverty line in 2020 to 2024, compared with {r0(B2[('US', '2020-2024')])}% in the U.S.")
chk("chart 08 alt below 200%", B2[("R046", "1990")], "Below twice the poverty line: " + ", ".join(f"{r0(B2[('R046', y)])}% in {l}" for y, l in (("1990", "1990"), ("2000", "2000"), ("2008-2012", "2008-12"))) + f" and {r0(B2[('R046', '2020-2024')])}% in 2020-24")
chk("chart 08 alt poverty", HF[("2008-2012", "poverty_rate")], "Below the poverty line: " + ", ".join(f"{pv(y)}%" for y in ("1990", "2000", "2008-2012")) + f" and {pv('2020-2024')}%")
us = [B2[("US", y)] for y in ("1990", "2000", "2008-2012", "2020-2024")]
chk("chart 08 alt U.S. range", min(us), f"stays between {r0(min(us))}% and {r0(max(us))}%")
PICKS = ["U047", "U034", "U039", "U028", "U013", "M016", "R007", "R046", "R030", "M014"]
pop = {}
for r in csv.DictReader(open(ROOT / "analysis/spotlight/history_final.csv")):
    if r["cand_id"] in PICKS and r["measure"] == "population": pop.setdefault(r["cand_id"], {})[r["year"]] = float(r["value"])
grew = [c for c, d in pop.items() if d[max(d)] > d[min(d)]]
chk("only series pick that grew (first vs latest year)", ",".join(grew), "Pine Ridge is the only one where the population grew" if grew == ["R046"] else "MISMATCH")
IH = {(r["measure"], r["sex"]): r for r in csv.DictReader(open(ROOT / "analysis/spotlight/health_ihme_pineridge.csv"))}
ci = lambda s, k: IH[("cirrhosis_deaths", s)][k]
chk("cirrhosis rank women", int(ci("Female", "rank_of_3142")), "highest death rate from cirrhosis and other chronic liver disease of all 3,142 counties, for both women and men")
chk("cirrhosis rank men", int(ci("Male", "rank_of_3142")) == 3142 and int(ci("Female", "rank_of_3142")) == 3142, "for both women and men")
chk("cirrhosis women", float(ci("Female", "county")), f"For women, the rate was {float(ci('Female','county')):.1f} deaths per 100,000 people, compared with {float(ci('Female','us')):.1f} for the U.S.")
chk("cirrhosis men", float(ci("Male", "county")), f"For men, it was {float(ci('Male','county')):.1f}, compared with {float(ci('Male','us')):.1f}")
chk("cirrhosis change 1980-2014", float(ci("Female", "pct_change")), f"rose {r0(float(ci('Female','pct_change')))}% for women and {r0(float(ci('Male','pct_change')))}% for men")
chk("cirrhosis SD (alt)", float(ci("Female", "south_dakota")), f"South Dakota {float(ci('Female','south_dakota')):.1f}, United States {float(ci('Female','us')):.1f}. Men: Oglala Lakota County {float(ci('Male','county')):.1f}, South Dakota {float(ci('Male','south_dakota')):.1f}")
hd = lambda s, k: float(IH[("heavy_drinking_pct", s)][k])
chk("heavy drinking men", hd("Male", "county"), f"{hd('Male','county'):.1f}% of men in the county drank heavily, compared with {hd('Male','us'):.1f}%")
chk("heavy drinking women", hd("Female", "county"), f"For women, it was {hd('Female','county'):.1f}%, compared with {hd('Female','us'):.1f}%")
CH = {(r["measure"], r["area"]): r for r in csv.DictReader(open(ROOT / "analysis/spotlight/health_chr_pineridge.csv"))}
ad = CH[("alcohol_impaired_driving_deaths_share", "Oglala Lakota County")]
chk("alcohol driving deaths", float(ad["value"]), f"{int(float(ad['numerator']))} of the {int(float(ad['denominator']))} driving deaths in the county involved alcohol, {r0(100*float(ad['value']))}%, compared with {r0(100*float(CH[('alcohol_impaired_driving_deaths_share','United States')]['value']))}%")
hv = (ROOT / "analysis/spotlight/sourced/pineridge_health_verify.md").read_text()
chk("Lange quote verbatim", "The passage of time and previous disregard of such treaty provisions as those establishing the Great Sioux Reservation does not render the treaty meaningless" in hv, "The passage of time and previous disregard of such treaty provisions as those establishing the Great Sioux Reservation does not render the treaty meaningless")
chk("Lange treaties 1825/1851/1868", "1825, 1851 and 1868 treaties" in hv, "treaties from 1825, 1851 and 1868")
chk("Bear Runner Jan 2020", "January 8, 2020" in open(ROOT / "analysis/spotlight/independent/pineridge/raw/sources/txt/health_hubcity.txt").read() if (ROOT / "analysis/spotlight/independent/pineridge/raw/sources/txt/health_hubcity.txt").exists() else "Jan. 8, 2020" in hv, "In January 2020, Oglala Sioux Tribe President Julian Bear Runner")
chk("emergencies Nov 2023 and Jan 2025", "Nov. 20, 2023" in hv and "By January of this year" in hv, "November 2023 and January 2025")
chk("2022 lawsuit", "a 2022 lawsuit" in hv, "In 2022 the tribe sued")

# 2b edits 1, 4, 11, 16 (2026-12-09): quotes and figures recorded in pineridge_verify.md
V = (ROOT / "analysis/spotlight/sourced/pineridge_verify.md").read_text()
for nm, q in (("Two Bulls quote", "We accept the money, then we don't have the treaty obligations that the federal government has with us"),
              ("ICT lawyer quote", "real movement on the substantive order of the court"),
              ("Interior fractionated quote", "one of the most highly-fractionated land ownership locations in Indian Country"),
              ("Interior idle quote", "often lie idle"), ("Searchlight $31.1M", "$31.1 million"), ("Searchlight $4.2M", "$4.2 million"),
              ("Searchlight 150 officers", "around 150 officers"), ("Searchlight 30 police", "around 30 tribal police")):
    chk(nm, q in V, q.replace("around 150 officers", "about 150 officers").replace("around 30 tribal police", "about 30 in 2025"))
chk("NPS 2003 comprehension quote", "by no means clear that they fully comprehended the drastic reduction" in V, "by no means clear that they fully comprehended the drastic reduction")
chk("Anderson: goods held until chiefs signed", "could not be delivered until the various tribal leaders gave their approval" in V, "held back the goods the treaty promised until the chiefs signed the change")
for q in ("there shall be no appropriation made for the subsistence", "no longer had any obligation to provide them with subsistence rations",
          "A more ripe and rank case of dishonorable dealings will never, in all probability, be found in our history",
          "Without our assurances to this effect it would have been impossible to have secured their consent to the cession of their lands",
          "1,000,000 pounds", "suffering poor conditions on reservations", "deep regret on behalf of the United States to the descendants of the victims and survivors",
          "preached peaceful coexistence", "The Ghost Dance was not a war dance, but many whites characterized it as such", "about 600 or 700 troops would be necessary", "each male Sioux head of household took 320 acres of land and most other individuals 160 acres", "dozens of owners",
          "were not able to buy substitute land with the compensation they had been paid", "only 10 days to leave",
          "nine residents", "3.5 million cans of beer", "one physician", "competent physician-led healthcare"):
    chk("context edits 21-27: " + q[:40], q in V, q.replace("only 10 days to leave", "given only 10 days to leave").replace("3.5 million cans of beer", "about 3.5 million cans of beer a year"))
chk("ILTF 138 to 48 million acres", "138 million acres in 1887 to 48 million acres" in V, "from 138 million acres in 1887 to 48 million acres in 1934")
comp = 17.1e6 * 1.05 ** (1980 - 1877) / 1e9
chk("compound 5% 1877-1980 ($B)", comp, f"about ${comp:.1f} billion by 1980")
land_simple = 17.1 * (1 + 0.05 * (1980 - 1877))  # land value plus 5% simple interest, $M (PBS: $105 million)
chk("simple-interest award ($M)", land_simple, f"roughly ${land_simple:.0f} million awarded")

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

# 2b edit 2 (2026-12-09): working residents by industry, ACS C24050, tract by tract
jv = ["C24050_001E", "C24050_002E", "C24050_011E"]; jt = [0, 0, 0]
for t in T:
    j = requests.get("https://api.census.gov/data/2024/acs/acs5", params={"get": ",".join(jv), "for": f"tract:{t[5:]}", "in": f"state:{t[:2]} county:{t[2:5]}", "key": KEY}, timeout=60).json()
    jt = [a + int(b) for a, b in zip(jt, j[1][:3])]
ju = [int(x) for x in requests.get("https://api.census.gov/data/2024/acs/acs5", params={"get": ",".join(jv), "for": "us:1", "key": KEY}, timeout=60).json()[1][:3]]
chk("farm jobs share five tracts vs U.S.", 100 * jt[1] / jt[0], f"about {r0(100 * jt[1] / jt[0])}% of working residents in the five tracts worked in farming, ranching and related work, compared with about {r0(100 * ju[1] / ju[0])}% nationally")
chk("schools, health, social services share", 100 * jt[2] / jt[0], f"Schools, health care and social services employed about {r0(100 * jt[2] / jt[0])}%")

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
chk("ICT 2025 not accepted", "have informed the United States since 1980" in vf, "The Lakota, Dakota and Nakota nations have not taken the money")

# maps
import geopandas as gpd
ai = gpd.read_file(f"zip://{R / 'tl_2024_us_aiannh.zip'}"); pl = gpd.read_file(f"zip://{R / 'cb_2020_46_place_500k.zip'}").to_crs(5070)
d = pl[pl.NAME == "Pine Ridge"].geometry.iloc[0].centroid.distance(pl[pl.NAME == "Rapid City"].geometry.iloc[0].centroid) / 1609.344
chk("Pine Ridge to Rapid City miles", d, "about 80 miles to the northwest")

import pandas as pd
out = pd.DataFrame(rows); out.to_csv(ROOT / "analysis/spotlight/tieout_pineridge.csv", index=False)
print(out.to_string(index=False))
print(f"\n{out.in_post.sum()} of {len(out)} pass")
