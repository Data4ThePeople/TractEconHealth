"""Work-rule exception check, step 3: fetch ACS 2020-2024 5-year C18120 (employment status by disability status,
civilian noninstitutionalized population 18 to 64) for every county and the U.S.

Why: B23001's universe is all people 16 and over, so people in prisons and other institutions count as "no job."
C18120 leaves out people in institutions (and the armed forces). We use it as a check on the main measure and to
see what share of adults without a job report a disability.
  001 total; 003 employed; 009 not in labor force; 006 unemployed; 004/007/010 with a disability.
Saved: data/raw/workrule/acs_c18120_county.json, acs_c18120_us.json
"""
import json, sys
from pathlib import Path
import requests

sys.path.insert(0, str(Path.home() / ".claude/d4tp-process"))
from d4tp_env import read_env_file  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw/workrule"
KEY = read_env_file(Path.home() / ".claude/d4tp-process/.env")["CENSUS_API_KEY"]
API = "https://api.census.gov/data/2024/acs/acs5"

g = requests.get(f"{API}/groups.json", timeout=60).json()["groups"]
uni = [x for x in g if x["name"] == "C18120"][0]["universe "]
assert uni.startswith("Civilian noninstitutionalized population 18 to 64"), uni
v = requests.get(f"{API}/groups/C18120.json", timeout=60).json()["variables"]
expect = {"001": "Total:", "003": "Total:!!In the labor force:!!Employed:",
          "004": "Total:!!In the labor force:!!Employed:!!With a disability",
          "006": "Total:!!In the labor force:!!Unemployed:",
          "007": "Total:!!In the labor force:!!Unemployed:!!With a disability",
          "009": "Total:!!Not in labor force:", "010": "Total:!!Not in labor force:!!With a disability"}
for n, lab in expect.items():
    assert v[f"C18120_{n}E"]["label"] == "Estimate!!" + lab, (n, v[f"C18120_{n}E"]["label"])
get = ",".join(["NAME"] + [f"C18120_{n}{s}" for n in expect for s in ("E", "M")])
for geo, name in (("county:*", "county"), ("us:1", "us")):
    r = requests.get(API, params={"get": get, "for": geo, "key": KEY}, timeout=120)
    r.raise_for_status()
    (RAW / f"acs_c18120_{name}.json").write_text(json.dumps(r.json()))
    print(name, len(r.json()) - 1)
