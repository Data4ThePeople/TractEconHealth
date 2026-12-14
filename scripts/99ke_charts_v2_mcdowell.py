"""McDowell County (R007) story charts redrawn in the new site design (2026-12-14), per ~/.claude/d4tp-process/CHARTS.md,
"Rebuilding an older chart in the new design".

Same data, numbers, labels, date ranges, axis scales and chart types as the old charts:
  00b-locator.png    scripts/99dc_locator_map_mcdowell.py (2020 tracts and places, TIGER/Line roads and water)
  02-coal-jobs.png   scripts/99dd_charts_mcdowell.py (analysis/spotlight/coal_jobs_mcdowell.csv)
  02b-coke-coal.png  scripts/99dg_steel_coke_mcdowell.py (analysis/spotlight/steel_coke_us.csv)
  02c-jobs-other.png scripts/99dh_jobs_industry_mcdowell.py (analysis/spotlight/jobs_mining_other_mcdowell.csv)
  03-income.png      scripts/99dd_charts_mcdowell.py (analysis/spotlight/income_sources_mcdowell.csv)
  04-medicaid.png    scripts/99dd_charts_mcdowell.py (analysis/spotlight/care_mcdowell.csv)
  05-vacancy.png     scripts/99di_vacancy_mcdowell.py (analysis/spotlight/vacancy_time_mcdowell.csv, vacancy_mcdowell.csv)
The data come from the CSVs those scripts saved (and the same raw map files), so the numbers match by construction.
Nothing is fetched. Only the look changes: white background, Inter, site colors, and no title, subtitle or source
drawn in the picture. Each chart writes the PNG, a CSV (date, value, series) and a .meta.json (title, caption, source,
alt) to posts/spotlight-mcdowell-county/images/v2/. The old pictures stay in images/ until Eric approves the swap.
"""
import os, sys
from pathlib import Path
import pandas as pd, geopandas as gpd, matplotlib.pyplot as plt
from shapely.geometry import box
sys.path.insert(0, str(Path(__file__).parent)); sys.path.insert(0, os.path.expanduser("~/.claude/d4tp-process"))
from common import ROOT, RAW
import d4tp_chart_style as d4

d4.use()
A = ROOT / "analysis/spotlight"; POSTD = ROOT / "posts/spotlight-mcdowell-county"; OUT = POSTD / "images" / "v2"
OUT.mkdir(parents=True, exist_ok=True)
POST = (POSTD / "POST.md").read_text().replace("(images/v2/", "(images/")  # posts now point at v2
B, O, T = d4.SERIES[0], d4.SERIES[1], d4.SERIES[2]
BT, OT, TT = d4.SERIES_TEXT[0], d4.SERIES_TEXT[1], d4.SERIES_TEXT[2]
pct = plt.FuncFormatter(lambda v, _: f"{v:.0f}%"); com = plt.FuncFormatter(lambda v, _: f"{v:,.0f}")
NOTES = []  # alt-text changes, to tell Eric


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
        if a not in alt: continue  # already fixed in POST.md
        alt = alt.replace(a, b); NOTES.append((stem, a, b))
    d4.write_meta(OUT / stem, alt=alt, **meta)
    print("wrote", stem)


def dot(ax, x, y, color, ms=8):
    ax.plot([x], [y], "o", ms=ms, color=color, mec=d4.BG, mew=1.8, zorder=4)


def lab(ax, x, y, txt, dy=10, ha="center", color=None, size=None, dx=0, va=None):
    ax.annotate(txt, (x, y), xytext=(dx, dy), textcoords="offset points", ha=ha, va=va or ("bottom" if dy >= 0 else "top"),
                color=color or d4.TEXT, fontsize=size or d4.NOTE_PT, fontweight="semibold", linespacing=1.1)


def two_panels(h=1500):
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(1600 / d4.DPI, h / d4.DPI), dpi=d4.DPI, sharex=True, layout="constrained")
    fig.get_layout_engine().set(h_pad=0.25, w_pad=0.15, hspace=0.08)
    return fig, a1, a2


