"""Owsley County (R004) charts redrawn in the new site design (2026-12-10), per ~/.claude/d4tp-process/CHARTS.md.

Same data, numbers, date ranges, axis scales and chart types as the old charts (82 for the key table, 81 for 01b,
99ec locator, 99ed 04-07). Only the look changes: light background, Inter, site colors, and no title, subtitle or
source drawn in the picture. Data come from the CSVs those scripts use. Old pictures stay in images/ until Eric
approves; Eric approved the swap on Dec. 10, 2026, so charts now write to images/ (old versions in images/old/), each with a CSV and a .meta.json.
"""
import os, sys
from pathlib import Path
import pandas as pd, geopandas as gpd, matplotlib.pyplot as plt
from shapely.geometry import box
sys.path.insert(0, str(Path(__file__).parent)); sys.path.insert(0, os.path.expanduser("~/.claude/d4tp-process"))
from common import ROOT, RAW
import d4tp_chart_style as d4

d4.use()
A = ROOT / "analysis/spotlight"; OUT = ROOT / "posts/spotlight-owsley-county/images"; OUT.mkdir(parents=True, exist_ok=True)
C0, C1, C2 = d4.SERIES[0], d4.SERIES[1], d4.SERIES[2]; T0, T1, T2 = d4.SERIES_TEXT[0], d4.SERIES_TEXT[1], d4.SERIES_TEXT[2]
pct = plt.FuncFormatter(lambda v, _: f"{v:.0f}%"); com = plt.FuncFormatter(lambda v, _: f"{v:,.0f}")


def out(fig, stem, rows, **meta):
    d4.save(fig, OUT / f"{stem}.png"); plt.close(fig)
    pd.DataFrame(rows, columns=["date", "value", "series"]).to_csv(OUT / f"{stem}.csv", index=False)
    d4.write_meta(OUT / stem, **meta); print("wrote", stem)


def style(ax):
    ax.grid(axis="y", color=d4.GRID, lw=1); ax.tick_params(length=0)
    for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(d4.GRID)


# ---------- 00 key measures ----------
K = pd.read_csv(A / "key_measures.csv"); K = K[K.cand_id == "R004"]; assert len(K) == 10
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
    fig.text(xv, y, "Owsley County", fontsize=d4.TICK_PT, fontweight="semibold", color=T0, ha="right", va="bottom")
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
        dt = "2021-2023" if r.measure.startswith("Life") else ("2022" if side == "health" else "2020-2024")
        rows += [(dt, r.value, f"Owsley County: {r.measure}"), (dt, r.us_value, f"United States: {r.measure}")]
        y -= 0.082
    y -= 0.05
kv = K.set_index("measure"); v = kv.value; u = kv.us_value
out(fig, "00-key-measures", rows, title="Owsley County by the numbers",
    caption="Owsley County compared with the United States. Blue bars are Owsley; gray bars are the U.S.",
    source="Census Bureau, American Community Survey 2020-2024; CDC PLACES 2024; County Health Rankings & Roadmaps 2021-2023", data_through="2024",
    alt=(f"Table comparing Owsley County with the United States. Economy: median household income ${round(v['Median household income'], -2):,.0f} vs. "
         f"${round(u['Median household income'], -2):,.0f}; people in poverty {v['Poverty rate (%)']:.0f}% vs. {u['Poverty rate (%)']:.0f}%; "
         f"unemployment {v['Unemployment rate (%)']:.0f}% vs. {u['Unemployment rate (%)']:.0f}%; households on SNAP {v['Households on SNAP (%)']:.0f}% vs. {u['Households on SNAP (%)']:.0f}%; "
         f"homes vacant {v['Homes vacant (%)']:.0f}% vs. {u['Homes vacant (%)']:.0f}%. Health: life expectancy {v['Life expectancy (years)']:.1f} vs. {u['Life expectancy (years)']:.1f} years; "
         f"adults in fair or poor health {v['Fair or poor health (%)']:.0f}% vs. {u['Fair or poor health (%)']:.0f}%; diabetes {v['Diabetes (%)']:.0f}% vs. {u['Diabetes (%)']:.0f}%; "
         f"high blood pressure {v['High blood pressure (%)']:.0f}% vs. {u['High blood pressure (%)']:.0f}%; frequent mental distress {v['Frequent mental distress (%)']:.0f}% vs. {u['Frequent mental distress (%)']:.0f}%."))

