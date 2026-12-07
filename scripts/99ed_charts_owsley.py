"""Owsley County story-first charts (2026-12-06). Inputs from scripts/99ea_income_owsley.py and 99eb_insurance_owsley.py.

05-transfers-share.png     payments from government to people as a share of personal income, Owsley, Kentucky, U.S., 1969-2025
06-medicaid-earnings.png   Medicaid payments for Owsley residents vs. all earnings from work located in Owsley, 1969-2022
07-coverage.png            Medicaid and no health insurance, ages 19 to 64, and share of 25-54 with a job, 2020-2024
"""
import sys
from pathlib import Path
import pandas as pd, matplotlib.pyplot as plt
sys.path.insert(0, str(Path(__file__).parent))
from common import ROOT
from plot_style import use_house_style, titleblock, credit, INK, INK_DIM, GRID, BLUE, MAGENTA, YELLOW, SURFACE, MUTED

use_house_style(); OUT = ROOT / "posts/spotlight-owsley-county/images"; A = ROOT / "analysis/spotlight"
W = pd.read_csv(A / "income_shares_owsley.csv")
O, K, U = (W[W.area == a].set_index("year") for a in ("Owsley County", "Kentucky", "United States"))
I = pd.read_csv(A / "insurance_owsley.csv").set_index(["area", "measure"])


def style(a):
    a.grid(axis="y", color=GRID, linewidth=0.6); a.tick_params(length=0)
    for sp in ("left", "bottom"): a.spines[sp].set_color(GRID)


# 05: transfer share
fig, ax = plt.subplots(figsize=(10, 6.4)); fig.subplots_adjust(left=0.08, right=0.84, top=0.72, bottom=0.12)
for x, lab in ((2004, "2004: tobacco\nquota ends"), (2014, "2014: Medicaid\nexpands")):
    ax.axvline(x, color=MUTED, lw=1, ls=":")
    ax.annotate(lab, (x, 96), xytext=(-4, 0), textcoords="offset points", ha="right", va="top", color=INK_DIM, fontsize=8.5)
for d, c, nm, yrs in ((O, MAGENTA, "Owsley County", (1969, 1990, 2004, 2014, 2025)), (K, BLUE, "Kentucky", (1969, 2025)), (U, YELLOW, "United States", (1969, 2025))):
    s = d.transfers_pct.dropna(); ax.plot(s.index, s.values, color=c, lw=2)
    for y in yrs:
        ax.plot([y], [s[y]], marker="o", ms=6, color=c, mec=SURFACE, mew=1.5)
        ax.annotate(f"{s[y]:.0f}%", (y, s[y]), xytext=(0, 8 if nm != "United States" else -15), textcoords="offset points", ha="center", color=INK, fontsize=9.5)
    ax.annotate(nm, (2025, s[2025]), xytext=(14, 0), textcoords="offset points", va="center", color=c, fontsize=10.5, annotation_clip=False)
ax.set_xlim(1966, 2028); ax.set_ylim(0, 100); ax.set_xticks(range(1970, 2026, 10))
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:.0f}%")); style(ax)
titleblock(fig, "Government payments grew from a third of Owsley's income to nearly two thirds",
           "Payments from government to people, such as Social Security, Medicare, Medicaid and food aid, as a share of\n"
           "all personal income, 1969 to 2025. Medicare and Medicaid are mostly paid to doctors and hospitals on behalf\n"
           "of residents.")
credit(fig, "Source: U.S. Bureau of Economic Analysis, table CAINC30 (personal current transfer receipts over personal income).")
fig.savefig(OUT / "05-transfers-share.png"); plt.close(fig)

