"""The national side of the Martinsville story: U.S. jobs in textile mills, apparel and furniture, 1990-2025.

BLS Current Employment Statistics (national, not seasonally adjusted, all employees, thousands), annual averages
(period M13) via the BLS API v2:
  CEU3231300001  textile mills (NAICS 313)
  CEU3231500001  apparel manufacturing (NAICS 315)
  CEU3133700001  furniture and related products (NAICS 337)
  CEU3000000001  all manufacturing
NAICS-based series begin in 1990. Output: analysis/spotlight/us_industry_jobs.csv;
posts/spotlight-martinsville-henry/images/06-us-jobs.png
"""
import sys
from pathlib import Path
import pandas as pd, requests, matplotlib.pyplot as plt
sys.path.insert(0, str(Path(__file__).parent)); sys.path.insert(0, str(Path.home() / ".claude/d4tp-process"))
from common import ROOT
from d4tp_env import read_env_file
from plot_style import use_house_style, titleblock, credit, INK, INK_DIM, GRID, BLUE, MAGENTA, YELLOW

KEY = read_env_file(Path.home() / ".claude/d4tp-process/.env")["BLS_API_KEY"]
S = {"CEU3231300001": "Textile mills", "CEU3231500001": "Apparel", "CEU3133700001": "Furniture", "CEU3000000001": "All manufacturing"}
rows = []
for y0, y1 in ((1990, 2009), (2010, 2025)):
    r = requests.post("https://api.bls.gov/publicAPI/v2/timeseries/data/", timeout=120,
                      json={"seriesid": list(S), "startyear": str(y0), "endyear": str(y1), "annualaverage": True, "registrationkey": KEY}).json()
    assert r["status"] == "REQUEST_SUCCEEDED", r.get("message")
    for s in r["Results"]["series"]:
        for d in s["data"]:
            if d["period"] == "M13": rows.append(dict(series=S[s["seriesID"]], year=int(d["year"]), jobs_k=float(d["value"])))
J = pd.DataFrame(rows).pivot(index="year", columns="series", values="jobs_k").sort_index()
J.to_csv(ROOT / "analysis/spotlight/us_industry_jobs.csv")
last = J.dropna().index.max()

use_house_style()
fig, ax = plt.subplots(figsize=(10, 6.2)); fig.subplots_adjust(top=0.78, bottom=0.12, left=0.09, right=0.78)
for col, c, dy in (("Apparel", MAGENTA, -16), ("Furniture", BLUE, 0), ("Textile mills", YELLOW, 18)):
    ax.plot(J.index, J[col], color=c, lw=2.4)
    ch = 100 * (J[col][last] / J[col][1990] - 1)
    ax.annotate(f"{col}\n{J[col][last]:,.0f}k ({ch:+.0f}%)", (last, J[col][last]), xytext=(10, dy), textcoords="offset points", va="center", color=c, fontsize=10)
    ax.annotate(f"{J[col][1990]:,.0f}k", (1990, J[col][1990]), xytext=(4, 8), textcoords="offset points", color=c, fontsize=9.5)
ax.set_ylim(0); ax.set_xlim(1990, last); ax.grid(axis="y", color=GRID, lw=0.6)
ax.yaxis.set_major_formatter(lambda v, _: f"{v:,.0f}k")
titleblock(fig, f"U.S. apparel jobs fell {abs(100 * (J['Apparel'][last] / J['Apparel'][1990] - 1)):.0f}% from 1990 to {last}",
           f"Jobs in the United States, in thousands, yearly averages. Apparel, furniture and textile mills, 1990-{last}.")
credit(fig, "Source: U.S. Bureau of Labor Statistics, Current Employment Statistics (national), series CEU3231500001, CEU3133700001, CEU3231300001.")
fig.savefig(ROOT / "posts/spotlight-martinsville-henry/images/old-style/06-us-jobs.png"); plt.close(fig)
print(J.loc[[1990, 1994, 2000, 2001, 2005, 2007, 2010, last]].round(1).to_string())
for col in J: print(col, f"{100 * (J[col][last] / J[col][1990] - 1):.1f}% 1990-{last}", f"peak {J[col].idxmax()}")
