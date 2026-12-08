import sys, json, subprocess, urllib.parse
from pathlib import Path
sys.path.insert(0, str(Path.home()/".claude/d4tp-process"))
from d4tp_env import read_env_file
key = read_env_file(Path.home()/".claude/d4tp-process/.env").get("CENSUS_API_KEY","")
raw = Path(sys.argv[1]); raw.mkdir(exist_ok=True)
def get(url, params, name):
    params = dict(params); params["key"]=key
    full = url+"?"+urllib.parse.urlencode(params, safe=":,*")
    out = subprocess.run(["curl","-sS","--max-time","120",full],capture_output=True,text=True).stdout
    try: data=json.loads(out)
    except Exception: print("FAIL",name,out[:200]); return None
    (raw/f"{name}.json").write_text(json.dumps(data))
    return data
# decennial
print(get("https://api.census.gov/data/2000/dec/sf1",{"get":"NAME,P001001","for":"county:113","in":"state:46"},"dec2000"))
print(get("https://api.census.gov/data/2010/dec/sf1",{"get":"NAME,P001001","for":"county:113","in":"state:46"},"dec2010"))
print(get("https://api.census.gov/data/2020/dec/pl",{"get":"NAME,P1_001N","for":"county:102","in":"state:46"},"dec2020"))
# ACS 2024 5-year tables
groups=["B27010","B19001","B19013","B17001","B23025","B22010","B25002","B22003","B17021","C17002","B01003"]
geos={"tracts_46102":{"for":"tract:*","in":"state:46 county:102"},
      "tract_46071":{"for":"tract:941200","in":"state:46 county:071"},
      "tract_46007":{"for":"tract:941200","in":"state:46 county:007"},
      "county_46102":{"for":"county:102","in":"state:46"},
      "sd":{"for":"state:46"},"us":{"for":"us:1"}}
for gname in groups:
    for geo,p in geos.items():
        d=get("https://api.census.gov/data/2024/acs/acs5",{"get":f"NAME,group({gname})",**p},f"acs_{gname}_{geo}")
        print(gname,geo,"ok" if d else "fail", (len(d)-1) if d else "")