def panel_title(ax, s):
    ax.set_title(s, loc="left", fontsize=d4.LABEL_PT, fontweight="semibold", color=d4.TEXT, pad=12)


# ---------- 00b locator (from 99dc) ----------
CRS = "EPSG:32617"
T20 = pd.read_csv(A / "final_sets.csv", dtype={"tracts": str}).set_index("cand_id").loc["R007"].tracts.split(";")
alltr = gpd.read_file(RAW / "tiger" / "cb_2020_us_tract_500k.shp")
cty = alltr[alltr.GEOID.str.startswith("54047")].to_crs(CRS); county = cty.dissolve()
tr = cty[cty.GEOID.isin(T20)]; assert len(tr) == 5
left = cty[cty.GEOID == "54047954503"]
pl = gpd.read_file(f"zip://{RAW / 'tiger' / 'place' / 'cb_2020_54_place_500k.zip'}").to_crs(CRS)
towns = ["Welch", "Gary", "War", "Iaeger", "Kimball", "Northfork", "Davy", "Bradshaw", "Keystone"]
pl = pl[pl.NAME.isin(towns)]
st = gpd.read_file(f"zip://{RAW / 'tiger' / 'cb_2020_us_state_500k.zip'}").to_crs(CRS)
rd = gpd.read_file(f"zip://{RAW / 'tiger' / 'roads' / 'tl_2024_54047_roads.zip'}")
rd = rd[rd.RTTYP.isin(["U", "S"])].to_crs(CRS)
w = gpd.read_file(f"zip://{RAW / 'tiger' / 'water' / 'tl_2024_54047_linearwater.zip'}").to_crs(CRS)
streams = w[w.FULLNAME.fillna("").isin(["Tug Frk", "Dry Frk", "Elkhorn Crk"])]
x0, y0, x1, y1 = county.total_bounds; pad = 2500
frame = box(x0 - pad, y0 - pad, x1 + pad, y1 + pad)
fig = plt.figure(figsize=(1600 / d4.DPI, 1300 / d4.DPI), dpi=d4.DPI); ax = fig.add_axes([0.01, 0.02, 0.98, 0.96])
ax.grid(False)
county.plot(ax=ax, color=d4.BG_SUBTLE, lw=0); county.boundary.plot(ax=ax, color=d4.CONTEXT, lw=1.2)
tr.plot(ax=ax, color=B, alpha=0.30, lw=0)
streams.plot(ax=ax, color=T, lw=1.8)
rd.plot(ax=ax, color=d4.TEXT_MUTED, lw=1.2)
tr.dissolve().boundary.plot(ax=ax, color=B, lw=2.2)
left.boundary.plot(ax=ax, color=d4.TEXT, lw=1.8, linestyle=(0, (4, 3)))
ax.set_xlim(frame.bounds[0], frame.bounds[2]); ax.set_ylim(frame.bounds[1], frame.bounds[3] + 6000); ax.set_axis_off()
ax.set_aspect("equal")
# offsets in points; label boxes keep names readable over roads and streams
off = {"Welch": (-10, 0), "Kimball": (6, 10), "Gary": (-10, 0), "War": (8, -6), "Iaeger": (-8, 8), "Northfork": (8, 8),
       "Davy": (8, -2), "Bradshaw": (-8, -16), "Keystone": (8, -18)}
for _, r in pl.iterrows():
    p = r.geometry.representative_point(); dx, dy = off[r.NAME]
    ax.plot(p.x, p.y, "o", ms=6, color=d4.TEXT, mec=d4.BG, mew=1.2, zorder=5)
    ax.annotate(r.NAME, (p.x, p.y), xytext=(dx, dy), textcoords="offset points", ha="left" if dx > 0 else "right", va="center",
                color=d4.TEXT, fontsize=d4.NOTE_PT, fontweight="bold" if r.NAME in ("Welch", "Gary") else "semibold", zorder=6,
                bbox=dict(boxstyle="round,pad=0.12", fc=d4.BG, ec="none", alpha=0.75))
