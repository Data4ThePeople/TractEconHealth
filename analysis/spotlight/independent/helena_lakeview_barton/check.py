import json,sys
D=sys.argv[1]
for y in [2003,2004,2005,2006,2007,2022,2023]:
    r=json.load(open(f"{D}/raw/dir_{y}.json"))
    res=r['results']
    print(y,len(res),r.get('next'))
    for s in res:
        n=(s.get('school_name') or '').upper(); l=(s.get('lea_name') or '').upper()
        if 'LAKE VIEW' in n or 'C.V. WHITE' in n or 'C. V. WHITE' in n or 'WHITE HIGH' in n or 'LAKE VIEW' in l or 'BARTON' in l:
            print('  ',s.get('ncessch'),s.get('school_name'),'|',s.get('lea_name'),s.get('leaid'),'|enr',s.get('enrollment'),'|status',s.get('school_status'),'|',s.get('city_location'),s.get('street_location'),s.get('latitude'),s.get('longitude'))
