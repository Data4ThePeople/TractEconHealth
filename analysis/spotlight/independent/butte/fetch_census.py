"""Fresh Census API pulls into raw/ (argument: output dir)."""
import sys, os, json, time, urllib.request, urllib.parse
sys.path.insert(0, os.path.expanduser("~/.claude/d4tp-process"))
from d4tp_env import get_key, load_env; load_env()
K = get_key("CENSUS_API_KEY")
OUT = sys.argv[1]
def get(base, vars_, geo, inn=None, name=None):
    p = {"get": ",".join(vars_), "for": geo, "key": K}
    if inn: p["in"] = inn
    u = base + "?" + urllib.parse.urlencode(p, safe=":,*")
    for i in range(4):
        try:
            d = json.load(urllib.request.urlopen(u, timeout=120)); break
        except Exception as e:
            if i == 3: raise
            time.sleep(3)
    if name: json.dump(d, open(os.path.join(OUT, name + ".json"), "w"))
    return d
A24 = "https://api.census.gov/data/2024/acs/acs5"
A12 = "https://api.census.gov/data/2012/acs/acs5"
def grp(g, n): return [f"{g}_{i:03d}E" for i in range(1, n+1)]
v24 = grp("B17001",2) + grp("C27007",21) + grp("B22003",2) + grp("B19001",17) + grp("B23025",7) + grp("B25002",3) + ["B19013_001E","B01003_001E"] + grp("C17002",8)
geos = {"tract": ("tract:*", "state:30 county:093"), "county": ("county:093", "state:30"),
        "state": ("state:30", None), "us": ("us:1", None)}
for g,(f,i) in geos.items():
    merged = None
    for c in range(0, len(v24), 45):
        d = get(A24, ["NAME"] + v24[c:c+45], f, i)
        if merged is None: merged = d
        else:
            idx = len(merged[0]); 
            merged = [a + [x for x in b if True][1:len(v24[c:c+45])+1] for a,b in zip(merged,d)]
    json.dump(merged, open(os.path.join(OUT, f"acs2024_{g}.json"), "w"))
    get(A12, ["NAME","B17001_001E","B17001_002E"], f, i, f"acs2012_{g}")
# 2000 SF3 P087
S3 = "https://api.census.gov/data/2000/dec/sf3"
for g,(f,i) in geos.items():
    get(S3, ["NAME","P087001","P087002"], f, i, f"sf3_2000_{g}")
# 2020 PL
PL = "https://api.census.gov/data/2020/dec/pl"
get(PL, ["NAME","P1_001N","P5_001N","P5_002N","P5_003N","P5_007N","P5_008N"], "tract:*", "state:30 county:093", "pl2020_tract")
for y, base, var in [(2000,"https://api.census.gov/data/2000/dec/sf1","P001001"),(2010,"https://api.census.gov/data/2010/dec/sf1","P001001"),(2020,PL,"P1_001N")]:
    get(base, ["NAME",var], "county:093", "state:30", f"county_pop_{y}")
# C17002 for every U.S. tract (matched set)
fips = [f"{i:02d}" for i in range(1,57) if i not in (3,7,14,43,52)] + ["72"]
rows = None
for s in fips:
    d = get(A24, ["C17002_001E","C17002_008E"], "tract:*", f"state:{s}")
    rows = d if rows is None else rows + d[1:]
json.dump(rows, open(os.path.join(OUT, "acs2024_c17002_alltracts.json"), "w"))
# variable labels for C27007
json.dump(json.load(urllib.request.urlopen(A24 + "/groups/C27007.json")), open(os.path.join(OUT, "C27007_labels.json"), "w"))
print("ok")
