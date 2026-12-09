import sys, json, urllib.request
sys.path.insert(0, '/Users/ericpachman/.claude/d4tp-process')
import d4tp_env
import os
d4tp_env.load_env()
key=d4tp_env.get_key("BLS_API_KEY")
assert key, 'no key'
R=sys.argv[1]
areas={'M':'5100001','S':'5100000','N':'0000000'}
occs=['311120','510000','000000']
dts=['01','13','16']
ids=[f"OEU{t}{a}000000{o}{d}" for t,a in areas.items() for o in occs for d in dts]
body=json.dumps({"seriesid":ids,"startyear":"2025","endyear":"2025","registrationkey":key}).encode()
req=urllib.request.Request("https://api.bls.gov/publicAPI/v2/timeseries/data/",data=body,headers={'Content-type':'application/json'})
out=json.load(urllib.request.urlopen(req))
json.dump(out,open(f"{R}/raw/oews/oews_2025.json","w"),indent=1)
print(out['status'],out.get('message'))
for s in out['Results']['series']:
    print(s['seriesID'],[(x['year'],x['period'],x['value']) for x in s['data']])
