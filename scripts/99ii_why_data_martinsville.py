"""Why-check data for the Martinsville and Henry County post (Henry County 51089 + Martinsville city 51690).

Fresh downloads only (nothing read from the project's existing CSVs). Raw files go to data/raw/why_martinsville/.

1. Government payments vs. wages. BEA CAINC4 (1969-2025): line 10 personal income, 47 personal current transfer
   receipts, 50 wages and salaries (place of work). BEA area 51929 (Henry + Martinsville) and U.S. 00000.
   BEA CAINC35 (the zip BEA serves is the 2023 vintage, 1969-2022): transfer detail, area 51929.
   Pandemic lines: 2400 unemployment insurance (state UI plus federal pandemic UI programs, in 2420) and
   2700 other transfers from governments (holds Economic Impact Payments in 2020-2021 and Lost Wages Assistance).
   Two "without pandemic" tests: (a) drop all of lines 2400 and 2700; (b) drop only their excess over 2019.
   Dollar amounts from CAINC35 are subtracted from CAINC4 line 47; the two files are different vintages, so the
   CAINC35 line 1000 total is also written next to CAINC4 line 47 to show the revision.
2. Aging and the labor force. Census county population estimates by age and sex: vintage 2020 (July 1, 2010) and
   vintage 2025 (July 1, 2024 and 2025). ACS 5-year table B23001 (labor force by sex and age), 2008-2012 and
   2020-2024, for the two places. Shift-share: hold 2008-2012 participation by sex and age group fixed and apply
   it to each year's population, so the change in "expected" labor force comes only from population size and age.
3. Unemployment history. BLS LAUS annual averages (M13), 1990-2025: LAUCN51089/51690 suffixes 03-06. Combined rate is
   summed unemployed over summed labor force.
SSA county OASDI tables (ssa.gov/policy/docs/statcomps/oasdi_sc) returned 403 to scripted requests; not used.
Output: analysis/spotlight/why_martinsville.csv (item, geography, year, measure, value, source)
"""
import io, json, sys, os, zipfile, csv, urllib.request
from pathlib import Path

sys.path.insert(0, os.path.expanduser("~/.claude/d4tp-process"))
from d4tp_env import load_env, get_key

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw/why_martinsville"; RAW.mkdir(parents=True, exist_ok=True)
OUT = ROOT / "analysis/spotlight/why_martinsville.csv"
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 Safari/605.1.15"}
load_env(ROOT)
rows = []


def add(item, geo, year, measure, value, source):
    rows.append(dict(item=item, geography=geo, year=year, measure=measure,
                     value=round(value, 4) if isinstance(value, float) else value, source=source))


def fetch(url, name, data=None, headers=None):
    p = RAW / name
    if not p.exists():
        req = urllib.request.Request(url, data=data, headers={**UA, **(headers or {})})
        with urllib.request.urlopen(req, timeout=300) as r:
            p.write_bytes(r.read())
    return p


# ---------------------------------------------------------------- 1. BEA income
def bea_lines(zpath, member, fips, lines):
    out = {}
    with zipfile.ZipFile(zpath) as Z:
        rdr = csv.reader(io.TextIOWrapper(Z.open(member), encoding="latin1"))
        hdr = [h.strip() for h in next(rdr)]
        yrs = [(i, int(h)) for i, h in enumerate(hdr) if h.isdigit()]
        gi, li = hdr.index("GeoFIPS"), hdr.index("LineCode")
        for r in rdr:
            if len(r) <= li:
                continue
            g, l = r[gi].replace('"', "").strip(), r[li].strip()
            if g in fips and l in lines:
                for i, y in yrs:
                    v = r[i].strip()
                    try:
                        out[(g, l, y)] = float(v)
                    except ValueError:
                        pass
    return out


S4 = "BEA CAINC4 (apps.bea.gov/regional/zip/CAINC4.zip)"
S35 = "BEA CAINC35, 2023 vintage (apps.bea.gov/regional/zip/CAINC35.zip)"
z4 = fetch("https://apps.bea.gov/regional/zip/CAINC4.zip", "CAINC4.zip")
z35 = fetch("https://apps.bea.gov/regional/zip/CAINC35.zip", "CAINC35.zip")
with zipfile.ZipFile(z4) as Z:
    m4 = [n for n in Z.namelist() if n.startswith("CAINC4__ALL_AREAS")][0]
