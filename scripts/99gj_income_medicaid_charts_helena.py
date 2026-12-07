"""Charts for Helena-West Helena and Elaine (R030):
07-income-sources.png: wages and salaries vs. government payments to people (personal current transfer receipts) as
  shares of personal income, Phillips County and U.S., 1969-2025 (analysis/spotlight/income_sources_helena.csv, BEA CAINC4).
08-medicaid.png: share of people ages 19-64 with Medicaid or other means-tested coverage (C27007), four tracts,
  Phillips County, Arkansas and U.S., ACS 2020-2024 (analysis/spotlight/insurance_helena.csv), with the tract margin of error.
"""
import sys
from pathlib import Path
import pandas as pd, matplotlib.pyplot as plt
sys.path.insert(0, str(Path(__file__).parent))
from common import ROOT
from plot_style import use_house_style, titleblock, credit, INK, INK_DIM, BLUE, MAGENTA, MUTED

A = ROOT / "analysis/spotlight"; OUT = ROOT / "posts/spotlight-helena-elaine/images"; use_house_style()
P = pd.read_csv(A / "income_sources_helena.csv")
fig, ax = plt.subplots(figsize=(10, 6.2)); fig.subplots_adjust(top=0.78, bottom=0.12, left=0.08, right=0.78)
for area, col, c, ls, lab in (("Phillips County", "wages_pct", BLUE, "-", "Phillips, wages"), ("Phillips County", "transfers_pct", MAGENTA, "-", "Phillips, government\npayments"),
                              ("United States", "transfers_pct", MUTED, "--", "U.S., government\npayments")):
    q = P[P.area == area].sort_values("year"); ax.plot(q.year, q[col], color=c, lw=2.4, ls=ls)
    ax.annotate(f"{lab} {q[col].iloc[-1]:.0f}%", (q.year.iloc[-1], q[col].iloc[-1]), xytext=(6, 0), textcoords="offset points", va="center", color=c, fontsize=10)
ax.set_ylim(0, 70); ax.set_xlim(1969, 2025); ax.yaxis.set_major_formatter(lambda v, _: f"{v:.0f}%")
x = P[P.area == "Phillips County"].set_index("year")
titleblock(fig, "Government payments grew from 15% to 45% of Phillips County's income",
           "Share of personal income from wages and salaries and from government payments to people\n(such as Social Security, Medicare and Medicaid), 1969-2025.")
credit(fig, "Source: U.S. Bureau of Economic Analysis, CAINC4. Wages are counted where the jobs are.")
fig.savefig(OUT / "07-income-sources.png"); plt.close(fig)

I = pd.read_csv(A / "insurance_helena.csv"); I = I[I.measure == "medicaid_19_64_pct"].set_index("area")
order = ["Helena and Elaine", "Phillips County", "Arkansas", "United States"]
fig, ax = plt.subplots(figsize=(10, 5.4)); fig.subplots_adjust(top=0.76, bottom=0.12, left=0.22, right=0.9)
vals = [I.loc[a, "pct"] for a in order][::-1]
ax.barh(order[::-1], vals, color=[MUTED, MUTED, MUTED, BLUE], height=0.6)
for i, v in enumerate(vals):
    ax.annotate(f"{v:.0f}%", (v, i), xytext=(6, 0), textcoords="offset points", va="center", color=INK, fontsize=11)
ax.set_xlim(0, 60); ax.xaxis.set_visible(False)
titleblock(fig, "Almost half of working-age adults here are on Medicaid",
           f"Share of people ages 19 to 64 with Medicaid or other public coverage for people with low incomes, 2020-2024.\n"
           f"The four-tract figure has a margin of error of plus or minus {I.loc['Helena and Elaine', 'moe_pts']:.0f} points.")
credit(fig, "Source: Census Bureau, American Community Survey 2020-2024, table C27007.")
fig.savefig(OUT / "08-medicaid.png"); plt.close(fig)
