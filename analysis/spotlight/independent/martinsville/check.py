"""Independent recompute of numbers in posts/spotlight-martinsville-henry/POST.md.
Inputs: raw/ (fresh downloads by fetch_bls.py, fetch_census.py, fetch_places.py, curl of BEA/popest/NBER/CHR/USALEEP)
plus NHGIS extracts from the main checkout's data/raw/nhgis (1990/2000 tract data, crosswalks)."""
import json, csv, io, zipfile, math
from pathlib import Path
import pandas as pd
H = Path(__file__).parent; RAW = H/'raw'
NH = Path('/Users/ericpachman/PycharmProjects/TractEconHealth/data/raw/nhgis')
TR = ['51690000100','51690000200','51690000300','51690000400','51089010100','51089010800','51089011000','51089011200']
results = []
def rec(section, item, post, mine, shown=None, note=''):
    """post: value as shown in post (string or number). shown: my value formatted the way the post shows it."""
    if shown is None: shown = mine
    ok = str(post) == str(shown)
    results.append(dict(section=section, item=item, post=post, mine_raw=mine, mine_shown=shown, result='PASS' if ok else 'FAIL', note=note))
pct0 = lambda x: f"{round(x*100+1e-9):.0f}%"
pct1 = lambda x: f"{x*100:.1f}%"
def rnd(x, n=0): # half-up rounding
    q = 10**n; return math.floor(x*q+0.5)/q

# ---------------- ACS ----------------
def acs(path):
    d = json.loads((RAW/path).read_text()); out = {}
    for name, rows in d.items():
        for r in rows:
            if name.startswith('tracts'): key = r['state']+r['county']+r['tract']
            elif name == 'counties': key = r['state']+r['county']
            elif name == 'state': key = 'VA'
            else: key = 'US'
            out.setdefault(key, {}).update(r)
    return out
A = acs('acs2024.json'); A12 = acs('acs2012.json')
def s(D, keys, var, moe=False):
    tot = 0.0; m2 = 0.0
    for k in keys:
        v = float(D[k][var+'E']); tot += v
        if moe: m2 += float(D[k][var+'M'])**2
    return (tot, math.sqrt(m2)) if moe else tot
def ratio(D, keys, num, den):
    n = sum(s(D, keys, v) for v in num); d = sum(s(D, keys, v) for v in den); return n/d
for k in TR: assert k in A, k
# median household income interpolated
edges = [0,10000,15000,20000,25000,30000,35000,40000,45000,50000,60000,75000,100000,125000,150000,200000,None]
bins = [s(A, TR, f'B19001_{i:03d}') for i in range(2,18)]
tot = s(A, TR, 'B19001_001'); half = tot/2; cum = 0
for i,b in enumerate(bins):
    if cum + b >= half:
        med = edges[i] + (half-cum)/b*(edges[i+1]-edges[i]); break
    cum += b
usmed = float(A['US']['B19013_001E'])
rec('key table','median HH income tracts','$43,100', med, f"${rnd(med,-2):,.0f}")
rec('key table','median HH income US','$80,700', usmed, f"${rnd(usmed,-2):,.0f}")
rec('intro','tract median as % of US','53%', med/usmed, pct0(med/usmed))
rec('intro','population 2020-2024 (about)','23,800', s(A,TR,'B01003_001'), f"{rnd(s(A,TR,'B01003_001'),-2):,.0f}")
rec('pop chart','tract population 2020-2024','23,837', s(A,TR,'B01003_001'), f"{s(A,TR,'B01003_001'):,.0f}")
for lab, num, den, pv, uv in [('poverty',['B17001_002'],['B17001_001'],'24%','12%'),
                              ('unemployment',['B23025_005'],['B23025_003'],'4%','5%'),
                              ('SNAP households',['B22003_002'],['B22003_001'],'24%','12%'),
                              ('vacant homes',['B25002_003'],['B25002_001'],'19%','10%')]:
    t = ratio(A, TR, num, den); u = ratio(A, ['US'], num, den)
    rec('key table', lab+' tracts', pv, t, pct0(t)); rec('key table', lab+' US', uv, u, pct0(u))
