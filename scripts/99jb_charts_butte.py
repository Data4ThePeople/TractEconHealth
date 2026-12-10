"""Butte spotlight (M002) charts in the site design (~/.claude/d4tp-process/CHARTS.md), 2026-12-10.

Data come from analysis/spotlight/butte/*.csv (99ja_data_butte.py), key_measures.csv (78) and the 2020 TIGER files.
Each chart writes a PNG, a CSV (date, value, series) and a .meta.json (title, caption, source, alt) to
posts/spotlight-butte/images/. The cleanup chart waits for the sourcing pass (sourced/butte_verify.md).
Berkeley Pit location: a marked point, not an outline (TIGER area water does not include the pit).
"""
import os, sys
from pathlib import Path
import pandas as pd, geopandas as gpd, matplotlib.pyplot as plt
from shapely.geometry import box, Point
sys.path.insert(0, str(Path(__file__).parent)); sys.path.insert(0, os.path.expanduser("~/.claude/d4tp-process"))
from common import ROOT, RAW
import d4tp_chart_style as d4

d4.use()
A = ROOT / "analysis/spotlight"; B = A / "butte"; OUT = ROOT / "posts/spotlight-butte/images"; OUT.mkdir(parents=True, exist_ok=True)
C0, C1 = d4.SERIES[0], d4.SERIES[1]
pct = plt.FuncFormatter(lambda v, _: f"{v:.0f}%"); com = plt.FuncFormatter(lambda v, _: f"{v:,.0f}")
TR = ["30093000101", "30093000102"]


def out(fig, stem, rows, **meta):
    d4.save(fig, OUT / f"{stem}.png"); plt.close(fig)
    pd.DataFrame(rows, columns=["date", "value", "series"]).to_csv(OUT / f"{stem}.csv", index=False)
    d4.write_meta(OUT / stem, **meta); print("wrote", stem)


def style(ax):
    ax.grid(axis="y", color=d4.GRID, lw=1); ax.tick_params(length=0)
    for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(d4.GRID)


# ---------- 00 key measures ----------
K = pd.read_csv(A / "key_measures.csv"); K = K[K.cand_id == "M002"]
LABEL = {"Median household income": "Median household income", "Poverty rate (%)": "People in poverty",
         "Unemployment rate (%)": "Unemployment rate", "Households on SNAP (%)": "Households on SNAP",
         "Homes vacant (%)": "Homes vacant", "Life expectancy (years)": "Life expectancy at birth",
         "Fair or poor health (%)": "Adults in fair or poor health", "Diabetes (%)": "Adults with diabetes",
         "High blood pressure (%)": "Adults with high blood pressure", "Frequent mental distress (%)": "Adults with frequent mental distress"}
fmt = lambda m, v: f"${round(v, -2):,.0f}" if m.startswith("Median") else (f"{v:.1f} yrs" if m.startswith("Life") else f"{v:.0f}%")
fig = plt.figure(figsize=(1600 / d4.DPI, 2000 / d4.DPI), dpi=d4.DPI)
x0, x1, xv, xu = 0.05, 0.95, 0.78, 0.95; y = 0.95; rows = []
for side, head in (("economic", "Economy"), ("health", "Health")):
    fig.text(x0, y, head, fontsize=d4.LABEL_PT + 2, fontweight="bold", color=d4.TEXT, va="bottom")
    fig.text(xv, y, "Butte tracts", fontsize=d4.TICK_PT, fontweight="semibold", color=d4.SERIES_TEXT[0], ha="right", va="bottom")
    fig.text(xu, y, "U.S.", fontsize=d4.TICK_PT, fontweight="semibold", color=d4.TEXT_MUTED, ha="right", va="bottom")
    y -= 0.012
    for r in K[K.side == side].itertuples():
        fig.add_artist(plt.Line2D([x0, x1], [y, y], color=d4.GRID, lw=1, transform=fig.transFigure))
        yc = y - 0.035
        fig.text(x0, yc, LABEL[r.measure], fontsize=d4.LABEL_PT, color=d4.TEXT, va="center")
        fig.text(xv, yc, fmt(r.measure, r.value), fontsize=d4.LABEL_PT + 4, fontweight="bold", color=d4.TEXT, ha="right", va="center")
        fig.text(xu, yc, fmt(r.measure, r.us_value), fontsize=d4.LABEL_PT, color=d4.TEXT_MUTED, ha="right", va="center")
        mx = max(r.value, r.us_value)
        for j, (v, c) in enumerate(((r.value, d4.ACCENT), (r.us_value, d4.CONTEXT))):
            fig.add_artist(plt.Rectangle((x0, yc - 0.028 - j * 0.011), 0.52 * v / mx, 0.007, color=c, lw=0, transform=fig.transFigure))
        dt = "2010-2015" if r.measure.startswith("Life") else ("2023" if side == "health" else "2020-2024")
        rows += [(dt, r.value, f"Butte tracts: {r.measure}"), (dt, r.us_value, f"United States: {r.measure}")]
        y -= 0.082
    y -= 0.05
