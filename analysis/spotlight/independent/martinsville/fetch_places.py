import requests, csv, io
from pathlib import Path
OUT = Path(__file__).parent/'raw'/'places2025_tract.csv'
rows=[]; off=0
while True:
    r = requests.get('https://data.cdc.gov/resource/cwsq-ngmh.csv', params={
        '$select':'year,stateabbr,countyfips,locationname,measureid,data_value_type,data_value,totalpopulation,totalpop18plus',
        '$where':"measureid in ('GHLTH','DIABETES','BPHIGH','MHLTH') AND datavaluetypeid='CrdPrv'",
        '$order':'locationname,measureid','$limit':50000,'$offset':off}, timeout=300)
    r.raise_for_status()
    part = list(csv.DictReader(io.StringIO(r.text)))
    rows += part; off += 50000
    if len(part) < 50000: break
with OUT.open('w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
print(len(rows))
