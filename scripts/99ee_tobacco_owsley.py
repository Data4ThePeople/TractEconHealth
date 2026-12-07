"""Owsley County tobacco acres, pounds and farms (2026-12-06, story-first analysis A3 for R004).

Source: USDA NASS Quick Stats API (https://quickstats.nass.usda.gov/api), key NASS_API_KEY from d4tp_env.
  SURVEY (county estimates from NASS's annual survey program, 1972-2014, the years Quick Stats has for this county):
    TOBACCO, AIR-CURED LIGHT BURLEY (TYPE 31) - ACRES HARVESTED; - PRODUCTION, MEASURED IN LB.
  CENSUS (Census of Agriculture, 1997-2012 as returned): TOBACCO - OPERATIONS WITH AREA HARVESTED, ACRES HARVESTED;
    FARM OPERATIONS - NUMBER OF OPERATIONS (all farms), every census year Quick Stats returns.
  No tobacco rows are returned for Owsley in the 2017 or 2022 census.
Raw responses saved to data/raw/nass/owsley_*.json. Output: analysis/spotlight/tobacco_owsley.csv (source, year, measure, value)
"""
import json, sys
from pathlib import Path
import pandas as pd, requests
sys.path.insert(0, str(Path.home() / ".claude/d4tp-process"))
from d4tp_env import read_env_file
ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw/nass"; RAW.mkdir(parents=True, exist_ok=True)
K = read_env_file(Path.home() / ".claude/d4tp-process/.env")["NASS_API_KEY"]
BASE = "https://quickstats.nass.usda.gov/api/api_GET/"
COMMON = {"state_alpha": "KY", "county_name": "OWSLEY", "agg_level_desc": "COUNTY", "format": "JSON"}


def q(name, **kw):
    f = RAW / f"owsley_{name}.json"
    if not f.exists():
        r = requests.get(BASE, params={"key": K, **COMMON, **kw}, timeout=120); r.raise_for_status()
        f.write_text(json.dumps(r.json()))
    return json.loads(f.read_text()).get("data", [])


rows = []
for x in q("tobacco", commodity_desc="TOBACCO") + q("farms", short_desc="FARM OPERATIONS - NUMBER OF OPERATIONS"):
    if x["domain_desc"] != "TOTAL": continue
    v = x["Value"].replace(",", "").strip()
    try: v = float(v)
    except ValueError: v = None  # (D) withheld or (Z)
    rows.append(dict(source=x["source_desc"], year=int(x["year"]), measure=x["short_desc"], value=v, raw=x["Value"].strip()))
T = pd.DataFrame(rows).drop_duplicates(["source", "year", "measure"]).sort_values(["measure", "year"])
T.to_csv(ROOT / "analysis/spotlight/tobacco_owsley.csv", index=False)
for m, g in T.groupby("measure"):
    print(m, dict(zip(g.year, g.raw)))