# ---------- 00b locator ----------
CRS = "EPSG:32617"
T20 = pd.read_csv(A / "final_sets.csv", dtype={"tracts": str}).set_index("cand_id").loc["R004"].tracts.split(";")
alltr = gpd.read_file(RAW / "tiger" / "cb_2020_us_tract_500k.shp")
tr = alltr[alltr.GEOID.isin(T20)].to_crs(CRS); assert len(tr) == 2
co = gpd.read_file(f"zip://{RAW / 'tiger' / 'cb_2020_us_county_500k.zip'}").query("STATEFP == '21'").to_crs(CRS)
ows = co[co.GEOID == "21189"]
nb = co[co.touches(ows.union_all()) | co.intersects(ows.union_all().buffer(200))]; nb = nb[nb.GEOID != "21189"]
st = gpd.read_file(f"zip://{RAW / 'tiger' / 'cb_2020_us_state_500k.zip'}").to_crs(CRS)
town = gpd.read_file(f"zip://{RAW / 'tiger' / 'place' / 'cb_2020_21_place_500k.zip'}").query("NAME == 'Booneville'").to_crs(CRS)
rd = gpd.read_file(f"zip://{RAW / 'tiger' / 'roads' / 'tl_2024_21189_roads.zip'}")
rd = rd[rd.FULLNAME.isin(["State Hwy 11", "State Hwy 28", "State Hwy 30"])].to_crs(CRS)
lw = gpd.read_file(f"zip://{RAW / 'tiger' / 'linearwater' / 'tl_2023_21189_linearwater.zip'}")
river = lw[lw.FULLNAME == "South Fork Kentucky Riv"].to_crs(CRS)
aw = gpd.read_file(f"zip://{RAW / 'tiger' / 'water' / 'tl_2023_21189_areawater.zip'}")
river_poly = aw[aw.FULLNAME == "South Fork Kentucky Riv"].to_crs(CRS)
bx0, by0, bx1, by1 = ows.total_bounds; pad = 9000; frame = box(bx0 - pad, by0 - pad, bx1 + pad, by1 + pad)
fig, ax = d4.figure(1600, 1500)
co.clip(frame).plot(ax=ax, color=d4.BG_SUBTLE, edgecolor=d4.GRID, lw=0.8)
tr.plot(ax=ax, color=d4.ACCENT, alpha=0.25, lw=0); tr.boundary.plot(ax=ax, color=d4.ACCENT, lw=1, linestyle=":")
ows.boundary.plot(ax=ax, color=d4.ACCENT, lw=2.5)
river_poly.plot(ax=ax, color=C2, lw=0); river.plot(ax=ax, color=C2, lw=2.2)
rd.plot(ax=ax, color=d4.TEXT_MUTED, lw=1.6); town.plot(ax=ax, color=d4.TEXT, lw=0)
ax.set_xlim(frame.bounds[0], frame.bounds[2]); ax.set_ylim(frame.bounds[1], frame.bounds[3]); ax.set_axis_off()
c = town.union_all().centroid
ax.annotate("Booneville", (c.x, c.y), xytext=(c.x + 300, c.y + 1700), ha="center", va="bottom", color=d4.TEXT, fontsize=d4.LABEL_PT, fontweight="bold")
for _, r in nb.iterrows():
    p = r.geometry.intersection(frame).representative_point()
    ax.annotate(r.NAME, (p.x, p.y), ha="center", va="center", color=d4.TEXT_MUTED, fontsize=d4.NOTE_PT)
