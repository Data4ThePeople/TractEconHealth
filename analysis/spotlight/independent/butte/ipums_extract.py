import sys, os, json, time, urllib.request
sys.path.insert(0, os.path.expanduser("~/.claude/d4tp-process"))
from d4tp_env import get_key, load_env; load_env()
K = get_key("IPUMS_API_KEY")
OUT = sys.argv[1]
def req(u, data=None):
    r = urllib.request.Request(u, data=json.dumps(data).encode() if data else None,
        headers={"Authorization": K, "Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(r))
import sys as _s
if len(_s.argv) > 2 and _s.argv[2] == "a00":
    body = {"timeSeriesTables": {"A00": {"geogLevels": ["county"]}}, "timeSeriesTableLayout": "time_by_column_layout", "dataFormat": "csv_no_header", "description": "independent tieout county pop"}
    zipname = "nhgis_ts_a00_county.zip"
else:
  zipname = zipname
  body = {"datasets": {"1990_STF3": {"dataTables": ["NP117"], "geogLevels": ["nation", "county", "tract"]}},
        "dataFormat": "csv_no_header", "breakdownAndDataTypeLayout": "single_file",
        "description": "independent tieout butte 1990 poverty"}
r = req("https://api.ipums.org/extracts?collection=nhgis&version=2", body)
n = r["number"]; print("extract", n, flush=True)
while True:
    s = req(f"https://api.ipums.org/extracts/{n}?collection=nhgis&version=2")
    if s["status"] == "completed": break
    if s["status"] in ("failed", "canceled"): print(s); sys.exit(1)
    time.sleep(20)
url = s["downloadLinks"]["tableData"]["url"]
rq = urllib.request.Request(url, headers={"Authorization": K})
open(os.path.join(OUT, zipname), "wb").write(urllib.request.urlopen(rq).read())
print("done")
