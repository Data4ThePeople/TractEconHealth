"""Medicare coverage and Medicare-Medicaid (dual) enrollment for the 8 Martinsville-area tracts (T05), Martinsville city,
Henry County, the two together, Virginia and the U.S.

1. ACS 2020-2024 5-year (same pull and MOE method as scripts/99ig_coverage_supports_martinsville.py):
   C27006 Medicare coverage by sex and age: with Medicare = 004, 007, 010, 014, 017, 020 over 001;
   ages 65+ = 010, 020 over 009, 019; under 65 = 004, 007, 014, 017 over 003, 006, 013, 016.
   B27010 "With two or more types of health insurance coverage: With Medicare and Medicaid/means-tested public
   coverage": 013 (under 19), 029 (19-34), 046 (35-64), 062 (65+), over age totals 002, 018, 034, 051 (all ages 001).
   That cell counts people with exactly those two types. People with Medicare, Medicaid and a third type fall in
   "other coverage combinations", so it is a floor, not a full count of duals.
   Tracts summed; MOEs by root sum of squares, then the Census proportion formula (ratio formula if the
   proportion term goes negative).
2. CMS Medicare Monthly Enrollment (data.cms.gov, release through August 2026), county rows 51089 and 51690, the
   Virginia state row and the national row. Annual rows ("Year") are person-years: months enrolled / 12.
   Full duals = QMB Plus + SLMB Plus + other full-benefit; partial duals = QMB only + SLMB only + QDWI/QI.
   Counts of 1-10 are suppressed by CMS ("*"); written blank here.
   Shares of population: Census vintage 2025 county estimates (co-est2025-alldata), July 1, 2025. U.S. population is
   the sum of the 50 states and D.C.; the CMS national row also counts territories and people with no state on file.
   Ages 65+: cc-est2025-agesex-51 (YEAR 7 = July 1, 2025).
   Note: between 2022 and 2024 CMS's county counts move people from Henry County to Martinsville city (city +38%,
   county -7%; the sum rises 2%). Several other Virginia independent cities show the same jump. City-alone and
   county-alone CMS counts are not comparable over time; use the two together.
3. Virginia DMAS publishes QMB/QI counts only statewide (monthly enrollment report). Not by locality.
Output: analysis/spotlight/medicare_duals_martinsville.csv (area, measure, value, moe_or_blank, year, source)
"""
import csv, json, sys
from pathlib import Path
import numpy as np, pandas as pd, requests
sys.path.insert(0, str(Path.home() / ".claude/d4tp-process"))
from d4tp_env import read_env_file
ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw/medicare_martinsville"; RAW.mkdir(parents=True, exist_ok=True)
KEY = read_env_file(Path.home() / ".claude/d4tp-process/.env")["CENSUS_API_KEY"]
T = pd.read_csv(ROOT / "analysis/spotlight/final_sets.csv", dtype={"tracts": str}).set_index("cand_id").loc["T05"].tracts.split(";")
rows = []
add = lambda area, measure, value, moe, year, source: rows.append(dict(area=area, measure=measure, value=value, moe_or_blank=moe, year=year, source=source))

# ---------- 1. ACS ----------
U = "https://api.census.gov/data/2024/acs/acs5"
ACS_SRC = "Census Bureau, ACS 2020-2024 5-year"
# check the B27010 / C27006 cell labels against the API's variable list
labels = {}
for g in ("B27010", "C27006"):
    r = requests.get(f"{U}/groups/{g}.json", timeout=120); r.raise_for_status()
    (RAW / f"{g}.json").write_text(r.text); labels.update({k: v["label"] for k, v in r.json()["variables"].items()})
for k in ("B27010_013E", "B27010_029E", "B27010_046E", "B27010_062E"):
    assert labels[k].endswith("With Medicare and Medicaid/means-tested public coverage"), labels[k]
for k in ("C27006_004E", "C27006_007E", "C27006_010E", "C27006_014E", "C27006_017E", "C27006_020E"):
    assert labels[k].endswith("With Medicare coverage"), labels[k]
assert labels["C27006_009E"].endswith("65 years and over:") and labels["C27006_019E"].endswith("65 years and over:")
assert [labels[f"B27010_{n:03d}E"].split("!!")[2] for n in (2, 18, 34, 51)] == ["Under 19 years:", "19 to 34 years:", "35 to 64 years:", "65 years and over:"]

