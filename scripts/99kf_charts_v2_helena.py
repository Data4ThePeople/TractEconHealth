"""Helena-West Helena and Elaine (R030) charts redrawn in the new site design (2026-12-14), per
~/.claude/d4tp-process/CHARTS.md, "Rebuilding an older chart in the new design". Usage: python3 scripts/99kf_charts_v2_helena.py

Charts 00b, 05-10 (00-04 come from scripts/99ka_charts_v2_cities.py R030). Same data, numbers, date ranges, axis
scales and chart types as the old charts (99gb locator, 99ge jobs, 99gi farm owners, 99gj income and Medicaid,
99gm schools and police). Only the look changes: white background, Inter, site colors, and no title, subtitle or
source drawn in the picture. Data come from the CSVs those scripts saved (analysis/spotlight/*_helena.csv) and, for
the map, the same saved TIGER files; nothing is fetched. Each chart writes the PNG, a CSV (date, value, series) and a
.meta.json (title, caption, source, alt) to posts/spotlight-helena-elaine/images/v2/. The old pictures stay in images/
until Eric approves the swap.
"""
import os, sys
from pathlib import Path
import pandas as pd, geopandas as gpd, matplotlib.pyplot as plt
from shapely.geometry import box, LineString
sys.path.insert(0, str(Path(__file__).parent)); sys.path.insert(0, os.path.expanduser("~/.claude/d4tp-process"))
from common import ROOT, RAW
import d4tp_chart_style as d4

A = ROOT / "analysis/spotlight"; POSTD = ROOT / "posts/spotlight-helena-elaine"; OUT = POSTD / "images" / "v2"
OUT.mkdir(parents=True, exist_ok=True)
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
    if f"images/{stem}.png)" not in POST:
        plt.close(fig); print("skipped", stem, "(not in POST.md)"); return
    d4.save(fig, OUT / f"{stem}.png"); plt.close(fig)
    pd.DataFrame(rows, columns=["date", "value", "series"]).to_csv(OUT / f"{stem}.csv", index=False)
    alt = alt_of(f"{stem}.png")
    for a, b in alt_fix:
        if a not in alt: continue  # already fixed in POST.md
        alt = alt.replace(a, b); NOTES.append((stem, a, b))
    d4.write_meta(OUT / stem, alt=alt, **meta)
    print("wrote", stem)


# ---------- 00b locator (data steps of 99gb, saved files only) ----------
CRS = "EPSG:32615"
T20 = pd.read_csv(A / "final_sets.csv", dtype={"tracts": str}).set_index("cand_id").loc["R030"].tracts.split(";")
alltr = gpd.read_file(RAW / "tiger" / "cb_2020_us_tract_500k.shp")
cty = alltr[alltr.GEOID.str.startswith("05107")].to_crs(CRS); county = cty.dissolve()
tr = cty[cty.GEOID.isin(T20)]
pl = gpd.read_file(f"zip://{RAW / 'tiger' / 'place' / 'cb_2020_05_place_500k.zip'}").to_crs(CRS)
hwh = pl[pl.NAME == "Helena-West Helena"]; ela = pl[pl.NAME == "Elaine"]
clk = gpd.read_file(f"zip://{RAW / 'tiger' / 'place' / 'cb_2020_28_place_500k.zip'}").query("NAME == 'Clarksdale'").to_crs(CRS)
st = gpd.read_file(f"zip://{RAW / 'tiger' / 'cb_2020_us_state_500k.zip'}").to_crs(CRS)
rd = gpd.read_file(RAW / "tiger" / "roads" / "tl_2024_05107_roads.shp")
rd = rd[rd.FULLNAME.fillna("").str.match(r"^US Hwy 49")].to_crs(CRS)
wa = gpd.read_file(f"zip://{RAW / 'tiger' / 'water' / 'tl_2023_05107_areawater.zip'}").to_crs(CRS)
river = wa[wa.FULLNAME.fillna("").str.contains("Mississippi Riv")]
assert len(tr) == 4 and len(hwh) == 1 and len(ela) == 1
h, c, e = hwh.union_all().centroid, clk.union_all().centroid, ela.union_all().centroid
mi_clk = h.distance(c) / 1609.344
x0, y0, x1, y1 = county.total_bounds; pad = 3000; W = x1 - x0
frame = box(x0 - pad - 0.42 * W, y0 - pad, x1 + pad + 0.30 * W, y1 + pad)  # room for the inset (left) and the Clarksdale note (right)
fig, ax = d4.figure(1600, 1250); ax.grid(False)
county.plot(ax=ax, color=d4.BG_SUBTLE, lw=0); county.boundary.plot(ax=ax, color=d4.CONTEXT, lw=1.2)
tr.plot(ax=ax, color=B, alpha=0.35, lw=0)
river.clip(frame).plot(ax=ax, color=T, lw=0)
for g in (hwh, ela): g.boundary.plot(ax=ax, color=d4.TEXT_MUTED, lw=1, linestyle="--")
rd.clip(frame).plot(ax=ax, color=d4.TEXT, lw=1.6)
tr.dissolve().boundary.plot(ax=ax, color=B, lw=2)
ax.set_xlim(frame.bounds[0], frame.bounds[2]); ax.set_ylim(frame.bounds[1], frame.bounds[3]); ax.set_axis_off(); ax.set_aspect("equal")
ax.annotate("Helena-West Helena\n(dashed line)", (h.x, h.y), xytext=(h.x - 30000, h.y + 16000), ha="center", color=d4.TEXT,
            fontsize=d4.LABEL_PT, fontweight="semibold", arrowprops=dict(arrowstyle="-", color=d4.TEXT_MUTED, lw=1))
