"""North and East Flint (U013) charts redrawn in the new site design (2026-12-14), per ~/.claude/d4tp-process/CHARTS.md,
"Rebuilding an older chart in the new design". Usage: python3 scripts/99kd_charts_v2_northflint.py

Same data, numbers, date ranges, axis scales and chart types as the old charts:
  00b-locator.png        scripts/99ad_locator_map_northflint.py (same raw TIGER files and geocoded points)
  02-loss-by-decade.png  scripts/99ae_charts_northflint.py (analysis/spotlight/people_homes_northflint.csv)
  02b-homes.png          scripts/99ae
  02c-race.png           scripts/99ae
  03-low-income.png      scripts/99al_lowincome_chart_northflint.py (analysis/spotlight/below200.csv)
  04-food.png            scripts/99ah_food_northflint.py (analysis/spotlight/food_northflint.csv, which 99ah wrote)
  07-medicaid.png        scripts/99ae (analysis/spotlight/insurance_northflint.csv)
  07b-expansion.png      scripts/99aj_insurance_five_cities.py (analysis/spotlight/insurance_five_cities.csv)
Only the look changes: white background, Inter, site colors, and no title, subtitle or source drawn in the picture.
Each chart writes the PNG, a CSV (date, value, series) and a .meta.json (title, caption, source, alt) to
posts/spotlight-north-flint/images/v2/. The old pictures stay in images/ until Eric approves the swap.
"""
import os, sys
from pathlib import Path
import numpy as np, pandas as pd, geopandas as gpd, matplotlib.pyplot as plt
from shapely.geometry import box
from pyproj import Transformer
sys.path.insert(0, str(Path(__file__).parent)); sys.path.insert(0, os.path.expanduser("~/.claude/d4tp-process"))
from common import ROOT, RAW
import d4tp_chart_style as d4

A = ROOT / "analysis/spotlight"; POSTD = ROOT / "posts/spotlight-north-flint"; OUT = POSTD / "images" / "v2"; OUT.mkdir(parents=True, exist_ok=True)
POST = (POSTD / "POST.md").read_text().replace("(images/v2/", "(images/")  # posts now point at v2
d4.use()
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
        if b in alt: continue  # already fixed in POST.md
        assert a in alt, (stem, a); alt = alt.replace(a, b); NOTES.append((stem, a, b))
    d4.write_meta(OUT / stem, alt=alt, **meta)
    print("wrote", stem)


def legend_words(ax, items, x=0.02, y=0.98, dy=0.075, ha="left"):
    """Legend as colored words, one per line."""
    for i, (lab, col) in enumerate(items):
        ax.annotate(lab, (x, y - i * dy), xycoords="axes fraction", ha=ha, va="top", color=col,
                    fontsize=d4.LABEL_PT, fontweight="semibold")


TR = pd.read_csv(A / "final_sets.csv", dtype={"tracts": str}).set_index("cand_id").loc["U013"].tracts.split(";")
NF, RF, GC = "North and East Flint", "Rest of Flint", "Genesee County"

