import json, subprocess
from pathlib import Path
D = Path(__file__).resolve().parent / 'raw'
def load(name):
    j = json.load(open(D/name)); res = j['results']; nxt = j.get('next'); i = 0
    while nxt:
        i += 1; f = D/f'{name}.p{i}'
        if not f.exists(): subprocess.run(['curl','-sS','-o',str(f),nxt], check=True)
        j = json.load(open(f)); res += j['results']; nxt = j.get('next')
    print(name, 'count', j.get('count'), 'got', len(res)); return res
for y in [2003, 2008, 2023]:
    r = load(f'ccd_dir_{y}.json')
    for s in r:
        if s.get('county_code') in (5107, '5107') or 'MARVELL' in str(s.get('lea_name','')).upper() or 'LAKE VIEW' in str(s.get('lea_name','')).upper() or 'ELAINE' in str(s.get('lea_name','')).upper():
            print(y, s['leaid'], s['lea_name'], '|', s['school_name'], '|', s.get('city_location'), s.get('street_location'), s.get('latitude'), s.get('longitude'), 'enr', s.get('enrollment'), 'status', s.get('school_status'))
for x in load('ccd_dist_enr_2003.json'):
    if str(x['leaid']) in ('0507650',):
        print('district enrollment 2003', x)
for x in load('ccd_distdir_2003.json'):
    if str(x['leaid']) == '0507650': print('distdir 2003', {k: x[k] for k in ('lea_name','city_location','enrollment','county_code') if k in x})
