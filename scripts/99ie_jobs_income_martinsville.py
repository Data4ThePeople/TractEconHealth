"""Henry County plus Martinsville, VA (BEA area 51929, "Henry + Martinsville"): jobs located there by industry,
1969-2022, and where personal income comes from, 1969-2025.

BEA combines Martinsville city with Henry County in its county tables, so the area is the two together.
Jobs: BEA CAEMP25S (1969-2000, SIC) and CAEMP25N (2001-2022, NAICS), Virginia files. Jobs located in the area (place of
work), wage and salary jobs plus the self-employed. Total is line 10 in both. Manufacturing is line 400 (SIC) and
line 500 (NAICS); the two industry systems are not spliced. (D) = withheld, left blank.
Income: BEA CAINC4 (1969-2025): line 10 personal income, 30 per capita personal income, 47 personal current transfer
receipts, 50 wages and salaries (place of work). Area 51929, Virginia 51000, U.S. 00000.
Outputs: analysis/spotlight/jobs_martinsville.csv, analysis/spotlight/income_sources_martinsville.csv,
posts/spotlight-martinsville-henry/images/07-jobs.png, 08-income.png
"""
import sys, zipfile
from pathlib import Path
import pandas as pd, matplotlib.pyplot as plt
sys.path.insert(0, str(Path(__file__).parent))
from common import ROOT, RAW
from plot_style import use_house_style, titleblock, credit, INK, INK_DIM, GRID, BLUE, MAGENTA

A = ROOT / "analysis/spotlight"; OUT = ROOT / "posts/spotlight-martinsville-henry/images/old-style"; F = "51929"


def bea(zname, member, fips, lines):
    with zipfile.ZipFile(RAW / "bea" / zname) as Z:
        d = pd.read_csv(Z.open(member), encoding="latin1", dtype=str)
    d.columns = [c.strip() for c in d.columns]
    d["GeoFIPS"] = d.GeoFIPS.str.replace('"', "").str.strip(); d["LineCode"] = d.LineCode.str.strip()
    d = d[d.GeoFIPS.isin(fips) & d.LineCode.isin([str(x) for x in lines])]
    yrs = [c for c in d.columns if c.isdigit()]
    L = d.melt(id_vars=["GeoFIPS", "LineCode"], value_vars=yrs, var_name="year", value_name="v")
    L["year"] = L.year.astype(int); L["v"] = pd.to_numeric(L.v.str.strip(), errors="coerce")
    return L


s = bea("CAEMP25S.zip", "CAEMP25S_VA_1969_2000.csv", [F], [10, 400]).pivot(index="year", columns="LineCode", values="v")
s = s.rename(columns={"10": "total", "400": "manufacturing"}); s["system"] = "SIC"
n = bea("CAEMP25N.zip", "CAEMP25N_VA_2001_2022.csv", [F], [10, 500]).pivot(index="year", columns="LineCode", values="v")
n = n.rename(columns={"10": "total", "500": "manufacturing"}); n["system"] = "NAICS"
J = pd.concat([s, n]); J["other"] = J.total - J.manufacturing; J["mfg_share"] = 100 * J.manufacturing / J.total
J.to_csv(A / "jobs_martinsville.csv")

inc = bea("CAINC4.zip", "CAINC4__ALL_AREAS_1969_2025.csv", [F, "51000", "00000"], [10, 30, 47, 50])
P = inc.pivot_table(index=["GeoFIPS", "year"], columns="LineCode", values="v").reset_index()
P["area"] = P.GeoFIPS.map({F: "Henry County and Martinsville", "51000": "Virginia", "00000": "United States"})
P = P.rename(columns={"10": "personal_income_k", "30": "per_capita", "47": "transfers_k", "50": "wages_k"})
P["transfers_pct"] = 100 * P.transfers_k / P.personal_income_k; P["wages_pct"] = 100 * P.wages_k / P.personal_income_k
us = P[P.area == "United States"].set_index("year").per_capita
P["per_capita_pct_of_us"] = 100 * P.per_capita / P.year.map(us)
P.to_csv(A / "income_sources_martinsville.csv", index=False)

