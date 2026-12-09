import pandas as pd, glob, sys
R=sys.argv[1]
def load(y,a):
    if y==2007:
        f=glob.glob(f"{R}/raw/qcew/2007x/2007.annual {a}*.csv")[0]
    else: f=f"{R}/raw/qcew/{y}_{a}.csv"
    d=pd.read_csv(f,dtype=str)
    d=d[(d.own_code=='5')|((d.own_code=='0')&(d.industry_code=='10'))]
    est='annual_avg_estabs' if 'annual_avg_estabs' in d else 'annual_avg_estabs_count'
    return d[['own_code','industry_code','disclosure_code',est,'annual_avg_emplvl','total_annual_wages','avg_annual_pay']].rename(columns={est:'estabs'})
for y in (2007,2025):
  for a in ('51690','51089','51000','US000'):
    d=load(y,a)
    print(y,a); print(d[d.industry_code.isin(['10','31-33','62412','6241','624'])].to_string(index=False))
