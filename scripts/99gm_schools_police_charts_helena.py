"""Charts: public school students in Phillips County, 1986-2023 (scripts/99gk_schools_helena.py), and full-time police
officers in Helena, West Helena and Helena-West Helena, 1985-2024 (scripts/99gl_police_helena.py).
Output: posts/spotlight-helena-elaine/images/09-schools.png, 10-police.png
"""
import sys
from pathlib import Path
import pandas as pd, matplotlib.pyplot as plt
sys.path.insert(0, str(Path(__file__).parent))
from common import ROOT
from plot_style import use_house_style, titleblock, credit, INK, INK_DIM, GRID, BLUE, MAGENTA, YELLOW

A = ROOT / "analysis/spotlight"; OUT = ROOT / "posts/spotlight-helena-elaine/images"
use_house_style()

S = pd.read_csv(A / "schools_helena.csv")
tot = S.groupby("year").enrollment.sum()
hw = S[S.district_now.str.startswith("HELENA")].set_index("year").enrollment
kp = S[S.district_now.str.startswith("KIPP")].set_index("year").enrollment
fig, ax = plt.subplots(figsize=(10, 6.2)); fig.subplots_adjust(top=0.80, bottom=0.12, left=0.09, right=0.76)
for s, c, lw, lab in ((tot, MAGENTA, 2.8, "All public schools\nin Phillips County"), (hw, BLUE, 2.0, "Helena-West Helena\nschool district"),
                      (kp, YELLOW, 2.0, "KIPP Delta charter\nschools, Helena")):
    ax.plot(s.index, s.values, color=c, lw=lw)
    ax.annotate(f"{lab}: {s.iloc[-1]:,.0f}", (s.index[-1], s.iloc[-1]), xytext=(8, {YELLOW: -12}.get(c, 0) if c != BLUE else 8),
                textcoords="offset points", va="center", color=c, fontsize=10)
ax.annotate(f"{tot.iloc[0]:,.0f}", (tot.index[0], tot.iloc[0]), xytext=(0, 8), textcoords="offset points", color=MAGENTA, fontsize=10)
ax.annotate(f"{hw.iloc[0]:,.0f}", (hw.index[0], hw.iloc[0]), xytext=(0, 8), textcoords="offset points", color=BLUE, fontsize=10)
ax.set_xlim(1985, 2024); ax.set_ylim(0, 8500); ax.yaxis.set_major_formatter(lambda v, _: f"{v:,.0f}")
titleblock(fig, "Public school students in Phillips County fell 65% from 1986 to 2023",
           "Students enrolled each fall, all public schools in the county, including charter schools.\n"
           "Year shown is the fall the school year began.")
credit(fig, "Source: U.S. Department of Education, Common Core of Data, via the Urban Institute Education Data Portal.")
fig.savefig(OUT / "09-schools.png"); plt.close(fig)

P = pd.read_csv(A / "police_helena.csv")
fig, ax = plt.subplots(figsize=(10, 6.2)); fig.subplots_adjust(top=0.80, bottom=0.12, left=0.08, right=0.97)
ax.bar(P.year, P.officers, color=[BLUE if y < 2006 else MAGENTA for y in P.year], width=0.75)
for y in (1995, 2009, 2024):  # labeled bars
    v = int(P.set_index("year").officers[y]); ax.annotate(str(v), (y, v), xytext=(0, 4), textcoords="offset points", ha="center", color=INK, fontsize=10)
ax.annotate("Helena and West Helena\npolice departments, added together", (1995, 44), ha="center", color=BLUE, fontsize=10)
ax.annotate("Helena-West Helena\npolice department", (2015, 44), ha="center", color=MAGENTA, fontsize=10)
ax.axvline(2005.5, color=GRID, lw=1, ls=":")
ax.set_ylim(0, 50); ax.set_xlim(1984, 2025.5)
titleblock(fig, "Police officers: 29 to 40 a year in 2006-2012, 11 in 2024",
           "Full-time sworn officers each department reported to the FBI as of October 31.\n"
           "The two cities merged on January 1, 2006.")
credit(fig, "Source: FBI Uniform Crime Reporting Program, police employee data, via the Crime Data Explorer.")
fig.savefig(OUT / "10-police.png"); plt.close(fig)