with zipfile.ZipFile(z35) as Z:
    m35 = [n for n in Z.namelist() if n.startswith("CAINC35__ALL_AREAS")][0]
c4 = bea_lines(z4, m4, {"51929", "00000"}, {"10", "47", "50"})
L35 = ["1000", "2000", "2100", "2110", "2200", "2210", "2220", "2300", "2310", "2330", "2340", "2400", "2410", "2420",
       "2500", "2700", "5000"]
c35 = bea_lines(z35, m35, {"51929", "00000"}, set(L35))
last4 = max(y for (_, _, y) in c4)
last35 = max(y for (_, _, y) in c35)
GEO = {"51929": "Henry County + Martinsville (BEA 51929)", "00000": "United States"}

for g in GEO:
    for y in sorted({y for (gg, _, y) in c4 if gg == g}):
        pi, tr, wg = c4.get((g, "10", y)), c4.get((g, "47", y)), c4.get((g, "50", y))
        if not pi:
            continue
        add("1 income", GEO[g], y, "transfers_pct_of_personal_income", 100 * tr / pi, S4 + " line 47/line 10")
        add("1 income", GEO[g], y, "wages_pct_of_personal_income", 100 * wg / pi, S4 + " line 50/line 10")
        add("1 income", GEO[g], y, "transfers_minus_wages_pts", 100 * (tr - wg) / pi, S4)
    for y in range(2015, last35 + 1):
        for l in L35:
            v = c35.get((g, l, y))
            if v is not None:
                add("1 income detail", GEO[g], y, f"cainc35_line{l}_thousand_usd", v, S35)
        if (g, "1000", y) in c35:
            add("1 income detail", GEO[g], y, "cainc4_line47_thousand_usd", c4[(g, "47", y)], S4)

g = "51929"
for y in range(2019, last35 + 1):
    tr4, pi, wg = c4[(g, "47", y)], c4[(g, "10", y)], c4[(g, "50", y)]
    tr35 = c35[(g, "1000", y)]
    ui, oth = c35[(g, "2400", y)], c35[(g, "2700", y)]
    ex_ui = ui - c35[(g, "2400", 2019)]; ex_oth = oth - c35[(g, "2700", 2019)]
    add("1 pandemic", GEO[g], y, "ui_line2400_pct_of_transfers", 100 * ui / tr35, S35)
    add("1 pandemic", GEO[g], y, "other_gov_line2700_pct_of_transfers", 100 * oth / tr35, S35)
    add("1 pandemic", GEO[g], y, "ui_plus_2700_thousand_usd", ui + oth, S35)
    a = tr4 - ui - oth; b = tr4 - ex_ui - ex_oth
    add("1 pandemic", GEO[g], y, "transfers_pct_PI_drop_all_2400_2700", 100 * a / (pi - ui - oth), S4 + " minus " + S35)
    add("1 pandemic", GEO[g], y, "wages_pct_PI_drop_all_2400_2700", 100 * wg / (pi - ui - oth), S4 + " minus " + S35)
    add("1 pandemic", GEO[g], y, "transfers_pct_PI_drop_excess_over_2019", 100 * b / (pi - ex_ui - ex_oth), S4 + " minus " + S35)
    add("1 pandemic", GEO[g], y, "wages_pct_PI_drop_excess_over_2019", 100 * wg / (pi - ex_ui - ex_oth), S4 + " minus " + S35)
    add("1 pandemic", GEO[g], y, "transfers_minus_wages_drop_all_thousand_usd", a - wg, S4 + " minus " + S35)
    add("1 pandemic", GEO[g], y, "transfers_minus_wages_drop_excess_thousand_usd", b - wg, S4 + " minus " + S35)
    # (c) broader: also drop the excess over 2019 in SNAP (2330, emergency allotments) and other income maintenance
    # (2340, holds the Additional Child Tax Credit, expanded in 2021)
    ex_c = ex_ui + ex_oth + sum(c35[(g, l, y)] - c35[(g, l, 2019)] for l in ("2330", "2340"))
    add("1 pandemic", GEO[g], y, "transfers_pct_PI_drop_excess_2330_2340_2400_2700", 100 * (tr4 - ex_c) / (pi - ex_c), S4 + " minus " + S35)
    add("1 pandemic", GEO[g], y, "wages_pct_PI_drop_excess_2330_2340_2400_2700", 100 * wg / (pi - ex_c), S4 + " minus " + S35)
    add("1 pandemic", GEO[g], y, "transfers_minus_wages_drop_excess_2330_2340_2400_2700_thousand_usd", tr4 - ex_c - wg, S4 + " minus " + S35)
    add("1 pandemic", GEO[g], y, "cainc35_minus_cainc4_transfers_thousand_usd", tr35 - tr4, S35 + " vs " + S4)

