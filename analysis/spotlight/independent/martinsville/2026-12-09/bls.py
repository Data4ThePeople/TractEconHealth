import sys, os, json, urllib.request
from pathlib import Path
sys.path.insert(0, os.path.expanduser("~/.claude/d4tp-process"))
from d4tp_env import load_env, get_key
load_env()
D = Path(__file__).resolve().parent
ids = [f"LAUCN{f}000000000{s}" for f in ("51690", "51089") for s in (3, 4, 6)] + ["LNU04000000"]
body = json.dumps({"seriesid": ids, "startyear": "2000", "endyear": "2010", "annualaverage": True,
                   "registrationkey": get_key("BLS_API_KEY")}).encode()
req = urllib.request.Request("https://api.bls.gov/publicAPI/v2/timeseries/data/", data=body,
                             headers={"Content-Type": "application/json", "User-Agent": "d4tp-tieout"})
js = json.load(urllib.request.urlopen(req, timeout=120))
(D / "raw" / "bls_2000_2010.json").write_text(json.dumps(js, indent=1))
print(js["status"], js.get("message"))
S = {}
for s in js["Results"]["series"]:
    S[s["seriesID"]] = {int(d["year"]): float(d["value"]) for d in s["data"] if d["period"] == "M13"}
for y in (2002, 2009):
    u = S["LAUCN516900000000004"][y] + S["LAUCN510890000000004"][y]
    lf = S["LAUCN516900000000006"][y] + S["LAUCN510890000000006"][y]
    print(y, "unemp", u, "lf", lf, "rate %.3f" % (u / lf * 100), "| city rate", S["LAUCN516900000000003"][y], "county", S["LAUCN510890000000003"][y], "| US", S["LNU04000000"][y])