# unemployment MOE
(un, unm) = s(A, TR, 'B23025_005', True); (lf, lfm) = s(A, TR, 'B23025_003', True); p = un/lf
pm = math.sqrt(max(unm**2 - p**2*lfm**2, 0))/lf
rec('method','tract unemployment 2020-2024','3.6%', p, pct1(p))
rec('method','tract unemployment MOE (pts)','1.8', pm*100, f"{pm*100:.1f}")
# ACS employment status change 2008-2012 -> 2020-2024
u12 = ratio(A12, TR, ['B23025_005'], ['B23025_003'])
rec('labor','ACS unemployment 2008-2012','15%', u12, pct0(u12))
p16_12, p16_24 = s(A12,TR,'B23025_001'), s(A,TR,'B23025_001')
lf12, lf24 = s(A12,TR,'B23025_002'), s(A,TR,'B23025_002')
e12, e24 = s(A12,TR,'B23025_004'), s(A,TR,'B23025_004')
rec('labor','16+ change 2012->2024','-13%', p16_24/p16_12-1, '-'+pct0(1-p16_24/p16_12))
rec('labor','labor force change 2012->2024','-15%', lf24/lf12-1, '-'+pct0(1-lf24/lf12))
_, em12 = s(A12,TR,'B23025_004',True); _, em24 = s(A,TR,'B23025_004',True); dm = math.hypot(em12, em24)
rec('labor','employed change 2012->2024 ("about the same")','about the same', e24/e12-1, 'about the same' if abs(e24-e12) < dm else f"{(e24/e12-1)*100:.1f}%", note=f'employed {e12:.0f} -> {e24:.0f} ({(e24/e12-1)*100:.1f}%); change {e24-e12:.0f} within MOE of difference +/-{dm:.0f}')
rec('labor','LFPR tracts','51%', lf24/p16_24, pct0(lf24/p16_24))
rec('labor','EPOP tracts (civilian employed / 16+)','49%', e24/p16_24, pct0(e24/p16_24))
rec('labor','LFPR US','63%', ratio(A,['US'],['B23025_002'],['B23025_001']), pct0(ratio(A,['US'],['B23025_002'],['B23025_001'])))
rec('labor','EPOP US','60%', ratio(A,['US'],['B23025_004'],['B23025_001']), pct0(ratio(A,['US'],['B23025_004'],['B23025_001'])))
# income supports
for lab, v, pv, uv in [('earnings','B19051',  '64%','77%'),('Social Security','B19055','39%','31%'),('SSI','B19056','9%','5%'),('SNAP','B22003','24%','12%')]:
    t = ratio(A,TR,[v+'_002'],[v+'_001']); u = ratio(A,['US'],[v+'_002'],[v+'_001'])
    rec('supports', lab+' tracts', pv, t, pct0(t)); rec('supports', lab+' US', uv, u, pct0(u))
# Medicaid 19-64
def med1964(keys): return ratio(A, keys, ['C27007_007','C27007_017'], ['C27007_006','C27007_016'])
for lab, keys, pv in [('tracts',TR,'34%'),('Martinsville city',['51690'],'31%'),('Henry County',['51089'],'27%'),('Virginia',['VA'],'12%'),('US',['US'],'16%')]:
    v = med1964(keys); rec('medicaid chart', lab, pv, v, pct0(v))
