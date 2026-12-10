import sys, os, json, urllib.request
sys.path.insert(0, os.path.expanduser("~/.claude/d4tp-process"))
from d4tp_env import get_key, load_env; load_env()
K = get_key("IPUMS_API_KEY")
def get(u):
    r = urllib.request.Request(u, headers={"Authorization": K})
    return json.load(urllib.request.urlopen(r))
u = "https://api.ipums.org/metadata/nhgis/datasets/1990_STF3?version=2"
d = get(u)
for t in d["dataTables"]:
    if "overty" in t["description"]: print(t["name"], t["description"])
print([g["name"] for g in d["geogLevels"]][:40])
