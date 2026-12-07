"""Raw data for the Clarksville, Texas story-first analyses (M014, Red River County, FIPS 48387). 2026-12-06.

Downloads, if missing, to data/raw/clarksville/ (and TIGER files to data/raw/tiger/):
  - NHGIS 1980 STF1 (NT1A persons, NT7 race) and 1990 STF1 (NP1, NP6 race), place level -> data/raw/nhgis/extract_clarksville/
  - Census SAIPE: school district (Clarksville ISD, LEA 4814190) child poverty and county and U.S. all-ages poverty,
    every year available -> saipe_sd.json, saipe_county.json, saipe_us.json
  - Census API: city of Clarksville (place 15160) race counts 2000, 2010, 2020; tract poverty, SNAP and
    insurance for adults 19-64 (ACS 2020-2024 5-year: B27010 uninsured, C27007 Medicaid); 2010 and 2020 group quarters by tract -> api_*.json
  - USALEEP Texas abridged life tables by tract, 2010-2015 (TX_B.CSV) -> data/raw/usaleep/
  - HUD Public Housing Developments (ArcGIS open data) for Red River County -> hud_public_housing.json
  - Census geocoder: Red River County Courthouse (400 N Walnut St) -> geocode_courthouse.json; OSRM demo server
    driving route from the courthouse to Paris Regional Health -> osrm_route_paris.json
  - Census geocoder: Paris Regional Health, 865 Deshong Dr, Paris, TX -> geocode_paris_regional.json
  - TIGER/Line 2024 roads for Red River County, Texas place file (2020), Texas area water not needed.
"""
import io, json, sys, time, zipfile, requests
from pathlib import Path
sys.path.insert(0, str(Path.home() / ".claude/d4tp-process"))
from d4tp_env import read_env_file
ENV = read_env_file(Path.home() / ".claude/d4tp-process/.env")
ROOT = Path(__file__).resolve().parents[1]; RAW = ROOT / "data/raw"; OUT = RAW / "clarksville"; OUT.mkdir(parents=True, exist_ok=True)
UA = {"User-Agent": "Mozilla/5.0 (research)"}
CK = ENV.get("CENSUS_API_KEY", "")


def save(dest, url, js=False, params=None):
    if dest.exists() and dest.stat().st_size > 0: return
    dest.parent.mkdir(parents=True, exist_ok=True)
    r = requests.get(url, headers=UA, params=params, timeout=600)
    if r.status_code >= 300: sys.exit(f"{r.status_code} for {dest.name}: {r.text[:300]}")
    dest.write_bytes(r.content); print("got", dest.name, flush=True)


def census(dest, url):
    save(dest, url + (f"&key={CK}" if CK else ""))


# ---- simple files
save(RAW / "usaleep" / "TX_B.CSV", "https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Datasets/NVSS/USALEEP/CSV/TX_B.CSV")
save(RAW / "usaleep" / "TX_A.CSV", "https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Datasets/NVSS/USALEEP/CSV/TX_A.CSV")
save(RAW / "tiger" / "roads" / "tl_2024_48387_roads.zip", "https://www2.census.gov/geo/tiger/TIGER2024/ROADS/tl_2024_48387_roads.zip")
save(RAW / "tiger" / "place" / "cb_2020_48_place_500k.zip", "https://www2.census.gov/geo/tiger/GENZ2020/shp/cb_2020_48_place_500k.zip")
# Paris Regional Health (nearest open ER checked on its own site) geocoded with the Census geocoder
save(OUT / "geocode_paris_regional.json", "https://geocoding.geo.census.gov/geocoder/locations/onelineaddress",
     params={"address": "865 Deshong Dr, Paris, TX 75460", "benchmark": "Public_AR_Current", "format": "json"})

# Red River County Courthouse (start point for the drive) and the driving route to Paris Regional Health (OSRM)
save(OUT / "geocode_courthouse.json", "https://geocoding.geo.census.gov/geocoder/locations/onelineaddress",
     params={"address": "400 N Walnut St, Clarksville, TX 75426", "benchmark": "Public_AR_Current", "format": "json"})
_a = json.load(open(OUT / "geocode_courthouse.json"))["result"]["addressMatches"][0]["coordinates"]
_b = json.load(open(OUT / "geocode_paris_regional.json"))["result"]["addressMatches"][0]["coordinates"]
if not (OUT / "osrm_route_paris.json").exists():  # curl: the venv's LibreSSL fails the OSRM handshake
    import subprocess
    subprocess.run(["curl", "-s", "-o", str(OUT / "osrm_route_paris.json"),
                    f"https://router.project-osrm.org/route/v1/driving/{_a['x']},{_a['y']};{_b['x']},{_b['y']}?overview=full&geometries=geojson"], check=True)

