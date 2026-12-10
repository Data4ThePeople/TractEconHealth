"""Independent recomputation for the Butte post. Usage: python -I compute.py raw"""
import sys, os, json, csv, statistics as st
R = sys.argv[1]; X = os.path.join(R, "x")
out = []
def rec(name, val, post, fmt=None, note=""):
    out.append((name, val, post, note)); print(f"{name:60s} {val!s:>14} | post {post}  {note}")
def tab(f):
    d = json.load(open(os.path.join(R, f))); h = d[0]
    return [dict(zip(h, r)) for r in d[1:]]
num = lambda x: float(x) if x not in (None, "") else float("nan")

# ---------- ACS 2020-2024 ----------
tr = {r["tract"]: r for r in tab("acs2024_tract.json")}
T = [tr["000101"], tr["000102"]]
co = tab("acs2024_county.json")[0]; stt = tab("acs2024_state.json")[0]; us = tab("acs2024_us.json")[0]
S = lambda v, rows=T: sum(num(r[v]) for r in rows)
rec("ACS B01003 pop, 2 tracts", S("B01003_001E"), "about 4,800")
pl = {r["tract"]: r for r in tab("pl2020_tract.json")}
rec("2020 PL P1 pop, 2 tracts", sum(num(pl[t]["P1_001N"]) for t in ("000101","000102")), "about 4,800")
rec("2020 PL P5_003N correctional adults, 1.02", pl["000102"]["P5_003N"], 100)
rec("2020 PL P5_007N noninst GQ, 1.02", pl["000102"]["P5_007N"], 186)
rec("2020 PL P5_003N correctional adults, 1.01", pl["000101"]["P5_003N"], "(none implied)")

# median income from B19001 bins (Pareto/linear interpolation as Census)
edges = [0,10000,15000,20000,25000,30000,35000,40000,45000,50000,60000,75000,100000,125000,150000,200000]
cnt = [S(f"B19001_{i:03d}E") for i in range(2,18)]
tot = S("B19001_001E"); half = tot/2; cum = 0
for i,c in enumerate(cnt):
    if cum + c >= half:
        lo = edges[i]; hi = edges[i+1] if i+1 < len(edges) else None
        med = lo + (half-cum)/c*(hi-lo); break
    cum += c
rec("Median HH income, 2 tracts (linear in bin)", round(med), "$34,300 (CSV 34317)")
rec("US median HH income B19013", us["B19013_001E"], "$80,700 (CSV 80734)")
rec("Median as % of U.S.", round(100*med/num(us["B19013_001E"]),1), "43%")
pov = lambda rows: 100*sum(num(r["B17001_002E"]) for r in rows)/sum(num(r["B17001_001E"]) for r in rows)
rec("Poverty 2020-24, 2 tracts", round(pov(T),2), "29% (CSV 28.51)")
rec("Poverty 2020-24, tract 1.02", round(pov([tr["000102"]]),2), "40% (CSV 39.6)")
rec("Poverty 2020-24, tract 1.01", round(pov([tr["000101"]]),2), "-")
rec("Poverty 2020-24, county", round(pov([co]),2), "CSV 14.8")
rec("Poverty 2020-24, U.S.", round(pov([us]),2), "12% (CSV 12.45/12.5)")
une = lambda rows: 100*sum(num(r["B23025_005E"]) for r in rows)/sum(num(r["B23025_003E"]) for r in rows)
rec("Unemployment, 2 tracts", round(une(T),2), "4% (CSV 4.18)")
rec("Unemployment, U.S.", round(une([us]),2), "5% (CSV 5.23)")
snap = lambda rows: 100*sum(num(r["B22003_002E"]) for r in rows)/sum(num(r["B22003_001E"]) for r in rows)
rec("SNAP households, 2 tracts", round(snap(T),2), "32% (CSV 31.52)")
rec("SNAP households, U.S.", round(snap([us]),2), "12% (CSV 12.05)")
vac = lambda rows: 100*sum(num(r["B25002_003E"]) for r in rows)/sum(num(r["B25002_001E"]) for r in rows)
rec("Vacant homes, 2 tracts", round(vac(T),2), "20% (CSV 20.15)")
rec("Vacant homes, U.S.", round(vac([us]),2), "10% (CSV 10.12)")
med19 = lambda rows: 100*sum(num(r["C27007_007E"])+num(r["C27007_017E"]) for r in rows)/sum(num(r["C27007_006E"])+num(r["C27007_016E"]) for r in rows)
for nm, rows, p in [("tract 1.02",[tr["000102"]],"53% (CSV 52.8)"),("2 tracts",T,"42% (CSV 42.0)"),("county",[co],"22% (CSV 21.7)"),("Montana",[stt],"17% (CSV 17.4)"),("U.S.",[us],"16% (CSV 15.8)")]:
    rec(f"Medicaid 19-64, {nm}", round(med19(rows),2), p)
