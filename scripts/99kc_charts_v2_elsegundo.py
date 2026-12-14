"""El Segundo Barrio story charts redrawn in the new site design (2026-12-14), per ~/.claude/d4tp-process/CHARTS.md,
"Rebuilding an older chart in the new design".

Same data, numbers, date ranges, axis scales and chart types as the old charts from 99aa (00b-locator),
99w (01b-river-1955) and 99y (02-people-homes, 03b-crowding, 03c-poverty-birthplace, 04b-diabetes-age, 07-uninsured).
The data steps are the old scripts' own, reading the same saved files; nothing is fetched. Only the look changes:
white background, Inter, site colors, and no title, subtitle or source drawn in the picture. Each chart writes the
PNG, a CSV (date, value, series) and a .meta.json (title, caption, source, alt) to
posts/spotlight-el-segundo-barrio/images/v2/. The old pictures stay in images/ until Eric approves the swap.

Map colors: the six tracts are blue (series 1), the Rio Grande and today's border teal (series 3), roads gray.
"""
import os, sys
from pathlib import Path
import numpy as np, pandas as pd, geopandas as gpd, matplotlib.pyplot as plt
from shapely.geometry import box
from pyproj import Transformer
sys.path.insert(0, str(Path(__file__).parent)); sys.path.insert(0, os.path.expanduser("~/.claude/d4tp-process"))
from common import ROOT, RAW
import d4tp_chart_style as d4

d4.use()
A = ROOT / "analysis/spotlight"; POSTD = ROOT / "posts/spotlight-el-segundo-barrio"; OUT = POSTD / "images" / "v2"
OUT.mkdir(parents=True, exist_ok=True)
POST = (POSTD / "POST.md").read_text().replace("(images/v2/", "(images/")  # posts now point at v2
B, O, T = d4.SERIES[0], d4.SERIES[1], d4.SERIES[2]
BT, OT, TT = d4.SERIES_TEXT[0], d4.SERIES_TEXT[1], d4.SERIES_TEXT[2]
pct = plt.FuncFormatter(lambda v, _: f"{v:.0f}%")
NOTES = []  # alt-text changes, to tell Eric
ES, CO = "El Segundo Barrio", "El Paso County"
CRS = "EPSG:32613"; MI = 1609.344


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


T20 = pd.read_csv(A / "final_sets.csv", dtype={"tracts": str}).set_index("cand_id").loc["U028"].tracts.split(";")
tr = gpd.read_file(RAW / "tiger" / "cb_2020_us_tract_500k.shp").query("GEOID in @T20").to_crs(CRS); assert len(tr) == 6
st = gpd.read_file(f"zip://{RAW / 'tiger' / 'cb_2020_us_state_500k.zip'}").to_crs(CRS)

# ---------- 00b locator (data steps from 99aa) ----------
us = st[st.STUSPS.isin(["TX", "NM"])].union_all()
rd = gpd.read_file(f"zip://{RAW / 'tiger' / 'roads' / 'tl_2024_48141_roads.zip'}")
rd = rd[rd.MTFCC.isin(["S1100", "S1200"]) & rd.FULLNAME.fillna("").str.match(r"^(I-|US Hwy)")].to_crs(CRS)
hood = tr.union_all(); c = hood.centroid
frame = box(c.x - 9000, c.y - 6500, c.x + 9000, c.y + 6500)
border = us.boundary.intersection(frame.buffer(20000))
far = max(border.distance(hood.exterior.interpolate(i / 400, normalized=True)) for i in range(401))
print(f"farthest point of the tracts from the border: {far / MI:.2f} mi")
fig, ax = d4.figure(1600, 1180); ax.grid(False)
gpd.GeoSeries([frame.difference(us)], crs=CRS).plot(ax=ax, color=d4.DIVERGING[1], lw=0)
rd.clip(frame).plot(ax=ax, color=d4.CONTEXT, lw=1.3)
tr.plot(ax=ax, color=B, alpha=0.35, lw=0); tr.dissolve().boundary.plot(ax=ax, color=B, lw=2.4)
gpd.GeoSeries([border], crs=CRS).plot(ax=ax, color=T, lw=3)
fx0, fy0, fx1, fy1 = frame.bounds; ax.set_xlim(fx0, fx1); ax.set_ylim(fy0, fy1); ax.set_axis_off(); ax.set_aspect("equal")
lab = lambda x, y, s, **k: ax.annotate(s, (x, y), ha="center", va="center", color=k.pop("color", d4.TEXT),
                                       fontsize=k.pop("fs", d4.LABEL_PT), fontweight=k.pop("fw", "semibold"), **k)
