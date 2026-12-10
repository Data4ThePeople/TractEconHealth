"""Tie-out for the Butte spotlight (M002). Recomputes each charted and quoted number from the raw files or the
Census API by a separate path, and compares it with the chart CSVs, meta titles and analysis CSVs.
Output: analysis/spotlight/tieout_butte.csv. Run: python3 scripts/99jz_butte_tieout.py
"""
import json, os, sys, zipfile, io
from pathlib import Path
import numpy as np, pandas as pd, requests
sys.path.insert(0, str(Path(__file__).parent)); sys.path.insert(0, os.path.expanduser("~/.claude/d4tp-process"))
from common import RAW, PROC, ROOT
from d4tp_env import get_key, load_env
load_env(); KEY = get_key("CENSUS_API_KEY")
B = ROOT / "analysis/spotlight/butte"; IMG = ROOT / "posts/spotlight-butte/images"
R = []
def chk(item, ours, check, tol=0.05):
    ok = (ours == check) if isinstance(check, str) else bool(abs(float(ours) - float(check)) <= tol)
    R.append(dict(item=item, ours=ours, check=check, tol=tol, ok=ok))
def meta(stem): return json.load(open(IMG / f"{stem}.meta.json"))
def csv(stem): return pd.read_csv(IMG / f"{stem}.csv")
def api(get, f, i=None, year=2024):
    p = {"get": get, "for": f, "key": KEY}
    if i: p["in"] = i
    j = requests.get(f"https://api.census.gov/data/{year}/acs/acs5", params=p, timeout=120).json()
    d = pd.DataFrame(j[1:], columns=j[0])
    for k in d.columns:
        if k not in ("state", "county", "tract", "us", "NAME"): d[k] = pd.to_numeric(d[k])
    return d

# population: NBER file read raw with csv module, Census 2020 PL from API
import csv as _c
row = [r for r in _c.DictReader(open(RAW / "county_pop/cencounts.csv")) if r["fips"] == "30093"][0]
p20 = int(requests.get("https://api.census.gov/data/2020/dec/pl", params={"get": "P1_001N", "for": "county:093", "in": "state:30", "key": KEY}, timeout=60).json()[1][0])
c = csv("01-population").set_index("date").value
chk("1920 county pop", c[1920], int(row["pop1920"]), 0); chk("1900 county pop", c[1900], int(row["pop1900"]), 0)
chk("1990 county pop", c[1990], int(row["pop1990"]), 0); chk("2020 county pop (PL)", c[2020], p20, 0)
drop = round(100 * (1 - p20 / int(row["pop1920"])))
chk("pop title %", meta("01-population")["title"], f"Silver Bow County has {drop}% fewer people than in 1920")

# mining jobs: BEA zip, read with the csv module
def bea(z, rng):
    t = zipfile.ZipFile(RAW / f"bea/{z}.zip").read(f"{z}_MT_{rng}.csv").decode("latin-1")
    out = {}
    for r in _c.DictReader(io.StringIO(t)):
        if r["GeoFIPS"].strip().strip('"').strip() == "30093" and r["LineCode"].strip() == "200":
            out = {int(k): (float(v) if v.strip().replace(".", "").isdigit() else np.nan) for k, v in r.items() if k and k.strip().isdigit()}
    return out
mj = {**bea("CAEMP25S", "1969_2000"), **bea("CAEMP25N", "2001_2022")}
c = csv("02-mining-jobs").set_index("date").value
for y in (1969, 1974, 1980, 1982, 1984, 2000, 2022): chk(f"mining jobs {y}", c[y], mj[y], 0)
chk("mining peak year", int(pd.Series(mj).idxmax()), 1974, 0)
chk("mining title", meta("02-mining-jobs")["title"], f"Mining jobs fell {round(100 * (1 - mj[1984] / mj[1974]))}% from 1974 to 1984")
chk("mining (D) years count", sum(np.isnan(v) for v in mj.values()), int(c.isna().sum()) + (54 - len(c)), 0)

# poverty: ACS tract and county from API; 1990/2000 tract from history_final; county 1990/2000 from NHGIS file
c = csv("03-poverty"); cv = lambda y, s: c[(c.date == y) & (c.series == s)].value.iloc[0]
d = api("B17001_001E,B17001_002E", "tract:000101,000102", "state:30 county:093")
chk("poverty tracts 2020-24", cv("2020-2024", "Uptown and South Central Butte"), round(100 * d.B17001_002E.sum() / d.B17001_001E.sum(), 1), 0.051)
d2 = d[d.tract == "000102"]; chk("poverty 1.02 2020-24", cv("2020-2024", "Tract 1.02"), round(100 * d2.B17001_002E.sum() / d2.B17001_001E.sum(), 1), 0.051)
d = api("B17001_001E,B17001_002E", "county:093", "state:30"); chk("poverty county 2020-24", cv("2020-2024", "Silver Bow County"), round(100 * d.B17001_002E[0] / d.B17001_001E[0], 1), 0.051)
d = api("B17001_001E,B17001_002E", "us:1"); chk("poverty US 2020-24", cv("2020-2024", "United States"), round(100 * d.B17001_002E[0] / d.B17001_001E[0], 1), 0.051)
d = api("B17001_001E,B17001_002E", "county:093", "state:30", 2012); chk("poverty county 2008-12", cv("2008-2012", "Silver Bow County"), round(100 * d.B17001_002E[0] / d.B17001_001E[0], 1), 0.051)
j = requests.get("https://api.census.gov/data/2000/dec/sf3", params={"get": "P087001,P087002", "for": "county:093", "in": "state:30", "key": KEY}, timeout=60).json()[1]
chk("poverty county 2000 (SF3 API vs NHGIS)", cv("2000", "Silver Bow County"), round(100 * int(j[1]) / int(j[0]), 1), 0.051)
j = requests.get("https://api.census.gov/data/2000/dec/sf3", params={"get": "P087001,P087002", "for": "us:1", "key": KEY}, timeout=60).json()[1]
chk("poverty US 2000 (SF3 API vs NHGIS)", cv("2000", "United States"), round(100 * int(j[1]) / int(j[0]), 1), 0.051)
for y, v in (("1990", 33.5), ("2000", 33.9), ("2008-2012", 32.0)): chk(f"poverty tracts {y} (deep file)", cv(y, "Uptown and South Central Butte"), v, 0.051)

