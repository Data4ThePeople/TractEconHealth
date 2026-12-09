"""Health care and elder care jobs in Martinsville city (51690) plus Henry County (51089), Virginia, compared with
Virginia and the U.S.

1. BLS QCEW, annual averages, NAICS-based, 1990-2025 ("annual by area" CSV zips,
   https://data.bls.gov/cew/data/files/{year}/csv/{year}_annual_by_area.zip; only the four area files are read, by
   HTTP range requests). 1990-2000 are BLS's NAICS reconstruction of SIC-coded records; 2001 on are coded in NAICS.
   Ownership: own_code 5 (private). Also own_code 0 industry 10 (all ownerships, all industries) for context.
   Industries: 10 total; 31-33 manufacturing; 62 health care and social assistance; 621 ambulatory; 6216 home health
   care services; 622 hospitals; 623 nursing and residential care; 6231 nursing care facilities (skilled nursing);
   6232 residential intellectual/developmental disability, mental health and substance abuse; 6233 continuing care
   retirement communities and assisted living; 6239 other residential care; 624 social assistance; 6241 individual
   and family services; 62412 services for the elderly and persons with disabilities.
   Combined area = city + county. A cell is summed only when both places have a published row (no disclosure_code
   N). A missing row is never read as zero: the 1990-2000 files leave out undisclosed cells instead of flagging them
   N, so missing rows are written as measure "no_row" = 1. Combined pay = summed total wages / summed
   employment. Suppressed cells are left blank (no imputation) and listed as measure "suppressed" = 1.
2. Inflation: CPI-U, U.S. city average, all items, not seasonally adjusted (FRED CPIAUCNS), calendar-year mean of
   monthly values; average pay restated in 2025 dollars.
3. BEA CAEMP25N (2001-2022), area 51929 (Henry + Martinsville), Virginia 51000, U.S. 00000: line 10 total
   employment, 500 manufacturing, 1600 health care and social assistance. Includes the self-employed. (D) = blank.
4. CMS Nursing Home Provider Information (data.cms.gov provider data 4pq5-n9py), Medicare/Medicaid-certified nursing
   homes only: count, certified beds, average residents per day. Places matched on state + countyparish.
   Per 1,000 residents 65+ and 85+: Census vintage 2025 county characteristics (cc-est2025-agesex-all), YEAR 7 = July 1,
   2025. U.S. = 50 states + D.C. (CMS file also has territories; those rows are dropped for the per-1,000 figures).
5. BLS OEWS May 2025 (BLS public API v2, series OEU + area type + area + 000000 + SOC + datatype), Southwest Virginia
   nonmetropolitan area (5100001), Virginia (S5100000) and U.S. (N0000000). SOC 31-1120, 31-1131, 29-2061, 29-1141, 21-1093
   and all occupations. Only May 2025 is in the API; earlier years need the oesm zip files, which BLS refuses to
   scripted downloads. U.S. per-1,000 figures are computed here (BLS does not publish them for the nation). The nonmetro area has 16 counties and
   cities (BLS May 2024 area definitions); its population and the share living in Martinsville + Henry are from the
   same Census file.
Output: analysis/spotlight/care_jobs_martinsville.csv (geography, year, measure, value, source)
"""
import io, sys, zipfile, json
from pathlib import Path
import pandas as pd, requests

sys.path.insert(0, str(Path.home() / ".claude/d4tp-process"))
from d4tp_env import read_env_file

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw/care_jobs_martinsville"; RAW.mkdir(parents=True, exist_ok=True)
OUT = ROOT / "analysis/spotlight/care_jobs_martinsville.csv"
UA = {"User-Agent": "Mozilla/5.0"}
YEARS = range(1990, 2026)
AREAS = {"51690": "Martinsville city", "51089": "Henry County", "51000": "Virginia", "US000": "United States"}
COMB = "Martinsville + Henry County"
INDS = {"10": "total", "31-33": "manufacturing", "62": "health care and social assistance", "621": "ambulatory health care",
        "6216": "home health care services", "622": "hospitals", "623": "nursing and residential care",
        "6231": "nursing care facilities", "6232": "residential disability, mental health and substance abuse",
        "6233": "continuing care retirement and assisted living", "6239": "other residential care",
        "624": "social assistance", "6241": "individual and family services",
        "62412": "services for the elderly and persons with disabilities"}
