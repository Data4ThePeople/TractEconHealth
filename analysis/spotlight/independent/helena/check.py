"""Independent tie-out for posts/spotlight-helena-elaine/POST.md.

Written without reference to the author's scripts or outputs. Pulls fresh data
(Census API, BEA zips, Census popest, NBER cencounts, CHR 2026 supplement,
IHME PDF, USALEEP, CDC PLACES Socrata) and recomputes each number in the post.
NHGIS county agriculture/race tables and NHGIS tract time series / crosswalks
are read from the raw IPUMS extracts in data/raw/nhgis (no new extract pulled).

Run: .venv/bin/python analysis/spotlight/independent/helena/check.py
Writes results.csv next to this file.
"""
import csv, io, json, math, sys, zipfile, hashlib
from pathlib import Path
import requests
import pandas as pd

ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent
DL = Path('/private/tmp/claude-501/s/567433337260/scratchpad/dl')
CACHE = Path('/private/tmp/claude-501/s/567433337260/scratchpad/cache')
CACHE.mkdir(parents=True, exist_ok=True)
NHGIS = ROOT / 'data/raw/nhgis'

sys.path.insert(0, str(Path.home() / '.claude/d4tp-process'))
from d4tp_env import read_env_file  # noqa: E402
KEY = read_env_file(Path.home() / '.claude/d4tp-process/.env')['CENSUS_API_KEY']

TRACTS20 = ['480300', '480400', '480500', '480600']
ST, CO = '05', '107'

RESULTS = []


def rec(section, item, post, mine, ok, note=''):
    RESULTS.append(dict(section=section, item=item, post_value=post, my_value=mine,
                        result='PASS' if ok else 'FAIL', note=note))
    print(f"[{'PASS' if ok else 'FAIL'}] {section} | {item} | post={post} | mine={mine} {note}")


def info(section, item, post, mine, note):
    RESULTS.append(dict(section=section, item=item, post_value=post, my_value=mine,
                        result='NOT CHECKED' if mine in ('', None) else 'NOTE', note=note))
    print(f"[NOTE] {section} | {item} | post={post} | mine={mine} {note}")


def api(url):
    h = hashlib.md5(url.encode()).hexdigest()
    p = CACHE / f'{h}.json'
    if p.exists():
        return json.loads(p.read_text())
    r = requests.get(url + ('&' if '?' in url else '?') + 'key=' + KEY, timeout=120)
    r.raise_for_status()
    js = r.json()
    p.write_text(json.dumps(js))
    return js


def df_api(url):
    js = api(url)
    d = pd.DataFrame(js[1:], columns=js[0])
    return d


def num(d, cols):
    for c in cols:
        d[c] = pd.to_numeric(d[c], errors='coerce')
    return d


def pct(x, nd=0):
    return round(100 * x, nd) if nd else int(round(100 * x))


def acs(year, vars_, geo):
    base = f'https://api.census.gov/data/{year}/acs/acs5?get={",".join(vars_)}'
    d = df_api(base + '&' + geo)
    return num(d, vars_)