# ---------------------------------------------------------------- 2. aging
SPE = "Census county population estimates by age and sex"
pe = {"2020": fetch("https://www2.census.gov/programs-surveys/popest/datasets/2010-2020/counties/asrh/CC-EST2020-AGESEX-51.csv", "CC-EST2020-AGESEX-51.csv"),
      "2025": fetch("https://www2.census.gov/programs-surveys/popest/datasets/2020-2025/counties/asrh/cc-est2025-agesex-51.csv", "cc-est2025-agesex-51.csv")}
YCODE = {("2020", 3): 2010, ("2025", 6): 2024, ("2025", 7): 2025}  # July 1 estimates
GROUPS = ["16-24", "25-44", "45-54", "55-64", "65+"]
pop = {}  # (year, sex, group) -> people, Henry + Martinsville
for vint, p in pe.items():
    with open(p, encoding="latin1") as f:
        for r in csv.DictReader(f):
            if r["COUNTY"] not in ("089", "690"):
                continue
            yr = YCODE.get((vint, int(r["YEAR"])))
            if yr is None:
                continue
            for sx, suf in (("M", "MALE"), ("F", "FEM")):
                v = lambda k: float(r[f"{k}_{suf}"])
                gp = {"16-24": v("AGE16PLUS") - v("AGE18PLUS") + v("AGE1824"), "25-44": v("AGE2544"),
                      "45-54": v("AGE4549") + v("AGE5054"), "55-64": v("AGE5559") + v("AGE6064"), "65+": v("AGE65PLUS")}
                for k, x in gp.items():
                    pop[(yr, sx, k)] = pop.get((yr, sx, k), 0) + x
                pop[(yr, sx, "all")] = pop.get((yr, sx, "all"), 0) + v("POPEST")
for yr in (2010, 2024, 2025):
    src = f"{SPE}, vintage {'2020' if yr == 2010 else '2025'}, July 1"
    p16 = sum(pop[(yr, s, k)] for s in "MF" for k in GROUPS)
    p65 = sum(pop[(yr, s, "65+")] for s in "MF"); ptot = sum(pop[(yr, s, "all")] for s in "MF")
    add("2 aging", "Henry County + Martinsville city", yr, "pop_total", ptot, src)
    add("2 aging", "Henry County + Martinsville city", yr, "pop_16_plus", p16, src)
    add("2 aging", "Henry County + Martinsville city", yr, "pop_16_64", p16 - p65, src)
    add("2 aging", "Henry County + Martinsville city", yr, "pop_65_plus", p65, src)
    add("2 aging", "Henry County + Martinsville city", yr, "pct_65_plus_of_total", 100 * p65 / ptot, src)
    add("2 aging", "Henry County + Martinsville city", yr, "pct_65_plus_of_16_plus", 100 * p65 / p16, src)

# ACS B23001
ck = get_key("CENSUS_API_KEY")
AGEMAP = {"16 to 19 years": "16-24", "20 and 21 years": "16-24", "22 to 24 years": "16-24", "25 to 29 years": "25-44",
          "30 to 34 years": "25-44", "35 to 44 years": "25-44", "45 to 54 years": "45-54", "55 to 59 years": "55-64",
          "60 and 61 years": "55-64", "62 to 64 years": "55-64", "65 to 69 years": "65+", "70 to 74 years": "65+",
          "75 years and over": "65+"}