# 06: Medicaid vs earnings at work in the county
fig, ax = plt.subplots(figsize=(10, 6.2)); fig.subplots_adjust(left=0.09, right=0.80, top=0.74, bottom=0.12)
e = O.earnings_place_of_work.dropna() / 1000; m = O.medicaid.dropna() / 1000
e = e[e.index <= 2022]; m = m[m.index <= 2022]
ax.axvline(2014, color=MUTED, lw=1, ls=":")
ax.annotate("2014: Medicaid\nexpands", (2014, 58), xytext=(-4, 0), textcoords="offset points", ha="right", va="top", color=INK_DIM, fontsize=8.5)
for s, c, nm in ((e, INK_DIM, "Earnings from all work\nlocated in the county"), (m, MAGENTA, "Medicaid payments for\nresidents' care")):
    ax.plot(s.index, s.values, color=c, lw=2)
    for y in (1990, 2014, 2022):
        ax.plot([y], [s[y]], marker="o", ms=6, color=c, mec=SURFACE, mew=1.5)
        earn = nm.startswith("Earn")
        off = {(True, 1990): (-22, 8), (False, 1990): (0, -16), (True, 2014): (14, -16), (False, 2014): (-30, 4),
               (True, 2022): (0, -24), (False, 2022): (-34, 0)}[(earn, y)]
        ax.annotate(f"${s[y]:.1f}M", (y, s[y]), xytext=off, textcoords="offset points", ha="center", color=INK, fontsize=9.5)
    ax.annotate(nm, (2022, s[2022]), xytext=(12, 0), textcoords="offset points", va="center", color=c, fontsize=10, annotation_clip=False)
ax.set_xlim(1966, 2024); ax.set_ylim(0, 60); ax.set_xticks(range(1970, 2021, 10))
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"${v:.0f}M")); style(ax)
titleblock(fig, "Since 2014, Medicaid has paid more than all work located in Owsley earns",
           "Owsley County, 1969 to 2022, in dollars of each year (not adjusted for inflation). Earnings include wages, benefits\n"
           "and business owners' income from work located in the county. Medicaid payments are mostly paid to doctors,\n"
           "clinics, hospitals and nursing homes for residents' care.")
credit(fig, "Source: U.S. Bureau of Economic Analysis, tables CAINC30 (earnings by place of work) and CAINC35 (public assistance medical care).")
fig.savefig(OUT / "06-medicaid-earnings.png"); plt.close(fig)

# 07: coverage and work
fig, ax = plt.subplots(figsize=(10, 6)); fig.subplots_adjust(left=0.08, right=0.97, top=0.72, bottom=0.16)
groups = [("medicaid_19_64_pct", "On Medicaid,\nages 19 to 64"), ("uninsured_19_64_pct", "No health insurance,\nages 19 to 64"),
          ("employed_25_54_pct", "Have a job,\nages 25 to 54")]
areas = [("Owsley County", MAGENTA), ("Kentucky", BLUE), ("United States", YELLOW)]
w = 0.26
for i, (meas, lab) in enumerate(groups):
    for j, (a, c) in enumerate(areas):
        v = I.loc[(a, meas), "pct"]; x = i + (j - 1) * w * 1.08
        ax.bar(x, v, width=w, color=c, label=a if i == 0 else None)
        ax.annotate(f"{v:.0f}%", (x, v), xytext=(0, 5), textcoords="offset points", ha="center", color=INK, fontsize=10)
ax.set_xticks(range(3)); ax.set_xticklabels([g[1] for g in groups], color=INK, fontsize=10); ax.set_ylim(0, 100)
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:.0f}%")); style(ax)
ax.legend(loc="upper center", ncol=3, frameon=False, labelcolor=INK, fontsize=10)
mo = I.loc[("Owsley County", "medicaid_19_64_pct"), "moe_pts"]; me = I.loc[("Owsley County", "employed_25_54_pct"), "moe_pts"]
titleblock(fig, "More than half of Owsley's working-age adults are on Medicaid",
           "Medicaid includes other public coverage based on income. 2020-2024. Owsley's figures are survey estimates for a\n"
           f"small county: the margin of error is about {mo:.0f} points for Medicaid and {me:.0f} points for having a job.")
