"""Locator map for Helena-West Helena and Elaine (R030): the four tracts, the city of Helena-West Helena and the town of
Elaine, Phillips County, U.S. 49 and the Helena Bridge to Mississippi, the Mississippi River, and an inset of Arkansas.
Clarksdale, Miss. (the series' other Delta story) is marked by direction and straight-line distance from Helena-West Helena.

Inputs: 2020 tracts (cb_2020_us_tract_500k); place boundaries (cb_2020_05_place_500k, cb_2020_28_place_500k);
state outlines (cb_2020_us_state_500k); TIGER/Line 2024 roads for Phillips County (unzipped by scripts/80_fetch_spotlight_extras.py; names starting "US Hwy 49");
TIGER/Line 2023 area water for Phillips County (Mississippi River). Downloads the place and water files if missing.
The county outline is the union of all 2020 tracts with GEOID starting 05107.
Hoop Spur, where the 1919 union meeting was held, is not marked: we did not find a source that gives its exact location.
Output: posts/spotlight-helena-elaine/images/00b-locator.png; prints each tract's share inside each town and the distance.
"""
import sys, requests
from pathlib import Path
import geopandas as gpd, pandas as pd, matplotlib.pyplot as plt
from shapely.geometry import box
sys.path.insert(0, str(Path(__file__).parent))
from common import ROOT, RAW
from plot_style import use_house_style, titleblock, credit, INK, INK_DIM, MUTED, BLUE, MAGENTA, SURFACE

for dest, url in {RAW / "tiger" / "place" / "cb_2020_05_place_500k.zip": "https://www2.census.gov/geo/tiger/GENZ2020/shp/cb_2020_05_place_500k.zip",
                  RAW / "tiger" / "water" / "tl_2023_05107_areawater.zip": "https://www2.census.gov/geo/tiger/TIGER2023/AREAWATER/tl_2023_05107_areawater.zip"}.items():
    if not dest.exists():
        dest.parent.mkdir(parents=True, exist_ok=True)
        r = requests.get(url, timeout=300); r.raise_for_status(); dest.write_bytes(r.content)

use_house_style(); CRS = "EPSG:32615"
T20 = pd.read_csv(ROOT / "analysis/spotlight/final_sets.csv", dtype={"tracts": str}).set_index("cand_id").loc["R030"].tracts.split(";")
alltr = gpd.read_file(RAW / "tiger" / "cb_2020_us_tract_500k.shp")
cty = alltr[alltr.GEOID.str.startswith("05107")].to_crs(CRS); county = cty.dissolve()
tr = cty[cty.GEOID.isin(T20)]
pl = gpd.read_file(f"zip://{RAW / 'tiger' / 'place' / 'cb_2020_05_place_500k.zip'}").to_crs(CRS)
hwh = pl[pl.NAME == "Helena-West Helena"]; ela = pl[pl.NAME == "Elaine"]
clk = gpd.read_file(f"zip://{RAW / 'tiger' / 'place' / 'cb_2020_28_place_500k.zip'}").query("NAME == 'Clarksdale'").to_crs(CRS)
st = gpd.read_file(f"zip://{RAW / 'tiger' / 'cb_2020_us_state_500k.zip'}").to_crs(CRS)
rd = gpd.read_file(RAW / 'tiger' / 'roads' / 'tl_2024_05107_roads.shp')
rd = rd[rd.FULLNAME.fillna("").str.match(r"^US Hwy 49")].to_crs(CRS)
wa = gpd.read_file(f"zip://{RAW / 'tiger' / 'water' / 'tl_2023_05107_areawater.zip'}").to_crs(CRS)
river = wa[wa.FULLNAME.fillna("").str.contains("Mississippi Riv")]
assert len(tr) == 4 and len(hwh) == 1 and len(ela) == 1, (tr.GEOID.tolist(), len(hwh), len(ela))

for nm, g in (("Helena-West Helena", hwh), ("Elaine", ela)):
    u = g.union_all(); print(nm, {t: round(float(geom.intersection(u).area / geom.area), 3) for t, geom in zip(tr.GEOID, tr.geometry)})
