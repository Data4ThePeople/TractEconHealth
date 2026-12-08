import pandas as pd
from pathlib import Path
D = Path(__file__).resolve().parent / 'raw'
for f, yrs in [('co-est2009-alldata.csv', range(2000, 2010)), ('co-est2020-alldata.csv', range(2010, 2021))]:
    t = pd.read_csv(D/f, encoding='latin-1', dtype={'STATE':str,'COUNTY':str})
    r = t[(t.STATE=='05') & (t.COUNTY=='107')].iloc[0]
    print(f, r.CTYNAME)
    out = {}
    for k in ['BIRTHS','DEATHS','NATURALINC','DOMESTICMIG','INTERNATIONALMIG','NETMIG','RESIDUAL']:
        cols = [f'{k}{y}' for y in yrs if f'{k}{y}' in t.columns]
        out[k] = int(sum(r[c] for c in cols)); out[k+'_cols'] = f'{cols[0]}..{cols[-1]} ({len(cols)})'
    for k in out: print(' ', k, out[k])
    print('  births-deaths', out['BIRTHS']-out['DEATHS'])
    popcols = [c for c in t.columns if c.startswith(('CENSUS','ESTIMATESBASE','POPESTIMATE'))]
    print('  ', {c: int(r[c]) for c in popcols})
