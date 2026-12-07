"""Locator map for Owsley County (R004): its two tracts (the whole county), Booneville, the South Fork of the Kentucky
River, KY 11, 28 and 30, the neighboring counties, and an inset of Kentucky.

Inputs: 2020 tracts (cb_2020_us_tract_500k); counties (cb_2020_us_county_500k); Kentucky places (cb_2020_21_place_500k,
Booneville); state outlines (cb_2020_us_state_500k); TIGER/Line 2024 roads for Owsley County (State Hwy 11, 28, 30);
TIGER/Line 2023 linear and area water for Owsley County (South Fork Kentucky River).
Output: posts/spotlight-owsley-county/images/00b-locator.png
"""
import sys
from pathlib import Path
import geopandas as gpd, pandas as pd, matplotlib.pyplot as plt
from shapely.geometry import box
sys.path.insert(0, str(Path(__file__).parent))
from common import ROOT, RAW
from plot_style import use_house_style, titleblock, credit, INK, INK_DIM, MUTED, BLUE, MAGENTA, SURFACE

use_house_style(); CRS = "EPSG:32617"
T20 = pd.read_csv(ROOT / "analysis/spotlight/final_sets.csv", dtype={"tracts": str}).set_index("cand_id").loc["R004"].tracts.split(";")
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
print("neighbors:", sorted(nb.NAME))

x0, y0, x1, y1 = ows.total_bounds; pad = 9000
frame = box(x0 - pad, y0 - pad, x1 + pad, y1 + pad)
fig = plt.figure(figsize=(10, 9.4)); ax = fig.add_axes([0.02, 0.06, 0.96, 0.78])
co.clip(frame).plot(ax=ax, color="#202325", lw=0); co.clip(frame).boundary.plot(ax=ax, color=MUTED, lw=0.7)
tr.plot(ax=ax, color=MAGENTA, alpha=0.45, lw=0)
tr.boundary.plot(ax=ax, color=MAGENTA, lw=0.8, linestyle=":")
ows.boundary.plot(ax=ax, color=MAGENTA, lw=2)
river_poly.plot(ax=ax, color=BLUE, lw=0); river.plot(ax=ax, color=BLUE, lw=2)
rd.plot(ax=ax, color=INK, lw=1.4)
town.plot(ax=ax, color=INK, lw=0)
ax.set_xlim(frame.bounds[0], frame.bounds[2]); ax.set_ylim(frame.bounds[1], frame.bounds[3]); ax.set_axis_off()
c = town.union_all().centroid
ax.annotate("Booneville", (c.x, c.y), xytext=(c.x + 6500, c.y + 3500), color=INK, fontsize=11, fontweight="bold",
            arrowprops=dict(arrowstyle="-", color=INK_DIM, lw=1))
for _, r in nb.iterrows():
    p = r.geometry.intersection(frame).representative_point()
    ax.annotate(r.NAME, (p.x, p.y), ha="center", va="center", color=INK_DIM, fontsize=9.5)
o = ows.union_all().representative_point()
ax.annotate("OWSLEY COUNTY", (x0 + 0.33 * (x1 - x0), y0 + 0.42 * (y1 - y0)), ha="center", color=INK, fontsize=10.5, fontweight="bold")
rv = river_poly.union_all().representative_point()
ax.annotate("South Fork of the\nKentucky River", (rv.x, rv.y), xytext=(-14, 0), textcoords="offset points", ha="right", color=BLUE, fontsize=10)
for nm, lab, f in (("State Hwy 11", "KY 11", 0.15), ("State Hwy 30", "KY 30", 0.85), ("State Hwy 28", "KY 28", 0.6)):
    seg = rd[rd.FULLNAME == nm]
    if len(seg):
        p = seg.union_all().interpolate(f, normalized=True) if seg.union_all().geom_type == "LineString" else seg.geometry.iloc[0].interpolate(0.5, normalized=True)
        ax.annotate(lab, (p.x, p.y), xytext=(7, 4), textcoords="offset points", color=INK, fontsize=9.5, fontweight="bold")
ins = fig.add_axes([0.06, 0.08, 0.27, 0.16]); ky = st[st.STUSPS == "KY"]
ky.plot(ax=ins, color="#2c3033", lw=0); ky.boundary.plot(ax=ins, color=MUTED, lw=0.6)
ows.plot(ax=ins, color=MAGENTA, lw=0); ins.set_axis_off()
ins.annotate("Kentucky", (0.08, 0.05), xycoords="axes fraction", color=INK_DIM, fontsize=9)
titleblock(fig, "Owsley County, in the hills of eastern Kentucky",
           "The county's two census tracts (pink, dotted line between them) make up the whole county. The South Fork of the\n"
           "Kentucky River runs north through it. Solid gray lines are state highways. Neighboring counties are labeled.")
credit(fig, "Source: Census Bureau 2020 tracts, counties and places; TIGER/Line roads and water.")
fig.savefig(ROOT / "posts/spotlight-owsley-county/images/00b-locator.png"); plt.close(fig)