rows = []
def add(geo, year, measure, value, source):
    rows.append(dict(geography=geo, year=year, measure=measure, value=value, source=source))


# ---------- 1. QCEW ----------
class HttpFile(io.RawIOBase):
    """Seekable read-only file over HTTP range requests, so zipfile can pull single members."""
    def __init__(self, url):
        self.url, self.s = url, requests.Session(); self.s.headers.update(UA)
        self.size = int(self.s.head(url).headers["content-length"]); self.pos = 0
    def seekable(self): return True
    def readable(self): return True
    def tell(self): return self.pos
    def seek(self, o, w=0):
        self.pos = o if w == 0 else (self.pos + o if w == 1 else self.size + o); return self.pos
    def read(self, n=-1):
        if n < 0: n = self.size - self.pos
        if n <= 0: return b""
        r = self.s.get(self.url, headers={"Range": f"bytes={self.pos}-{self.pos + n - 1}"}); r.raise_for_status()
        self.pos += len(r.content); return r.content


def qcew_year(y):
    cache = {a: RAW / f"qcew_{y}_{a}.csv" for a in AREAS}
    if not all(p.exists() for p in cache.values()):
        z = zipfile.ZipFile(HttpFile(f"https://data.bls.gov/cew/data/files/{y}/csv/{y}_annual_by_area.zip"))
        for a, p in cache.items():
            m = [n for n in z.namelist() if f" {a} " in n]
            assert len(m) == 1, (y, a, m)
            p.write_bytes(z.read(m[0]))
    out = []
    for a, p in cache.items():
        d = pd.read_csv(p, dtype=str); d.columns = [c.strip() for c in d.columns]
        d = d.rename(columns={"annual_avg_estabs_count": "annual_avg_estabs"})
        d = d[(d.size_code.str.strip() == "0") & (((d.own_code == "5") & d.industry_code.isin(INDS)) |
              ((d.own_code == "0") & (d.industry_code == "10")))]
        out.append(d.assign(area=a, year=y))
    return pd.concat(out)


Q = pd.concat(qcew_year(y) for y in YEARS)
for c in ("annual_avg_estabs", "annual_avg_emplvl", "total_annual_wages", "avg_annual_pay"):
    Q[c] = pd.to_numeric(Q[c], errors="coerce")
Q["sup"] = Q.disclosure_code.fillna("").str.strip().eq("N")
QSRC = "BLS QCEW annual averages, NAICS-based annual by area files"

cpi = pd.read_csv("https://fred.stlouisfed.org/graph/fredgraph.csv?id=CPIAUCNS")
cpi.to_csv(RAW / "cpi_CPIAUCNS.csv", index=False)
cpi["y"] = cpi.observation_date.str[:4].astype(int); cpi = cpi.groupby("y").CPIAUCNS.mean()
cpi_note = "; pay in 2025 dollars uses CPI-U (FRED CPIAUCNS) annual average"


def cell(area, y, own, ind):
    r = Q[(Q.area == area) & (Q.year == y) & (Q.own_code == own) & (Q.industry_code == ind)]
    if r.empty: return dict(sup=False, absent=True)
    r = r.iloc[0]
    return dict(sup=bool(r.sup), est=r.annual_avg_estabs, emp=r.annual_avg_emplvl, wages=r.total_annual_wages, absent=False)