lab(c.x - 500, c.y - 4200, "Ciudad Juárez, Mexico", fs=d4.LABEL_PT + 2, color=d4.TEXT_MUTED)
lab(c.x - 1500, c.y + 4600, "El Paso, Texas", fs=d4.LABEL_PT + 2, color=d4.TEXT_MUTED)
lab(c.x - 8350, c.y + 3500, "New\nMexico", fs=d4.NOTE_PT, color=d4.TEXT_MUTED, fw="normal")
ax.annotate("El Segundo Barrio\nand Chamizal", (c.x + 1500, c.y + 200), xytext=(c.x + 4800, c.y + 3600), ha="center", va="center",
            color=BT, fontsize=d4.LABEL_PT, fontweight="bold", arrowprops=dict(arrowstyle="-", color=d4.TEXT_MUTED, lw=1))
dx, dy = Transformer.from_crs("EPSG:4326", CRS, always_xy=True).transform(-106.4869, 31.7587)  # San Jacinto Plaza, downtown
ax.plot([dx], [dy], marker="o", ms=7, color=d4.TEXT, mec=d4.BG, mew=1.5)
ax.annotate("Downtown", (dx, dy), xytext=(-16, 30), textcoords="offset points", ha="right", color=d4.TEXT, fontsize=d4.NOTE_PT,
            fontweight="semibold", bbox=dict(boxstyle="round,pad=0.15", fc=d4.BG, ec="none", alpha=0.85))
lab(c.x + 3600, c.y - 3300, "Rio Grande and\nU.S.-Mexico border", color=TT, fs=d4.NOTE_PT)
ins = ax.inset_axes([0.01, 0.02, 0.22, 0.3]); tx = st[st.STUSPS == "TX"]
tx.plot(ax=ins, color=d4.BG, edgecolor=d4.TEXT_MUTED, lw=0.8)
ins.plot([c.x], [c.y], marker="o", ms=8, color=B, mec=d4.BG); ins.set_axis_off(); ins.set_aspect("equal")
ins.annotate("Texas", (0.58, 0.45), xycoords="axes fraction", color=d4.TEXT_MUTED, fontsize=d4.NOTE_PT, ha="center")
out(fig, "00b-locator", [("2020", 6, "census tracts in this story"), ("2020", round(far / MI, 1), "farthest point from the border, miles")],
    alt_fix=(("census tracts shaded pink", "census tracts shaded blue"),),
    title="The neighborhood sits on the border",
    caption=f"El Segundo Barrio and Chamizal (blue), just south of downtown El Paso. No part of the six tracts is more than "
            f"{far / MI:.1f} miles from the Rio Grande (teal), which is the border with Ciudad Juárez. Gray lines are interstates and U.S. highways.",
    source="Census Bureau 2020 tracts and state boundaries, TIGER/Line 2024 roads", width="column", data_through="2024")

# ---------- 01b river map, 1955 (data steps from 99w) ----------
import rasterio
from rasterio.warp import reproject, Resampling
from rasterio.transform import from_origin
txb = st[st.STUSPS == "TX"]
x0, y0, x1, y1 = tr.total_bounds; pad = 700
x0, y0, x1, y1 = 357960, y0 - 500, x1 + pad, y1 + 350  # west edge = the 1955 sheet's neatline
res = 2.5; W, Hh = int((x1 - x0) / res), int((y1 - y0) / res); dst_t = from_origin(x0, y1, res, res)
cols, rows_ = np.meshgrid(np.arange(W) + 0.5, np.arange(Hh) + 0.5)
_, lat = Transformer.from_crs(CRS, "EPSG:4326", always_xy=True).transform(x0 + cols * res, y1 - rows_ * res)
img = np.full((Hh, W, 3), 255, np.uint8)
for f, keep in (("TX_Ysleta_NW_117323_1955.tif", lat < 31.75), ("TX_El_Paso_1955_24000_geo.tif", lat >= 31.75)):
    with rasterio.open(RAW / "usgs" / f) as src:
        for b in range(3):
            band = np.zeros((Hh, W), np.uint8)
            reproject(src.read(b + 1), band, src_transform=src.transform, src_crs=src.crs, dst_transform=dst_t, dst_crs=CRS, resampling=Resampling.bilinear)
            img[..., b] = np.where(keep, band, img[..., b])