for nm, lb, f, dx, dy in (("Tug Frk", "Tug Fork", 0.35, 0, -14), ("Dry Frk", "Dry Fork", 0.5, 0, -14), ("Elkhorn Crk", "Elkhorn Creek", 0.6, -95, -12)):
    s = streams[streams.FULLNAME == nm]
    if len(s):
        g = s.union_all()
        p = (g.geoms[len(g.geoms) // 2] if hasattr(g, "geoms") else g).interpolate(f, normalized=True)
        ax.annotate(lb, (p.x, p.y), xytext=(dx, dy), textcoords="offset points", ha="center", va="top", color=TT,
                    fontsize=d4.NOTE_PT - 1, style="italic", fontweight="semibold", zorder=6,
                    bbox=dict(boxstyle="round,pad=0.12", fc=d4.BG, ec="none", alpha=0.75))  # clear of roads and lines, like the town labels
lp = left.geometry.iloc[0].representative_point()
ax.annotate("Left out: Welch, Kimball\nand the federal prison\n(dashed line)", (lp.x, lp.y), xytext=(lp.x - 4000, y1 + 500),
            color=d4.TEXT_MUTED, fontsize=d4.NOTE_PT, arrowprops=dict(arrowstyle="-", color=d4.TEXT_MUTED, lw=1), zorder=6)
ax.annotate("McDowell County", (x0 - 1500, y1 + 1200), color=d4.TEXT_MUTED, fontsize=d4.NOTE_PT)
ax.annotate("VIRGINIA", (x1 - 9000, y0 + 1500), color=d4.TEXT_MUTED, fontsize=d4.NOTE_PT - 1)
ax.annotate("KENTUCKY", (x0 - 1500, y0 + 16000), color=d4.TEXT_MUTED, fontsize=d4.NOTE_PT - 1)
ins = fig.add_axes([0.02, 0.06, 0.19, 0.22]); wv = st[st.STUSPS == "WV"]
wv.plot(ax=ins, color=d4.BG_SUBTLE, edgecolor=d4.TEXT_MUTED, lw=0.8)
c = county.geometry.iloc[0].centroid
ins.plot([c.x], [c.y], marker="o", ms=9, color=B, mec=d4.BG); ins.set_axis_off(); ins.set_aspect("equal")
ins.annotate("West Virginia", (0.5, -0.1), xycoords="axes fraction", color=d4.TEXT_MUTED, fontsize=d4.NOTE_PT - 1, ha="center")
out(fig, "00b-locator", [("2020", 5, "census tracts in this story")],
    alt_fix=(("Five census tracts shaded pink", "Five census tracts shaded blue"), ("Blue lines show streams", "Green lines show streams")),
    title="McDowell County's coal camps",
    caption="The five census tracts in this story (blue) inside McDowell County, West Virginia. Green lines are the Tug Fork, "
            "Dry Fork and Elkhorn Creek. Gray lines are U.S. and state routes.",
    source="Census Bureau 2020 tracts and places, TIGER/Line roads and water", width="column", data_through="2020")

# ---------- 02 coal and mining jobs (from 99dd) ----------
C = pd.read_csv(A / "coal_jobs_mcdowell.csv").set_index("year")
fig, a1, a2 = two_panels()
t = C.coal_tons.loc[1950:2008] / 1e6
a1.plot(t.index, t.values, color=B)
for y in (1950, 1980, 1990, 2008):
    dot(a1, y, t[y], B); lab(a1, y, t[y], f"{t[y]:.1f}M\n{y}", dy=24 if y == 1950 else 12, ha="left" if y == 1950 else "center", dx=-6 if y == 1950 else 0)
a1.set_ylim(0, 30); a1.set_yticks([0, 10, 20, 30]); a1.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:.0f}M"))
panel_title(a1, "Coal mined, in tons (the state series we use ends in 2008)")
for sysname in ("SIC", "NAICS"):
    j = C[C.industry_system == sysname].mining_jobs  # keep NaN so withheld years show as gaps
    a2.plot(j.index, j.values, color=B); a2.plot(j.index, j.values, "o", ms=3.5, color=B)
j = C.mining_jobs
for y, dy in ((1969, 12), (1976, 12), (1980, 12), (1990, 12), (2022, 12)):
    if y == 1969: dot(a2, y, j[y], B); lab(a2, y, j[y], f"{j[y]:,.0f}\n{y}", dx=-10, dy=0, ha="right", va="center"); continue
    dot(a2, y, j[y], B); lab(a2, y, j[y], f"{j[y]:,.0f}\n{y}", dy=dy, ha="left" if y == 1980 else "center")
a2.annotate("Gap: industry codes\nchanged in 2001, and some\nyears are withheld", (2011, 3700), va="bottom", color=d4.TEXT_MUTED,
            fontsize=d4.NOTE_PT - 1, ha="center", linespacing=1.1)
a2.set_ylim(0, 12000); a2.set_yticks([0, 4000, 8000, 12000]); a2.yaxis.set_major_formatter(com)
panel_title(a2, "Mining jobs in the county, counting the self-employed")
a2.set_xlim(1946, 2026)
rows = [(int(y), round(v, 3), "Coal mined, millions of tons") for y, v in t.items() if pd.notna(v)]
rows += [(int(y), int(v), "Mining jobs (SIC 1969-2000, NAICS 2001-2022)") for y, v in C.mining_jobs.dropna().items()]
out(fig, "02-coal-jobs", rows,
    title="From 1980 to 1990, coal output fell 21%. Mining jobs fell 78%.",
    caption="McDowell County. Coal mined in millions of tons, yearly, 1950-2008; mining jobs located in the county, yearly, 1969-2022.",
    source="West Virginia Office of Miners' Health, Safety and Training, coal production 1883-2008; "
           "U.S. Bureau of Economic Analysis, tables CAEMP25S and CAEMP25N",
    width="column", data_through="2022", cadence="yearly")

# ---------- 02b coal for coke and for power (from 99dg) ----------
D = pd.read_csv(A / "steel_coke_us.csv").set_index("year")
fig, a1, a2 = two_panels()
# label placement (points): moved off the line where the default above-center spot sits on it
POS02B = {("coal_coke_plants_kst", 1950): dict(dx=-10, dy=0, ha="right", va="center"),
          ("coal_coke_plants_kst", 1982): dict(dx=8, dy=10, ha="left"),
          ("coal_electric_power_kst", 1982): dict(dx=-10, dy=8, ha="right"),
          ("coal_electric_power_kst", 2020): dict(dx=-10, dy=-4, ha="right", va="top")}
for a, col, ttl, top, ticks, yrs in ((a1, "coal_coke_plants_kst", "Coal used to make coke for steel", 130, [0, 40, 80, 120], (1950, 1973, 1982, 2000, 2020)),
                                     (a2, "coal_electric_power_kst", "Coal burned to make electricity", 1250, [0, 400, 800, 1200], (1950, 1973, 1982, 2007, 2020))):
    s = D[col] / 1e3
    a.plot(s.index, s.values, color=B)
    for y in yrs:
        kw = POS02B.get((col, y), {})
        dot(a, y, s[y], B); lab(a, y, s[y], f"{s[y]:,.0f}M\n{y}", **{"dy": 12, **kw})
    a.set_ylim(0, top); a.set_yticks(ticks); a.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:,.0f}M"))
    panel_title(a, ttl + ", millions of short tons")
