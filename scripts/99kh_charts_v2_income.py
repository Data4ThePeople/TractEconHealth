"""income-health-viz: the county life expectancy chart and the cover in the new site design (December 28, 2026).

Same saved data, numbers, scales and chart type as scripts/31_charts.py and 32_hero.py; only the look changes, per
~/.claude/d4tp-process/CHARTS.md. The cover uses the layout in PROCESS.md, Step 2d, "Words on a chart hero".
Nothing is downloaded. Writes to posts/income-health-viz/images/v2/.

    .venv/bin/python scripts/99kh_charts_v2_income.py
"""
import json, os, sys
from pathlib import Path
import matplotlib.patheffects as pe, matplotlib.pyplot as plt, numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).parent)); sys.path.insert(0, os.path.expanduser("~/.claude/d4tp-process"))
from common import PROC, ROOT
import d4tp_chart_style as d4

d4.use()
OUT = ROOT / "posts/income-health-viz/images/v2"; OUT.mkdir(parents=True, exist_ok=True)
HALO = [pe.withStroke(linewidth=4, foreground=d4.BG)]


def median_line(x, y, groups=20):
    """Same rule as the viz: 20 equal-count groups along x, median x and median y of each."""
    o = np.argsort(x, kind="stable"); xs, ys = x[o], y[o]; cut = [int(np.floor(b * len(xs) / groups)) for b in range(groups + 1)]
    return np.array([(np.median(xs[a:b]), np.median(ys[a:b])) for a, b in zip(cut, cut[1:])])


def rank_corr(x, y):
    return float(np.corrcoef(pd.Series(x).rank(), pd.Series(y).rank())[0, 1])


def middle_line(ax, line):
    ax.plot(line[:, 0] / 1000, line[:, 1], color=d4.SERIES[1], lw=3.6, zorder=4,
            path_effects=[pe.Stroke(linewidth=6.5, foreground=d4.BG), pe.Normal()])


# ---------- 01 county income and life expectancy ----------
c = pd.read_parquet(PROC / "counties.parquet"); c = c[c.med_hh_income.notna() & c.life_expectancy.notna()]
x, y = c.med_hh_income.to_numpy(float), c.life_expectancy.to_numpy(float)
line, rho = median_line(x, y), rank_corr(x, y)
fit = json.loads((ROOT / "analysis/county_results.json").read_text())["life_expectancy__med_hh_income"]
k, share = fit["k"], round(100 * fit["slope_above"] / fit["slope_below"]); kr = round(k / 5000) * 5000
raw = pd.read_csv(ROOT / "data/raw/chr/analytic_supplement_20260325.csv", dtype=str).set_index("fipscode")
top = c.life_expectancy.idxmax(); lo, hi = (float(raw.loc[top, q]) for q in ("v147_cilow", "v147_cihigh"))
# every number the published picture shows
got = (len(c), f"{rho:.2f}", f"{line[0, 1]:.1f}", f"{line[-1, 1]:.1f}", kr, share, c.loc[top, "name"], int(c.loc[top, "pop"]),
       f"{c.loc[top, 'life_expectancy']:.1f}", f"{lo:.0f}", f"{hi:.0f}")
assert got == (2869, "0.73", "70.7", "80.8", 75000, 36, "Oliver County, North Dakota", 1839, "107.9", "79", "137"), got

fig, ax = d4.figure(1600, 1150)
ax.scatter(x / 1000, y, s=12, color=d4.SERIES[0], alpha=0.35, linewidths=0, zorder=2)
ax.axvline(k / 1000, color=d4.TEXT_MUTED, lw=1.2, ls=(0, (4, 4)), zorder=1)
middle_line(ax, line)
for (lx, ly), ha, dx in ((line[0], "right", -8), (line[-1], "left", 8)):
    ax.annotate(f"{ly:.1f}\nyears" if ha == "right" else f"{ly:.1f} years", (lx / 1000, ly), xytext=(dx, 0), textcoords="offset points", ha=ha, va="center", zorder=5,
                fontsize=d4.NOTE_PT, fontweight="semibold", color=d4.SERIES_TEXT[1], path_effects=HALO)
ax.annotate(f"Oliver County, N.D., {int(c.loc[top, 'pop']):,} people: {c.loc[top, 'life_expectancy']:.1f} years\n"
            f"from very few deaths. Its published range\nruns {lo:.0f} to {hi:.0f} years.",
            (c.loc[top, "med_hh_income"] / 1000, c.loc[top, "life_expectancy"]), xytext=(9, 8), textcoords="offset points",
            fontsize=d4.NOTE_PT, color=d4.TEXT_MUTED, va="top", bbox=dict(fc=d4.BG, ec="none", pad=1), zorder=3)
ax.annotate(f"Gains slow above about ${kr:,.0f}:\nabove it, life expectancy rises\nabout {share}% as fast, but keeps rising",
            (k / 1000, 50), xytext=(9, 8), textcoords="offset points", fontsize=d4.NOTE_PT, color=d4.TEXT, va="bottom",
            bbox=dict(fc=d4.BG, ec="none", pad=1), zorder=3)