# A missing row is never read as zero: the 1990-2000 files omit undisclosed cells instead of flagging them N, and a
# missing row from 2001 on cannot be told apart from an omitted one with certainty.
for y in YEARS:
    for own, ind in [("0", "10")] + [("5", i) for i in INDS]:
        tag = "all_owners_total" if own == "0" else f"private_{ind}"
        cells = {a: cell(a, y, own, ind) for a in AREAS}
        ci, co = cells["51690"], cells["51089"]
        if ci["sup"] or co["sup"]: cells[COMB] = dict(sup=True, absent=False)
        elif ci["absent"] or co["absent"]: cells[COMB] = dict(sup=False, absent=True)
        else: cells[COMB] = {k: ci[k] + co[k] for k in ("est", "emp", "wages")} | dict(sup=False, absent=False)
        for a, c in cells.items():
            geo = AREAS.get(a, a)
            if c["sup"]:
                add(geo, y, f"qcew_{tag}_suppressed", 1, QSRC + " (disclosure_code N" +
                    ("" if a in AREAS else " in city or county") + ")")
                continue
            if c["absent"]:
                if a in ("51690", "51089", COMB):
                    add(geo, y, f"qcew_{tag}_no_row", 1, QSRC + (" (no row published" + (" for city or county" if a == COMB else "") +
                        ("; 1990-2000 files omit undisclosed cells" if y <= 2000 else "") + ")"))
                continue
            add(geo, y, f"qcew_{tag}_estabs", round(c["est"], 1), QSRC)
            add(geo, y, f"qcew_{tag}_employment", c["emp"], QSRC)
            if c["emp"] > 0:
                pay = c["wages"] / c["emp"]
                add(geo, y, f"qcew_{tag}_avg_annual_pay", round(pay), QSRC + " (total wages / employment)")
                add(geo, y, f"qcew_{tag}_avg_annual_pay_2025usd", round(pay * cpi[2025] / cpi[y]), QSRC + cpi_note)

L = pd.DataFrame(rows)
# shares of private employment and pay relative to manufacturing
emp = L[L.measure.str.endswith("_employment")].copy()
emp["ind"] = emp.measure.str.replace("qcew_", "").str.replace("_employment", "")
E = emp.pivot_table(index=["geography", "year"], columns="ind", values="value")
pay = L[L.measure.str.endswith("_avg_annual_pay")].copy()
pay["ind"] = pay.measure.str.replace("qcew_", "").str.replace("_avg_annual_pay", "")
P = pay.pivot_table(index=["geography", "year"], columns="ind", values="value")
for (geo, y), r in E.iterrows():
    for ind in INDS:
        k = f"private_{ind}"
        if ind != "10" and k in r and pd.notna(r[k]) and pd.notna(r.get("private_10")):
            add(geo, y, f"qcew_{k}_pct_of_private_employment", round(100 * r[k] / r["private_10"], 2), QSRC + " (share of private total, industry 10)")
for (geo, y), r in P.iterrows():
    for ind in INDS:
        k = f"private_{ind}"
        if ind not in ("10", "31-33") and k in r and pd.notna(r[k]) and pd.notna(r.get("private_31-33")):
            add(geo, y, f"qcew_{k}_pay_pct_of_manufacturing_pay", round(100 * r[k] / r["private_31-33"], 1), QSRC + " (average pay as % of private manufacturing average pay, same year)")

# ---------- 3. BEA CAEMP25N ----------
bz = RAW / "CAEMP25N.zip"
if not bz.exists(): bz.write_bytes(requests.get("https://apps.bea.gov/regional/zip/CAEMP25N.zip", headers=UA).content)
with zipfile.ZipFile(bz) as Z:
    member = [n for n in Z.namelist() if n.startswith("CAEMP25N__ALL_AREAS")][0]
    b = pd.read_csv(Z.open(member), encoding="latin1", dtype=str)
b.columns = [c.strip() for c in b.columns]
b["GeoFIPS"] = b.GeoFIPS.str.replace('"', "").str.strip(); b["LineCode"] = b.LineCode.str.strip()
BGEO = {"51929": COMB, "51000": "Virginia", "00000": "United States"}
BL = {"10": "total_employment", "500": "manufacturing", "1600": "health_care_and_social_assistance"}
b = b[b.GeoFIPS.isin(BGEO) & b.LineCode.isin(BL)]
BSRC = f"BEA {member} (jobs incl. self-employed; (D) withheld = no row)"
for _, r in b.iterrows():
    for y in [c for c in b.columns if c.isdigit()]:
        v = pd.to_numeric(r[y].strip(), errors="coerce")
        if pd.isna(v): add(BGEO[r.GeoFIPS], int(y), f"bea_{BL[r.LineCode]}_withheld", 1, BSRC.replace("= no row", r[y].strip())); continue
        add(BGEO[r.GeoFIPS], int(y), f"bea_{BL[r.LineCode]}_jobs", v, BSRC)