h, c, e = hwh.union_all().centroid, clk.union_all().centroid, ela.union_all().centroid
mi_clk = h.distance(c) / 1609.344; mi_ela = h.distance(e) / 1609.344
print(f"straight-line miles: Helena-West Helena to Clarksdale {mi_clk:.1f}; to Elaine {mi_ela:.1f}")

x0, y0, x1, y1 = county.total_bounds; pad = 3000
frame = box(x0 - pad, y0 - pad, x1 + pad, y1 + pad)
fig = plt.figure(figsize=(10, 10.4)); ax = fig.add_axes([0.02, 0.05, 0.96, 0.80])
county.plot(ax=ax, color="#24282b", lw=0); county.boundary.plot(ax=ax, color=MUTED, lw=1)
river.clip(frame).plot(ax=ax, color=BLUE, lw=0)
tr.plot(ax=ax, color=MAGENTA, alpha=0.45, lw=0)
for g in (hwh, ela): g.boundary.plot(ax=ax, color=INK, lw=1, linestyle="--")
rd.clip(frame).plot(ax=ax, color=INK, lw=1.6)
tr.dissolve().boundary.plot(ax=ax, color=MAGENTA, lw=2)
ax.set_xlim(frame.bounds[0], frame.bounds[2]); ax.set_ylim(frame.bounds[1], frame.bounds[3]); ax.set_axis_off()
ax.annotate("Helena-West Helena\n(dashed line)", (h.x, h.y), xytext=(h.x - 30000, h.y + 16000), ha="center", color=INK, fontsize=10.5, fontweight="bold",
            arrowprops=dict(arrowstyle="-", color=INK_DIM, lw=1))
ax.annotate("Elaine", (e.x, e.y), xytext=(e.x - 16000, e.y + 6000), ha="center", color=INK, fontsize=10.5, fontweight="bold",
            arrowprops=dict(arrowstyle="-", color=INK_DIM, lw=1))
seg = rd.union_all()
if not seg.is_empty:
    from shapely.geometry import LineString
    p = seg.intersection(LineString([(x0 + 22000, y0), (x0 + 22000, y1)])).representative_point()
    ax.annotate("U.S. 49", (p.x, p.y), xytext=(0, 10), textcoords="offset points", color=INK, fontsize=9.5, fontweight="bold")
ax.annotate("Mississippi\nRiver", (h.x + 3500, h.y + 13000), ha="left", color=BLUE, fontsize=10)
ax.annotate(f"Clarksdale, Miss., is about\n{round(mi_clk)} miles east,\nin a straight line", (0.99, 0.45), xycoords="axes fraction",
            ha="right", va="top", color=INK_DIM, fontsize=10)
ax.annotate("Phillips County", (x0 + 2000, y1 - 9000), color=INK_DIM, fontsize=10)
ins = fig.add_axes([0.03, 0.62, 0.16, 0.20]); ar = st[st.STUSPS == "AR"]
ar.plot(ax=ins, color="#2c3033", lw=0); ar.boundary.plot(ax=ins, color=MUTED, lw=0.6)
ins.plot([h.x], [h.y], marker="o", ms=7, color=MAGENTA, mec=SURFACE); ins.set_axis_off()
ins.annotate("Arkansas", (0.5, -0.06), xycoords="axes fraction", color=INK_DIM, fontsize=9, ha="center")
titleblock(fig, "Helena-West Helena and Elaine, on the Mississippi River",
           "The four census tracts in this story (pink) inside Phillips County, Arkansas: three take in much of Helena-West\n"
           "Helena and one is around Elaine. Dashed lines are the town limits. The solid line is U.S. 49, which crosses the river to Mississippi.")
credit(fig, "Source: Census Bureau 2020 tracts and places, TIGER/Line roads and water.")
fig.savefig(ROOT / "posts/spotlight-helena-elaine/images/00b-locator.png"); plt.close(fig)