# ---------- 00b locator (data steps of 99ad) ----------
CRS = "EPSG:32617"
tr = gpd.read_file(RAW / "tiger" / "cb_2020_us_tract_500k.shp").query("GEOID in @TR").to_crs(CRS); assert len(tr) == 8
city = gpd.read_file(f"zip://{RAW / 'tiger' / 'place' / 'cb_2020_26_place_500k.zip'}").query("NAME == 'Flint'").to_crs(CRS)
st = gpd.read_file(f"zip://{RAW / 'tiger' / 'cb_2020_us_state_500k.zip'}").to_crs(CRS)
rd = gpd.read_file(RAW / "tiger" / "roads" / "tl_2024_26049_roads.shp")
rd = rd[rd.MTFCC.isin(["S1100", "S1200"]) & rd.FULLNAME.fillna("").str.match(r"^(I-|US Hwy)")].to_crs(CRS)
wa = gpd.read_file(f"zip://{RAW / 'tiger' / 'water' / 'tl_2023_26049_areawater.zip'}").to_crs(CRS)
river = wa[wa.FULLNAME.fillna("").str.contains("Flint Riv")]
hood = tr.union_all(); c = hood.centroid
frame = box(c.x - 7500, c.y - 6200, c.x + 7500, c.y + 5200)
tf = Transformer.from_crs("EPSG:4326", CRS, always_xy=True)
hall = tf.transform(-83.685913675249, 43.010728093818); buick = tf.transform(-83.685899176594, 43.035440246763)
fx0, fy0, fx1, fy1 = frame.bounds
fig = plt.figure(figsize=(1600 / d4.DPI, 1300 / d4.DPI), dpi=d4.DPI)
ax = fig.add_axes([0.0, 0.03, 1.0, 0.94])
city.clip(frame).plot(ax=ax, color=d4.BG_SUBTLE, lw=0)
city.boundary.clip(frame).plot(ax=ax, color=d4.TEXT_MUTED, lw=1, linestyle="--")
river.clip(frame).plot(ax=ax, color=T, lw=0)
rd.clip(frame).plot(ax=ax, color=d4.CONTEXT, lw=1.6)
tr.plot(ax=ax, color=B, alpha=0.35, lw=0); tr.dissolve().boundary.plot(ax=ax, color=B, lw=2)
ax.set_xlim(fx0, fx1); ax.set_ylim(fy0, fy1); ax.set_aspect("equal"); ax.set_axis_off(); ax.grid(False)
ax.plot(*hall, marker="o", ms=8, color=d4.TEXT, mec=d4.BG, mew=1.2)
ax.annotate("City Hall", hall, xytext=(-12, -18), ha="right", textcoords="offset points", color=d4.TEXT, fontsize=d4.NOTE_PT, fontweight="semibold")
ax.plot(*buick, marker="s", ms=9, color=d4.TEXT, mec=d4.BG, mew=1.2)
ax.annotate("Former Buick City\nsite address", buick, xytext=(buick[0] - 3300, buick[1] + 3000), textcoords="data", ha="center", color=d4.TEXT,
            fontsize=d4.NOTE_PT, fontweight="semibold", arrowprops=dict(arrowstyle="-", color=d4.TEXT_MUTED, lw=1))
ax.annotate("North and East Flint", (c.x, c.y), xytext=(c.x + 1600, c.y + 4700), ha="center", color=BT, fontsize=d4.LABEL_PT, fontweight="bold",
            arrowprops=dict(arrowstyle="-", color=d4.TEXT_MUTED, lw=1))
ax.annotate("Flint River", (c.x - 6200, c.y - 2100), xytext=(30, 40), textcoords="offset points", color=TT, fontsize=d4.NOTE_PT, fontweight="semibold")
ax.annotate("I-475", (c.x - 900, c.y + 3700), color=d4.TEXT_MUTED, fontsize=d4.NOTE_PT, fontweight="bold")
ax.annotate("City of Flint\n(dashed line)", (c.x + 300, fy0 + 3100), color=d4.TEXT_MUTED, fontsize=d4.NOTE_PT - 1)
ins = fig.add_axes([0.80, 0.70, 0.18, 0.25]); mi = st[st.STUSPS == "MI"]
mi.plot(ax=ins, color=d4.BG_SUBTLE, edgecolor=d4.TEXT_MUTED, lw=0.8)
ins.plot([c.x], [c.y], marker="o", ms=7, color=B, mec=d4.BG); ins.set_axis_off(); ins.grid(False)
ins.annotate("Michigan", (0.55, -0.16), xycoords="axes fraction", color=d4.TEXT_MUTED, fontsize=d4.NOTE_PT - 1, ha="center")
out(fig, "00b-locator", [("2020", 8, "census tracts in this story")],
    alt_fix=(("census tracts shaded pink", "census tracts shaded blue"),),
    title="North and East Flint, around the old Buick plants",
    caption="The eight census tracts in this story (blue). Gray lines are interstates and U.S. highways; the dashed line is the city of Flint. "
            "The square marks an address RACER Trust lists for the former Buick City site.",
    source="Census Bureau 2020 tracts and places, TIGER/Line roads and water; Census Bureau geocoder",
    width="column", data_through="2024")

