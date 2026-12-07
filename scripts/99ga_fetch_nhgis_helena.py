"""NHGIS county farm tables by race and tenure for the Helena-West Helena and Elaine story (Phillips County, AR):
1910, 1920 and 1925 Censuses of Agriculture. The 1900, 1930 and 1935 tables are already in data/raw/nhgis/extract_clarksdale.

1910_cAg NT3 (farms by race and nativity of farmer), NT30 (owners by race), NT32 (tenants by race)
1920_cAg NT003 (farms by race), NT020 (farms by tenure by race and nativity)
1925_cAg NT004 (farms by race and tenure)
Output: data/raw/nhgis/extract_helena/ (all U.S. counties; the analysis picks Phillips and its Delta neighbors)
"""
import io, sys, time, zipfile, requests
from pathlib import Path
sys.path.insert(0, str(Path.home() / ".claude/d4tp-process"))
from d4tp_env import read_env_file
K = read_env_file(Path.home() / ".claude/d4tp-process/.env")["IPUMS_API_KEY"]
H = {"Authorization": K, "Content-Type": "application/json"}
OUT = Path(__file__).resolve().parents[1] / "data/raw/nhgis/extract_helena"; OUT.mkdir(parents=True, exist_ok=True)
if list(OUT.rglob("*.csv")): sys.exit("NHGIS already extracted")
C = ["county"]
body = {
    "datasets": {
        "1910_cAg": {"dataTables": ["NT3", "NT30", "NT32"], "geogLevels": C},
        "1920_cAg": {"dataTables": ["NT003", "NT020"], "geogLevels": C},
        "1925_cAg": {"dataTables": ["NT004"], "geogLevels": C},
    },
    "dataFormat": "csv_header", "description": "D4TP Helena: farms by race and tenure 1910-1925",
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
