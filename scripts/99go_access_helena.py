"""Getting to school from Elaine (Helena-West Helena and Elaine, R030): road distance from Elaine to the Marvell-Elaine
schools, and the share of households with no vehicle.

1. Road distance: OSRM car route on OpenStreetMap data (router.project-osrm.org), from the former Lucilia Wood Elementary
   School in Elaine (CCD 2008 location, 34.3029, -90.8535) to Marvell-Elaine High School (CCD 2023 location, 34.561539,
   -90.915938). The same route can be opened at openstreetmap.org/directions (engine fossgis_osrm_car). Straight-line
   distance printed for comparison. Same method for Lake View: from the Lake View schools (CCD 2003 location, 34.415211,
   -90.80224, about 0.7 miles from the Census place centroid of Lake View) to Barton Elementary and High School (CCD 2023
   location, 34.552303, -90.76741), the Barton-Lexa district's schools today (district 0502730, now named Barton School
   District). Lake View's two schools report students under Barton-Lexa in fall 2004 and are listed as closed in 2005.
2. No vehicle: ACS 2020-2024 5-year table B25044 (tenure by vehicles available): owner households with no vehicle
   (B25044_003) plus renter households with no vehicle (B25044_010), over all occupied households (B25044_001), for
   tract 05107480600 (the tract around Elaine), Elaine city, Phillips County and the U.S. Margin of error for the share
   uses the Census Bureau's formula for a proportion (with the ratio formula if the proportion formula's term is negative).
Raw responses cached in data/raw/access_helena/.
Output: analysis/spotlight/access_helena.csv (measure, value, moe, note)
"""
import json, math, sys
from pathlib import Path
import requests
sys.path.insert(0, str(Path(__file__).parent))
from common import ROOT, RAW
sys.path.insert(0, str(Path.home() / ".claude/d4tp-process")); from d4tp_env import read_env_file

D = RAW / "access_helena"; D.mkdir(parents=True, exist_ok=True)
ELAINE, MARVELL = (34.3029, -90.8535), (34.561539, -90.915938)
rows = []
def add(m, v, moe="", note=""): rows.append(dict(measure=m, value=v, moe=moe, note=note)); print(m, v, moe, note)

f = D / "osrm_route.json"
if not f.exists():
    u = f"https://router.project-osrm.org/route/v1/driving/{ELAINE[1]},{ELAINE[0]};{MARVELL[1]},{MARVELL[0]}?overview=false"
    import subprocess; subprocess.run(["curl", "-sS", "-o", str(f), u], check=True)  # requests fails the TLS handshake here (LibreSSL)
rt = json.loads(f.read_text())["routes"][0]
add("road_miles_elaine_marvell", round(rt["distance"] / 1609.344, 1), note="OSRM car route, OpenStreetMap")
f2 = D / "osrm_route_lakeview_barton.json"
if not f2.exists():
    u = "https://router.project-osrm.org/route/v1/driving/-90.80224,34.415211;-90.76741,34.552303?overview=false"
    import subprocess; subprocess.run(["curl", "-sS", "-o", str(f2), u], check=True)
add("road_miles_lakeview_barton", round(json.loads(f2.read_text())["routes"][0]["distance"] / 1609.344, 1), note="OSRM car route, OpenStreetMap")
a, b, c, d = map(math.radians, (*ELAINE, *MARVELL))
add("straight_miles_elaine_marvell", round(3958.8 * 2 * math.asin(math.sqrt(math.sin((c - a) / 2) ** 2 + math.cos(a) * math.cos(c) * math.sin((d - b) / 2) ** 2)), 1))

key = read_env_file(Path.home() / ".claude/d4tp-process/.env").get("CENSUS_API_KEY", "")
V = "NAME,B25044_001E,B25044_001M,B25044_003E,B25044_003M,B25044_010E,B25044_010M"
for tag, geo in (("tract_480600", {"for": "tract:480600", "in": "state:05 county:107"}),
                 ("elaine_city", {"for": "place:*", "in": "state:05"}),
                 ("phillips_county", {"for": "county:107", "in": "state:05"}), ("us", {"for": "us:1"})):
    f = D / f"b25044_{tag}.json"
    if not f.exists():
        r = requests.get("https://api.census.gov/data/2024/acs/acs5", params={"get": V, **geo, "key": key}, timeout=60)
        r.raise_for_status(); f.write_text(r.text)
    j = json.loads(f.read_text()); h = j[0]
    rec = [dict(zip(h, x)) for x in j[1:] if tag != "elaine_city" or x[0] == "Elaine city, Arkansas"][0]
    n, nm = float(rec["B25044_001E"]), float(rec["B25044_001M"])
    k = float(rec["B25044_003E"]) + float(rec["B25044_010E"]); km = math.hypot(float(rec["B25044_003M"]), float(rec["B25044_010M"]))
    p = k / n; term = km ** 2 - p ** 2 * nm ** 2
    moe = math.sqrt(term if term >= 0 else km ** 2 + p ** 2 * nm ** 2) / n
    add(f"no_vehicle_pct_{tag}", round(100 * p, 1), round(100 * moe, 1), f"{int(k)} of {int(n)} households, {rec['NAME']}")

import pandas as pd
pd.DataFrame(rows).to_csv(ROOT / "analysis/spotlight/access_helena.csv", index=False)
