import geopandas as gpd
TR=['51690000100','51690000200','51690000300','51690000400','51089010100','51089010800','51089011000','51089011200']
t=gpd.read_file('/Users/ericpachman/PycharmProjects/TractEconHealth/data/raw/tiger/cb_2020_us_tract_500k.shp')
t=t[t.GEOID.str[:5].isin(['51089','51690'])].to_crs(5070)
u=t[t.GEOID.isin(TR)].unary_union
city=t[t.GEOID.str[:5]=='51690']; print('city tracts', sorted(city.GEOID))
print('city land share in 8 tracts (ALAND)', city[city.GEOID.isin(TR)].ALAND.astype(float).sum()/city.ALAND.astype(float).sum())
p=gpd.read_file('zip://raw/place/p.zip').to_crs(5070)
for n in ['Collinsville','Fieldale','Bassett','Stanleytown','Martinsville']:
    for _,r in p[p.NAME==n].iterrows(): print(n, r.GEOID, round(r.geometry.intersection(u).area/r.geometry.area,3))
