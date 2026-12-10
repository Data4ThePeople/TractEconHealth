"""USALEEP U.S. figure, 2010-population-weighted. Usage: python -I us_le.py raw"""
import sys, os, json, csv, urllib.request, urllib.parse
sys.path.insert(0, os.path.expanduser("~/.claude/d4tp-process"))
from d4tp_env import get_key, load_env; load_env()
K = get_key("CENSUS_API_KEY"); R = sys.argv[1]; f = os.path.join(R, "sf1_2010_tractpop.json")
if not os.path.exists(f):
    rows = None
    for s in [f"{i:02d}" for i in range(1,57) if i not in (3,7,14,43,52)]:
        u = "https://api.census.gov/data/2010/dec/sf1?" + urllib.parse.urlencode({"get":"P001001","for":"tract:*","in":f"state:{s}","key":K}, safe=":,*")
        d = json.load(urllib.request.urlopen(u, timeout=120)); rows = d if rows is None else rows + d[1:]
    json.dump(rows, open(f, "w"))
rows = json.load(open(f)); pop = {r[1]+r[2]+r[3]: int(r[0]) for r in rows[1:]}
le = {r["Tract ID"].zfill(11): float(r["e(0)"]) for r in csv.DictReader(open(os.path.join(R, "US_A.CSV")))}
num = sum(le[k]*pop[k] for k in le if k in pop); den = sum(pop[k] for k in le if k in pop)
print("USALEEP tracts:", len(le), "pop-weighted mean:", round(num/den, 2), "coverage of U.S. pop:", round(100*den/sum(pop.values()),1))
