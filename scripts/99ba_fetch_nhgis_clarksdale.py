"""NHGIS county tables for the Clarksdale (Coahoma County, MS) story: population by race 1900-2020 and farms,
farm tenure, croppers and cotton, 1900-1950, and value of crops sold (1929, 1949).

Decennial county tables (1900_cPHAM, 1910_cPHA, 1920_cPHAM, 1930_cPAE, 1930_cAg, 1935_cAg, 1940_cPHAE, 1950_cPHA,
1960_cPop) plus NHGIS time series B18 (persons by race) and A00 (total population) for 1970-2020.
Output: data/raw/nhgis/extract_clarksdale/

Also downloads, if missing: BEA CAINC45, CAEMP25S and CAEMP25N zips (apps.bea.gov/regional/zip) and CPI-U (FRED
CPIAUCNS) to data/raw/bea/; BLS QCEW annual county files for Coahoma County, 2014-2024, to data/raw/qcew/coahoma/;
TIGER/Line Coahoma roads (2024), area water (2023), U.S. rail lines (2024) and the Mississippi place file (2020).
"""
import io, sys, time, zipfile, requests
from pathlib import Path
sys.path.insert(0, str(Path.home() / ".claude/d4tp-process"))
from d4tp_env import read_env_file
K = read_env_file(Path.home() / ".claude/d4tp-process/.env")["IPUMS_API_KEY"]
H = {"Authorization": K, "Content-Type": "application/json"}
OUT = Path(__file__).resolve().parents[1] / "data/raw/nhgis/extract_clarksdale"; OUT.mkdir(parents=True, exist_ok=True)
RAW = OUT.parents[1]
UA = {"User-Agent": "Mozilla/5.0 (research)"}
other = {**{RAW / "bea" / f"{t}.zip": f"https://apps.bea.gov/regional/zip/{t}.zip" for t in ("CAINC45", "CAEMP25S", "CAEMP25N")},
         RAW / "bea" / "cpi.csv": "https://fred.stlouisfed.org/graph/fredgraph.csv?id=CPIAUCNS",
         **{RAW / "qcew" / "coahoma" / f"{y}.csv": f"https://data.bls.gov/cew/data/api/{y}/a/area/28027.csv" for y in range(2014, 2025)},
         RAW / "tiger" / "roads" / "tl_2024_28027_roads.zip": "https://www2.census.gov/geo/tiger/TIGER2024/ROADS/tl_2024_28027_roads.zip",
         RAW / "tiger" / "water" / "tl_2023_28027_areawater.zip": "https://www2.census.gov/geo/tiger/TIGER2023/AREAWATER/tl_2023_28027_areawater.zip",
         RAW / "tiger" / "rails" / "tl_2024_us_rails.zip": "https://www2.census.gov/geo/tiger/TIGER2024/RAILS/tl_2024_us_rails.zip",
         RAW / "tiger" / "place" / "cb_2020_28_place_500k.zip": "https://www2.census.gov/geo/tiger/GENZ2020/shp/cb_2020_28_place_500k.zip"}
for dest, url in other.items():
    if dest.exists() and dest.stat().st_size > 0: continue
    dest.parent.mkdir(parents=True, exist_ok=True)
    rr = requests.get(url, headers=UA, timeout=600); rr.raise_for_status(); dest.write_bytes(rr.content); print("got", dest.name, flush=True)
if list(OUT.rglob("*.csv")): sys.exit("NHGIS already extracted")
C = ["county"]
body = {
    "datasets": {
        "1900_cPHAM": {"dataTables": ["NT1", "NT7", "NT50", "NT51"], "geogLevels": C},
        "1910_cPHA": {"dataTables": ["NT11", "NT48", "NT52"], "geogLevels": C},
        "1920_cPHAM": {"dataTables": ["NT1", "NT5", "NT44", "NT55", "NT60"], "geogLevels": C},
        "1930_cPAE": {"dataTables": ["NT1", "NT5", "NT59", "NT67", "NT68"], "geogLevels": C},
        "1930_cAg": {"dataTables": ["NT002", "NT045", "NT096"], "geogLevels": C},
        "1935_cAg": {"dataTables": ["NT002", "NT004", "NT018", "NT033"], "geogLevels": C},
        "1940_cPHAE": {"dataTables": ["NT1", "NT6", "NT86", "NT87", "NT92", "NT93"], "geogLevels": C},
        "1950_cPHA": {"dataTables": ["NT6", "NT50", "NT51", "NT73", "NT76", "NT77", "NT78A", "NT78B", "NT79"], "geogLevels": C},
        "1960_cPop": {"dataTables": ["NT1", "NT13"], "geogLevels": C},
    },
    "timeSeriesTables": {"B18": {"geogLevels": C}, "A00": {"geogLevels": C}},
    "timeSeriesTableLayout": "time_by_column_layout",
    "dataFormat": "csv_header", "description": "D4TP Clarksdale: county race 1900-2020, farms and tenure 1900-1950",
}
r = requests.post("https://api.ipums.org/extracts?collection=nhgis&version=2", headers=H, json=body, timeout=120)
if r.status_code >= 300: sys.exit(f"{r.status_code} {r.text[:1500]}")
n = r.json()["number"]; print("extract", n, flush=True)
while True:
    s = requests.get(f"https://api.ipums.org/extracts/{n}?collection=nhgis&version=2", headers=H, timeout=120).json()
    if s["status"] == "completed": break
    if s["status"] in ("failed", "canceled"): sys.exit(str(s)[:1500])
    time.sleep(20)
z = requests.get(s["downloadLinks"]["tableData"]["url"], headers=H, timeout=900); z.raise_for_status()
zipfile.ZipFile(io.BytesIO(z.content)).extractall(OUT)
for inner in list(OUT.rglob("*.zip")): zipfile.ZipFile(inner).extractall(inner.parent)
print("done", sorted(p.name for p in OUT.rglob("*") if p.is_file()))
