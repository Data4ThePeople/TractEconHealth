"""Chart and figures: the unemployment rate in Martinsville and Henry County fell after 2009 while the number of people
working did not recover (Eric's question, 2026-12-07).

Data: analysis/spotlight/unemployment_martinsville.csv (scripts/99ha_unemployment_martinsville.py; BLS LAUS annual
averages). Martinsville city and Henry County are summed. We do not use the city alone: from 2015 to 2016 the city's
share of the two places' employed residents jumps from 18.9% to 22.2% while their total moves smoothly, so the yearly
split between city and county is not consistent. The rate here is our sum of unemployed over our sum of labor force.
U.S. rate: BLS series LNU04000000, annual average.
Outputs: analysis/spotlight/labor_martinsville.csv; posts/spotlight-martinsville-henry/images/05-unemployment.png
"""
import sys
from pathlib import Path
import pandas as pd, matplotlib.pyplot as plt
sys.path.insert(0, str(Path(__file__).parent))
from common import ROOT
from plot_style import use_house_style, titleblock, credit, INK, INK_DIM, GRID, BLUE, MAGENTA

D = pd.read_csv(ROOT / "analysis/spotlight/unemployment_martinsville.csv")
C = D[D.area.isin(["Martinsville", "Henry County"])].groupby("year")[["unemployed", "employed", "labor_force"]].sum()
C["rate"] = 100 * C.unemployed / C.labor_force
C["us_rate"] = D[D.area == "United States"].set_index("year").rate
city = D[D.area == "Martinsville"].set_index("year")
C["city_rate"] = city.rate; C["city_share_employed"] = 100 * city.employed / C.employed
C.to_csv(ROOT / "analysis/spotlight/labor_martinsville.csv")

use_house_style()
fig, (a1, a2) = plt.subplots(2, 1, figsize=(10, 8.4), sharex=True, gridspec_kw=dict(hspace=0.28))
fig.subplots_adjust(top=0.84, bottom=0.08, left=0.1, right=0.8)
a1.plot(C.index, C.rate, color=MAGENTA, lw=2.4); a1.plot(C.index, C.us_rate, color=INK_DIM, lw=1.6, ls="--")
for y in (2009,):
    a1.annotate(f"{C.rate[y]:.1f}%", (y, C.rate[y]), xytext=(0, 8), textcoords="offset points", ha="center", color=MAGENTA, fontsize=10)
a1.annotate(f"Martinsville and\nHenry County {C.rate[2025]:.1f}%", (2025, C.rate[2025]), xytext=(14, 6), textcoords="offset points", va="center", color=MAGENTA, fontsize=10)
a1.annotate(f"United States {C.us_rate.dropna().iloc[-1]:.1f}%", (2025, C.us_rate.dropna().iloc[-1]), xytext=(14, -12), textcoords="offset points", va="center", color=INK_DIM, fontsize=10)
a1.set_ylim(0, 18); a1.yaxis.set_major_formatter(lambda v, _: f"{v:.0f}%"); a1.set_title("Unemployment rate", loc="left", color=INK, fontsize=11.5)
a2.plot(C.index, C.labor_force, color=BLUE, lw=2.4); a2.plot(C.index, C.employed, color=INK, lw=2.4)
for col, c, lab, off in (("labor_force", BLUE, "Working or looking\n(labor force)", 12), ("employed", INK, "Working", -12)):
    a2.annotate(f"{lab}\n{C[col][2025]:,.0f}", (2025, C[col][2025]), xytext=(14, off), textcoords="offset points", va="center", color=c, fontsize=10)
    for y in (1990, 2009):
        a2.annotate(f"{C[col][y]:,.0f}", (y, C[col][y]), xytext=(0, 8 if col == "labor_force" else -16), textcoords="offset points",
                    ha="left" if y == 1990 else "center", color=c, fontsize=9.5)
a2.set_ylim(0, 45000); a2.yaxis.set_major_formatter(lambda v, _: f"{v:,.0f}"); a2.set_title("People", loc="left", color=INK, fontsize=11.5)
for a in (a1, a2):
    a.grid(axis="y", color=GRID, lw=0.6); a.axvline(2009, color=GRID, lw=1, ls=":"); a.set_xlim(1990, 2025)
titleblock(fig, "Unemployment fell after 2009, but fewer people were working",
           "Martinsville and Henry County combined, yearly averages, by where people live. People who stop looking\n"
           "for work, or move away, drop out of the labor force and out of the unemployment rate.")
credit(fig, "Source: U.S. Bureau of Labor Statistics, Local Area Unemployment Statistics (Martinsville city and Henry County, summed); U.S. rate LNU04000000.")
fig.savefig(ROOT / "posts/spotlight-martinsville-henry/images/old-style/05-unemployment.png"); plt.close(fig)

if __name__ == "__main__":
    print(C.loc[[1990, 1997, 2000, 2007, 2009, 2010, 2015, 2019, 2024, 2025]].round(1).to_string())
    for a, b in ((2009, 2025), (1990, 2025), (1990, 2009)):
        d = C.loc[b] - C.loc[a]
        print(a, b, {k: round(d[k]) for k in ("unemployed", "employed", "labor_force")},
              {k: round(100 * (C.loc[b, k] / C.loc[a, k] - 1), 1) for k in ("employed", "labor_force")})
    print("city 2009 rate", C.city_rate[2009], "city 1997", C.city_rate[1997], "peak combined", C.rate.idxmax(), round(C.rate.max(), 1))