n1,n1m = s(A,TR,'C27007_007',True); n2,n2m = s(A,TR,'C27007_017',True); d1,d1m=s(A,TR,'C27007_006',True); d2,d2m=s(A,TR,'C27007_016',True)
N=n1+n2; D=d1+d2; NM=math.hypot(n1m,n2m); DM=math.hypot(d1m,d2m); pp=N/D
mm = math.sqrt(NM**2-pp**2*DM**2)/D if NM**2-pp**2*DM**2>0 else math.sqrt(NM**2+pp**2*DM**2)/D
rec('medicaid chart','tracts MOE (about, pts)','4', mm*100, f"{rnd(mm*100):.0f}")
emp = ratio(A,TR,['B27010_020','B27010_036'],['B27010_018','B27010_034']); empu = ratio(A,['US'],['B27010_020','B27010_036'],['B27010_018','B27010_034'])
uni = ratio(A,TR,['B27010_033','B27010_050'],['B27010_018','B27010_034'])
rec('care','employer-only 19-64 tracts','38%', emp, pct0(emp)); rec('care','employer-only 19-64 US','57%', empu, pct0(empu))
rec('care','uninsured 19-64 tracts','13%', uni, pct0(uni))
# below 200% (ACS)
b12 = ratio(A12,TR,[f'C17002_{i:03d}' for i in range(2,8)],['C17002_001']); b24 = ratio(A,TR,[f'C17002_{i:03d}' for i in range(2,8)],['C17002_001'])
bus = ratio(A,['US'],[f'C17002_{i:03d}' for i in range(2,8)],['C17002_001'])
rec('below200','tracts 2008-2012','55%', b12, pct0(b12)); rec('below200','tracts 2020-2024','56%', b24, pct0(b24)); rec('below200','US 2020-2024','28%', bus, pct0(bus))
v12 = ratio(A12,TR,['B25002_003'],['B25002_001'])
# decennial vacancy
d10 = json.loads((RAW/'dec2010.json').read_text()); d20 = json.loads((RAW/'dec2020.json').read_text())
def dsum(d, var):
    t = 0
    for nm in ('tracts_city','tracts_henry'):
        for r in d[nm]:
            if r['state']+r['county']+r['tract'] in TR: t += float(r[var])
    return t
vac10 = dsum(d10,'H003003')/dsum(d10,'H003001'); vac20 = dsum(d20,'H1_003N')/dsum(d20,'H1_001N')
rec('vacancy','2010 census','15%', vac10, pct0(vac10), note=f'ACS 2008-2012 would be {v12*100:.1f}%')
rec('vacancy','2020 census (caption)','16%', vac20, pct0(vac20))
rec('pop chart','tract population 2010 census','26,358', dsum(d10,'P001001'), f"{dsum(d10,'P001001'):,.0f}")

# ---------------- NHGIS 1990/2000 ----------------
g = pd.read_csv(NH/'extract/nhgis0010_csv/nhgis0010_ts_geog2010_tract.csv', dtype=str, encoding='latin1')
g['geoid'] = g.STATEA+g.COUNTYA+g.TRACTA; g = g[g.geoid.isin(TR)]
for y, pv in [(1990,'29,949'),(2000,'29,543')]:
    v = g[f'CL8AA{y}'].astype(float).sum(); rec('pop chart', f'tract population {y}', pv, v, f"{rnd(v):,.0f}")
for y, pv in [(1990,'7%'),(2000,'9%')]:
    occ = g[f'CM9AA{y}'].astype(float).sum(); vac = g[f'CM9AB{y}'].astype(float).sum()
    rec('vacancy', f'{y} census', pv, vac/(occ+vac), pct0(vac/(occ+vac)))
