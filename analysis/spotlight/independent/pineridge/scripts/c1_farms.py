import csv, sys
from pathlib import Path
raw = Path(sys.argv[1])
rows = {}
with open(raw/"amindian.csv", encoding="latin-1", newline="") as f:
    for r in csv.DictReader(f):
        if r["Tribe"] == "Pine Ridge":
            rows[r["Characteristic"]] = r
def g(k, c): return float(rows[k][c])
F="Farms"; L="Land in farm - acres"; R="Reservation acres on farm - acres"
S="Market value of agricultural products sold (000s $)"
C="Market value of Crops, including nursery and greenhouse crops sold (000s $)"
LV="Market value of Livestock, poultry, and their products sold (000s $)"
H="Hired farm labor (000s $)"; CL="Total cropland - acres"
out=[]
def p(name,val): out.append((name,val)); print(f"{name}: {val}")
p("farms all", g(F,"All")); p("farms native", g(F,"Native"))
p("native share farms %", 100*g(F,"Native")/g(F,"All"))
p("native share reservation acres %", 100*g(R,"Native")/g(R,"All"))
p("native share sales %", 100*g(S,"Native")/g(S,"All"))
p("native sales $M", g(S,"Native")/1000); p("all sales $M", g(S,"All")/1000)
p("native share crop sales %", 100*g(C,"Native")/g(C,"All"))
p("native share livestock sales %", 100*g(LV,"Native")/g(LV,"All"))
p("livestock share of all sales %", 100*g(LV,"All")/g(S,"All"))
p("cropland share of land in farms %", 100*g(CL,"All")/g(L,"All"))
p("native % land on reservation", 100*g(R,"Native")/g(L,"Native"))
p("other % land on reservation", 100*g(R,"Non_Native")/g(L,"Non_Native"))
p("other sales per acre $", 1000*g(S,"Non_Native")/g(L,"Non_Native"))
p("native sales per acre $", 1000*g(S,"Native")/g(L,"Native"))
p("native hired labor $M", g(H,"Native")/1000)
p("check All=Native+Non sales", g(S,"Native")+g(S,"Non_Native")-g(S,"All"))