# ---- Census API
census(OUT / "api_sd_saipe.json", "https://api.census.gov/data/timeseries/poverty/saipe/schdist?get=SD_NAME,SAEPOVRAT5_17RV_PT,SAEPOV5_17RV_PT&for=school%20district%20(unified):14190&in=state:48&time=from+1995")
census(OUT / "api_county_saipe.json", "https://api.census.gov/data/timeseries/poverty/saipe?get=NAME,SAEPOVRTALL_PT,SAEPOVRT5_17R_PT&for=county:387&in=state:48&time=from+1995")
census(OUT / "api_us_saipe.json", "https://api.census.gov/data/timeseries/poverty/saipe?get=NAME,SAEPOVRTALL_PT,SAEPOVRT5_17R_PT&for=us:*&time=from+1995")
census(OUT / "api_place_2000.json", "https://api.census.gov/data/2000/dec/sf1?get=NAME,P003001,P003003,P003004&for=place:15160&in=state:48")
census(OUT / "api_place_2010.json", "https://api.census.gov/data/2010/dec/sf1?get=NAME,P003001,P003002,P003003&for=place:15160&in=state:48")
census(OUT / "api_place_2020.json", "https://api.census.gov/data/2020/dec/pl?get=NAME,P1_001N,P1_003N,P1_004N&for=place:15160&in=state:48")
census(OUT / "api_gq_2010.json", "https://api.census.gov/data/2010/dec/sf1?get=NAME,P001001,P042001,P042005&for=tract:*&in=state:48+county:387")
census(OUT / "api_gq_2020.json", "https://api.census.gov/data/2020/dec/dhc?get=NAME,P1_001N,P18_001N,P18_005N&for=tract:*&in=state:48+county:387")
acs = "https://api.census.gov/data/2024/acs/acs5?get=NAME,B17001_001E,B17001_001M,B17001_002E,B17001_002M,B22003_001E,B22003_002E"
census(OUT / "api_acs_tract.json", acs + "&for=tract:950501,950502&in=state:48+county:387")
ins = ("https://api.census.gov/data/2024/acs/acs5?get=NAME,B27010_018E,B27010_033E,B27010_034E,B27010_050E,"
       "C27007_006E,C27007_007E,C27007_016E,C27007_017E")
for g, q in (("tract", "&for=tract:950501,950502&in=state:48+county:387"), ("county", "&for=county:387&in=state:48"),
             ("state", "&for=state:48"), ("us", "&for=us:1")):
    census(OUT / f"api_ins_{g}.json", ins + q)

# ---- HUD Public Housing Developments (HUD eGIS open data)
hud = "https://services.arcgis.com/VTyQ9soqVukalItT/arcgis/rest/services/Public_Housing_Developments/FeatureServer/0/query"
save(OUT / "hud_public_housing.json", hud, params={"where": "STD_ST='TX' AND CURCNTY='387'", "outFields": "*", "f": "json"})

# ---- NHGIS place time series
NH = RAW / "nhgis" / "extract_clarksville"
if not list(NH.rglob("*.csv")):
    NH.mkdir(parents=True, exist_ok=True)
    H = {"Authorization": ENV["IPUMS_API_KEY"], "Content-Type": "application/json"}
    body = {"datasets": {"1980_STF1": {"dataTables": ["NT1A", "NT7"], "geogLevels": ["place"]},
                         "1990_STF1": {"dataTables": ["NP1", "NP6"], "geogLevels": ["place"]}},
            "dataFormat": "csv_header", "description": "D4TP Clarksville TX: place race 1980 and 1990"}
    r = requests.post("https://api.ipums.org/extracts?collection=nhgis&version=2", headers=H, json=body, timeout=120)
    if r.status_code >= 300: sys.exit(f"{r.status_code} {r.text[:1500]}")
    n = r.json()["number"]; print("extract", n, flush=True)
    while True:
        s = requests.get(f"https://api.ipums.org/extracts/{n}?collection=nhgis&version=2", headers=H, timeout=120).json()
        if s["status"] == "completed": break
        if s["status"] in ("failed", "canceled"): sys.exit(str(s)[:1500])
        time.sleep(20)
    z = requests.get(s["downloadLinks"]["tableData"]["url"], headers=H, timeout=900); z.raise_for_status()
    zipfile.ZipFile(io.BytesIO(z.content)).extractall(NH)
    for inner in list(NH.rglob("*.zip")): zipfile.ZipFile(inner).extractall(inner.parent)
print("done")