p80 = 32700.0  # from overlay1980.py: 1980 tracts with >=50% area inside the 8-tract outline, fit 0.995
rec('pop chart','tract population 1980 (overlay, see overlay1980.py)','32,700', p80, f"{p80:,.0f}")
rec('pop chart','title: 27% fewer than 1980','27%', 1-s(A,TR,'B01003_001')/p80, pct0(1-s(A,TR,'B01003_001')/p80))
c20 = pd.read_csv(NH/'extract_c20/nhgis0011_csv/nhgis0011_ts_nominal_tract.csv', dtype=str, encoding='latin1')
c20n = pd.read_csv(NH/'extract_c20/nhgis0011_csv/nhgis0011_ts_nominal_nation.csv', dtype=str, encoding='latin1')
cols = lambda y: [f'C20A{c}{y}' for c in 'ABCDEFGH']
for y, gj, xw in [(1990,'GJOIN1990','nhgis_tr1990_tr2010.csv'),(2000,'GJOIN2000','nhgis_tr2000_tr2010.csv')]:
    x = pd.read_csv(NH/xw, dtype=str); x = x[x.tr2010ge.isin(TR)]; x['w'] = x.wt_pop.astype(float)
    src = f'tr{y}gj'
    c = c20[[gj]+cols(y)+[f'C20AI{y}']].dropna(subset=[gj]).copy()
    m = x.merge(c, left_on=src, right_on=gj, how='left')
    below = sum((m[cc].astype(float)*m.w).sum() for cc in cols(y)); allp = below + (m[f'C20AI{y}'].astype(float)*m.w).sum()
    pv = {1990:'40%',2000:'44%'}[y]
    rec('below200', f'tracts {y} (C20 via crosswalk)', pv, below/allp, pct0(below/allp), note=f'unmatched src rows {m[gj].isna().sum()}')
nb = sum(float(c20n[cc].iloc[0]) for cc in cols(1990)); na = nb + float(c20n['C20AI1990'].iloc[0])
rec('below200','US 1990','31%', nb/na, pct0(nb/na))

# ---------------- County census counts ----------------
cc = list(csv.DictReader((RAW/'cencounts.csv').open()))
cd = {r['fips']: r for r in cc}
def cnt(y):
    t = 0
    for f in ('51089','51690'):
        v = cd[f][f'pop{y}']; t += float(v) if v not in ('.','') else 0
    return t
d00 = json.loads((RAW/'dec2000.json').read_text())
c2000 = sum(float(r['P001001']) for r in d00)
c2020 = sum(float(r['P1_001N']) for r in d20['counties'])
c2010 = sum(float(r['P001001']) for r in d10['counties'])
series = {y: cnt(y) for y in range(1900,1991,10)}; series[2000]=c2000; series[2010]=c2010; series[2020]=c2020
peak = max(series, key=series.get)
for y, pv in [(1900,'19,265'),(1950,'48,470'),(1980,'75,803'),(2000,'73,346'),(2020,'64,433')]:
    rec('county pop', str(y), pv, series[y], f"{series[y]:,.0f}")
rec('county pop','peak year','1980', peak, str(peak))
rec('county pop','2020 below peak','15%', 1-c2020/series[peak], pct0(1-c2020/series[peak]))

# ---------------- BEA ----------------
def bea(zipname, prefix):
    z = zipfile.ZipFile(RAW/zipname)
    nm = [n for n in z.namelist() if n.startswith(prefix)][0]
    txt = z.read(nm).decode('latin1')
    rows = list(csv.DictReader(io.StringIO(txt)))
    return rows
def beaval(rows, fips, line):
    for r in rows:
        if r['GeoFIPS'].strip().strip('"').strip() == fips and r['LineCode'].strip() == str(line): return r
    raise KeyError((fips, line))
