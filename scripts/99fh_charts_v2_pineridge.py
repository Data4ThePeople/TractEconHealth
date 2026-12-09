"""Pine Ridge charts rebuilt in the new site design (2026-12-09), per ~/.claude/d4tp-process/CHARTS.md.

Same data, numbers, date ranges, axis scales and chart types as the old charts (99fc, 99fd, 99ff, 99fg, 81, 82).
Only the look changes: light background, Inter, site colors, and no title, subtitle or source drawn in the picture.
Each chart writes three files to posts/spotlight-pine-ridge/images/: the PNG, a CSV (date, value, series) and a
.meta.json with the title, caption, source and alt text the page shows as text. The old charts in images/ stay as they
were replaced on 2026-12-09 after Eric approved the new set; the old scripts now draw into images/old-style/ (not committed).
"""
import json, os, sys
from pathlib import Path
import numpy as np, pandas as pd, geopandas as gpd, matplotlib.pyplot as plt
from shapely.geometry import box
sys.path.insert(0, str(Path(__file__).parent)); sys.path.insert(0, os.path.expanduser("~/.claude/d4tp-process"))
from common import ROOT, RAW
import d4tp_chart_style as d4

d4.use()
A = ROOT / "analysis/spotlight"; OUT = ROOT / "posts/spotlight-pine-ridge/images"; OUT.mkdir(parents=True, exist_ok=True)
B, O, T = d4.SERIES[0], d4.SERIES[1], d4.SERIES[2]
BT, OT, TT = d4.SERIES_TEXT[0], d4.SERIES_TEXT[1], d4.SERIES_TEXT[2]
pct = plt.FuncFormatter(lambda v, _: f"{v:.0f}%"); com = plt.FuncFormatter(lambda v, _: f"{v:,.0f}")
POST = (ROOT / "posts/spotlight-pine-ridge/POST.md").read_text()


def alt_of(png):
    """The alt text already in the post for this image, so the meta matches what the page shows."""
    for line in POST.splitlines():
        if line.startswith("![") and f"images/{png})" in line:
            return line[2:line.index("](")]
    raise KeyError(png)


def out(fig, stem, rows, **meta):
    if f"images/{stem}.png)" not in POST:  # charts Eric cut in 2b (01d, 02b, 2026-12-09) are no longer drawn
        plt.close(fig); print("skipped", stem, "(not in POST.md)"); return
    d4.save(fig, OUT / f"{stem}.png"); plt.close(fig)
    pd.DataFrame(rows, columns=["date", "value", "series"]).to_csv(OUT / f"{stem}.csv", index=False)
    meta.setdefault("alt", alt_of(f"{stem}.png"))
    d4.write_meta(OUT / stem, **meta)
    print("wrote", stem)


def panel_fig(ncols, w=1600, h=1000):
    fig, axs = plt.subplots(1, ncols, figsize=(w / d4.DPI, h / d4.DPI), dpi=d4.DPI, layout="constrained")
    fig.get_layout_engine().set(h_pad=0.25, w_pad=0.15, wspace=0.06)
    return fig, axs


# ---------- 00 key measures (one column: economy, then health) ----------
K = pd.read_csv(A / "key_measures.csv"); K = K[K.cand_id == "R046"]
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
    fig.text(xv, y, "Pine Ridge", fontsize=d4.TICK_PT, fontweight="semibold", color=BT, ha="right", va="bottom")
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
        dt = "2021-2023" if r.measure.startswith("Life") else ("2023" if side == "health" else "2020-2024")
        rows += [(dt, r.value, f"Pine Ridge: {r.measure}"), (dt, r.us_value, f"United States: {r.measure}")]
        y -= 0.082
    y -= 0.05
out(fig, "00-key-measures", rows, title="Pine Ridge by the numbers",
    caption="Pine Ridge compared with the United States. Blue bar: Pine Ridge. Gray bar: U.S.",
    source="Census Bureau, American Community Survey 2020-2024; CDC PLACES 2025 (model estimates for adults); "
           "County Health Rankings (life expectancy 2021-2023, county-wide)",
    width="column", data_through="2024")