# ---------- 02 change in people per decade (99ae) ----------
P = pd.read_csv(A / "people_homes_northflint.csv", dtype={"year": str}).set_index(["area", "measure", "year"]).value
YEARS = ["1990", "2000", "2010", "2020"]; xs = [int(y) for y in YEARS]
dec = ["1990-2000", "2000-2010", "2010-2020"]
fig, ax = d4.figure(); w = 0.26; rows = []
GROUPS = ((NF, B, BT), (RF, O, OT), (GC, d4.CONTEXT, d4.TEXT_MUTED))
for j, (a, col, tc) in enumerate(GROUPS):
    for i, d in enumerate(dec):
        v = P[(a, "people_change_pct", d)]; x = i + (j - 1) * w * 1.08
        ax.bar(x, v, width=w, color=col)
        ax.annotate(f"{v:.0f}%", (x, v), xytext=(0, -6 if v < 0 else 5), textcoords="offset points", ha="center",
                    va="top" if v < 0 else "bottom", color=d4.TEXT, fontsize=d4.NOTE_PT, fontweight="semibold")
        rows.append((d, round(v, 2), a))
d4.zero_line(ax)
ax.set_xticks(range(3)); ax.set_xticklabels(["1990 to 2000", "2000 to 2010", "2010 to 2020"], color=d4.TEXT); ax.set_ylim(-35, 5)
ax.set_yticks(range(-35, 6, 5)); ax.yaxis.set_major_formatter(pct)
legend_words(ax, [(a, tc) for a, _, tc in GROUPS], x=0.02, y=0.27, dy=0.075)
out(fig, "02-loss-by-decade", rows,
    title="The loss of people sped up in each decade",
    caption="Percent change in the number of people living in each area over each decade, census counts.",
    source="NHGIS (IPUMS) census counts, 1990-2020, on 2010 tract lines; city of Flint from Census Bureau 2020 place boundaries",
    width="column", data_through="2020", cadence="every 10 years")

# ---------- 02b homes and vacant homes (99ae) ----------
fig, axs = plt.subplots(2, 1, figsize=(1600 / d4.DPI, 1200 / d4.DPI), dpi=d4.DPI, sharex=True, layout="constrained")
fig.get_layout_engine().set(h_pad=0.2, w_pad=0.15, hspace=0.12); rows = []
for a_, m, col, ttl, top, step, lab in ((axs[0], "homes", B, "All homes (housing units)", 12500, 2000, "All homes"),
                                        (axs[1], "vacant_homes", O, "Vacant homes", 2600, 500, "Vacant homes")):
    ys = [P[(NF, m, y)] for y in YEARS]
    a_.plot(xs, ys, color=col, marker="o", ms=8, mec=d4.BG, mew=2)
    for x, v in zip(xs, ys):
        a_.annotate(f"{v:,.0f}", (x, v), xytext=(0, 10), textcoords="offset points", ha="center", color=d4.TEXT, fontsize=d4.NOTE_PT, fontweight="semibold")
    a_.set_ylim(0, top); a_.set_yticks(range(0, top, step)); a_.yaxis.set_major_formatter(com)
    a_.set_title(ttl, loc="left", fontsize=d4.LABEL_PT, fontweight="semibold", color=d4.TEXT)
    rows += [(y, int(v), f"{NF}: {lab.lower()}") for y, v in zip(YEARS, ys)]
axs[1].set_xlim(1985, 2025); axs[1].set_xticks(xs)
ch = 100 * (1 - P[(NF, "homes", "2020")] / P[(NF, "homes", "1990")])
out(fig, "02b-homes", rows,
    title=f"{ch:.0f}% fewer homes than in 1990, and fewer standing empty",
    caption="Housing units in the eight tracts in each census, and how many were vacant, on 2010 tract lines.",
    source="NHGIS (IPUMS) census counts, 1990-2020, standardized to 2010 tracts",
    width="column", data_through="2020", cadence="every 10 years")

# ---------- 02c Black and white residents (99ae) ----------
fig, ax = d4.figure(); rows = []
OFFS = {"white": {1990: 10, 2000: -20, 2010: 10, 2020: -20}, "black": {1990: 10, 2000: 10, 2010: -20, 2020: 10}}
for m, slot, lab in (("white", 0, "White"), ("black", 1, "Black")):
    ys = [P[(NF, m, y)] for y in YEARS]
    ax.plot(xs, ys, color=d4.SERIES[slot], marker="o", ms=8, mec=d4.BG, mew=2)
    for x, v in zip(xs, ys):
        off = OFFS[m][x]
        ax.annotate(f"{v:,.0f}", (x, v), xytext=(0, off), textcoords="offset points", ha="center", va="bottom" if off > 0 else "top",
                    color=d4.TEXT, fontsize=d4.NOTE_PT, fontweight="semibold")
    ax.annotate(lab, (xs[-1], ys[-1]), xytext=(34, -12 if m == "white" else 6), textcoords="offset points", va="center",
                color=d4.SERIES_TEXT[slot], fontsize=d4.LABEL_PT, fontweight="semibold", annotation_clip=False)
    rows += [(y, int(v), f"{lab} residents") for y, v in zip(YEARS, ys)]