ax.annotate("Elaine", (e.x, e.y), xytext=(e.x - 24000, e.y + 6000), ha="center", color=d4.TEXT, fontsize=d4.LABEL_PT,
            fontweight="semibold", arrowprops=dict(arrowstyle="-", color=d4.TEXT_MUTED, lw=1))
p = rd.union_all().intersection(LineString([(x0 + 22000, y0), (x0 + 22000, y1)])).representative_point()
ax.annotate("U.S. 49", (p.x, p.y), xytext=(0, 10), textcoords="offset points", color=d4.TEXT, fontsize=d4.NOTE_PT, fontweight="semibold")
ax.annotate("Mississippi\nRiver", (h.x + 3500, h.y + 13000), ha="left", color=TT, fontsize=d4.NOTE_PT, fontweight="semibold")
ax.annotate(f"Clarksdale, Miss., is about\n{round(mi_clk)} miles east,\nin a straight line", (x1 + 0.30 * W, h.y - 45000),
            ha="right", va="top", color=d4.TEXT_MUTED, fontsize=d4.NOTE_PT)
ax.annotate("Phillips County", (x0 + 2500, y1 - 15500), va="top", color=d4.TEXT_MUTED, fontsize=d4.NOTE_PT)
ins = ax.inset_axes([0.0, 0.62, 0.20, 0.30]); ar = st[st.STUSPS == "AR"]
ar.plot(ax=ins, color=d4.BG_SUBTLE, edgecolor=d4.TEXT_MUTED, lw=0.8)
ins.plot([h.x], [h.y], marker="o", ms=8, color=B, mec=d4.BG); ins.set_axis_off(); ins.set_aspect("equal")
ins.annotate("Arkansas", (0.5, -0.12), xycoords="axes fraction", color=d4.TEXT_MUTED, fontsize=d4.NOTE_PT, ha="center")
out(fig, "00b-locator", [("2020", 4, "census tracts in this story")],
    alt_fix=(("Four census tracts shaded pink", "Four census tracts shaded blue"),),
    title="Helena-West Helena and Elaine, on the Mississippi River",
    caption="The four census tracts in this story (blue) inside Phillips County, Arkansas: three take in much of Helena-West "
            "Helena and one is around Elaine. Dashed lines are the town limits. The solid line is U.S. 49, which crosses the river to Mississippi.",
    source="Census Bureau 2020 tracts and places, TIGER/Line roads and water", width="column", data_through="2020")

