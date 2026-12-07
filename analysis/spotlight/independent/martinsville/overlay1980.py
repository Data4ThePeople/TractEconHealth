import geopandas as gpd, pandas as pd
R='/Users/ericpachman/PycharmProjects/TractEconHealth/data/raw/'
TR=['51690000100','51690000200','51690000300','51690000400','51089010100','51089010800','51089011000','51089011200']
t20=gpd.read_file(R+'tiger/cb_2020_us_tract_500k.shp'); t20=t20[t20.GEOID.isin(TR)].to_crs(5070)
print('2020 tracts found', len(t20))
nb=t20.union_all() if hasattr(t20,'union_all') else t20.unary_union
t80=gpd.read_file(R+'nhgis/extract/nhgis0010_shape/US_tract_1980_conflated.shp').to_crs(5070)
t80=t80[t80.GISJOIN.str[:8].isin(['G5100890','G5106900'])]
t80['share']=t80.geometry.intersection(nb).area/t80.geometry.area
print(t80[['GISJOIN','share']].sort_values('share',ascending=False).head(12).to_string())
keep=t80[t80.share>=0.5]; ku=keep.unary_union
print('fit', ku.intersection(nb).area/ku.union(nb).area)
d=pd.read_csv(R+'nhgis/extract/nhgis0010_csv/nhgis0010_ts_nominal_tract.csv',dtype=str,encoding='latin1',usecols=['GJOIN1980','AV0AA1980'])
print('1980 pop', d[d.GJOIN1980.isin(keep.GISJOIN)].AV0AA1980.astype(float).sum())