ax.annotate("OWSLEY\nCOUNTY", (bx0 + 0.27 * (bx1 - bx0), by0 + 0.66 * (by1 - by0)), ha="center", color=T0, fontsize=d4.LABEL_PT, fontweight="bold")
rv = river_poly.union_all().representative_point()
ax.annotate("South Fork of the\nKentucky River", (rv.x, rv.y), xytext=(-30, -40), textcoords="offset points", ha="right", color=T2, fontsize=d4.NOTE_PT)
for nm, lab, f in (("State Hwy 11", "KY 11", 0.15), ("State Hwy 30", "KY 30", 0.85), ("State Hwy 28", "KY 28", 0.6)):
    seg = rd[rd.FULLNAME == nm]
    if len(seg):
        g = seg.union_all(); p = g.interpolate(f, normalized=True) if g.geom_type == "LineString" else seg.geometry.iloc[0].interpolate(0.5, normalized=True)
        ax.annotate(lab, (p.x, p.y), xytext=(7, 4), textcoords="offset points", color=d4.TEXT, fontsize=d4.NOTE_PT, fontweight="semibold")
ins = fig.add_axes([0.04, 0.04, 0.30, 0.17]); ky = st[st.STUSPS == "KY"]
ky.plot(ax=ins, color=d4.BG_SUBTLE, edgecolor=d4.CONTEXT, lw=0.8); ows.plot(ax=ins, color=d4.ACCENT, lw=0); ins.set_axis_off()
ins.annotate("Kentucky", (0.08, 0.95), xycoords="axes fraction", color=d4.TEXT_MUTED, fontsize=d4.NOTE_PT)
out(fig, "00b-locator", [("2020", 2, "census tracts in Owsley County")], title="Owsley County, in the hills of eastern Kentucky",
    caption="The county's two census tracts (blue, dotted line between them) make up the whole county. The South Fork of the Kentucky River runs north through it. Gray lines are state highways.",
    source="Census Bureau 2020 tracts, counties and places; TIGER/Line roads and water",
    alt="Map of Owsley County, Kentucky, shaded blue, with a dotted line between its two census tracts. Booneville sits near the center, "
        "where state highways KY 11, 28 and 30 meet. The South Fork of the Kentucky River runs north through the county. Neighboring Lee, "
        "Breathitt, Perry, Clay and Jackson counties are labeled. An inset shows the county's place in eastern Kentucky.")

# ---------- 01b county population ----------
cc = pd.read_csv(RAW / "county_pop" / "cencounts.csv", dtype={"fips": str}, na_values=".")
old = cc[cc.fips == "21189"].iloc[0]
s = {int(k[3:]): old[k] for k in cc.columns if k.startswith("pop") and pd.notna(old[k])}
new = pd.read_csv(RAW / "county_pop" / "county_pop_2000_2020.csv", dtype={"fips": str})
for yy in (2000, 2010, 2020): s[yy] = int(new[(new.fips == "21189") & (new.year == yy)]["pop"].iloc[0])
s = pd.Series(s).sort_index().astype(float); pk = s.idxmax()
fig, ax = d4.figure(); style(ax)
ax.plot(s.index, s.values, color=d4.ACCENT, lw=d4.LINE_PT, marker="o", ms=6)
for x in sorted({s.index[0], pk, s.index[-1]}):
    ax.annotate(f"{s[x]:,.0f}", (x, s[x]), xytext=(0, 11), textcoords="offset points", ha="center", fontsize=d4.LABEL_PT, fontweight="semibold", color=d4.TEXT)
