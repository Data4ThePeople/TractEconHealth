"""Clarksdale story-first charts (2026-12-06). Inputs from scripts/99bb_land_jobs_race_clarksdale.py.

01c-population-race.png   Coahoma County residents by race, every census 1900-2020, with 1944 and 1949 marked
01d-farms-croppers.png    farms and sharecropper farms in Coahoma County, 1900-1950
05-land-jobs.png          two panels, 1969-2022: crop sales in 2022 dollars; farm jobs
06-jobs-industry.png      jobs in farming, manufacturing and government, 1969-2000 (SIC) and 2001-2022 (NAICS), not spliced
"""
import sys
from pathlib import Path
import pandas as pd, matplotlib.pyplot as plt
sys.path.insert(0, str(Path(__file__).parent))
from common import ROOT
from plot_style import use_house_style, titleblock, credit, INK, INK_DIM, GRID, BLUE, MAGENTA, YELLOW, SURFACE, MUTED

use_house_style(); OUT = ROOT / "posts/spotlight-clarksdale/images"; A = ROOT / "analysis/spotlight"
L = pd.read_csv(A / "land_jobs_clarksdale.csv").set_index("year")
F = pd.read_csv(A / "farms_tenure_clarksdale.csv").set_index("year")
RC = pd.read_csv(A / "race_county_clarksdale.csv").set_index("year")
E = pd.read_csv(A / "industry_jobs_clarksdale.csv")


def style(a):
    a.grid(axis="y", color=GRID, linewidth=0.6); a.tick_params(length=0)
    for sp in ("left", "bottom"): a.spines[sp].set_color(GRID)


# 01c: population by race
fig, ax = plt.subplots(figsize=(10, 6.4)); fig.subplots_adjust(left=0.09, right=0.86, top=0.72, bottom=0.12)
for x, lab in ((1944, "1944: first crop\ngrown and picked\nby machine"), (1949, "1949: pickers\ngo on sale")):
    ax.axvline(x, color=MUTED, lw=1, ls=":")
    ax.annotate(lab, (x, 1200), xytext=(-4 if x == 1944 else 4, 0), textcoords="offset points", ha="right" if x == 1944 else "left", va="bottom", color=INK_DIM, fontsize=8.5)
for col, c, nm in (("black", BLUE, "Black residents"), ("white", YELLOW, "White residents")):
    s = RC[col]; ax.plot(s.index, s.values, color=c, lw=2, marker="o", ms=7, mec=SURFACE, mew=2)
    pk = s.idxmax()
    for y in sorted({s.index[0], pk, s.index[-1]}):
        ax.annotate(f"{s[y]:,.0f}", (y, s[y]), xytext=(0, 9), textcoords="offset points", ha="center", color=INK, fontsize=9.5)
    ax.annotate(nm, (2020, s[2020]), xytext=(10, 0), textcoords="offset points", va="center", color=c, fontsize=10.5, annotation_clip=False)
ax.set_xlim(1895, 2025); ax.set_ylim(0, 42000); ax.set_xticks(range(1900, 2021, 20))
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:,.0f}")); style(ax)
titleblock(fig, "Coahoma County's Black population peaked in 1940, its white population in 1960",
           "People living in Coahoma County in each census, 1900 to 2020, by race. Labels show the first year, the peak\n"
           "and 2020. From 2000 on, when people could first list more than one race, counts are for people\n"
           "who listed one race.")
credit(fig, "Source: NHGIS (IPUMS), decennial census county tables, 1900-1960, and time series table B18, 1970-2020.")
fig.savefig(OUT / "01c-population-race.png"); plt.close(fig)

# 01d: farms and sharecropper farms
fig, ax = plt.subplots(figsize=(10, 6)); fig.subplots_adjust(left=0.09, right=0.84, top=0.76, bottom=0.12)
s = F.farms; ax.plot(s.index, s.values, color=INK_DIM, lw=2, marker="o", ms=7, mec=SURFACE, mew=2)
for y in s.index: ax.annotate(f"{s[y]:,.0f}", (y, s[y]), xytext=(0, 9), textcoords="offset points", ha="center", color=INK, fontsize=9.5)
ax.annotate("All farms", (1950, s[1950]), xytext=(10, 0), textcoords="offset points", va="center", color=INK, fontsize=10.5, annotation_clip=False)
c = F.croppers.dropna(); ax.plot(c.index, c.values, color=BLUE, lw=2, marker="o", ms=7, mec=SURFACE, mew=2)
for y in c.index: ax.annotate(f"{c[y]:,.0f}", (y, c[y]), xytext=(0, -17), textcoords="offset points", ha="center", color=INK, fontsize=9.5)
ax.annotate("Farms run by\nsharecroppers", (1950, c[1950]), xytext=(10, 0), textcoords="offset points", va="center", color=BLUE, fontsize=10.5, annotation_clip=False)
ax.set_xlim(1896, 1954); ax.set_ylim(0, 10500); ax.set_xticks([1900, 1910, 1920, 1930, 1935, 1940, 1950])
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:,.0f}")); style(ax)
titleblock(fig, f"In 1930, sharecroppers ran {F.cropper_pct[1930]:.0f}% of the county's farms",
           "Farms in Coahoma County in each farm census, 1900 to 1950. The census did not count sharecroppers separately in\n"
           "1900, 1910 or 1940. Each sharecropper family's plot was counted as a farm, even when one owner held the land.")