c17 = lambda r: 100*num(r["C17002_008E"])/num(r["C17002_001E"])
rec("At/above 200% poverty, tract 1.02 (C17002)", round(c17(tr["000102"]),2), "(matching input)")

# ---------- poverty history ----------
t12 = {r["tract"]: r for r in tab("acs2012_tract.json")}
rec("Poverty 2008-12, 2010 tract 1", round(pov([t12["000100"]]),2), "32% (CSV 32.0)")
rec("Poverty 2008-12, county", round(pov(tab("acs2012_county.json")),2), "CSV 17.2")
rec("Poverty 2008-12, U.S.", round(pov(tab("acs2012_us.json")),2), "CSV 14.9")
p00 = lambda rows: 100*sum(num(r["P087002"]) for r in rows)/sum(num(r["P087001"]) for r in rows)
rec("Poverty 2000, county (SF3 P087)", round(p00(tab("sf3_2000_county.json")),2), "CSV 14.9")
rec("Poverty 2000, U.S. (SF3 P087)", round(p00(tab("sf3_2000_us.json")),2), "CSV 12.4")
# 2000 tracts to 2010 tract 1 via crosswalk
xw00 = [r for r in csv.DictReader(open(os.path.join(X,"nhgis_tr2000_tr2010.csv"))) if r["tr2010ge"]=="30093000100"]
s00 = {(r["tract"]+"00")[-6:] if len(r["tract"])==4 else r["tract"]: r for r in tab("sf3_2000_tract.json")}
num_ = den_ = 0
for r in xw00:
    t = r["tr2000ge"][5:]; w = float(r["wt_pop"])
    if t in s00: num_ += w*num(s00[t]["P087002"]); den_ += w*num(s00[t]["P087001"])
    else: print("  missing 2000 tract", t, w)
rec("Poverty 2000, 2010 tract 1 (crosswalk wt_pop)", round(100*num_/den_,2), "34% (CSV 33.9)", f"from {[(r['tr2000ge'],r['wt_pop']) for r in xw00]}")
# 1990
def rd(f):
    return list(csv.DictReader(open(os.path.join(X,"nhgis0031_csv",f), encoding="latin-1")))
def nh(f):
    rows = rd(f)
    # csv_no_header: get columns from codebook order; E07001..E07024 are last 24 columns
    return rows
def p90(row):
    v = [float(row[f"E07{i:03d}"]) for i in range(1,25)]; return sum(v[12:]), sum(v)