# ---------- 05 jobs (99ge) ----------
J = pd.read_csv(A / "jobs_helena.csv").set_index("year")
fig, ax = d4.figure(); rows = []
for col, slot, lab in (("farm", 0, "Farm"), ("manufacturing", 1, "Manufacturing"), ("government", 2, "Government")):
    for sysn in ("SIC", "NAICS"):
        q = J[J.system == sysn][col]; ax.plot(q.index, q.values, color=d4.SERIES[slot])
    ax.annotate(f"{lab} {int(J[col].iloc[-1]):,}", (2022, J[col].iloc[-1]), xytext=(8, 0), textcoords="offset points", va="center",
                color=d4.SERIES_TEXT[slot], fontsize=d4.LABEL_PT, fontweight="semibold", annotation_clip=False)
    rows += [(int(y), int(v), f"{lab} jobs ({J.system[y]} codes)") for y, v in J[col].items()]
rows += [(int(y), int(v), "All jobs") for y, v in J.total.items()]
ax.set_ylim(0, 3200); ax.yaxis.set_major_formatter(com); ax.set_xlim(1969, 2022); ax.set_yticks(range(0, 3001, 1000))
ax.axvline(2000.5, color=d4.CONTEXT, lw=1.2, ls=":")
ax.annotate("industry codes change", (2000.5, 3150), xytext=(6, 0), textcoords="offset points", color=d4.TEXT_MUTED, fontsize=d4.NOTE_PT, va="top")
out(fig, "05-jobs", rows, title="Farm and factory jobs in Phillips County, 1969-2022",
    caption=f"Jobs located in the county, yearly. Total jobs fell from {int(J.total.loc[1969]):,} in 1969 to {int(J.total.loc[2022]):,} in 2022.",
    source="U.S. Bureau of Economic Analysis, CAEMP25S (SIC, 1969-2000) and CAEMP25N (NAICS, 2001-2022)",
    width="column", data_through="2022", cadence="yearly")

# ---------- 06 farm owners (99gi) ----------
F = pd.read_csv(A / "farms_tenure_helena.csv").dropna(subset=["nonwhite_owner_pct"])
fig, ax = d4.figure(); rows = []
SER = (("Arkansas", d4.CONTEXT, d4.TEXT_MUTED, 2.0, "Arkansas"),
       ("Coahoma and Tunica, MS", T, TT, 2.0, "Coahoma and Tunica,\nMiss."),
       ("Arkansas Delta neighbors", O, OT, 2.0, "Six Arkansas Delta\nneighbors"),
       ("Phillips County, AR", B, BT, 3.4, "Phillips County"))
OFF = {"Phillips County, AR": 12, "Arkansas Delta neighbors": -14}
for area, c, tc, lw, lab in SER:
    q = F[F.area == area]; ax.plot(q.year, q.nonwhite_owner_pct, color=c, lw=lw, marker="o", ms=6, mec=d4.BG, mew=1.2)
    ax.annotate(f"{lab} {q.nonwhite_owner_pct.iloc[-1]:.0f}%", (1935, q.nonwhite_owner_pct.iloc[-1]), xytext=(10, OFF.get(area, 0)),
                textcoords="offset points", va="center", color=tc, fontsize=d4.LABEL_PT, fontweight="semibold", annotation_clip=False)
    rows += [(int(r.year), round(r.nonwhite_owner_pct, 1), area) for r in q.itertuples()]