use_house_style()
fig, ax = plt.subplots(figsize=(10, 6.2)); fig.subplots_adjust(top=0.78, bottom=0.12, left=0.09, right=0.8)
for col, c, lab in (("manufacturing", MAGENTA, "Manufacturing"), ("other", BLUE, "All other jobs")):
    for sysn in ("SIC", "NAICS"):
        q = J[J.system == sysn][col]; ax.plot(q.index, q.values, color=c, lw=2.4)
    ax.annotate(f"{lab}\n{int(J[col].iloc[-1]):,}", (2022, J[col].iloc[-1]), xytext=(8, 0), textcoords="offset points", va="center", color=c, fontsize=10)
pk = J.manufacturing.idxmax()
ax.annotate(f"{int(J.manufacturing[pk]):,} in {pk}", (pk, J.manufacturing[pk]), xytext=(6, 8), textcoords="offset points", color=MAGENTA, fontsize=9.5)
ax.axvline(2000.5, color=GRID, lw=1, ls=":")
ax.annotate("industry codes change", (2000.5, 2000), xytext=(4, 0), textcoords="offset points", color=INK_DIM, fontsize=8.5)
ax.set_ylim(0); ax.yaxis.set_major_formatter(lambda v, _: f"{v:,.0f}"); ax.set_xlim(1969, 2022); ax.grid(axis="y", color=GRID, lw=0.6)
titleblock(fig, f"Factory jobs fell {abs(100 * (J.manufacturing.loc[2022] / J.manufacturing[pk] - 1)):.0f}% from {pk} to 2022",
           f"Jobs located in Henry County and Martinsville together. All jobs: {int(J.total.loc[1990]):,} in 1990, {int(J.total.loc[2022]):,} in 2022.")
credit(fig, "Source: U.S. Bureau of Economic Analysis, CAEMP25S (SIC, 1969-2000) and CAEMP25N (NAICS, 2001-2022), area 51929.")
fig.savefig(OUT / "07-jobs.png"); plt.close(fig)

fig, ax = plt.subplots(figsize=(10, 6.0)); fig.subplots_adjust(top=0.78, bottom=0.12, left=0.09, right=0.78)
h = P[P.area == "Henry County and Martinsville"].set_index("year")
for col, c, lab, dy in (("wages_pct", BLUE, "Wages and salaries", -16), ("transfers_pct", MAGENTA, "Government payments\nto people", 18)):
    ax.plot(h.index, h[col], color=c, lw=2.4)
    ax.annotate(f"{lab}\n{h[col].iloc[-1]:.0f}%", (h.index[-1], h[col].iloc[-1]), xytext=(8, dy), textcoords="offset points", va="center", color=c, fontsize=10)
    ax.annotate(f"{h[col].iloc[0]:.0f}%", (h.index[0], h[col].iloc[0]), xytext=(4, 8), textcoords="offset points", color=c, fontsize=9.5)
ax.set_ylim(0, 95); ax.set_xlim(1969, h.index[-1]); ax.yaxis.set_major_formatter(lambda v, _: f"{v:.0f}%"); ax.grid(axis="y", color=GRID, lw=0.6)
titleblock(fig, "Wages fell as a share of income, and government payments rose",
           f"Share of personal income in Henry County and Martinsville, 1969-{h.index[-1]}. Government payments include Social\nSecurity, Medicare, Medicaid, SSI, SNAP and unemployment benefits. Wages are counted where the jobs are.")
credit(fig, "Source: U.S. Bureau of Economic Analysis, CAINC4, lines 47 and 50 divided by line 10, area 51929.")
fig.savefig(OUT / "08-income.png"); plt.close(fig)

if __name__ == "__main__":
    pd.set_option("display.width", 200)
    print(J.loc[[1969, 1973, 1979, 1980, 1985, 1990, 1995, 2000, 2001, 2005, 2010, 2015, 2020, 2022]].round(1).to_string())
    print("mfg peak", pk, J.manufacturing[pk])
    q = P.set_index(["area", "year"])[["per_capita", "per_capita_pct_of_us", "transfers_pct", "wages_pct"]].round(1)
    print(q.loc[(slice(None), [1969, 1990, 2000, 2010, 2020, 2025]), :].to_string())
    cross = h[h.transfers_pct > h.wages_pct]; print("first year transfers > wages:", cross.index.min() if len(cross) else None)