nat = nh("nhgis0031_ds123_1990_nation.csv")[0]; b,t = p90(nat)
rec("Poverty 1990, U.S. (NP117)", round(100*b/t,2), "CSV 13.1")
cty = [r for r in nh("nhgis0031_ds123_1990_county.csv") if r["GISJOIN"]=="G3000930"]
b,t = p90(cty[0]); rec("Poverty 1990, county (NP117)", round(100*b/t,2), "CSV 14.7")
trs = {r["GISJOIN"]: r for r in nh("nhgis0031_ds123_1990_tract.csv") if r["GISJOIN"].startswith("G3000930")}
xw90 = [r for r in csv.DictReader(open(os.path.join(X,"nhgis_tr1990_tr2010.csv"))) if r["tr2010ge"]=="30093000100"]
nb = nd = 0
for r in xw90:
    g = r["tr1990gj"]; w = float(r["wt_pop"])
    if g in trs: b,t = p90(trs[g]); nb += w*b; nd += w*t
    else: print("  missing 1990 tract", g)
rec("Poverty 1990, 2010 tract 1 (crosswalk wt_pop)", round(100*nb/nd,2), "34% (CSV 33.5)")
b,t = p90(trs["G30009300001"]); rec("Poverty 1990, nominal 1990 tract 1", round(100*b/t,2), "-")
rec("Share of 1990 tract 1 people to 2010 tract 1 (wt_pop)", [r["wt_pop"] for r in csv.DictReader(open(os.path.join(X,"nhgis_tr1990_tr2010.csv"))) if r["tr1990gj"]=="G30009300001" and r["tr2010ge"]=="30093000100"], "94.9%")

# ---------- population ----------
cp = [r for r in csv.reader(open(os.path.join(X,"nhgis0032_csv","nhgis0032_ts_nominal_county.csv"), encoding="latin-1")) if r[0]=="G3000930"][0]
yrs = list(range(1790,2030,10)); popd = dict(zip(yrs, cp[7:]))
for y in range(1900,2030,10): rec(f"Silver Bow pop {y} (NHGIS A00)", popd[y], "see 01-population.csv")
for y,v in [(2000,"P001001"),(2010,"P001001"),(2020,"P1_001N")]:
    rec(f"Silver Bow pop {y} (Census API)", tab(f"county_pop_{y}.json")[0][v], "")
rec("Drop from 1920 peak to 2020", round(100*(1-int(popd[2020])/int(popd[1920])),2), "42%")

# ---------- BEA ----------
def bea(f):
    rows = list(csv.reader(open(os.path.join(X,f), encoding="latin-1")))
    h = rows[0]; d = {}
    for r in rows[1:]:
        if len(r) > 5 and r[0].strip().strip('"') == "30093": d[r[4].strip()] = dict(zip(h, r))
    return h, d
mj = {}
for f in ["CAEMP25S_MT_1969_2000.csv", "CAEMP25N_MT_2001_2022.csv"]:
    h, d = bea(f)
    print("  line 200 desc:", d["200"]["Description"].strip())
    for k in h[8:]:
        v = d["200"][k].strip()
        mj[int(k)] = float(v) if v.replace(".","").isdigit() else None
rec("Mining jobs 1969-2022 (BEA line 200)", {k:(int(v) if v else None) for k,v in mj.items()}, "see 02-mining-jobs.csv")
rec("Mining 1974 / 1980 / 1982 / 1984 / 2022", (mj[1974],mj[1980],mj[1982],mj[1984],mj[2022]), "3563/1314/985/201/586")
rec("Peak year 1969-2000", max((v,k) for k,v in mj.items() if v and k<=2000), "3,563 in 1974")
rec("Drop 1974 to 1984", round(100*(1-mj[1984]/mj[1974]),2), "94%")

# ---------- USALEEP ----------
le = {r["Tract ID"]: float(r["e(0)"]) for r in csv.DictReader(open(os.path.join(R,"US_A.CSV"))) if r["Tract ID"].startswith("30093")}
rec("USALEEP Silver Bow tracts", le, "70.4; others 74.7-79.2")

