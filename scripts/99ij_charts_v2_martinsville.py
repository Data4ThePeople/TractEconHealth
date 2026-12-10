"""Martinsville and Henry County charts redrawn in the new site design (2026-12-09), per ~/.claude/d4tp-process/CHARTS.md.

Same data, numbers, date ranges, axis scales and chart types as the old charts (82, 81 for T05, 99ia, 99ib, 99id,
99ie, 99ig, 99ih). Only the look changes: light background, Inter, site colors, and no title, subtitle or source drawn
in the picture. The data come from the CSVs those scripts wrote, so the numbers match by construction; the old
pictures stay in images/ until Eric approves. Each chart writes the PNG, a CSV (date, value, series) and a .meta.json
(title, caption, source, alt) to posts/spotlight-martinsville-henry/images/new/.
"""
import os, sys
from pathlib import Path
import numpy as np, pandas as pd, geopandas as gpd, matplotlib.pyplot as plt
from shapely.geometry import box
sys.path.insert(0, str(Path(__file__).parent)); sys.path.insert(0, os.path.expanduser("~/.claude/d4tp-process"))
from common import ROOT, RAW
import d4tp_chart_style as d4

d4.use()
A = ROOT / "analysis/spotlight"; OUT = ROOT / "posts/spotlight-martinsville-henry/images"; OUT.mkdir(parents=True, exist_ok=True)
B, O, T = d4.SERIES[0], d4.SERIES[1], d4.SERIES[2]
BT, OT, TT = d4.SERIES_TEXT[0], d4.SERIES_TEXT[1], d4.SERIES_TEXT[2]
pct = plt.FuncFormatter(lambda v, _: f"{v:.0f}%"); com = plt.FuncFormatter(lambda v, _: f"{v:,.0f}")
POST = (ROOT / "posts/spotlight-martinsville-henry/POST.md").read_text()


def alt_of(png):
    for line in POST.splitlines():
        if line.startswith("![") and f"images/{png})" in line:
            return line[2:line.index("](")]
    raise KeyError(png)


def out(fig, stem, rows, alt_fix=(), **meta):
    d4.save(fig, OUT / f"{stem}.png"); plt.close(fig)
    pd.DataFrame(rows, columns=["date", "value", "series"]).to_csv(OUT / f"{stem}.csv", index=False)
    alt = alt_of(f"{stem}.png")
    for a, b in alt_fix:
        if b in alt: continue  # already fixed in POST.md
        assert a in alt, (stem, a); alt = alt.replace(a, b)
    assert len(alt) < 500, (stem, len(alt))
    d4.write_meta(OUT / stem, alt=alt, **meta)
    print("wrote", stem)


TR = pd.read_csv(A / "final_sets.csv", dtype={"tracts": str}).set_index("cand_id").loc["T05"].tracts.split(";")

# ---------- 00 key measures ----------
K = pd.read_csv(A / "key_measures.csv"); K = K[K.cand_id == "T05"]
LABEL = {"Median household income": "Median household income", "Poverty rate (%)": "People in poverty",
         "Unemployment rate (%)": "Unemployment rate", "Households on SNAP (%)": "Households on SNAP",
         "Homes vacant (%)": "Homes vacant", "Life expectancy (years)": "Life expectancy at birth",
         "Fair or poor health (%)": "Adults in fair or poor health", "Diabetes (%)": "Adults with diabetes",
         "High blood pressure (%)": "Adults with high blood pressure", "Frequent mental distress (%)": "Adults with frequent mental distress"}