# ---------------------------------------------------------------- ACS 2020-2024
def section_acs():
    S = 'ACS 2020-2024'
    tg = f'for=tract:*&in=state:{ST}%20county:{CO}'
    groups = {
        'pop': ['B01003_001E'],
        'race': ['B02001_001E', 'B02001_003E'],
        'pov': ['B17001_001E', 'B17001_002E'],
        'emp': ['B23025_003E', 'B23025_005E'],
        'snap': ['B22003_001E', 'B22003_002E'],
        'occ': ['B25002_001E', 'B25002_003E'],
        'ssi': ['B19056_001E', 'B19056_002E'],
        'inc': [f'B19001_{i:03d}E' for i in range(1, 18)],
        'c17': [f'C17002_{i:03d}E' for i in range(1, 9)],
        'c27': ['C27007_006E', 'C27007_007E', 'C27007_016E', 'C27007_017E',
                'C27007_006M', 'C27007_007M', 'C27007_016M', 'C27007_017M'],
    }
    allv = sorted({v for g in groups.values() for v in g})
    # API allows 50 vars per call
    def pull(geo):
        parts = []
        for i in range(0, len(allv), 45):
            d = acs(2024, allv[i:i + 45], geo)
            parts.append(d)
        d = parts[0]
        for p in parts[1:]:
            keycols = [c for c in p.columns if c in ('state', 'county', 'tract', 'us')]
            d = d.merge(p, on=keycols)
        return d
    tr = pull(tg)
    tr = tr[tr.tract.isin(TRACTS20)]
    assert len(tr) == 4
    county = pull(f'for=county:{CO}&in=state:{ST}')
    state = pull(f'for=state:{ST}')
    us = pull('for=us:1')
    T = tr[allv].sum()
    C, A, U = county[allv].iloc[0], state[allv].iloc[0], us[allv].iloc[0]

    pop = T['B01003_001E']
    rec(S, 'People in four tracts ("About 8,900")', '8,900', int(pop), round(pop, -2) == 8900)
    rec(S, 'Population 2020-2024 on chart 02 (8,867)', 8867, int(pop), int(pop) == 8867)
    blk = T['B02001_003E'] / T['B02001_001E']
    rec(S, 'Share Black alone ("about 75%")', '75%', f'{100*blk:.1f}%', pct(blk) == 75)

    # median household income from B19001 bins, linear interpolation
    edges = [0, 10000, 15000, 20000, 25000, 30000, 35000, 40000, 45000, 50000, 60000,
             75000, 100000, 125000, 150000, 200000, None]
    counts = [T[f'B19001_{i:03d}E'] for i in range(2, 18)]
    tot = T['B19001_001E']
    half = tot / 2
    cum = 0
    med = None
    for i, c in enumerate(counts):
        if cum + c >= half:
            lo, hi = edges[i], edges[i + 1]
            med = lo + (half - cum) / c * (hi - lo)
            break
        cum += c
    # Census also has a convention of interpolating with lower bound + 1 dollar; immaterial at $100 rounding
    us_med = df_api('https://api.census.gov/data/2024/acs/acs5?get=B19013_001E&for=us:1')
    us_med = float(us_med['B19013_001E'][0])
    rec(S, 'Median household income, four tracts ($32,200)', '$32,200', f'${med:,.0f}', round(med, -2) == 32200)
    rec(S, 'U.S. median household income ($80,700)', '$80,700', f'${us_med:,.0f}', round(us_med, -2) == 80700)
    rec(S, 'Tract median as share of U.S. ("40%")', '40%', f'{100*med/us_med:.1f}%', pct(med / us_med) == 40,
        'uses unrounded values')

    for lab, num_, den, pv, uv in [
        ('People in poverty', 'B17001_002E', 'B17001_001E', 35, 12),
        ('Unemployment', 'B23025_005E', 'B23025_003E', 19, 5),
        ('Households on SNAP', 'B22003_002E', 'B22003_001E', 38, 12),
        ('Homes vacant', 'B25002_003E', 'B25002_001E', 29, 10),
        ('Households with SSI', 'B19056_002E', 'B19056_001E', 19, 5),
    ]:
        t = T[num_] / T[den]; u = U[num_] / U[den]
        rec(S, f'{lab}, four tracts', f'{pv}%', f'{100*t:.1f}%', pct(t) == pv)
        rec(S, f'{lab}, U.S.', f'{uv}%', f'{100*u:.1f}%', pct(u) == uv)

    # Below 200% of poverty line
    b200 = sum(T[f'C17002_{i:03d}E'] for i in range(2, 8)) / T['C17002_001E']
    ub200 = sum(U[f'C17002_{i:03d}E'] for i in range(2, 8)) / U['C17002_001E']
    rec(S, 'Below 200% poverty, four tracts, 2020-2024 (chart 03)', '61%', f'{100*b200:.1f}%', pct(b200) == 61)
    rec(S, 'Below 200% poverty, U.S., 2020-2024 (chart 03 "about 30%")', '~30%', f'{100*ub200:.1f}%', abs(100 * ub200 - 30) < 2.5)
    b100 = sum(T[f'C17002_{i:03d}E'] for i in range(2, 4)) / T['C17002_001E']
    info(S, 'Check: under-100% from C17002 vs B17001 poverty', '35%', f'{100*b100:.1f}%', 'internal consistency only')

    # Medicaid 19-64 (C27007 007+017 over 006+016)
    def mshare(R):
        n = R['C27007_007E'] + R['C27007_017E']; d = R['C27007_006E'] + R['C27007_016E']
        return n, d, n / d
    for lab, R, pv in [('Helena and Elaine', T, 47), ('Phillips County', C, 39), ('Arkansas', A, 20), ('United States', U, 16)]:
        n, d, s = mshare(R)
        rec(S, f'Medicaid/means-tested, ages 19-64, {lab} (chart 08)', f'{pv}%', f'{100*s:.1f}%', pct(s) == pv)
    # MOE for four-tract share
    n, d, s = mshare(T)
    moe_n = math.sqrt(sum(tr[c].pow(2).sum() for c in ['C27007_007M', 'C27007_017M']))
    moe_d = math.sqrt(sum(tr[c].pow(2).sum() for c in ['C27007_006M', 'C27007_016M']))
    inner = moe_n ** 2 - s ** 2 * moe_d ** 2
    if inner < 0:
        inner = moe_n ** 2 + s ** 2 * moe_d ** 2
    moe = math.sqrt(inner) / d
    rec(S, 'Medicaid four-tract MOE (+/- 5 points)', '5', f'{100*moe:.1f}', round(100 * moe) == 5)
    return dict(T=T, U=U)


