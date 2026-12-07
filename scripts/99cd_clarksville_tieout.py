"""Claude's tie-out for the Clarksville story-first numbers in posts/spotlight-clarksville-texas/POST_v2.md (2026-12-06).

Recomputes each new number from the raw files with separate parsing (csv module and plain json, no pandas joins), and
compares it with the value printed in the post. Also fetches school district enrollment for 1990 and 2022 from the
Urban Institute Education Data API (the post's existing enrollment sentence).
Output: analysis/spotlight/tieout_clarksville.csv
"""
import csv, json, math, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; RAW = ROOT / "data/raw"; C = RAW / "clarksville"
POST = (ROOT / "posts/spotlight-clarksville-texas/POST_v2.md").read_text()
J = lambda n: json.load(open(C / n))
rows = []


def check(name, computed, shown, tol=0.5):
    ok = abs(computed - shown) <= tol
    rows.append(dict(item=name, computed=round(computed, 3), shown=shown, match=ok))


def in_post(s):
    rows.append(dict(item=f'text "{s}" in post', computed="", shown=s, match=s in POST))


# drive
r = J("osrm_route_paris.json")["routes"][0]
check("miles to Paris Regional Health", r["distance"] / 1609.344, 31); check("minutes by car", r["duration"] / 60, 38); in_post("31 miles away, about 38 minutes")

# SAIPE
sd = {int(x[3]): (float(x[1]), int(x[2])) for x in J("api_sd_saipe.json")[1:]}
us = {int(x[3]): float(x[2]) for x in J("api_us_saipe.json")[1:]}
check("ISD child poverty min %", min(v[0] for v in sd.values()), 27); check("ISD child poverty max %", max(v[0] for v in sd.values()), 36)
check("US child poverty min %", min(us.values()), 15); check("US child poverty max %", max(us.values()), 21)
check("ISD 1995 %", sd[1995][0], 34.7, 0.05); check("ISD 1995 children", sd[1995][1], 530, 0); check("ISD 2024 %", sd[2024][0], 29.5, 0.05)
check("ISD 2024 children", sd[2024][1], 224, 0); check("ISD high 2015 %", sd[2015][0], 36.0, 0.05); check("ISD low 2019 %", sd[2019][0], 26.8, 0.05)
check("US 1995 %", us[1995], 18.7, 0.05); check("US 2024 %", us[2024], 14.7, 0.05)
rows.append(dict(item="ISD years present: 1995, 1997, 1999-2024 (no 1996, 1998)", computed=str(sorted(sd)), shown="", match=sorted(sd) == [1995, 1997] + list(range(1999, 2025))))

# city race
def nh(path, place):
    with open(path, encoding="latin-1") as f:
        rd = csv.reader(f); hdr = next(rd); next(rd)
        for row in rd:
            d = dict(zip(hdr, row))
            if d.get("STATE") == "Texas" and d.get("PLACEA") == place: return d
n80 = nh(RAW / "nhgis/extract_clarksville/nhgis0024_csv/nhgis0024_ds104_1980_place.csv", "0840")
n90 = nh(RAW / "nhgis/extract_clarksville/nhgis0024_csv/nhgis0024_ds120_1990_place.csv", "15160")
t = {1980: int(n80["C7L001"]), 2020: int(J("api_place_2020.json")[1][1])}
w = {1980: int(n80["C9D001"]), 1990: int(n90["EUY001"]), 2000: int(J("api_place_2000.json")[1][2]), 2010: int(J("api_place_2010.json")[1][2]), 2020: int(J("api_place_2020.json")[1][2])}
b = {1980: int(n80["C9D002"]), 1990: int(n90["EUY002"]), 2000: int(J("api_place_2000.json")[1][3]), 2010: int(J("api_place_2010.json")[1][3]), 2020: int(J("api_place_2020.json")[1][3])}
check("town 1980", t[1980], 4917, 0); check("town 2020", t[2020], 2857, 0); check("town drop %", 100 * (1 - t[2020] / t[1980]), 42)
check("white 1980", w[1980], 3139, 0); check("white 2020", w[2020], 1147, 0); check("white drop %", 100 * (1 - w[2020] / w[1980]), 63)
check("Black 1980", b[1980], 1733, 0); check("Black 2020", b[2020], 1313, 0); check("Black drop %", 100 * (1 - b[2020] / b[1980]), 24)
check("white 1980s drop %", 100 * (1 - w[1990] / w[1980]), 22); check("Black 1980s growth %", 100 * (b[1990] / b[1980] - 1), 4)
check("Black share 1980 %", 100 * b[1980] / t[1980], 35); check("Black share 2020 %", 100 * b[2020] / t[2020], 46)
for y, v in w.items(): in_post(f"{v:,}")
for y, v in b.items(): in_post(f"{v:,}")