c = lambda t, ks: [f"{t}_{k:03d}" for k in ks]
MED = c("C27006", (4, 7, 10, 14, 17, 20)); DUALC = c("B27010", (13, 29, 46, 62))
P = {  # name: (numerator cells, denominator cells)
    "medicare_pct_all_people": (MED, c("C27006", (1,))),
    "medicare_pct_65plus": (c("C27006", (10, 20)), c("C27006", (9, 19))),
    "medicare_pct_under65": (c("C27006", (4, 7, 14, 17)), c("C27006", (3, 6, 13, 16))),
    "medicare_and_medicaid_pct_all_people": (DUALC, c("B27010", (1,))),
    "medicare_and_medicaid_pct_19_64": (c("B27010", (29, 46)), c("B27010", (18, 34))),
    "medicare_and_medicaid_pct_65plus": (c("B27010", (62,)), c("B27010", (51,))),
    # share of people with Medicare who have the Medicare + Medicaid combination (two tables; ratio formula)
    "medicare_and_medicaid_pct_of_medicare": (DUALC, MED),
}
N = {"medicare_people": MED, "medicare_people_65plus": c("C27006", (10, 20)), "medicare_people_under65": c("C27006", (4, 7, 14, 17)),
     "medicare_and_medicaid_people": DUALC, "medicare_and_medicaid_people_19_64": c("B27010", (29, 46)),
     "medicare_and_medicaid_people_65plus": c("B27010", (62,)), "medicare_and_medicaid_people_under19": c("B27010", (13,)),
     "population_c27006": c("C27006", (1,))}
cells = sorted({x for n, d in P.values() for x in n + d} | {x for v in N.values() for x in v})


def get(geo, within=None, tag=""):
    out = []
    for i in range(0, len(cells), 24):
        part = cells[i:i + 24]; p = {"get": ",".join(x + s for x in part for s in "EM"), "for": geo, "key": KEY}
        if within: p["in"] = within
        r = requests.get(U, params=p, timeout=120); r.raise_for_status(); j = r.json()
        (RAW / f"acs_{tag}_{i}.json").write_text(json.dumps(j))
        out.append(pd.DataFrame(j[1:], columns=j[0]))
    d = pd.concat(out, axis=1); d = d.loc[:, ~d.columns.duplicated()]
    for x in cells:
        for s in "EM": d[x + s] = pd.to_numeric(d[x + s]).clip(lower=0)
    return d


t = pd.concat([get("tract:*", f"state:51 county:{k}", f"tracts{k}") for k in ("089", "690")]); t = t[(t.state + t.county + t.tract).isin(T)]
assert len(t) == 8
city, cty = get("county:690", "state:51", "city"), get("county:089", "state:51", "county")
areas = [("The 8 tracts", t), ("Martinsville city", city), ("Henry County", cty), ("Martinsville + Henry", pd.concat([city, cty])),
         ("Virginia", get("state:51", tag="va")), ("United States", get("us:1", tag="us"))]
sm = lambda d, xs: d[[x + "E" for x in xs]].sum().sum()
sq = lambda d, xs: np.sqrt((d[[x + "M" for x in xs]] ** 2).sum().sum())
for name, d in areas:
    for m, xs in N.items():
        add(name, m, round(sm(d, xs)), round(sq(d, xs)), "2020-2024", ACS_SRC + (", C27006" if xs[0].startswith("C") else ", B27010"))
    for m, (num, den) in P.items():
        n, dd, mn, md = sm(d, num), sm(d, den), sq(d, num), sq(d, den)
        p = n / dd; inside = mn ** 2 - p ** 2 * md ** 2
        if m.endswith("_of_medicare"): inside = mn ** 2 + p ** 2 * md ** 2  # not a subset of the denominator's table
        moe = np.sqrt(inside if inside > 0 else mn ** 2 + p ** 2 * md ** 2) / dd
        tbl = "B27010 over C27006" if m.endswith("_of_medicare") else ("C27006" if num[0].startswith("C") else "B27010")
        add(name, m, round(100 * p, 2), round(100 * moe, 2), "2020-2024", f"{ACS_SRC}, {tbl}")

# ---------- 2. CMS Medicare Monthly Enrollment ----------
CMS = "https://data.cms.gov/data-api/v1/dataset/d7fabe1e-d19b-4333-9eff-e80e0643f2fd/data"
CMS_SRC = "CMS, Medicare Monthly Enrollment (release through Aug 2026)"


def cms(tag, **flt):
    p = {f"filter[{k}]": v for k, v in flt.items()}; p["size"] = 5000
    r = requests.get(CMS, params=p, timeout=180); r.raise_for_status(); (RAW / f"cms_mme_{tag}.json").write_text(r.text)
    return r.json()


recs = {"Henry County": cms("51089", BENE_FIPS_CD="51089"), "Martinsville city": cms("51690", BENE_FIPS_CD="51690"),
        "Virginia": [r for r in cms("VA_state", BENE_STATE_ABRVTN="VA", BENE_GEO_LVL="State")],
        "United States": cms("US", BENE_GEO_LVL="National")}
