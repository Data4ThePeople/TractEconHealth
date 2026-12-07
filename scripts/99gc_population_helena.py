"""Population loss for Phillips County, AR (Helena-West Helena and Elaine, R030): ranks and components of change.

1. County loss since 1950, ranked among U.S. counties: 1950 census (NBER copy of the Census Bureau cencounts file) to the
   2020 census (Census API, data/raw/county_pop/county_pop_2000_2020.csv). Counties present in both files only; counties
   created or merged since 1950 drop out. Ranked by percent change (1 = largest loss).
2. Components of change from Census Bureau population estimates, summed over the yearly columns:
   vintage 2009 (co-est2009-alldata.csv; July 2000 to July 2009 steps, plus April-July 2000) and
   vintage 2020 (co-est2020-alldata.csv; April 2010 to July 2020). Births, deaths, natural increase, net domestic
   migration, net international migration, residual.
3. Metro and micro area change, ranked: cbsa-est2009-alldata.csv (Census 2000 to the July 2009 estimate) and
   cbsa-est2020-alldata.csv (Census 2010 to the July 2020 estimate), CBSA totals only (no counties or divisions).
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

# 3. metro and micro area ranks
for tag, f, p0, p1 in (("2000_2009", "cbsa-est2009-alldata.csv", "CENSUS2000POP", "POPESTIMATE2009"),
                       ("2010_2020", "cbsa-est2020-alldata.csv", "CENSUS2010POP", "POPESTIMATE2020")):
    x = pd.read_csv(P / f, encoding="latin1", dtype=str)
    x = x[x.MDIV.isna() & x.STCOU.isna()].copy()
    x["p0"] = pd.to_numeric(x[p0], errors="coerce"); x["p1"] = pd.to_numeric(x[p1], errors="coerce")
    x["chg"] = 100 * (x.p1 / x.p0 - 1); x["rank"] = x.chg.rank(method="min")
    h = x[x.NAME.str.startswith("Helena-West Helena", na=False)].iloc[0]
    add(f"cbsa_{tag}_name", h.NAME); add(f"cbsa_{tag}_chg_pct", round(h.chg, 2))
    add(f"cbsa_{tag}_rank", int(h["rank"]), f"of {len(x)} metro and micro areas (1 = largest percent loss); {f}, {p0} to {p1}")
    add(f"cbsa_{tag}_next", f"{x.sort_values('chg').iloc[1].NAME} {x.sort_values('chg').iloc[1].chg:.2f}%" if h["rank"] == 1 else
        f"{x.sort_values('chg').iloc[0].NAME} {x.sort_values('chg').iloc[0].chg:.2f}%")

pd.DataFrame(rows).to_csv(A / "population_helena.csv", index=False)