num = lambda v: float(v) if v.strip() not in ('(D)','(NA)','(L)','(T)','') else float('nan')
S = bea('CAEMP25S.zip','CAEMP25S_VA'); N = bea('CAEMP25N.zip','CAEMP25N_VA')
sm, st = beaval(S,'51929',400), beaval(S,'51929',10); nm_, nt = beaval(N,'51929',500), beaval(N,'51929',10)
mfgS = {y: num(sm[str(y)]) for y in range(1969,2001)}
pk = max(mfgS, key=mfgS.get)
rec('jobs','mfg peak year (SIC)','1987', pk, str(pk)); rec('jobs','mfg 1987','28,994', mfgS[1987], f"{mfgS[1987]:,.0f}")
rec('jobs','mfg 1969','23,136', mfgS[1969], f"{mfgS[1969]:,.0f}"); rec('jobs','mfg 1990','24,880', mfgS[1990], f"{mfgS[1990]:,.0f}")
rec('jobs','mfg 2000','15,438', mfgS[2000], f"{mfgS[2000]:,.0f}")
m22 = num(nm_['2022']); rec('jobs','mfg 2022','5,395', m22, f"{m22:,.0f}")
rec('jobs','mfg drop 1987-2022','81%', 1-m22/mfgS[1987], pct0(1-m22/mfgS[1987]))
t90 = num(st['1990']); t22 = num(nt['2022']); t69 = num(st['1969'])
rec('jobs','all jobs 1990','49,408', t90, f"{t90:,.0f}"); rec('jobs','all jobs 2022','33,334', t22, f"{t22:,.0f}")
rec('jobs','all jobs drop','33%', 1-t22/t90, pct0(1-t22/t90))
rec('jobs','other jobs 1969','16,170', t69-mfgS[1969], f"{t69-mfgS[1969]:,.0f}"); rec('jobs','other jobs 2022','27,939', t22-m22, f"{t22-m22:,.0f}")
mfgN = {y: num(nm_[str(y)]) for y in range(2001,2023)}
results.append(dict(section='jobs',item='info: mfg NAICS max year 2001-2022',post='',mine_raw=max(mfgN,key=mfgN.get),mine_shown='',result='INFO',note=''))
I = bea('CAINC4.zip','CAINC4__ALL')
def inc(f, line, y): return num(beaval(I,f,line)[str(y)])
for y, wv, tv in [(1969,'87.0%','5.7%'),(1990,'64.9%','14.2%'),(2010,'40.4%','33.4%'),(2025,'37.5%','40.0%')]:
    pi = inc('51929',10,y); w = inc('51929',50,y)/pi; t = inc('51929',47,y)/pi
    rec('income', f'wage share {y}', wv, w, pct1(w)); rec('income', f'transfer share {y}', tv, t, pct1(t))
cross = [y for y in range(1969,2026) if inc('51929',47,y) > inc('51929',50,y)]
rec('income','first year transfers > wages','2020', min(cross), str(min(cross)), note=f'years transfers>wages: {cross}')
rec('income','2024 wages slightly higher than transfers','yes', inc('51929',50,2024)-inc('51929',47,2024), 'yes' if inc('51929',50,2024)>inc('51929',47,2024) else 'no')
rec('text','1969 wage share (rounded)','87%', inc('51929',50,1969)/inc('51929',10,1969), pct0(inc('51929',50,1969)/inc('51929',10,1969)))
rec('text','1969 transfer share (rounded)','6%', inc('51929',47,1969)/inc('51929',10,1969), pct0(inc('51929',47,1969)/inc('51929',10,1969)))
rec('text','2025 transfer share (rounded)','40%', inc('51929',47,2025)/inc('51929',10,2025), pct0(inc('51929',47,2025)/inc('51929',10,2025)))
ust = inc('00000',47,2025)/inc('00000',10,2025); rec('income','US transfer share 2025','19%', ust, pct0(ust))
pc = inc('51929',30,2025)/inc('00000',30,2025); rec('income','per capita income vs US 2025','70%', pc, pct0(pc))

# ---------------- BLS ----------------
B = json.loads((RAW/'bls.json').read_text())
def bl(sid, y): return float(B[sid][f'{y}M13'])
def la(f, code, y): return bl(f'LAUCN{f}000000000{code}', y)
def comb(code, y): return la('51690',code,y)+la('51089',code,y)
rate = lambda y: comb(4,y)/comb(6,y)
for y, pv in [(1990,'8.1%'),(2009,'15.0%'),(2025,'4.9%')]: rec('LAUS', f'combined rate {y}', pv, rate(y), pct1(rate(y)))
for y, pv in [(2009,'9.3%'),(2025,'4.3%')]: rec('LAUS', f'US rate {y}', pv, bl('LNU04000000',y)/100, f"{bl('LNU04000000',y):.1f}%")
rec('LAUS','city rate 2009','19.5%', la('51690',3,2009)/100, f"{la('51690',3,2009):.1f}%", note=f'computed {la("51690",4,2009)/la("51690",6,2009)*100:.2f}')
mx = max(range(1990,2026), key=rate); rec('LAUS','combined rate peak year','2009', mx, str(mx))
for y, lv, ev in [(1990,'40,340','37,091'),(2009,'32,367','27,525'),(2025,'26,423','25,118')]:
    rec('LAUS', f'labor force {y}', lv, comb(6,y), f"{comb(6,y):,.0f}"); rec('LAUS', f'employed {y}', ev, comb(5,y), f"{comb(5,y):,.0f}")
