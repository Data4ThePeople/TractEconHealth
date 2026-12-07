"""Locator map for McDowell County (R007): the five tracts, the towns in and near them, U.S. and state routes, the
Tug Fork, Dry Fork and Elkhorn Creek, and the left-out tract that holds Welch, Kimball and the federal prison, with an
inset of West Virginia.

Inputs: 2020 tracts (cb_2020_us_tract_500k); 2020 places for West Virginia (cb_2020_54_place_500k, label points);
state outlines (cb_2020_us_state_500k); TIGER/Line 2024 roads for McDowell County, kept where RTTYP is U (U.S. route)
or S (state route); TIGER/Line 2024 linear water for McDowell County (Tug Fork, Dry Fork, Elkhorn Creek).
County outline = union of all 2020 tracts with GEOID starting 54047.
Output: posts/spotlight-mcdowell-county/images/00b-locator.png
"""
import sys
from pathlib import Path
import geopandas as gpd, pandas as pd, matplotlib.pyplot as plt
from shapely.geometry import box
sys.path.insert(0, str(Path(__file__).parent))
from common import ROOT, RAW
from plot_style import use_house_style, titleblock, credit, INK, INK_DIM, MUTED, BLUE, MAGENTA, SURFACE

use_house_style(); CRS = "EPSG:32617"
T20 = pd.read_csv(ROOT / "analysis/spotlight/final_sets.csv", dtype={"tracts": str}).set_index("cand_id").loc["R007"].tracts.split(";")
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
fig = plt.figure(figsize=(10, 8.4)); ax = fig.add_axes([0.02, 0.06, 0.96, 0.76])
st.clip(frame).plot(ax=ax, color="#1f2224", lw=0)
county.plot(ax=ax, color="#24282b", lw=0); county.boundary.plot(ax=ax, color=MUTED, lw=1)
tr.plot(ax=ax, color=MAGENTA, alpha=0.45, lw=0)
streams.plot(ax=ax, color=BLUE, lw=1.4)
rd.plot(ax=ax, color=INK, lw=1.1)
tr.dissolve().boundary.plot(ax=ax, color=MAGENTA, lw=1.8)
left.boundary.plot(ax=ax, color=INK, lw=1.6, linestyle=(0, (4, 3)))
ax.set_xlim(frame.bounds[0], frame.bounds[2]); ax.set_ylim(frame.bounds[1], frame.bounds[3] + 6000); ax.set_axis_off()
off = {"Welch": (6, 6), "Kimball": (6, 6), "Gary": (6, -12), "War": (6, -4), "Iaeger": (-6, 6), "Northfork": (6, 6),
       "Davy": (6, -4), "Bradshaw": (-6, -12), "Keystone": (6, -12)}
for _, r in pl.iterrows():
    p = r.geometry.representative_point(); dx, dy = off[r.NAME]
    ax.plot(p.x, p.y, "o", ms=4.5, color=INK, mec=SURFACE)
    ax.annotate(r.NAME, (p.x, p.y), xytext=(dx, dy), textcoords="offset points", ha="left" if dx > 0 else "right",
                color=INK, fontsize=10, fontweight="bold" if r.NAME in ("Welch", "Gary") else "normal")
for nm, lab, f in (("Tug Frk", "Tug Fork", 0.35), ("Dry Frk", "Dry Fork", 0.5), ("Elkhorn Crk", "Elkhorn Creek", 0.6)):
    s = streams[streams.FULLNAME == nm]
    if len(s):
        g = s.union_all()
        p = (g.geoms[len(g.geoms) // 2] if hasattr(g, "geoms") else g).interpolate(f, normalized=True)
        ax.annotate(lab, (p.x, p.y), xytext=(0, -12), textcoords="offset points", ha="center", color=BLUE, fontsize=9.5, style="italic")
lp = left.geometry.iloc[0].representative_point()
ax.annotate("Left out: Welch, Kimball\nand the federal prison\n(dashed line)", (lp.x, lp.y), xytext=(lp.x - 4000, y1 + 500),
            color=INK_DIM, fontsize=9.5, arrowprops=dict(arrowstyle="-", color=INK_DIM, lw=1))
ax.annotate("McDowell County", (x0 + 1500, y1 - 1500), color=INK_DIM, fontsize=10)
ax.annotate("VIRGINIA", (x1 - 9000, y0 + 1500), color=MUTED, fontsize=9)
ax.annotate("KENTUCKY", (x0 - 1500, y0 + 16000), color=MUTED, fontsize=9)
ins = fig.add_axes([0.04, 0.08, 0.17, 0.2]); wv = st[st.STUSPS == "WV"]
wv.plot(ax=ins, color="#2c3033", lw=0); wv.boundary.plot(ax=ins, color=MUTED, lw=0.6)
c = county.geometry.iloc[0].centroid
ins.plot([c.x], [c.y], marker="o", ms=7, color=MAGENTA, mec=SURFACE); ins.set_axis_off()
ins.annotate("West Virginia", (0.5, -0.06), xycoords="axes fraction", color=INK_DIM, fontsize=9, ha="center")
titleblock(fig, "McDowell County's coal camps",
           "The five census tracts in this story (pink) inside McDowell County, West Virginia. Blue lines are the Tug Fork,\n"
           "Dry Fork and Elkhorn Creek. Gray lines are U.S. and state routes.")
credit(fig, "Source: Census Bureau 2020 tracts and places, TIGER/Line roads and water.")
fig.savefig(ROOT / "posts/spotlight-mcdowell-county/images/00b-locator.png"); plt.close(fig)
print(tr.GEOID.tolist())
