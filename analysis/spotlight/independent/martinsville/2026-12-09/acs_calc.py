import json, re
from pathlib import Path
D = Path(__file__).resolve().parent; R = D / "raw" / "acs"
def load(n):
    js = json.loads((R / n).read_text()); h = js[0]; return [dict(zip(h, r)) for r in js[1:]]
# --- B23001: labor force participation by age (both sexes), two places summed
def lfp(yr):
    rows = load(f"B23001_{yr}.json")
    labels = {k: v["label"] for k, v in json.loads((R / f"B23001_{yr}_vars.json").read_text())["variables"].items() if k.endswith("E") and k.startswith("B23001_")}
    agg = {}  # age -> [pop, lf]
    for k, lab in labels.items():
        parts = lab.replace("Estimate!!", "").split("!!")
        parts = [p.rstrip(":") for p in parts]
        # Total, Male/Female, age, In labor force / Not in labor force, ...
        if len(parts) == 3 and parts[1] in ("Male", "Female"):
            agg.setdefault(parts[2], [0, 0])[0] += sum(int(r[k]) for r in rows)
        if len(parts) == 4 and parts[1] in ("Male", "Female") and parts[3] == "In labor force":
            agg.setdefault(parts[2], [0, 0])[1] += sum(int(r[k]) for r in rows)
    return agg
a, b = lfp(2012), lfp(2024)
groups = {"16 to 24": ["16 to 19 years", "20 and 21 years", "22 to 24 years"],
          "25 to 54": ["25 to 29 years", "30 to 34 years", "35 to 44 years", "45 to 54 years"],
          "55 to 64": ["55 to 59 years", "60 and 61 years", "62 to 64 years"],
          "65+": ["65 to 69 years", "70 to 74 years", "75 years and over"],
          "16+": None}
print("age group              2008-12   2020-24   change(pts)")
for ag in list(a):
    pa, pb = a[ag][1] / a[ag][0] * 100, b[ag][1] / b[ag][0] * 100
    print(f"{ag:22s} {pa:7.1f}%  {pb:7.1f}%  {pb-pa:+6.1f}   n={a[ag][0]},{b[ag][0]}")
print("--- grouped")
for g, mem in groups.items():
    mem = mem or list(a)
    pa = sum(a[m][1] for m in mem) / sum(a[m][0] for m in mem) * 100
    pb = sum(b[m][1] for m in mem) / sum(b[m][0] for m in mem) * 100
    print(f"{g:10s} {pa:6.1f}% {pb:6.1f}% {pb-pa:+5.1f}")
# shift-share: 2024 pop structure with 2012 rates
fixed = sum(a[m][1] / a[m][0] * b[m][0] for m in a) / sum(b[m][0] for m in a) * 100
print("16+ LFPR at 2008-12 rates but 2020-24 ages: %.1f%%" % fixed)
# by sex x age shift-share as DATASETS describes
# --- C27006
lab = {k: v["label"] for k, v in json.loads((R / "C27006_vars.json").read_text())["variables"].items()}
med = [f"C27006_{c:03d}E" for c in (4, 7, 10, 14, 17, 20)]
print("C27006 cells:", [lab[m] for m in med])
def share(rows):
    n = sum(int(r[m]) for r in rows for m in med); d = sum(int(r["C27006_001E"]) for r in rows); return n, d, n / d * 100
tr = load("C27006_city_tracts.json") + load("C27006_county_tracts.json")
print("tracts", len(tr), [r["county"] + r["tract"] for r in tr])
for nm, rows in (("8 tracts", tr), ("Virginia", load("C27006_va.json")), ("U.S.", load("C27006_us.json"))):
    n, d, s = share(rows); print(nm, n, d, "%.2f%%" % s)