mh = 1600 * (y1 - y0) / (x1 - x0)
fig = plt.figure(figsize=(1600 / d4.DPI, (mh + 110) / d4.DPI), dpi=d4.DPI)
ax = fig.add_axes([0, 110 / (mh + 110), 1, mh / (mh + 110)])
ax.imshow(img, extent=(x0, x1, y0, y1), alpha=0.9)
tr.dissolve().boundary.plot(ax=ax, color=d4.BG, lw=5.5)
tr.dissolve().boundary.plot(ax=ax, color=B, lw=3)
txb.boundary.plot(ax=ax, color=d4.BG, lw=5, zorder=5)
txb.boundary.plot(ax=ax, color=T, lw=3, ls="--", zorder=6)
ax.set_xlim(x0, x1); ax.set_ylim(y0, y1); ax.set_axis_off()
yk = 50 / (mh + 110)
fig.text(0.03, yk, "Today's six tracts", color=BT, fontsize=d4.LABEL_PT, fontweight="semibold", va="center")
fig.text(0.42, yk, "Today's border (dashed)", color=TT, fontsize=d4.LABEL_PT, fontweight="semibold", va="center")
out(fig, "01b-river-1955", [("2020", 6, "census tracts in this story")],
    alt_fix=(("outlined in pink", "outlined in blue"), ("drawn as a dashed blue line", "drawn as a dashed teal line"),
             ("between the old river and the blue line", "between the old river and the teal line")),
    title="Where the Rio Grande ran before 1963",
    caption="A 1955 federal map. Blue outlines today's six tracts; dashed teal is today's border, in the river's new channel. "
            "U.S. land between the 1955 river and the teal line went to Mexico. Cordova Island, at center, was already Mexican; "
            "its northern part went to the U.S.",
    source="U.S. Geological Survey, El Paso, Tex., 1:24,000, 1955 (public domain); Census Bureau 2020 tracts and state boundary",
    width="wide", data_through="1955")

# ---------- shared data for 02 and 03b (from 99y) ----------
H = pd.read_csv(A / "housing_nativity_elsegundo.csv", dtype={"year": str}); R = pd.read_csv(A / "recent_elsegundo.csv", dtype={"period": str})
hist = pd.read_csv(A / "history_final.csv", dtype={"year": str}); hist = hist[(hist.cand_id == "U028") & (hist.measure == "population")].set_index("year").value
pop = {1960: float(pd.read_csv(A / "population_early_U028.csv").set_index("year").loc[1960, "pop"])} | {y: float(hist[str(y)]) for y in (1970, 1980, 1990, 2000, 2010, 2020)}
h = H[H.area == ES].set_index("year"); r = R[R.area == ES]
rv = lambda per, m: float(r[(r.period == per) & (r.measure == m)].num.iloc[0])
homes = {int(y): float(h.loc[y, "housing_units"]) for y in h.index} | {2010: rv("2010", "housing_units"), 2020: rv("2020", "housing_units")}
pph = {int(y): float(h.loc[y, "people_per_occupied_home"]) for y in h.index} | {y: rv(str(y), "household_pop") / rv(str(y), "occupied_units") for y in (2010, 2020)}