ax.set_xlim(1985, 2025); ax.set_xticks(xs); ax.set_ylim(0, 17000); ax.yaxis.set_major_formatter(com)
out(fig, "02c-race", rows,
    title="White residents declined first, Black residents in the 2010s",
    caption="People in the eight tracts by race, census counts. White and Black alone; other groups are not shown.",
    source="NHGIS (IPUMS) census counts, 1990-2020, standardized to 2010 tracts",
    width="column", data_through="2020", cadence="every 10 years")

# ---------- 03 low income (99al) ----------
LX = {"1990": 1990, "2000": 2000, "2008-2012": 2010, "2020-2024": 2022}
B200 = pd.read_csv(A / "below200.csv", dtype={"area": str})
fig, ax = d4.figure(); rows = []
for a, col, tc, ls, lab, mk in (("U013", B, BT, "-", NF, "o"), ("US", d4.CONTEXT, d4.TEXT_MUTED, "--", "United States", None)):
    d = B200[B200.area == a].assign(x=lambda d: d.year.map(LX)).sort_values("x")
    ax.plot(d.x, d.value, color=col, ls=ls, lw=d4.LINE_PT if a == "U013" else 2.2, marker=mk, ms=8, mec=d4.BG, mew=2)
    for x, v in zip(d.x, d.value):
        ax.annotate(f"{v:.0f}%", (x, v), xytext=(0, 10), textcoords="offset points", ha="center", color=tc, fontsize=d4.NOTE_PT, fontweight="semibold")
    ax.annotate(lab, (2022, d.value.iloc[-1]), xytext=(2024.5, d.value.iloc[-1]), textcoords="data", va="center", color=tc,
                fontsize=d4.LABEL_PT, fontweight="semibold", annotation_clip=False)
    rows += [(r.year, round(r.value, 1), f"{lab}: below 200% of the poverty line") for r in d.itertuples()]
ax.set_xlim(1986, 2024); ax.set_ylim(0, 100); ax.set_xticks([1990, 2000, 2010, 2022]); ax.set_xticklabels(["1990", "2000", "2008-12", "2020-24"])
ax.yaxis.set_major_formatter(pct)
out(fig, "03-low-income", rows,
    title="Nearly 3 in 4 people here live below 200% of the poverty line",
    caption="Share of people below 200% of the federal poverty line. Income for 2010 is from the 2008-2012 survey.",
    source="NHGIS (IPUMS) decennial census, 1990-2000; ACS 2008-2012 and 2020-2024 five-year estimates",
    width="column", data_through="2024")

# ---------- grouped bars for 04 and 07 ----------
AREAS4 = [(NF, "North and\nEast Flint"), (GC, "Genesee\nCounty"), ("Michigan", "Michigan"), ("United States", "United\nStates")]


def grouped(V, measures, w, ylim, legend_xy, size=(1600, 1000), label_pt=d4.NOTE_PT):
    fig, ax = d4.figure(*size); n = len(measures)
    for j, (m, slot, lab) in enumerate(measures):
        for i, (a, _) in enumerate(AREAS4):
            v = V[(a, m)]; x = i + (j - (n - 1) / 2) * w * 1.08
            ax.bar(x, v, width=w, color=d4.SERIES[slot])
            ax.annotate(f"{v:.0f}%", (x, v), xytext=(0, 5), textcoords="offset points", ha="center", color=d4.TEXT, fontsize=label_pt, fontweight="semibold")
    ax.set_xticks(range(4)); ax.set_xticklabels([a[1] for a in AREAS4], color=d4.TEXT); ax.set_ylim(0, ylim)
    ax.yaxis.set_major_formatter(pct)
    legend_words(ax, [(lab, d4.SERIES_TEXT[slot]) for _, slot, lab in measures], x=legend_xy[0], y=legend_xy[1], ha="right")
    return fig, ax