acs = {}
for yr in (2012, 2024):
    meta = json.loads(fetch(f"https://api.census.gov/data/{yr}/acs/acs5/groups/B23001.json", f"B23001_{yr}_vars.json").read_text())["variables"]
    want = {}
    for vname, m in meta.items():
        if not vname.endswith("E"):
            continue
        parts = [x.strip(":") for x in m["label"].split("!!")]
        if len(parts) < 4 or parts[3] not in AGEMAP:
            continue
        sx = "M" if parts[2] == "Male" else "F"
        if len(parts) == 4:
            want[vname] = (sx, AGEMAP[parts[3]], "pop")
        elif len(parts) == 5 and parts[4] == "In labor force":
            want[vname] = (sx, AGEMAP[parts[3]], "lf")
    names = sorted(want)
    tot = {}
    for i in range(0, len(names), 45):
        chunk = names[i:i + 45]
        url = (f"https://api.census.gov/data/{yr}/acs/acs5?get={','.join(chunk)}&for=county:089,690&in=state:51")
        p = RAW / f"B23001_{yr}_{i}.json"
        if not p.exists():
            with urllib.request.urlopen(urllib.request.Request(url + f"&key={ck}", headers=UA), timeout=120) as r:
                p.write_bytes(r.read())
        d = json.loads(p.read_text()); h = d[0]
        for rr in d[1:]:
            for vname in chunk:
                k = want[vname]; tot[k] = tot.get(k, 0) + float(rr[h.index(vname)])
    acs[yr] = tot
    lab = {2012: "2008-2012", 2024: "2020-2024"}[yr]
    src = f"ACS 5-year {lab}, table B23001"
    P = sum(v for (s, g_, t), v in tot.items() if t == "pop"); LF = sum(v for (s, g_, t), v in tot.items() if t == "lf")
    P65 = sum(v for (s, g_, t), v in tot.items() if t == "pop" and g_ == "65+")
    add("2 aging", "Henry County + Martinsville city", lab, "acs_pop_16_plus", P, src)
    add("2 aging", "Henry County + Martinsville city", lab, "acs_pop_16_64", P - P65, src)
    add("2 aging", "Henry County + Martinsville city", lab, "acs_pct_65_plus_of_16_plus", 100 * P65 / P, src)
    add("2 aging", "Henry County + Martinsville city", lab, "acs_labor_force", LF, src)
    for g_ in GROUPS:
        pp = sum(tot[(s, g_, "pop")] for s in "MF"); ll = sum(tot[(s, g_, "lf")] for s in "MF")
        add("2 aging", "Henry County + Martinsville city", lab, f"acs_lfpr_{g_}", 100 * ll / pp, src)
        add("2 aging", "Henry County + Martinsville city", lab, f"acs_pop_{g_}", pp, src)

rate12 = {(s, g_): acs[2012][(s, g_, "lf")] / acs[2012][(s, g_, "pop")] for s in "MF" for g_ in GROUPS}
SRC2 = "shift-share: ACS 2008-2012 B23001 participation by sex and age held fixed"
# (a) ACS only: 2008-2012 to 2020-2024
LF12 = sum(acs[2012][(s, g_, "lf")] for s in "MF" for g_ in GROUPS)
LF24 = sum(acs[2024][(s, g_, "lf")] for s in "MF" for g_ in GROUPS)
P12 = sum(acs[2012][(s, g_, "pop")] for s in "MF" for g_ in GROUPS)
P24 = sum(acs[2024][(s, g_, "pop")] for s in "MF" for g_ in GROUPS)
exp24 = sum(acs[2024][(s, g_, "pop")] * rate12[(s, g_)] for s in "MF" for g_ in GROUPS)
size = (P24 / P12 - 1) * LF12; agemix = exp24 - (P24 / P12) * LF12; rates = LF24 - exp24
G = "Henry County + Martinsville city"
for m, v in (("acs_lf_change_total", LF24 - LF12), ("acs_lf_change_from_pop_size_16plus", size),
             ("acs_lf_change_from_age_sex_mix", agemix), ("acs_lf_change_from_participation_within_age", rates),
             ("acs_lf_change_total_pct", 100 * (LF24 / LF12 - 1)),
             ("acs_lf_change_pop_and_age_pct", 100 * (exp24 / LF12 - 1)),
             ("acs_lf_change_age_mix_pct", 100 * agemix / LF12)):
    add("2 aging decomposition", G, "2008-2012 to 2020-2024", m, v, SRC2)
