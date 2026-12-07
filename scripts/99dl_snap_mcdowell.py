"""McDowell County, WV (R007): SNAP-authorized grocery stores, now and over time (2026-12-07).

Inputs (downloaded if missing; run with `.venv/bin/python -I scripts/99dl_snap_mcdowell.py`):
- USDA FNS Historical SNAP Retailer Locator Data 2005-2025
  (https://www.fns.usda.gov/sites/default/files/resource-files/snap-retailer-locator-data2005-2025.zip,
  page dated February 19, 2026; records run through 2025-12-31). One row per authorization spell with
  store type, address, lat/lon, authorization date and end date. Blank end date = still authorized at file date.
- USDA FNS live SNAP Retailer Locator (ArcGIS FeatureServer snap_retailer_location_data), McDowell County query,
  saved to data/raw/snap/snap_live_mcdowell.json. Currently authorized stores only. Its store types are collapsed
  ("Grocery Store" covers Large, Medium and Small Grocery; "Other" covers Combination Grocery/Other, e.g. dollar stores).
- 2020 census tracts (cb_2020_us_tract_500k; all WV tracts, so a store FNS lists in McDowell whose point falls just
  across the line, like Salyers Family Market, gets its actual tract) and WV places (cb_2020_54_place_500k) from data/raw/tiger.

Full grocery = FNS store type Supermarket, Super Store or Large Grocery Store. Medium Grocery Store reported separately.
"on_jul1_Y" = authorized on July 1 of Y (a point in time; avoids counting a closed store and its successor twice).
"Active in year Y" = authorized on any day of Y (authorization date <= Dec 31 and end date blank or >= Jan 1).
Stores are counted once per Record ID (a store re-authorized under the same ID counts once).

Outputs: analysis/spotlight/snap_mcdowell.csv (store records, with tract and activity flags),
analysis/spotlight/snap_mcdowell_summary.csv (counts), printed distance table for towns.
"""
import io, json, sys, zipfile
from pathlib import Path
import geopandas as gpd, pandas as pd, requests
sys.path.insert(0, str(Path(__file__).parent))
from common import ROOT, RAW

A = ROOT / "analysis/spotlight"; S = RAW / "snap"; S.mkdir(parents=True, exist_ok=True)
HIST_URL = "https://www.fns.usda.gov/sites/default/files/resource-files/snap-retailer-locator-data2005-2025.zip"
LIVE_URL = ("https://services1.arcgis.com/RLQu0rK7h4kbsBq5/arcgis/rest/services/"
            "snap_retailer_location_data/FeatureServer/0/query")
FULL = ["Supermarket", "Super Store", "Large Grocery Store"]
YEARS = [2005, 2010, 2015, 2016, 2017, 2020, 2025]
T = pd.read_csv(A / "final_sets.csv", dtype={"tracts": str}).set_index("cand_id").loc["R007"].tracts.split(";")

# ---- downloads
hz = S / "snap-retailer-locator-data2005-2025.zip"
if not hz.exists():
    r = requests.get(HIST_URL, timeout=300); r.raise_for_status(); hz.write_bytes(r.content)
lj = S / "snap_live_mcdowell.json"
if not lj.exists():
    r = requests.get(LIVE_URL, params={"where": "State='WV' AND County LIKE 'MCDOWELL%'", "outFields": "*",
                                       "outSR": 4326, "f": "json"}, timeout=120)
    r.raise_for_status(); lj.write_text(r.text)

# ---- historical file
z = zipfile.ZipFile(hz)
H = pd.read_csv(z.open(z.namelist()[0]), dtype=str, encoding="latin-1")
H.columns = [c.replace("﻿", "").replace("ï»¿", "") for c in H.columns]
for c in ["Authorization Date", "End Date"]:
    H[c.split()[0].lower()] = pd.to_datetime(H[c], errors="coerce", format="%m/%d/%Y")
FILE_END = max(H.authorization.max(), H.end.max())
H["lat"] = pd.to_numeric(H.Latitude, errors="coerce"); H["lon"] = pd.to_numeric(H.Longitude, errors="coerce")
H.loc[(H.lat == 0) | (H.lon == 0), ["lat", "lon"]] = None
m = H[(H.State == "WV") & (H.County.str.upper().str.strip() == "MCDOWELL")].copy()
# fill missing coordinates from another record at the same street address (GRANTS III, 11386 Main St, War)
m["street"] = (m["Street Number"].fillna("") + " " + m["Street Name"].fillna("")).str.upper().str.replace(r"\bNORTH\b|\bSTREET\b|\bST\b", "", regex=True).str.split().str.join(" ")
for i in m.index[m.lat.isna()]:
    same = m[(m.street == m.at[i, "street"]) & m.lat.notna()]
    if len(same): m.loc[i, ["lat", "lon"]] = same.iloc[0][["lat", "lon"]].values

# ---- live file
L = pd.DataFrame([f["attributes"] for f in json.loads(lj.read_text())["features"]])
LIVE_IDS = set(L.Record_ID.astype(str))
m["live_2026_12"] = m["Record ID"].isin(LIVE_IDS)
m["live_store_type"] = m["Record ID"].map(L.set_index(L.Record_ID.astype(str)).Store_Type)
# live stores not in the historical file (new authorizations in 2026)
new = L[~L.Record_ID.astype(str).isin(set(m["Record ID"]))]
newrows = pd.DataFrame({"Record ID": new.Record_ID.astype(str), "Store Name": new.Store_Name, "Store Type": "(live only) " + new.Store_Type,
                        "Street Name": new.Store_Street_Address, "City": new.City, "lat": new.Latitude, "lon": new.Longitude,
                        "live_2026_12": True, "live_store_type": new.Store_Type})