# ---------- 02 people, homes, people per home ----------
fig, axs = plt.subplots(3, 1, figsize=(1600 / d4.DPI, 2000 / d4.DPI), dpi=d4.DPI, sharex=True, layout="constrained")
fig.get_layout_engine().set(h_pad=0.2, w_pad=0.15, hspace=0.08)
rows = []
for a, data, slot, ttl, fmt, top, ser in ((axs[0], pop, 0, "People living in the six tracts", lambda v: f"{v:,.0f}", 62000, "People"),
                                          (axs[1], homes, 1, "Homes (housing units)", lambda v: f"{v:,.0f}", 16500, "Homes"),
                                          (axs[2], pph, 2, "People per occupied home", lambda v: f"{v:.1f}", 5.6, "People per occupied home")):
    xs, ys = list(data), list(data.values())
    for s0, s1 in ((1964, 1967), (1973, 1974)): a.axvspan(s0, s1 + 0.6, color=d4.BG_SUBTLE, lw=0, zorder=0)
    a.plot(xs, ys, color=d4.SERIES[slot], marker="o", ms=9, mec=d4.BG, mew=2)
    for x, v in zip(xs, ys):
        a.annotate(fmt(v), (x, v), xytext=(6, 12), textcoords="offset points", ha="left", color=d4.TEXT, fontsize=d4.NOTE_PT, fontweight="semibold")
    a.set_ylim(0, top); a.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _, f=fmt: f(v)))
    a.set_title(ttl, loc="left", color=d4.SERIES_TEXT[slot], fontsize=d4.LABEL_PT, fontweight="semibold", pad=10)
    rows += [(str(x), round(v, 2), ser) for x, v in zip(xs, ys)]
axs[0].yaxis.set_major_locator(plt.MultipleLocator(20000)); axs[1].yaxis.set_major_locator(plt.MultipleLocator(5000))
axs[2].yaxis.set_major_locator(plt.MultipleLocator(2))
axs[0].annotate("Chamizal\nclearance", (1965.8, 1500), ha="center", va="bottom", color=d4.TEXT_MUTED, fontsize=d4.NOTE_PT - 2)
axs[0].annotate("Tenement\ndrive", (1974.9, 1500), ha="left", va="bottom", color=d4.TEXT_MUTED, fontsize=d4.NOTE_PT - 2)
axs[2].set_xlim(1955, 2025); axs[2].set_xticks([1960, 1970, 1980, 1990, 2000, 2010, 2020])
ch_h = 100 * (1 - homes[2020] / homes[1960])
out(fig, "02-people-homes", rows,
    title=f"{ch_h:.0f}% fewer homes than in 1960, and fewer people in each",
    caption="People, homes and people per occupied home in the census tracts covering this area, every 10 years, 1960 to 2020. "
            "The 1960 counts may include homes on land that went to Mexico in 1967. Shaded: the Chamizal clearance (1964-1967) "
            "and the tenement drive (1973-1974).",
    source="NHGIS (IPUMS) decennial census tract counts, 1960-2000, fitted to today's tracts; Census Bureau 2010 and 2020 censuses",
    width="column", data_through="2020", cadence="every 10 years")

# ---------- 03b crowding ----------
cr = {}
for area in (ES, CO):
    hh = H[H.area == area].set_index("year"); rr = R[(R.area == area) & (R.measure == "crowded_pct")].set_index("period")
    cr[area] = {int(y): float(hh.loc[y, "crowded_pct"]) for y in hh.index} | {2010: float(rr.loc["2008-2012", "value"]), 2022: float(rr.loc["2020-2024", "value"])}
XL = {2010: "2008-2012", 2022: "2020-2024"}
fig, ax = d4.figure(1600, 1000); rows = []
for area, col, ls, tcol, name, dy in ((CO, d4.CONTEXT, "--", d4.TEXT_MUTED, "El Paso County", -2), (ES, B, "-", BT, "El Segundo Barrio\nand Chamizal", 6)):
    xs, ys = list(cr[area]), list(cr[area].values())
    ax.plot(xs, ys, color=col, ls=ls, marker="o", ms=8 if area == ES else 7, mec=d4.BG, mew=2)
    for x, v in zip(xs[:-1], ys[:-1]):  # the last value goes with the series name at the line's end
        ax.annotate(f"{v:.0f}%", (x, v), xytext=((8, 10) if x < 2022 else (-10, 8)) if area == ES else ((0, -22) if x < 2022 else (-10, -22)), textcoords="offset points", ha=("left" if area == ES else "center") if x < 2022 else "right",
                    color=BT if area == ES else d4.TEXT_MUTED, fontsize=d4.NOTE_PT, fontweight="semibold")
    ax.annotate(f"{name}, {ys[-1]:.0f}%", (2022, ys[-1]), xytext=(2024.0, ys[-1] + dy), textcoords="data", va="center", color=tcol,
                fontsize=d4.LABEL_PT, fontweight="semibold", annotation_clip=False)
    rows += [(XL.get(x, str(x)), round(v, 1), "El Segundo Barrio and Chamizal" if area == ES else area) for x, v in zip(xs, ys)]