# ---------- 00b locator and 01c land base (maps) ----------
CRS = "EPSG:5070"; MI = 1609.344; R = RAW / "pineridge"
TR = pd.read_csv(A / "final_sets.csv", dtype={"tracts": str}).set_index("cand_id").loc["R046"].tracts.split(";")
tr = gpd.read_file(RAW / "tiger" / "cb_2020_us_tract_500k.shp").query("GEOID in @TR").to_crs(CRS)
st = gpd.read_file(f"zip://{RAW / 'tiger' / 'cb_2020_us_state_500k.zip'}").to_crs(CRS)
ai = gpd.read_file(f"zip://{R / 'tl_2024_us_aiannh.zip'}").to_crs(CRS)
pr = ai[(ai.AIANNHCE == "2810") & (ai.COMPTYP == "R")]
pl = gpd.read_file(f"zip://{R / 'cb_2020_46_place_500k.zip'}").to_crs(CRS)
lm = gpd.read_file(f"zip://{R / 'tl_2024_46_arealm.zip'}").to_crs(CRS); bad = lm[lm.FULLNAME == "Badlands Natl Pk"]
rd = gpd.read_file(f"zip://{R / 'tl_2024_46_prisecroads.zip'}").to_crs(CRS); rd = rd[rd.MTFCC.isin(["S1100", "S1200"])]
P = {n: pl[pl.NAME == n].geometry.iloc[0].centroid for n in ("Rapid City", "Pine Ridge", "Wanblee", "Kyle", "Wounded Knee", "Allen")}
dist = P["Pine Ridge"].distance(P["Rapid City"]) / MI

res = pr.union_all(); c = res.centroid
frame = box(c.x - 150000, c.y - 75000, c.x + 75000, c.y + 85000)
fig, ax = d4.figure(1600, 1140); ax.grid(False)
st.clip(frame).plot(ax=ax, color=d4.BG, edgecolor=d4.CONTEXT, lw=1.2)
bad.clip(frame).plot(ax=ax, color=T, alpha=0.30, lw=0)
rd.clip(frame).plot(ax=ax, color=d4.GRID, lw=1.2)
tr.plot(ax=ax, color=B, alpha=0.35, lw=0)
pr.boundary.plot(ax=ax, color=d4.TEXT, lw=1.8, ls="--")
fx0, fy0, fx1, fy1 = frame.bounds; ax.set_xlim(fx0, fx1); ax.set_ylim(fy0, fy1); ax.set_axis_off(); ax.set_aspect("equal")
for n, (dx, dy) in {"Rapid City": (10, 0), "Pine Ridge": (10, 0), "Wanblee": (10, 0), "Kyle": (10, 0), "Wounded Knee": (-10, 0), "Allen": (10, 0)}.items():
    p = P[n]; ax.plot([p.x], [p.y], marker="o", ms=6, color=d4.TEXT, mec=d4.BG, mew=1.2)
    ax.annotate("Pine Ridge village" if n == "Pine Ridge" else n, (p.x, p.y), xytext=(dx, dy), textcoords="offset points",
                fontsize=d4.NOTE_PT, color=d4.TEXT, va="center", ha="right" if dx < 0 else "left")