fmt = lambda m, v: f"${round(v, -2):,.0f}" if m.startswith("Median") else (f"{v:.1f} yrs" if m.startswith("Life") else f"{v:.0f}%")
fig = plt.figure(figsize=(1600 / d4.DPI, 2000 / d4.DPI), dpi=d4.DPI)
x0, x1, xv, xu = 0.05, 0.95, 0.78, 0.95
y = 0.95; rows = []
for side, head in (("economic", "Economy"), ("health", "Health")):
    fig.text(x0, y, head, fontsize=d4.LABEL_PT + 2, fontweight="bold", color=d4.TEXT, va="bottom")
    fig.text(xv, y, "Martinsville area", fontsize=d4.TICK_PT, fontweight="semibold", color=BT, ha="right", va="bottom")
    fig.text(xu, y, "U.S.", fontsize=d4.TICK_PT, fontweight="semibold", color=d4.TEXT_MUTED, ha="right", va="bottom")
    y -= 0.012
    for r in K[K.side == side].itertuples():
        fig.add_artist(plt.Line2D([x0, x1], [y, y], color=d4.GRID, lw=1, transform=fig.transFigure))
        yc = y - 0.035
        fig.text(x0, yc, LABEL[r.measure], fontsize=d4.LABEL_PT, color=d4.TEXT, va="center")
        fig.text(xv, yc, fmt(r.measure, r.value), fontsize=d4.LABEL_PT + 4, fontweight="bold", color=d4.TEXT, ha="right", va="center")
        fig.text(xu, yc, fmt(r.measure, r.us_value), fontsize=d4.LABEL_PT, color=d4.TEXT_MUTED, ha="right", va="center")
        mx = max(r.value, r.us_value); bw = 0.52
        for j, (v, c) in enumerate(((r.value, d4.ACCENT), (r.us_value, d4.CONTEXT))):
            fig.add_artist(plt.Rectangle((x0, yc - 0.028 - j * 0.011), bw * v / mx, 0.007, color=c, lw=0, transform=fig.transFigure))
        dt = "2010-2015" if r.measure.startswith("Life") else ("2023" if side == "health" else "2020-2024")
        rows += [(dt, r.value, f"Martinsville area: {r.measure}"), (dt, r.us_value, f"United States: {r.measure}")]
        y -= 0.082
    y -= 0.05
out(fig, "00-key-measures", rows, title="The Martinsville area by the numbers",
    caption="The eight census tracts compared with the United States. Blue bar: the Martinsville area. Gray bar: U.S.",
    source="Census Bureau, American Community Survey 2020-2024; CDC PLACES 2025 (model estimates for adults); USALEEP (life expectancy 2010-2015)",
    width="column", data_through="2024")

# ---------- 00b locator ----------
CRS = "EPSG:32617"
alltr = gpd.read_file(RAW / "tiger" / "cb_2020_us_tract_500k.shp")
cty = alltr[alltr.GEOID.str[:5].isin(["51089", "51690"])].to_crs(CRS); area = cty.dissolve()
tr = cty[cty.GEOID.isin(TR)]; assert len(tr) == 8
pl = gpd.read_file(f"zip://{RAW / 'tiger' / 'place' / 'cb_2020_51_place_500k.zip'}").to_crs(CRS)
town = {n: pl[pl.NAME == n] for n in ("Martinsville", "Collinsville", "Fieldale", "Bassett")}
st = gpd.read_file(f"zip://{RAW / 'tiger' / 'cb_2020_us_state_500k.zip'}").to_crs(CRS)
rd = pd.concat([gpd.read_file(RAW / "tiger" / "roads" / f"tl_2024_{f}_roads.shp") for f in ("51089", "51690")])
rd = rd[rd.FULLNAME.fillna("").str.match(r"^US Hwy (220|58)$")].to_crs(CRS)
wa = pd.concat([gpd.read_file(f"zip://{RAW / 'tiger' / 'water' / f'tl_2023_{f}_linearwater.zip'}") for f in ("51089", "51690")])
river = wa[wa.FULLNAME.fillna("") == "Smith Riv"].to_crs(CRS)
xa, ya, xb, yb = area.total_bounds; pad = 2500; frame = box(xa - pad, ya - pad, xb + pad, yb + pad)
fig, ax = d4.figure(1600, 1500); ax.grid(False)
area.plot(ax=ax, color=d4.BG_SUBTLE, lw=0); area.boundary.plot(ax=ax, color=d4.CONTEXT, lw=1.2)
tr.plot(ax=ax, color=B, alpha=0.35, lw=0)
river.clip(frame).plot(ax=ax, color=T, lw=2.2)
for g in town.values(): g.boundary.plot(ax=ax, color=d4.TEXT_MUTED, lw=1, linestyle="--")
rd.clip(frame).plot(ax=ax, color=d4.TEXT, lw=1.4)
tr.dissolve().boundary.plot(ax=ax, color=B, lw=2)
ax.set_xlim(frame.bounds[0], frame.bounds[2]); ax.set_ylim(frame.bounds[1], frame.bounds[3]); ax.set_axis_off(); ax.set_aspect("equal")
OFF = {"Martinsville": (16000, 2500), "Collinsville": (7000, 9000), "Fieldale": (-9000, -6000), "Bassett": (-5000, 6000)}
for n, g in town.items():
    c = g.union_all().representative_point(); dx, dy = OFF[n]
    ax.annotate(n, (c.x, c.y), xytext=(c.x + dx, c.y + dy), ha="center", color=d4.TEXT, fontsize=d4.LABEL_PT, fontweight="semibold",
                arrowprops=dict(arrowstyle="-", color=d4.TEXT_MUTED, lw=1))