ax.set_ylim(0, 65); ax.set_xlim(1955, 2024); ax.set_xticks([1960, 1970, 1980, 1990, 2000, 2010, 2022])
ax.set_xticklabels(["1960", "1970", "1980", "1990", "2000", "2010", "2020-24"]); ax.yaxis.set_major_formatter(pct)
ax.yaxis.set_major_locator(plt.MultipleLocator(20))
ax.spines["bottom"].set_color(d4.GRID)
out(fig, "03b-crowding", rows,
    title="Crowding fell, but is still higher here than in the county",
    caption="Share of occupied homes with more than one person per room. The 2010 point is from the 2008-2012 survey; "
            "2020-24 is the 2020-2024 survey.",
    source="NHGIS (IPUMS) decennial census tract counts, 1960-2000, fitted to today's tracts; ACS 2008-2012 and 2020-2024 five-year estimates",
    width="column", data_through="2024")

# ---------- 03c poverty by birthplace ----------
pvr = R[(R.period == "2020-2024") & R.measure.isin(["poverty_us_born_pct", "poverty_foreign_born_pct"])].set_index(["area", "measure"])
pv, pm = pvr.value, pvr.moe_pts
fig, ax = d4.figure(1600, 1000); rows = []
grp = [(ES, "El Segundo Barrio and Chamizal"), (CO, "El Paso County")]; w = 0.36
SER = (("poverty_us_born_pct", 0, "Born in the U.S."), ("poverty_foreign_born_pct", 1, "Born outside the U.S."))
for i, (area, labl) in enumerate(grp):
    for j, (m, slot, nm) in enumerate(SER):
        v = pv[(area, m)]; x = i + (j - 0.5) * w * 1.08
        ax.bar(x, v, width=w, color=d4.SERIES[slot])
        ax.annotate(f"{v:.0f}%", (x, v), xytext=(0, 8), textcoords="offset points", ha="center", color=d4.SERIES_TEXT[slot],
                    fontsize=d4.LABEL_PT, fontweight="semibold")
        rows.append(("2020-2024", round(v, 1), f"{labl}: {nm}"))
ax.set_xticks([0, 1]); ax.set_xticklabels([g[1] for g in grp], color=d4.TEXT, fontsize=d4.LABEL_PT); ax.set_ylim(0, 75)
ax.yaxis.set_major_formatter(pct); ax.spines["bottom"].set_color(d4.GRID)
ax.text(0.99, 0.97, "Born in the U.S.", transform=ax.transAxes, ha="right", va="top", color=BT, fontsize=d4.LABEL_PT, fontweight="semibold")
ax.text(0.99, 0.88, "Born outside the U.S.", transform=ax.transAxes, ha="right", va="top", color=OT, fontsize=d4.LABEL_PT, fontweight="semibold")
out(fig, "03c-poverty-birthplace", rows,
    title="U.S.-born people here are as likely as immigrants to be poor",
    caption=f"Share of people below the poverty line, by place of birth, 2020-2024. In the six tracts, the margins of error are about "
            f"{pm[(ES, 'poverty_us_born_pct')]:.0f} points (U.S.-born) and {pm[(ES, 'poverty_foreign_born_pct')]:.0f} points (born outside the U.S.).",
    source="Census Bureau, American Community Survey 2020-2024 five-year estimates, table B17025, summed across the six tracts",
    width="column", data_through="2024")