# HUD
ch = [f["attributes"] for f in J("hud_public_housing.json")["features"] if (f["attributes"]["PROJECT_NAME"] or "").strip() == "COLLEGE HEIGHTS"][0]
check("College Heights units", ch["TOTAL_UNITS"], 96, 0); check("College Heights Black %", ch["PCT_BLACK"], 70); check("College Heights 62+ %", ch["PCT_AGE62PLUS"], 40)
check("College Heights income", ch["HH_INCOME"], 19482, 0)

# life expectancy and nursing homes
lt = {}
with open(RAW / "usaleep/TX_B.CSV") as f:
    for d in csv.DictReader(f):
        if d["Tract ID"].startswith("48387"): lt.setdefault(d["Tract ID"], {})[d["Age Group"]] = d
e0 = {k: float(v["Under 1"]["e(x)"]) for k, v in lt.items()}
d65 = {k: 100 * (1 - float(v["65-74"]["l(x)"]) / float(v["Under 1"]["l(x)"])) for k, v in lt.items()}
check("e0 tract 9505", e0["48387950500"], 71.3, 0.05); check("gap vs U.S. 78.7", 78.7 - e0["48387950500"], 7.4, 0.05)
check("e0 is lowest of four tracts", float(e0["48387950500"] == min(e0.values())), 1, 0)
check("die before 65, 9505 (per 100)", d65["48387950500"], 28)
oth = [k for k in lt if k != "48387950500"]
check("die before 65, others min", min(d65[k] for k in oth), 17); check("die before 65, others max", max(d65[k] for k in oth), 25)
e65o = sum(float(lt[k]["65-74"]["e(x)"]) for k in oth) / 3; v5 = lt["48387950500"]
cf = (float(v5["Under 1"]["T(x)"]) - float(v5["65-74"]["T(x)"]) + float(v5["65-74"]["l(x)"]) * e65o) / 100000
check("e0 with other tracts' 65+ rates", cf, 73.8, 0.05); check("73.8 below every other tract", float(cf < min(e0[k] for k in oth)), 1, 0)
gq = J("api_gq_2010.json")[1:]
check("nursing home residents in 9505", sum(int(x[3]) for x in gq if x[6] == "950500"), 161, 0)
check("nursing home residents countywide", sum(int(x[3]) for x in gq), 161, 0)

# insurance
def unins(g):
    d = J(f"api_ins_{g}.json"); h = d[0]; s = lambda c: sum(int(x[h.index(c)]) for x in d[1:])
    return 100 * (s("B27010_033E") + s("B27010_050E")) / (s("B27010_018E") + s("B27010_034E"))
check("uninsured 19-64 tracts %", unins("tract"), 22); check("uninsured 19-64 U.S. %", unins("us"), 12); check("uninsured 19-64 county %", unins("county"), 25)

# poverty and margin
a = J("api_acs_tract.json")[1:]
pe = sum(int(x[3]) for x in a); pn = sum(int(x[1]) for x in a)
me = math.sqrt(sum(int(x[4]) ** 2 for x in a)); mn = math.sqrt(sum(int(x[2]) ** 2 for x in a)); p = pe / pn
moe = math.sqrt(me ** 2 - p ** 2 * mn ** 2) / pn if me ** 2 > p ** 2 * mn ** 2 else math.sqrt(me ** 2 + p ** 2 * mn ** 2) / pn
check("poverty % (table)", 100 * p, 14.8, 0.05); check("poverty margin, points", 100 * moe, 7)

# enrollment (Urban Institute Education Data API, CCD directory)
for yr, shown in ((1990, 1466), (2022, 522)):
    out = subprocess.run(["curl", "-s", f"https://educationdata.urban.org/api/v1/school-districts/ccd/directory/{yr}/?leaid=4814190"], capture_output=True, text=True).stdout
    try: en = json.loads(out)["results"][0]["enrollment"]
    except Exception: en = float("nan")
    check(f"enrollment {yr}", en, shown, 0)
check("enrollment drop %", 100 * (1 - 522 / 1466), 64)

with open(ROOT / "analysis/spotlight/tieout_clarksville.csv", "w", newline="") as f:
    wr = csv.DictWriter(f, fieldnames=["item", "computed", "shown", "match"]); wr.writeheader(); wr.writerows(rows)
bad = [x for x in rows if not x["match"]]
print(f"{len(rows) - len(bad)}/{len(rows)} match"); [print("MISMATCH", x) for x in bad]
