"""Charts for the Medicaid work-rule post (Step 1).

01-map: counties in the 40 expansion states and D.C. that qualify for the high-unemployment
exception today, and those the proposed either-test rule would add.
02-scatter: each expansion-state county's unemployment rate against its share of adults
without a job, with both cut-offs.

Inputs: analysis/workrule/county_table.csv and headline.json (wr04_build.py);
cb_2020_us_county_500k (Connecticut drawn with its 2020 counties; no Connecticut area
qualifies under either test, so all are shown as "neither").
"""
import json
import os
import sys
from pathlib import Path

import geopandas as gpd
import pandas as pd
from shapely.affinity import scale, translate

sys.path.insert(0, os.path.expanduser("~/.claude/d4tp-process"))
import d4tp_chart_style as d4  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "posts" / "medicaid-work-rule-counties" / "images"
OUT.mkdir(parents=True, exist_ok=True)
C = pd.read_csv(ROOT / "analysis/workrule/county_table.csv", dtype={"fips": str})
H = json.loads((ROOT / "analysis/workrule/headline.json").read_text())
HW = H["headline_window"]  # "latest": Nov. 2025 to Oct. 2026 (Eric, Dec. 14, 2026)
UCUT = H["cuts"][HW]["unemp_cut"]
NCUT = H["cuts"][HW]["cni_nojob_cut"]

TODAY, ADDED, NEITHER, NONEXP = d4.SERIES[0], d4.SERIES[1], "#d5dade", "#f5f6f7"


def cat(r):
    if not r.expansion:
        return "nonexp"
    if r.q_unemp_latest:
        return "today"
    if r.q_nojob_cni:
        return "added"
    return "neither"


C["cat"] = C.apply(cat, axis=1)
counts = C[C.expansion].cat.value_counts().to_dict()
assert counts["today"] == H["headline"]["cni_latest"]["a_unemp"]["counties"]
assert counts["added"] == H["headline"]["cni_latest"]["b_nojob_only"]["counties"]

# ---------- 01 map ----------
d4.use()
g = gpd.read_file(f"zip://{ROOT / 'data/raw/tiger/cb_2020_us_county_500k.zip'}")
g = g[~g.STATEFP.isin(["60", "66", "69", "72", "78"])]
g = g.merge(C[["fips", "cat"]], left_on="GEOID", right_on="fips", how="left")
ct = g.STATEFP == "09"
g.loc[ct, "cat"] = "neither"  # 2020 county shapes; no Connecticut planning region qualifies
miss = g[g.cat.isna()]
assert set(miss.GEOID) <= {"15005"}, miss.GEOID.tolist()  # Kalawao, HI: no BLS rate
g.loc[g.cat.isna(), "cat"] = "neither"


def place(sub, crs, sx, anchor_x, anchor_y):
    """Project, scale, then move so the lower-left corner sits at (anchor_x, anchor_y) in EPSG:5070."""
    sub = sub.to_crs(crs).set_crs(5070, allow_override=True)
    sub["geometry"] = sub.geometry.apply(lambda q: scale(q, sx, sx, origin=(0, 0)))
    b = sub.total_bounds
    sub["geometry"] = sub.geometry.apply(lambda q: translate(q, anchor_x - b[0], anchor_y - b[1]))
    return sub


lower = g[~g.STATEFP.isin(["02", "15"])].to_crs(5070)
minx, miny, maxx, maxy = lower.total_bounds
ak = place(g[g.STATEFP == "02"], 3338, 0.35, minx, miny - 0.15e6)
hi = place(g[g.STATEFP == "15"], "ESRI:102007", 1.0, minx + 0.95e6, miny - 0.05e6)
allg = pd.concat([lower, ak, hi])
colors = {"today": TODAY, "added": ADDED, "neither": NEITHER, "nonexp": NONEXP}

fig, ax = d4.figure(1600, 1050)
for k in ("nonexp", "neither", "today", "added"):
    sub = allg[allg.cat == k]
    sub.plot(ax=ax, color=colors[k], edgecolor="#ffffff", linewidth=0.15)
states = allg.dissolve(by="STATEFP")
states.boundary.plot(ax=ax, color="#8a939d", linewidth=0.5)
ax.set_axis_off()
ax.set_aspect("equal")
leg = [("Meets the unemployment test", d4.SERIES_TEXT[0]),
       ("Added by the no-job test", d4.SERIES_TEXT[1]),
       ("Gray: neither test", d4.TEXT_MUTED),
       ("White: no Medicaid expansion", d4.TEXT_MUTED)]
pos = [(0.27, 0.075), (0.63, 0.075), (0.27, 0.03), (0.63, 0.03)]
for (t, c), (px, py), w in zip(leg, pos, ("semibold", "semibold", "normal", "normal")):
    fig.text(px, py, t, color=c, fontsize=d4.NOTE_PT, fontweight=w)