ax.set_ylim(0, s.max() * 1.18); ax.set_xlim(s.index[0] - 4, 2024); ax.set_xticks(range(1900, 2021, 20)); ax.yaxis.set_major_formatter(com)
out(fig, "01b-county-population", [(int(k), int(vv), "Owsley County population") for k, vv in s.items()],
    title=f"Owsley County peaked at {s[pk]:,.0f} people in {pk}", caption="People counted in each census, 1900-2020, for the whole county.",
    source="Census Bureau decennial census county counts (1900-1990 file via NBER; 2000-2020 Census API)", data_through="2020",
    alt=f"Line chart of Owsley County's population in each census from 1900 to 2020. It starts at {s[1900]:,.0f} in 1900, peaks at {s[pk]:,.0f} in {pk}, "
        f"falls to about {round(s[1970], -2):,.0f} by 1970, rises to about {round(s[1980], -2):,.0f} in 1980, and falls to {s[2020]:,.0f} in 2020.")

# ---------- 04 tobacco, two panels ----------
T = pd.read_csv(A / "tobacco_owsley.csv")
lb = T[T.measure == "TOBACCO, AIR-CURED LIGHT BURLEY (TYPE 31) - PRODUCTION, MEASURED IN LB"].set_index("year").value / 1e6
allf = T[(T.source == "CENSUS") & (T.measure == "FARM OPERATIONS - NUMBER OF OPERATIONS")].set_index("year").value
tobf = T[(T.source == "CENSUS") & (T.measure == "TOBACCO - OPERATIONS WITH AREA HARVESTED")].set_index("year").value
fig = plt.figure(figsize=(1600 / d4.DPI, 1700 / d4.DPI), dpi=d4.DPI)
a1 = fig.add_axes([0.11, 0.56, 0.74, 0.36]); a2 = fig.add_axes([0.11, 0.08, 0.74, 0.36], sharex=a1)
for a in (a1, a2): style(a); a.axvline(2004, color=d4.CONTEXT, lw=1.2, ls=":")
a1.annotate("2004: quota\nends", (2004, 2.85), xytext=(-6, 0), textcoords="offset points", ha="right", va="top", color=d4.TEXT_MUTED, fontsize=d4.NOTE_PT)
a1.plot(lb.index, lb.values, color=d4.ACCENT, lw=d4.LINE_PT)
for yy in (1972, 1982, 1999, 2005, 2014):
    a1.plot([yy], [lb[yy]], marker="o", ms=6, color=d4.ACCENT, mec="white")
    a1.annotate(f"{lb[yy]:.1f}M" if lb[yy] >= 1 else f"{lb[yy]*1000:.0f}K", (yy, lb[yy]), xytext=((16, 4) if yy == 1999 else (0, 9)), textcoords="offset points", ha="center", fontsize=d4.NOTE_PT)
a1.set_ylim(0, 3); a1.set_yticks([0, 1, 2, 3]); a1.yaxis.set_major_formatter(plt.FuncFormatter(lambda vv, _: f"{vv:g}M" if vv else "0"))
a1.set_title("Burley tobacco grown, in pounds", loc="left", fontsize=d4.LABEL_PT, fontweight="semibold", color=d4.TEXT)
a2.plot(allf.index, allf.values, color=d4.CONTEXT, lw=d4.LINE_PT, marker="o", ms=6, mec="white")
a2.plot(tobf.index, tobf.values, color=d4.ACCENT, lw=d4.LINE_PT, marker="o", ms=6, mec="white")
for yy in allf.index: a2.annotate(f"{allf[yy]:.0f}", (yy, allf[yy]), xytext=(0, 9), textcoords="offset points", ha="center", fontsize=d4.NOTE_PT)
for yy in tobf.index: a2.annotate(f"{tobf[yy]:.0f}", (yy, tobf[yy]), xytext=((14, -20) if yy == 2007 else (-20, -8)), textcoords="offset points", ha="center", fontsize=d4.NOTE_PT, color=T0)
a2.annotate("All farms", (2022, allf[2022]), xytext=(10, 0), textcoords="offset points", va="center", fontsize=d4.NOTE_PT, color=d4.TEXT_MUTED, annotation_clip=False)
a2.annotate("Farms that\ngrew tobacco", (2012, tobf[2012]), xytext=(12, 10), textcoords="offset points", va="center", fontsize=d4.NOTE_PT, color=T0, annotation_clip=False)
a2.set_ylim(0, 300); a2.set_title("Farms in each Census of Agriculture", loc="left", fontsize=d4.LABEL_PT, fontweight="semibold", color=d4.TEXT)
a2.set_xlim(1970, 2024); a2.set_xticks(range(1975, 2024, 10))
rows = [(int(k), round(vv * 1e6), "Burley tobacco, pounds") for k, vv in lb.items()] + [(int(k), int(vv), "All farms") for k, vv in allf.items()] + \
       [(int(k), int(vv), "Farms that grew tobacco") for k, vv in tobf.items()]