rv = river.union_all(); p = rv.interpolate(0.25, normalized=True)
ax.annotate("Smith River", (p.x, p.y), xytext=(14, -16), textcoords="offset points", color=TT, fontsize=d4.NOTE_PT, fontweight="semibold")
for lab, frac in (("U.S. 220", 0.1), ("U.S. 58", 0.9)):
    q = rd[rd.FULLNAME == lab.replace("U.S.", "US Hwy")].union_all().interpolate(frac, normalized=True)
    ax.annotate(lab, (q.x, q.y), xytext=(6, 6), textcoords="offset points", color=d4.TEXT, fontsize=d4.NOTE_PT, fontweight="semibold")
ax.annotate("North Carolina line", ((xa + xb) / 2, ya), xytext=(0, -16), textcoords="offset points", ha="center", color=d4.TEXT_MUTED, fontsize=d4.NOTE_PT)
ax.annotate("Henry County", (xb - 9000, yb - 14000), ha="right", color=d4.TEXT_MUTED, fontsize=d4.NOTE_PT)
ia = ax.inset_axes([0.0, 0.02, 0.26, 0.16]); vs = st[st.STUSPS == "VA"]
vs.plot(ax=ia, color=d4.BG_SUBTLE, edgecolor=d4.TEXT_MUTED, lw=0.8)
m = town["Martinsville"].union_all().centroid
ia.plot([m.x], [m.y], marker="o", ms=7, color=B, mec=d4.BG); ia.set_axis_off(); ia.set_aspect("equal")
ia.annotate("Virginia", (0.5, -0.30), xycoords="axes fraction", color=d4.TEXT_MUTED, fontsize=d4.NOTE_PT - 1, ha="center")
out(fig, "00b-locator", [("2020", 8, "census tracts in this story")],
    alt_fix=(("Eight census tracts shaded pink", "Eight census tracts shaded blue"), ("A blue line shows the Smith River", "A green line shows the Smith River")),
    title="The Martinsville area, on the Smith River",
    caption="The eight census tracts in this story (blue): most of the city of Martinsville and the Henry County land west of it, "
            "including Fieldale and part of Collinsville. Dashed lines are town limits. Solid lines are U.S. 220 and U.S. 58.",
    source="Census Bureau 2020 tracts and places, TIGER/Line roads and water", width="column", data_through="2024")

# ---------- 01b city plus county population ----------
P = pd.read_csv(A / "population_martinsville.csv").set_index("year")
pk = int(P.total.idxmax())
fig, ax = d4.figure(); ax.plot(P.index, P.total, color=B, marker="o", mec=d4.BG, mew=1.5)
for yy in (1900, 1950, pk, 2020):
    ax.annotate(f"{P.total[yy]:,.0f}", (yy, P.total[yy]), xytext=(0, 12), textcoords="offset points", ha="center",
                fontsize=d4.LABEL_PT if yy in (pk, 2020) else d4.NOTE_PT, fontweight="semibold", color=d4.TEXT)