kv = K.set_index("measure").value
out(fig, "00-key-measures", rows, title="Uptown and South Central Butte by the numbers",
    caption="Two census tracts in Butte compared with the United States. Blue bars are the Butte tracts; gray bars are the U.S.",
    source="Census Bureau, American Community Survey 2020-2024; CDC PLACES 2025; USALEEP 2010-2015",
    alt=(f"Table comparing two Butte census tracts with the U.S. Median household income ${round(kv['Median household income'], -2):,.0f} "
         f"vs. $80,700. Poverty {kv['Poverty rate (%)']:.0f}% vs. 12%. Unemployment {kv['Unemployment rate (%)']:.0f}% vs. 5%. "
         f"SNAP {kv['Households on SNAP (%)']:.0f}% vs. 12%. Vacant homes {kv['Homes vacant (%)']:.0f}% vs. 10%. "
         f"Life expectancy {kv['Life expectancy (years)']:.1f} vs. 78.7 years. Fair or poor health {kv['Fair or poor health (%)']:.0f}% vs. 20%. "
         f"Diabetes {kv['Diabetes (%)']:.0f}% vs. 12%. High blood pressure {kv['High blood pressure (%)']:.0f}% vs. 34%. "
         f"Frequent mental distress {kv['Frequent mental distress (%)']:.0f}% vs. 17%."),
    data_through="2024")

# ---------- 00b locator ----------
CRS = "EPSG:32612"
alltr = gpd.read_file(RAW / "tiger" / "cb_2020_us_tract_500k.shp")
cty = alltr[alltr.GEOID.str[:5] == "30093"].to_crs(CRS); tr = cty[cty.GEOID.isin(TR)]; assert len(tr) == 2
rd = gpd.read_file(f"zip://{RAW / 'tiger/roads/tl_2024_30093_roads.zip'}")
rd = rd[rd.FULLNAME.fillna("").isin(["I- 15", "I- 90"])].to_crs(CRS)
st = gpd.read_file(f"zip://{RAW / 'tiger' / 'cb_2020_us_state_500k.zip'}").to_crs(CRS)
pit = gpd.GeoSeries([Point(-112.5108, 46.0169)], crs=4326).to_crs(CRS)[0]   # Berkeley Pit, approximate center
uptown = gpd.GeoSeries([Point(-112.5348, 46.0130)], crs=4326).to_crs(CRS)[0]  # Uptown Butte (Park and Main streets)
bx0, by0, bx1, by1 = tr.total_bounds; pad = 1800; frame = box(bx0 - pad, by0 - pad, bx1 + pad, by1 + pad)
fig, ax = d4.figure(1600, 1400)
cty.clip(frame).plot(ax=ax, color=d4.BG_SUBTLE, edgecolor=d4.GRID, lw=0.8)
tr.plot(ax=ax, color=d4.ACCENT, alpha=0.35, lw=0); tr.dissolve().boundary.plot(ax=ax, color=d4.ACCENT, lw=2.5)
rd.clip(frame).plot(ax=ax, color=d4.TEXT_MUTED, lw=2)
ax.plot([pit.x], [pit.y], marker="o", ms=22, color=d4.SERIES[1], alpha=0.85, mec="white")
ax.annotate("Berkeley Pit", (pit.x, pit.y), xytext=(18, 4), textcoords="offset points", color=d4.SERIES_TEXT[1],
            fontsize=d4.LABEL_PT, fontweight="semibold", va="center")