ax.set_xlim(20, np.ceil(x.max() / 10000) * 10 + 5); ax.set_ylim(50, 110)
ax.set_xticks(range(20, 181, 40)); ax.xaxis.set_major_formatter(lambda v, _: f"${int(v)}k")
ax.tick_params(axis="x", pad=13); ax.set_xlabel("Median household income, 2020-2024"); ax.set_ylabel("Life expectancy at birth (years)")
stem = OUT / "01-county-life-expectancy"
d4.save(fig, f"{stem}.png"); plt.close(fig)
pts = pd.DataFrame({"date": "2021-2023", "value": y, "series": c["name"].to_numpy(), "median_household_income": x})
mid = pd.DataFrame({"date": "2021-2023", "value": line[:, 1], "median_household_income": line[:, 0],
                    "series": [f"Middle county, income group {i} of 20" for i in range(1, 21)]})
pd.concat([pts, mid]).to_csv(f"{stem}.csv", index=False)
d4.write_meta(stem, title="Life expectancy rises with county income", width="wide", data_through="2023",
              caption=f"Each dot is one of {len(c):,} counties. The orange line joins the middle county in each of 20 equal-size income "
                      "groups. Counties under 500 people, mostly group quarters, or in Kentucky and Pennsylvania are left out.",
              source="County Health Rankings & Roadmaps, March 2026 release, from NCHS mortality files (life expectancy 2021-2023); "
                     "U.S. Census Bureau, American Community Survey 2020-2024 (income)",
              method_link="https://github.com/Data4ThePeople/TractEconHealth/blob/main/DATASETS.md",
              alt=f"Scatter plot of {len(c):,} U.S. counties as blue dots, median household income across and life expectancy up. An orange "
                  f"line through the middle county in each of 20 equal-size income groups climbs from {line[0, 1]:.1f} years at about "
                  f"${round(line[0, 0], -3):,.0f} to {line[-1, 1]:.1f} years at about ${round(line[-1, 0], -3):,.0f}. A dashed line at about "
                  f"${kr:,.0f} marks where gains slow: above it, life expectancy rises about {share}% as fast, but keeps rising. One outlier, "
                  f"Oliver County, North Dakota, shows {c.loc[top, 'life_expectancy']:.1f} years from very few deaths.")

# ---------- cover ----------
t = pd.read_parquet(PROC / "tracts.parquet"); t = t[t.med_hh_income.notna()]
x, y = t.med_hh_income.to_numpy(float), t.health_index.to_numpy(float); cap = x >= 250001  # reported only as "$250,000 or more"
assert (len(x), int(cap.sum()), f"{rank_corr(x, y):.2f}") == (77708, 541, "0.82")
line = median_line(x, y)
W, H = 1680, 1080
fig = plt.figure(figsize=(W / 200, H / 200), dpi=200)
ax = fig.add_axes([800 / W, 235 / H, 712 / W, 665 / H])
ax.scatter(x[~cap] / 1000, y[~cap], s=1.1, color=d4.SERIES[0], alpha=0.20, linewidths=0, zorder=2, rasterized=True)
middle_line(ax, line)
ax.annotate("Middle tract", (line[-1, 0] / 1000, line[-1, 1]), xytext=(-4, -20), textcoords="offset points", ha="center", va="top",
            fontsize=30 * 0.36, fontweight="semibold", color=d4.SERIES_TEXT[1], path_effects=HALO, zorder=5)
ax.set_xlim(0, 250); ax.set_ylim(0, 100); ax.set_yticks(range(0, 101, 20)); ax.set_xticks(range(0, 251, 50))
ax.set_xticklabels([f"${v}k" if v else "$0" for v in range(0, 251, 50)])
ax.tick_params(labelsize=26 * 0.36, pad=5); ax.tick_params(axis="x", pad=9)
ax.set_xlabel("Median household income", fontsize=28 * 0.36, labelpad=6)
ax.set_ylabel("Health index (higher is healthier)", fontsize=28 * 0.36, labelpad=6)
put = lambda y, s, size, font, col, w: fig.text(140 / W, 1 - y / H, s, fontsize=size * 0.36, family=font, color=col, fontweight=w, va="top")
yy = 330
fig.add_artist(plt.Rectangle((140 / W, 1 - (yy + 8) / H), 64 / W, 8 / H, color=d4.ACCENT, transform=fig.transFigure))
put(yy + 40, "INTERACTIVE CHART", 30, "Inter", d4.ACCENT, "semibold"); yy += 102
for s in ("Income and", "health by", "neighborhood"):
    put(yy, s, 64, "Schibsted Grotesk", d4.TEXT, "bold"); yy += 76
yy += 26
for s in ("Each dot is a", "U.S. census tract"):
    put(yy, s, 36, "Inter", d4.TEXT_MUTED, "normal"); yy += 48
put(942, "Data 4 The People", 28, "Inter", d4.TEXT, "semibold")
d4.save(fig, OUT / "income-health-viz-hero-1680x1080.png"); plt.close(fig)
print("matched:", got)
