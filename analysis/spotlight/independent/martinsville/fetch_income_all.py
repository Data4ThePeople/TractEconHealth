import sys, json, requests
from pathlib import Path
sys.path.insert(0, str(Path.home()/'.claude/d4tp-process'))
from d4tp_env import read_env_file
KEY = read_env_file(Path.home()/'.claude/d4tp-process/.env')['CENSUS_API_KEY']
st = [f'{i:02d}' for i in range(1,57) if i not in (3,7,14,43,52)]
out = []
for s in st:
    r = requests.get('https://api.census.gov/data/2024/acs/acs5', params={'get':'B19013_001E,B01003_001E','for':'tract:*','in':f'state:{s}','key':KEY}, timeout=120)
    j = r.json(); out += j[1:]
Path(__file__).parent.joinpath('raw','b19013_all.json').write_text(json.dumps(out)); print(len(out))
