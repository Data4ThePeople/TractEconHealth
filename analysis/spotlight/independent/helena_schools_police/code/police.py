import json, csv
D={o:json.load(open(f'raw/fbi_cached_copy/{o}.json')) for o in ('AR0540100','AR0540200','AR0540300')}
def g(o,k,y):
    v=D[o]['actuals'][k][str(y)]; return v
def pop(o,y): return D[o]['populations']['Participated Population'][str(y)]
rows=[]
for y in range(1985,2025):
    r={'year':y}
    for o in D:
        mo,fo,mc,fc=[g(o,k,y) for k in ('Male Officers','Female Officers','Male Civilians','Female Civilians')]
        r[o+'_officers']=None if mo is None else mo+(fo or 0)
        r[o+'_civ']=None if mc is None else mc+(fc or 0)
        r[o+'_pop']=pop(o,y)
        rt=D[o]['rates']['Law Enforcement Employees per 1,000 People'][str(y)]
        # internal consistency: rate = (officers+civ)/pop*1000
        if rt is not None and r[o+'_pop']:
            r[o+'_ratecheck']=round((r[o+'_officers']+r[o+'_civ'])/r[o+'_pop']*1000,2)-rt
    a,b=r['AR0540100_officers'],r['AR0540200_officers']
    r['combined_officers']=(a or 0)+(b or 0) if (a is not None or b is not None) else None
    pa,pb=r['AR0540100_pop'] or 0, r['AR0540200_pop'] or 0
    if y<2006: P=pa+pb
    elif y==2006: P=pb
    else: P=pa
    r['combined_pop']=P
    r['per1000']=round(r['combined_officers']/P*1000,2) if P and r['combined_officers'] is not None else None
    rows.append(r)
with open('my_police_by_year.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0].keys())+['AR0540300_ratecheck','AR0540100_ratecheck','AR0540200_ratecheck'],extrasaction='ignore'); w.writeheader(); w.writerows(rows)
for r in rows: print(r['year'], r['AR0540100_officers'], r['AR0540200_officers'], r['combined_officers'], r['AR0540100_pop'], r['AR0540200_pop'], r['combined_pop'], r['per1000'], 'ELAINE?', r['AR0540300_officers'], r['AR0540300_pop'], 'chk', r.get('AR0540100_ratecheck'), r.get('AR0540200_ratecheck'))
