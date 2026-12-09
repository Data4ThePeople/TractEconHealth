"""Pine Ridge: share of people below the poverty line and below twice the poverty line, 1990 to 2020-2024 (2026-12-09).

Eric asked in 2b for a chart of poverty over time with the below-200% line added. Inputs, both already tied out in Step 1:
  analysis/spotlight/history_final.csv  poverty_rate for R046 (74_history.py: NHGIS 1990/2000 crosswalked to 2010 tracts,
                                        ACS 2008-2012 on 2010 tracts, ACS 2020-2024 on 2020 tracts)
  analysis/spotlight/below200.csv       below-200% shares for R046 and the U.S. (83_below200.py, same years and geography)
Design per ~/.claude/d4tp-process/CHARTS.md. Writes 08-poverty.png, .csv and .meta.json to posts/spotlight-pine-ridge/images/.
"""
import os, sys
from pathlib import Path
import pandas as pd, matplotlib.pyplot as plt
sys.path.insert(0, str(Path(__file__).parent)); sys.path.insert(0, os.path.expanduser("~/.claude/d4tp-process"))
from common import ROOT
import d4tp_chart_style as d4

d4.use()
A = ROOT / "analysis/spotlight"; OUT = ROOT / "posts/spotlight-pine-ridge/images"
YEARS = ["1990", "2000", "2008-2012", "2020-2024"]; X = [1990, 2000, 2010, 2022]
LBL = ["1990", "2000", "2008-12", "2020-24"]
H = pd.read_csv(A / "history_final.csv"); H = H[(H.cand_id == "R046") & (H.measure == "poverty_rate")].set_index("year").value
B2 = pd.read_csv(A / "below200.csv", dtype={"area": str})
b200 = B2[B2.area == "R046"].set_index("year").value; us200 = B2[B2.area == "US"].set_index("year").value
series = [("Below twice the poverty line", b200, d4.SERIES[0], d4.SERIES_TEXT[0], "-"),
          ("Below the poverty line", H, d4.SERIES[1], d4.SERIES_TEXT[1], "-"),
          ("U.S., below twice the poverty line", us200, d4.CONTEXT, d4.TEXT_MUTED, "--")]

fig, ax = d4.figure(1600, 1000); rows = []
for name, s, col, tcol, ls in series:
    v = [float(s[y]) for y in YEARS]
    ax.plot(X, v, color=col, ls=ls, marker="o", mec=d4.BG, mew=1.5)
    for x, y, yy in zip(X, v, YEARS):
        rows.append((yy, round(y, 2), name))  # 2 decimals so 1990 (59.45) does not read as 60
        if name.startswith("U.S.") and x not in (X[0], X[-1]):
            continue
        ax.annotate(f"{y:.0f}%", (x, y), xytext=(0, 11), textcoords="offset points", ha="center",
                    fontsize=d4.LABEL_PT, fontweight="semibold" if not name.startswith("U.S.") else "normal", color=tcol)
    xm = 2016; ym = v[2] + (v[3] - v[2]) * (xm - X[2]) / (X[3] - X[2])  # name sits mid-segment, clear of the value labels
    ax.annotate(name, (xm, ym), xytext=(0, -30), textcoords="offset points", ha="center",
                fontsize=d4.NOTE_PT, color=tcol)
ax.set_ylim(0, 100); ax.set_yticks([0, 25, 50, 75, 100]); ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:.0f}%"))
ax.set_xticks(X); ax.set_xticklabels(LBL); ax.set_xlim(1987, 2025)
d4.save(fig, OUT / "08-poverty.png"); plt.close(fig)
pd.DataFrame(rows, columns=["date", "value", "series"]).to_csv(OUT / "08-poverty.csv", index=False)
r = lambda s, y: round(float(s[y]))
d4.write_meta(OUT / "08-poverty",
              title="Most people here live below twice the poverty line",
              caption="Share of people in the five tracts, by the Census Bureau's measure of income compared with the poverty line. 2008-12 and 2020-24 are five-year survey averages.",
              source="Census Bureau, 1990 and 2000 censuses via IPUMS NHGIS; American Community Survey 2008-2012 and 2020-2024, table C17002",
              alt=(f"Line chart titled \"Most people here live below twice the poverty line.\" Share of people in the five Pine Ridge tracts. "
                   f"Below twice the poverty line: {r(b200,'1990')}% in 1990, {r(b200,'2000')}% in 2000, {r(b200,'2008-2012')}% in 2008-12 and {r(b200,'2020-2024')}% in 2020-24. "
                   f"Below the poverty line: {r(H,'1990')}%, {r(H,'2000')}%, {r(H,'2008-2012')}% and {r(H,'2020-2024')}%. "
                   f"For the U.S., the share below twice the poverty line stays between {r(us200,'2020-2024')}% and {r(us200,'2008-2012')}%."),
              width="column", data_through="2024", cadence="every census; yearly five-year survey")
print("wrote 08-poverty"); print(pd.DataFrame(rows).pivot(index=0, columns=2, values=1))
