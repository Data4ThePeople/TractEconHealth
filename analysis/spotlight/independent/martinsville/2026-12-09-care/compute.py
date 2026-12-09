import sys, json, glob, pandas as pd
R=sys.argv[1]
out={}
# ---- QCEW
def q(y,a):
    f=glob.glob(f"{R}/raw/qcew/2007x/2007.annual {a}*.csv")[0] if y==2007 else f"{R}/raw/qcew/{y}_{a}.csv"
    d=pd.read_csv(f,dtype=str); d=d[d.own_code=='5']
    est=[c for c in d.columns if c.startswith('annual_avg_estabs')][0]
    d=d.set_index('industry_code')
    return d, est
def get(y,areas,ind):
    e=j=w=0
    for a in areas:
        d,est=q(y,a); r=d.loc[ind]
        assert pd.isna(r.disclosure_code), (y,a,ind,'suppressed')
        e+=int(r[est]); j+=int(r.annual_avg_emplvl); w+=int(r.total_annual_wages)
    return e,j,w
MH=['51690','51089']
for y in (2007,2025):
    e,j,w=get(y,MH,'62412'); out[f'62412_{y}_jobs']=j; out[f'62412_{y}_estabs']=e; out[f'62412_{y}_pay']=round(w/j)
    out[f'62412_{y}_jobs_per_estab']=round(j/e,2)
_,pj,_=get(2025,MH,'10'); out['share_MH']=1215/pj if False else out['62412_2025_jobs']/pj; out['priv_MH']=pj
for a,n in (('51000','VA'),('US000','US')):
    _,j1,_=get(2025,[a],'62412'); _,j0,_=get(2025,[a],'10'); out[f'share_{n}']=j1/j0
e,j,w=get(2025,MH,'31-33'); out['mfg_pay_2025']=round(w/j); out['mfg_jobs_2025']=j
out['ratio_62412_to_mfg_pay']=out['62412_2025_pay']/out['mfg_pay_2025']
for a in MH:
    for y in (2007,2025):
        e,j,w=get(y,[a],'62412'); out[f'62412_{y}_{a}']=(e,j)
# ---- OEWS
o={s['seriesID']:float(s['data'][0]['value']) for s in json.load(open(f"{R}/raw/oews/oews_2025.json"))['Results']['series'] if s['data']}
out['aides_region']=o['OEUM510000100000031112001']
out['per1000_region_published']=o['OEUM510000100000031112016']
out['per1000_region_computed']=o['OEUM510000100000031112001']/o['OEUM510000100000000000001']*1000
out['per1000_VA']=o['OEUS510000000000031112016']
out['per1000_US_computed']=o['OEUN000000000000031112001']/o['OEUN000000000000000000001']*1000
out['med_aide_region']=o['OEUM510000100000031112013']; out['med_prod_region']=o['OEUM510000100000051000013']
out['gap']=out['med_prod_region']-out['med_aide_region']; out['pct_less']=out['gap']/out['med_prod_region']
out['med_aide_VA']=o['OEUS510000000000031112013']; out['med_aide_US']=o['OEUN000000000000031112013']
# ---- Census v2025
c=pd.read_csv(f"{R}/raw/census/co-est2025-alldata.csv",dtype=str,encoding='latin-1')
c=c[(c.STATE=='51')&(c.SUMLEV=='050')]
c['fips']=c.STATE+c.COUNTY; c['pop']=c.POPESTIMATE2025.astype(int)
members=['Bland County','Buchanan County','Carroll County','Dickenson County','Galax city','Grayson County','Henry County','Lee County','Martinsville city','Norton city','Patrick County','Russell County','Smyth County','Tazewell County','Wise County','Wythe County']
m=c[c.CTYNAME.isin(members)]; assert len(m)==16, m.CTYNAME.tolist()
out['region_pop']=int(m['pop'].sum()); out['MH_pop']=int(c[c.fips.isin(MH)]['pop'].sum()); out['MH_share_region']=out['MH_pop']/out['region_pop']
# 65+
a=pd.read_csv(f"{R}/raw/census/cc-est2025-agesex-51.csv",dtype=str,encoding='latin-1')
yr=a.YEAR.astype(int).max(); out['agesex_year_code']=yr
a=a[a.YEAR.astype(int)==yr]; a['fips']=a.STATE+a.COUNTY
a['p65']=a.AGE65PLUS_TOT.astype(int)
out['MH_65']=int(a[a.fips.isin(MH)].p65.sum()); out['VA_65']=int(a.p65.sum())
# ---- CMS
n=pd.read_csv(f"{R}/raw/cms/NH_ProviderInfo_Nov2026.csv",dtype=str); n=n[n.State=='VA']
n['beds']=pd.to_numeric(n['Number of Certified Beds']); n['res']=pd.to_numeric(n['Average Number of Residents per Day'])
mh=n[n['County/Parish'].isin(['Henry','Martinsville City'])]
out['nh_count']=len(mh); out['nh_beds']=int(mh.beds.sum()); out['nh_res']=float(mh.res.sum())
out['nh_occ']=mh.res.sum()/mh.beds.sum()
out['beds_per1000_65_MH']=mh.beds.sum()/out['MH_65']*1000
out['VA_nh']=len(n); out['VA_beds']=int(n.beds.sum()); out['VA_beds_per1000_65']=n.beds.sum()/out['VA_65']*1000
out['VA_res_missing']=int(n.res.isna().sum())
nn=n.dropna(subset=['res']); out['VA_occ_nonmissing']=nn.res.sum()/nn.beds.sum(); out['VA_occ_all']=n.res.sum()/n.beds.sum()
for k,v in out.items(): print(f"{k}: {v}")
pd.Series({k:str(v) for k,v in out.items()}).to_csv(f"{R}/results.csv",header=['value'])