out(fig, "04-tobacco", rows, title="Most of Owsley's farms grew tobacco until the quota ended",
    caption="Owsley County. The county survey estimates in Quick Stats end in 2014. The 2017 and 2022 farm censuses report no tobacco for the county.",
    source="USDA National Agricultural Statistics Service, Quick Stats (annual survey and Census of Agriculture)", data_through="2022",
    alt=f"Two-panel chart. Top panel: burley tobacco grown in Owsley County, in pounds, from federal survey estimates: about {lb[1972]:.1f} million in 1972, "
        f"{lb[1982]:.1f} million in 1982, {lb[1999]:.1f} million in 1999, {lb[2005]*1000:.0f},000 in 2005 and {lb[2014]*1000:.0f},000 in 2014. Bottom panel: farms in each "
        f"Census of Agriculture. All farms: " + ", ".join(f"{allf[k]:.0f} in {k}" for k in allf.index) + ". Farms that grew tobacco: "
        + ", ".join(f"{tobf[k]:.0f} in {k}" for k in tobf.index) + ". A dotted line marks 2004, when the quota ended.")

# ---------- 05 transfer share ----------
W = pd.read_csv(A / "income_shares_owsley.csv")
O, Kk, U = (W[W.area == a].set_index("year") for a in ("Owsley County", "Kentucky", "United States"))
fig, ax = d4.figure(); style(ax)
for x, lab, ha, dx in ((2004, "2004: tobacco\nquota ends", "right", -5), (2014, "2014: Medicaid\nexpands", "left", 5)):
    ax.axvline(x, color=d4.CONTEXT, lw=1.2, ls=":")
    ax.annotate(lab, (x, 97), xytext=(dx, 0), textcoords="offset points", ha=ha, va="top", color=d4.TEXT_MUTED, fontsize=d4.NOTE_PT)
rows = []
for d, c, tc, nm, yrs in ((O, d4.ACCENT, T0, "Owsley County", (1969, 1990, 2004, 2014, 2025)), (Kk, C1, T1, "Kentucky", (1969, 2025)), (U, d4.CONTEXT, d4.TEXT_MUTED, "U.S.", (1969, 2025))):
    s = d.transfers_pct.dropna(); ax.plot(s.index, s.values, color=c, lw=d4.LINE_PT)
    rows += [(int(k), round(vv, 2), nm) for k, vv in s.items()]
    for yy in yrs:
        ax.plot([yy], [s[yy]], marker="o", ms=6, color=c, mec="white")
        ax.annotate(f"{s[yy]:.0f}%", (yy, s[yy]), xytext=(0, 9 if nm != "U.S." else -20), textcoords="offset points", ha="center", fontsize=d4.NOTE_PT)
    ax.annotate(nm, (2025, s[2025]), xytext=(14, 0), textcoords="offset points", va="center", color=tc, fontsize=d4.LABEL_PT, fontweight="semibold", annotation_clip=False)
