import json, csv
from pathlib import Path
D = Path(__file__).resolve().parent; R = D / "raw"
va = json.loads((R / "cms/va_year_0.json").read_text()); us = json.loads((R / "cms/us_year.json").read_text())
def n(x, k):
    v = x[k].strip()
    return None if v in ("", "*") else int(v)
F = ["TOT_BENES", "AGED_TOT_BENES", "DUAL_TOT_BENES", "FULL_DUAL_TOT_BENES", "PART_DUAL_TOT_BENES", "QMB_ONLY_BENES", "QMB_PLUS_BENES", "SLMB_ONLY_BENES", "SLMB_PLUS_BENES", "QDWI_QI_BENES", "OTHR_FULL_DUAL_MDCD_BENES"]
def row(rows, **kw):
    out = [r for r in rows if all(r[k].strip() == v for k, v in kw.items())]
    assert len(out) == 1, (kw, len(out)); return out[0]
pop = {}
with open(R / "popest/co-est2025-alldata.csv", encoding="latin-1") as f:
    for r in csv.DictReader(f):
        pop[r["STATE"] + r["COUNTY"]] = {y: int(r[f"POPESTIMATE{y}"]) for y in range(2020, 2026)}
uspop = {y: sum(v[y] for k, v in pop.items() if k.endswith("000")) for y in range(2020, 2026)}
print("FIPS in CMS VA rows:", sorted(set(r["BENE_FIPS_CD"].strip() for r in va if r["BENE_COUNTY_DESC"].strip() in ("Henry", "Martinsville City"))))
print("== 2025 ==")
H = row(va, YEAR="2025", BENE_FIPS_CD="51089"); M = row(va, YEAR="2025", BENE_FIPS_CD="51690")
S = row(va, YEAR="2025", BENE_GEO_LVL="State"); N = row(us, YEAR="2025")
for k in F: print(f"{k:28s} H {n(H,k)} M {n(M,k)} sum {(n(H,k) or 0)+(n(M,k) or 0)}  VA {n(S,k)}  US {n(N,k)}")
t = lambda k: n(H, k) + n(M, k)
p2 = pop["51089"][2025] + pop["51690"][2025]
print("popest 2025 H+M", p2, "VA", pop["51000"][2025], "US(50+DC)", uspop[2025])
print("Medicare share: area %.2f%%  VA %.2f%%  US %.2f%%" % (t("TOT_BENES")/p2*100, n(S,"TOT_BENES")/pop["51000"][2025]*100, n(N,"TOT_BENES")/uspop[2025]*100))
print("Dual share of benes: area %.2f%%  VA %.2f%%  US %.2f%%" % (t("DUAL_TOT_BENES")/t("TOT_BENES")*100, n(S,"DUAL_TOT_BENES")/n(S,"TOT_BENES")*100, n(N,"DUAL_TOT_BENES")/n(N,"TOT_BENES")*100))
fs = sum(t(k) for k in ("QMB_PLUS_BENES", "SLMB_PLUS_BENES", "OTHR_FULL_DUAL_MDCD_BENES"))
ps = sum(t(k) for k in ("QMB_ONLY_BENES", "SLMB_ONLY_BENES", "QDWI_QI_BENES"))
print("full from parts", fs, "vs field", t("FULL_DUAL_TOT_BENES"), "| partial from parts", ps, "vs field", t("PART_DUAL_TOT_BENES"), "| full+partial", t("FULL_DUAL_TOT_BENES") + t("PART_DUAL_TOT_BENES"), "vs dual", t("DUAL_TOT_BENES"))
# city 65+ population 2025, vintage 2025 agesex
with open(R / "popest/cc-est2025-agesex-51.csv", encoding="latin-1") as f:
    rows = list(csv.DictReader(f))
yrkey = max(int(r["YEAR"]) for r in rows)
for c in ("089", "690"):
    r = [x for x in rows if x["COUNTY"] == c and int(x["YEAR"]) == yrkey][0]
    print("agesex YEAR code", yrkey, c, "65+", r["AGE65PLUS_TOT"], "total", r["POPESTIMATE"])
print("== CMS split over time (TOT, AGED) ==")
for y in range(2018, 2026):
    try:
        h = row(va, YEAR=str(y), BENE_FIPS_CD="51089"); m = row(va, YEAR=str(y), BENE_FIPS_CD="51690")
    except AssertionError as e: print(y, "missing", e); continue
    print(y, "H tot", n(h,"TOT_BENES"), "aged", n(h,"AGED_TOT_BENES"), "| M tot", n(m,"TOT_BENES"), "aged", n(m,"AGED_TOT_BENES"), "| sum tot", n(h,"TOT_BENES")+n(m,"TOT_BENES"), "| city share %.1f%%" % (n(m,"TOT_BENES")/(n(h,"TOT_BENES")+n(m,"TOT_BENES"))*100), "| city pop share %.1f%%" % (pop["51690"].get(y, float('nan'))/(pop["51690"].get(y,1)+pop["51089"].get(y,1))*100 if y>=2020 else float('nan')))