# ---------- 4. CMS nursing homes + population 65+ / 85+ ----------
cf = RAW / "cms_provider_info.json"
if not cf.exists():
    res, off = [], 0
    while True:
        j = requests.get(f"https://data.cms.gov/provider-data/api/1/datastore/query/4pq5-n9py/0?limit=1500&offset={off}").json()
        res += j["results"]; off += 1500
        if off >= j["count"]: break
    cf.write_text(json.dumps(res))
N = pd.DataFrame(json.loads(cf.read_text()))
for c in ("number_of_certified_beds", "average_number_of_residents_per_day"): N[c] = pd.to_numeric(N[c], errors="coerce")
proc = N.processing_date.max()
CSRC = f"CMS Nursing Home Provider Information (4pq5-n9py), processing date {proc}; certified nursing homes only"
STATES = None
pf = RAW / "cc-est2025-agesex-all.csv"
if not pf.exists():
    pf.write_bytes(requests.get("https://www2.census.gov/programs-surveys/popest/datasets/2020-2025/counties/asrh/cc-est2025-agesex-all.csv").content)
A = pd.read_csv(pf, encoding="latin1", dtype={"STATE": str, "COUNTY": str})
A = A[A.YEAR == 7]
A["fips"] = A.STATE + A.COUNTY
STATES = set(A.STNAME)
PSRC = "Census Bureau vintage 2025 county characteristics (cc-est2025-agesex-all), July 1, 2025"
nh = {"Martinsville city": N[(N.state == "VA") & (N.countyparish.str.lower() == "martinsville city")],
      "Henry County": N[(N.state == "VA") & (N.countyparish.str.lower() == "henry")],
      "Virginia": N[N.state == "VA"],
      "United States": N[~N.state.isin(["PR", "GU", "VI", "MP", "AS"])]}
nh[COMB] = pd.concat([nh["Martinsville city"], nh["Henry County"]])
pop = {"Martinsville city": A[A.fips == "51690"], "Henry County": A[A.fips == "51089"],
       COMB: A[A.fips.isin(["51690", "51089"])], "Virginia": A[A.STATE == "51"], "United States": A}
yr = int(proc[:4])
for g, d in nh.items():
    add(g, yr, "cms_nursing_homes", len(d), CSRC)
    add(g, yr, "cms_certified_beds", d.number_of_certified_beds.sum(), CSRC)
    add(g, yr, "cms_avg_residents_per_day", round(d.average_number_of_residents_per_day.sum(), 1), CSRC + " (sum of facility averages; blanks skipped)")
    p = pop[g]; p65, p85, pt = p.AGE65PLUS_TOT.sum(), p.AGE85PLUS_TOT.sum(), p.POPESTIMATE.sum()
    add(g, 2025, "population_total", pt, PSRC); add(g, 2025, "population_65plus", p65, PSRC); add(g, 2025, "population_85plus", p85, PSRC)
    add(g, yr, "cms_certified_beds_per_1000_age65plus", round(1000 * d.number_of_certified_beds.sum() / p65, 2), CSRC + "; " + PSRC)
    add(g, yr, "cms_certified_beds_per_1000_age85plus", round(1000 * d.number_of_certified_beds.sum() / p85, 2), CSRC + "; " + PSRC)
    add(g, yr, "cms_avg_residents_per_1000_age65plus", round(1000 * d.average_number_of_residents_per_day.sum() / p65, 2), CSRC + "; " + PSRC)
    add(g, yr, "cms_occupancy_pct", round(100 * d.average_number_of_residents_per_day.sum() / d.number_of_certified_beds.sum(), 1), CSRC + " (avg residents per day / certified beds)")

# ---------- 5. OEWS ----------
SWVA = ["Bland County", "Buchanan County", "Carroll County", "Dickenson County", "Galax city", "Grayson County",
        "Henry County", "Lee County", "Martinsville city", "Norton city", "Patrick County", "Russell County",
        "Smyth County", "Tazewell County", "Wise County", "Wythe County"]