d4.save(fig, OUT / "01-map-either-test.png")
mapcsv = C[C.expansion][["fips", "NAME", "st", "cat", "unemp_latest", "cni_nojob_share"]]
mapcsv.to_csv(OUT / "01-map-either-test.csv", index=False)
d4.write_meta(
    OUT / "01-map-either-test",
    title="Counties that meet the exception test, and those a no-job test adds",
    caption="Counties in the 40 states and D.C. that expanded Medicaid.",
    source="Bureau of Labor Statistics; Census Bureau, American Community Survey 2020-2024",
    alt=(f"Map of U.S. counties. In states that expanded Medicaid, {counts['today']} counties qualify for the "
         f"high-unemployment exception's unemployment test, many in California, Michigan and Alaska. Another {counts['added']} "
         "would qualify if a county could also meet the test on its share of adults without a job. Most of "
         "those are in Kentucky, West Virginia, Virginia, Arkansas, Louisiana and South Dakota."),
    width="full", data_through="October 2026 (unemployment, preliminary); 2020-2024 (jobs)", cadence="Averages",
)

# ---------- 02 scatter ----------
X = C[C.expansion].copy()
fig, ax = d4.figure(1600, 1100)
xmax = 14
for k, col, z, s in (("neither", NEITHER, 1, 14), ("today", TODAY, 3, 22), ("added", ADDED, 3, 22)):
    d = X[X.cat == k]
    ax.scatter(d.unemp_latest.clip(upper=xmax), d.cni_nojob_share, s=s, color=col, alpha=0.85,
               linewidths=0, zorder=z)
ax.axvline(UCUT, color=d4.TEXT_MUTED, lw=1.2, ls="--", zorder=2)
ax.axhline(NCUT, color=d4.TEXT_MUTED, lw=1.2, ls="--", zorder=2)
ax.set_xlim(0, xmax + 0.3)
ax.set_ylim(0, 75)
ax.set_yticks(range(0, 71, 10))
ax.set_xlabel("Unemployment rate, Nov. 2025 to Oct. 2026 (%)")
ax.set_ylabel("Adults 18 to 64 without a job (%)")
ax.text(UCUT + 0.15, 1.5, f"Unemployment test: {UCUT:.1f}%", color=d4.TEXT_MUTED, fontsize=d4.NOTE_PT, va="bottom")
ax.text(0.2, NCUT + 0.8, f"No-job test: {NCUT:.1f}%", color=d4.TEXT_MUTED, fontsize=d4.NOTE_PT,
        ha="left", va="bottom")
ax.text(0.2, 74, "Added by the no-job test", color=d4.SERIES_TEXT[1], fontsize=d4.NOTE_PT,
        fontweight="semibold", va="top")
ax.text(xmax + 0.2, 6, "Meets the unemployment test", color=d4.SERIES_TEXT[0], fontsize=d4.NOTE_PT,
        fontweight="semibold", ha="right")
for f, lab, dx, dy, ha in (("21189", "Owsley County, Ky.", -0.2, 0, "right"),
                           ("46102", "Oglala Lakota County, S.D.", -0.2, 0, "right")):
    r = X[X.fips == f].iloc[0]
    ax.annotate(lab, (r.unemp_latest, r.cni_nojob_share), xytext=(r.unemp_latest + dx, r.cni_nojob_share + dy),
                fontsize=d4.NOTE_PT, color=d4.TEXT, va="center", ha=ha)
n_clip = int((X.unemp_latest > xmax).sum())
d4.save(fig, OUT / "02-scatter-two-tests.png")
X[["fips", "NAME", "st", "cat", "unemp_latest", "cni_nojob_share", "cni_nojob_moe"]].to_csv(
    OUT / "02-scatter-two-tests.csv", index=False)
d4.write_meta(
    OUT / "02-scatter-two-tests",
    title="Two ways to measure hardship in a county",
    caption=(f"Each dot is a county in an expansion state. Rates above {xmax}% are drawn at {xmax}% "
             f"({n_clip} counties)."),
    source="Bureau of Labor Statistics; Census Bureau, American Community Survey 2020-2024",
    alt=(f"Scatter plot of {len(X):,} counties. Unemployment rates run from about 1% to 19%, and the share of "
         "adults 18 to 64 without a job from about 5% to 67%. Counties right of the unemployment cut-off "
         f"({UCUT:.1f}%) meet the unemployment test. {counts['added']} counties sit above the no-job cut-off ({NCUT:.1f}%) "
         "but left of the unemployment cut-off, including Owsley County, Ky., and Oglala Lakota County, S.D."),
    width="wide", data_through="October 2026 (unemployment, preliminary); 2020-2024 (jobs)", cadence="Averages",
)
print(counts, "clipped", n_clip)