mpk = int(pd.read_csv(A / "jobs_martinsville.csv").set_index("year").manufacturing.idxmax())  # factory jobs peak (Eric, 2026-12-10)
ax.axvline(mpk, color=d4.TEXT_MUTED, lw=1.2, ls=":")
ax.annotate(f"Factory jobs\npeak, {mpk}", (mpk, 20000), xytext=(-6, 0), textcoords="offset points", ha="right", va="center",
            color=d4.TEXT_MUTED, fontsize=d4.NOTE_PT, fontweight="semibold")
ax.set_ylim(0, 90000); ax.set_xticks(range(1900, 2021, 20)); ax.set_xlim(1895, 2025); ax.yaxis.set_major_formatter(com)
out(fig, "01b-county-population", [(str(k), int(v), "Martinsville city and Henry County") for k, v in P.total.items()],
    title=f"Martinsville and Henry County peaked at {P.total[pk]:,.0f} people in {pk}",
    caption=f"People counted in each census, 1900-2020, Martinsville city and Henry County together. The dotted line marks {mpk}, the year factory jobs here peaked.",
    source="Census Bureau decennial census county counts (1900-1990 file via NBER; 2000-2020 Census API)",
    width="column", data_through="2020", cadence="every 10 years")

# ---------- 07 jobs located in the area ----------
J = pd.read_csv(A / "jobs_martinsville.csv").set_index("year")
fig, ax = d4.figure(); rows = []
for col, slot, lab in (("manufacturing", 1, "Manufacturing"), ("other", 0, "All other jobs")):
    for sysn in ("SIC", "NAICS"):
        q = J[J.system == sysn][col]; ax.plot(q.index, q.values, color=d4.SERIES[slot])
    d4.label_end(ax, 2022, J[col].iloc[-1], f"{lab}\n{int(J[col].iloc[-1]):,}", slot, dx_pt=10)
    rows += [(str(k), int(v), lab) for k, v in J[col].items()]
pk = int(J.manufacturing.idxmax())
ax.annotate(f"{int(J.manufacturing[pk]):,} in {pk}", (pk, J.manufacturing[pk]), xytext=(6, 10), textcoords="offset points",
            color=OT, fontsize=d4.NOTE_PT, fontweight="semibold")
ax.axvline(2000.5, color=d4.GRID, lw=1.2, ls=":")
ax.annotate("industry codes change", (2000.5, 2000), xytext=(5, 0), textcoords="offset points", color=d4.TEXT_MUTED, fontsize=d4.NOTE_PT - 1)
ax.set_ylim(0); ax.yaxis.set_major_formatter(com); ax.set_xlim(1969, 2022)
out(fig, "07-jobs", rows,
    title=f"Factory jobs fell {abs(100 * (J.manufacturing.loc[2022] / J.manufacturing[pk] - 1)):.0f}% from {pk} to 2022",
    caption=f"Jobs located in Henry County and Martinsville together. All jobs: {int(J.total.loc[1990]):,} in 1990, {int(J.total.loc[2022]):,} in 2022. "
            "The lines break in 2001, when industry codes changed.",
    source="U.S. Bureau of Economic Analysis, CAEMP25S (SIC, 1969-2000) and CAEMP25N (NAICS, 2001-2022), area 51929",
    width="column", data_through="2022", cadence="yearly")

