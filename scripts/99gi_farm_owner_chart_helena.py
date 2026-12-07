"""Chart: share of Black farm operators who owned their land, 1900-1935, Phillips County vs. Arkansas Delta neighbors,
Coahoma and Tunica counties in Mississippi, and Arkansas. Data from scripts/99gd_farms_tenure_helena.py
(analysis/spotlight/farms_tenure_helena.csv). The census headings for Black operators changed by year and some include other nonwhite operators.
Output: posts/spotlight-helena-elaine/images/06-farm-owners.png
"""
import sys
from pathlib import Path
import pandas as pd, matplotlib.pyplot as plt
sys.path.insert(0, str(Path(__file__).parent))
from common import ROOT
from plot_style import use_house_style, titleblock, credit, INK, INK_DIM, GRID, BLUE, MAGENTA, MUTED

F = pd.read_csv(ROOT / "analysis/spotlight/farms_tenure_helena.csv").dropna(subset=["nonwhite_owner_pct"])
use_house_style()
fig, ax = plt.subplots(figsize=(10, 6.2)); fig.subplots_adjust(top=0.78, bottom=0.12, left=0.08, right=0.74)
for area, c, lw in (("Arkansas", INK_DIM, 1.8), ("Arkansas Delta neighbors", BLUE, 1.8), ("Phillips County, AR", MAGENTA, 2.8),
                    ("Coahoma and Tunica, MS", MUTED, 1.8)):
    q = F[F.area == area]; ax.plot(q.year, q.nonwhite_owner_pct, color=c, lw=lw, marker="o", ms=4)
    lab = {"Arkansas Delta neighbors": "Six Arkansas Delta\nneighbors", "Phillips County, AR": "Phillips County",
           "Coahoma and Tunica, MS": "Coahoma and Tunica,\nMiss."}.get(area, area)
    ax.annotate(f"{lab} {q.nonwhite_owner_pct.iloc[-1]:.0f}%", (1935, q.nonwhite_owner_pct.iloc[-1]), xytext=(8, {"Phillips County, AR": 9, "Arkansas Delta neighbors": -10}.get(area, 0)),
                textcoords="offset points", va="center", color=c, fontsize=10)
ax.axvline(1919, color=GRID, lw=1, ls=":")
ax.annotate("1919: Elaine massacre", (1919, 27), xytext=(4, 0), textcoords="offset points", color=INK_DIM, fontsize=9)
ax.set_ylim(0, 28); ax.set_xlim(1898, 1937); ax.set_xticks([1900, 1910, 1920, 1925, 1930, 1935])
ax.yaxis.set_major_formatter(lambda v, _: f"{v:.0f}%")
titleblock(fig, "Few Black farmers in the Delta owned their land, 1900-1935",
           "Share of Black farm operators who owned all or part of the land they farmed. The rest rented or sharecropped.\n"
           "Six neighbors: Lee, Monroe, St. Francis, Crittenden, Desha and Chicot counties.")
credit(fig, "Source: U.S. Census of Agriculture county tables via IPUMS NHGIS. Census counts \"colored\" or \"nonwhite\" operators.")
fig.savefig(ROOT / "posts/spotlight-helena-elaine/images/06-farm-owners.png"); plt.close(fig)