va = A[A.STATE == "51"]
sw = va[va.CTYNAME.isin(SWVA)]; assert len(sw) == 16, sw.CTYNAME.tolist()
OG = "Southwest Virginia nonmetropolitan area (OEWS 5100001)"
add(OG, 2025, "population_total", sw.POPESTIMATE.sum(), PSRC + "; 16 places per BLS OEWS May 2024 area definitions")
add(OG, 2025, "pct_of_population_in_martinsville_plus_henry", round(100 * sw[sw.CTYNAME.isin(["Henry County", "Martinsville city"])].POPESTIMATE.sum() / sw.POPESTIMATE.sum(), 1), PSRC)
add(OG, 2025, "population_65plus", sw.AGE65PLUS_TOT.sum(), PSRC)
KEY = read_env_file(Path.home() / ".claude/d4tp-process/.env")["BLS_API_KEY"]
# 31-1121 and 31-1122 are not split out: SOC 2018 merged them into 31-1120, and the API has no series for them.
OCC = {"000000": "all occupations", "311120": "home health and personal care aides", "311131": "nursing assistants", "292061": "licensed practical and vocational nurses",
       "291141": "registered nurses", "211093": "social and human service assistants",
       "510000": "production occupations"}  # 51-0000, factory production work: the like-for-like comparison for aide pay (added 2026-12-09)
DT = {"01": "employment", "02": "employment_rse_pct", "03": "hourly_mean_wage", "04": "annual_mean_wage",
      "05": "mean_wage_rse_pct", "08": "hourly_median_wage", "13": "annual_median_wage",
      "16": "employment_per_1000_jobs", "17": "location_quotient"}
OA = {"M5100001": OG, "S5100000": "Virginia", "N0000000": "United States"}
# employment per 1,000 jobs (16) and location quotient (17) are not published for the U.S. (it is the base)
ids = [f"OEU{a}000000{o}{d}" for a in OA for o in OCC for d in DT if not (a[0] == "N" and d in ("16", "17"))]
of = RAW / "oews_api.json"
if not of.exists():
    allres = []
    for i in range(0, len(ids), 50):
        r = requests.post("https://api.bls.gov/publicAPI/v2/timeseries/data/",
                          json=dict(seriesid=ids[i:i + 50], registrationkey=KEY, startyear="2025", endyear="2025")).json()
        assert r["status"] == "REQUEST_SUCCEEDED", r.get("message")
        allres += r["Results"]["series"]
    of.write_text(json.dumps(allres))
OSRC = "BLS OEWS May 2025 via BLS public API v2 (all industries, cross-ownership)"
for s in json.loads(of.read_text()):
    sid = s["seriesID"]; a, o, d = sid[3:11], sid[17:23], sid[23:25]
    m = f"oews_{OCC[o].replace(' ', '_')}_{DT[d]}"
    if not s["data"]:
        add(OA[a], 2025, m + "_not_published", 1, OSRC + " (no series in API)"); continue
    x = s["data"][0]; fn = "; ".join(f.get("text", "") for f in x.get("footnotes", []) if f)
    v = pd.to_numeric(x["value"], errors="coerce")
    if pd.isna(v): add(OA[a], int(x["year"]), m + "_suppressed", 1, OSRC + f" (value '{x['value']}'{'; ' + fn if fn else ''})")
    else: add(OA[a], int(x["year"]), m, v, OSRC + (f" ({fn})" if fn else ""))

ou = pd.DataFrame(rows); ou = ou[(ou.geography == "United States") & ou.measure.str.match(r"oews_.*_employment$")]
tot = ou[ou.measure == "oews_all_occupations_employment"].value.iloc[0]
for _, r in ou.iterrows():
    if r.measure != "oews_all_occupations_employment":
        add("United States", r.year, r.measure + "_per_1000_jobs_derived", round(1000 * r.value / tot, 3), OSRC + " (computed here: employment / all-occupation employment x 1,000)")

out = pd.DataFrame(rows).sort_values(["measure", "geography", "year"])
out.to_csv(OUT, index=False)
print(f"wrote {OUT} ({len(out)} rows)")
