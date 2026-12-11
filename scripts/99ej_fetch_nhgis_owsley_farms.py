"""NHGIS county farm tables for the Owsley County setup paragraph (was it a farm county, and was tobacco its crop?).

1930_cFH  NT2   rural population by farm status
1930_cAg  NT001 farms by year, NT044 farms reporting tobacco, cotton and misc. crops, NT212 farms by type of farm
1940_cPHAE NT16 farm population by urban/rural residence, NT86 total farms
1950_cPHA NT52 total farms
Output: data/raw/nhgis/extract_owsley/ (all U.S. counties)
"""
import io, sys, time, zipfile, requests
from pathlib import Path
sys.path.insert(0, str(Path.home() / ".claude/d4tp-process"))
from d4tp_env import read_env_file
K = read_env_file(Path.home() / ".claude/d4tp-process/.env")["IPUMS_API_KEY"]
H = {"Authorization": K, "Content-Type": "application/json"}
OUT = Path(__file__).resolve().parents[1] / "data/raw/nhgis/extract_owsley"; OUT.mkdir(parents=True, exist_ok=True)
if list(OUT.rglob("*.csv")): sys.exit("NHGIS already extracted")
C = ["county"]
body = {
    "datasets": {
        "1930_cFH": {"dataTables": ["NT2"], "geogLevels": C},
        "1930_cAg": {"dataTables": ["NT001", "NT044", "NT212"], "geogLevels": C},
        "1940_cPHAE": {"dataTables": ["NT16", "NT86"], "geogLevels": C},
        "1950_cPHA": {"dataTables": ["NT52"], "geogLevels": C},
    },
    "dataFormat": "csv_header", "description": "D4TP Owsley: farm population, farms and tobacco farms 1930-1950",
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
print("done", OUT)
