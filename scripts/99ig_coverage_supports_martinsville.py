"""Health coverage and household income sources for the 8 Martinsville-area tracts (T05) vs. Martinsville city,
Henry County, Virginia and the U.S., ACS 2020-2024 5-year. Same method as scripts/99gg_insurance_helena.py and
scripts/99gh_income_supports_helena.py.

Coverage (people): C27007 Medicaid/means-tested public coverage by age (under 19, 19-64, 65+); B27010 no coverage by
age, and ages 19-64 with employer-based coverage alone.
Households: earnings (B19051), Social Security (B19055), retirement income (B19059), SSI (B19056),
cash public assistance (B19057), SNAP in the past 12 months (B22003).
Tract counts are summed; margins of error by root sum of squares, then the Census proportion formula.
Also writes a bar chart of Medicaid coverage for ages 19-64.
Outputs: analysis/spotlight/coverage_supports_martinsville.csv; posts/spotlight-martinsville-henry/images/09-medicaid.png
"""
import sys
from pathlib import Path
import numpy as np, pandas as pd, requests, matplotlib.pyplot as plt
sys.path.insert(0, str(Path.home() / ".claude/d4tp-process")); sys.path.insert(0, str(Path(__file__).parent))
from d4tp_env import read_env_file
from plot_style import use_house_style, titleblock, credit, INK, INK_DIM, BLUE, MUTED
ROOT = Path(__file__).resolve().parents[1]
KEY = read_env_file(Path.home() / ".claude/d4tp-process/.env")["CENSUS_API_KEY"]
T = pd.read_csv(ROOT / "analysis/spotlight/final_sets.csv", dtype={"tracts": str}).set_index("cand_id").loc["T05"].tracts.split(";")
c = lambda t, ks: [f"{t}_{k:03d}" for k in ks]
M = {
    "medicaid_19_64_pct": (c("C27007", (7, 17)), c("C27007", (6, 16))),
    "medicaid_under19_pct": (c("C27007", (4, 14)), c("C27007", (3, 13))),
    "medicaid_all_pct": (c("C27007", (4, 7, 10, 14, 17, 20)), c("C27007", (1,))),
    "uninsured_19_64_pct": (c("B27010", (33, 50)), c("B27010", (18, 34))),
    "employer_only_19_64_pct": (c("B27010", (20, 36)), c("B27010", (18, 34))),
    "hh_earnings_pct": (c("B19051", (2,)), c("B19051", (1,))),
    "hh_social_security_pct": (c("B19055", (2,)), c("B19055", (1,))),
    "hh_retirement_pct": (c("B19059", (2,)), c("B19059", (1,))),
    "hh_ssi_pct": (c("B19056", (2,)), c("B19056", (1,))),
    "hh_cash_assistance_pct": (c("B19057", (2,)), c("B19057", (1,))),
    "hh_snap_pct": (c("B22003", (2,)), c("B22003", (1,))),
}
cells = sorted({x for n, d in M.values() for x in n + d})
U = "https://api.census.gov/data/2024/acs/acs5"


def get(geo, within=None):
    out = []
    for i in range(0, len(cells), 24):
        part = cells[i:i + 24]; p = {"get": ",".join(x + s for x in part for s in "EM"), "for": geo, "key": KEY}
        if within: p["in"] = within
        r = requests.get(U, params=p, timeout=120); r.raise_for_status(); j = r.json()
        out.append(pd.DataFrame(j[1:], columns=j[0]))
    d = pd.concat(out, axis=1); d = d.loc[:, ~d.columns.duplicated()]
    for x in cells:
        for s in "EM": d[x + s] = pd.to_numeric(d[x + s]).clip(lower=0)
    return d


t = pd.concat([get("tract:*", f"state:51 county:{k}") for k in ("089", "690")]); t = t[(t.state + t.county + t.tract).isin(T)]
assert len(t) == 8
areas = [("The 8 tracts", t), ("Martinsville city", get("county:690", "state:51")), ("Henry County", get("county:089", "state:51")),
         ("Virginia", get("state:51")), ("United States", get("us:1"))]
rows = []
for name, d in areas:
    for m, (num, den) in M.items():
        n = d[[x + "E" for x in num]].sum().sum(); dd = d[[x + "E" for x in den]].sum().sum()
        mn = np.sqrt((d[[x + "M" for x in num]] ** 2).sum().sum()); md = np.sqrt((d[[x + "M" for x in den]] ** 2).sum().sum())
        p = n / dd; inside = mn ** 2 - p ** 2 * md ** 2
        moe = np.sqrt(inside if inside > 0 else mn ** 2 + p ** 2 * md ** 2) / dd
        rows.append(dict(area=name, measure=m, num=round(n), den=round(dd), pct=round(100 * p, 3), moe_pts=round(100 * moe, 2)))
o = pd.DataFrame(rows); o.to_csv(ROOT / "analysis/spotlight/coverage_supports_martinsville.csv", index=False)

use_house_style()
q = o[o.measure == "medicaid_19_64_pct"].set_index("area")
fig, ax = plt.subplots(figsize=(10, 5.6)); fig.subplots_adjust(top=0.78, bottom=0.12, left=0.22, right=0.92)
names = list(q.index)[::-1]
ax.barh(names, q.loc[names, "pct"], color=[BLUE if n == "The 8 tracts" else MUTED for n in names], height=0.6)
for i, n in enumerate(names):
    ax.annotate(f"{q.loc[n, 'pct']:.0f}%", (q.loc[n, "pct"], i), xytext=(8, 0), textcoords="offset points", va="center", color=INK, fontsize=11)
ax.set_xlim(0, 50); ax.set_xticks([]); [ax.spines[s].set_visible(False) for s in ("top", "right", "bottom")]
ax.tick_params(axis="y", length=0, labelsize=11)
titleblock(fig, f"About {q.loc['The 8 tracts', 'pct']:.0f}% of working-age adults here have Medicaid",
           f"People ages 19 to 64 with Medicaid or other means-tested public coverage, 2020-2024. For the 8 tracts,\n"
           f"the margin of error is plus or minus {q.loc['The 8 tracts', 'moe_pts']:.0f} points.")
credit(fig, "Source: U.S. Census Bureau, American Community Survey 2020-2024, table C27007.")
fig.savefig(ROOT / "posts/spotlight-martinsville-henry/images/old-style/09-medicaid.png"); plt.close(fig)

pd.set_option("display.width", 200)
print(o.pivot(index="measure", columns="area", values="pct")[[a for a, _ in areas]].round(1).to_string())
print(o[o.area == "The 8 tracts"][["measure", "num", "den", "pct", "moe_pts"]].to_string(index=False))
