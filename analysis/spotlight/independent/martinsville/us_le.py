import pandas as pd
ul = pd.read_csv('raw/usaleep_US_A.CSV', dtype={'Tract ID':str}); ul['geoid']=ul['Tract ID'].str.zfill(11)
g = pd.read_csv('/Users/ericpachman/PycharmProjects/TractEconHealth/data/raw/nhgis/extract/nhgis0010_csv/nhgis0010_ts_geog2010_tract.csv', dtype=str, encoding='latin1', usecols=['STATEA','COUNTYA','TRACTA','CL8AA2010'])
g['geoid']=g.STATEA+g.COUNTYA+g.TRACTA; g['p']=g.CL8AA2010.astype(float)
m = ul.merge(g[['geoid','p']], on='geoid', how='left')
print('matched', m.p.notna().sum(), 'of', len(m))
print('pop-weighted', (m['e(0)']*m.p).sum()/m.p.sum(), 'unweighted', m['e(0)'].mean())