du = comb(4,2009)-comb(4,2025); de = comb(5,2009)-comb(5,2025); dl = comb(6,2009)-comb(6,2025)
rec('LAUS','unemployed fell 2009-2025','3,537', du, f"{du:,.0f}")
rec('LAUS','employed fell 2009-2025','2,407', de, f"{de:,.0f}"); rec('LAUS','employed fell %','9%', de/comb(5,2009), pct0(de/comb(5,2009)))
rec('LAUS','LF fell 2009-2025','5,944', dl, f"{dl:,.0f}"); rec('LAUS','LF fell %','18%', dl/comb(6,2009), pct0(dl/comb(6,2009)))
rec('LAUS','employed 2025 vs 1990','32%', 1-comb(5,2025)/comb(5,1990), pct0(1-comb(5,2025)/comb(5,1990)))
for y, pv in [(2015,'19%'),(2016,'22%')]:
    sh = la('51690',5,y)/comb(5,y); rec('method', f'city share of employed {y}', pv, sh, pct0(sh))
for sid, lab, pv1, pv2, pv3 in [('CEU3231500001','apparel','902.8','79.0','91%'),('CEU3231300001','textile mills','491.8','82.0','83%'),('CEU3133700001','furniture','601.7','337.8',None),('CEU3000000001','all manufacturing',None,None,'29%')]:
    a = sum(float(B[sid][f'1990M{m:02d}']) for m in range(1,13))/12 if '1990M13' not in B[sid] else bl(sid,1990)
    b = bl(sid,2025)
    if pv1: rec('US jobs', f'{lab} 1990 (thousands)', pv1, a, f"{a:.1f}")
    if pv2: rec('US jobs', f'{lab} 2025 (thousands)', pv2, b, f"{b:.1f}")
    if pv3: rec('US jobs', f'{lab} drop 1990-2025', pv3, 1-b/a, pct0(1-b/a))
fur = {y: bl('CEU3133700001',y) for y in range(1990,2026)}
pk = max(fur, key=fur.get); rec('US jobs','furniture peak year','2000', pk, str(pk)); rec('US jobs','furniture peak','680.1', fur[pk], f"{fur[pk]:.1f}")
rec('US jobs','furniture drop 2000-2025','50%', 1-fur[2025]/fur[2000], pct0(1-fur[2025]/fur[2000]))
rec('US jobs','apparel title 91%','91%', 1-bl('CEU3231500001',2025)/bl('CEU3231500001',1990), pct0(1-bl('CEU3231500001',2025)/bl('CEU3231500001',1990)))

# ---------------- Popest components ----------------
def pe(fn, years, cols):
    rows = [r for r in csv.DictReader((RAW/fn).open(encoding='latin1')) if r['STATE']=='51' and r['COUNTY'] in ('089','690')]
    return {c: sum(float(r[f'{c}{y}']) for r in rows for y in years) for c in cols}
