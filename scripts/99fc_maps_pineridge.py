"""Pine Ridge maps (2026-12-06).

00b-locator.png  The five tracts, the Pine Ridge Reservation boundary, Badlands National Park, Rapid City, villages
                 (Census places), primary roads, state lines, with a state inset. Prints the distance from the village of
                 Pine Ridge to Rapid City (place centroids, straight line).
01c-land-base.png The land base shrinking. Polygons from the U.S. Forest Service "Tribal Lands Ceded to the United States"
                 layer (apps.fs.usda.gov/arcx/rest/services/EDW/EDW_TribalCessionLands_01/MapServer/0), which digitizes
                 Royce, Indian Land Cessions in the United States (18th Annual Report of the Bureau of American Ethnology,
                 1899). Royce areas used: 598 and 599 (agreement of Sept. 26, 1876, made law by the act of Feb. 28, 1877:
                 the Black Hills and land west of it); 699 (act of March 2, 1889: land opened to settlement); 700-705 (act
                 of March 2, 1889: the six separate reservations, 700 = Pine Ridge). Today's reservation is the Census
                 Bureau's 2024 AIANNH boundary for the Pine Ridge Reservation (AIANNHCE 2810). The 1868 outline is drawn as
                 the union of the 1877 and 1889 areas, so it shows the part of the Great Sioux Reservation that later acts
                 divided, as Royce mapped it. Raw query result: data/raw/pineridge/royce_sioux.geojson.
"""
import sys
from pathlib import Path
import geopandas as gpd, pandas as pd, matplotlib.pyplot as plt
from shapely.geometry import box
sys.path.insert(0, str(Path(__file__).parent))
from common import ROOT, RAW
from plot_style import use_house_style, titleblock, credit, INK, INK_DIM, MUTED, GRID, BLUE, MAGENTA, YELLOW, SURFACE

use_house_style(); CRS = "EPSG:5070"; MI = 1609.344; R = RAW / "pineridge"; OUT = ROOT / "posts/spotlight-pine-ridge/images/old-style"; OUT.mkdir(exist_ok=True)  # new-design charts: 99fh
T = pd.read_csv(ROOT / "analysis/spotlight/final_sets.csv", dtype={"tracts": str}).set_index("cand_id").loc["R046"].tracts.split(";")
tr = gpd.read_file(RAW / "tiger" / "cb_2020_us_tract_500k.shp").query("GEOID in @T").to_crs(CRS)
st = gpd.read_file(f"zip://{RAW / 'tiger' / 'cb_2020_us_state_500k.zip'}").to_crs(CRS)
ai = gpd.read_file(f"zip://{R / 'tl_2024_us_aiannh.zip'}").to_crs(CRS)
pr = ai[(ai.AIANNHCE == "2810") & (ai.COMPTYP == "R")]
pl = gpd.read_file(f"zip://{R / 'cb_2020_46_place_500k.zip'}").to_crs(CRS)
lm = gpd.read_file(f"zip://{R / 'tl_2024_46_arealm.zip'}").to_crs(CRS)
bad = lm[lm.FULLNAME == "Badlands Natl Pk"]
rd = gpd.read_file(f"zip://{R / 'tl_2024_46_prisecroads.zip'}").to_crs(CRS)
rd = rd[rd.MTFCC.isin(["S1100", "S1200"])]

P = {n: pl[pl.NAME == n].geometry.iloc[0].centroid for n in ("Rapid City", "Pine Ridge", "Wanblee", "Kyle", "Wounded Knee", "Allen")}
d = P["Pine Ridge"].distance(P["Rapid City"]) / MI
print(f"Pine Ridge village to Rapid City, straight line: {d:.1f} mi")
print(f"Pine Ridge Reservation land area (AIANNH 2024): {pr.ALAND.sum() / 4046.8564224:,.0f} acres = {pr.ALAND.sum() / 2589988.11:,.1f} sq mi")

# locator
res = pr.union_all(); c = res.centroid
frame = box(c.x - 150000, c.y - 75000, c.x + 75000, c.y + 85000)
fig = plt.figure(figsize=(10, 7.6)); fig.subplots_adjust(left=0.02, right=0.98, top=0.84, bottom=0.07)
ax = fig.add_axes([0.02, 0.07, 0.96, 0.75])
st.clip(frame).plot(ax=ax, color=SURFACE, edgecolor=INK_DIM, lw=1)
bad.clip(frame).plot(ax=ax, color=YELLOW, alpha=0.35, lw=0)
rd.clip(frame).plot(ax=ax, color=MUTED, lw=0.7, alpha=0.8)
tr.plot(ax=ax, color=MAGENTA, alpha=0.5, lw=0)
pr.boundary.plot(ax=ax, color=INK, lw=1.6, ls="--")
fx0, fy0, fx1, fy1 = frame.bounds; ax.set_xlim(fx0, fx1); ax.set_ylim(fy0, fy1); ax.set_axis_off()
for n, (dx, dy, ha) in {"Rapid City": (8, 6, "left"), "Pine Ridge": (8, 8, "left"), "Wanblee": (8, 6, "left"), "Kyle": (8, 4, "left"),
                        "Wounded Knee": (8, -10, "left"), "Allen": (8, 4, "left")}.items():
    p = P[n]; ax.plot([p.x], [p.y], marker="o", ms=5.5, color=INK, mec=SURFACE)
    ax.annotate(n if n != "Pine Ridge" else "Pine Ridge village", (p.x, p.y), xytext=(dx, dy), textcoords="offset points", ha=ha, color=INK, fontsize=10)