credit(fig, "Source: Census Bureau, American Community Survey 2020-2024, tables C27007, B27010 and B23001.")
fig.savefig(OUT / "07-coverage.png"); plt.close(fig)
print("charts written")

# 04: tobacco, two panels
T = pd.read_csv(A / "tobacco_owsley.csv")
lb = T[T.measure == "TOBACCO, AIR-CURED LIGHT BURLEY (TYPE 31) - PRODUCTION, MEASURED IN LB"].set_index("year").value / 1e6
allf = T[(T.source == "CENSUS") & (T.measure == "FARM OPERATIONS - NUMBER OF OPERATIONS")].set_index("year").value
tobf = T[(T.source == "CENSUS") & (T.measure == "TOBACCO - OPERATIONS WITH AREA HARVESTED")].set_index("year").value
fig, (a1, a2) = plt.subplots(2, 1, figsize=(10, 9), sharex=True, gridspec_kw=dict(hspace=0.45))
fig.subplots_adjust(left=0.09, right=0.82, top=0.80, bottom=0.08)
for a in (a1, a2):
    a.axvline(2004, color=MUTED, lw=1, ls=":"); style(a)
a1.annotate("2004: quota\nends", (2004, 2.85), xytext=(-4, 0), textcoords="offset points", ha="right", va="top", color=INK_DIM, fontsize=8.5)
a1.plot(lb.index, lb.values, color=MAGENTA, lw=2)
for y in (1972, 1982, 1999, 2005, 2014):
    a1.plot([y], [lb[y]], marker="o", ms=6, color=MAGENTA, mec=SURFACE, mew=1.5)
    a1.annotate(f"{lb[y]:.1f}M" if lb[y] >= 1 else f"{lb[y]*1000:.0f}K", (y, lb[y]), xytext=(0, 8), textcoords="offset points", ha="center", color=INK, fontsize=9.5)
a1.set_ylim(0, 3); a1.set_yticks([0, 0.5, 1, 1.5, 2, 2.5, 3]); a1.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:g}M" if v else "0"))
a1.set_title("Burley tobacco grown, in pounds (NASS county survey estimates, 1972-2014)", loc="left", color=INK, fontsize=11)
a2.plot(allf.index, allf.values, color=INK_DIM, lw=2, marker="o", ms=6, mec=SURFACE, mew=1.5)
a2.plot(tobf.index, tobf.values, color=MAGENTA, lw=2, marker="o", ms=6, mec=SURFACE, mew=1.5)
for y in allf.index: a2.annotate(f"{allf[y]:.0f}", (y, allf[y]), xytext=(0, 8), textcoords="offset points", ha="center", color=INK, fontsize=9.5)
for y in tobf.index: a2.annotate(f"{tobf[y]:.0f}", (y, tobf[y]), xytext=(0, -16), textcoords="offset points", ha="center", color=INK, fontsize=9.5)
a2.annotate("All farms", (2022, allf[2022]), xytext=(10, 0), textcoords="offset points", va="center", color=INK, fontsize=10.5, annotation_clip=False)
a2.annotate("Farms that grew\ntobacco", (2012, tobf[2012]), xytext=(10, -2), textcoords="offset points", va="center", color=MAGENTA, fontsize=10.5, annotation_clip=False)
a2.set_ylim(0, 300); a2.set_title("Farms in each Census of Agriculture, 1997-2022", loc="left", color=INK, fontsize=11)
a2.set_xlim(1970, 2024); a2.set_xticks(range(1975, 2024, 5))
titleblock(fig, "Most of Owsley's farms grew tobacco until the quota ended",
           "Owsley County. The county survey estimates in Quick Stats end in 2014. The 2017 and 2022 farm censuses\n"
           "report no tobacco for the county.")
credit(fig, "Source: USDA National Agricultural Statistics Service, Quick Stats (annual survey and Census of Agriculture).")
fig.savefig(OUT / "04-tobacco.png"); plt.close(fig)
print("tobacco chart written")