m = pd.concat([m, newrows], ignore_index=True)

# ---- tracts
tr = gpd.read_file(RAW / "tiger/cb_2020_us_tract_500k.shp").query("STATEFP == '54'")[["GEOID", "geometry"]]
g = gpd.GeoDataFrame(m, geometry=gpd.points_from_xy(m.lon, m.lat), crs=4326).to_crs(tr.crs)
g = gpd.sjoin(g, tr, how="left", predicate="within").drop(columns="index_right").rename(columns={"GEOID": "tract2020"})
g["in_story_tracts"] = g.tract2020.isin(T)
g["active_end2025"] = g.authorization.notna() & g.end.isna()
for y in YEARS:
    g[f"active_{y}"] = (g.authorization <= pd.Timestamp(y, 12, 31)) & (g.end.isna() | (g.end >= pd.Timestamp(y, 1, 1)))
    g[f"on_jul1_{y}"] = (g.authorization <= pd.Timestamp(y, 7, 1)) & (g.end.isna() | (g.end > pd.Timestamp(y, 7, 1)))
g["full_grocery"] = g["Store Type"].isin(FULL)

cols = (["Record ID", "Store Name", "Store Type", "Street Number", "Street Name", "City", "Zip Code", "lat", "lon",
         "Authorization Date", "End Date", "tract2020", "in_story_tracts", "full_grocery"]
        + [f"active_{y}" for y in YEARS] + [f"on_jul1_{y}" for y in YEARS] + ["active_end2025", "live_2026_12", "live_store_type"])
out = g[cols].sort_values(["full_grocery", "Store Type", "City", "Store Name"], ascending=[False, True, True, True])
out.to_csv(A / "snap_mcdowell.csv", index=False)

# ---- summary counts
rows = []
def add(measure, area, sel, store_type):
    rows.append(dict(measure=measure, area=area, store_type=store_type, n=int(g.loc[sel, "Record ID"].nunique())))
for area, asel in (("McDowell County", g.index == g.index), ("Story tracts (R007)", g.in_story_tracts)):
    for st in sorted(g["Store Type"].dropna().unique()):
        add("authorized_end2025_by_type", area, asel & g.active_end2025 & (g["Store Type"] == st), st)
    for st in sorted(L.Store_Type.unique()):
        add("authorized_live_2026_12_by_live_type", area, asel & g.live_2026_12 & (g.live_store_type == st), st)
    for y in YEARS:
        add(f"active_{y}", area, asel & g[f"active_{y}"] & g.full_grocery, "Full grocery (Supermarket/Super Store/Large Grocery)")
        add(f"active_{y}", area, asel & g[f"active_{y}"] & (g["Store Type"] == "Medium Grocery Store"), "Medium Grocery Store")
        add(f"on_jul1_{y}", area, asel & g[f"on_jul1_{y}"] & g.full_grocery, "Full grocery (Supermarket/Super Store/Large Grocery)")
        add(f"on_jul1_{y}", area, asel & g[f"on_jul1_{y}"] & (g["Store Type"] == "Medium Grocery Store"), "Medium Grocery Store")
    add("active_end2025", area, asel & g.active_end2025 & g.full_grocery, "Full grocery (Supermarket/Super Store/Large Grocery)")
    add("active_end2025", area, asel & g.active_end2025 & (g["Store Type"] == "Medium Grocery Store"), "Medium Grocery Store")
    add("live_2026_12", area, asel & g.live_2026_12 & g.full_grocery, "Full grocery (Supermarket/Super Store/Large Grocery; type from historical file)")
    add("live_2026_12", area, asel & g.live_2026_12 & (g["Store Type"] == "Medium Grocery Store"), "Medium Grocery Store (type from historical file)")
summ = pd.DataFrame(rows); summ = summ[summ.n > 0]
summ.to_csv(A / "snap_mcdowell_summary.csv", index=False)

pd.set_option("display.width", 250); pd.set_option("display.max_rows", 300)
print("historical file end:", FILE_END.date(), "| live layer records:", len(L), "| live-only:", len(new))
print(summ.to_string(index=False))
print(out[out.full_grocery | (out["Store Type"] == "Medium Grocery Store")][
    ["Store Name", "Store Type", "City", "Authorization Date", "End Date", "tract2020", "in_story_tracts", "live_2026_12"]].to_string(index=False))
print("story tracts:", T)

# ---- distance context: towns to nearest currently authorized full grocery (any state, historical file, no end date)
near = H[H["Store Type"].isin(FULL) & H.end.isna() & H.State.isin(["WV", "VA", "KY"]) & H.lat.notna()]
near = gpd.GeoDataFrame(near, geometry=gpd.points_from_xy(near.lon, near.lat), crs=4326).to_crs(5070)
pl = gpd.read_file(f"zip://{RAW / 'tiger/place/cb_2020_54_place_500k.zip'}")
cty = gpd.read_file(f"zip://{RAW / 'tiger/cb_2020_us_county_500k.zip'}").query("GEOID == '54047'").to_crs(pl.crs)
pl = pl[pl.representative_point().within(cty.geometry.iloc[0])].to_crs(5070)
pl["pt"] = pl.representative_point()
d = []
for _, p in pl.iterrows():
    dist = near.distance(p.pt); j = dist.idxmin()
    d.append(dict(town=p.NAME, nearest=near.at[j, "Store Name"], city=near.at[j, "City"], state=near.at[j, "State"],
                  type=near.at[j, "Store Type"], miles_straight=round(dist[j] / 1609.34, 1)))
print(pd.DataFrame(d).sort_values("miles_straight", ascending=False).to_string(index=False))