# --------------------------------------------- Bottom 20% on income (screen) check
def section_income_rank():
    S = 'Screen'
    states = [f'{i:02d}' for i in range(1, 57) if i not in (3, 7, 14, 43, 52)]
    rows = []
    for s in states:
        d = acs(2024, ['B19013_001E', 'B01003_001E', 'B26001_001E'], f'for=tract:*&in=state:{s}')
        rows.append(d)
    d = pd.concat(rows)
    d = d[(d.B01003_001E >= 500)]
    d = d[(d.B26001_001E.fillna(0) / d.B01003_001E) < 0.5]
    d = d[~d.state.isin(['21', '42'])]  # KY and PA drop in main build (no 2023-based PLACES)
    d = d[d.B19013_001E > 0]
    d['pctl'] = d.B19013_001E.rank(pct=True)
    mine = d[(d.state == ST) & (d.county == CO) & d.tract.isin(TRACTS20)][['tract', 'B19013_001E', 'pctl']]
    ok = (mine.pctl <= 0.20).all()
    rec(S, 'All four tracts in bottom 20% of U.S. tracts on median household income',
        'yes', '; '.join(f"{r.tract}: ${r.B19013_001E:,.0f} pctl {100*r.pctl:.1f}" for r in mine.itertuples()), ok,
        f'{len(d):,} tracts after 500-person, group-quarters and KY/PA filters (main build reports 77,708 with income incl. KY/PA placed); health index not rebuilt')


# ------------------------------------------------------ Decennial counts on tracts
def tracts_2010_for_2020():
    """2010 tracts with >=50% of their land inside the four 2020 tracts (relationship file)."""
    p = DL / 'tab20_tract20_tract10_st05.txt'
    if not p.exists():
        r = requests.get('https://www2.census.gov/geo/docs/maps-data/data/rel2020/tract/tab20_tract20_tract10_st05.txt', timeout=300)
        r.raise_for_status(); p.write_bytes(r.content)
    rel = pd.read_csv(p, sep='|', dtype=str, encoding='latin-1')
    rel = rel[rel.GEOID_TRACT_20.str.startswith(ST + CO)]
    for c in ['AREALAND_TRACT_10', 'AREALAND_PART']:
        rel[c] = pd.to_numeric(rel[c])
    inside = rel[rel.GEOID_TRACT_20.str[-6:].isin(TRACTS20)]
    share = inside.groupby('GEOID_TRACT_10').AREALAND_PART.sum() / rel.groupby('GEOID_TRACT_10').AREALAND_TRACT_10.first()
    share = share.dropna()
    t10 = sorted(g[-6:] for g, v in share.items() if v >= 0.5)
    return t10, share