bc = bad.union_all().centroid
ax.annotate("Badlands\nNational Park", (bc.x - 20000, bc.y + 6000), ha="center", fontsize=d4.NOTE_PT, color=TT, fontweight="semibold")
ax.annotate("Pine Ridge\nReservation", (c.x - 45000, c.y - 8000), ha="center", fontsize=d4.LABEL_PT, fontweight="bold", color=d4.TEXT)
ax.annotate("SOUTH DAKOTA", (fx0 + 20000, fy1 - 15000), fontsize=d4.NOTE_PT, color=d4.TEXT_MUTED)
ax.annotate("NEBRASKA", (c.x - 20000, fy0 + 20000), fontsize=d4.NOTE_PT, color=d4.TEXT_MUTED)
ia = ax.inset_axes([0.0, 0.0, 0.24, 0.30])
st[st.STUSPS.isin(["SD", "NE", "ND", "WY", "MT", "MN", "IA"])].plot(ax=ia, color=d4.BG, edgecolor=d4.CONTEXT, lw=0.6)
st[st.STUSPS == "SD"].plot(ax=ia, color=d4.BG_SUBTLE, edgecolor=d4.TEXT_MUTED, lw=0.9); pr.plot(ax=ia, color=B)
sx0, sy0, sx1, sy1 = st[st.STUSPS == "SD"].total_bounds
ia.set_xlim(sx0 - 60000, sx1 + 60000); ia.set_ylim(sy0 - 250000, sy1 + 60000); ia.set_aspect("equal")
ia.set_xticks([]); ia.set_yticks([]); ia.grid(False); ia.set_facecolor(d4.BG)
for sp in ia.spines.values(): sp.set_visible(True); sp.set_color(d4.GRID)
out(fig, "00b-locator", [("2020", round(dist, 1), "Pine Ridge village to Rapid City, straight-line miles")],
    title="The five tracts cover most of the Pine Ridge Reservation",
    caption=f"The five census tracts in this story (blue) and the reservation's boundary (dashed). Rapid City is about {dist:.0f} miles "
            "from the village of Pine Ridge in a straight line. The small white square is a tract left out of the story.",
    source="Census Bureau 2020 tracts and places, 2024 reservation boundary, roads and landmarks", width="column", data_through="2024")

g = gpd.read_file(R / "royce_sioux.geojson"); g.columns = [x.split(".")[-1] for x in g.columns]; g = g.to_crs(CRS); g["cessnum"] = g.cessnum.astype(str)
hills = g[g.cessnum.isin(["598", "599"])]; opened = g[g.cessnum == "699"]; six = g[g.cessnum.isin([str(n) for n in range(700, 706)])]
whole = pd.concat([hills, opened, six]).union_all()
wx0, wy0, wx1, wy1 = whole.bounds; frame = box(wx0 - 40000, wy0 - 40000, wx1 + 40000, wy1 + 40000)
fig, axs = panel_fig(3, 1600, 720)
heads = ("1868: the Great Sioux\nReservation", "1877 and 1889: land taken\nand opened to settlement", "Today: the Pine Ridge\nReservation")
for i, a in enumerate(axs):
    a.grid(False)
    st.clip(frame).plot(ax=a, color=d4.BG, edgecolor=d4.GRID, lw=0.8)
    gpd.GeoSeries([whole], crs=CRS).boundary.plot(ax=a, color=d4.CONTEXT, lw=0.9)
    if i == 0: gpd.GeoSeries([whole], crs=CRS).plot(ax=a, color=B, alpha=0.55, lw=0)
    if i == 1:
        hills.plot(ax=a, color=O, alpha=0.75, lw=0); opened.plot(ax=a, color=O, alpha=0.35, lw=0)
        six.plot(ax=a, color=B, alpha=0.55, lw=0); six.boundary.plot(ax=a, color=d4.BG, lw=0.8)
        hp = hills.union_all().representative_point(); a.annotate("Black Hills, 1877", (hp.x, hp.y), xytext=(0.0, -0.05), textcoords="axes fraction", ha="left", va="top", fontsize=d4.NOTE_PT - 1, color=OT, fontweight="semibold", arrowprops=dict(arrowstyle="-", color=d4.TEXT_MUTED, lw=0.9))
        fb = frame.bounds; fw, fh = fb[2] - fb[0], fb[3] - fb[1]; op = opened.union_all().intersection(box(fb[0] + 0.55 * fw, fb[1], fb[2], fb[1] + 0.45 * fh)).representative_point(); a.annotate("Opened, 1889", (op.x, op.y), xytext=(1.0, -0.20), textcoords="axes fraction", ha="right", va="top", fontsize=d4.NOTE_PT - 1, color=OT, fontweight="semibold", arrowprops=dict(arrowstyle="-", color=d4.TEXT_MUTED, lw=0.9))
    if i == 2:
        pr.plot(ax=a, color=B, alpha=0.9, lw=0)
        pc = pr.union_all().centroid; a.annotate("Pine Ridge", (pc.x, pc.y - 55000), ha="center", va="top", fontsize=d4.NOTE_PT - 2, color=BT, fontweight="semibold")
    a.set_xlim(frame.bounds[0], frame.bounds[2]); a.set_ylim(frame.bounds[1], frame.bounds[3]); a.set_axis_off(); a.set_aspect("equal")
    a.set_title(heads[i], loc="left", fontsize=d4.NOTE_PT, fontweight="semibold", color=d4.TEXT)