a2.set_xlim(1946, 2024)
rows = [(int(y), round(v / 1e3, 3), "Coal used at coke plants, millions of short tons") for y, v in D.coal_coke_plants_kst.items()]
rows += [(int(y), round(v / 1e3, 3), "Coal used by the electric power sector, millions of short tons") for y, v in D.coal_electric_power_kst.items()]
out(fig, "02b-coke-coal", rows,
    alt_fix=(('titled "From 1973 to 1982, coal used for steel fell 57%. Coal for power kept rising until 2007."',
              'titled "1973 to 1982: coal for steel fell 57%, coal for power rose."'),),
    title="1973 to 1982: coal for steel fell 57%, coal for power rose",
    caption="U.S. coal use in millions of short tons, yearly, 1950-2020. Each panel has its own scale.",
    source="U.S. Energy Information Administration, Monthly Energy Review, table 6.2 (coal consumption by sector)",
    width="column", data_through="2020", cadence="yearly")

# ---------- 02c mining jobs and all other jobs (from 99dh) ----------
S = pd.read_csv(A / "jobs_mining_other_mcdowell.csv").set_index("year")
fig, ax = d4.figure(1600, 1000)
for col, c, tc, nm, yrs in (("mining", B, BT, "Mining jobs", ((1969, -14), (1976, 12), (1990, 12), (2022, 12))),
                            ("other", O, OT, "All other jobs", ((1969, 12), (1980, 12), (1990, 12), (2022, 12)))):
    for sysname in ("SIC", "NAICS"):
        s = S[S.system == sysname][col]  # keep NaN so withheld years show as gaps
        ax.plot(s.index, s.values, color=c)
        ax.plot(s.index, s.values, "o", ms=3.5, color=c)  # single years between withheld years
    s = S[col]
    for y, dy in yrs:
        kw = dict(dx=10, dy=4, ha="left", va="bottom") if (col, y) == ("other", 1980) else dict(dy=dy)  # off the mining line
        dot(ax, y, s[y], c); lab(ax, y, s[y], f"{s[y]:,.0f}\n{y}", **kw)
    ax.annotate(nm, (2022, s[2022]), xytext=(14, 0), textcoords="offset points", va="center", color=tc,
                fontsize=d4.LABEL_PT, fontweight="semibold", annotation_clip=False)
