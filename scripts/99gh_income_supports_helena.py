"""Household income sources in Helena-West Helena and Elaine (R030) vs. Phillips County, Arkansas and the U.S.,
ACS 2020-2024 5-year. Share of households with: earnings (B19051), Social Security (B19055), retirement income
(B19059), Supplemental Security Income (B19056), cash public assistance (B19057), SNAP in the past 12 months (B22003).
Same method as scripts/99gg_insurance_helena.py: counts summed across the four tracts; margins of error by root sum of
squares, then the Census proportion formula.
Output: analysis/spotlight/income_supports_helena.csv
"""
import sys
from pathlib import Path
import numpy as np, pandas as pd, requests
sys.path.insert(0, str(Path.home() / ".claude/d4tp-process"))
from d4tp_env import read_env_file
ROOT = Path(__file__).resolve().parents[1]
KEY = read_env_file(Path.home() / ".claude/d4tp-process/.env")["CENSUS_API_KEY"]
T20 = pd.read_csv(ROOT / "analysis/spotlight/final_sets.csv", dtype={"tracts": str}).set_index("cand_id").loc["R030"].tracts.split(";")
c = lambda t, ks: [f"{t}_{k:03d}" for k in ks]
M = {  # measure: (numerator cells, denominator cells), households
    "social_security_pct": (c("B19055", (2,)), c("B19055", (1,))),
    "ssi_pct": (c("B19056", (2,)), c("B19056", (1,))),
    "cash_public_assistance_pct": (c("B19057", (2,)), c("B19057", (1,))),
    "snap_pct": (c("B22003", (2,)), c("B22003", (1,))),
    "retirement_income_pct": (c("B19059", (2,)), c("B19059", (1,))),
    "earnings_pct": (c("B19051", (2,)), c("B19051", (1,))),
}
cells = sorted({x for n, d in M.values() for x in n + d})
U = "https://api.census.gov/data/2024/acs/acs5"


def get(geo, within=None):
    out = []
    for i in range(0, len(cells), 24):
        part = cells[i:i + 24]; p = {"get": ",".join(x + s for x in part for s in "EM"), "for": geo, "key": KEY}
        if within: p["in"] = within
        r = requests.get(U, params=p, timeout=120); r.raise_for_status(); j = r.json()
        out.append(pd.DataFrame(j[1:], columns=j[0]))
    d = pd.concat(out, axis=1); d = d.loc[:, ~d.columns.duplicated()]
    for x in cells:
        for s in "EM": d[x + s] = pd.to_numeric(d[x + s]).clip(lower=0)
    return d


t = get("tract:*", "state:05 county:107"); t = t[("05107" + t.tract).isin(T20)]
areas = [("Helena and Elaine", t), ("Phillips County", get("county:107", "state:05")), ("Arkansas", get("state:05")), ("United States", get("us:1"))]
rows = []
for name, d in areas:
    for m, (num, den) in M.items():
        n = d[[x + "E" for x in num]].sum().sum(); dd = d[[x + "E" for x in den]].sum().sum()
        mn = np.sqrt((d[[x + "M" for x in num]] ** 2).sum().sum()); md = np.sqrt((d[[x + "M" for x in den]] ** 2).sum().sum())
        p = n / dd; moe = np.sqrt(max(mn ** 2 - p ** 2 * md ** 2, mn ** 2 * 0.0 + 0)) / dd if mn ** 2 >= p ** 2 * md ** 2 else np.sqrt(mn ** 2 + p ** 2 * md ** 2) / dd
        rows.append(dict(area=name, measure=m, num=round(n), den=round(dd), pct=round(100 * p, 3), moe_pts=round(100 * moe, 2)))
out = pd.DataFrame(rows); out.to_csv(ROOT / "analysis/spotlight/income_supports_helena.csv", index=False)
print(out.pivot(index="measure", columns="area", values="pct")[["Helena and Elaine", "Phillips County", "Arkansas", "United States"]].to_string())
print(out[out.area == "Helena and Elaine"][["measure", "num", "den", "pct", "moe_pts"]].to_string(index=False))