credit(fig, "Source: NHGIS (IPUMS), Census of Agriculture county tables, 1900-1950.")
fig.savefig(OUT / "01d-farms-croppers.png"); plt.close(fig)

# 05: land vs. jobs
B = L.loc[1969:2022]
fig, axs = plt.subplots(2, 1, figsize=(10, 8.4), sharex=True, gridspec_kw=dict(hspace=0.35))
fig.subplots_adjust(left=0.1, right=0.95, top=0.8, bottom=0.09)
cs = B.crop_receipts_2022usd / 1e6; fj = B.farm_jobs
axs[0].plot(cs.index, cs.values, color=YELLOW, lw=2)
for y in (1969, int(cs.idxmin()), 2022):
    axs[0].plot(y, cs[y], marker="o", ms=7, color=YELLOW, mec=SURFACE, mew=2)
    axs[0].annotate(f"${cs[y]:,.0f}M\n{y}", (y, cs[y]), xytext=(0, 10 if y != cs.idxmin() else -30), textcoords="offset points", ha="center", color=INK, fontsize=9.5)
axs[0].set_ylim(0, 340); axs[0].yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"${v:,.0f}M"))
axs[0].set_title("Crop sales, in 2022 dollars", loc="left", color=INK, fontsize=11); style(axs[0])
axs[1].plot(fj.index, fj.values, color=BLUE, lw=2)
for y in (1969, 2022):
    axs[1].plot(y, fj[y], marker="o", ms=7, color=BLUE, mec=SURFACE, mew=2)
    axs[1].annotate(f"{fj[y]:,.0f}\n{y}", (y, fj[y]), xytext=(0, 10), textcoords="offset points", ha="center", color=INK, fontsize=9.5)
axs[1].set_ylim(0, 4200); axs[1].yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:,.0f}"))
axs[1].set_title("Farm jobs, including farm operators", loc="left", color=INK, fontsize=11); style(axs[1])
axs[1].set_xlim(1966, 2025); axs[1].set_xticks(range(1970, 2021, 10))
drop = 100 * (1 - fj[2022] / fj[1969])
titleblock(fig, f"Crop sales are close to where they were in 1969. Farm jobs fell {drop:.0f}%.",
           "Coahoma County, 1969 to 2022. Crop sales are cash receipts from all crops, not only cotton, adjusted for inflation\n"
           "with the consumer price index. Labels show 1969, the low year and 2022.")
credit(fig, "Source: U.S. Bureau of Economic Analysis, tables CAINC45 (farm income) and CAEMP25S/CAEMP25N (jobs);\nBureau of Labor Statistics, CPI-U.")
fig.savefig(OUT / "05-land-jobs.png"); plt.close(fig)

# 06: jobs by industry, SIC and NAICS kept apart
fig, ax = plt.subplots(figsize=(10, 6.6)); fig.subplots_adjust(left=0.09, right=0.83, top=0.71, bottom=0.13)
for ind, col, dy in (("Farm", BLUE, -16), ("Manufacturing", YELLOW, 8), ("Government", MAGENTA, 8)):
    for sysn in ("SIC", "NAICS"):
        s = E[(E.system == sysn) & (E.industry == ind)].set_index("year").jobs
        ax.plot(s.index, s.values, color=col, lw=2)
        for y in (s.index.min(), s.index.max()) if sysn == "SIC" else (s.index.max(),):
            ax.plot(y, s[y], marker="o", ms=6, color=col, mec=SURFACE, mew=1.5)
            ax.annotate(f"{s[y]:,.0f}", (y, s[y]), xytext=(0, dy if y == 2022 else 8), textcoords="offset points", ha="center", color=INK, fontsize=9)
    ax.annotate(ind, (2022, s[2022]), xytext=(12, 0 if ind == "Government" else (dy + 4 if dy > 0 else dy + 2)), textcoords="offset points", va="center", color=col, fontsize=10.5, annotation_clip=False)
ax.axvspan(2000.15, 2000.85, color=GRID, lw=0)
ax.annotate("Industry codes\nchange in 2001", (2000.5, 3900), ha="center", va="top", color=INK_DIM, fontsize=8.5)
ax.set_xlim(1966, 2025); ax.set_ylim(0, 4000); ax.set_xticks(range(1970, 2021, 10))
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:,.0f}")); style(ax)
titleblock(fig, "Farm jobs fell first. Factory jobs fell later.",
           "Jobs located in Coahoma County, 1969 to 2022. The lines break in 2001, when the government changed how it sorts\n"
           "jobs into industries, so the two sides are not exactly the same. Labels show 1969, 2000 and 2022. The government rise\n"
           "in 2021-2022 is mostly the hospital moving to a public owner, not new jobs (BLS QCEW).")
credit(fig, "Source: U.S. Bureau of Economic Analysis, tables CAEMP25S (1969-2000, SIC) and CAEMP25N (2001-2022, NAICS).")
fig.savefig(OUT / "06-jobs-industry.png"); plt.close(fig)
print("done")