ax.set_xlim(1966, 2025); ax.set_ylim(0, 11500); ax.set_yticks([0, 2500, 5000, 7500, 10000]); ax.yaxis.set_major_formatter(com)
rows = [(int(y), int(v), "Mining jobs") for y, v in S.mining.dropna().items()]
rows += [(int(y), int(v), "All other jobs (all jobs minus mining)") for y, v in S.other.dropna().items()]
out(fig, "02c-jobs-other", rows,
    title="As mining jobs fell, other jobs in McDowell did not grow",
    caption="Jobs located in McDowell County, counting the self-employed, yearly, 1969-2022. Lines break in 2001 and in withheld years.",
    source="U.S. Bureau of Economic Analysis, tables CAEMP25S (1969-2000) and CAEMP25N (2001-2022)",
    width="column", data_through="2022", cadence="yearly")

# ---------- 03 income sources (from 99dd) ----------
I = pd.read_csv(A / "income_sources_mcdowell.csv")
m = I[I.area == "McDowell County"].set_index("year"); us = I[I.area == "United States"].set_index("year")
fig, ax = d4.figure(1600, 1000)
# label placement (points): moved off the lines; 2025 values sit between the point and the series name
POS03 = {("wages_pct", 1981): dict(dx=10, dy=0, ha="left", va="center"), ("transfers_pct", 1969): dict(dy=-10), ("transfers_pct", 1989): dict(dx=6, dy=24),
         ("transfers_pct", 1981): dict(dx=8, dy=-6, ha="left", va="top"),
         ("wages_pct", 2025): dict(dx=10, dy=0, ha="left", va="center"), ("transfers_pct", 2025): dict(dx=10, dy=0, ha="left", va="center")}
for col, c, tc, nm in (("wages_pct", B, BT, "Wages and salaries\nfrom jobs in the county"), ("transfers_pct", O, OT, "Government\npayments to people")):
    s = m[col]; ax.plot(s.index, s.values, color=c)
    for y in (1969, 1981, 1989, 2025):
        kw = POS03.get((col, y), dict(dy=10 if col == "transfers_pct" or y != 1989 else -12))
        dot(ax, y, s[y], c); lab(ax, y, s[y], f"{s[y]:.0f}%", **kw)
    ax.annotate(nm, (2025, s[2025]), xytext=(52, 0), textcoords="offset points", va="center", color=tc, fontsize=d4.NOTE_PT,
                fontweight="semibold", annotation_clip=False, linespacing=1.1)