ax.plot([uptown.x], [uptown.y], marker="o", ms=7, color=d4.TEXT)
ax.annotate("Uptown", (uptown.x, uptown.y), xytext=(-10, 8), textcoords="offset points", ha="right", color=d4.TEXT, fontsize=d4.LABEL_PT)
q = rd[rd.FULLNAME == "I- 90"].clip(frame).union_all().interpolate(0.3, normalized=True)
ax.annotate("I-15 and I-90", (q.x, q.y), xytext=(-14, -34), textcoords="offset points", ha="right", color=d4.TEXT_MUTED, fontsize=d4.TICK_PT, fontweight="semibold")
ax.set_xlim(frame.bounds[0], frame.bounds[2]); ax.set_ylim(frame.bounds[1], frame.bounds[3]); ax.set_axis_off()
ins = fig.add_axes([0.03, 0.74, 0.26, 0.20]); mt = st[st.STUSPS == "MT"]
mt.plot(ax=ins, color=d4.BG_SUBTLE, edgecolor=d4.CONTEXT, lw=0.8)
c = tr.union_all().centroid; ins.plot([c.x], [c.y], marker="o", ms=8, color=d4.ACCENT, mec="white"); ins.set_axis_off()
ins.annotate("Montana", (0.5, -0.06), xycoords="axes fraction", color=d4.TEXT_MUTED, fontsize=d4.NOTE_PT, ha="center")
out(fig, "00b-locator", [("2020", 2, "census tracts in this story")], title="Uptown and South Central Butte, next to the Berkeley Pit",
    caption="The two census tracts in this story (blue) cover Uptown Butte and the neighborhoods south of it. The orange dot marks the Berkeley Pit. Gray lines are I-15 and I-90.",
    source="Census Bureau 2020 tracts and TIGER/Line roads", width="column",
    alt="Map of Butte, Montana. Two census tracts shaded blue cover Uptown Butte and the neighborhoods south of it. "
        "An orange dot just east of the shaded area marks the Berkeley Pit. Interstates 15 and 90 run along the south edge. "
        "A small inset map of Montana marks Butte in the southwest part of the state.")

# ---------- 01 county population ----------
P = pd.read_csv(B / "population.csv"); p0 = P.set_index("year")["pop"]
drop = round(100 * (1 - p0[2020] / p0[1920]))
fig, ax = d4.figure(); style(ax)
ax.plot(P.year, P["pop"], color=d4.ACCENT, lw=d4.LINE_PT, marker="o", ms=5)
for yy in (1920, 2020):
    ax.annotate(f"{p0[yy]:,.0f}", (yy, p0[yy]), xytext=(0, 10), textcoords="offset points", ha="center",
                fontsize=d4.LABEL_PT, fontweight="semibold", color=d4.TEXT)
ax.set_ylim(0, 70000); ax.yaxis.set_major_formatter(com); ax.set_xticks(range(1900, 2021, 20))
out(fig, "01-population", [(int(y), int(v), "Silver Bow County population") for y, v in p0.items()],
    title=f"Silver Bow County has {drop}% fewer people than in 1920",
    caption="People living in Silver Bow County, which includes Butte, at each census, 1900 to 2020.",
    source="Census Bureau decennial counts (NBER county file, 1900-1990; Census 2000-2020)", data_through="2020",
    alt=f"Line chart of Silver Bow County population at each census. It rose from {p0[1900]:,} in 1900 to a peak of {p0[1920]:,} in 1920, "
        f"then fell almost every decade to {p0[1990]:,} in 1990. It has stayed near 34,000 to 35,000 since, at {p0[2020]:,} in 2020, "
        f"{drop}% below the 1920 peak.")

# ---------- 02 mining jobs ----------
M = pd.read_csv(B / "mining_jobs.csv"); m = M.set_index("year").mining
pk = int(m.idxmax()); lo = 1984
fig, ax = d4.figure(); style(ax)
for sysn in ("SIC", "NAICS"):
    s = M[M.system == sysn]
    ax.plot(s.year, s.mining, color=d4.ACCENT, lw=d4.LINE_PT, marker="o", ms=3.5)
