import sys, json, urllib.request
sys.path.insert(0, '/Users/ericpachman/.claude/d4tp-process'); from d4tp_env import read_env_file
from pathlib import Path; k = read_env_file(Path('/Users/ericpachman/.claude/d4tp-process/.env'))['CENSUS_API_KEY']
res = {}
for yr in (2000, 2010):
    d = json.load(urllib.request.urlopen(f"https://api.census.gov/data/{yr}/dec/sf1?get=NAME,P001001&for=place:*&in=state:05&key={k}"))
    res[yr] = [r for r in d if any(s in r[0] for s in ('Helena','Elaine','Marvell'))]
json.dump(res, open(sys.argv[1],'w'), indent=1); print(res)