# ---------- 06 U.S. industry jobs ----------
U = pd.read_csv(A / "us_industry_jobs.csv").set_index("year"); last = int(U.dropna().index.max())
fig, ax = d4.figure(); rows = []
for col, slot in (("Apparel", 1), ("Furniture", 0), ("Textile mills", 2)):
    ax.plot(U.index, U[col], color=d4.SERIES[slot])
    ch = 100 * (U[col][last] / U[col][1990] - 1)
    ax.annotate(f"{col}\n{U[col][last]:,.0f}k ({ch:+.0f}%)", (last, U[col][last]), xytext=(10, {"Apparel": -16, "Textile mills": 32}.get(col, 0)),
                textcoords="offset points", va="center", color=d4.SERIES_TEXT[slot], fontsize=d4.LABEL_PT, fontweight="semibold", annotation_clip=False)
    ax.annotate(f"{U[col][1990]:,.0f}k", (1990, U[col][1990]), xytext=(4, 10), textcoords="offset points", color=d4.SERIES_TEXT[slot],
                fontsize=d4.NOTE_PT, fontweight="semibold")
    rows += [(str(k), v, col) for k, v in U[col].items()]
ax.set_ylim(0); ax.set_xlim(1990, last); ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:,.0f}k"))
out(fig, "06-us-jobs", rows,
    title=f"U.S. apparel jobs fell {abs(100 * (U['Apparel'][last] / U['Apparel'][1990] - 1)):.0f}% from 1990 to {last}",
    caption=f"Jobs in the United States, in thousands, yearly averages. Apparel, furniture and textile mills, 1990-{last}.",
    source="U.S. Bureau of Labor Statistics, Current Employment Statistics (national), series CEU3231500001, CEU3133700001, CEU3231300001",
    width="column", data_through=str(last), cadence="yearly")

# ---------- 05 unemployment and the labor force ----------
C = pd.read_csv(A / "labor_martinsville.csv").set_index("year")
fig, (a1, a2) = plt.subplots(2, 1, figsize=(1600 / d4.DPI, 1500 / d4.DPI), dpi=d4.DPI, sharex=True, layout="constrained")
fig.get_layout_engine().set(h_pad=0.2)
a1.plot(C.index, C.rate, color=B); a1.plot(C.index, C.us_rate, color=d4.CONTEXT, ls="--", lw=2)
a1.annotate(f"{C.rate[2009]:.1f}%", (2009, C.rate[2009]), xytext=(0, 10), textcoords="offset points", ha="center", color=BT, fontsize=d4.NOTE_PT, fontweight="semibold")
a1.annotate(f"Martinsville and\nHenry County {C.rate[2025]:.1f}%", (2025, C.rate[2025]), xytext=(10, 26), textcoords="offset points", va="center",
            color=BT, fontsize=d4.LABEL_PT, fontweight="semibold", annotation_clip=False)
usl = C.us_rate.dropna()
a1.annotate(f"United States {usl.iloc[-1]:.1f}%", (2025, usl.iloc[-1]), xytext=(10, -14), textcoords="offset points", va="center",
            color=d4.TEXT_MUTED, fontsize=d4.LABEL_PT, fontweight="semibold", annotation_clip=False)
a1.set_ylim(0, 18); a1.yaxis.set_major_formatter(pct)
a1.set_title("Unemployment rate", loc="left", fontsize=d4.LABEL_PT, fontweight="semibold", color=d4.TEXT)
a2.plot(C.index, C.labor_force, color=B); a2.plot(C.index, C.employed, color=O)
for col, slot, lab, off in (("labor_force", 0, "Working or looking\n(labor force)", 34), ("employed", 1, "Working", -30)):
    a2.annotate(f"{lab}\n{C[col][2025]:,.0f}", (2025, C[col][2025]), xytext=(10, off), textcoords="offset points", va="center",
                color=d4.SERIES_TEXT[slot], fontsize=d4.LABEL_PT, fontweight="semibold", annotation_clip=False)
    for yy in (1990, 2009):
        a2.annotate(f"{C[col][yy]:,.0f}", (yy, C[col][yy]), xytext=(0, 10 if col == "labor_force" else -20), textcoords="offset points",
                    ha="left" if yy == 1990 else "center", color=d4.SERIES_TEXT[slot], fontsize=d4.NOTE_PT, fontweight="semibold")