# 04 food (99ah's saved output)
FD = pd.read_csv(A / "food_northflint.csv").set_index(["area", "measure"]).value
M4 = [("FOODINSECU", 0, "Food insecure"), ("FOODSTAMP", 1, "Got food stamps"), ("LACKTRPT", 2, "Lacked reliable transportation")]
fig, ax = grouped(FD, M4, 0.26, 65, (0.99, 0.99), label_pt=d4.NOTE_PT - 1)
ax.set_yticks(range(0, 61, 10))
out(fig, "04-food", [("2023", round(FD[(a, m)], 2), f"{a}: {lab}") for m, _, lab in M4 for a, _ in AREAS4],
    title="Nearly half the adults here were food insecure",
    caption="Share of adults in the past 12 months, CDC model estimates weighted by each tract's adult population.",
    source="CDC PLACES 2025 release (2023 survey data), census tract estimates",
    width="column", data_through="2023")

# 07 Medicaid and uninsured, ages 19 to 64 (99ae)
I = pd.read_csv(A / "insurance_northflint.csv").set_index(["area", "measure"])
M7 = [("medicaid_19_64_pct", 0, "Medicaid"), ("uninsured_19_64_pct", 1, "No health insurance")]
fig, ax = grouped(I.pct, M7, 0.36, 80, (0.99, 0.99))
m1, m2 = I.loc[(NF, "medicaid_19_64_pct"), "moe_pts"], I.loc[(NF, "uninsured_19_64_pct"), "moe_pts"]
out(fig, "07-medicaid", [("2020-2024", round(I.loc[(a, m), "pct"], 2), f"{a}: {lab}") for m, _, lab in M7 for a, _ in AREAS4],
    title="Two in three working-age adults here have Medicaid",
    caption=f"Share of people ages 19 to 64, 2020-2024. Margins of error in the eight tracts: about {m1:.0f} points (Medicaid), {m2:.0f} (uninsured).",
    source="Census Bureau, American Community Survey 2020-2024 five-year estimates, tables C27007 and B27010",
    width="column", data_through="2024")

# ---------- 07b expansion (99aj's saved output) ----------
HOODS = [("West Dayton", "West\nDayton,\nOhio"), ("West Baltimore", "West\nBaltimore,\nMaryland"), (NF, "North and\nEast Flint,\nMichigan"),
         ("North Birmingham", "North\nBirmingham,\nAlabama"), ("El Segundo Barrio", "El Segundo\nBarrio,\nTexas")]
X5 = pd.read_csv(A / "insurance_five_cities.csv"); V5 = X5[X5.kind == "neighborhood"].set_index(["area", "measure"]).pct
fig, ax = d4.figure(1600, 1100); w = 0.36; xs5 = [0, 1, 2, 3.5, 4.5]; rows = []
for j, (m, slot, lab) in enumerate(M7):
    for x, (name, _) in zip(xs5, HOODS):
        v = V5[(name, m)]; xx = x + (j - 0.5) * w * 1.08
        ax.bar(xx, v, width=w, color=d4.SERIES[slot])
        ax.annotate(f"{v:.0f}%", (xx, v), xytext=(0, 5), textcoords="offset points", ha="center", color=d4.TEXT, fontsize=d4.NOTE_PT, fontweight="semibold")
        rows.append(("2020-2024", round(v, 2), f"{name}: {lab}"))
ax.set_xticks(xs5); ax.set_xticklabels([h[1] for h in HOODS], color=d4.TEXT, fontsize=d4.NOTE_PT); ax.set_ylim(0, 82)
ax.set_yticks(range(0, 81, 20)); ax.yaxis.set_major_formatter(pct)
ax.axvline(2.75, color=d4.TEXT_MUTED, lw=1, ls="--")
ax.annotate("States that expanded Medicaid", (1, 80), ha="center", va="top", color=d4.TEXT_MUTED, fontsize=d4.NOTE_PT, fontweight="semibold")
ax.annotate("States that did not", (4, 80), ha="center", va="top", color=d4.TEXT_MUTED, fontsize=d4.NOTE_PT, fontweight="semibold")
legend_words(ax, [(lab, d4.SERIES_TEXT[slot]) for _, slot, lab in M7], x=0.01, y=0.88)
out(fig, "07b-expansion", rows,
    title="In expansion states, a smaller share of adults was uninsured",
    caption="Share of people ages 19 to 64 with Medicaid or no health insurance, 2020-2024. Margins of error about 2 to 8 points.",
    source="Census Bureau, American Community Survey 2020-2024, tables C27007 and B27010; expansion status from KFF",
    width="wide", data_through="2024")

print("alt changes:", NOTES)
