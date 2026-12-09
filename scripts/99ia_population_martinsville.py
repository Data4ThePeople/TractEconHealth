"""Population of Martinsville and Henry County, VA, 1900-2020, and components of change, 2000s and 2010s.

Martinsville became an independent city, counted apart from Henry County, starting with the 1930 census (the NBER
copy of the Census Bureau county file has no Martinsville city row before 1930). Before then the town was inside Henry
County's count. So the two are summed for every year: the total covers the same land throughout.
Counts: Census decennial counts, 1900-1990 (NBER cencounts.csv) and 2000-2020 (county_pop_2000_2020.csv, Census API).
Components of change: Census Bureau population estimates, vintage 2009 (co-est2009-alldata.csv, yearly columns
2000-2009) and vintage 2020 (co-est2020-alldata.csv, yearly columns 2010-2020), counties 51089 and 51690 summed:
births, deaths, natural increase, net domestic migration, net international migration.
Outputs: analysis/spotlight/population_martinsville.csv (year, henry, martinsville, total) and
analysis/spotlight/components_martinsville.csv; posts/spotlight-martinsville-henry/images/01b-county-population.png
"""
import sys
from pathlib import Path
import pandas as pd, matplotlib.pyplot as plt
sys.path.insert(0, str(Path(__file__).parent))
from common import ROOT, RAW
from plot_style import use_house_style, titleblock, credit, INK, INK_DIM, GRID, BLUE, SURFACE

c = pd.read_csv(RAW / "county_pop" / "cencounts.csv", dtype={"fips": str}, na_values=".").set_index("fips")
rows = {}
for y in range(1900, 1991, 10):
    rows[y] = dict(henry=c.loc["51089", f"pop{y}"], martinsville=c.loc["51690", f"pop{y}"])
e = pd.read_csv(RAW / "county_pop" / "county_pop_2000_2020.csv", dtype={"fips": str}); e["fips"] = e.fips.str.zfill(5)
for y in (2000, 2010, 2020):
    q = e[e.year == y].set_index("fips")["pop"]; rows[y] = dict(henry=q["51089"], martinsville=q["51690"])
P = pd.DataFrame(rows).T; P.index.name = "year"; P["total"] = P.henry + P.martinsville.fillna(0)
P.to_csv(ROOT / "analysis/spotlight/population_martinsville.csv")

comp = []
for tag, f, yrs in (("2000s", "co-est2009-alldata.csv", range(2000, 2010)), ("2010s", "co-est2020-alldata.csv", range(2010, 2021))):
    x = pd.read_csv(RAW / "popest" / f, encoding="latin1", dtype={"STATE": str, "COUNTY": str})
    x = x[(x.STATE.str.zfill(2) == "51") & x.COUNTY.str.zfill(3).isin(["089", "690"])]
    assert len(x) == 2
    s = lambda k: int(sum(x[f"{k}{y}"].sum() for y in yrs))
    comp.append(dict(decade=tag, births=s("BIRTHS"), deaths=s("DEATHS"), natural=s("NATURALINC"), domestic=s("DOMESTICMIG"),
                     international=s("INTERNATIONALMIG"), change=s("NPOPCHG_")))
C = pd.DataFrame(comp); C.to_csv(ROOT / "analysis/spotlight/components_martinsville.csv", index=False)

use_house_style()
pk = int(P.total.idxmax())
fig, ax = plt.subplots(figsize=(10, 5.8)); fig.subplots_adjust(top=0.8, bottom=0.12, left=0.09, right=0.95)
ax.plot(P.index, P.total, color=BLUE, lw=2.4, marker="o", ms=6, mec=SURFACE, mew=1.5)
for y in (1900, 1950, pk, 2020):
    ax.annotate(f"{P.total[y]:,.0f}", (y, P.total[y]), xytext=(0, 10), textcoords="offset points", ha="center", color=INK, fontsize=10)
ax.set_ylim(0, 90000); ax.yaxis.set_major_formatter(lambda v, _: f"{v:,.0f}"); ax.grid(axis="y", color=GRID, lw=0.6)
ax.set_xticks(range(1900, 2021, 20))
titleblock(fig, f"Martinsville and Henry County peaked at {P.total[pk]:,.0f} people in {pk}",
           "People counted in each census, 1900-2020, Martinsville city and Henry County together.")
credit(fig, "Source: U.S. Census Bureau decennial census county counts (1900-1990 file via NBER; 2000-2020 Census API).")
fig.savefig(ROOT / "posts/spotlight-martinsville-henry/images/old-style/01b-county-population.png"); plt.close(fig)

if __name__ == "__main__":
    print(P.to_string()); print(C.to_string(index=False))
    print(f"peak {pk} {P.total[pk]:,.0f}; 2020 {P.total[2020]:,.0f}; change {100 * (P.total[2020] / P.total[pk] - 1):.1f}%")