ax.set_xlim(1966, 2028); ax.set_ylim(0, 100); ax.set_xticks(range(1970, 2026, 10)); ax.yaxis.set_major_formatter(pct)
fig.subplots_adjust(right=0.80)
so = O.transfers_pct
out(fig, "05-transfers-share", rows, title="Government payments grew from a third of Owsley's income to nearly two thirds",
    caption="Payments from government to people, such as Social Security, Medicare, Medicaid and food aid, as a share of all personal income, 1969 to 2025. Medicare and Medicaid are mostly paid to doctors and hospitals on behalf of residents.",
    source="U.S. Bureau of Economic Analysis, table CAINC30", data_through="2025",
    alt=f"Line chart of payments to people as a share of personal income, 1969 to 2025. Owsley County: {so[1969]:.0f}% in 1969, {so[1990]:.0f}% in 1990, {so[2004]:.0f}% in 2004, "
        f"{so[2014]:.0f}% in 2014 and {so[2025]:.0f}% in 2025. Kentucky: {Kk.transfers_pct[1969]:.0f}% in 1969 and {Kk.transfers_pct[2025]:.0f}% in 2025. United States: "
        f"{U.transfers_pct[1969]:.0f}% in 1969 and {U.transfers_pct[2025]:.0f}% in 2025. Dotted lines mark 2004, when the tobacco quota ended, and 2014, when Medicaid expanded.")

# ---------- 06 Medicaid vs earnings in the county ----------
e = O.earnings_place_of_work.dropna() / 1000; m = O.medicaid.dropna() / 1000; e = e[e.index <= 2022]; m = m[m.index <= 2022]
fig, ax = d4.figure(); style(ax)
ax.axvline(2014, color=d4.CONTEXT, lw=1.2, ls=":")
ax.annotate("2014: Medicaid\nexpands", (2014, 50), xytext=(-5, 0), textcoords="offset points", ha="right", va="top", color=d4.TEXT_MUTED, fontsize=d4.NOTE_PT)
for s, c, tc, nm in ((e, d4.CONTEXT, d4.TEXT_MUTED, "Earnings from all\nwork in the county"), (m, d4.ACCENT, T0, "Medicaid payments\nfor residents' care")):
    ax.plot(s.index, s.values, color=c, lw=d4.LINE_PT)
    earn = nm.startswith("Earn")
    for yy in (1990, 2014, 2022):
        ax.plot([yy], [s[yy]], marker="o", ms=6, color=c, mec="white")
        off = {(True, 1990): (-24, 9), (False, 1990): (0, -20), (True, 2014): (16, -20), (False, 2014): (-34, 4),
               (True, 2022): (14, -36), (False, 2022): (-46, -4)}[(earn, yy)]
        ax.annotate(f"${s[yy]:.1f}M", (yy, s[yy]), xytext=off, textcoords="offset points", ha="center", fontsize=d4.NOTE_PT)
    ax.annotate(nm, (2022, s[2022]), xytext=(12, 0), textcoords="offset points", va="center", color=tc, fontsize=d4.NOTE_PT, fontweight="semibold", annotation_clip=False)
ax.set_xlim(1966, 2024); ax.set_ylim(0, 60); ax.set_xticks(range(1970, 2021, 10)); ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda vv, _: f"${vv:.0f}M"))
fig.subplots_adjust(right=0.76)
out(fig, "06-medicaid-earnings", [(int(k), round(vv, 3), "Earnings from work located in Owsley ($M)") for k, vv in e.items()] +
    [(int(k), round(vv, 3), "Medicaid payments for residents' care ($M)") for k, vv in m.items()],
    title="Since 2014, Medicaid has paid more than all work located in Owsley earns",
    caption="Owsley County, 1969 to 2022, in dollars of each year (not adjusted for inflation). Earnings include wages, benefits and business owners' income from work located in the county.",
    source="U.S. Bureau of Economic Analysis, tables CAINC30 and CAINC35", data_through="2022",
    alt=f"Line chart, Owsley County, in dollars of each year. Earnings from all work located in the county: ${e[1990]:.1f} million in 1990, ${e[2014]:.1f} million in 2014 "
        f"and ${e[2022]:.1f} million in 2022. Medicaid payments for residents' care: ${m[1990]:.1f} million in 1990, ${m[2014]:.1f} million in 2014 and ${m[2022]:.1f} million in 2022. "
        "A dotted line marks 2014, when Medicaid expanded.")