# ---------- 04b diabetes vs. age alone ----------
D = pd.read_csv(A / "diabetes_age_elsegundo.csv").set_index("area")
bars = [("CDC estimate,\nEl Segundo Barrio\nand Chamizal", D.loc[ES, "places_observed"], "here"),
        ("Expected here from\nage alone, at Texas\nrates for each age", D.loc[ES, "expected_at_texas_rates"], "expected"),
        ("CDC estimate,\nEl Paso County", D.loc[CO, "places_observed"], "county")]
plt.rcParams["hatch.color"] = B
fig, ax = d4.figure(1600, 1000); rows = []
for i, (labl, v, kind) in enumerate(bars):
    if kind == "here": ax.bar(i, v, width=0.55, color=B)
    elif kind == "expected": ax.bar(i, v, width=0.55, color=d4.BG, edgecolor=B, lw=2.5, hatch="//")
    else: ax.bar(i, v, width=0.55, color=d4.CONTEXT)
    ax.annotate(f"{v:.0f}%", (i, v), xytext=(0, 8), textcoords="offset points", ha="center", color=BT if kind != "county" else d4.TEXT,
                fontsize=d4.LABEL_PT + 2, fontweight="semibold")
    rows.append(("2023", round(float(v), 1), labl.replace("\n", " ")))
ax.set_xticks(range(3)); ax.set_xticklabels([b[0] for b in bars], color=d4.TEXT, fontsize=d4.TICK_PT); ax.set_ylim(0, 40)
ax.yaxis.set_major_formatter(pct); ax.yaxis.set_major_locator(plt.MultipleLocator(10)); ax.spines["bottom"].set_color(d4.GRID)
out(fig, "04b-diabetes-age", rows,
    title="Older age explains only a small part of the diabetes rate",
    caption=f"Share of adults ever told they have diabetes. {D.loc[ES, 'share_65plus']:.0f}% of adults here are 65 or older, compared with "
            f"{D.loc[CO, 'share_65plus']:.0f}% in the county. The middle bar applies Texas's 2023 rate for each age group to the neighborhood's adults.",
    source="CDC PLACES 2025 (2023 model estimates, weighted by adult population); CDC BRFSS 2023, Texas, by age group; "
           "Census Bureau, American Community Survey 2020-2024 (adults by age)",
    width="column", data_through="2024")

# ---------- 07 uninsured working-age adults ----------
I = pd.read_csv(A / "insurance_elsegundo.csv").set_index(["area", "measure"])
areas = [(ES, "El Segundo Barrio\nand Chamizal"), (CO, "El Paso County"), ("Texas", "Texas"), ("United States", "United States")]
fig, ax = d4.figure(1600, 1000); rows = []
for i, (a, labl) in enumerate(areas):
    v = I.loc[(a, "uninsured_19_64_pct"), "pct"]
    ax.bar(i, v, width=0.55, color=B if i == 0 else d4.CONTEXT)
    ax.annotate(f"{v:.0f}%", (i, v), xytext=(0, 8), textcoords="offset points", ha="center", color=BT if i == 0 else d4.TEXT,
                fontsize=d4.LABEL_PT + 2, fontweight="semibold")
    rows.append(("2020-2024", round(float(v), 1), labl.replace("\n", " ")))
ax.set_xticks(range(4)); ax.set_xticklabels([a[1] for a in areas], color=d4.TEXT, fontsize=d4.TICK_PT); ax.set_ylim(0, 70)
ax.yaxis.set_major_formatter(pct); ax.yaxis.set_major_locator(plt.MultipleLocator(20)); ax.spines["bottom"].set_color(d4.GRID)
m = I.loc[(ES, "uninsured_19_64_pct"), "moe_pts"]
out(fig, "07-uninsured", rows,
    title="Most working-age adults here have no health insurance",
    caption=f"Share of people ages 19 to 64 with no health insurance, 2020-2024. In the six tracts the margin of error is about {m:.0f} points.",
    source="Census Bureau, American Community Survey 2020-2024 five-year estimates, table B27010, summed across the six tracts",
    width="column", data_through="2024")

print("homes", homes); print("people per home", {k: round(v, 2) for k, v in pph.items()}); print("crowding", cr); print(pv)
for n in NOTES: print("alt fix:", n)
