import sys, os, json, urllib.request, urllib.parse
sys.path.insert(0, os.path.expanduser("~/.claude/d4tp-process"))
from d4tp_env import get_key, load_env; load_env()
K = get_key("CENSUS_API_KEY"); OUT = sys.argv[1]
fips = [f"{i:02d}" for i in range(1,57) if i not in (3,7,14,43,52)]
for name, base, vs in [("pl2020_alltracts", "https://api.census.gov/data/2020/dec/pl", "P1_001N,P5_001N"),
                       ("acs2024_pop_alltracts", "https://api.census.gov/data/2024/acs/acs5", "B01003_001E,B26001_001E")]:
    rows = None
    for s in fips:
        u = base + "?" + urllib.parse.urlencode({"get": vs, "for": "tract:*", "in": f"state:{s}", "key": K}, safe=":,*")
        d = json.load(urllib.request.urlopen(u, timeout=120))
        rows = d if rows is None else rows + d[1:]
    json.dump(rows, open(os.path.join(OUT, name + ".json"), "w")); print(name, len(rows))