ax.axvline(2000.5, color=d4.GRID, lw=1.2, ls="--")
ax.annotate("Industry codes\nchange in 2001", (2001, 3300), fontsize=d4.NOTE_PT, color=d4.TEXT_MUTED, va="top")
ax.annotate(f"{m[pk]:,.0f} in {pk}", (pk, m[pk]), xytext=(10, 4), textcoords="offset points", fontsize=d4.LABEL_PT, fontweight="semibold")
ax.annotate(f"{m[lo]:,.0f} in {lo}", (lo, m[lo]), xytext=(8, -18), textcoords="offset points", fontsize=d4.LABEL_PT, fontweight="semibold")
ax.set_ylim(0, 4000); ax.yaxis.set_major_formatter(com)
out(fig, "02-mining-jobs", [(int(y), v, "Mining jobs in Silver Bow County") for y, v in m.items() if pd.notna(v)],
    title=f"Mining jobs fell {round(100 * (1 - m[lo] / m[pk]))}% from {pk} to {lo}",
    caption="Mining jobs located in Silver Bow County, 1969 to 2022. Gaps are years the Bureau of Economic Analysis did not publish the number to protect company data.",
    source="Bureau of Economic Analysis, CAEMP25 employment by industry", data_through="2022",
    alt=f"Line chart of mining jobs in Silver Bow County. About 2,800 in 1969, rising to a peak of {m[pk]:,.0f} in {pk}, then falling to "
        f"{m[1980]:,.0f} in 1980, {m[1982]:,.0f} in 1982 and {m[lo]:,.0f} in {lo}. The count recovered to about 500 to 650 from the late 1980s "
        f"through the late 1990s, fell to 375 in 2000 and was {m[2022]:,.0f} in 2022. Some years are missing because the government withheld them.")

# ---------- 03 poverty ----------
PV = pd.read_csv(B / "poverty.csv"); X = {"1990": 1990, "2000": 2000, "2008-2012": 2010, "2020-2024": 2022}
PV["x"] = PV.year.map(X); pv = PV.pivot(index="year", columns="area", values="value")
fig, ax = d4.figure(); style(ax)
for nm, c, lab in (("Uptown and South Central Butte", d4.ACCENT, "Butte tracts"), ("Silver Bow County", C1, "Silver Bow County"),
                   ("United States", d4.CONTEXT, "U.S.")):
    s = PV[PV.area == nm].sort_values("x"); ax.plot(s.x, s.value, color=c, lw=d4.LINE_PT, marker="o", ms=6)
    ax.annotate(lab, (s.x.iloc[-1], s.value.iloc[-1]), xytext=(8, 0), textcoords="offset points", va="center",
                color=c if c != d4.CONTEXT else d4.TEXT_MUTED, fontsize=d4.LABEL_PT, fontweight="semibold")
t2 = PV[PV.area == "Tract 1.02"].iloc[0]
ax.plot([t2.x], [t2.value], marker="D", ms=7, color=d4.ACCENT, mfc="white")
ax.annotate(f"Tract 1.02: {t2.value:.0f}%", (t2.x, t2.value), xytext=(-8, 0), textcoords="offset points", ha="right", va="center", fontsize=d4.NOTE_PT, color=d4.SERIES_TEXT[0])
ax.set_ylim(0, 50); ax.yaxis.set_major_formatter(pct); ax.set_xticks(list(X.values())); ax.set_xticklabels(["1990", "2000", "2008-12", "2020-24"])
ax.set_xlim(1987, 2030)
out(fig, "03-poverty", [(r.year, round(r.value, 1), r.area) for r in PV.itertuples()],
    title="About one in three people here has been poor since 1990",
    caption="Share of people below the federal poverty line. Butte tracts are the 2020 tracts 1.01 and 1.02, which match the old tract 1.",
    source="Census Bureau, 1990 and 2000 censuses (NHGIS) and American Community Survey 5-year estimates", data_through="2024",
    alt=f"Line chart of the poverty rate, 1990 to 2020-2024. The Butte tracts were at {pv.loc['1990','Uptown and South Central Butte']:.0f}% in 1990, "
        f"{pv.loc['2000','Uptown and South Central Butte']:.0f}% in 2000, {pv.loc['2008-2012','Uptown and South Central Butte']:.0f}% in 2008-2012 "
        f"and {pv.loc['2020-2024','Uptown and South Central Butte']:.0f}% in 2020-2024. Silver Bow County stayed between 15% and 17%, and the U.S. "
        f"between 12% and 15%. Tract 1.02 alone was at {t2.value:.0f}% in 2020-2024.")

