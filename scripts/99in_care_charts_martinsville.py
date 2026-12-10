"""Martinsville and Henry County: home health and personal care aide charts (Eric, 2026-12-09), new site design per CHARTS.md.

Reads analysis/spotlight/care_jobs_martinsville.csv (written by 99im, BLS OEWS May 2025 via the BLS API).
The smallest OEWS area holding Martinsville and Henry County is the Southwest Virginia nonmetropolitan area (5100001),
16 counties and cities; Martinsville and Henry County are 18% of its people. The charts say "this region", never
"Martinsville", for these figures.

10-aides:    home health and personal care aides (SOC 31-1120) per 1,000 jobs: region, Virginia, U.S. (U.S. derived).
10a-care-pay: average annual pay in Martinsville + Henry County, 2025, from BLS QCEW (private): services for the elderly and
             persons with disabilities (NAICS 62412) vs. manufacturing (31-33). Replaced the regional OEWS median pay chart
             (10b-aide-pay, Eric edit 34, 2026-12-10) so the chart shows the local numbers the paragraph before it quotes.
"""
import os, sys
from pathlib import Path
import pandas as pd, matplotlib.pyplot as plt
sys.path.insert(0, str(Path(__file__).parent)); sys.path.insert(0, os.path.expanduser("~/.claude/d4tp-process"))
from common import ROOT
import d4tp_chart_style as d4

d4.use()
OUT = ROOT / "posts/spotlight-martinsville-henry/images"
C = pd.read_csv(ROOT / "analysis/spotlight/care_jobs_martinsville.csv")
RG = "Southwest Virginia nonmetropolitan area (OEWS 5100001)"


def v(geo, m):
    x = C[(C.geography == geo) & (C.year == 2025) & (C.measure == m)].value
    assert len(x) == 1, (geo, m, len(x)); return float(x.iloc[0])


share = v(RG, "pct_of_population_in_martinsville_plus_henry")
SRC = "U.S. Bureau of Labor Statistics, Occupational Employment and Wage Statistics, May 2025"


def bars(stem, names, vals, labels, hi, xmax, rows, src=SRC, data_through="2025-05", **meta):
    fig, ax = d4.figure(1600, 260 + 180 * len(names)); ys = list(range(len(names)))[::-1]
    for yy, n, val, lab in zip(ys, names, vals, labels):
        ax.barh(yy, val, height=0.6, color=d4.ACCENT if n == hi else d4.CONTEXT)
        ax.annotate(lab, (val, yy), xytext=(8, 0), textcoords="offset points", va="center", fontsize=d4.LABEL_PT,
                    fontweight="bold" if n == hi else "normal", color=d4.TEXT)
    ax.set_yticks(ys); ax.set_yticklabels(names, color=d4.TEXT, fontsize=d4.LABEL_PT); ax.set_xlim(0, xmax)
    ax.set_xticks([]); ax.grid(False); ax.spines["bottom"].set_visible(False)
    d4.save(fig, OUT / f"{stem}.png"); plt.close(fig)
    pd.DataFrame(rows, columns=["date", "value", "series"]).to_csv(OUT / f"{stem}.csv", index=False)
    assert len(meta["alt"]) < 500, (stem, len(meta["alt"]))
    d4.write_meta(OUT / stem, source=src, width="column", data_through=data_through, cadence="yearly", **meta)
    print("wrote", stem)


# ---------- 10 aides per 1,000 jobs ----------
m = "oews_home_health_and_personal_care_aides_employment_per_1000_jobs"
per = {"Southwest Virginia region": v(RG, m), "Virginia": v("Virginia", m), "United States": v("United States", m + "_derived")}
n_rg = v(RG, "oews_home_health_and_personal_care_aides_employment")
t = "Home health aides are more common in this region"
bars("10-aides", list(per), list(per.values()), [f"{x:.0f}" for x in per.values()], "Southwest Virginia region", 45,
     [("2025-05", round(x, 1), k) for k, x in per.items()], title=t,
     caption=f"Home health and personal care aides for every 1,000 jobs, May 2025. The region is the 16 counties and cities of the "
             f"Southwest Virginia nonmetropolitan area, from Lee County to Henry County, the smallest area with these figures. "
             f"Martinsville and Henry County hold {share:.0f}% of its people.",
     alt=f"Bar chart titled \"{t}.\" Home health and personal care aides for every 1,000 jobs in May 2025: {per['Southwest Virginia region']:.0f} "
         f"in the Southwest Virginia region, which includes Martinsville and Henry County, {per['Virginia']:.0f} in Virginia and "
         f"{per['United States']:.0f} in the United States. The region had about {n_rg:,.0f} aides.")

# ---------- 10a local care pay vs. factory pay (QCEW) ----------
MH = "Martinsville + Henry County"
care = v(MH, "qcew_private_62412_avg_annual_pay"); fac = v(MH, "qcew_private_31-33_avg_annual_pay")
assert (care, fac) == (28344, 55838), (care, fac)
pct = 100 * care / fac
t3 = "Care jobs here pay about half of factory pay"
pay3 = {"Factory jobs": fac, "Care for older and disabled people": care}
bars("10a-care-pay", list(pay3), list(pay3.values()), [f"${x:,.0f}" for x in pay3.values()], "Care for older and disabled people", 70000,
     [("2025", x, k) for k, x in pay3.items()], title=t3,
     src="U.S. Bureau of Labor Statistics, Quarterly Census of Employment and Wages, 2025", data_through="2025",
     caption="Average yearly pay at private employers in Martinsville city and Henry County, 2025. Care jobs are those at businesses "
             "that provide services for the elderly and people with disabilities. Factory jobs are all manufacturing.",
     alt=f"Bar chart titled \"{t3}.\" Average yearly pay at private employers in Martinsville and Henry County in 2025: "
         f"${fac:,.0f} in factory jobs and ${care:,.0f} in services for the elderly and people with disabilities.")
for ext in ("png", "csv", "meta.json"):
    (OUT / f"10b-aide-pay.{ext}").unlink(missing_ok=True)
print(f"aides per 1,000: {per}; care pay {care:,.0f} = {pct:.1f}% of factory {fac:,.0f}")
