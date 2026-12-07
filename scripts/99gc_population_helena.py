"""Population loss for Phillips County, AR (Helena-West Helena and Elaine, R030): ranks and components of change.

1. County loss since 1950, ranked among U.S. counties: 1950 census (NBER copy of the Census Bureau cencounts file) to the
   2020 census (Census API, data/raw/county_pop/county_pop_2000_2020.csv). Counties present in both files only; counties
   created or merged since 1950 drop out. Ranked by percent change (1 = largest loss).
2. Components of change from Census Bureau population estimates, summed over the yearly columns:
   vintage 2009 (co-est2009-alldata.csv; July 2000 to July 2009 steps, plus April-July 2000) and
   vintage 2020 (co-est2020-alldata.csv; April 2010 to July 2020). Births, deaths, natural increase, net domestic
   migration, net international migration, residual.
3. Metro and micro area change, ranked, census to census: 2000-2010 and 2010-2020, each area's counties taken from
   cbsa-est2020-alldata.csv (2020 delineation for both decades), populations from county_pop_2000_2020.csv.
Inputs: data/raw/county_pop/, data/raw/popest/ (www2.census.gov/programs-surveys/popest/datasets/...)
Output: analysis/spotlight/population_helena.csv (measure, value, note)
"""
import sys
from pathlib import Path
import pandas as pd
sys.path.insert(0, str(Path(__file__).parent))
from common import ROOT, RAW

A = ROOT / "analysis/spotlight"; P = RAW / "popest"; FIPS = "05107"
rows = []
def add(m, v, note=""): rows.append(dict(measure=m, value=v, note=note)); print(f"{m}: {v}  {note}")

# 1. 1950-2020 county loss rank
c = pd.read_csv(RAW / "county_pop" / "cencounts.csv", dtype=str); c["fips"] = c.fips.str.zfill(5)
c = c[~c.fips.str.endswith("000")]
c50 = pd.to_numeric(c.set_index("fips").pop1950, errors="coerce")
e = pd.read_csv(RAW / "county_pop" / "county_pop_2000_2020.csv", dtype={"fips": str}); e["fips"] = e.fips.str.zfill(5)
c20 = e[e.year == 2020].set_index("fips")["pop"].astype(float)
d = pd.DataFrame({"p1950": c50, "p2020": c20}).dropna(); d = d[d.p1950 > 0]
d["chg"] = 100 * (d.p2020 / d.p1950 - 1); d["rank"] = d.chg.rank(method="min")
add("phillips_pop_1950", int(d.loc[FIPS, "p1950"])); add("phillips_pop_2020", int(d.loc[FIPS, "p2020"]))
add("phillips_chg_1950_2020_pct", round(d.loc[FIPS, "chg"], 1))
add("phillips_rank_loss_1950_2020", int(d.loc[FIPS, "rank"]), f"of {len(d)} counties in both files (1 = largest percent loss)")
add("counties_lost_half_or_more_1950_2020", int((d.chg <= -50).sum()))
ar = d[d.index.str[:2] == "05"]
add("phillips_rank_loss_in_arkansas", int(ar.chg.rank(method="min").loc[FIPS]), f"of {len(ar)} Arkansas counties")

# 2. components of change
def comp(f, yrs, extra=""):
    x = pd.read_csv(P / f, encoding="latin1", dtype={"STATE": str, "COUNTY": str})
    x = x[(x.STATE.str.zfill(2) + x.COUNTY.str.zfill(3)) == FIPS].iloc[0]
    s = lambda k: int(sum(x[f"{k}{y}"] for y in yrs))
    return dict(births=s("BIRTHS"), deaths=s("DEATHS"), natural=s("NATURALINC"), domestic=s("DOMESTICMIG"),
                international=s("INTERNATIONALMIG"), residual=s("RESIDUAL"), change=s("NPOPCHG_"))
for tag, f, yrs, base, end in (("2000s", "co-est2009-alldata.csv", range(2000, 2010), "ESTIMATESBASE2000", "POPESTIMATE2009"),
                               ("2010s", "co-est2020-alldata.csv", range(2010, 2021), "ESTIMATESBASE2010", "POPESTIMATE2020")):
    k = comp(f, yrs)
    for m, v in k.items(): add(f"components_{tag}_{m}", v, f"{f}, sum of yearly columns {yrs.start}-{yrs.stop - 1}")

# 3. metro and micro area ranks, census count to census count. Each area is its counties in the 2020 estimates file's
# delineation (the 2009 file lists counties for metro areas only), summed from the county census counts. The Census
# Bureau's own 2000-2010 ranking (C2010SR-01, Table 2.3) used the 2009 delineation.
# Census estimates are not used: from 2000 to the July 2009 estimate they show a 20.9% loss for Helena-West Helena,
# but the 2010 census count shows 17.7%, second to Greenville, Miss. (Census report C2010SR-01, Table 2.3).
cp = e.pivot_table(index="fips", columns="year", values="pop")
for tag, f, yrs in (("2000_2010", "cbsa-est2020-alldata.csv", (2000, 2010)), ("2010_2020", "cbsa-est2020-alldata.csv", (2010, 2020))):
    x = pd.read_csv(P / f, encoding="latin1", dtype=str)
    names = x[x.STCOU.isna() & x.MDIV.isna()].drop_duplicates("CBSA").set_index("CBSA").NAME
    m = x[x.STCOU.notna()][["CBSA", "STCOU"]].drop_duplicates().join(cp[list(yrs)], on="STCOU")
    g = m.groupby("CBSA")[list(yrs)].sum(min_count=1).dropna()
    g["chg"] = 100 * (g[yrs[1]] / g[yrs[0]] - 1); g["rank"] = g.chg.rank(method="min"); g["name"] = names; g = g.sort_values("chg")
    h = g[g.name.str.startswith("Helena-West Helena", na=False)].iloc[0]
    add(f"cbsa_{tag}_chg_pct", round(h.chg, 1), f"{int(h[yrs[0]])} to {int(h[yrs[1]])}, census counts")
    add(f"cbsa_{tag}_rank", int(h["rank"]), f"of {len(g)} metro and micro areas with census counts for both years (1 = largest percent loss)")
    add(f"cbsa_{tag}_top3", "; ".join(f"{r.name} {r.chg:.1f}%" for r in g.head(3).itertuples()))

pd.DataFrame(rows).to_csv(A / "population_helena.csv", index=False)