# ---------- 04 matched health ----------
H = pd.read_csv(B / "health.csv"); hm = H.pivot(index="measure", columns="area", values="value")
mcol = [c for c in hm.columns if c.startswith("Matched U.S. tracts")][0]; n = mcol.split("n=")[1].rstrip(")")
MS = [("smoking", "Smoking"), ("copd", "COPD"), ("fair_poor_health", "Fair or poor health"), ("diabetes", "Diabetes")]
fig, ax = d4.figure(1600, 1000); style(ax)
w = 0.26; xs = range(len(MS))
for j, (col, c, lab) in enumerate((("Tract 1.02", d4.ACCENT, "Tract 1.02"), (mcol, C1, f"{n} U.S. tracts with the same smoking and income"),
                                   ("U.S. tract median", d4.CONTEXT, "All U.S. tracts"))):
    v = [hm.loc[k, col] for k, _ in MS]
    ax.bar([x + (j - 1) * w for x in xs], v, w, color=c, label=lab)
    for x, vv in zip(xs, v): ax.text(x + (j - 1) * w, vv + 0.8, f"{vv:.0f}%", ha="center", fontsize=d4.NOTE_PT, color=d4.TEXT)
ax.set_xticks(list(xs)); ax.set_xticklabels([l for _, l in MS]); ax.yaxis.set_major_formatter(pct); ax.set_ylim(0, 65); ax.set_yticks(range(0, 51, 10))
ax.legend(frameon=False, loc="upper left", fontsize=d4.NOTE_PT)
out(fig, "04-health-matched", [("2023", round(hm.loc[k, c], 1), f"{c}: {l}") for k, l in MS for c in ("Tract 1.02", mcol, "U.S. tract median")],
    title="Tract 1.02 matches tracts with the same smoking and income",
    caption=(f"Share of adults, model estimates. The middle bar is the median of the {n} U.S. tracts whose smoking rate is within 2 points of tract 1.02's "
             "and whose share of people at or above twice the poverty line is within 5 points."),
    source="CDC PLACES 2025; Census Bureau, American Community Survey 2020-2024", data_through="2023",
    alt=(f"Bar chart of four adult health measures. Smoking: tract 1.02 {hm.loc['smoking','Tract 1.02']:.0f}%, similar tracts {hm.loc['smoking',mcol]:.0f}%, all tracts {hm.loc['smoking','U.S. tract median']:.0f}%. "
         f"COPD: {hm.loc['copd','Tract 1.02']:.0f}%, {hm.loc['copd',mcol]:.0f}%, {hm.loc['copd','U.S. tract median']:.1f}%. "
         f"Fair or poor health: {hm.loc['fair_poor_health','Tract 1.02']:.0f}%, {hm.loc['fair_poor_health',mcol]:.0f}%, {hm.loc['fair_poor_health','U.S. tract median']:.0f}%. "
         f"Diabetes: {hm.loc['diabetes','Tract 1.02']:.0f}%, {hm.loc['diabetes',mcol]:.0f}%, {hm.loc['diabetes','U.S. tract median']:.0f}%. "
         "Tract 1.02 is close to or below the similar tracts on each."))

# ---------- 05 life expectancy by tract ----------
D = pd.read_csv(B / "deaths.csv"); le = D[D.measure == "life_expectancy_2010_2015"].copy()
le["lab"] = le.area.str[-4:].str[:2].str.lstrip("0").radd("Tract "); le = le.sort_values("value")
fig, ax = d4.figure(1600, 1000); ax.grid(axis="x", color=d4.GRID, lw=1); ax.tick_params(length=0)
for s in ("top", "right", "bottom"): ax.spines[s].set_visible(False)
cols = [d4.ACCENT if l == "Tract 1" else d4.CONTEXT for l in le.lab]
ax.barh(le.lab, le.value, color=cols)
for i, v in enumerate(le.value): ax.text(v + 0.3, i, f"{v:.1f}", va="center", fontsize=d4.NOTE_PT)
ax.set_xlim(60, 82); ax.set_xticks(range(60, 81, 5)); ax.invert_yaxis()
ax.set_yticks(range(len(le))); ax.set_yticklabels([l + (" (this story)" if l == "Tract 1" else "") for l in le.lab])
out(fig, "05-life-expectancy", [("2010-2015", v, l) for l, v in zip(le.lab, le.value)],
    title="Old tract 1 had the shortest lives in the county",
    caption="Life expectancy at birth, 2010-2015, for Silver Bow County's eight 2010 census tracts. Tract 1 is now tracts 1.01 and 1.02. The axis starts at 60 years.",
    source="National Center for Health Statistics, USALEEP", data_through="2015",
    alt="Bar chart of life expectancy at birth, 2010-2015, for Silver Bow County's eight census tracts. Tract 1, the area in this story, is lowest at "
        f"{le.value.min():.1f} years. The other seven range from {le.value.iloc[1]:.1f} to {le.value.max():.1f} years.")