s = us.transfers_pct; ax.plot(s.index, s.values, color=d4.CONTEXT, lw=2, ls="--")
ax.annotate(f"U.S. government\npayments, {s[2025]:.0f}%", (2025, s[2025]), xytext=(52, 0), textcoords="offset points", va="center",
            color=d4.TEXT_MUTED, fontsize=d4.NOTE_PT, fontweight="semibold", annotation_clip=False, linespacing=1.1)
ax.set_ylim(0, 85); ax.set_xlim(1966, 2027); ax.set_yticks([0, 20, 40, 60, 80]); ax.yaxis.set_major_formatter(pct)
rows = [(int(y), round(v, 2), f"McDowell County: {nm}") for col, nm in (("wages_pct", "wages and salaries"), ("transfers_pct", "government payments to people"))
        for y, v in m[col].items()]
rows += [(int(y), round(v, 2), "United States: government payments to people") for y, v in us.transfers_pct.items()]
out(fig, "03-income", rows,
    alt_fix=(("titled \"In the 1980s, government payments passed wages in McDowell's income.\"",
              'titled "In the 1980s, government payments passed wages in McDowell."'),),
    title="In the 1980s, government payments passed wages in McDowell",
    caption="Share of all personal income in McDowell County, yearly, 1969-2025. U.S. government payments dashed.",
    source="U.S. Bureau of Economic Analysis, table CAINC4 (personal income by major component)",
    width="column", data_through="2025", cadence="yearly")

# ---------- 04 Medicaid, ages 19-64 (from 99dd) ----------
K = pd.read_csv(A / "care_mcdowell.csv")
order = ["Five tracts", "McDowell County", "West Virginia", "United States"]
v = K[K.measure == "medicaid_19_64_pct"].set_index("area").pct.reindex(order)
fig, ax = d4.figure(1600, 900)
cols = [B, B, d4.CONTEXT, d4.CONTEXT]; tcs = [BT, BT, d4.TEXT, d4.TEXT]
ax.barh(range(4), v.values, color=cols, height=0.6)
for i, x in enumerate(v.values):
    ax.annotate(f"{x:.0f}%", (x, i), xytext=(8, 0), textcoords="offset points", va="center", color=tcs[i],
                fontsize=d4.LABEL_PT, fontweight="bold" if i < 2 else "semibold")
ax.set_yticks(range(4)); ax.set_yticklabels(["The five tracts", "McDowell County", "West Virginia", "United States"],
                                            fontsize=d4.LABEL_PT, color=d4.TEXT)
ax.invert_yaxis(); ax.set_xlim(0, 70); ax.set_xticks([]); ax.grid(False)
ax.spines["left"].set_visible(False); ax.spines["bottom"].set_visible(False); ax.tick_params(length=0)
moe = K[(K.measure == "medicaid_19_64_pct") & (K.area == "Five tracts")].moe_pts.iloc[0]
out(fig, "04-medicaid", [("2020-2024", round(x, 1), a) for a, x in v.items()],
    title="About half of working-age adults here are on Medicaid",
    caption=f"Share of people ages 19 to 64 with Medicaid or other public coverage based on income, 2020-2024. "
            f"Five tracts: margin of error about {moe:.0f} points.",
    source="Census Bureau, American Community Survey 2020-2024, table C27007", width="column", data_through="2024")

# ---------- 05 vacancy over time (from 99di) ----------
V = pd.read_csv(A / "vacancy_time_mcdowell.csv")
SV = pd.read_csv(A / "vacancy_mcdowell.csv")
acs = {"2008-2012": (2010, float(SV.loc[SV.period == "2008-2012", "vacant_pct"].iloc[0])),
       "2020-2024": (2022, float(SV.loc[(SV.period == "2020-2024") & SV.source.str.startswith("ACS survey (B25002"), "vacant_pct"].iloc[0]))}
