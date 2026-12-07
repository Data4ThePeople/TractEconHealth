import json, csv, sys
from collections import defaultdict
FIVE = {'0502730','0505740','0507680','0507650','0509510'}
CITIES = {'HELENA','WEST HELENA','ELAINE','MARVELL','LEXA','BARTON','LAKE VIEW','POPLAR GROVE','WABASH','TURNER','POSTELLE','ONEIDA','LAMBROOK','CRUMROD','LAKEVIEW','HELENA-WEST HELENA','HELENA WEST HELENA','WEST HELENA'}
def enr(r):
    e = r.get('enrollment'); 
    return e if isinstance(e,(int,float)) and e > 0 else 0
rows=[]; byyear={}
for y in range(1986, 2024):
    d=json.load(open(f'raw/ccd/ar_{y}.json'))
    has_cc = any(r.get('county_code') not in (None,-1,-2,'') for r in d)
    if y >= 2002:
        sel=[r for r in d if str(r.get('county_code')).lstrip('0') == '5107']
    else:
        sel=[r for r in d if str(r['leaid']) in FIVE]
    # extra check: schools in Phillips cities outside the selection
    other=[r for r in d if (r.get('city_location') or '').upper().strip() in CITIES and r not in sel]
    for r in other: print('OUTSIDE', y, r['ncessch'], r['school_name'], r['lea_name'], r['city_location'], r.get('county_code'), r['enrollment'])
    open_=[r for r in sel if enr(r)>0]
    tot=sum(enr(r) for r in sel)
    hwh=[r for r in open_ if str(r['leaid'])=='0507680']
    kipp=[r for r in open_ if str(r['leaid'])=='0500062']
    byyear[y]=dict(year=y, has_county_code=has_cc, schools_open=len(open_), enrollment=tot,
        hwh_students=sum(enr(r) for r in hwh), hwh_schools=len(hwh),
        kipp_students=sum(enr(r) for r in kipp), kipp_schools=len(kipp),
        missing_enr=sum(1 for r in sel if not isinstance(r.get('enrollment'),(int,float)) or r['enrollment']<0))
    for r in sel: rows.append(dict(year=y, ncessch=r['ncessch'], school_name=r['school_name'], leaid=r['leaid'], lea_name=r['lea_name'], county_code=r.get('county_code'), city=r['city_location'], enrollment=r['enrollment'], status=r.get('school_status')))
with open('my_schools_by_year.csv','w',newline='') as f:
    w=csv.DictWriter(f, fieldnames=list(byyear[1986])); w.writeheader(); [w.writerow(v) for v in byyear.values()]
with open('my_schools_list.csv','w',newline='') as f:
    w=csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
for v in byyear.values(): print(v)