c00 = pe('co-est2009-alldata.csv', range(2000,2010), ['DOMESTICMIG','NATURALINC','BIRTHS','DEATHS','INTERNATIONALMIG'])
c10 = pe('co-est2020-alldata.csv', range(2010,2021), ['DOMESTICMIG','NATURALINC','BIRTHS','DEATHS','INTERNATIONALMIG'])
rec('popest','net domestic migration 2000s (about)','-4,700', c00['DOMESTICMIG'], f"-{rnd(-c00['DOMESTICMIG'],-2):,.0f}", note='vintage 2009, years 2000-2009 (includes Apr-Jun 2000 partial period)')
rec('popest','net domestic migration 2010s (about)','-2,400', c10['DOMESTICMIG'], f"-{rnd(-c10['DOMESTICMIG'],-2):,.0f}", note='vintage 2020, 2010-2020 (incl. partial 2010 and 2020)')
rec('popest','natural increase 2000s negative','yes', c00['NATURALINC'], 'yes' if c00['NATURALINC']<0 else 'no')
rec('popest','deaths minus births 2010s','3,182', c10['DEATHS']-c10['BIRTHS'], f"{c10['DEATHS']-c10['BIRTHS']:,.0f}")

# ---------------- CHR ----------------
ch = list(csv.DictReader((RAW/'chr_supp.csv').open(encoding='latin1')))
ch = [r for r in ch if r['fipscode'] and r['fipscode'][2:]!='000' and r['countycode']!='000']
le = {r['fipscode']: float(r['v147_rawvalue']) for r in ch if r.get('v147_rawvalue') not in (None,'')}
allr = list(csv.DictReader((RAW/'chr_supp.csv').open(encoding='latin1')))
st = {r['fipscode']: r for r in allr}
rec('CHR','Martinsville LE','66.6', le['51690'], f"{le['51690']:.1f}"); rec('CHR','Henry LE','71.2', le['51089'], f"{le['51089']:.1f}")
rec('CHR','Virginia LE','77.8', float(st['51000']['v147_rawvalue']), f"{float(st['51000']['v147_rawvalue']):.1f}")
rec('CHR','US LE','77.6', float(st['00000']['v147_rawvalue']), f"{float(st['00000']['v147_rawvalue']):.1f}")
rec('CHR','US counties with value','3,066', len(le), f"{len(le):,}")
va = {k:v for k,v in le.items() if k.startswith('51')}
rec('CHR','VA counties+cities with value','133', len(va), str(len(va)))
lower = sorted(va.items(), key=lambda kv: kv[1])
rk = [k for k,_ in lower].index('51690')+1
rec('CHR','Martinsville rank lowest in VA','3', rk, str(rk), note='lowest: '+'; '.join(f"{st[k]['county']} {v}" for k,v in lower[:4]))
lw = sum(1 for v in le.values() if v < le['51690'])
rec('CHR','share of US counties lower (about)','1%', lw/len(le), pct0(lw/len(le)), note=f'{lw} counties lower')

# ---------------- PLACES 2025 ----------------
P = pd.read_csv(RAW/'places2025_tract.csv', dtype={'locationname':str,'countyfips':str})
P['w'] = P.totalpop18plus.astype(float); P['vw'] = P.data_value*P.w
def wavg(df): g = df.groupby('measureid'); return (g.vw.sum()/g.w.sum())
t = wavg(P[P.locationname.isin(TR)]); u = wavg(P); h = wavg(P[P.countyfips=='51089']); v = wavg(P[P.stateabbr=='VA'])
hm = wavg(P[P.countyfips.isin(['51089','51690'])])
results.append(dict(section='PLACES',item='info: PLACES years',post='',mine_raw=str(P.groupby('measureid').year.unique().to_dict()),mine_shown='',result='INFO',note=f'tracts in 8-set found {P[P.locationname.isin(TR)].locationname.nunique()}'))
for m, lab, tv, uv in [('GHLTH','fair/poor health','33%','20%'),('DIABETES','diabetes','21%','12%'),('BPHIGH','high BP','48%','34%'),('MHLTH','frequent mental distress','20%','17%')]:
    rec('key table', lab+' tracts', tv, t[m], f"{rnd(t[m]):.0f}%"); rec('key table', lab+' US', uv, u[m], f"{rnd(u[m]):.0f}%")
