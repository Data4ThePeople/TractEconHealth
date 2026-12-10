"""Independent tie-out: BLS CPI-U apparel vs all items, annual avg (M13), 1990=100."""
import sys, os, json, csv, urllib.request
from pathlib import Path
sys.path.insert(0, os.path.expanduser("~/.claude/d4tp-process"))
from d4tp_env import read_env_file

HERE = Path(__file__).parent
ROOT = HERE.parents[4]
env = read_env_file(Path.home() / ".claude/d4tp-process/.env")
KEY = env["BLS_API_KEY"]
SERIES = ["CUUR0000SAA", "CUUR0000SA0"]
URL = "https://api.bls.gov/publicAPI/v2/timeseries/data/"

def fetch(start, end, catalog=False):
    body = json.dumps({"seriesid": SERIES, "startyear": str(start), "endyear": str(end),
                       "registrationkey": KEY, "catalog": catalog, "annualaverage": True}).encode()
    req = urllib.request.Request(URL, data=body, headers={"Content-type": "application/json"})
    r = json.load(urllib.request.urlopen(req, timeout=60))
    if r.get("status") != "REQUEST_SUCCEEDED":
        raise SystemExit(f"BLS error: {r.get('message')}")
    return r

raw, catalogs = {s: {} for s in SERIES}, {}
for start in (1906, 1926, 1946, 1966, 1986, 2006):
    r = fetch(start, start + 19, catalog=(start == 2006))
    for s in r["Results"]["series"]:
        sid = s["seriesID"]
        if "catalog" in s: catalogs[sid] = s["catalog"]
        for d in s["data"]:
            if d["period"] == "M13":
                raw[sid][int(d["year"])] = float(d["value"])
(HERE / "raw_bls_m13.json").write_text(json.dumps({"annual": raw, "catalog": catalogs}, indent=1))

out = []
for sid in SERIES:
    yrs = sorted(raw[sid]); print(sid, "first annual-avg year", yrs[0], "last", yrs[-1])
    print("  catalog title:", catalogs.get(sid, {}).get("series_title"))
names = {"CUUR0000SAA": "Clothing", "CUUR0000SA0": "All prices"}
mine = {}
for sid in SERIES:
    b = raw[sid][1990]
    for y in range(1990, 2026):
        mine[(y, names[sid])] = round(raw[sid][y] / b * 100, 1)
        mine[(y, names[sid], "unrounded")] = raw[sid][y] / b * 100

built = {}
with open(ROOT / "posts/spotlight-martinsville-henry/images/06b-prices.csv") as f:
    for row in csv.DictReader(f):
        built[(int(row["date"]), row["series"])] = float(row["value"])
diffs = [(k, mine[k], built.get(k)) for k in mine if len(k) == 2 and mine[k] != built.get(k)]
extra = [k for k in built if k not in mine]
print("CSV rows built:", len(built), "mine:", sum(1 for k in mine if len(k) == 2))
print("CSV diffs:", diffs, "extra rows in built:", extra)
with open(HERE / "my_prices.csv", "w") as f:
    w = csv.writer(f); w.writerow(["year", "series", "raw_index", "rebased"])
    for sid in SERIES:
        for y in range(1990, 2026):
            w.writerow([y, names[sid], raw[sid][y], mine[(y, names[sid])]])
for n in names.values():
    v = mine[(2025, n, "unrounded")]
    print(n, "2025 rebased", round(v, 3), "pct change", round(v - 100, 2))
cl = {y: mine[(y, "Clothing", "unrounded")] for y in range(1990, 2026)}
ymax = max(cl, key=cl.get); print("Clothing peak", ymax, round(cl[ymax], 2))
print("All 2000", round(mine[(2000, "All prices", "unrounded")], 2))
print("raw 1990:", {s: raw[s][1990] for s in SERIES}, "raw 2025:", {s: raw[s][2025] for s in SERIES})
