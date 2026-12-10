import sys, os, urllib.request
sys.path.insert(0, os.path.expanduser("~/.claude/d4tp-process"))
from d4tp_env import get_key, load_env; load_env()
K = get_key("IPUMS_API_KEY")
for f in ["nhgis_tr1990_tr2010.zip", "nhgis_tr2000_tr2010.zip"]:
    u = "https://api.ipums.org/supplemental-data/nhgis/crosswalks/" + f
    rq = urllib.request.Request(u, headers={"Authorization": K})
    open(os.path.join(sys.argv[1], f), "wb").write(urllib.request.urlopen(rq, timeout=600).read()); print("got", f)
