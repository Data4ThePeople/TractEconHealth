"""Owsley County (R004) fixes to the key measures table, from the independent tie-out of Dec. 6, 2026.

Run after scripts/78_key_measures.py; patches only the R004 rows of analysis/spotlight/key_measures.csv.

1. Median household income: Owsley's two tracts make up the whole county, so the table uses the Census
   Bureau's published county median (ACS 2020-2024 5-year, B19013_001E, county 21189) instead of the
   value interpolated from B19001 bins. The U.S. value is unchanged (B19013 for the nation).
2. U.S. health values: Owsley's tract values come from CDC PLACES 2024 (the 2025 release left Kentucky
   out), so the U.S. comparison now comes from the same release: crude prevalence over all PLACES 2024
   tracts (data.cdc.gov ai6z-tcin), weighted by total population, the weight used for Owsley's tracts.
   The Socrata response is saved to data/raw/places/places_2024_us_weighted.json.
"""
import json, sys
import pandas as pd, requests
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
sys.path.insert(0, str(Path.home() / ".claude/d4tp-process"))
from d4tp_env import read_env_file
from common import RAW, ROOT

KEY = read_env_file(Path.home() / ".claude/d4tp-process/.env")["CENSUS_API_KEY"]
CSV = ROOT / "analysis/spotlight/key_measures.csv"
HM = {"GHLTH": "Fair or poor health (%)", "DIABETES": "Diabetes (%)", "BPHIGH": "High blood pressure (%)",
      "MHLTH": "Frequent mental distress (%)"}

r = requests.get("https://api.census.gov/data/2024/acs/acs5",
                 params={"get": "B19013_001E", "for": "county:189", "in": "state:21", "key": KEY}, timeout=120)
r.raise_for_status(); med = float(r.json()[1][0])

q = requests.get("https://data.cdc.gov/resource/ai6z-tcin.json", params={
    "$select": "measureid, sum(data_value*totalpopulation) as num, sum(totalpopulation) as den, count(*) as n",
    "$where": "data_value_type='Crude prevalence' AND measureid in('GHLTH','DIABETES','BPHIGH','MHLTH') AND data_value IS NOT NULL",
    "$group": "measureid"}, timeout=300)
q.raise_for_status(); res = q.json()
(RAW / "places" / "places_2024_us_weighted.json").write_text(json.dumps(res, indent=1))
us24 = {HM[d["measureid"]]: float(d["num"]) / float(d["den"]) for d in res}

k = pd.read_csv(CSV)
o = k.cand_id == "R004"
k.loc[o & (k.measure == "Median household income"), ["value", "source"]] = [med, "ACS 2020-2024 5-year, B19013 (whole county)"]
for lab, v in us24.items():
    k.loc[o & (k.measure == lab), ["us_value", "source"]] = [v, "CDC PLACES 2024 (Kentucky; U.S. from PLACES 2024)"]
k.to_csv(CSV, index=False)
print(k[o][["measure", "value", "us_value", "source"]].round(2).to_string())
us_med = k[o & (k.measure == "Median household income")].us_value.iloc[0]
print(f"median {med:,.0f} = {100 * med / us_med:.1f}% of U.S. {us_med:,.0f}")
