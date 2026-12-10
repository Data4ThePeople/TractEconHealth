import csv, io, zipfile
z=zipfile.ZipFile('/Users/ericpachman/PycharmProjects/TractEconHealth/data/raw/bea/CAINC30.zip'); n=[x for x in z.namelist() if '_KY_' in x][0]
rows=list(csv.reader(io.TextIOWrapper(z.open(n),encoding='latin-1'))); h=rows[0]
for r in rows[1:]:
    if len(r)>8 and r[0].strip().strip('" ')=='21189':
        print(r[4], r[6].strip()[:60].ljust(60), ' '.join(f"{y}:{r[h.index(str(y))]}" for y in (1969,1990,2013,2014,2022,2025) if str(y) in h))
