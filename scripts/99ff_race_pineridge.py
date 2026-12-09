"""Who the county's growth came from: Oglala Lakota County (Shannon County, 46113, until 2015; 46102 after) population by
race in each census, 1920-2020 (Pine Ridge, R046).

Source: NHGIS county tables in data/raw/nhgis/extract_clarksdale (all U.S. counties):
  1920 ds43 A7L001 (total), A8L001-004 (white), A8L005-006 (Negro)
  1930 ds54 BDP001 (total), BEP001-004 (white), BEP005-006 (Negro)
  1940 ds78 BV7001 (total), BYA001-002 (white), BYA003 (Negro), BYA004 (other)
  1950 ds84 B3P001-008 (no total table; total = sum), white 001,002,005,006; Negro 003,007; other 004,008
  1960 ds91 B5O001 (total), B5S001-014 (white 001/008, Negro 002/009, Indian 003/010, other races)
  1970-2020 NHGIS time series ts_nominal_county: A00AA (total), B18AA (white), B18AC (American Indian and Alaska Native, single race)
The 1920-1950 tables do not split out American Indians. For those years "American Indian" here is everyone the census
counted as neither white nor Negro. In 1960, the first year the table splits them out, the county had 5,042 Indian
residents and 0 of other races besides white and Negro. 1910 is left out: the table shows 0 people for Shannon County
(it was unorganized and attached to another county). From 2000 on, people could mark more than one race; the counts here
are American Indian alone and white alone, so "everyone else" includes people of more than one race.
Output: analysis/spotlight/race_pineridge.csv; chart posts/spotlight-pine-ridge/images/01d-race.png
"""
import csv, sys
from pathlib import Path
import pandas as pd, matplotlib.pyplot as plt
sys.path.insert(0, str(Path(__file__).parent))
from common import ROOT, RAW
from plot_style import use_house_style, titleblock, credit, INK, INK_DIM, GRID, BLUE, YELLOW, SURFACE

D = RAW / "nhgis/extract_clarksdale/nhgis0022_csv"
def row(ds):
    f = next(D.glob(f"nhgis0022_{ds}_county.csv"))
    for x in csv.DictReader(open(f, encoding="latin-1")):
        if x["STATE"] == "South Dakota" and x["COUNTY"] in ("Shannon", "Shannon County", "Oglala Lakota County"):
            return x
def s(x, cols): return sum(int(x[c]) for c in cols)

R = []
x = row("ds43_1920"); t = int(x["A7L001"]); w = s(x, ["A8L001", "A8L002", "A8L003", "A8L004"]); b = s(x, ["A8L005", "A8L006"])
R.append(dict(year=1920, total=t, white=w, black=b, american_indian=t - w - b, ai_basis="neither white nor Negro"))
x = row("ds54_1930"); t = int(x["BDP001"]); w = s(x, ["BEP001", "BEP002", "BEP003", "BEP004"]); b = s(x, ["BEP005", "BEP006"])
R.append(dict(year=1930, total=t, white=w, black=b, american_indian=t - w - b, ai_basis="neither white nor Negro"))
x = row("ds78_1940"); t = int(x["BV7001"]); w = s(x, ["BYA001", "BYA002"]); b = int(x["BYA003"])
R.append(dict(year=1940, total=t, white=w, black=b, american_indian=int(x["BYA004"]), ai_basis="other (neither white nor Negro)"))
x = row("ds84_1950"); w = s(x, ["B3P001", "B3P002", "B3P005", "B3P006"]); b = s(x, ["B3P003", "B3P007"]); o = s(x, ["B3P004", "B3P008"])
R.append(dict(year=1950, total=w + b + o, white=w, black=b, american_indian=o, ai_basis="other (neither white nor Negro)"))
x = row("ds91_1960")
R.append(dict(year=1960, total=int(x["B5O001"]), white=s(x, ["B5S001", "B5S008"]), black=s(x, ["B5S002", "B5S009"]),
              american_indian=s(x, ["B5S003", "B5S010"]), ai_basis="Indian"))
for x in csv.DictReader(open(D / "nhgis0022_ts_nominal_county.csv", encoding="latin-1")):
    if x["STATE"] == "South Dakota" and x["COUNTY"] in ("Shannon County", "Oglala Lakota County"):
        for y in (1970, 1980, 1990, 2000, 2010, 2020):
            if x[f"A00AA{y}"]:
                R.append(dict(year=y, total=int(x[f"A00AA{y}"]), white=int(x[f"B18AA{y}"]), black=None,
                              american_indian=int(x[f"B18AC{y}"]), ai_basis="American Indian and Alaska Native alone"))
P = pd.DataFrame(R).sort_values("year").reset_index(drop=True)
P["everyone_else"] = P.total - P.american_indian
P["ai_pct"] = (100 * P.american_indian / P.total).round(1)
P.to_csv(ROOT / "analysis/spotlight/race_pineridge.csv", index=False)
print(P.to_string(index=False))

use_house_style()
fig, ax = plt.subplots(figsize=(10, 6.2)); fig.subplots_adjust(left=0.09, right=0.84, top=0.74, bottom=0.12)
for col, c, lab in (("american_indian", BLUE, "Native American"), ("everyone_else", YELLOW, "Everyone else")):
    ax.plot(P.year, P[col], color=c, lw=2.6, marker="o", ms=5, mec=SURFACE)
    for y in (1920, 2020):
        v = P.set_index("year").loc[y, col]
        ax.annotate(f"{v:,.0f}", (y, v), xytext=(0, 9), textcoords="offset points", ha="center", color=c, fontsize=10)
    ax.annotate(lab, (2020, P[col].iloc[-1]), xytext=(14, 0), textcoords="offset points", va="center", color=c, fontsize=11)
ax.set_xlim(1915, 2025); ax.set_ylim(0, 14500); ax.set_xticks(range(1920, 2021, 10))
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:,.0f}"))
ax.grid(axis="y", color=GRID, linewidth=0.6); ax.tick_params(length=0); ax.set_axisbelow(True)
for sp in ("left", "bottom"): ax.spines[sp].set_color(GRID)
titleblock(fig, "The county's growth came from Native American residents",
           "People counted in each census, Oglala Lakota County (Shannon County until 2015), 1920-2020.\n"
           "Before 1960, Native American = people counted as neither white nor Black. From 2000, census category American Indian alone.")
credit(fig, "Source: Census Bureau decennial census county tables, via IPUMS NHGIS.")
(ROOT / "posts/spotlight-pine-ridge/images/old-style").mkdir(exist_ok=True); fig.savefig(ROOT / "posts/spotlight-pine-ridge/images/old-style/01d-race.png")  # new design: 99fh; plt.close(fig)
