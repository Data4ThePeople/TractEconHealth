import csv, io, zipfile
def load(zipn):
    z=zipfile.ZipFile(zipn); n=[x for x in z.namelist() if '_KY_' in x][0]
    rows=list(csv.reader(io.TextIOWrapper(z.open(n),encoding='latin-1'))); h=rows[0]; d={}
    for r in rows[1:]:
        if len(r)>8 and r[0].strip().strip('" ')=='21189': d[r[4]]=r
    return h,d
h,d=load('/Users/ericpachman/PycharmProjects/TractEconHealth/data/raw/bea/CAINC35.zip')
h3,d3=load('/Users/ericpachman/PycharmProjects/TractEconHealth/data/raw/bea/CAINC30.zip')
for y in range(2010,2023):
    y=str(y); m=float(d['2220'][h.index(y)]); res=float(d3['45'][h3.index(y)]); pow_=float(d3['180'][h3.index(y)])
    print(y, 'Medicaid',m,'net earnings by residence',res,'earnings by place of work',pow_, 'Mcaid>res' if m>res else '')