# ---------- 06 Medicaid ----------
MD = pd.read_csv(B / "medicaid.csv").set_index("area")
order = [("Tract 1.02", "Tract 1.02"), ("Uptown and South Central Butte", "Butte tracts"), ("Silver Bow County", "Silver Bow County"),
         ("Montana", "Montana"), ("United States", "U.S.")]
fig, ax = d4.figure(1600, 900); ax.grid(axis="x", color=d4.GRID, lw=1); ax.tick_params(length=0)
for s in ("top", "right", "bottom"): ax.spines[s].set_visible(False)
v = [MD.loc[k, "pct_19_64"] for k, _ in order]
ax.barh([l for _, l in order], v, color=[d4.ACCENT, d4.ACCENT, d4.CONTEXT, d4.CONTEXT, d4.CONTEXT]); ax.invert_yaxis()
for i, vv in enumerate(v): ax.text(vv + 0.8, i, f"{vv:.0f}%", va="center", fontsize=d4.LABEL_PT)
ax.xaxis.set_major_formatter(pct); ax.set_xlim(0, 65)
out(fig, "06-medicaid", [("2020-2024", round(MD.loc[k, "pct_19_64"], 1), l) for k, l in order],
    title=f"About {round(v[1])}% of working-age adults here have Medicaid",
    caption="People ages 19 to 64 with Medicaid or other public coverage based on income.",
    source="Census Bureau, American Community Survey 2020-2024, table C27007", data_through="2024",
    alt=f"Bar chart of the share of people ages 19 to 64 with Medicaid or other public coverage based on income, 2020-2024. Tract 1.02 {v[0]:.0f}%. Both Butte tracts together "
        f"{v[1]:.0f}%. Silver Bow County {v[2]:.0f}%. Montana {v[3]:.0f}%. U.S. {v[4]:.0f}%.")

# ---------- 07 timeline: mines close, cleanup ----------
EV = [(1955, "Berkeley Pit opens", 0), (1975, "Underground mining ends", 0), (1980, "Anaconda smelter closes", 0),
      (1982, "Pumps shut off; pit begins to fill", 0), (1983, "Last company mine stops", 0), (1983, "Silver Bow Creek put on Superfund list", 1),
      (1987, "Butte area added to\nSuperfund site", 1), (1988, "Yard and attic cleanup begins", 1),
      (2019, "3,495 homes checked; 795 attics,\n484 yards cleaned", 1), (2026, "Stricter lead level adds\nmore than 7,000 properties", 1)]
fig, ax = d4.figure(1600, 1300); ax.set_axis_off()
n = len(EV); ax.plot([0.16, 0.16], [0, n - 1], color=d4.GRID, lw=3)
for i, (y, t, k) in enumerate(EV):
    yy = n - 1 - i; c = d4.SERIES[1] if k == 0 else d4.ACCENT; tc = d4.SERIES_TEXT[1] if k == 0 else d4.SERIES_TEXT[0]
    ax.text(0.12, yy, str(y), ha="right", va="center", fontsize=d4.LABEL_PT, fontweight="bold", color=d4.TEXT)
    ax.plot([0.16], [yy], marker="o", ms=12, color=c, mec="white")
    ax.text(0.20, yy, t.replace("\n", " "), ha="left", va="center", fontsize=d4.LABEL_PT, color=tc)
ax.text(0.20, n - 0.1, "Orange: mines and smelter close.  Blue: Superfund cleanup.", fontsize=d4.NOTE_PT, color=d4.TEXT_MUTED, va="bottom")
ax.set_xlim(0, 1); ax.set_ylim(-0.6, n + 0.4)
out(fig, "07-timeline", [(y, 1, t.replace("\n", " ")) for y, t, k in EV], title="From open pit to cleanup, 1955 to 2026",
    caption="Mine and smelter closings (orange, above the line) and Superfund cleanup steps (blue, below).",
    source="Montana Bureau of Mines and Geology; EPA; BPSOU", width="column",
    alt="Timeline from 1955 to 2026. First, mine closings: Berkeley Pit opens 1955, underground mining ends 1975, Anaconda smelter "
        "closes 1980, pumps shut off and the pit begins to fill 1982, last company mine stops 1983. Then cleanup: Silver Bow Creek goes on "
        "the Superfund list 1983, Butte area added 1987, yard and attic cleanup begins 1988, 3,495 homes checked and 795 attics and 484 yards "
        "cleaned by 2019, and a stricter lead level adds more than 7,000 properties in 2026.")
