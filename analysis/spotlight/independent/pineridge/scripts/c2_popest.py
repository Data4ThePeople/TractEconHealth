import csv, sys
from pathlib import Path
raw = Path(sys.argv[1])
def row(fn, st, co):
    with open(raw/fn, encoding="latin-1", newline="") as f:
        for r in csv.DictReader(f):
            if r["STATE"].zfill(2)==st and r["COUNTY"].zfill(3)==co: return r
v09=row("co-est2009-alldata.csv","46","113")
v20=row("co-est2020-alldata.csv","46","102")
v24=row("co-est2024-alldata.csv","46","102")
print("names:", v09["CTYNAME"], v20["CTYNAME"], v24["CTYNAME"])
yrs=[]
for vin,r,ys in (("V2009",v09,range(2001,2010)),("V2020",v20,range(2011,2021)),("V2024",v24,range(2021,2025))):
    for y in ys:
        yrs.append((vin,y,int(r[f"BIRTHS{y}"]),int(r[f"DEATHS{y}"]),int(r[f"NETMIG{y}"])))
print("vintage year births deaths netmig")
for t in yrs: print(*t)
def avg(a,b,i): s=[t[i] for t in yrs if a<=t[1]<=b]; return sum(s)/len(s)
b1,d1,m1=avg(2001,2009,2),avg(2001,2009,3),avg(2001,2009,4)
b2,d2,m2=avg(2021,2024,2),avg(2021,2024,3),avg(2021,2024,4)
print(f"2001-09 avg births {b1:.1f} deaths {d1:.1f} netmig {m1:.1f}")
print(f"2021-24 avg births {b2:.1f} deaths {d2:.1f} netmig {m2:.1f}")
print(f"births change {100*(b2-b1)/b1:.1f}%  deaths change {100*(d2-d1)/d1:.1f}%")
nonneg=[(v,y,m) for v,y,b,d,m in yrs if m>=0]
print("years with netmig >=0:", nonneg, "of", len(yrs))
print("V2024 ESTIMATESBASE2020", v24["ESTIMATESBASE2020"], "POPESTIMATE2020", v24["POPESTIMATE2020"], "POPESTIMATE2024", v24["POPESTIMATE2024"])
print("V2020 POPESTIMATE2020", v20["POPESTIMATE2020"], "ESTIMATESBASE2010", v20["ESTIMATESBASE2010"])
# extra: 2021 vs 2024 peak deaths
