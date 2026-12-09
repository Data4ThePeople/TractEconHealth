"""Independent recompute: BEA (CAINC4, CAINC35, CAEMP25S) and SEER ages for Martinsville + Henry County."""
import csv, gzip, sys, json
from pathlib import Path
D = Path(__file__).resolve().parent
R = D / "raw"
out = {}

def bea_rows(path, geos, lines):
    res = {}
    with open(path, encoding="latin-1") as f:
        rd = csv.reader(f)
        hdr = next(rd)
        years = [h.strip() for h in hdr[8:]]
        for row in rd:
            if len(row) < 9: continue
            g = row[0].strip().strip('"').strip()
            try: ln = int(row[4])
            except: continue
            if g in geos and ln in lines:
                vals = {}
                for y, v in zip(years, row[8:]):
                    try: vals[int(y)] = float(v)
                    except: pass
                res[(g, ln)] = vals
    return res

c4 = bea_rows(R/"bea/CAINC4_VA_1969_2025.csv", {"51929"}, {10, 47, 50})
c4us = bea_rows(R/"bea/CAINC4__ALL_AREAS_1969_2025.csv", {"00000"}, {10, 47, 50})
c4.update(c4us)
c35 = bea_rows(R/"bea/CAINC35_VA_1969_2022.csv", {"51929"}, {1000, 2400, 2700})
emp = bea_rows(R/"bea/CAEMP25S_VA_1969_2000.csv", {"51929"}, {10, 400})

def sh(g, ln, y): return c4[(g, ln)][y] / c4[(g, 10)][y] * 100
print("== CAINC4 shares, 51929 ==")
for y in [1969, 2019, 2020, 2021, 2022, 2023, 2024, 2025]:
    print(y, "wages %.2f transfers %.2f gap %.2f" % (sh("51929",50,y), sh("51929",47,y), sh("51929",50,y)-sh("51929",47,y)))
print("== CAINC4 U.S. transfers share ==")
for y in [1969, 2025]: print(y, "%.2f" % sh("00000",47,y))
print("== Without CAINC35 2400+2700, 51929 ==")
for y in [2019, 2020, 2021, 2022]:
    ui = c35[("51929",2400)][y]; oth = c35[("51929",2700)][y]
    pi = c4[("51929",10)][y] - ui - oth
    tr = c4[("51929",47)][y] - ui - oth
    w = c4[("51929",50)][y]
    print(y, "UI %.0f other %.0f | CAINC35 1000 %.0f vs CAINC4 47 %.0f | transfers %.2f%% wages %.2f%%" % (ui, oth, c35[("51929",1000)][y], c4[("51929",47)][y], tr/pi*100, w/pi*100))
print("== CAEMP25S manufacturing line 400 ==")
m = emp[("51929",400)]
for y in range(1985, 2001): print(y, int(m[y]))
print("1987->1993 change %.2f%%" % ((m[1993]/m[1987]-1)*100))

# SEER
yrs = {}
tot = {}
with gzip.open(R/"seer/va.1969_2024.singleages.through89.90plus.txt.gz", "rt") as f:
    for line in f:
        y = int(line[0:4]); fips = line[6:11]; age = int(line[16:18]); pop = int(line[18:26])
        if fips == "51913" or fips in ("51089", "51690"):
            if fips == "51913" and y >= 1980: print("WARN 51913 after 1979", y)
            if fips != "51913" and y < 1980: print("WARN separate before 1980", y, fips)
            d = yrs.setdefault(y, [0, 0, 0])
            if 25 <= age <= 54: d[0] += pop
            if age >= 65: d[1] += pop
            d[2] += pop
print("== SEER ==")
for y in sorted(yrs):
    a, o, t = yrs[y]
    print(y, a, o, t, "%.2f%%" % (o/t*100))
pk = max(yrs, key=lambda y: yrs[y][0])
print("peak 25-54", pk, yrs[pk][0], "2024", yrs[2024][0], "drop %.2f%%" % ((1-yrs[2024][0]/yrs[pk][0])*100))
json.dump({str(y): v for y, v in yrs.items()}, open(D/"seer_series.json", "w"))
# chart CSV check
chart = Path("/Users/ericpachman/PycharmProjects/TractEconHealth/posts/spotlight-martinsville-henry/images/05b-age.csv")
diffs = 0; n = 0
with open(chart) as f:
    for r in csv.DictReader(f):
        y = int(r["date"]); v = int(float(r["value"])); n += 1
        mine = yrs[y][0] if "25" in r["series"] else yrs[y][1]
        if mine != v: diffs += 1; print("CHART DIFF", y, r["series"], v, mine)
print("chart rows", n, "diffs", diffs, "series:", "years", min(yrs), max(yrs))
