import sys, json, requests
from pathlib import Path
sys.path.insert(0, str(Path.home()/'.claude/d4tp-process'))
from d4tp_env import read_env_file
KEY = read_env_file(Path.home()/'.claude/d4tp-process/.env')['BLS_API_KEY']
OUT = Path(__file__).parent/'raw'/'bls.json'
series = [f'LAUCN{f}000000000{s}' for f in ('51690','51089') for s in (3,4,5,6)]
series += ['LNU04000000','CEU3231500001','CEU3231300001','CEU3133700001','CEU3000000001']
data = {}
for a,b in [(1990,2009),(2010,2025)]:
    r = requests.post('https://api.bls.gov/publicAPI/v2/timeseries/data/',
        json={'seriesid':series,'startyear':str(a),'endyear':str(b),'annualaverage':True,'registrationkey':KEY}, timeout=120)
    j = r.json(); print(j['status'], j.get('message'))
    for s in j['Results']['series']:
        for d in s['data']:
            data.setdefault(s['seriesID'],{})[d['year']+d['period']] = d['value']
OUT.write_text(json.dumps(data))
print({k: len(v) for k,v in data.items()})
