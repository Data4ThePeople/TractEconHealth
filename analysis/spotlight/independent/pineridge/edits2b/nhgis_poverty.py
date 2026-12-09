# 1990 and 2000 poverty from local NHGIS C20 nominal tract extract, crosswalked to 2010 tracts (wt_pop)
import pandas as pd, sys
B='data/raw/nhgis/'
T10=['46113940500','46113940800','46113940900','46071941200','46007941200']
d=pd.read_csv(B+'extract_c20/nhgis0011_csv/nhgis0011_ts_nominal_tract.csv',dtype=str,encoding='latin-1')
d=d[d.STATEFP=='46']
cols=[f'C20A{c}' for c in 'ABCDEFGHI']
for yr,xf,gj,key in [(1990,'nhgis_tr1990_tr2010.csv','GJOIN1990','tr1990gj'),(2000,'nhgis_tr2000_tr2010.csv','GJOIN2000','tr2000gj')]:
    x=pd.read_csv(B+xf,dtype=str); x=x[x.tr2010ge.isin(T10)]; x['w']=x.wt_pop.astype(float)
    sub=d[d[gj].notna()].copy()
    for c in cols: sub[c]=pd.to_numeric(sub[c+str(yr)],errors='coerce').fillna(0)
    m=x.merge(sub,left_on=key,right_on=gj)
    print(yr,'source tracts/weights:',sorted(zip(m[key],m.COUNTYFP,m.w.round(3))))
    tot=sum((m[c]*m.w).sum() for c in cols); b100=sum((m[c]*m.w).sum() for c in cols[:3]); b200=tot-(m['C20AI']*m.w).sum()
    print(yr,'univ %.0f below100 %.2f%% below200 %.2f%%'%(tot,100*b100/tot,100*b200/tot))
n=pd.read_csv(B+'extract_c20/nhgis0011_csv/nhgis0011_ts_nominal_nation.csv')
for yr in (1990,2000):
    tot=sum(n[f'{c}{yr}'].iloc[0] for c in cols); print(yr,'US below200 %.2f%%'%(100*(tot-n[f'C20AI{yr}'].iloc[0])/tot))