def section_tract_history(t10):
    S = 'Tract history'
    rec(S, '2010 tracts matching the four 2020 tracts', '(4 tracts implied)', ','.join(t10), t10 == TRACTS20,
        '>=50% land rule, relationship file downloaded fresh')
    # 2010 census on 2010 tracts
    d10 = num(df_api(f'https://api.census.gov/data/2010/dec/sf1?get=P001001,H003001,H003003&for=tract:*&in=state:{ST}%20county:{CO}'),
              ['P001001', 'H003001', 'H003003'])
    d10 = d10[d10.tract.isin(t10)]
    p10 = d10.P001001.sum(); v10 = d10.H003003.sum() / d10.H003001.sum()
    rec(S, 'Population 2010 (chart 02)', 12667, int(p10), int(p10) == 12667)
    # 2000 census via API, moved to 2010 tracts with NHGIS 2000-2010 crosswalk (wt_pop, wt_hu)
    d00 = num(df_api(f'https://api.census.gov/data/2000/dec/sf1?get=P001001,H003001,H003003&for=tract:*&in=state:{ST}%20county:{CO}'),
              ['P001001', 'H003001', 'H003003'])
    d00['ge'] = ST + CO + d00.tract.str.ljust(6, '0')
    xw = pd.read_csv(NHGIS / 'nhgis_tr2000_tr2010.csv', dtype={'tr2000ge': str, 'tr2010ge': str})
    xw = xw[xw.tr2010ge.str[:5] == ST + CO]
    m = xw.merge(d00, left_on='tr2000ge', right_on='ge')
    m = m[m.tr2010ge.str[-6:].isin(t10)]
    p00 = (m.P001001 * m.wt_pop).sum()
    hu00 = (m.H003001 * m.wt_hu).sum(); vac00 = (m.H003003 * m.wt_hu).sum()
    rec(S, 'Population 2000 (chart 02)', 15651, round(p00), round(p00) == 15651, 'API 2000 SF1 + NHGIS crosswalk wt_pop')
    # NHGIS standardized 2010-geography time series for 1990 (and 2000 cross-check)
    ts = pd.read_csv(NHGIS / 'extract/nhgis0010_csv/nhgis0010_ts_geog2010_tract.csv', dtype=str, encoding='latin-1')
    ts = ts[(ts.STATEA == ST) & (ts.COUNTYA == CO) & ts.TRACTA.isin(t10)]
    cm9 = [c for c in ts.columns if c.startswith('CM9')]
    for c in ['CL8AA1990', 'CL8AA2000', 'CL8AA2010', 'CL8AA2020'] + cm9:
        ts[c] = pd.to_numeric(ts[c], errors='coerce')
    p90 = ts.CL8AA1990.sum()
    rec(S, 'Population 1990 (chart 02)', 17626, round(p90), round(p90) == 17626, 'NHGIS geog2010 standardized CL8 (raw extract)')
    info(S, 'Population 2000 NHGIS standardized (cross-check)', 15651, round(ts.CL8AA2000.sum()), 'NHGIS geog2010 CL8')
    # 1990 -> 2020-24 change
    pop24 = 8867
    rec(S, 'Change 1990 to 2020-2024 ("50% fewer")', '50%', f'{100*(1-pop24/p90):.1f}%', pct(1 - pop24 / p90) == 50)
    # vacancy: CM9 codebook: AA occupied, AB vacant (verify)
    occ90 = ts['CM9AA1990'].sum(); vac90 = ts['CM9AB1990'].sum()
    rec(S, 'Vacant homes 1990 (text and chart 03)', '8%', f'{100*vac90/(occ90+vac90):.1f}%', pct(vac90 / (occ90 + vac90)) == 8, 'CM9AA occupied, CM9AB vacant')
    rec(S, 'Vacant homes 2000 (chart 03)', '12%', f'{100*vac00/hu00:.1f}%', pct(vac00 / hu00) == 12, 'API 2000 SF1 + crosswalk wt_hu')
    rec(S, 'Vacant homes 2010 census (chart 03 shows 18% for "2010")', '18%', f'{100*v10:.1f}%', pct(v10) == 18,
        'chart caption lists ACS 2008-2012 too; see ACS row')
    # 2020 census on 2020 tracts
    d20 = num(df_api(f'https://api.census.gov/data/2020/dec/pl?get=P1_001N,H1_001N,H1_003N&for=tract:*&in=state:{ST}%20county:{CO}'),
              ['P1_001N', 'H1_001N', 'H1_003N'])
    d20 = d20[d20.tract.isin(TRACTS20)]
    v20 = d20.H1_003N.sum() / d20.H1_001N.sum()
    rec(S, 'Vacant homes, 2020 census, four tracts ("17%")', '17%', f'{100*v20:.1f}%', pct(v20) == 17)
    # ACS 2008-2012 on 2010 tracts
    a12 = acs(2012, ['B25002_001E', 'B25002_003E'] + [f'C17002_{i:03d}E' for i in range(1, 9)],
              f'for=tract:*&in=state:{ST}%20county:{CO}')
    a12 = a12[a12.tract.isin(t10)]
    v12 = a12.B25002_003E.sum() / a12.B25002_001E.sum()
    info(S, 'Vacant homes ACS 2008-2012 (alternative for 2010 point)', '18%', f'{100*v12:.1f}%', 'chart 03 2010 point; which source is used is not stated in DATASETS')
    b12 = sum(a12[f'C17002_{i:03d}E'].sum() for i in range(2, 8)) / a12['C17002_001E'].sum()
    rec(S, 'Below 200% poverty, 2010 point (ACS 2008-2012)', '70%', f'{100*b12:.1f}%', pct(b12) == 70)
    u12 = acs(2012, [f'C17002_{i:03d}E' for i in range(1, 9)], 'for=us:1')
    ub12 = sum(u12[f'C17002_{i:03d}E'][0] for i in range(2, 8)) / u12['C17002_001E'][0]
    rec(S, 'Below 200% poverty U.S., 2008-2012 ("about 30%")', '~30%', f'{100*ub12:.1f}%', abs(100 * ub12 - 30) < 2.5)
    # C20 1990 and 2000 nominal tracts -> 2010 tracts
    for f in ['extract_c20/nhgis0011_csv/nhgis0011_ts_nominal_tract.csv', 'extract_c20/nhgis0012_csv/nhgis0012_ts_nominal_tract.csv']:
        c20 = pd.read_csv(NHGIS / f, dtype=str, encoding='latin-1')
        c20 = c20[(c20.STATEFP == ST) & (c20.COUNTYFP == CO)]
        if len(c20):
            break
    cats = [f'C20A{x}' for x in 'ABCDEFGHI']
    for y in ['1990', '2000']:
        for c in cats:
            c20[c + y] = pd.to_numeric(c20[c + y], errors='coerce').fillna(0)
    x90 = pd.read_csv(NHGIS / 'nhgis_tr1990_tr2010.csv', dtype={'tr1990ge': str, 'tr2010ge': str, 'tr1990gj': str})
    x90 = x90[x90.tr2010ge.str[-6:].isin(t10) & (x90.tr2010ge.str[:5] == ST + CO)]
    x00 = xw[xw.tr2010ge.str[-6:].isin(t10)]
    out = {}
    for y, x, key in [('1990', x90, 'tr1990gj'), ('2000', x00, 'tr2000gj')]:
        j = 'GJOIN' + y
        mm = x.merge(c20, left_on=key, right_on=j)
        below = sum((mm[c + y] * mm.wt_pop).sum() for c in cats[:8])
        allp = sum((mm[c + y] * mm.wt_pop).sum() for c in cats)
        out[y] = below / allp
    rec(S, 'Below 200% poverty 1990 (chart 03)', '72%', f"{100*out['1990']:.1f}%", pct(out['1990']) == 72, 'NHGIS C20 + crosswalk (raw extract)')
    rec(S, 'Below 200% poverty 2000 (chart 03)', '63%', f"{100*out['2000']:.1f}%", pct(out['2000']) == 63, 'NHGIS C20 + crosswalk (raw extract)')
    for f in ['extract_c20/nhgis0011_csv/nhgis0011_ts_nominal_nation.csv', 'extract_c20/nhgis0012_csv/nhgis0012_ts_nominal_nation.csv']:
        n = pd.read_csv(NHGIS / f, dtype=str)
        if 'C20AA1990' in n.columns:
            break
    for y in ['1990', '2000']:
        b = sum(float(n[c + y][0]) for c in cats[:8]); a = sum(float(n[c + y][0]) for c in cats)
        rec(S, f'Below 200% poverty U.S. {y} ("about 30%")', '~30%', f'{100*b/a:.1f}%', abs(100 * b / a - 30) < 2.5)


if __name__ == '__main__':
    import importlib
    parts = sys.argv[1:] or ['acs', 'rank', 'hist', 'farm', 'race', 'county', 'cbsa', 'popest', 'bea', 'chr', 'ihme', 'leep', 'places', 'map']
    if 'acs' in parts:
        section_acs()
    if 'rank' in parts:
        section_income_rank()
    if 'hist' in parts:
        t10, _ = tracts_2010_for_2020()
        section_tract_history(t10)
    from check_more import run_more  # noqa: E402
    run_more(parts, rec, info, DL, NHGIS, ROOT, df_api, num)
    pd.DataFrame(RESULTS).to_csv(OUT / ('results.csv' if len(sys.argv) == 1 else 'results_partial.csv'), index=False)