ac = lambda gg: round(gg.area.sum() / 4046.8564224)
out(fig, "01c-land-base", [("1877", 598, "Royce area number: Black Hills and land west"), ("1877", 599, "Royce area number: Black Hills and land west"),
                           ("1889", 699, "Royce area number: opened to settlement")] + [("1889", n, "Royce area number: one of the six reservations") for n in range(700, 706)],
    title="Acts of Congress cut the Great Sioux Reservation into pieces",
    caption="Left: the land later divided by the 1877 and 1889 acts, as mapped by Royce in 1899. Middle: the Black Hills, taken in 1877, "
            "and land opened in 1889 (orange); the six reservations made in 1889 (blue). Right: the reservation today. The 1868 reservation also reached into what is now North Dakota.",
    source="Royce, Indian Land Cessions in the United States (1899), digitized by the U.S. Forest Service; Census Bureau 2024 boundary",
    width="wide", data_through="2024")

# ---------- 05 land and farms ----------
L = pd.read_csv(A / "land_pineridge.csv").set_index("measure")
nf = int(L.loc["farms", "all"])  # three rows, each labeled in full (Eric, 2b edit 3, 2026-12-09)
items = [("farms", f"Share of the\nreservation's {nf} farms"), ("land_acres_reservation", "Share of\nreservation farmland"), ("sales_000", "Share of all\nfarm sales")]
fig, ax = d4.figure(); ys = np.arange(len(items))[::-1]; rows = []
for yy, (k, lab) in zip(ys, items):
    v = L.loc[k, "native_share_pct"]
    ax.barh(yy, 100, color=d4.BG_SUBTLE, height=0.6); ax.barh(yy, v, color=B, height=0.6)
    ax.annotate(f"{v:.0f}%", (v, yy), xytext=(8, 0), textcoords="offset points", va="center", fontsize=d4.LABEL_PT, fontweight="semibold", color=d4.TEXT)
    rows.append(("2022", v, lab.replace("\n", " ")))
ax.set_yticks(ys); ax.set_yticklabels([i[1] for i in items], color=d4.TEXT, fontsize=d4.LABEL_PT); ax.set_xlim(0, 100); ax.set_xticks([0, 25, 50, 75, 100])
ax.xaxis.set_major_formatter(pct); ax.grid(axis="y", visible=False); ax.grid(axis="x", visible=True)
out(fig, "05-land-farms", rows, title="Native-run farms: 85% of reservation farmland, 39% of sales",
    caption="Farms with at least one Native American producer, Pine Ridge Reservation, 2022. Sales cover each farm's whole operation, including land it farms off the reservation.",
    source="USDA, 2022 Census of Agriculture, American Indian Reservations, Table 1", width="column", data_through="2022", cadence="every five years")

# ---------- 01b county population ----------
cc = pd.read_csv(RAW / "county_pop" / "cencounts.csv", dtype={"fips": str}, na_values=".")
old = cc[cc.fips == "46113"].iloc[0]
s = {int(k[3:]): old[k] for k in cc.columns if k.startswith("pop") and pd.notna(old[k])}
new = pd.read_csv(RAW / "county_pop" / "county_pop_2000_2020.csv", dtype={"fips": str})
for yr in (2000, 2010, 2020):
    v = new[(new.fips.isin(["46102", "46113"])) & (new.year == yr)]["pop"]
    if len(v): s[yr] = int(v.iloc[0])
