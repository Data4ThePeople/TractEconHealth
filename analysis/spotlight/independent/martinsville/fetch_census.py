import sys, json, requests
from pathlib import Path
sys.path.insert(0, str(Path.home()/'.claude/d4tp-process'))
from d4tp_env import read_env_file
KEY = read_env_file(Path.home()/'.claude/d4tp-process/.env')['CENSUS_API_KEY']
OUT = Path(__file__).parent/'raw'
TR = ['51690000100','51690000200','51690000300','51690000400','51089010100','51089010800','51089011000','51089011200']
def get(url, params):
    params = dict(params); params['key'] = KEY
    r = requests.get(url, params=params, timeout=120); r.raise_for_status(); j = r.json()
    return [dict(zip(j[0], row)) for row in j[1:]]
def groups(year, ds, grps, geos):
    res = {}
    for g in grps:
        for name, geo in geos.items():
            rows = get(f'https://api.census.gov/data/{year}/{ds}', {'get': f'NAME,group({g})', **geo})
            res.setdefault(name, []).extend(rows)
    return res
geos = {'tracts_city': {'for':'tract:*','in':'state:51 county:690'},
        'tracts_henry': {'for':'tract:*','in':'state:51 county:089'},
        'counties': {'for':'county:089,690','in':'state:51'},
        'state': {'for':'state:51'}, 'us': {'for':'us:1'}}
acs24 = groups(2024,'acs/acs5',['B19001','B19013','B17001','B23025','B22003','B25002','B01003','C17002','B19051','B19055','B19056','C27007','B27010'],geos)
(OUT/'acs2024.json').write_text(json.dumps(acs24))
acs12 = groups(2012,'acs/acs5',['B23025','C17002','B25002','B01003'],geos)
(OUT/'acs2012.json').write_text(json.dumps(acs12))
d10 = {}
for name, geo in geos.items():
    d10[name] = get('https://api.census.gov/data/2010/dec/sf1', {'get':'NAME,P001001,H003001,H003002,H003003', **geo})
(OUT/'dec2010.json').write_text(json.dumps(d10))
d20 = {}
for name, geo in geos.items():
    d20[name] = get('https://api.census.gov/data/2020/dec/pl', {'get':'NAME,P1_001N,H1_001N,H1_002N,H1_003N', **geo})
(OUT/'dec2020.json').write_text(json.dumps(d20))
d00 = get('https://api.census.gov/data/2000/dec/sf1', {'get':'NAME,P001001','for':'county:089,690','in':'state:51'})
(OUT/'dec2000.json').write_text(json.dumps(d00))
print('ok')
