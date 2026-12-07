"""Share of people 65 and older, ACS 2020-2024 5-year (S0101 not used; B01001 summed).
Five story tracts (final_sets.csv R007), McDowell County, West Virginia, U.S.
Output: analysis/spotlight/age65_mcdowell.csv"""
import sys, requests, pandas as pd
from pathlib import Path
sys.path.insert(0, str(Path.home() / ".claude/d4tp-process"))
from d4tp_env import load_env, get_key
load_env(); KEY = get_key("CENSUS_API_KEY")
A = Path("analysis/spotlight")
T = pd.read_csv(A / "final_sets.csv", dtype={"tracts": str}).set_index("cand_id").loc["R007"].tracts.split(";")
old = [f"B01001_{i:03d}E" for i in list(range(20, 26)) + list(range(44, 50))]
V = ["B01001_001E"] + old
base = "https://api.census.gov/data/2024/acs/acs5"
def get(geo):
    p = {"get": ",".join(V), **geo}
    if KEY: p["key"] = KEY
    r = requests.get(base, params=p, timeout=60); r.raise_for_status()
    d = pd.DataFrame(r.json()[1:], columns=r.json()[0]); d[V] = d[V].astype(int); return d
tr = get({"for": "tract:*", "in": "state:54 county:047"})
tr["GEOID"] = "54047" + tr.tract
tr = tr[tr.GEOID.isin(T)]
assert len(tr) == 5
rows = []
for name, d in [("Five tracts", tr), ("McDowell County", get({"for": "county:047", "in": "state:54"})),
                ("West Virginia", get({"for": "state:54"})), ("United States", get({"for": "us:1"}))]:
    tot = d["B01001_001E"].sum(); o = d[old].sum().sum()
    rows.append({"area": name, "pop": tot, "age65plus": o, "share": round(100 * o / tot, 1)})
out = pd.DataFrame(rows); out.to_csv(A / "age65_mcdowell.csv", index=False); print(out)
