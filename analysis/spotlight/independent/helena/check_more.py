"""Sections of the independent Helena tie-out that use files rather than the ACS API."""
import io, math, re, zipfile
import pandas as pd
import requests

ST, CO = '05', '107'
NEIGH = {'05077': 'Lee', '05095': 'Monroe', '05123': 'St. Francis', '05035': 'Crittenden', '05041': 'Desha', '05017': 'Chicot'}
MS = ['28027', '28143']


def pct(x):
    return int(round(100 * x))


def nh(path):
    d = pd.read_csv(path, dtype=str, encoding='latin-1')
    d['fips'] = d.STATEA.str[:2] + d.COUNTYA.str[:3]
    return d


def run_more(parts, rec, info, DL, NHGIS, ROOT, df_api, num):
    C = NHGIS / 'extract_clarksdale/nhgis0022_csv'
    H = NHGIS / 'extract_helena/nhgis0030_csv'

    # ------------------------------------------------------------ Farms
    if 'farm' in parts:
        S = 'Farms (NHGIS raw extracts)'
        def f(d, cols):
            return d[cols].apply(pd.to_numeric, errors='coerce').fillna(0).sum(axis=1)
        years = {}
        d = nh(C / 'nhgis0022_ds31_1900_county.csv')
        d['b_own'] = f(d, ['AZO007', 'AZO008', 'AZO009']); d['b_op'] = f(d, [f'AZO{i:03d}' for i in range(7, 13)])
        d['w_own'] = f(d, ['AZO001', 'AZO002', 'AZO003']); d['w_op'] = f(d, [f'AZO{i:03d}' for i in range(1, 7)])
        years[1900] = d
        d = nh(H / 'nhgis0030_ds36_1910_county.csv')
        d['b_own'] = f(d, ['A1T003']); d['b_op'] = f(d, ['A1S003']); d['w_own'] = f(d, ['A1T001', 'A1T002']); d['w_op'] = f(d, ['A1S001', 'A1S002'])
        years[1910] = d
        d = nh(H / 'nhgis0030_ds210_1920_county.csv')
        d['b_own'] = f(d, ['AB38003']); d['b_op'] = f(d, ['AB3R004']); d['w_own'] = f(d, ['AB38001', 'AB38002']); d['w_op'] = f(d, ['AB3R001'])
        years[1920] = d
        d = nh(H / 'nhgis0030_ds211_1925_county.csv')
        d['b_own'] = f(d, ['AB7N011', 'AB7N012']); d['b_op'] = f(d, ['AB7N010']); d['w_own'] = f(d, ['AB7N003', 'AB7N004']); d['w_op'] = f(d, ['AB7N002'])
        years[1925] = d
        d = nh(C / 'nhgis0022_ds212_1930_county.csv')
        d['b_own'] = f(d, ['AB96011', 'AB96012']); d['b_op'] = f(d, ['AB96010']); d['w_own'] = f(d, ['AB96003', 'AB96004']); d['w_op'] = f(d, ['AB96002'])
        years[1930] = d
        d = nh(C / 'nhgis0022_ds213_1935_county.csv')
        d['b_own'] = f(d, ['ACIJ006', 'ACIJ007']); d['b_op'] = f(d, [f'ACIJ{i:03d}' for i in range(6, 11)])
        d['w_own'] = f(d, ['ACIJ001', 'ACIJ002']); d['w_op'] = f(d, [f'ACIJ{i:03d}' for i in range(1, 6)])
        years[1935] = d
        share = {}
        for y, d in years.items():
            areas = {'Phillips': d.fips == ST + CO, 'Neighbors': d.fips.isin(NEIGH), 'CoahomaTunica': d.fips.isin(MS), 'Arkansas': d.fips.str[:2] == ST}
            share[y] = {}
            for a, m in areas.items():
                share[y][a] = d.loc[m, 'b_own'].sum() / d.loc[m, 'b_op'].sum()
                share[y][a + '_n'] = int(m.sum())
            ph = d[d.fips == ST + CO].iloc[0]
            share[y]['ph_w'] = ph.w_own / ph.w_op
            share[y]['ph_bfarm'] = ph.b_op / (ph.b_op + ph.w_op)
        tbl = pd.DataFrame(share).T
        print(tbl.round(3))
        tbl.to_csv(ROOT / 'analysis/spotlight/independent/helena/farm_shares_mine.csv')
        rec(S, '1900: farms run by Black farmers, Phillips ("83%")', '83%', f"{100*share[1900]['ph_bfarm']:.1f}%", pct(share[1900]['ph_bfarm']) == 83)
        rec(S, '1900: Black farmers owning ("15%")', '15%', f"{100*share[1900]['Phillips']:.1f}%", pct(share[1900]['Phillips']) == 15)
        rec(S, '1900: white farmers owning ("55%")', '55%', f"{100*share[1900]['ph_w']:.1f}%", pct(share[1900]['ph_w']) == 55)
        rec(S, 'Phillips Black ownership 1920 ("rose to 16%")', '16%', f"{100*share[1920]['Phillips']:.1f}% (1910 {100*share[1910]['Phillips']:.1f}%)",
            pct(share[1920]['Phillips']) == 16 and share[1920]['Phillips'] > share[1910]['Phillips'])
        rec(S, 'Phillips Black ownership 1925 ("fell to 11%")', '11%', f"{100*share[1925]['Phillips']:.1f}%", pct(share[1925]['Phillips']) == 11)
        dp = share[1920]['Phillips'] - share[1925]['Phillips']; dn = share[1920]['Neighbors'] - share[1925]['Neighbors']
        rec(S, 'Neighbors fell 1920-1925 "by about the same amount"', 'about the same', f'Phillips -{100*dp:.1f} pts, neighbors -{100*dn:.1f} pts', abs(dp - dn) < 0.02)
        rec(S, 'Chart 06: Arkansas 1900 ("25%")', '25%', f"{100*share[1900]['Arkansas']:.1f}%", pct(share[1900]['Arkansas']) == 25,
            f"{share[1900]['Arkansas_n']} AR counties")
        rec(S, 'Chart 06: Arkansas 1935 ("16%")', '16%', f"{100*share[1935]['Arkansas']:.1f}%", pct(share[1935]['Arkansas']) == 16)
        rec(S, 'Chart 06: Phillips/neighbors 1900 ("about 15%")', '~15%', f"Ph {100*share[1900]['Phillips']:.1f}%, Nb {100*share[1900]['Neighbors']:.1f}%",
            abs(share[1900]['Phillips'] - .15) < .015 and abs(share[1900]['Neighbors'] - .15) < .015)
        a, b = share[1935]['Phillips'], share[1935]['Neighbors']
        rec(S, 'Chart 06: 1935 "12% and 11%" (Phillips, neighbors in some order)', '12%, 11%', f'Ph {100*a:.1f}%, Nb {100*b:.1f}%', sorted([pct(a), pct(b)]) == [11, 12])
        rec(S, 'Chart 06: Coahoma+Tunica 1900 ("7%")', '7%', f"{100*share[1900]['CoahomaTunica']:.1f}%", pct(share[1900]['CoahomaTunica']) == 7)
        rec(S, 'Chart 06: Coahoma+Tunica 1935 ("3%")', '3%', f"{100*share[1935]['CoahomaTunica']:.1f}%", pct(share[1935]['CoahomaTunica']) == 3)
        for y in years:
            assert share[y]['Neighbors_n'] == 6 and share[y]['CoahomaTunica_n'] == 2, (y, share[y])
        # 1940 and 1950 nonwhite operators
        d40 = nh(C / 'nhgis0022_ds78_1940_county.csv'); d50 = nh(C / 'nhgis0022_ds84_1950_county.csv')
        o40 = int(d40.loc[d40.fips == ST + CO, 'BY2002'].iloc[0]); o50 = int(d50.loc[d50.fips == ST + CO, 'B32002'].iloc[0])
        rec(S, 'Black (nonwhite) farm operators 1940', 4646, o40, o40 == 4646, 'census category is "nonwhite"; post says Black')
        rec(S, 'Black (nonwhite) farm operators 1950', 2948, o50, o50 == 2948)
        rec(S, 'Drop 1940-1950 ("37%")', '37%', f'{100*(1-o50/o40):.1f}%', pct(1 - o50 / o40) == 37)

    # ------------------------------------------------------------ Race by county
    if 'race' in parts:
        S = 'Population by race (NHGIS raw)'
        def row(fn, d=C):
            x = nh(d / fn); return x[x.fips == ST + CO].iloc[0]
        def s(r, cols):
            return sum(int(r[c]) for c in cols)
        blk = {}
        r = row('nhgis0022_ds31_1900_county.csv'); blk[1900] = s(r, ['AZ3003', 'AZ3004']); tot1900 = int(r['AYM001'])
        r = row('nhgis0022_ds37_1910_county.csv'); blk[1910] = s(r, ['A30003', 'A30004'])
        r = row('nhgis0022_ds43_1920_county.csv'); blk[1920] = s(r, ['A8L005', 'A8L006'])
        r = row('nhgis0022_ds54_1930_county.csv'); blk[1930] = s(r, ['BEP005', 'BEP006'])
        r = row('nhgis0022_ds78_1940_county.csv'); blk[1940] = s(r, ['BYA003'])
        r = row('nhgis0022_ds84_1950_county.csv'); blk[1950] = s(r, ['B3P003', 'B3P007'])
        r = row('nhgis0022_ds91_1960_county.csv'); blk[1960] = s(r, ['B5S002', 'B5S009'])
        ts = pd.read_csv(C / 'nhgis0022_ts_nominal_county.csv', dtype=str, encoding='latin-1')
        t = ts[(ts.STATEFP == ST) & (ts.COUNTYFP == CO)].iloc[0]
        for y in [1970, 1980, 1990, 2000, 2010, 2020]:
            blk[y] = int(t[f'B18AB{y}'])
        print(blk)
        rec(S, '1900 share Black ("79%")', '79%', f'{100*blk[1900]/tot1900:.1f}%', pct(blk[1900] / tot1900) == 79,
            'Negro M+F over total; NHGIS "Other Colored" columns not used')
        pk = max(blk, key=blk.get)
        rec(S, 'Black population peak year and count (1920, 32,929)', '1920: 32,929', f'{pk}: {blk[pk]:,}', pk == 1920 and blk[pk] == 32929)
        rec(S, 'Black population 2020 (10,343)', '10,343', f'{blk[2020]:,}', blk[2020] == 10343, 'NHGIS B18AB2020, Black alone')
        # check 2020 Black alone against Census API PL
        pl = num(df_api(f'https://api.census.gov/data/2020/dec/pl?get=P1_004N&for=county:{CO}&in=state:{ST}'), ['P1_004N'])
        rec(S, 'Black alone 2020 via Census API PL P1_004N', '10,343', f"{int(pl.P1_004N[0]):,}", int(pl.P1_004N[0]) == 10343)

    # ------------------------------------------------------------ County population and rank
    if 'county' in parts:
        S = 'County population'
        cc = pd.read_csv(DL / 'cencounts.csv', dtype=str)
        ph = cc[cc.fips == ST + CO].iloc[0]
        pops = {int(c[3:]): int(ph[c]) for c in cc.columns if c.startswith('pop')}
        p00 = num(df_api(f'https://api.census.gov/data/2000/dec/sf1?get=P001001&for=county:*'), ['P001001'])
        p10 = num(df_api(f'https://api.census.gov/data/2010/dec/sf1?get=P001001&for=county:*'), ['P001001'])
        p20 = num(df_api(f'https://api.census.gov/data/2020/dec/pl?get=P1_001N&for=county:*'), ['P1_001N'])
        for d in (p00, p10, p20):
            d['fips'] = d.state + d.county
        pops[2000] = int(p00.loc[p00.fips == ST + CO, 'P001001'].iloc[0])
        pops[2010] = int(p10.loc[p10.fips == ST + CO, 'P001001'].iloc[0])
        pops[2020] = int(p20.loc[p20.fips == ST + CO, 'P1_001N'].iloc[0])
        print(pops)
        for y, v in [(1900, 26561), (1920, 44530), (1950, 46254), (2020, 16568)]:
            rec(S, f'Phillips County population {y}', f'{v:,}', f'{pops[y]:,}', pops[y] == v)
        rec(S, 'Dip in 1930', 'dip', f'1920 {pops[1920]:,}, 1930 {pops[1930]:,}, 1940 {pops[1940]:,}', pops[1930] < pops[1920] < pops[1940] or pops[1930] < pops[1920])
        pk = max(pops, key=pops.get)
        rec(S, 'Peak in 1950', 1950, pk, pk == 1950)
        after = [pops[y] for y in sorted(pops) if y >= 1950]
        rec(S, 'Falls in every census after 1950', 'yes', str(after), all(a > b for a, b in zip(after, after[1:])))
        ch = 1 - pops[2020] / pops[1950]
        rec(S, 'Loss 1950-2020 ("64%")', '64%', f'{100*ch:.2f}%', pct(ch) == 64)
        # rank among counties in both files
        c50 = cc[(cc.fips.str[2:] != '000')][['fips', 'name', 'pop1950']].copy()
        c50['pop1950'] = pd.to_numeric(c50.pop1950, errors='coerce')
        c50 = c50.dropna()
        m = c50.merge(p20[['fips', 'P1_001N']], on='fips')
        m = m[m.pop1950 > 0]
        m['chg'] = m.P1_001N / m.pop1950 - 1
        m['rank'] = m.chg.rank(method='min')
        r = m[m.fips == ST + CO].iloc[0]
        rec(S, 'Counties in both 1950 and 2020 files (3,094)', '3,094', f'{len(m):,}', len(m) == 3094)
        rec(S, 'U.S. rank of 1950-2020 loss (47th)', 47, int(r['rank']), int(r['rank']) == 47)
        ar = m[m.fips.str[:2] == ST].copy(); ar['rk'] = ar.chg.rank(method='min')
        rec(S, 'Arkansas rank of 1950-2020 loss (4th)', 4, int(ar.loc[ar.fips == ST + CO, 'rk'].iloc[0]), int(ar.loc[ar.fips == ST + CO, 'rk'].iloc[0]) == 4,
            'ahead: ' + ', '.join(ar.sort_values('chg').name.head(4)))

    # ------------------------------------------------------------ CBSA
    if 'cbsa' in parts:
        S = 'Metro and micro areas'
        cb = pd.read_csv(DL / 'cbsa-est2020-alldata.csv', dtype=str, encoding='latin-1')
        cty = cb[cb.LSAD == 'County or equivalent'][['CBSA', 'STCOU']]
        p10 = num(df_api('https://api.census.gov/data/2010/dec/sf1?get=P001001&for=county:*'), ['P001001'])
        p20 = num(df_api('https://api.census.gov/data/2020/dec/pl?get=P1_001N&for=county:*'), ['P1_001N'])
        p10['fips'] = p10.state + p10.county; p20['fips'] = p20.state + p20.county
        m = cty.merge(p10[['fips', 'P001001']], left_on='STCOU', right_on='fips', how='left').merge(p20[['fips', 'P1_001N']], left_on='STCOU', right_on='fips', how='left')
        miss = m[m.P001001.isna() | m.P1_001N.isna()]
        g = m.groupby('CBSA')[['P001001', 'P1_001N']].sum()
        g['chg'] = g.P1_001N / g.P001001 - 1
        g = g.sort_values('chg')
        hcb = cty[cty.STCOU == ST + CO].CBSA.iloc[0]
        names = cb[cb.LSAD.str.contains('Statistical Area')].set_index('CBSA').NAME
        rec(S, 'Number of areas (927)', 927, len(g), len(g) == 927, f'{len(miss)} county rows lacking a census count: {list(miss.STCOU)}')
        rec(S, 'Helena-West Helena area is Phillips County alone', 'yes', list(cty[cty.CBSA == hcb].STCOU), list(cty[cty.CBSA == hcb].STCOU) == [ST + CO])
        rec(S, '2010-2020 change ("lost 23.8%")', '-23.8%', f"{100*g.loc[hcb,'chg']:.2f}%", round(100 * g.loc[hcb, 'chg'], 1) == -23.8)
        rk = list(g.index).index(hcb) + 1
        rec(S, '2010-2020 rank ("largest share of any")', 1, rk, rk == 1, 'next: ' + '; '.join(f"{names.get(i, i)} {100*g.loc[i,'chg']:.1f}%" for i in g.index[1:3]))
        # 2000-2010 cross-check with census counts (post cites Census report for -17.7% and 2nd)
        p00 = num(df_api('https://api.census.gov/data/2000/dec/sf1?get=P001001&for=county:{}&in=state:{}'.format(CO, ST)), ['P001001'])
        c = 1 - g.loc[hcb, 'P001001'] / p00.P001001[0]
        info(S, '2000-2010 change, census counts (post cites report: -17.7%)', '-17.7%', f'-{100*c:.2f}%', 'own computation; rank 2nd taken from report, checked against report text separately')

    # ------------------------------------------------------------ Population estimates components
    if 'popest' in parts:
        S = 'Population estimates components'
        for fn, yrs, lab, post in [('co-est2009-alldata.csv', range(2000, 2010), '2000-2009', 6400), ('co-est2020-alldata.csv', range(2010, 2021), '2010-2020', 4700)]:
            d = pd.read_csv(DL / fn, dtype=str, encoding='latin-1')
            r = d[(d.STATE == ST) & (d.COUNTY == CO)].iloc[0]
            g = lambda p: sum(int(r[f'{p}{y}']) for y in yrs)
            nat, dom, intl = g('NATURALINC'), g('DOMESTICMIG'), g('INTERNATIONALMIG')
            rec(S, f'Natural increase positive, {lab}', '>0', f'births-deaths={nat:,} (births {g("BIRTHS"):,}, deaths {g("DEATHS"):,})', nat > 0)
            rec(S, f'Net domestic out-migration, {lab} ("about {post:,}")', f'{post:,}', f'{-dom:,}', round(-dom, -2) == post, f'international {intl:,}')

    # ------------------------------------------------------------ BEA
    if 'bea' in parts:
        S = 'BEA'
        def bea(zipname, member):
            z = zipfile.ZipFile(DL / zipname)
            name = [n for n in z.namelist() if member in n][0]
            d = pd.read_csv(z.open(name), dtype=str, encoding='latin-1')
            d['GeoFIPS'] = d.GeoFIPS.str.strip().str.strip('"')
            d['LineCode'] = pd.to_numeric(d.LineCode, errors='coerce')
            return d
        s = bea('CAEMP25S.zip', 'CAEMP25S_AR'); n = bea('CAEMP25N.zip', 'CAEMP25N_AR')
        def v(d, line, yr, fips=ST + CO):
            x = d[(d.GeoFIPS == fips) & (d.LineCode == line)][str(yr)].iloc[0]
            return x
        print('SIC lines 400/900:', s[(s.GeoFIPS == ST + CO) & s.LineCode.isin([10, 70, 400, 900])][['LineCode', 'Description']].values.tolist())
        print('NAICS lines 500/2000:', n[(n.GeoFIPS == ST + CO) & n.LineCode.isin([10, 70, 500, 2000])][['LineCode', 'Description']].values.tolist())
        checks = [(s, 70, 1969, 2980, 'farm 1969'), (s, 400, 1969, 2919, 'manufacturing 1969'), (s, 70, 2000, 711, 'farm 2000'), (s, 400, 2000, 1117, 'manufacturing 2000'),
                  (n, 70, 2022, 654, 'farm 2022'), (n, 500, 2022, 448, 'manufacturing 2022'), (s, 10, 1969, 13948, 'total 1969'), (n, 10, 2022, 7899, 'total 2022'),
                  (s, 900, 1969, 1677, 'government 1969'), (n, 2000, 2022, 1231, 'government 2022')]
        for d, line, yr, post, lab in checks:
            x = v(d, line, yr)
            rec(S, f'Jobs: {lab}', f'{post:,}', x, str(x).strip() == str(post))
        t0, t1 = int(v(s, 10, 1969)), int(v(n, 10, 2022))
        rec(S, 'All jobs drop 1969-2022 ("43%")', '43%', f'{100*(1-t1/t0):.1f}%', pct(1 - t1 / t0) == 43)
        gov = {y: v(s, 900, y) for y in range(1969, 2001)}
        g90 = {y: gov[y] for y in range(1990, 2000)}
        rec(S, 'Government jobs "about 2,200 in the 1990s"', '~2,200', f'1990s range {min(map(int,g90.values())):,}-{max(map(int,g90.values())):,}; peak {max(gov, key=lambda y:int(gov[y]))}: {max(map(int,gov.values())):,}',
            abs(max(map(int, g90.values())) - 2200) <= 100)
        # CAINC4
        z = zipfile.ZipFile(DL / 'CAINC4.zip')
        ci = pd.read_csv(z.open('CAINC4__ALL_AREAS_1969_2025.csv'), dtype=str, encoding='latin-1')
        ci['GeoFIPS'] = ci.GeoFIPS.str.strip().str.strip('"'); ci['LineCode'] = pd.to_numeric(ci.LineCode, errors='coerce')
        print(ci[(ci.GeoFIPS == ST + CO) & ci.LineCode.isin([10, 30, 47, 50])][['LineCode', 'Description']].values.tolist())
        def c(f, line, y):
            return float(ci[(ci.GeoFIPS == f) & (ci.LineCode == line)][str(y)].iloc[0])
        sh = lambda f, line, y: c(f, line, y) / c(f, 10, y)
        rec(S, 'Transfers share of personal income, Phillips 1969 ("15%")', '15%', f'{100*sh(ST+CO,47,1969):.1f}%', pct(sh(ST + CO, 47, 1969)) == 15)
        rec(S, 'Transfers share, Phillips 2025 ("45%")', '45%', f'{100*sh(ST+CO,47,2025):.1f}%', pct(sh(ST + CO, 47, 2025)) == 45)
        rec(S, 'Wages share, Phillips 1969 ("58%")', '58%', f'{100*sh(ST+CO,50,1969):.1f}%', pct(sh(ST + CO, 50, 1969)) == 58)
        rec(S, 'Wages share, Phillips 2025 ("31%")', '31%', f'{100*sh(ST+CO,50,2025):.1f}%', pct(sh(ST + CO, 50, 2025)) == 31)
        rec(S, 'Transfers share, U.S. 1969 ("8%")', '8%', f'{100*sh("00000",47,1969):.1f}%', pct(sh('00000', 47, 1969)) == 8)
        rec(S, 'Transfers share, U.S. 2025 ("19%")', '19%', f'{100*sh("00000",47,2025):.1f}%', pct(sh('00000', 47, 2025)) == 19)
        above = [y for y in range(1969, 2026) if c(ST + CO, 47, y) > c(ST + CO, 50, y)]
        first_cont = next(y for y in range(1969, 2026) if all(c(ST + CO, 47, z) > c(ST + CO, 50, z) for z in range(y, 2026)))
        rec(S, 'Transfers larger than wages "since 2007"', 2007, f'first year of unbroken run {first_cont}; all years above: {above}', first_cont == 2007 and min(above) == 2007)

    # ------------------------------------------------------------ CHR life expectancy
    if 'chr' in parts:
        S = 'County Health Rankings v147'
        d = pd.read_csv(DL / 'analytic_supplement_20260325.csv', dtype=str, low_memory=False)
        d['lexp'] = pd.to_numeric(d.v147_rawvalue, errors='coerce')
        us = d[d.fipscode == '00000'].lexp.iloc[0]; ar = d[d.fipscode == '05000'].lexp.iloc[0]
        cty = d[(d.countycode != '000') & d.lexp.notna()]
        ph = cty[cty.fipscode == ST + CO].lexp.iloc[0]
        rec(S, 'Phillips life expectancy (67.0)', '67.0', f'{ph:.3f}', round(ph, 1) == 67.0)
        rec(S, 'Arkansas (74.0)', '74.0', f'{ar:.3f}', round(ar, 1) == 74.0)
        rec(S, 'U.S. (77.6)', '77.6', f'{us:.3f}', round(us, 1) == 77.6)
        rec(S, 'Gap to U.S. (10.6 years)', '10.6', f'{us-ph:.3f} (rounded values: {round(us,1)-round(ph,1):.1f})', round(us - ph, 1) == 10.6 and round(round(us, 1) - round(ph, 1), 1) == 10.6)
        arc = cty[cty.statecode == ST]
        rec(S, 'Lowest of Arkansas counties', 'lowest of 75', f'rank {int((arc.lexp < ph).sum())+1} of {len(arc)}', (arc.lexp < ph).sum() == 0 and len(arc) == 75)
        rec(S, 'U.S. counties with a figure (3,066)', '3,066', f'{len(cty):,}', len(cty) == 3066)
        lower = int((cty.lexp < ph).sum())
        rec(S, 'Counties lower than Phillips (42)', 42, lower, lower == 42, f'ties at same value: {int((cty.lexp == ph).sum())-1}')

    # ------------------------------------------------------------ IHME PDF
    if 'ihme' in parts:
        S = 'IHME county profile 2015'
        from pypdf import PdfReader
        rd = PdfReader(str(DL / 'County_Report_Phillips_County_Arkansas.pdf'))
        txt = [p.extract_text() for p in rd.pages]
        (ROOT / 'analysis/spotlight/independent/helena/ihme_text.txt').write_text('\n\n=====PAGE=====\n\n'.join(txt))
        p1 = txt[0]
        print(p1[:3000])
        for needle, lab in [('74.8', 'women LE 2014 74.8'), ('67.6', 'men LE 2014 67.6'), ('3,142', '3,142 counties')]:
            ok = needle in p1 or needle in ''.join(txt)
            rec(S, lab, needle, 'found in PDF text' if ok else 'not found', ok)
        alltxt = '\n'.join(txt)
        for needle, lab in [('135.5', 'diabetes etc. mortality women 2014 135.5'), ('49.6', 'U.S. women 49.6')]:
            rec(S, lab, needle, 'found' if needle in alltxt else 'not found', needle in alltxt)

    # ------------------------------------------------------------ USALEEP
    if 'leep' in parts:
        S = 'USALEEP'
        le = pd.read_csv(DL / 'US_A.CSV', dtype=str)
        le.columns = [c.strip() for c in le.columns]
        print(le.columns.tolist())
        le['e0'] = pd.to_numeric(le['e(0)'], errors='coerce')
        le['geoid'] = le['Tract ID'].str.zfill(11)
        # 2010 population for every tract
        pops = []
        for st in sorted(le.geoid.str[:2].unique()):
            d = num(df_api(f'https://api.census.gov/data/2010/dec/sf1?get=P001001&for=tract:*&in=state:{st}'), ['P001001'])
            d['geoid'] = d.state + d.county + d.tract; pops.append(d[['geoid', 'P001001']])
        p = pd.concat(pops)
        m = le.merge(p, on='geoid')
        mine = m[m.geoid.isin([ST + CO + t for t in ['480300', '480400', '480500', '480600']])]
        print(mine[['geoid', 'e0', 'P001001']])
        cover = mine.P001001.sum() / p[p.geoid.isin([ST + CO + t for t in ['480300', '480400', '480500', '480600']])].P001001.sum()
        v = (mine.e0 * mine.P001001).sum() / mine.P001001.sum()
        rec(S, 'Tract life expectancy 2010-2015, four tracts (70.6)', '70.6', f'{v:.2f} (coverage {100*cover:.0f}%)', round(v, 1) == 70.6)
        usv = (m.e0 * m.P001001).sum() / m.P001001.sum()
        rec(S, 'U.S. life expectancy in table (78.7)', '78.7', f'{usv:.2f} (pop-weighted mean of all USALEEP tracts)', round(usv, 1) == 78.7)

    # ------------------------------------------------------------ PLACES
    if 'places' in parts:
        S = 'CDC PLACES 2025'
        ms = {'GHLTH': (39, 20), 'DIABETES': (23, 12), 'BPHIGH': (57, 34), 'MHLTH': (22, 17)}
        ids = ",".join(f"'{ST+CO+t}'" for t in ['480300', '480400', '480500', '480600'])
        r = requests.get('https://data.cdc.gov/resource/cwsq-ngmh.json', params={
            '$where': f"locationname in ({ids}) and datavaluetypeid='CrdPrv' and measureid in ('GHLTH','DIABETES','BPHIGH','MHLTH')", '$limit': 100}, timeout=120)
        d = pd.DataFrame(r.json())
        d['v'] = pd.to_numeric(d.data_value); d['w'] = pd.to_numeric(d.totalpop18plus)
        r2 = requests.get('https://data.cdc.gov/resource/cwsq-ngmh.json', params={
            '$select': 'measureid, sum(data_value*totalpop18plus) as s, sum(totalpop18plus) as w, count(*) as n',
            '$where': "measureid in ('GHLTH','DIABETES','BPHIGH','MHLTH') and datavaluetypeid='CrdPrv'", '$group': 'measureid'}, timeout=120)
        u = pd.DataFrame(r2.json()); u[['s', 'w']] = u[['s', 'w']].astype(float); u = u.set_index('measureid')
        for mid, (pv, uv) in ms.items():
            x = d[d.measureid == mid]
            assert len(x) == 4
            t = (x.v * x.w).sum() / x.w.sum(); us = u.loc[mid, 's'] / u.loc[mid, 'w']
            rec(S, f'{mid} four tracts', f'{pv}%', f'{t:.2f}%', round(t) == pv, f"years {sorted(x.year.unique())}")
            rec(S, f'{mid} U.S. (adult-weighted, all tracts)', f'{uv}%', f'{us:.2f}%', round(us) == uv, f"n={u.loc[mid,'n']}")

    # ------------------------------------------------------------ Map distances
    if 'map' in parts:
        S = 'Locator map'
        import geopandas as gpd
        a = gpd.read_file(f'zip://{DL}/cb_2020_05_place_500k.zip'); b = gpd.read_file(f'zip://{DL}/cb_2020_28_place_500k.zip')
        pl = pd.concat([a, b]).to_crs(26915)
        cen = lambda nm: pl[pl.NAME == nm].geometry.centroid.iloc[0]
        h, e, c = cen('Helena-West Helena'), cen('Elaine'), cen('Clarksdale')
        de = h.distance(e) / 1609.344; dc = h.distance(c) / 1609.344
        import math as _m
        ang = _m.degrees(_m.atan2(e.y - h.y, e.x - h.x))
        rec(S, 'Elaine "about 20 miles to the southwest"', '~20 mi SW', f'{de:.1f} mi, bearing angle {ang:.0f} deg from east', abs(de - 20) <= 2.5 and -170 < ang < -100)
        rec(S, 'Clarksdale "about 23 miles east"', '~23 mi E', f'{dc:.1f} mi', abs(dc - 23) <= 1.5)
