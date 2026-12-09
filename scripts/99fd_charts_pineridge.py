"""Pine Ridge story-first charts (2026-12-06). Inputs from scripts/99fa_land_people_pineridge.py and 99fb_coverage_pineridge.py.

05-land-farms.png     Native-run farms' share of farms, reservation farm acres, all sales, livestock and crop sales, 2022
02b-births-deaths.png births, deaths and net moves, Oglala Lakota County, 2001-2024 (estimate years; vintage stubs left out)
06-coverage.png       two panels: adults 19-64 with no coverage counted (ACS 2020-2024); share of people enrolled in South
                      Dakota Medicaid in an average month, SFY 2024 and SFY 2025 (SD DSS)
"""
import sys
from pathlib import Path
import numpy as np, pandas as pd, matplotlib.pyplot as plt
sys.path.insert(0, str(Path(__file__).parent))
from common import ROOT
from plot_style import use_house_style, titleblock, credit, INK, INK_DIM, GRID, BLUE, MAGENTA, YELLOW, SURFACE, MUTED

use_house_style(); OUT = ROOT / "posts/spotlight-pine-ridge/images/old-style"; OUT.mkdir(exist_ok=True)  # new-design charts: 99fh; A = ROOT / "analysis/spotlight"
L = pd.read_csv(A / "land_pineridge.csv").set_index("measure")
P = pd.read_csv(A / "people_flow_pineridge.csv")
C = pd.read_csv(A / "coverage_pineridge.csv")


def style(a, axis="y"):
    a.grid(axis=axis, color=GRID, linewidth=0.6); a.tick_params(length=0); a.set_axisbelow(True)
    for sp in ("left", "bottom"): a.spines[sp].set_color(GRID)


# 05: land
items = [("farms", "Farms"), ("land_acres_reservation", "Reservation acres in farms"), ("sales_000", "All farm sales"),
         ("livestock_sales_000", "Livestock sales"), ("crop_sales_000", "Crop sales")]
fig, ax = plt.subplots(figsize=(10, 5.6)); fig.subplots_adjust(left=0.27, right=0.95, top=0.70, bottom=0.14)
ys = np.arange(len(items))[::-1]
for y, (k, lab) in zip(ys, items):
    v = L.loc[k, "native_share_pct"]
    ax.barh(y, 100, color=GRID, height=0.6); ax.barh(y, v, color=BLUE, height=0.6)
    ax.annotate(f"{v:.0f}%", (v, y), xytext=(6, 0), textcoords="offset points", va="center", color=INK, fontsize=11)
ax.set_yticks(ys); ax.set_yticklabels([i[1] for i in items], color=INK, fontsize=11); ax.set_xlim(0, 100)
ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:.0f}%")); style(ax, "x")
titleblock(fig, "Native-run farms hold most of the reservation's farmland, but less than half the sales",
           "Share that farms with at least one Native American producer hold of all farms on the Pine Ridge Reservation, 2022.\n"
           "Sales cover each farm's whole operation, including land it farms off the reservation.")
credit(fig, "Source: USDA, 2022 Census of Agriculture, American Indian Reservations, Table 1.")
fig.savefig(OUT / "05-land-farms.png"); plt.close(fig)

# 02b: births, deaths, moves
fig, ax = plt.subplots(figsize=(10, 6.2)); fig.subplots_adjust(left=0.08, right=0.97, top=0.72, bottom=0.17)
ax.axhline(0, color=INK_DIM, lw=0.8)
for vint in P.vintage.unique():
    s = P[P.vintage == vint]
    ax.bar(s.year, s.net_moves, color=YELLOW, alpha=0.7, width=0.7, label="People moving in, minus people moving out" if vint == "est2009" else None)
    for col, c, nm in (("births", BLUE, "Births"), ("deaths", MAGENTA, "Deaths")):
        ax.plot(s.year, s[col], color=c, lw=2, marker="o", ms=4.5, mec=SURFACE, label=nm if vint == "est2009" else None)
for col, c in (("births", BLUE), ("deaths", MAGENTA)):
    for y in (2001, 2024):
        v = P.set_index("year").loc[y, col]
        ax.annotate(f"{v:,.0f}", (y, v), xytext=(0, 8), textcoords="offset points", ha="center", color=c, fontsize=9.5)
ax.set_xlim(2000, 2025.5); ax.set_ylim(-350, 470); ax.set_xticks(range(2001, 2025, 3))
style(ax); ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.07), ncol=3, frameon=False, labelcolor=INK, fontsize=10)
titleblock(fig, "Fewer births, more deaths, and more people moving away than arriving",
           "Oglala Lakota County, yearly Census Bureau estimates from July to June, 2001-2024. Breaks in the lines mark\n"
           "where one set of estimates ends and the next begins. These are estimates, not counts.")
credit(fig, "Source: Census Bureau, county population estimates and components of change, Vintages 2009, 2020 and 2024.")
fig.savefig(OUT / "02b-births-deaths.png"); plt.close(fig)

# 06: coverage
fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 5.8)); fig.subplots_adjust(left=0.06, right=0.98, top=0.70, bottom=0.16, wspace=0.25)
u = C[C.measure == "uninsured_19_64_pct"].set_index("area").pct
lab1 = [("Pine Ridge (five tracts)", "Pine Ridge"), ("South Dakota", "South Dakota"), ("United States", "United States")]
for i, (k, nm) in enumerate(lab1):
    a1.bar(i, u[k], color=YELLOW if i == 0 else MUTED, width=0.6)
    a1.annotate(f"{u[k]:.0f}%", (i, u[k]), xytext=(0, 5), textcoords="offset points", ha="center", color=INK, fontsize=11)
a1.set_xticks(range(3)); a1.set_xticklabels([n for _, n in lab1], color=INK); a1.set_ylim(0, 75)
a1.set_title("Adults 19 to 64 the survey counts as\nuninsured, 2020-2024", loc="left", color=INK, fontsize=11)
m = C[C.measure == "medicaid_enrolled_all_ages_pct"]
for j, (yr, col) in enumerate(((2024, MUTED), (2025, BLUE))):
    s = m[m.source.str.endswith(str(yr))].set_index("area").pct
    for i, k in enumerate(("Oglala Lakota County", "South Dakota")):
        x = i + (j - 0.5) * 0.36
        a2.bar(x, s[k], width=0.34, color=col, label=f"July {yr - 1}-June {yr}" if i == 0 else None)
        a2.annotate(f"{s[k]:.0f}%", (x, s[k]), xytext=(0, 5), textcoords="offset points", ha="center", color=INK, fontsize=10.5)
a2.set_xticks([0, 1]); a2.set_xticklabels(["Oglala Lakota County", "South Dakota"], color=INK); a2.set_ylim(0, 75)
a2.set_title("People of all ages enrolled in South Dakota\nMedicaid in an average month", loc="left", color=INK, fontsize=11)
a2.legend(loc="upper right", frameon=False, labelcolor=INK, fontsize=9.5)
for a in (a1, a2):
    a.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:.0f}%")); style(a)
titleblock(fig, "The survey counts most adults here as uninsured. State records show most residents on Medicaid",
           "Left: the Census Bureau counts people whose only coverage is the Indian Health Service as uninsured, and most of\n"
           "these survey years came before South Dakota expanded Medicaid on July 1, 2023. Right: state enrollment records.")
credit(fig, "Source: Census Bureau, ACS 2020-2024, table B27010; South Dakota Department of Social Services, Medicaid Reports, SFY 2024 and 2025.")
fig.savefig(OUT / "06-coverage.png"); plt.close(fig)
print("charts written")