a2.set_ylim(0, 45000); a2.yaxis.set_major_formatter(com)
a2.set_title("People", loc="left", fontsize=d4.LABEL_PT, fontweight="semibold", color=d4.TEXT)
for a in (a1, a2):
    a.axvline(2009, color=d4.GRID, lw=1.2, ls=":"); a.set_xlim(1990, 2025)
rows = [(str(k), round(v, 2), "Unemployment rate, Martinsville and Henry County") for k, v in C.rate.items()]
rows += [(str(k), round(v, 2), "Unemployment rate, United States") for k, v in usl.items()]
rows += [(str(k), int(v), "Labor force") for k, v in C.labor_force.items()] + [(str(k), int(v), "Working") for k, v in C.employed.items()]
out(fig, "05-unemployment", rows, title="Unemployment fell after 2009, but fewer people were working",
    caption="Martinsville and Henry County combined, yearly averages, by where people live. People who stop looking for work, "
            "or move away, drop out of the labor force and out of the unemployment rate. U.S. rate dashed.",
    source="U.S. Bureau of Labor Statistics, Local Area Unemployment Statistics (Martinsville city and Henry County, summed); U.S. rate LNU04000000",
    width="column", data_through="2025", cadence="yearly")

# ---------- 08 income sources ----------
I = pd.read_csv(A / "income_sources_martinsville.csv"); h = I[I.area == "Henry County and Martinsville"].set_index("year")
fig, ax = d4.figure(); rows = []
for col, slot, lab, dy in (("wages_pct", 0, "Wages and salaries", -18), ("transfers_pct", 1, "Government payments\nto people", 20)):
    ax.plot(h.index, h[col], color=d4.SERIES[slot])
    ax.annotate(f"{lab}\n{h[col].iloc[-1]:.0f}%", (h.index[-1], h[col].iloc[-1]), xytext=(10, dy), textcoords="offset points", va="center",
                color=d4.SERIES_TEXT[slot], fontsize=d4.LABEL_PT, fontweight="semibold", annotation_clip=False)
    ax.annotate(f"{h[col].iloc[0]:.0f}%", (h.index[0], h[col].iloc[0]), xytext=(4, 10), textcoords="offset points",
                color=d4.SERIES_TEXT[slot], fontsize=d4.NOTE_PT, fontweight="semibold")
    rows += [(str(k), round(v, 2), lab.replace("\n", " ")) for k, v in h[col].items()]
ax.set_ylim(0, 95); ax.set_xlim(1969, h.index[-1]); ax.yaxis.set_major_formatter(pct)
out(fig, "08-income", rows, title="Wages fell as a share of income, and government payments rose",
    caption=f"Share of personal income in Henry County and Martinsville, 1969-{h.index[-1]}. Government payments include Social Security, "
            "Medicare, Medicaid, SSI, SNAP and unemployment benefits. Wages are counted where the jobs are.",
    source="U.S. Bureau of Economic Analysis, CAINC4, lines 47 and 50 divided by line 10, area 51929",
    width="column", data_through=str(h.index[-1]), cadence="yearly")

# ---------- 02 tract population and 03 low income and vacancy (template charts, T05) ----------
H = pd.read_csv(A / "history_final.csv", dtype={"year": str}); H = H[(H.cand_id == "T05") & (H.fit.isna() | (H.fit >= 0.8))]
YX = {"1970": 1970, "1980": 1980, "1990": 1990, "2000": 2000, "2010": 2010, "2020-2024": 2022}
pop = H[H.measure == "population"].assign(x=lambda d: d.year.map(YX)).dropna(subset=["x"]).sort_values("x")
fig, ax = d4.figure(); ax.plot(pop.x, pop.value, color=B, marker="o", mec=d4.BG, mew=1.5)
for xx, v in zip(pop.x, pop.value):
    ax.annotate(f"{v:,.0f}", (xx, v), xytext=(0, 12), textcoords="offset points", ha="center", fontsize=d4.NOTE_PT, fontweight="semibold", color=d4.TEXT)
