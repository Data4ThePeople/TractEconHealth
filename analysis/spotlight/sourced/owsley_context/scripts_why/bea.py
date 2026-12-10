import csv, io, zipfile
z=zipfile.ZipFile('/Users/ericpachman/PycharmProjects/TractEconHealth/data/raw/bea/CAINC35.zip')
rows=list(csv.reader(io.TextIOWrapper(z.open('CAINC35_KY_1969_2022.csv'),encoding='latin-1')))
h=rows[0]; yrs=[str(y) for y in (1969,1973,1974,1975,1980,1985,1990,1999,2000,2004,2010,2013,2014,2019,2020,2021,2022)]
for r in rows[1:]:
    if len(r)<9: continue
    if r[0].strip().strip('"') in('21189',) and r[4] in('1000','2110','2210','2220','2310','2330','2400','2500','2700','2340'):
        print(r[4], r[6].strip()[:40].ljust(40), ' '.join(f"{y}:{r[h.index(y)]}" for y in yrs))
