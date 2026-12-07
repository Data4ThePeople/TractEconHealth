"""Clarksville, Texas story-first charts and locator map (2026-12-06). Inputs from scripts/99cb_analysis_clarksville.py.

00b-locator.png       the two tracts, the city, Red River County, U.S. 82, and the drive to Paris Regional Health
05-who-stayed.png     city of Clarksville, white and Black residents, 1980-2020
06-child-poverty.png  share of school-age children in poverty, Clarksville ISD and U.S., 1995-2024 (SAIPE)
"""
import json, sys
from pathlib import Path
import geopandas as gpd, pandas as pd, matplotlib.pyplot as plt
from shapely.geometry import LineString, Point, box
sys.path.insert(0, str(Path(__file__).parent))
from common import ROOT, RAW
from plot_style import use_house_style, titleblock, credit, INK, INK_DIM, GRID, BLUE, MAGENTA, YELLOW, SURFACE, MUTED

use_house_style(); OUT = ROOT / "posts/spotlight-clarksville-texas/images"; A = ROOT / "analysis/spotlight"; C = RAW / "clarksville"


def style(a):
    a.grid(axis="y", color=GRID, linewidth=0.6); a.tick_params(length=0)
    for sp in ("left", "bottom"): a.spines[sp].set_color(GRID)


# 05: who stayed in town
R = pd.read_csv(A / "race_city_clarksville.csv").set_index("year")
fig, ax = plt.subplots(figsize=(10, 6.2)); fig.subplots_adjust(left=0.09, right=0.84, top=0.73, bottom=0.12)
for col, c, nm in (("white", YELLOW, "White residents"), ("black", BLUE, "Black residents")):
    s = R[col]; o = R["black" if col == "white" else "white"]
    ax.plot(s.index, s.values, color=c, lw=2, marker="o", ms=7, mec=SURFACE, mew=2)
    for y in s.index:
        ax.annotate(f"{s[y]:,.0f}", (y, s[y]), xytext=(0, 9 if s[y] > o[y] else -17), textcoords="offset points",
                    ha="center", color=INK, fontsize=9.5)
    ax.annotate(nm, (2020, s[2020]), xytext=(26, 7 if s[2020] > o[2020] else -7), textcoords="offset points", va="center", color=c, fontsize=10.5, annotation_clip=False)
ax.set_xlim(1975, 2025); ax.set_ylim(0, 3600); ax.set_xticks(R.index)
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:,.0f}")); style(ax)
wd = 100 * (1 - R.white[2020] / R.white[1980]); bd = 100 * (1 - R.black[2020] / R.black[1980])
titleblock(fig, f"Clarksville's white population fell {wd:.0f}% after 1980. Its Black population fell {bd:.0f}%.",
           "People living in the city of Clarksville in each census, 1980 to 2020, by race. From 2000 on, counts are for people\n"
           "who listed one race.")
credit(fig, "Source: Census Bureau, 1980 and 1990 census place tables via NHGIS (IPUMS); 2000 and 2010 Summary File 1;\n2020 redistricting data.")
fig.savefig(OUT / "05-who-stayed.png"); plt.close(fig)

# 06: child poverty
P = pd.read_csv(A / "child_poverty_clarksville.csv").set_index("year")
fig, ax = plt.subplots(figsize=(10, 6)); fig.subplots_adjust(left=0.09, right=0.8, top=0.73, bottom=0.12)
for col, c, nm in (("isd_child_pct", BLUE, "Clarksville\nschool district"), ("us_child_pct", INK_DIM, "United States")):
    s = P[col]; ax.plot(s.index, s.values, color=c, lw=2)
    pts = sorted({s.index[0], s.index[-1]} | ({int(s.idxmin()), int(s.idxmax())} if col == "isd_child_pct" else set()))
    for y in pts:
        ax.plot(y, s[y], marker="o", ms=6, color=c, mec=SURFACE, mew=1.5)
        below = col == "isd_child_pct" and y in (int(s.idxmin()), 2024)
        ax.annotate(f"{s[y]:.1f}%\n{y}" if col == "isd_child_pct" else f"{s[y]:.1f}%", (y, s[y]), xytext=(0, -30 if below else 9),
                    textcoords="offset points", ha="center", color=INK, fontsize=9)
    ax.annotate(nm, (2024, s[2024]), xytext=(12, 0), textcoords="offset points", va="center", color=c, fontsize=10.5, annotation_clip=False)
ax.set_xlim(1993, 2026); ax.set_ylim(0, 45); ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:.0f}%")); style(ax)
titleblock(fig, "About 1 in 3 school-age children in the Clarksville district are poor, year after year",
           "Share of children ages 5 to 17 in families below the poverty line, 1995 to 2024. Census Bureau model estimates\n"
           "that combine survey, tax and food aid records. Labels show the first and last years and the district's high and low.")
credit(fig, "Source: Census Bureau, Small Area Income and Poverty Estimates (SAIPE), school districts and nation.")
fig.savefig(OUT / "06-child-poverty.png"); plt.close(fig)