F = ["TOT_BENES", "AGED_TOT_BENES", "DSBLD_TOT_BENES", "DUAL_TOT_BENES", "FULL_DUAL_TOT_BENES", "PART_DUAL_TOT_BENES",
     "QMB_ONLY_BENES", "QMB_PLUS_BENES", "SLMB_ONLY_BENES", "SLMB_PLUS_BENES", "QDWI_QI_BENES", "OTHR_FULL_DUAL_MDCD_BENES"]
num = lambda v: None if v.strip() in ("*", "") else int(v)


def pick(area, year, month):
    hit = [r for r in recs[area] if r["YEAR"] == year and r["MONTH"] == month]
    assert len(hit) == 1, (area, year, month, len(hit)); return {f: num(hit[0][f]) for f in F}


def both(year, month):
    a, b = pick("Henry County", year, month), pick("Martinsville city", year, month)
    return {f: (a[f] + b[f]) if a[f] is not None and b[f] is not None else None for f in F}


# population, July 1, 2025 (vintage 2025)
pe = RAW.parent / "popest/co-est2025-alldata.csv"
if not pe.exists():
    pe.parent.mkdir(exist_ok=True)
    r = requests.get("https://www2.census.gov/programs-surveys/popest/datasets/2020-2025/counties/totals/co-est2025-alldata.csv", timeout=300)
    r.raise_for_status(); pe.write_bytes(r.content)
pop = pd.read_csv(pe, dtype=str, encoding="latin-1")
pv = lambda st, co: int(pop[(pop.STATE == st) & (pop.COUNTY == co)].POPESTIMATE2025.iloc[0])
states = pop[(pop.SUMLEV == "040") & (pop.STATE != "72")]; assert len(states) == 51
POP = {"Henry County": pv("51", "089"), "Martinsville city": pv("51", "690"), "Virginia": pv("51", "000"),
       "United States": int(states.POPESTIMATE2025.astype(int).sum())}
POP["Martinsville + Henry"] = POP["Henry County"] + POP["Martinsville city"]
ag = RAW.parent / "why_martinsville/cc-est2025-agesex-51.csv"
a = pd.read_csv(ag, dtype=str, encoding="latin-1"); a = a[a.YEAR == "7"]
P65 = {"Henry County": int(a[a.COUNTY == "089"].AGE65PLUS_TOT.iloc[0]), "Martinsville city": int(a[a.COUNTY == "690"].AGE65PLUS_TOT.iloc[0]),
       "Virginia": int(a.AGE65PLUS_TOT.astype(int).sum())}
P65["Martinsville + Henry"] = P65["Henry County"] + P65["Martinsville city"]
POPSRC = "Census Bureau, vintage 2025 population estimates (co-est2025-alldata), July 1, 2025"
for k, v in POP.items(): add(k, "population_2025", v, "", "2025", POPSRC)
for k, v in P65.items(): add(k, "population_65plus_2025", v, "", "2025", "Census Bureau, vintage 2025 county characteristics (cc-est2025-agesex-51), July 1, 2025")

pct = lambda x, y: None if x is None or y is None else round(100 * x / y, 2)
for year, month, label in (("2025", "Year", "2025 (person-years)"), ("2026", "August", "August 2026")):
    vals = {"Henry County": pick("Henry County", year, month), "Martinsville city": pick("Martinsville city", year, month),
            "Martinsville + Henry": both(year, month), "Virginia": pick("Virginia", year, month), "United States": pick("United States", year, month)}
    for area, v in vals.items():
        assert v["DUAL_TOT_BENES"] == v["FULL_DUAL_TOT_BENES"] + v["PART_DUAL_TOT_BENES"] or area in ("Henry County", "Martinsville city")
        for f in F: add(area, f"cms_{f.lower()}", v[f] if v[f] is not None else "", "", label, CMS_SRC)
        add(area, "cms_full_dual_check_sum", sum(v[f] or 0 for f in ("QMB_PLUS_BENES", "SLMB_PLUS_BENES", "OTHR_FULL_DUAL_MDCD_BENES")), "", label, CMS_SRC + "; QMB Plus + SLMB Plus + other full")
        add(area, "cms_partial_dual_check_sum", sum(v[f] or 0 for f in ("QMB_ONLY_BENES", "SLMB_ONLY_BENES", "QDWI_QI_BENES")), "", label, CMS_SRC + "; QMB only + SLMB only + QDWI/QI")
        for f, m in (("DUAL_TOT_BENES", "dual_pct_of_medicare"), ("FULL_DUAL_TOT_BENES", "full_dual_pct_of_medicare"), ("PART_DUAL_TOT_BENES", "partial_dual_pct_of_medicare")):
            add(area, f"cms_{m}", pct(v[f], v["TOT_BENES"]), "", label, CMS_SRC)
        for f, m in (("TOT_BENES", "medicare_pct_of_population"), ("DUAL_TOT_BENES", "dual_pct_of_population"),
                     ("FULL_DUAL_TOT_BENES", "full_dual_pct_of_population"), ("PART_DUAL_TOT_BENES", "partial_dual_pct_of_population")):
            add(area, f"cms_{m}", pct(v[f], POP[area]), "", label, CMS_SRC + " over " + POPSRC)
        if area in P65: add(area, "cms_aged_benes_pct_of_65plus_population", pct(v["AGED_TOT_BENES"], P65[area]), "", label, CMS_SRC + " over cc-est2025 ages 65+")