ax.axvline(1919, color=d4.CONTEXT, lw=1.2, ls=":")
ax.annotate("1919: Elaine massacre", (1919, 27), xytext=(6, 0), textcoords="offset points", color=d4.TEXT_MUTED, fontsize=d4.NOTE_PT)
ax.set_ylim(0, 28); ax.set_xlim(1898, 1937); ax.set_xticks([1900, 1910, 1920, 1925, 1930, 1935]); ax.yaxis.set_major_formatter(pct)
ax.set_yticks([0, 5, 10, 15, 20, 25])
out(fig, "06-farm-owners", rows, title="Few Black farmers in the Delta owned their land, 1900-1935",
    caption="Share of Black farm operators who owned all or part of the land they farmed. The rest rented or sharecropped. "
            "Six neighbors: Lee, Monroe, St. Francis, Crittenden, Desha and Chicot counties. Some years also include other nonwhite operators.",
    source="U.S. Census of Agriculture county tables via IPUMS NHGIS", width="column", data_through="1935", cadence="census years")

# ---------- 07 income sources (99gj) ----------
P = pd.read_csv(A / "income_sources_helena.csv")
fig, ax = d4.figure(); rows = []
for area, col, c, tc, ls, lab, off in (("Phillips County", "wages_pct", B, BT, "-", "Phillips, wages", 0),
                                       ("Phillips County", "transfers_pct", O, OT, "-", "Phillips, government\npayments", 0),
                                       ("United States", "transfers_pct", d4.CONTEXT, d4.TEXT_MUTED, "--", "U.S., government\npayments", 0)):
    q = P[P.area == area].sort_values("year"); ax.plot(q.year, q[col], color=c, ls=ls)
    ax.annotate(f"{lab} {q[col].iloc[-1]:.0f}%", (q.year.iloc[-1], q[col].iloc[-1]), xytext=(8, off), textcoords="offset points", va="center",
                color=tc, fontsize=d4.LABEL_PT, fontweight="semibold", annotation_clip=False)
    rows += [(int(r.year), round(r[col], 1), f"{area}: {'wages and salaries' if col == 'wages_pct' else 'government payments to people'}")
             for _, r in q.iterrows()]
ax.set_ylim(0, 70); ax.set_xlim(1969, 2025); ax.yaxis.set_major_formatter(pct); ax.set_yticks(range(0, 71, 10))
T07 = "Government payments: 15% to 45% of Phillips County's income"
out(fig, "07-income-sources", rows, title=T07,
    alt_fix=(("Government payments grew from 15% to 45% of Phillips County's income.", T07 + "."),),
    caption="Share of personal income from wages and salaries and from government payments to people "
            "(such as Social Security, Medicare and Medicaid), yearly, 1969-2025. U.S. dashed. Wages are counted where the jobs are.",
    source="U.S. Bureau of Economic Analysis, CAINC4", width="column", data_through="2025", cadence="yearly")

# ---------- 08 Medicaid (99gj) ----------
I = pd.read_csv(A / "insurance_helena.csv"); I = I[I.measure == "medicaid_19_64_pct"].set_index("area")
order = ["Helena and Elaine", "Phillips County", "Arkansas", "United States"]
vals = [I.loc[a, "pct"] for a in order]
fig, ax = d4.figure(1600, 900)
ys = list(range(len(order)))[::-1]
for yy, lab, v in zip(ys, order, vals):
    first = lab == order[0]
    ax.barh(yy, v, height=0.6, color=B if first else d4.CONTEXT)
    ax.annotate(f"{v:.0f}%", (v, yy), xytext=(8, 0), textcoords="offset points", va="center", color=BT if first else d4.TEXT,
                fontsize=d4.LABEL_PT, fontweight="bold" if first else "semibold")
ax.set_yticks(ys); ax.set_yticklabels(order, fontsize=d4.LABEL_PT, color=d4.TEXT); ax.set_xticks([]); ax.grid(False)
ax.spines["left"].set_visible(False); ax.spines["bottom"].set_visible(False); ax.tick_params(length=0)
ax.set_xlim(0, 60)
out(fig, "08-medicaid", [("2020-2024", round(v, 1), a) for a, v in zip(order, vals)],
    title="Almost half of working-age adults here are on Medicaid",
    caption=f"Share of people ages 19 to 64 with Medicaid or other public coverage for people with low incomes, 2020-2024. "
            f"The four-tract figure has a margin of error of plus or minus {I.loc['Helena and Elaine', 'moe_pts']:.0f} points.",
    source="Census Bureau, American Community Survey 2020-2024, table C27007", width="column", data_through="2024")