s = pd.Series(s).sort_index().astype(float)
fig, ax = d4.figure(); ax.plot(s.index, s.values, color=B, marker="o", mec=d4.BG, mew=1.5)
for x in sorted({s.index[0], s.idxmax(), s.index[-1]}):
    first = x == s.index[0]
    ax.annotate(f"{s[x]:,.0f}", (x, s[x]), xytext=(-10, 10) if first else (0, 12), textcoords="offset points", ha="right" if first else "center",
                fontsize=d4.LABEL_PT, fontweight="semibold", color=d4.TEXT)
ax.set_ylim(0, s.max() * 1.18); ax.set_xlim(s.index[0] - 12, 2024); ax.set_xticks([yy for yy in range(1900, 2021, 20) if yy >= s.index[0]])
ax.yaxis.set_major_formatter(com)
out(fig, "01b-county-population", [(str(k), int(v), "Oglala Lakota County population") for k, v in s.items()],
    title=f"Oglala Lakota County has grown since {s.index[0]}", caption="People counted in each census, for the whole county.",
    source="Census Bureau decennial census county counts (1900-1990 file via NBER; 2000-2020 Census API)",
    width="column", data_through="2020", cadence="every 10 years")

# ---------- 01d race ----------
RC = pd.read_csv(A / "race_pineridge.csv")
fig, ax = d4.figure(); rows = []
for col, slot, lab in (("american_indian", 0, "Native American"), ("everyone_else", 1, "Everyone else")):
    ax.plot(RC.year, RC[col], color=d4.SERIES[slot], marker="o", mec=d4.BG, mew=1.5)
    for yr in (1920, 2020):
        v = RC.set_index("year").loc[yr, col]
        ax.annotate(f"{v:,.0f}", (yr, v), xytext=(-10, 6) if yr == 1920 else (0, 12), textcoords="offset points", ha="right" if yr == 1920 else "center", fontsize=d4.NOTE_PT, fontweight="semibold", color=d4.SERIES_TEXT[slot])
    d4.label_end(ax, 2020, RC[col].iloc[-1], lab, slot, dx_pt=10)
    rows += [(str(yr), int(v), lab) for yr, v in zip(RC.year, RC[col])]
ax.set_xlim(1905, 2036); ax.set_ylim(0, 14500); ax.set_xticks(range(1920, 2021, 20)); ax.yaxis.set_major_formatter(com)
ax.spines["bottom"].set_bounds(1905, 2025)
out(fig, "01d-race", rows, title="The county's growth came from Native American residents",
    caption="People counted in each census, 1920-2020. Before 1960, Native American = neither white nor Black; from 2000, the census category American Indian alone.",
    source="Census Bureau decennial census county tables, via IPUMS NHGIS", width="column", data_through="2020", cadence="every 10 years")

# ---------- 02b births, deaths, moves ----------
PF = pd.read_csv(A / "people_flow_pineridge.csv")
fig, ax = d4.figure(); d4.zero_line(ax); rows = []
for vint in PF.vintage.unique():
    q = PF[PF.vintage == vint]
    ax.bar(q.year, q.net_moves, color=T, alpha=0.8, width=0.7)
    for col, slot in (("births", 0), ("deaths", 1)):
        ax.plot(q.year, q[col], color=d4.SERIES[slot], marker="o", ms=5, mec=d4.BG, mew=1.2)
for col, slot in (("births", 0), ("deaths", 1)):
    for yr in (2001, 2024):
        v = PF.set_index("year").loc[yr, col]
        ax.annotate(f"{v:,.0f}", (yr, v), xytext=(0, -24 if (col == "deaths" and yr == 2024) else 10), textcoords="offset points", ha="center", fontsize=d4.NOTE_PT, color=d4.SERIES_TEXT[slot])
for col, lab in (("births", "Births"), ("deaths", "Deaths"), ("net_moves", "Moving in minus moving out")):
    rows += [(str(yr), v, lab) for yr, v in zip(PF.year, PF[col])]