# ---------- HUD vouchers ----------
h = json.load(open(os.path.join(R,"hud_hcv_30093.json")))
hv = {f["attributes"]["GEOID"]: (f["attributes"]["HCV_PUBLIC"], round(f["attributes"]["HCV_PUBLIC_PCT"],2)) for f in h["features"]}
rec("HUD HCV by tract", hv, "1.02: 359, 37%, most in county")

# ---------- PLACES ----------
P = json.load(open(os.path.join(R,"places2025_tract.json")))
pl_ = {}
for r in P:
    if r.get("data_value") in (None,""): continue
    pl_.setdefault(r["locationname"], {})[r["measureid"]] = float(r["data_value"])
    pl_[r["locationname"]]["_a"] = float(r["totalpop18plus"]); pl_[r["locationname"]]["_st"] = r["stateabbr"]
print("  PLACES tracts:", len(pl_), "years:", sorted({r["year"] for r in P}))
t102 = pl_["30093000102"]; t101 = pl_["30093000101"]
rec("PLACES 1.02 smoking/COPD/GHLTH/DIABETES", (t102["CSMOKING"],t102["COPD"],t102["GHLTH"],t102["DIABETES"]), "27.8/13.9/35.7/14.7")
med = lambda m: st.median([v[m] for v in pl_.values() if m in v])
rec("U.S. tract median smoking/COPD/GHLTH/DIABETES", (med("CSMOKING"),med("COPD"),med("GHLTH"),med("DIABETES")), "13.0/6.5/19.4/11.9")
def wavg(ids, m):
    xs = [(pl_[i][m], pl_[i]["_a"]) for i in ids if m in pl_[i]]
    return sum(a*b for a,b in xs)/sum(b for a,b in xs)
for m,p in [("GHLTH","29% (CSV 29.12)"),("DIABETES","13% (CSV 12.74)"),("BPHIGH","35% (CSV 34.67)"),("MHLTH","23% (CSV 22.71)")]:
    rec(f"Key table {m}, 2 tracts adult-weighted", round(wavg(["30093000101","30093000102"],m),2), p)
    rec(f"Key table {m}, U.S. adult-weighted all tracts", round(wavg(list(pl_),m),2), {"GHLTH":"20% (20.15)","DIABETES":"12% (11.99)","BPHIGH":"34% (34.06)","MHLTH":"17% (16.80)"}[m])
# matched set
c = tab("acs2024_c17002_alltracts.json")
a200 = {}
for r in c:
    d_ = num(r["C17002_001E"])
    if d_ and d_ > 0 and num(r["C17002_008E"]) >= 0: a200[r["state"]+r["county"]+r["tract"]] = 100*num(r["C17002_008E"])/d_
s0 = t102["CSMOKING"]; i0 = a200["30093000102"]
for tol_s, tol_i in [(2,5)]:
    for strict in (False, True):
        ids = [k for k,v in pl_.items() if k!="30093000102" and "CSMOKING" in v and k in a200 and
               ((abs(v["CSMOKING"]-s0) < tol_s and abs(a200[k]-i0) < tol_i) if strict else (abs(v["CSMOKING"]-s0) <= tol_s+1e-9 and abs(a200[k]-i0) <= tol_i+1e-9))]
        rec(f"Matched tracts n (strict<{strict}) excl 1.02", len(ids), 300)
        if not strict:
            M = ids
            rec("Matched n incl 1.02", len(ids)+1, 300)
for m,p in [("CSMOKING","27.7"),("COPD","13.9"),("GHLTH","41.2"),("DIABETES","22.8")]:
    vals = [pl_[k][m] for k in M if m in pl_[k]]
    vals2 = vals + [t102[m]]
    rec(f"Matched median {m} (excl / incl 1.02)", (round(st.median(vals),2), round(st.median(vals2),2)), p)
    rec(f"  share of matched above 1.02 {m}", round(100*sum(v>t102[m] for v in vals)/len(vals),1), "-")
json.dump([list(map(str,o)) for o in out], open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"results.json"),"w"), indent=1)
