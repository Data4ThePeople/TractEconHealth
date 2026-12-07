"""Martinsville city and Henry County, VA: why the unemployment rate fell after 2009 (exploration for a possible
textile/furniture post, 2026-12-07).

The question: the unemployment rate counts only people who are looking for work. If people who lost jobs stopped
looking or moved away, the rate can fall without more people working. So we compare the rate with the number of
people working and the number in the labor force.

BLS Local Area Unemployment Statistics (LAUS), annual averages (period M13), 1990-2025, via the BLS API v2:
  LAUCN516900000000003-6  Martinsville city (51690): rate, unemployed, employed, labor force
  LAUCN510890000000003-6  Henry County (51089)
  LASST510000000000003    Virginia rate; LNU04000000 U.S. rate (not seasonally adjusted, annual average)
Counts are people by where they live, not jobs.
Output: analysis/spotlight/unemployment_martinsville.csv
"""
import json, sys
from pathlib import Path
import pandas as pd, requests
sys.path.insert(0, str(Path.home() / ".claude/d4tp-process"))
from d4tp_env import read_env_file
ROOT = Path(__file__).resolve().parents[1]
KEY = read_env_file(Path.home() / ".claude/d4tp-process/.env")["BLS_API_KEY"]
S = {}
for f, nm in (("51690", "Martinsville"), ("51089", "Henry County")):
    for k, m in (("3", "rate"), ("4", "unemployed"), ("5", "employed"), ("6", "labor_force")):
        S[f"LAUCN{f}000000000{k}"] = (nm, m)
S["LASST510000000000003"] = ("Virginia", "rate"); S["LNU04000000"] = ("United States", "rate")
rows = []
for y0, y1 in ((1990, 2009), (2010, 2025)):
    r = requests.post("https://api.bls.gov/publicAPI/v2/timeseries/data/", timeout=120,
                      json={"seriesid": list(S), "startyear": str(y0), "endyear": str(y1), "annualaverage": True, "registrationkey": KEY}).json()
    assert r["status"] == "REQUEST_SUCCEEDED", r.get("message")
    for s in r["Results"]["series"]:
        nm, m = S[s["seriesID"]]
        for d in s["data"]:
            if d["period"] == "M13": rows.append(dict(area=nm, measure=m, year=int(d["year"]), value=float(d["value"])))
D = pd.DataFrame(rows).pivot_table(index=["area", "year"], columns="measure", values="value").reset_index()
D.to_csv(ROOT / "analysis/spotlight/unemployment_martinsville.csv", index=False)
pd.set_option("display.width", 200)
for a in ("Martinsville", "Henry County"):
    q = D[D.area == a].set_index("year")[["rate", "unemployed", "employed", "labor_force"]]
    print(a); print(q.loc[[y for y in (1990, 1995, 1997, 2000, 2005, 2007, 2009, 2010, 2012, 2015, 2019, 2020, 2022, 2024, 2025) if y in q.index]].to_string())
print(D[D.area.isin(["Virginia", "United States"])].pivot(index="year", columns="area", values="rate").loc[[1997, 2009, 2019, 2024]].to_string())