# trend of annual totals, to document the city/county reassignment
for y in [str(x) for x in range(2019, 2025)]:  # 2025 is written above
    for area in ("Henry County", "Martinsville city"):
        v = pick(area, y, "Year"); add(area, "cms_tot_benes", v["TOT_BENES"], "", f"{y} (person-years)", CMS_SRC)
        add(area, "cms_dual_tot_benes", v["DUAL_TOT_BENES"], "", f"{y} (person-years)", CMS_SRC)
    v = both(y, "Year"); add("Martinsville + Henry", "cms_tot_benes", v["TOT_BENES"], "", f"{y} (person-years)", CMS_SRC)
    add("Martinsville + Henry", "cms_dual_tot_benes", v["DUAL_TOT_BENES"], "", f"{y} (person-years)", CMS_SRC)
    add("Martinsville + Henry", "cms_full_dual_tot_benes", v["FULL_DUAL_TOT_BENES"], "", f"{y} (person-years)", CMS_SRC)
    add("Martinsville + Henry", "cms_part_dual_tot_benes", v["PART_DUAL_TOT_BENES"], "", f"{y} (person-years)", CMS_SRC)

# ---------- 3. DMAS: statewide only ----------
dm = RAW / "dmas-enrollment-report-2026-11.pdf"
if not dm.exists():
    r = requests.get("https://www.dmas.virginia.gov/media/nkrlopi3/dmas-enrollment-report-2026-11.pdf", timeout=120, headers={"User-Agent": "Mozilla/5.0"})
    r.raise_for_status(); dm.write_bytes(r.content)
import pypdf
txt = "\n".join(p.extract_text() for p in pypdf.PdfReader(dm).pages)
line = next(l for l in txt.splitlines() if l.startswith("11/1/2026 "))  # first table = total enrollment
cols = line.split()
# columns: Month, Non-LTC, NF/ICF ID, HCBS, DD, PACE, ABD Total, QMBs and QIs ...
add("Virginia", "dmas_qmbs_and_qis_limited_benefit", int(cols[7].replace(",", "")), "", "November 1, 2026",
    "Virginia DMAS, monthly enrollment report (statewide only; no locality detail)")

o = pd.DataFrame(rows, columns=["area", "measure", "value", "moe_or_blank", "year", "source"])
o.to_csv(ROOT / "analysis/spotlight/medicare_duals_martinsville.csv", index=False, quoting=csv.QUOTE_MINIMAL)
pd.set_option("display.width", 250); pd.set_option("display.max_rows", 500)
k = o[o.year.isin(["2020-2024"])]
print(k.pivot(index="measure", columns="area", values="value")[[n for n, _ in areas]].to_string())
print(k[k.area.isin(["The 8 tracts", "Martinsville + Henry"])].pivot(index="measure", columns="area", values="moe_or_blank").to_string())
for lab in ("2025 (person-years)", "August 2026"):
    q = o[(o.year == lab) & ~o.measure.str.match(r"cms_(tot|dual_tot|full_dual_tot|part_dual_tot)_benes$") | ((o.year == lab) & o.measure.str.startswith("cms_"))]
    print("\n", lab); print(q.pivot_table(index="measure", columns="area", values="value", aggfunc="first").to_string())
print(o[o.measure.isin(["population_2025", "population_65plus_2025", "dmas_qmbs_and_qis_limited_benefit"])].to_string(index=False))
print(o[o.year.str.contains("person-years") & o.measure.str.match(r"cms_(tot|dual_tot|full_dual_tot|part_dual_tot)_benes$") & o.area.isin(["Henry County", "Martinsville city", "Martinsville + Henry"])].pivot_table(index=["area", "measure"], columns="year", values="value", aggfunc="first").to_string())