# ---------- 09 schools (99gm) ----------
S = pd.read_csv(A / "schools_helena.csv")
tot = S.groupby("year").enrollment.sum()
hw = S[S.district_now.str.startswith("HELENA")].set_index("year").enrollment
kp = S[S.district_now.str.startswith("KIPP")].set_index("year").enrollment
fig, ax = d4.figure(); rows = []
for s, slot, lw, lab, off in ((tot, 0, 3.4, "All public schools\nin Phillips County", 0), (hw, 1, d4.LINE_PT, "Helena-West Helena\nschool district", 14),
                              (kp, 2, d4.LINE_PT, "KIPP Delta charter\nschools, Helena", -26)):
    ax.plot(s.index, s.values, color=d4.SERIES[slot], lw=lw)
    ax.annotate(f"{lab}: {s.iloc[-1]:,.0f}", (s.index[-1], s.iloc[-1]), xytext=(10, off), textcoords="offset points", va="center",
                color=d4.SERIES_TEXT[slot], fontsize=d4.NOTE_PT, fontweight="semibold", annotation_clip=False)
    rows += [(int(y), int(v), lab.replace("\n", " ")) for y, v in s.items()]
for s, slot in ((tot, 0), (hw, 1)):
    ax.annotate(f"{s.iloc[0]:,.0f}", (s.index[0], s.iloc[0]), xytext=(0, 10), textcoords="offset points", color=d4.SERIES_TEXT[slot],
                fontsize=d4.LABEL_PT, fontweight="semibold")
ax.set_xlim(1985, 2024); ax.set_ylim(0, 8500); ax.yaxis.set_major_formatter(com); ax.set_yticks(range(0, 8001, 2000))
ax.set_xticks(range(1985, 2021, 5))
T09 = "Public school students in Phillips County fell 65%, 1986-2023"
out(fig, "09-schools", rows, title=T09,
    alt_fix=(("Public school students in Phillips County fell 65% from 1986 to 2023.", T09 + "."),),
    caption="Students enrolled each fall, all public schools in the county, including charter schools. Year shown is the fall the school year began.",
    source="U.S. Department of Education, Common Core of Data, via the Urban Institute Education Data Portal",
    width="column", data_through="2023", cadence="yearly")

# ---------- 10 police (99gm) ----------
PO = pd.read_csv(A / "police_helena.csv")
fig, ax = d4.figure()
ax.bar(PO.year, PO.officers, color=[B if y < 2006 else O for y in PO.year], width=0.75)
for y in (1995, 2009, 2024):
    v = int(PO.set_index("year").officers[y])
    ax.annotate(str(v), (y, v), xytext=(0, 5), textcoords="offset points", ha="center", color=d4.TEXT, fontsize=d4.LABEL_PT, fontweight="semibold")
ax.annotate("Helena and West Helena\npolice departments,\nadded together", (1995, 43.5), ha="center", color=BT, fontsize=d4.LABEL_PT, fontweight="semibold")
ax.annotate("Helena-West Helena\npolice department", (2017.5, 42.5), ha="center", color=OT, fontsize=d4.LABEL_PT, fontweight="semibold")
ax.axvline(2005.5, color=d4.CONTEXT, lw=1.2, ls=":")
ax.set_ylim(0, 50); ax.set_xlim(1984, 2025.5); ax.set_yticks(range(0, 51, 10))
out(fig, "10-police", [(int(r.year), int(r.officers), "Helena and West Helena, added together" if r.year < 2006 else "Helena-West Helena")
                       for r in PO.itertuples()],
    title="Police officers: 29 to 40 a year in 2006-2012, 11 in 2024",
    caption="Full-time sworn officers each department reported to the FBI as of October 31. The two cities merged on January 1, 2006.",
    source="FBI Uniform Crime Reporting Program, police employee data, via the Crime Data Explorer",
    width="column", data_through="2024", cadence="yearly")

print("alt changes:", NOTES)