# ---------- 07 coverage and work ----------
I = pd.read_csv(A / "insurance_owsley.csv").set_index(["area", "measure"])
groups = [("medicaid_19_64_pct", "On Medicaid,\nages 19 to 64"), ("uninsured_19_64_pct", "Uninsured,\nages 19 to 64"), ("employed_20_64_pct", "Have a job,\nages 20 to 64"), ("employed_25_54_pct", "Have a job,\nages 25 to 54")]
areas = [("Owsley County", d4.ACCENT), ("Kentucky", C1), ("United States", d4.CONTEXT)]
fig, ax = d4.figure(); style(ax); w = 0.25; rows = []
for i, (meas, lab) in enumerate(groups):
    for j, (a, c) in enumerate(areas):
        vv = I.loc[(a, meas), "pct"]; x = i + (j - 1) * w * 1.08
        ax.bar(x, vv, width=w, color=c, label=a if i == 0 else None); rows.append(("2020-2024", round(vv, 1), f"{a}: {lab.replace(chr(10), ' ')}"))
        ax.annotate(f"{vv:.0f}%", (x, vv), xytext=(0, 5), textcoords="offset points", ha="center", fontsize=d4.NOTE_PT)
ax.set_xticks(range(len(groups))); ax.set_xticklabels([g[1] for g in groups]); ax.set_ylim(0, 100); ax.yaxis.set_major_formatter(pct)
ax.legend(loc="upper center", ncol=3, frameon=False, fontsize=d4.NOTE_PT)
mo = I.loc[("Owsley County", "medicaid_19_64_pct"), "moe_pts"]; me = I.loc[("Owsley County", "employed_25_54_pct"), "moe_pts"]
g = lambda a, k: I.loc[(a, k), "pct"]
out(fig, "07-coverage", rows, title="More than half of Owsley's working-age adults are on Medicaid",
    caption=f"Medicaid includes other public coverage based on income. 2020-2024. Survey estimates for a small county: the margin of error is about {mo:.0f} points for Medicaid and {me:.0f} points for having a job at ages 25 to 54. Ages 20 to 64 is the closest age range in the Census table to the 2027 work rule, which covers ages 19 to 64.",
    source="Census Bureau, American Community Survey 2020-2024, tables C27007, B27010 and B23001", data_through="2024",
    alt=f"Bar chart, 2020-2024. On Medicaid, ages 19 to 64: Owsley County {g('Owsley County','medicaid_19_64_pct'):.0f}%, Kentucky {g('Kentucky','medicaid_19_64_pct'):.0f}%, "
        f"United States {g('United States','medicaid_19_64_pct'):.0f}%. No health insurance, ages 19 to 64: Owsley {g('Owsley County','uninsured_19_64_pct'):.0f}%, Kentucky "
        f"{g('Kentucky','uninsured_19_64_pct'):.0f}%, United States {g('United States','uninsured_19_64_pct'):.0f}%. Have a job, ages 20 to 64: Owsley {g('Owsley County','employed_20_64_pct'):.0f}%, Kentucky {g('Kentucky','employed_20_64_pct'):.0f}%, United States {g('United States','employed_20_64_pct'):.0f}%. Have a job, ages 25 to 54: Owsley {g('Owsley County','employed_25_54_pct'):.0f}%, "
        f"Kentucky {g('Kentucky','employed_25_54_pct'):.0f}%, United States {g('United States','employed_25_54_pct'):.0f}%.")