# 00b: locator map with the drive to Paris
CRS = "EPSG:32615"
T20 = pd.read_csv(A / "final_sets.csv", dtype={"tracts": str}).set_index("cand_id").loc["M014"].tracts.split(";")
alltr = gpd.read_file(RAW / "tiger" / "cb_2020_us_tract_500k.shp")
rr = alltr[alltr.GEOID.str.startswith("48387")].to_crs(CRS); county = rr.dissolve()
lamar = alltr[alltr.GEOID.str.startswith("48277")].to_crs(CRS).dissolve()
tr = rr[rr.GEOID.isin(T20)]; assert len(tr) == 2
places = gpd.read_file(f"zip://{RAW / 'tiger' / 'place' / 'cb_2020_48_place_500k.zip'}").to_crs(CRS)
city = places[places.NAME == "Clarksville"]; paris = places[places.NAME == "Paris"]
st = gpd.read_file(f"zip://{RAW / 'tiger' / 'cb_2020_us_state_500k.zip'}").to_crs(CRS)
rd = gpd.read_file(f"zip://{RAW / 'tiger' / 'roads' / 'tl_2024_48387_roads.zip'}")
rd = rd[rd.FULLNAME.fillna("").str.match(r"^US Hwy 82")].to_crs(CRS)
route = json.load(open(C / "osrm_route_paris.json"))["routes"][0]
rl = gpd.GeoSeries([LineString(route["geometry"]["coordinates"])], crs="EPSG:4326").to_crs(CRS)
geo = lambda f: json.load(open(C / f))["result"]["addressMatches"][0]["coordinates"]
hp = gpd.GeoSeries([Point(geo("geocode_paris_regional.json")["x"], geo("geocode_paris_regional.json")["y"])], crs="EPSG:4326").to_crs(CRS).iloc[0]
ch = gpd.GeoSeries([Point(geo("geocode_courthouse.json")["x"], geo("geocode_courthouse.json")["y"])], crs="EPSG:4326").to_crs(CRS).iloc[0]
D = pd.read_csv(A / "er_drive_clarksville.csv").iloc[0]
x0, y0, x1, y1 = county.union(lamar).total_bounds
x0 = hp.x - 12000; frame = box(x0, y0 - 3000, x1 + 3000, y1 + 3000)
fig = plt.figure(figsize=(11, 7.6)); ax = fig.add_axes([0.02, 0.07, 0.96, 0.72])
lamar.clip(frame).plot(ax=ax, color="#202325", lw=0); lamar.boundary.clip(frame).plot(ax=ax, color=GRID, lw=1)
county.plot(ax=ax, color="#24282b", lw=0); county.boundary.plot(ax=ax, color=MUTED, lw=1)
tr.plot(ax=ax, color=MAGENTA, alpha=0.45, lw=0); tr.dissolve().boundary.plot(ax=ax, color=MAGENTA, lw=2)
city.boundary.plot(ax=ax, color=INK, lw=1, linestyle="--"); paris.boundary.plot(ax=ax, color=INK_DIM, lw=0.8, linestyle="--")
rd.plot(ax=ax, color=INK_DIM, lw=1.2)
rl.plot(ax=ax, color=YELLOW, lw=2.4)
ax.plot([hp.x], [hp.y], marker="P", ms=13, color=YELLOW, mec=SURFACE, mew=1.5)
ax.plot([ch.x], [ch.y], marker="o", ms=7, color=INK, mec=SURFACE, mew=1.5)
ax.annotate("Paris Regional Health\n(nearest emergency room we found)", (hp.x, hp.y), xytext=(-4, 58), textcoords="offset points", ha="center", color=INK, fontsize=10, fontweight="bold")
ax.annotate("Clarksville\n(dashed line)", (ch.x, ch.y), xytext=(60, -70), textcoords="offset points", ha="left", color=INK, fontsize=10.5, fontweight="bold",
            arrowprops=dict(arrowstyle="-", color=INK_DIM, lw=1))
mid = rl.iloc[0].interpolate(0.5, normalized=True)
ax.annotate(f"{D.miles:.0f} miles, about {D.minutes:.0f} minutes by car", (mid.x, mid.y), xytext=(-150, -36), textcoords="offset points", ha="center", color=YELLOW, fontsize=10.5)
cx = county.union_all().representative_point()
ax.annotate("Red River County", (x1 - 4000, y0 + 3000), ha="right", color=INK_DIM, fontsize=10)
lb = lamar.clip(frame).union_all().representative_point()
ax.annotate("Lamar County", (hp.x - 2000, y0 + 3000), ha="left", color=INK_DIM, fontsize=10)
seg = rd.union_all()
p82 = seg.interpolate(0.85, normalized=True) if not seg.is_empty else None
if p82 is not None: ax.annotate("U.S. 82", (p82.x, p82.y), xytext=(0, -16), textcoords="offset points", color=INK_DIM, fontsize=9)
ax.set_xlim(frame.bounds[0], frame.bounds[2]); ax.set_ylim(frame.bounds[1], frame.bounds[3]); ax.set_axis_off(); ax.set_aspect("equal")
ins = fig.add_axes([0.83, 0.6, 0.14, 0.2]); tx = st[st.STUSPS == "TX"]
tx.plot(ax=ins, color="#2c3033", lw=0); tx.boundary.plot(ax=ins, color=MUTED, lw=0.6)
ins.plot([ch.x], [ch.y], marker="o", ms=6, color=MAGENTA, mec=SURFACE); ins.set_axis_off()
ins.annotate("Texas", (0.5, -0.08), xycoords="axes fraction", color=INK_DIM, fontsize=9, ha="center")
titleblock(fig, "Clarksville and the drive to an emergency room",
           "The two census tracts in this story (pink) in Red River County. The yellow line is the driving route, mostly on U.S. 82,\n"
           "from the county courthouse in Clarksville to Paris Regional Health, the nearest open emergency room we could confirm.")
credit(fig, "Source: Census Bureau 2020 tracts and places, TIGER/Line roads, Census geocoder; route from OSRM (OpenStreetMap data).")
fig.savefig(OUT / "00b-locator.png"); plt.close(fig)
print("done")
