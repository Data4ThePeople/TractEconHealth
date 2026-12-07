"""McDowell County (R007): the national steel and coke series behind the county's coal (2026-12-06).

Eric's question: why did U.S. Steel stop needing McDowell's low-volatile Pocahontas coking coal?
This script builds the national data. The reasons come from sources that state them (see DATASETS.md).

Inputs (raw copies kept in data/raw):
- USGS, Iron and Steel Statistics (Data Series 140, last modified June 29, 2023), data/raw/usgs/ds140-iron-steel-2021.xlsx.
  Sheet "Steel": raw steel production, imports, apparent consumption (metric tons).
  Sheet "Pig Iron": primary production (metric tons). Pig iron is made in blast furnaces, which burn coke.
- EIA, Monthly Energy Review table 6.2, coal consumption by sector (thousand short tons), annual rows (YYYY13),
  data/raw/eia/MER_T06.02.csv. CLKCPUS = coal consumed at coke plants; CLEIPUS = electric power sector.

Outputs: analysis/spotlight/steel_coke_us.csv; posts/spotlight-mcdowell-county/images/02b-coke-coal.png
"""
import sys
from pathlib import Path
import pandas as pd, matplotlib.pyplot as plt
sys.path.insert(0, str(Path(__file__).parent))
from common import ROOT, RAW
from plot_style import use_house_style, titleblock, credit, INK, INK_DIM, GRID, BLUE, YELLOW, SURFACE

A = ROOT / "analysis/spotlight"; OUT = ROOT / "posts/spotlight-mcdowell-county/images"


def usgs(sheet):
    d = pd.read_excel(RAW / "usgs/ds140-iron-steel-2021.xlsx", sheet, header=5)
    d = d[pd.to_numeric(d["Year"], errors="coerce").notna()].copy(); d["Year"] = d["Year"].astype(int)
    return d.set_index("Year")


st = usgs("Steel"); pi = usgs("Pig Iron")
e = pd.read_csv(RAW / "eia/MER_T06.02.csv")
e = e[e.YYYYMM.astype(str).str.endswith("13")].copy(); e["year"] = e.YYYYMM // 100
e["v"] = pd.to_numeric(e.Value, errors="coerce")
ep = e.pivot(index="year", columns="MSN", values="v")

D = pd.DataFrame(index=range(1950, 2021))
D["raw_steel_mt"] = st["Raw steel production"].reindex(D.index)
D["steel_imports_mt"] = st["Imports"].reindex(D.index)
D["steel_apparent_consumption_mt"] = st["Apparent consumption"].reindex(D.index)
D["imports_pct_of_consumption"] = 100 * D.steel_imports_mt / D.steel_apparent_consumption_mt
D["pig_iron_mt"] = pi["Primary production"].reindex(D.index)
D["coal_coke_plants_kst"] = ep["CLKCPUS"].reindex(D.index)
D["coal_electric_power_kst"] = ep["CLEIPUS"].reindex(D.index)
D.index.name = "year"
D.to_csv(A / "steel_coke_us.csv")

for y in (1950, 1955, 1969, 1973, 1980, 1982, 1990, 2000, 2020):
    r = D.loc[y]
    print(y, f"steel {r.raw_steel_mt/1e6:.1f}Mt", f"imports {r.imports_pct_of_consumption:.1f}%", f"pig {r.pig_iron_mt/1e6:.1f}Mt",
          f"coke-plant coal {r.coal_coke_plants_kst/1e3:.1f}M st", f"power coal {r.coal_electric_power_kst/1e3:.1f}M st")

# chart: two panels, each on its own scale. Top: coal used to make coke. Bottom: coal burned for electricity.
use_house_style()
fig, (a1, a2) = plt.subplots(2, 1, figsize=(10, 8.4), sharex=True)
fig.subplots_adjust(left=0.1, right=0.95, top=0.76, bottom=0.1, hspace=0.34)
for a, col, c, ttl, top, yrs in ((a1, "coal_coke_plants_kst", YELLOW, "Coal used to make coke for steel", 130, (1950, 1973, 1982, 2000, 2020)),
                                  (a2, "coal_electric_power_kst", BLUE, "Coal burned to make electricity", 1250, (1950, 1973, 1982, 2007, 2020))):
    s = D[col] / 1e3
    a.plot(s.index, s.values, color=c, lw=2)
    for y in yrs:
        a.plot([y], [s[y]], "o", ms=6, color=c, mec=SURFACE, mew=1.5)
        a.annotate(f"{s[y]:,.0f}M\n{y}", (y, s[y]), xytext=(0, 9), textcoords="offset points", ha="center", color=INK, fontsize=9.5)
    a.set_ylim(0, top); a.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:,.0f}M"))
    a.grid(axis="y", color=GRID, linewidth=0.6); a.tick_params(length=0)
    for sp in ("left", "bottom"): a.spines[sp].set_color(GRID)
    a.set_title(ttl + ", millions of short tons", loc="left", color=INK, fontsize=11.5, pad=8)
a2.set_xlim(1946, 2024)
titleblock(fig, "From 1973 to 1982, coal used for steel fell 57%. Coal for power kept rising until 2007.",
           "U.S. coal use, 1950 to 2020. Coke is made from metallurgical coal like McDowell's and burned in blast furnaces\n"
           "to make iron for steel. Each panel has its own scale. Labels show selected years.")
credit(fig, "Source: U.S. Energy Information Administration, Monthly Energy Review, table 6.2 (coal consumption by sector).")
fig.savefig(OUT / "02b-coke-coal.png"); plt.close(fig)
print("ok")
