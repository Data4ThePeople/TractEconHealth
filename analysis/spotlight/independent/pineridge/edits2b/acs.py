import os, sys, json, urllib.request
sys.path.insert(0, os.path.expanduser('~/.claude/d4tp-process'))
from d4tp_env import read_env_file
KEY = read_env_file(__import__('pathlib').Path(os.path.expanduser('~/.claude/d4tp-process/.env')))['CENSUS_API_KEY']
TR = ['46102941000','46102941100','46102941200','46071941200','46007941200']
def get(year, vars_, geo):
    url = f"https://api.census.gov/data/{year}/acs/acs5?get={','.join(vars_)}&{geo}&key={KEY}"
    d = json.load(urllib.request.urlopen(url))
    return [dict(zip(d[0], r)) for r in d[1:]]
def tracts(year, vars_, tracts):
    out = []
    for c in sorted({t[2:5] for t in tracts}):
        rows = get(year, vars_, f"for=tract:*&in=state:46%20county:{c}")
        out += [r for r in rows if r['state']+r['county']+r['tract'] in tracts]
    assert len(out) == len(tracts), (len(out), tracts)
    return {v: sum(int(r[v]) for r in out) for v in vars_}, out
# 1 jobs
v = ['C24050_001E','C24050_002E','C24050_011E']
s,_ = tracts(2024, v, TR); us = get(2024, v, 'for=us:1')[0]
print('C24050 tracts', s, 'ag %.2f%% edu/health %.2f%%' % (100*s[v[1]]/s[v[0]], 100*s[v[2]]/s[v[0]]))
print('C24050 US ag %.2f%%' % (100*int(us[v[1]])/int(us[v[0]])))
# label check
lab = json.load(urllib.request.urlopen('https://api.census.gov/data/2024/acs/acs5/variables/C24050_011E.json'))['label']; print('011 label', lab)
lab = json.load(urllib.request.urlopen('https://api.census.gov/data/2024/acs/acs5/variables/C24050_002E.json'))['label']; print('002 label', lab)
# 3 poverty
pv = ['C17002_001E','C17002_002E','C17002_003E','C17002_004E','C17002_005E','C17002_006E','C17002_007E']
def rates(s):
    t=s['C17002_001E']; b100=s['C17002_002E']+s['C17002_003E']; b200=t-s['C17002_008E'] if 'C17002_008E' in s else None
    return t,b100,b200
pv8 = pv+['C17002_008E']
s,_ = tracts(2024, pv8, TR); t,b1,b2 = rates(s)
print('2020-24 tracts univ',t,'below100 %.2f%% below200 %.2f%%'%(100*b1/t,100*b2/t))
u = {k:int(x) for k,x in get(2024,pv8,'for=us:1')[0].items() if k in pv8}; t,b1,b2=rates(u)
print('2020-24 US below100 %.2f%% below200 %.2f%%'%(100*b1/t,100*b2/t))
bv=['B17001_001E','B17001_002E']; s,_=tracts(2024,bv,TR); print('B17001 2020-24 %.2f%%'%(100*s[bv[1]]/s[bv[0]]))
import pickle; pickle.dump(None, open(os.devnull,'wb'))
for yr in (2012,):
    TR10 = sys.argv[1].split(',') if len(sys.argv)>1 else []
    if TR10:
        s,rows = tracts(yr, pv8, TR10); t,b1,b2=rates(s)
        print(yr,'tracts',TR10,'univ',t,'below100 %.2f%% below200 %.2f%%'%(100*b1/t,100*b2/t))
        u = {k:int(x) for k,x in get(yr,pv8,'for=us:1')[0].items() if k in pv8}; t,b1,b2=rates(u)
        print(yr,'US below200 %.2f%%'%(100*b2/t))
        s,_=tracts(yr,bv,TR10); print('B17001',yr,'%.2f%%'%(100*s[bv[1]]/s[bv[0]]))