# (b) popest population, ACS 2008-2012 rates, vs LAUS 2009-2025
expected = {yr: sum(pop[(yr, s, g_)] * rate12[(s, g_)] for s in "MF" for g_ in GROUPS) for yr in (2010, 2024, 2025)}
for yr, v in expected.items():
    add("2 aging decomposition", G, yr, "expected_lf_fixed_2008_2012_rates_popest", v, SRC2 + " x " + SPE)
P10 = sum(pop[(2010, s, g_)] for s in "MF" for g_ in GROUPS); P25 = sum(pop[(2025, s, g_)] for s in "MF" for g_ in GROUPS)
e10, e25 = expected[2010], expected[2025]
add("2 aging decomposition", G, "2010 to 2025", "expected_lf_change_pct_pop_and_age", 100 * (e25 / e10 - 1), SRC2 + " x " + SPE)
add("2 aging decomposition", G, "2010 to 2025", "expected_lf_change_pct_pop_size_only", 100 * (P25 / P10 - 1), SPE)
add("2 aging decomposition", G, "2010 to 2025", "expected_lf_change_pct_age_mix_only",
    100 * (e25 / e10 - 1) - 100 * (P25 / P10 - 1), SRC2 + " x " + SPE)

# ---------------------------------------------------------------- 3. LAUS
bk = get_key("BLS_API_KEY")
SER = {f"LAUCN{f}000000000{s}": (f, s) for f in ("51089", "51690") for s in "3456"}
SER["LNU04000000"] = ("US", "3")
laus = {}
for a, b in ((1990, 2009), (2010, 2025)):
    p = RAW / f"laus_{a}_{b}.json"
    if not p.exists():
        body = json.dumps({"seriesid": list(SER), "startyear": str(a), "endyear": str(b), "annualaverage": True,
                           "registrationkey": bk}).encode()
        req = urllib.request.Request("https://api.bls.gov/publicAPI/v2/timeseries/data/", data=body,
                                     headers={**UA, "Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=120) as r:
            p.write_bytes(r.read())
    d = json.loads(p.read_text())
    assert d["status"] == "REQUEST_SUCCEEDED", d.get("message")
    for s in d["Results"]["series"]:
        for o in s["data"]:
            if o["period"] == "M13":
                laus[(s["seriesID"], int(o["year"]))] = float(o["value"])
SL = "BLS LAUS annual average (M13), API v2"
NM = {"51089": "Henry County", "51690": "Martinsville city"}
for y in range(1990, 2026):
    for f in ("51089", "51690"):
        add("3 unemployment", NM[f], y, "unemployment_rate", laus[(f"LAUCN{f}0000000003", y)], SL)
    u = sum(laus[(f"LAUCN{f}0000000004", y)] for f in NM); lf = sum(laus[(f"LAUCN{f}0000000006", y)] for f in NM)
    e = sum(laus[(f"LAUCN{f}0000000005", y)] for f in NM)
    add("3 unemployment", "Henry County + Martinsville city", y, "unemployment_rate", 100 * u / lf, SL + ", summed")
    add("3 unemployment", "Henry County + Martinsville city", y, "labor_force", lf, SL + ", summed")
    add("3 unemployment", "Henry County + Martinsville city", y, "employed", e, SL + ", summed")
    add("3 unemployment", "Henry County + Martinsville city", y, "unemployed", u, SL + ", summed")
    if ("LNU04000000", y) in laus:
        add("3 unemployment", "United States", y, "unemployment_rate", laus[("LNU04000000", y)], "BLS CPS LNU04000000 annual average")

with open(OUT, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["item", "geography", "year", "measure", "value", "source"]); w.writeheader(); w.writerows(rows)
print(f"wrote {len(rows)} rows to {OUT}; CAINC4 last year {last4}, CAINC35 last year {last35}")