ax.text(2001.5, 455, "Births", fontsize=d4.LABEL_PT, fontweight="semibold", color=BT, va="top")
ax.text(2002.3, 190, "Deaths", fontsize=d4.LABEL_PT, fontweight="semibold", color=OT, va="top")
ax.text(2009.5, -300, "Moving in minus moving out", fontsize=d4.LABEL_PT, fontweight="semibold", color=TT, va="top")
ax.set_xlim(2000, 2025.5); ax.set_ylim(-350, 470); ax.set_xticks(range(2001, 2025, 4))
out(fig, "02b-births-deaths", rows, title="Fewer births, more deaths, more leaving than arriving",
    caption="Oglala Lakota County, yearly estimates from July to June, 2001-2024. Breaks in the lines mark where one set of estimates ends and the next begins. These are estimates, not counts.",
    source="Census Bureau, county population estimates and components of change, Vintages 2009, 2020 and 2024",
    width="column", data_through="2024", cadence="yearly")

# ---------- 06 coverage ----------
C = pd.read_csv(A / "coverage_pineridge.csv")
fig, (a1, a2) = panel_fig(2, 1600, 1000); rows = []
u = C[C.measure == "uninsured_19_64_pct"].set_index("area").pct
lab1 = [("Pine Ridge (five tracts)", "Pine\nRidge"), ("South Dakota", "South\nDakota"), ("United States", "United\nStates")]
for i, (k, nm) in enumerate(lab1):
    a1.bar(i, u[k], color=d4.ACCENT if i == 0 else d4.CONTEXT, width=0.6)
    a1.annotate(f"{u[k]:.0f}%", (i, u[k]), xytext=(0, 6), textcoords="offset points", ha="center", fontsize=d4.LABEL_PT, fontweight="semibold", color=d4.TEXT)
    rows.append(("2020-2024", u[k], f"Uninsured adults 19-64: {k}"))
a1.set_xticks(range(3)); a1.set_xticklabels([n for _, n in lab1], color=d4.TEXT)
a1.set_title("Adults 19 to 64 the survey\ncounts as uninsured, 2020-2024", loc="left", fontsize=d4.NOTE_PT, fontweight="semibold", color=d4.TEXT)
m = C[C.measure == "medicaid_enrolled_all_ages_pct"]
for j, (yr, colr, tcol) in enumerate(((2024, d4.CONTEXT, d4.TEXT_MUTED), (2025, d4.ACCENT, BT))):
    sv = m[m.source.str.endswith(str(yr))].set_index("area").pct
    for i, k in enumerate(("Oglala Lakota County", "South Dakota")):
        x = i + (j - 0.5) * 0.36
        a2.bar(x, sv[k], width=0.34, color=colr)
        a2.annotate(f"{sv[k]:.0f}%", (x, sv[k]), xytext=(0, 6), textcoords="offset points", ha="center", fontsize=d4.NOTE_PT, fontweight="semibold", color=d4.TEXT)
        rows.append((f"SFY {yr}", sv[k], f"Medicaid enrolled, all ages: {k}"))
    a2.text(1.55, 69 - j * 7, f"{yr - 1}-{str(yr)[2:]}", ha="right", va="top", fontsize=d4.NOTE_PT, fontweight="semibold", color=tcol)
a2.set_xticks([0, 1]); a2.set_xticklabels(["Oglala Lakota\nCounty", "South\nDakota"], color=d4.TEXT)
a2.set_title("People of all ages enrolled in S.D.\nMedicaid in an average month", loc="left", fontsize=d4.NOTE_PT, fontweight="semibold", color=d4.TEXT)
for a in (a1, a2):
    a.set_ylim(0, 70); a.set_yticks([0, 20, 40, 60]); a.yaxis.set_major_formatter(pct)
