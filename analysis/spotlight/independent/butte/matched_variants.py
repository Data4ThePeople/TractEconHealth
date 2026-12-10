"""Explore matched-set filter variants. Usage: python -I matched_variants.py raw"""
import sys, os, json, statistics as st
R = sys.argv[1]
def tab(f):
    d = json.load(open(os.path.join(R, f))); h = d[0]; return [dict(zip(h, r)) for r in d[1:]]
P = json.load(open(os.path.join(R, "places2025_tract.json")))
pl = {}
for r in P:
    if r.get("data_value") in (None, ""): continue
    pl.setdefault(r["locationname"], {})[r["measureid"]] = float(r["data_value"])
gid = lambda r: r["state"] + r["county"] + r["tract"]
a200 = {}
for r in tab("acs2024_c17002_alltracts.json"):
    d = float(r["C17002_001E"]); n = float(r["C17002_008E"])
    if d > 0 and n >= 0: a200[gid(r)] = 100 * n / d
acs = {gid(r): r for r in tab("acs2024_pop_alltracts.json")}
pl20 = {gid(r): r for r in tab("pl2020_alltracts.json")}
s0 = pl["30093000102"]["CSMOKING"]; i0 = a200["30093000102"]
def run(label, keep):
    ids = [k for k, v in pl.items() if k != "30093000102" and "CSMOKING" in v and k in a200 and keep(k)
           and abs(v["CSMOKING"] - s0) <= 2 + 1e-9 and abs(a200[k] - i0) <= 5 + 1e-9]
    med = {m: st.median([pl[k][m] for k in ids if m in pl[k]]) for m in ["CSMOKING", "COPD", "GHLTH", "DIABETES"]}
    print(f"{label:55s} n={len(ids)} incl1.02={len(ids)+1} medians={med}")
    return ids
run("no filter", lambda k: True)
popA = lambda k: k in acs and float(acs[k]["B01003_001E"]) >= 500
gqA = lambda k: k in acs and float(acs[k]["B01003_001E"]) > 0 and float(acs[k]["B26001_001E"]) / float(acs[k]["B01003_001E"]) < 0.5
popP = lambda k: k in pl20 and float(pl20[k]["P1_001N"]) >= 500
gqP = lambda k: k in pl20 and float(pl20[k]["P1_001N"]) > 0 and float(pl20[k]["P5_001N"]) / float(pl20[k]["P1_001N"]) < 0.5
allm = lambda k: all(m in pl[k] for m in ["CSMOKING", "COPD", "GHLTH", "DIABETES", "BPHIGH", "MHLTH"])
run("ACS pop>=500", popA)
run("ACS pop>=500 & ACS GQ<50%", lambda k: popA(k) and gqA(k))
run("ACS pop>=500 & PL GQ<50%", lambda k: popA(k) and gqP(k))
run("PL pop>=500 & PL GQ<50%", lambda k: popP(k) and gqP(k))
ids = run("ACS pop>=500 & ACS GQ<50% & all 6 measures", lambda k: popA(k) and gqA(k) and allm(k))
print("1.02 share >=200%:", round(i0, 3), "smoking", s0)
inc = ids + ["30093000102"]
print("300 incl 1.02 medians:", {m: st.median([pl[k][m] for k in inc]) for m in ["CSMOKING","COPD","GHLTH","DIABETES"]})
print("share of 299 others above 1.02:", {m: round(100*sum(pl[k][m] > pl['30093000102'][m] for k in ids)/len(ids),1) for m in ["CSMOKING","COPD","GHLTH","DIABETES"]})
