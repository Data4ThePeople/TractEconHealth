import csv, io, zipfile
def load(zipn, pat):
    z=zipfile.ZipFile(zipn); n=[x for x in z.namelist() if pat in x][0]
    rows=list(csv.reader(io.TextIOWrapper(z.open(n),encoding='latin-1'))); h=rows[0]; d={}
    for r in rows[1:]:
        if len(r)>8: d[(r[0].strip().strip('" '),r[4])]=r
    return h,d
h,d=load('/Users/ericpachman/PycharmProjects/TractEconHealth/data/raw/bea/CAINC35.zip','_KY_')
h3,d3=load('/Users/ericpachman/PycharmProjects/TractEconHealth/data/raw/bea/CAINC30.zip','_KY_')
for y in ('1969','1980','1990','2000','2019','2020','2022'):
    out=[]
    for f in ('21189','21000'):
        pop=float(d3[(f,'100')][h3.index(y)]); pi=float(d3[(f,'10')][h3.index(y)])
        t=float(d[(f,'1000')][h.index(y)])
        vals={lc:float(d[(f,lc)][h.index(y)]) if d[(f,lc)][h.index(y)] not in('(NA)',) else 0 for lc in ('2110','2210','2220','2310','2330','2400','2500','2700')}
        out.append(f"{f} pop{pop:.0f} PI/cap {pi/pop*1000:.0f} nonTransfer/cap {(pi-t)/pop*1000:.0f} T/cap {t/pop*1000:.0f} SS/cap {vals['2110']/pop*1000:.0f} SSI/cap {vals['2310']/pop*1000:.0f} Mcaid/cap {vals['2220']/pop*1000:.0f} VA/cap {vals['2500']/pop*1000:.0f}")
    print(y, ' | '.join(out))
# 2019->2020 change
for lc in ('1000','2220','2210','2700','2400','2330','2110','2310'):
    a=float(d[('21189',lc)][h.index('2019')]); b=float(d[('21189',lc)][h.index('2020')]); print(lc, d[('21189',lc)][6].strip()[:35], a, b, b-a)
