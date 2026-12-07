import sys, json, urllib.request
sys.path.insert(0, '/Users/ericpachman/.claude/d4tp-process'); from d4tp_env import read_env_file
from pathlib import Path; k = read_env_file(Path('/Users/ericpachman/.claude/d4tp-process/.env'))['CENSUS_API_KEY']
res = {}
for yr in (2000, 2010):
    u = f"https://api.census.gov/data/{yr}/dec/sf1?get=NAME,P001001&for=place:30460,74780,21070,44090&in=state:05&key={k}"
    try: res[f"place{yr}"] = json.load(urllib.request.urlopen(u))
    except Exception as e: res[f"place{yr}"] = str(e)
for yr, ds, var in ((2020, 'dec/pl', 'P1_001N'), (2010, 'dec/sf1', 'P001001'), (2000,'dec/sf1','P001001')):
    u = f"https://api.census.gov/data/{yr}/{ds}?get=NAME,{var}&for=county:107&in=state:05&key={k}"
    try: res[f"county{yr}"] = json.load(urllib.request.urlopen(u))
    except Exception as e: res[f"county{yr}"] = str(e)
json.dump(res, open(sys.argv[1], 'w'), indent=1); print(json.dumps(res))
