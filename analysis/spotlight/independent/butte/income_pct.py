"""Tract 1.02 median income percentile. Usage: python -I income_pct.py raw"""
import sys, os, json, urllib.request, urllib.parse
sys.path.insert(0, os.path.expanduser("~/.claude/d4tp-process"))
from d4tp_env import get_key, load_env; load_env()
K = get_key("CENSUS_API_KEY"); R = sys.argv[1]; f = os.path.join(R, "acs2024_b19013_alltracts.json")
if not os.path.exists(f):
    rows = None
    for s in [f"{i:02d}" for i in range(1,57) if i not in (3,7,14,43,52)]:
        u = "https://api.census.gov/data/2024/acs/acs5?" + urllib.parse.urlencode({"get":"B19013_001E","for":"tract:*","in":f"state:{s}","key":K}, safe=":,*")
        d = json.load(urllib.request.urlopen(u, timeout=120)); rows = d if rows is None else rows + d[1:]
    json.dump(rows, open(f, "w"))
rows = json.load(open(f)); inc = {r[1]+r[2]+r[3]: float(r[0]) for r in rows[1:] if r[0] and float(r[0]) > 0}
ap = {r[2]+r[3]+r[4]: r for r in json.load(open(os.path.join(R, "acs2024_pop_alltracts.json")))[1:]}
keep = {k: v for k, v in inc.items() if k in ap and float(ap[k][0]) >= 500 and float(ap[k][1]) / float(ap[k][0]) < 0.5}
v0 = inc["30093000102"]
print("1.02 median income", v0, "pct rank all:", round(100*sum(v < v0 for v in inc.values())/len(inc),1), "filtered:", round(100*sum(v < v0 for v in keep.values())/len(keep),1))
print("1.01 median income", inc.get("30093000101"))
