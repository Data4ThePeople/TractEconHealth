import json, sys
from pathlib import Path
raw=Path(sys.argv[1])
t=json.load(open(raw/"places2025_tracts.json"))
c=json.load(open(raw/"places2025_county.json"))
print("tract year(s):", sorted(set(r["year"] for r in t)), "release cwsq-ngmh 2025")
for m in ("GHLTH","DIABETES","BPHIGH","MHLTH"):
    rs=[r for r in t if r["measureid"]==m and r["datavaluetypeid"]=="CrdPrv"]
    w=sum(float(r["totalpop18plus"]) for r in rs); v=sum(float(r["data_value"])*float(r["totalpop18plus"]) for r in rs)/w
    per={r["locationname"]:r["data_value"] for r in rs}
    for typ in ("CrdPrv","AgeAdjPrv"):
        cs=[r for r in c if r["measureid"]==m and r["datavaluetypeid"]==typ]
        if not cs: continue
        cw=sum(float(r["totalpop18plus"]) for r in cs if r.get("totalpop18plus") and r.get("data_value"))
        cv=sum(float(r["data_value"])*float(r["totalpop18plus"]) for r in cs if r.get("totalpop18plus") and r.get("data_value"))/cw
        print(f"{m}: five tracts crude weighted {v:.2f}% (n={len(rs)}) {per} | all counties {typ} weighted {cv:.2f}% (n={len(cs)})")