ax.set_ylim(0, pop.value.max() * 1.18); ax.set_xlim(pop.x.min() - 4, 2026)
ax.set_xticks(list(pop.x)); ax.set_xticklabels([("2020-24" if y == "2020-2024" else y) for y in pop.year]); ax.yaxis.set_major_formatter(com)
out(fig, "02-population", [(y, round(v), "People in the eight tracts") for y, v in zip(pop.year, pop.value)],
    title="The Martinsville area tracts have 27% fewer people than in 1980",
    caption="People living in the eight census tracts, counted on today's tract lines.",
    source="NHGIS (IPUMS) decennial census tract counts, 1980-2010, matched to today's tracts; ACS 2020-2024 five-year estimates",
    width="column", data_through="2024", cadence="every 10 years")

LX = {"1990": 1990, "2000": 2000, "2008-2012": 2010, "2010": 2010, "2020-2024": 2022}
B2 = pd.read_csv(A / "below200.csv", dtype={"area": str})
lw = B2[B2.area == "T05"].assign(x=lambda d: d.year.map(LX)).sort_values("x")
us = B2[B2.area == "US"].assign(x=lambda d: d.year.map(LX)).sort_values("x")
vc = H[(H.measure == "vacancy_rate") & (H.year != "2008-2012")].assign(x=lambda d: d.year.map(LX)).dropna(subset=["x"]).sort_values("x")
fig, ax = d4.figure(); rows = []
for d, slot, lab in ((lw, 0, "Low income"), (vc, 1, "Homes vacant")):
    ax.plot(d.x, d.value, color=d4.SERIES[slot], marker="o", mec=d4.BG, mew=1.5)
    rows += [(y, v, lab) for y, v in zip(d.year, d.value)]
ax.plot(us.x, us.value, color=d4.CONTEXT, ls="--", lw=2); rows += [(y, v, "U.S., low income") for y, v in zip(us.year, us.value)]
usv = us.set_index("x").value
for xx, v in zip(lw.x, lw.value):
    ax.annotate(f"{v:.0f}%", (xx, v), xytext=(0, 12) if xx < 2022 else (0, -26), textcoords="offset points", ha="center", color=BT, fontsize=d4.NOTE_PT, fontweight="semibold")
for xx, v in zip(vc.x, vc.value):
    dn = xx in usv.index and 0 <= usv[xx] - v < 7
    ax.annotate(f"{v:.0f}%", (xx, v), xytext=(0, -20 if dn else 10), textcoords="offset points", ha="center", color=OT, fontsize=d4.NOTE_PT, fontweight="semibold")
ends = sorted([(lw.value.iloc[-1], "People below 200% of\nthe poverty line", BT), (vc.value.iloc[-1], "Homes vacant", OT), (us.value.iloc[-1], "U.S., below 200%", d4.TEXT_MUTED)])
gap = 70 * 0.09; pos = []
for v, l, c in ends:
    yy = v if not pos or v - pos[-1] >= gap else pos[-1] + gap; pos.append(yy)
    ax.annotate(l, (2022, v), xytext=(2024, yy), textcoords="data", va="center", color=c, fontsize=d4.LABEL_PT, fontweight="semibold", annotation_clip=False)
ax.set_ylim(0, 70); ax.set_xlim(1986, 2026); ax.set_xticks([1990, 2000, 2010, 2022]); ax.set_xticklabels(["1990", "2000", "2010", "2020-24"])
ax.yaxis.set_major_formatter(pct)
out(fig, "03-low-income-vacancy", rows, title="More people with low incomes, more homes empty",
    caption="Share of people below 200% of the poverty line and share of homes vacant, the eight tracts, with the U.S. share below 200% "
            "for comparison (dashed). Income for 2010 is from the 2008-2012 survey; vacancy is from the 2010 census.",
    source="NHGIS (IPUMS) decennial census, 1990-2010; ACS 2008-2012 and 2020-2024 five-year estimates",
    width="column", data_through="2024")

