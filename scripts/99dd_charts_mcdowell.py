"""McDowell County story-first charts (2026-12-06). Inputs from scripts/99da and 99db.

02-coal-jobs.png     two panels: coal tons (state records, 1950-2008); mining jobs (BEA, 1969-2022, SIC/NAICS not spliced)
03-income.png        share of personal income from wages and salaries, and from government transfer payments,
                     McDowell County 1969-2025, with the U.S. transfer share dashed
04-medicaid.png      Medicaid or other means-tested coverage, ages 19 to 64: five tracts, county, West Virginia, U.S.
"""
import sys
from pathlib import Path
import pandas as pd, matplotlib.pyplot as plt
sys.path.insert(0, str(Path(__file__).parent))
from common import ROOT
from plot_style import use_house_style, titleblock, credit, INK, INK_DIM, GRID, BLUE, MAGENTA, YELLOW, SURFACE, MUTED

use_house_style(); OUT = ROOT / "posts/spotlight-mcdowell-county/images"; A = ROOT / "analysis/spotlight"
C = pd.read_csv(A / "coal_jobs_mcdowell.csv").set_index("year")
I = pd.read_csv(A / "income_sources_mcdowell.csv")
K = pd.read_csv(A / "care_mcdowell.csv")


def style(a):
    a.grid(axis="y", color=GRID, linewidth=0.6); a.tick_params(length=0)
    for sp in ("left", "bottom"): a.spines[sp].set_color(GRID)


def lab(a, x, y, txt, dy=9, ha="center"):
    a.plot([x], [y], "o", ms=6, color=a.lines[-1].get_color(), mec=SURFACE, mew=1.5)
    a.annotate(txt, (x, y), xytext=(0, dy), textcoords="offset points", ha=ha, color=INK, fontsize=9.5)


# 02: coal and mining jobs
fig, (a1, a2) = plt.subplots(2, 1, figsize=(10, 8.4), sharex=True)
fig.subplots_adjust(left=0.1, right=0.95, top=0.75, bottom=0.1, hspace=0.32)
t = C.coal_tons.loc[1950:2008] / 1e6
a1.plot(t.index, t.values, color=YELLOW, lw=2)
for y in (1950, 1980, 1990, 2008): lab(a1, y, t[y], f"{t[y]:.1f}M\n{y}")
a1.set_ylim(0, 30); a1.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:.0f}M")); style(a1)
a1.set_title("Coal mined, in tons (the state series we use ends in 2008)", loc="left", color=INK, fontsize=11.5, pad=8)
for sysname in ("SIC", "NAICS"):
    j = C[C.industry_system == sysname].mining_jobs  # keep NaN so withheld years show as gaps
    a2.plot(j.index, j.values, color=BLUE, lw=2); a2.plot(j.index, j.values, "o", ms=2.5, color=BLUE)
j = C.mining_jobs
for y in (1969, 1976, 1980, 1990, 2022): lab(a2, y, j[y], f"{j[y]:,.0f}\n{y}")
a2.annotate("Gap: industry codes changed in 2001,\nand some years are withheld", (2008, 2600), color=INK_DIM, fontsize=8.5, ha="center")
a2.set_ylim(0, 12000); a2.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:,.0f}")); style(a2)
a2.set_title("Mining jobs in the county, counting the self-employed", loc="left", color=INK, fontsize=11.5, pad=8)
a2.set_xlim(1946, 2026)
titleblock(fig, "From 1980 to 1990, coal output fell 21%. Mining jobs fell 78%.",
           "McDowell County, West Virginia. Coal is the sum of mine-level state records, which miss some mines, so the\n"
           "totals are a floor. A newer state file for 2009 on counts mines differently, so it is not joined.\n"
           "Jobs are located in the county. Labels show selected years, including the 1976 job peak.")
credit(fig, "Source: West Virginia Office of Miners' Health, Safety and Training, coal production 1883-2008;\n"
            "U.S. Bureau of Economic Analysis, tables CAEMP25S and CAEMP25N.")
fig.savefig(OUT / "02-coal-jobs.png"); plt.close(fig)

# 03: income sources
fig, ax = plt.subplots(figsize=(10, 6.4)); fig.subplots_adjust(left=0.08, right=0.83, top=0.74, bottom=0.12)
m = I[I.area == "McDowell County"].set_index("year"); us = I[I.area == "United States"].set_index("year")
for col, c, nm in (("wages_pct", YELLOW, "Wages and salaries\nfrom jobs in the county"), ("transfers_pct", BLUE, "Government\npayments to people")):
    s = m[col]; ax.plot(s.index, s.values, color=c, lw=2)
    for y in (1969, 1981, 1989, 2025): lab(ax, y, s[y], f"{s[y]:.0f}%", dy=9 if col == "transfers_pct" or y != 1989 else -17)
    ax.annotate(nm, (2025, s[2025]), xytext=(12, 0), textcoords="offset points", va="center", color=c, fontsize=10, annotation_clip=False)
s = us.transfers_pct; ax.plot(s.index, s.values, color=INK_DIM, lw=1.5, ls="--")
ax.annotate(f"U.S. government\npayments, {s[2025]:.0f}%", (2025, s[2025]), xytext=(12, 0), textcoords="offset points", va="center", color=INK_DIM, fontsize=10, annotation_clip=False)
ax.set_ylim(0, 85); ax.set_xlim(1966, 2027); ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:.0f}%")); style(ax)
titleblock(fig, "In the 1980s, government payments passed wages in McDowell's income",
           "Share of all personal income in McDowell County, 1969 to 2025. Government payments to people include\n"
           "Social Security, Medicare, Medicaid, disability, food aid and other benefits. Labels show 1969, 1981, 1989 and 2025.")
credit(fig, "Source: U.S. Bureau of Economic Analysis, table CAINC4 (personal income by major component).")
fig.savefig(OUT / "03-income.png"); plt.close(fig)

# 04: Medicaid, ages 19-64
fig, ax = plt.subplots(figsize=(10, 5.2)); fig.subplots_adjust(left=0.22, right=0.95, top=0.7, bottom=0.14)
order = ["Five tracts", "McDowell County", "West Virginia", "United States"]
v = K[K.measure == "medicaid_19_64_pct"].set_index("area").pct.reindex(order)
cols = [MAGENTA, MAGENTA, INK_DIM, INK_DIM]
ax.barh(range(4), v.values, color=cols, height=0.6)
for i, x in enumerate(v.values): ax.annotate(f"{x:.0f}%", (x, i), xytext=(6, 0), textcoords="offset points", va="center", color=INK, fontsize=11)
ax.set_yticks(range(4)); ax.set_yticklabels(["The five tracts", "McDowell County", "West Virginia", "United States"], color=INK, fontsize=11)
ax.invert_yaxis(); ax.set_xlim(0, 70); ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:.0f}%"))
ax.grid(axis="x", color=GRID, linewidth=0.6); ax.set_axisbelow(True); ax.tick_params(length=0)
for sp in ("left", "bottom"): ax.spines[sp].set_color(GRID)
moe = K[(K.measure == "medicaid_19_64_pct") & (K.area == "Five tracts")].moe_pts.iloc[0]
titleblock(fig, "About half of working-age adults here are on Medicaid",
           "Share of people ages 19 to 64 with Medicaid or other public coverage based on income, 2020-2024.\n"
           f"The five tracts' figure has a margin of error of about {moe:.0f} points.")
credit(fig, "Source: Census Bureau, American Community Survey 2020-2024, table C27007.")
fig.savefig(OUT / "04-medicaid.png"); plt.close(fig)
print("ok")