fig, ax = d4.figure(1600, 1050)
c = V[V.area == "McDowell County"].set_index("year").vacant_pct
ax.plot(c.loc[1970:].index, c.loc[1970:].values, color=B)
dot(ax, 1940, c[1940], B); lab(ax, 1940, c[1940], f"{c[1940]:.0f}%\n1940", color=BT)
for y in (1990, 2020): dot(ax, y, c[y], B); lab(ax, y, c[y], f"{c[y]:.0f}%", dy=10, color=BT)
for y in (1970, 1980): dot(ax, y, c[y], B); lab(ax, y, c[y], f"{c[y]:.0f}%", dy=-10, color=BT)
t = V[V.area == "Five tracts"].set_index("year").vacant_pct
ax.plot(t.index, t.values, color=O)
dot(ax, 1990, t[1990], O); lab(ax, 1990, t[1990], f"{t[1990]:.0f}%", dx=8, dy=-6, ha="left", color=OT)
dot(ax, 2020, t[2020], O); lab(ax, 2020, t[2020], f"{t[2020]:.0f}%", dy=-10, color=OT)
u = V[V.area == "United States"].set_index("year").vacant_pct
ax.plot(u.index, u.values, color=d4.CONTEXT, lw=2, ls="--")
dot(ax, 1970, u[1970], d4.CONTEXT); lab(ax, 1970, u[1970], f"{u[1970]:.0f}%", dy=10, color=d4.TEXT_MUTED)
dot(ax, 2020, u[2020], d4.CONTEXT); lab(ax, 2020, u[2020], f"{u[2020]:.0f}%", dy=-10, color=d4.TEXT_MUTED)
for k, (x, y) in acs.items():
    ax.plot([x], [y], "o", ms=10, mfc="none", mec=O, mew=2.2)
    lab(ax, x, y, f"{y:.0f}%\n{k} survey", dy=12, color=OT, size=d4.NOTE_PT - 1)
ax.annotate("McDowell County", (2024.5, c[2020] + 1.2), color=BT, fontsize=d4.LABEL_PT, fontweight="semibold", va="bottom", annotation_clip=False)
ax.annotate("Five tracts in\nthis story", (2024.5, t[2020] - 1.6), color=OT, fontsize=d4.LABEL_PT, fontweight="semibold", va="top",
            annotation_clip=False, linespacing=1.1)
ax.annotate("United States", (2024.5, u[2020]), color=d4.TEXT_MUTED, fontsize=d4.LABEL_PT, fontweight="semibold", va="center", annotation_clip=False)
ax.set_xlim(1935, 2024); ax.set_ylim(0, 40); ax.set_xticks(list(range(1940, 2021, 10))); ax.yaxis.set_major_formatter(pct)
ax.set_yticks([0, 10, 20, 30, 40])
ax.annotate("No NHGIS county\nhousing counts\nfor 1950 or 1960", (1955, 14), va="bottom", color=d4.TEXT_MUTED, fontsize=d4.NOTE_PT - 1, ha="center", linespacing=1.1)
rows = [(int(r.year), round(r.vacant_pct, 2), f"{r.area}, census count") for r in V.itertuples() if r.area != "West Virginia"]
rows += [(k, round(y, 2), "Five tracts, ACS survey (B25002)") for k, (x, y) in acs.items()]
out(fig, "05-vacancy", rows,
    alt_fix=(('titled "The share of empty homes in McDowell rose from 7% to 16% in the 1980s."',
              'titled "Empty homes in McDowell rose from 7% to 16% in the 1980s."'),),
    title="Empty homes in McDowell rose from 7% to 16% in the 1980s",
    caption="Share of all homes vacant, by census count (lines); open circles are the Census Bureau's survey. 1940 counts dwelling units.",
    source="Census counts via NHGIS (IPUMS): 1940 county tables; time series A43 (county, U.S.) and CM9 (tracts, fitted to 2010 "
           "tract lines); American Community Survey 2008-2012 and 2020-2024, table B25002",
    width="column", data_through="2024", cadence="every 10 years")

print("alt changes:", NOTES)