# matched health: recompute the match from tracts.parquet
t = pd.read_parquet(PROC / "tracts.parquet"); x = t.loc["30093000102"]
m = t[((t.smoking - x.smoking).abs() <= 2) & ((t.pct_above_200fpl - x.pct_above_200fpl).abs() <= 5) & (t.index != "30093000102")]
c = csv("04-health-matched")
for k, lab in (("smoking", "Smoking"), ("copd", "COPD"), ("fair_poor_health", "Fair or poor health"), ("diabetes", "Diabetes")):
    s = c[c.series.str.endswith(": " + lab)].value.tolist()
    chk(f"{k} 1.02", s[0], round(x[k], 1), 0.051); chk(f"{k} matched median", s[1], round(m[k].median(), 1), 0.051)
    chk(f"{k} US tract median", s[2], round(t[k].median(), 1), 0.051)
chk("matched n", int(meta("04-health-matched")["caption"].split("of the ")[1].split(" ")[0]), len(m), 0)
chk("1.02 copd vs US median (deep file 13.9/6.5)", round(x.copd, 1), 13.9, 0.051)

# life expectancy: USALEEP raw
le = pd.read_csv(RAW / "usaleep/US_A.CSV", dtype=str); le = le[le["Tract ID"].str.zfill(11).str.startswith("30093")]
lv = le.set_index(le["Tract ID"].str.zfill(11).str[-4:-2].str.lstrip("0"))["e(0)"].astype(float)
c = csv("05-life-expectancy").set_index("series").value
for k, v in lv.items(): chk(f"LE tract {k}", c[f"Tract {k}"], v, 0)
chk("tract 1 lowest", lv.idxmin(), "1"); chk("LE others min", sorted(lv)[1], 74.7, 0); chk("LE others max", lv.max(), 79.2, 0)

# death rates: recompute rank and percentile from the county file
r = pd.read_csv(ROOT / "analysis/spotlight/pr/aadr_county_2020_2024.csv", dtype={"fips": str}).set_index("fips")
us = r[~r.index.str.startswith("72")]; mt = r[r.index.str.startswith("30")]; sb = r.loc["30093", "aadr"]
chk("Silver Bow AADR", round(sb, 1), 1023.0, 0.05); chk("AADR US percentile", round(100 * (us.aadr < sb).mean()), 70, 0)
chk("AADR Montana rank", int((mt.aadr > sb).sum()) + 1, 8, 0); chk("Montana counties", len(mt), 56, 0)

# Medicaid 19-64: API, by a different variable pick (labels)
lab = requests.get("https://api.census.gov/data/2024/acs/acs5/groups/C27007.json", timeout=60).json()["variables"]
num = [k for k, v in lab.items() if k.endswith("E") and "19 to 64" in v["label"] and v["label"].endswith("With Medicaid/means-tested public coverage")]
den = [k for k, v in lab.items() if k.endswith("E") and v["label"].endswith("19 to 64 years:")]
c = csv("06-medicaid").set_index("series").value
for nm, f, i in (("Tract 1.02", "tract:000102", "state:30 county:093"), ("Butte tracts", "tract:000101,000102", "state:30 county:093"),
                 ("Silver Bow County", "county:093", "state:30"), ("Montana", "state:30", None), ("U.S.", "us:1", None)):
    d = api(",".join(num + den), f, i); chk(f"Medicaid 19-64 {nm}", c[nm], round(100 * d[num].sum().sum() / d[den].sum().sum(), 1), 0.051)

# key measures table vs key_measures.csv
K = pd.read_csv(ROOT / "analysis/spotlight/key_measures.csv"); K = K[K.cand_id == "M002"]
c = csv("00-key-measures")
for r_ in K.itertuples(): chk(f"key {r_.measure}", c[c.series == f"Butte tracts: {r_.measure}"].value.iloc[0], r_.value, 1e-6)
d = api("B22003_001E,B22003_002E", "tract:000101,000102", "state:30 county:093")
chk("key SNAP by API", round(K[K.measure == "Households on SNAP (%)"].value.iloc[0], 1), round(100 * d.B22003_002E.sum() / d.B22003_001E.sum(), 1), 0.051)

# every meta: alt under 500, title under 70
for f in sorted(IMG.glob("*.meta.json")):
    mm = json.load(open(f)); chk(f"alt length {f.stem}", len(mm["alt"]) < 500, True, 0); chk(f"title length {f.stem}", len(mm["title"]) <= 60, True, 0)

T = pd.DataFrame(R); T.to_csv(ROOT / "analysis/spotlight/tieout_butte.csv", index=False)
print(f"{T.ok.sum()} of {len(T)} checks pass"); print(T[~T.ok].to_string(index=False))
