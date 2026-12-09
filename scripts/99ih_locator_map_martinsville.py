"""Locator map for the Martinsville area (T05): the 8 tracts, the city of Martinsville, Collinsville, Fieldale and
Bassett, Henry County, the Smith River, U.S. 220 and U.S. 58, the North Carolina line, and an inset of Virginia.

Inputs: 2020 tracts (cb_2020_us_tract_500k); place boundaries (cb_2020_51_place_500k); state outlines
(cb_2020_us_state_500k); TIGER/Line 2024 roads for Henry County and Martinsville (unzipped .shp; names starting
"US Hwy 220" or "US Hwy 58"); TIGER/Line 2023 linear water (Smith River) for both. The outline of Henry County plus
Martinsville is the union of all 2020 tracts with GEOID starting 51089 or 51690.
Output: posts/spotlight-martinsville-henry/images/00b-locator.png; prints each tract's overlap with each town.
"""
import sys
from pathlib import Path
import geopandas as gpd, pandas as pd, matplotlib.pyplot as plt
from shapely.geometry import box
sys.path.insert(0, str(Path(__file__).parent))
from common import ROOT, RAW
from plot_style import use_house_style, titleblock, credit, INK, INK_DIM, MUTED, BLUE, MAGENTA, SURFACE

use_house_style(); CRS = "EPSG:32617"
T = pd.read_csv(ROOT / "analysis/spotlight/final_sets.csv", dtype={"tracts": str}).set_index("cand_id").loc["T05"].tracts.split(";")
alltr = gpd.read_file(RAW / "tiger" / "cb_2020_us_tract_500k.shp")
cty = alltr[alltr.GEOID.str[:5].isin(["51089", "51690"])].to_crs(CRS); area = cty.dissolve()
tr = cty[cty.GEOID.isin(T)]; assert len(tr) == 8
pl = gpd.read_file(f"zip://{RAW / 'tiger' / 'place' / 'cb_2020_51_place_500k.zip'}").to_crs(CRS)
town = {n: pl[pl.NAME == n] for n in ("Martinsville", "Collinsville", "Fieldale", "Bassett")}
assert all(len(v) == 1 for v in town.values())
st = gpd.read_file(f"zip://{RAW / 'tiger' / 'cb_2020_us_state_500k.zip'}").to_crs(CRS)
rd = pd.concat([gpd.read_file(RAW / "tiger" / "roads" / f"tl_2024_{f}_roads.shp") for f in ("51089", "51690")])
rd = rd[rd.FULLNAME.fillna("").str.match(r"^US Hwy (220|58)$")].to_crs(CRS)
wa = pd.concat([gpd.read_file(f"zip://{RAW / 'tiger' / 'water' / f'tl_2023_{f}_linearwater.zip'}") for f in ("51089", "51690")])
river = wa[wa.FULLNAME.fillna("") == "Smith Riv"].to_crs(CRS)
for n, g in town.items():
    u = g.union_all(); print(n, {t: round(float(geom.intersection(u).area / u.area), 3) for t, geom in zip(tr.GEOID, tr.geometry) if geom.intersects(u)})

x0, y0, x1, y1 = area.total_bounds; pad = 2500; frame = box(x0 - pad, y0 - pad, x1 + pad, y1 + pad)
fig = plt.figure(figsize=(10, 9.6)); ax = fig.add_axes([0.02, 0.05, 0.96, 0.78])
area.plot(ax=ax, color="#24282b", lw=0); area.boundary.plot(ax=ax, color=MUTED, lw=1)
tr.plot(ax=ax, color=MAGENTA, alpha=0.40, lw=0)
river.clip(frame).plot(ax=ax, color=BLUE, lw=1.8)
for g in town.values(): g.boundary.plot(ax=ax, color=INK, lw=1, linestyle="--")
rd.clip(frame).plot(ax=ax, color=INK, lw=1.4)
tr.dissolve().boundary.plot(ax=ax, color=MAGENTA, lw=2)
ax.set_xlim(frame.bounds[0], frame.bounds[2]); ax.set_ylim(frame.bounds[1], frame.bounds[3]); ax.set_axis_off()
OFF = {"Martinsville": (16000, 2500), "Collinsville": (7000, 9000), "Fieldale": (-9000, -6000), "Bassett": (-5000, 6000)}
for n, g in town.items():
    c = g.union_all().representative_point(); dx, dy = OFF[n]
    ax.annotate(n, (c.x, c.y), xytext=(c.x + dx, c.y + dy), ha="center", color=INK, fontsize=10.5, fontweight="bold",
                arrowprops=dict(arrowstyle="-", color=INK_DIM, lw=1))
rv = river.union_all(); p = rv.interpolate(0.25, normalized=True)
ax.annotate("Smith River", (p.x, p.y), xytext=(8, 6), textcoords="offset points", color=BLUE, fontsize=10)
for lab, frac in (("U.S. 220", 0.1), ("U.S. 58", 0.9)):
    s = rd[rd.FULLNAME == lab.replace("U.S.", "US Hwy")].union_all()
    q = s.interpolate(frac, normalized=True)
    ax.annotate(lab, (q.x, q.y), xytext=(6, 6), textcoords="offset points", color=INK, fontsize=9.5, fontweight="bold")
ax.annotate("North Carolina line", ((x0 + x1) / 2, y0), xytext=(0, -14), textcoords="offset points", ha="center", color=INK_DIM, fontsize=9.5)
ax.annotate("Henry County", (x1 - 9000, y1 - 14000), ha="right", color=INK_DIM, fontsize=10)
ins = fig.add_axes([0.02, 0.08, 0.22, 0.13]); vs = st[st.STUSPS == "VA"]
vs.plot(ax=ins, color="#2c3033", lw=0); vs.boundary.plot(ax=ins, color=MUTED, lw=0.6)
m = town["Martinsville"].union_all().centroid
ins.plot([m.x], [m.y], marker="o", ms=7, color=MAGENTA, mec=SURFACE); ins.set_axis_off()
ins.annotate("Virginia", (0.5, -0.08), xycoords="axes fraction", color=INK_DIM, fontsize=9, ha="center")
titleblock(fig, "The Martinsville area, on the Smith River",
           "The 8 census tracts in this story (pink): most of the city of Martinsville and the Henry County land west of it,\n"
           "including Fieldale and part of Collinsville. Dashed lines are town limits. Solid lines are U.S. 220 and U.S. 58.")
credit(fig, "Source: Census Bureau 2020 tracts and places, TIGER/Line roads and water.")
fig.savefig(ROOT / "posts/spotlight-martinsville-henry/images/old-style/00b-locator.png"); plt.close(fig)