bc = bad.union_all().centroid
ax.annotate("Badlands\nNational Park", (bc.x - 20000, bc.y + 6000), ha="center", color=YELLOW, fontsize=10)
ax.annotate("Pine Ridge\nReservation", (c.x - 45000, c.y - 8000), ha="center", color=INK, fontsize=12, fontweight="bold")
ax.annotate("SOUTH DAKOTA", (fx0 + 20000, fy1 - 15000), color=MUTED, fontsize=10)
ax.annotate("NEBRASKA", (c.x - 20000, fy0 + 20000), color=MUTED, fontsize=10)
# inset
ia = fig.add_axes([0.06, 0.09, 0.2, 0.2]); sd = st[st.STUSPS.isin(["SD", "NE", "ND", "WY", "MT", "MN", "IA"])]
sd.plot(ax=ia, color=SURFACE, edgecolor=INK_DIM, lw=0.6); st[st.STUSPS == "SD"].plot(ax=ia, color="#2f3337", edgecolor=INK_DIM, lw=0.8)
pr.plot(ax=ia, color=MAGENTA); x0, y0, x1, y1 = st[st.STUSPS == "SD"].total_bounds
ia.set_xlim(x0 - 60000, x1 + 60000); ia.set_ylim(y0 - 250000, y1 + 60000); ia.set_axis_off()
titleblock(fig, "The five tracts cover most of the Pine Ridge Reservation",
           "The five census tracts in this story (pink) and the reservation's boundary (dashed). The small dark square near\n"
           f"Allen is a tract left out of the story. Rapid City is about {d:.0f} miles from the village of Pine Ridge in a straight line.")
credit(fig, "Source: Census Bureau 2020 tracts and places, 2024 reservation boundary, roads and landmarks.")
fig.savefig(OUT / "00b-locator.png"); plt.close(fig)

# land base
g = gpd.read_file(R / "royce_sioux.geojson"); g.columns = [x.split(".")[-1] for x in g.columns]; g = g.to_crs(CRS)
g["cessnum"] = g.cessnum.astype(str)
hills = g[g.cessnum.isin(["598", "599"])]; opened = g[g.cessnum == "699"]
six = g[g.cessnum.isin(["700", "701", "702", "703", "704", "705"])]; pr1889 = g[g.cessnum == "700"]
whole = pd.concat([hills, opened, six]).union_all()
acres = lambda gg: gg.area.sum() / 4046.8564224 if hasattr(gg, "area") and not isinstance(gg.area, float) else gg.area / 4046.8564224
print(f"Royce areas, acres: hills {hills.area.sum() / 4046.86:,.0f}; opened 1889 {opened.area.sum() / 4046.86:,.0f}; "
      f"six reservations {six.area.sum() / 4046.86:,.0f}; Pine Ridge 1889 {pr1889.area.sum() / 4046.86:,.0f}; union {whole.area / 4046.86:,.0f}")
x0, y0, x1, y1 = whole.bounds; frame = box(x0 - 40000, y0 - 40000, x1 + 40000, y1 + 40000)
fig, axs = plt.subplots(1, 3, figsize=(12, 6.4)); fig.subplots_adjust(left=0.01, right=0.99, top=0.66, bottom=0.07, wspace=0.03)
heads = ("1868: the Great Sioux Reservation", "1877 and 1889: land taken\nand opened to settlement", "Today: the Pine Ridge\nReservation")
for i, a in enumerate(axs):
    st.clip(frame).plot(ax=a, color=SURFACE, edgecolor="#3a3f44", lw=0.6)
    gpd.GeoSeries([whole], crs=CRS).boundary.plot(ax=a, color=INK_DIM, lw=0.8)
    if i == 0:
        gpd.GeoSeries([whole], crs=CRS).plot(ax=a, color=BLUE, alpha=0.55, lw=0)
    if i == 1:
        hills.plot(ax=a, color=YELLOW, alpha=0.6, lw=0); opened.plot(ax=a, color=YELLOW, alpha=0.3, lw=0)
        six.plot(ax=a, color=BLUE, alpha=0.55, lw=0); six.boundary.plot(ax=a, color=SURFACE, lw=0.6)
        hc = hills.union_all().centroid; a.annotate("Black Hills,\n1877", (hc.x, hc.y), ha="center", va="center", color=INK, fontsize=9)
        oc = opened.union_all().representative_point(); a.annotate("Opened,\n1889", (oc.x, oc.y), ha="center", va="center", color=INK, fontsize=9)
    if i == 2:
        pr.plot(ax=a, color=MAGENTA, alpha=0.85, lw=0)
        pc = pr.union_all().centroid; a.annotate("Pine Ridge", (pc.x, pc.y - 55000), ha="center", va="top", color=INK, fontsize=9.5)
    a.set_xlim(frame.bounds[0], frame.bounds[2]); a.set_ylim(frame.bounds[1], frame.bounds[3]); a.set_axis_off()
    a.set_title(heads[i], color=INK, fontsize=11, loc="left")
titleblock(fig, "Acts of Congress cut the Great Sioux Reservation into pieces",
           "Left: the land later divided by the 1877 and 1889 acts, as mapped by Royce in 1899. Middle: the Black Hills,\n"
           "taken in 1877, and land opened to settlement in 1889 (yellow); the six reservations made in 1889 (blue). Right: the\n"
           "Pine Ridge Reservation today. The 1868 reservation also reached into what is now North Dakota.")
credit(fig, "Source: Royce, Indian Land Cessions in the United States (1899), digitized by the U.S. Forest Service; Census Bureau 2024 boundary.")
fig.savefig(OUT / "01c-land-base.png"); plt.close(fig)
