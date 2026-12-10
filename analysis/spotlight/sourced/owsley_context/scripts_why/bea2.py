import csv, io, zipfile
z=zipfile.ZipFile('/Users/ericpachman/PycharmProjects/TractEconHealth/data/raw/bea/CAINC30.zip')
name=[n for n in z.namelist() if '_KY_' in n][0]; print(name)
rows=list(csv.reader(io.TextIOWrapper(z.open(name),encoding='latin-1')))
h=rows[0]; d={}
for r in rows[1:]:
    if len(r)<9: continue
    f=r[0].strip().strip('" '); 
    if f in('21189','21000'): d[(f,r[4])]=(r[6].strip(),r)
for lc in ('10','20','30','50','100','110','240','250'):
    for f in ('21189','21000'):
        if (f,lc) in d:
            desc,r=d[(f,lc)]; print(f,lc,desc[:45].ljust(45),' '.join(f"{y}:{r[h.index(str(y))]}" for y in (1969,1974,1980,1990,2013,2014,2019,2020,2022) if str(y) in h))
