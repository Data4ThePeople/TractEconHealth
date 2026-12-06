"""Locator map for Clarksdale (M016): the five tracts, the city of Clarksdale, Coahoma County, U.S. 61 and 49,
rail lines, the Mississippi River, with an inset of Mississippi.

Inputs: 2020 tracts (cb_2020_us_tract_500k); Clarksdale city boundary (cb_2020_28_place_500k); state outlines
(cb_2020_us_state_500k); TIGER/Line 2024 roads for Coahoma County (names starting "US Hwy 61" or "US Hwy 49");
TIGER/Line 2024 rail lines (national file, clipped); TIGER/Line 2023 area water for Coahoma County (Mississippi River).
The county outline is the union of all 2020 tracts with GEOID starting 28027.
Hopson is not marked: we did not find a source that gives its exact location.
Output: posts/spotlight-clarksdale/images/00b-locator.png; prints each tract's share inside the city.
"""
import sys
from pathlib import Path
import geopandas as gpd, pandas as pd, matplotlib.pyplot as plt
from shapely.geometry import box
sys.path.insert(0, str(Path(__file__).parent))
from common import ROOT, RAW
from plot_style import use_house_style, titleblock, credit, INK, INK_DIM, MUTED, GRID, BLUE, MAGENTA, SURFACE

use_house_style(); CRS = "EPSG:32615"
T20 = pd.read_csv(ROOT / "analysis/spotlight/final_sets.csv", dtype={"tracts": str}).set_index("cand_id").loc["M016"].tracts.split(";")
alltr = gpd.read_file(RAW / "tiger" / "cb_2020_us_tract_500k.shp")
cty = alltr[alltr.GEOID.str.startswith("28027")].to_crs(CRS); county = cty.dissolve()
tr = cty[cty.GEOID.isin(T20)]
city = gpd.read_file(f"zip://{RAW / 'tiger' / 'place' / 'cb_2020_28_place_500k.zip'}").query("NAME == 'Clarksdale'").to_crs(CRS)
st = gpd.read_file(f"zip://{RAW / 'tiger' / 'cb_2020_us_state_500k.zip'}").to_crs(CRS)
rd = gpd.read_file(f"zip://{RAW / 'tiger' / 'roads' / 'tl_2024_28027_roads.zip'}")
rd = rd[rd.FULLNAME.fillna("").str.match(r"^US Hwy (61|49)")].to_crs(CRS)
frame_ll = county.to_crs("EPSG:4326").total_bounds
rails = gpd.read_file(f"zip://{RAW / 'tiger' / 'rails' / 'tl_2024_us_rails.zip'}", bbox=tuple(frame_ll)).to_crs(CRS)
wa = gpd.read_file(f"zip://{RAW / 'tiger' / 'water' / 'tl_2023_28027_areawater.zip'}").to_crs(CRS)
river = wa[wa.FULLNAME.fillna("").str.contains("Mississippi Riv")]
assert len(tr) == 5, tr.GEOID.tolist()

cu = city.union_all()
print({g: round(float(geom.intersection(cu).area / geom.area), 3) for g, geom in zip(tr.GEOID, tr.geometry)})
x0, y0, x1, y1 = county.total_bounds; pad = 3000
frame = box(x0 - pad, y0 - pad, x1 + pad, y1 + pad)

fig = plt.figure(figsize=(10, 9.6)); ax = fig.add_axes([0.02, 0.06, 0.96, 0.78])
county.plot(ax=ax, color="#24282b", lw=0); county.boundary.plot(ax=ax, color=MUTED, lw=1)
river.clip(frame).plot(ax=ax, color=BLUE, lw=0)
tr.plot(ax=ax, color=MAGENTA, alpha=0.45, lw=0)
city.boundary.plot(ax=ax, color=INK, lw=1, linestyle="--")
rails.clip(county.union_all().buffer(500)).plot(ax=ax, color=INK_DIM, lw=0.9, linestyle=(0, (3, 2)))
rd.clip(frame).plot(ax=ax, color=INK, lw=1.6)
tr.dissolve().boundary.plot(ax=ax, color=MAGENTA, lw=2)
ax.set_xlim(frame.bounds[0], frame.bounds[2]); ax.set_ylim(frame.bounds[1], frame.bounds[3]); ax.set_axis_off()
c = city.union_all().centroid
ax.annotate("Clarksdale\n(dashed line)", (c.x, c.y), xytext=(c.x - 17000, c.y - 13000), ha="center", color=INK, fontsize=10.5, fontweight="bold",
            arrowprops=dict(arrowstyle="-", color=INK_DIM, lw=1))
farm = tr[tr.GEOID == "28027950300"].geometry.iloc[0].representative_point()
ax.annotate("Farmland south and east\nof town (tract 9503)", (farm.x, farm.y), xytext=(farm.x + 9000, farm.y - 12000), color=INK, fontsize=10,
            arrowprops=dict(arrowstyle="-", color=INK_DIM, lw=1))
for nm in ("US Hwy 61", "US Hwy 49"):
    seg = rd[rd.FULLNAME.str.startswith(nm)]
    if len(seg):
        p = seg.union_all().interpolate(0.8, normalized=True)
        ax.annotate(nm.replace("US Hwy ", "U.S. "), (p.x, p.y), xytext=(8, 0), textcoords="offset points", color=INK, fontsize=9.5, fontweight="bold")
rv = river.union_all().representative_point()
ax.annotate("Mississippi\nRiver", (rv.x, rv.y), xytext=(-20, 0), textcoords="offset points", ha="right", color=BLUE, fontsize=10)
ax.annotate("Coahoma County", (x0 + 2000, y0 + 2500), color=INK_DIM, fontsize=10)
ins = fig.add_axes([0.80, 0.62, 0.16, 0.22]); ms = st[st.STUSPS == "MS"]
ms.plot(ax=ins, color="#2c3033", lw=0); ms.boundary.plot(ax=ins, color=MUTED, lw=0.6)
ins.plot([c.x], [c.y], marker="o", ms=7, color=MAGENTA, mec=SURFACE); ins.set_axis_off()
ins.annotate("Mississippi", (0.5, -0.06), xycoords="axes fraction", color=INK_DIM, fontsize=9, ha="center")
titleblock(fig, "Clarksdale and the farmland around it",
           "The five census tracts in this story (pink) inside Coahoma County. Solid lines are U.S. 61 and 49. Dotted lines\n"
           "are rail lines. The dashed line is the city of Clarksdale.")
credit(fig, "Source: Census Bureau 2020 tracts and places, TIGER/Line roads, rail lines and water.")
fig.savefig(ROOT / "posts/spotlight-clarksdale/images/00b-locator.png"); plt.close(fig)
