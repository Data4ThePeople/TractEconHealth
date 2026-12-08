import json, sys, math
from pathlib import Path
api = Path(sys.argv[1])
TRACTS={("102","941000"),("102","941100"),("102","941200"),("071","941200"),("007","941200")}
def load(g, geo):
    d=json.loads((api/f"acs_{g}_{geo}.json").read_text()); h=d[0]
    return [dict(zip(h,r)) for r in d[1:]]
def area(g):
    rows=[]
    for geo in ("tracts_46102","tract_46071","tract_46007"):
        for r in load(g,geo):
            if (r["county"],r["tract"]) in TRACTS: rows.append(r)
    names=sorted(r["NAME"] for r in rows)
    assert len(rows)==5, names
    return rows
def S(rows, g, cells, kind="E"):
    tot=0.0; m2=0.0
    for r in rows:
        for c in cells:
            v=float(r[f"{g}_{c}E"]); m=float(r[f"{g}_{c}M"])
            tot+=v; m2+= (0 if m<0 else m)**2
    return tot, math.sqrt(m2)
def prop(rows,g,num,den):
    n,nm=S(rows,g,num); d,dm=S(rows,g,den); p=n/d
    under=nm**2 - p**2*dm**2
    moe=math.sqrt(under if under>=0 else nm**2 + p**2*dm**2)/d
    return 100*p, 100*moe, n, d
geos={"five tracts":None,"Oglala Lakota Co":"county_46102","SD":"sd","US":"us"}
def rowsfor(g,geo): return area(g) if geo is None else load(g,geo)
print("tracts included:", [r["NAME"] for r in area("B27010")])
specs=[("uninsured 19-64 (B27010 033+050 / 018+034)","B27010",["033","050"],["018","034"]),
 ("uninsured under 19 (B27010 017/002)","B27010",["017"],["002"]),
 ("poverty (B17001 002/001)","B17001",["002"],["001"]),
 ("poverty alt (C17002 002+003 /001)","C17002",["002","003"],["001"]),
 ("unemployment (B23025 005/003)","B23025",["005"],["003"]),
 ("SNAP households (B22003 002/001)","B22003",["002"],["001"]),
 ("SNAP households (B22010 002/001)","B22010",["002"],["001"]),
 ("vacant (B25002 003/001)","B25002",["003"],["001"])]
for lab,g,num,den in specs:
    for gn,geo in geos.items():
        p,m,n,d=prop(rowsfor(g,geo),g,num,den)
        print(f"{lab:48s} {gn:18s} {p:6.2f}% +/-{m:5.2f}  ({n:.0f}/{d:.0f})")
for gn,geo in geos.items():
    print("population B01003", gn, S(rowsfor("B01003",geo),"B01003",["001"])[0])
# median household income: interpolation from B19001
br=[(0,10000),(10000,15000),(15000,20000),(20000,25000),(25000,30000),(30000,35000),(35000,40000),(40000,45000),(45000,50000),(50000,60000),(60000,75000),(75000,100000),(100000,125000),(125000,150000),(150000,200000),(200000,None)]
def median(counts):
    tot=sum(counts); half=tot/2; cum=0
    for i,(lo,hi) in enumerate(br):
        if cum+counts[i]>=half:
            lin=lo+(half-cum)/counts[i]*(hi-lo)
            # Pareto interpolation (Census uses for brackets > certain width); compute too
            par=None
            if i>0:
                import math as M
                lo_c=tot-cum   # number >= lo
                hi_c=tot-cum-counts[i]
                if hi_c>0:
                    th=M.log(lo_c/hi_c)/M.log(hi/lo)
                    par=lo*(lo_c/half)**(1/th)
            return lin,par,tot
        cum+=counts[i]
rows=area("B19001")
counts=[sum(float(r[f"B19001_{c:03d}E"]) for r in rows) for c in range(2,18)]
print("B19001 five-tract counts", counts)
lin,par,tot=median(counts); print(f"median HH income five tracts linear {lin:,.0f}  pareto {par:,.0f}  households {tot:.0f}")
for t in rows: print("tract", t["NAME"], "households", t["B19001_001E"])
for gn,geo in (("Oglala Lakota Co","county_46102"),("SD","sd"),("US","us")):
    print("B19013 published median", gn, load("B19013",geo)[0]["B19013_001E"])
for r in load("B19013","tracts_46102")+load("B19013","tract_46071")+load("B19013","tract_46007"):
    print("tract B19013", r["NAME"], r["B19013_001E"], r["B19013_001M"])