rec('diabetes chart','Henry County (tracts in 51089)','18%', h['DIABETES'], f"{rnd(h['DIABETES']):.0f}%", note=f"Henry + Martinsville tracts: {hm['DIABETES']:.2f}")
rec('diabetes chart','Virginia','12%', v['DIABETES'], f"{rnd(v['DIABETES']):.0f}%")

# ---------------- USALEEP ----------------
ul = pd.read_csv(RAW/'usaleep_US_A.CSV', dtype={'Tract ID':str})
ul['geoid'] = ul['Tract ID'].str.zfill(11)
pop10 = {}
for nm in ('tracts_city','tracts_henry'):
    for r in d10[nm]: pop10[r['state']+r['county']+r['tract']] = float(r['P001001'])
sub = ul[ul.geoid.isin(TR)].copy(); sub['p'] = sub.geoid.map(pop10)
lev = (sub['e(0)']*sub.p).sum()/sub.p.sum(); fit = sub.p.sum()/sum(pop10[k] for k in TR)
rec('key table','life expectancy tracts (USALEEP)','73.0', lev, f"{lev:.1f}", note=f'tracts with estimate: {sorted(sub.geoid)}')
rec('method','USALEEP population coverage','87%', fit, pct0(fit))
g10 = pd.read_csv(NH/'extract/nhgis0010_csv/nhgis0010_ts_geog2010_tract.csv', dtype=str, encoding='latin1', usecols=['STATEA','COUNTYA','TRACTA','CL8AA2010'])
g10['geoid']=g10.STATEA+g10.COUNTYA+g10.TRACTA; g10['p']=g10.CL8AA2010.astype(float)
mu = ul.merge(g10[['geoid','p']], on='geoid', how='left'); usle = (mu['e(0)']*mu.p).sum()/mu.p.sum()
rec('key table','life expectancy US (USALEEP, all tracts, 2010 pop weights)','78.7', usle, f"{usle:.1f}", note=f'unweighted tract mean {mu["e(0)"].mean():.2f}')

pd.DataFrame(results).to_csv(H/'results.csv', index=False)
df = pd.DataFrame(results)
print(df[['section','item','post','mine_shown','result','note']].to_string())
print(df.result.value_counts())

# ---------------- extra checks ----------------
assert sum(1 for nm in ('tracts_city','tracts_henry') for r in d10[nm] if r['state']+r['county']+r['tract'] in TR) == 8
rec('method','all 8 tract codes exist in 2010 census','8', 8, '8')
emp_tot = {y: comb(5,y) for y in (2014,2015,2016,2017)}
results.append(dict(section='method',item='info: combined employed 2014-2017 (total smooth?)',post='',mine_raw=str({k:round(v) for k,v in emp_tot.items()}),mine_shown='',result='INFO',note='city employed '+str({y: round(la('51690',5,y)) for y in (2014,2015,2016,2017)})))
n00 = sum(float(c20n[cc].iloc[0]) for cc in cols(2000)); a00 = n00 + float(c20n['C20AI2000'].iloc[0])
b12us = ratio(A12,['US'],[f'C17002_{i:03d}' for i in range(2,8)],['C17002_001'])
results.append(dict(section='below200',item='info: US dashed line 2000 and 2008-2012 (chart only)',post='chart ~30%, ~33.5%',mine_raw=f'{n00/a00:.3f}, {b12us:.3f}',mine_shown='',result='INFO',note=''))
inc_all = json.loads((RAW/'b19013_all.json').read_text())
vals = sorted(float(r[0]) for r in inc_all if r[0] is not None and float(r[0]) > 0)
tmed = {r[2]+r[3]+r[4]: float(r[0]) for r in inc_all if r[0] is not None}
for k in TR:
    pctl = sum(1 for v in vals if v <= tmed[k])/len(vals)
    rec('method', f'income percentile {k} in bottom 20% (all published tracts)', 'yes', round(pctl*100,1), 'yes' if pctl <= 0.20 else 'no', note=f'median ${tmed[k]:,.0f}')
pd.DataFrame(results).to_csv(H/'results.csv', index=False)
print(pd.DataFrame(results).result.value_counts())