out(fig, "06-coverage", rows, title="The survey says uninsured; state records say Medicaid",
    caption="Left: the survey counts people with only Indian Health Service care as uninsured. Right: state records; 2023-24 means July 2023 to June 2024. Most survey years came before South Dakota expanded Medicaid on July 1, 2023.",
    source="Census Bureau, ACS 2020-2024, table B27010; South Dakota Department of Social Services, Medicaid Reports, SFY 2024 and 2025",
    width="column", data_through="2025")

# ---------- 04 life expectancy ----------
chr_ = pd.read_csv(RAW / "chr" / "analytic_supplement_20260325.csv", dtype={"fipscode": str}, low_memory=False).set_index("fipscode")
le = pd.to_numeric(chr_["v147_rawvalue"], errors="coerce")
lr = [("Oglala Lakota County", le["46102"]), ("South Dakota", le["46000"]), ("United States", le["00000"])]
fig, ax = d4.figure(1600, 800); ys = [2, 1, 0]
for yy, (lab, v) in zip(ys, lr):
    ax.barh(yy, v, height=0.55, color=d4.ACCENT if yy == 2 else d4.CONTEXT)
    ax.annotate(f"{v:.1f} years", (v, yy), xytext=(8, 0), textcoords="offset points", va="center", fontsize=d4.LABEL_PT,
                fontweight="bold" if yy == 2 else "normal", color=d4.TEXT)
ax.set_yticks(ys); ax.set_yticklabels([r[0] for r in lr], color=d4.TEXT, fontsize=d4.LABEL_PT); ax.set_xticks([]); ax.grid(False)
ax.set_xlim(0, max(v for _, v in lr) * 1.3); ax.spines["bottom"].set_visible(False)
out(fig, "04-life-expectancy", [("2021-2023", round(v, 1), lab) for lab, v in lr],
    title=f"Life expectancy here is {round(le['00000'], 1) - round(le['46102'], 1):.1f} years below the U.S.",
    caption="Life expectancy at birth, 2021-2023, from death records, for the whole county.",
    source="County Health Rankings & Roadmaps, 2026 supplemental release", width="column", data_through="2023")

# ---------- 07 liver disease deaths ----------
I = pd.read_csv(A / "health_ihme_pineridge.csv"); Lv = I[I.measure == "cirrhosis_deaths"].set_index("sex")
fig, ax = d4.figure(); rows = []; ticks = []; tl = []
areas = (("county", "Oglala\nLakota Co.", d4.ACCENT), ("south_dakota", "S.D.", d4.CONTEXT), ("us", "U.S.", d4.CONTEXT))
for i, sex in enumerate(("Female", "Male")):
    for j, (k, nm, colr) in enumerate(areas):
        x = i * 1.3 + (j - 1) * 0.36; v = Lv.loc[sex, k]
        ax.bar(x, v, width=0.32, color=colr)
        inside = v > 100
        ax.annotate(f"{v:.1f}", (x, v), xytext=(0, -10 if inside else 6), textcoords="offset points", ha="center", va="top" if inside else "bottom",
                    fontsize=d4.LABEL_PT, fontweight="semibold", color=d4.BG if inside else d4.TEXT)
        ticks.append(x); tl.append(nm); rows.append(("2014", v, f"{'Women' if sex == 'Female' else 'Men'}: {nm.replace(chr(10), ' ')}"))
    ax.text(i * 1.3, -0.20, "Women" if sex == "Female" else "Men", transform=ax.get_xaxis_transform(), ha="center", va="top",
            fontsize=d4.LABEL_PT, fontweight="bold", color=d4.TEXT)
ax.set_xticks(ticks); ax.set_xticklabels(tl, fontsize=d4.NOTE_PT); ax.set_ylim(0, 260)
out(fig, "07-liver", rows, title="Highest liver disease death rate of any U.S. county, 2014",
    caption="Deaths from cirrhosis and other chronic liver disease per 100,000 people, age-standardized, 2014. "
            "Oglala Lakota County ranked last of 3,142 U.S. counties for women and for men.",
    source="Institute for Health Metrics and Evaluation (IHME), US County Profile: Oglala Lakota County, 2015",
    width="column", data_through="2014")