# ---------- 04 diabetes ----------
pl_ = pd.read_parquet(RAW / "places" / "places_tract_2025.parquet", columns=["locationname", "measureid", "data_value", "totalpop18plus"])
pl_ = pl_[pl_.measureid == "DIABETES"].copy(); pl_["v"] = pd.to_numeric(pl_.data_value, errors="coerce"); pl_["w"] = pd.to_numeric(pl_.totalpop18plus, errors="coerce")
wa_ = lambda d: (lambda e: float((e.v * e.w).sum() / e.w.sum()))(d.dropna(subset=["v", "w"]))
lr = [("The 8 tracts", wa_(pl_[pl_.locationname.isin(TR)])), ("Henry County", wa_(pl_[pl_.locationname.str[:5] == "51089"])),
      ("Virginia", wa_(pl_[pl_.locationname.str[:2] == "51"])), ("United States", wa_(pl_))]
fig, ax = d4.figure(1600, 900); ys = [3, 2, 1, 0]
for yy, (lab, v) in zip(ys, lr):
    ax.barh(yy, v, height=0.55, color=d4.ACCENT if yy == 3 else d4.CONTEXT)
    ax.annotate(f"{v:.0f}%", (v, yy), xytext=(8, 0), textcoords="offset points", va="center", fontsize=d4.LABEL_PT,
                fontweight="bold" if yy == 3 else "normal", color=d4.TEXT)
ax.set_yticks(ys); ax.set_yticklabels([r[0] for r in lr], color=d4.TEXT, fontsize=d4.LABEL_PT); ax.set_xticks([]); ax.grid(False)
ax.set_xlim(0, max(v for _, v in lr) * 1.18); ax.spines["bottom"].set_visible(False)
out(fig, "04-diabetes", [("2023", round(v, 2), lab) for lab, v in lr],
    title="Diabetes is far more common in Martinsville, Collinsville and Fieldale",
    caption="Adults who have ever been told they have diabetes, CDC model estimates for 2023. Each area is the average of its census tracts, weighted by adult population.",
    source="CDC PLACES 2025 census tract estimates (adult crude prevalence), weighted by adult population",
    width="column", data_through="2023")

# ---------- 09 Medicaid ----------
Q = pd.read_csv(A / "coverage_supports_martinsville.csv"); q = Q[Q.measure == "medicaid_19_64_pct"].set_index("area")
names = ["The 8 tracts", "Martinsville city", "Henry County", "Virginia", "United States"]; assert set(names) == set(q.index)
fig, ax = d4.figure(1600, 1000); ys = list(range(len(names)))[::-1]
for yy, n in zip(ys, names):
    v = q.loc[n, "pct"]
    ax.barh(yy, v, height=0.6, color=d4.ACCENT if n == "The 8 tracts" else d4.CONTEXT)
    ax.annotate(f"{v:.0f}%", (v, yy), xytext=(8, 0), textcoords="offset points", va="center", fontsize=d4.LABEL_PT,
                fontweight="bold" if n == "The 8 tracts" else "normal", color=d4.TEXT)
ax.set_yticks(ys); ax.set_yticklabels(names, color=d4.TEXT, fontsize=d4.LABEL_PT); ax.set_xlim(0, 50); ax.set_xticks([]); ax.grid(False)
ax.spines["bottom"].set_visible(False)
out(fig, "09-medicaid", [("2020-2024", q.loc[n, "pct"], n) for n in names],
    title=f"About {q.loc['The 8 tracts', 'pct']:.0f}% of working-age adults here have Medicaid",
    caption=f"People ages 19 to 64 with Medicaid or other means-tested public coverage, 2020-2024. For the 8 tracts, the margin of error is "
            f"plus or minus {q.loc['The 8 tracts', 'moe_pts']:.0f} points.",
    source="U.S. Census Bureau, American Community Survey 2020-2024, table C27007", width="column", data_through="2024")
