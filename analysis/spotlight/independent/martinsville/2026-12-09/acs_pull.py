import sys, os, json, urllib.request
from pathlib import Path
sys.path.insert(0, os.path.expanduser("~/.claude/d4tp-process"))
from d4tp_env import load_env, get_key
load_env()
D = Path(__file__).resolve().parent; R = D / "raw" / "acs"; R.mkdir(parents=True, exist_ok=True)
K = get_key("CENSUS_API_KEY")
def get(url, name):
    js = json.load(urllib.request.urlopen(url + f"&key={K}", timeout=120))
    (R / name).write_text(json.dumps(js)); return js
for yr in (2012, 2024):
    get(f"https://api.census.gov/data/{yr}/acs/acs5?get=group(B23001)&for=county:089,690&in=state:51", f"B23001_{yr}.json")
    get(f"https://api.census.gov/data/{yr}/acs/acs5/variables/B23001.json?x=1".replace("variables/B23001.json","groups/B23001.json"), f"B23001_{yr}_vars.json")
get("https://api.census.gov/data/2024/acs/acs5?get=group(C27006)&for=tract:000100,000200,000300,000400&in=state:51%20county:690", "C27006_city_tracts.json")
get("https://api.census.gov/data/2024/acs/acs5?get=group(C27006)&for=tract:010100,010800,011000,011200&in=state:51%20county:089", "C27006_county_tracts.json")
get("https://api.census.gov/data/2024/acs/acs5?get=group(C27006)&for=state:51", "C27006_va.json")
get("https://api.census.gov/data/2024/acs/acs5?get=group(C27006)&for=us:1", "C27006_us.json")
get("https://api.census.gov/data/2024/acs/acs5/groups/C27006.json?x=1", "C27006_vars.json")
print("ok")
