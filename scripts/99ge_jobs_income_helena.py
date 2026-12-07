"""Phillips County, AR (Helena and Elaine, R030): jobs located in the county by industry, 1969-2022, and where personal
income comes from, 1969-2025.

Jobs: BEA CAEMP25S (1969-2000, SIC) and CAEMP25N (2001-2022, NAICS), Arkansas files, county 05107. Jobs located in
the county (place of work), wage and salary jobs plus the self-employed. Lines used, same number in both systems:
10 total, 70 farm. Manufacturing is line 400 (SIC) and line 500 (NAICS); government is line 900 (SIC) and 2000 (NAICS).
The two industry systems are not spliced for manufacturing or government; total and farm are defined the same way.
(D) = withheld, left blank.
Income: BEA CAINC4 (1969-2025): line 10 personal income, 30 per capita personal income, 47 personal current transfer
receipts, 50 wages and salaries (place of work). County 05107, Arkansas 05000, U.S. 00000.
Outputs: analysis/spotlight/jobs_helena.csv, analysis/spotlight/income_sources_helena.csv,
posts/spotlight-helena-elaine/images/05-jobs.png
"""
import sys, zipfile
from pathlib import Path
import pandas as pd, matplotlib.pyplot as plt
sys.path.insert(0, str(Path(__file__).parent))
from common import ROOT, RAW
from plot_style import use_house_style, titleblock, credit, INK, INK_DIM, GRID, BLUE, MAGENTA

A = ROOT / "analysis/spotlight"; OUT = ROOT / "posts/spotlight-helena-elaine/images"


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


s = bea("CAEMP25S.zip", "CAEMP25S_AR_1969_2000.csv", ["05107"], [10, 70, 400, 900]).pivot(index="year", columns="LineCode", values="v")
s = s.rename(columns={"10": "total", "70": "farm", "400": "manufacturing", "900": "government"}); s["system"] = "SIC"
n = bea("CAEMP25N.zip", "CAEMP25N_AR_2001_2022.csv", ["05107"], [10, 70, 500, 2000]).pivot(index="year", columns="LineCode", values="v")
n = n.rename(columns={"10": "total", "70": "farm", "500": "manufacturing", "2000": "government"}); n["system"] = "NAICS"
J = pd.concat([s, n]); J["all_other"] = J.total - J.farm - J.manufacturing - J.government
J.to_csv(A / "jobs_helena.csv")

inc = bea("CAINC4.zip", "CAINC4__ALL_AREAS_1969_2025.csv", ["05107", "05000", "00000"], [10, 30, 47, 50])
P = inc.pivot_table(index=["GeoFIPS", "year"], columns="LineCode", values="v").reset_index()
P["area"] = P.GeoFIPS.map({"05107": "Phillips County", "05000": "Arkansas", "00000": "United States"})
P = P.rename(columns={"10": "personal_income_k", "30": "per_capita", "47": "transfers_k", "50": "wages_k"})
P["transfers_pct"] = 100 * P.transfers_k / P.personal_income_k; P["wages_pct"] = 100 * P.wages_k / P.personal_income_k
us = P[P.area == "United States"].set_index("year").per_capita
P["per_capita_pct_of_us"] = 100 * P.per_capita / P.year.map(us)
P.to_csv(A / "income_sources_helena.csv", index=False)

use_house_style()
fig, ax = plt.subplots(figsize=(10, 6.2)); fig.subplots_adjust(top=0.78, bottom=0.12, left=0.08, right=0.82)
for col, c, lab in (("farm", MAGENTA, "Farm"), ("manufacturing", BLUE, "Manufacturing"), ("government", INK_DIM, "Government")):
    for sysn in ("SIC", "NAICS"):
        q = J[J.system == sysn][col]; ax.plot(q.index, q.values, color=c, lw=2.2)
    ax.annotate(f"{lab} {int(J[col].iloc[-1]):,}", (2022, J[col].iloc[-1]), xytext=(6, 0), textcoords="offset points", va="center", color=c, fontsize=10)
ax.axvline(2000.5, color=GRID, lw=1, ls=":"); ax.annotate("industry codes change", (2000.5, ax.get_ylim()[1] * 0.97), xytext=(4, 0),
                                                         textcoords="offset points", color=INK_DIM, fontsize=8.5, va="top")
ax.set_ylim(0); ax.yaxis.set_major_formatter(lambda v, _: f"{v:,.0f}"); ax.set_xlim(1969, 2022)
titleblock(fig, "Farm and factory jobs in Phillips County, 1969-2022",
           f"Jobs located in the county. Total jobs fell from {int(J.total.loc[1969]):,} in 1969 to {int(J.total.loc[2022]):,} in 2022.")
credit(fig, "Source: U.S. Bureau of Economic Analysis, CAEMP25S (SIC, 1969-2000) and CAEMP25N (NAICS, 2001-2022).")
fig.savefig(OUT / "05-jobs.png"); plt.close(fig)

if __name__ == "__main__":
    pd.set_option("display.width", 200)
    print(J.loc[[1969, 1975, 1980, 1985, 1990, 1995, 2000, 2001, 2005, 2010, 2015, 2020, 2022]].to_string())
    q = P.set_index(["area", "year"])[["per_capita", "per_capita_pct_of_us", "transfers_pct", "wages_pct"]].round(1)
    print(q.loc[(slice(None), [1969, 1980, 1990, 2000, 2010, 2020, 2024, 2025]), :].to_string())
