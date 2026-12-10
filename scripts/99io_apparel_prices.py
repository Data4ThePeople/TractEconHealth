"""U.S. clothing prices vs. all prices, 1990-2025 (Eric, 2026-12-10), new site design per CHARTS.md.

BLS Consumer Price Index for All Urban Consumers (CPI-U), U.S. city average, not seasonally adjusted, annual averages
(period M13) from the BLS API v2:
  CUUR0000SAA  apparel
  CUUR0000SA0  all items
Both are rebased to 1990 = 100 for the chart. The apparel index starts in 1913; the chart starts in 1990 to match
the U.S. industry jobs chart (06-us-jobs) it sits under. The CPI adjusts some apparel items for quality changes (hedonic adjustment;
bls.gov/cpi/quality-adjustment/), so the index is closer to the price of comparable clothing than to total spending on clothes.

Writes analysis/spotlight/apparel_prices.csv (year, series id, annual average, 1913-2025) and
posts/spotlight-martinsville-henry/images/06b-prices.png (+ .csv, .meta.json).
"""
import os, sys
from pathlib import Path
import pandas as pd, requests, matplotlib.pyplot as plt
sys.path.insert(0, str(Path(__file__).parent)); sys.path.insert(0, os.path.expanduser("~/.claude/d4tp-process"))
from common import ROOT
from d4tp_env import read_env_file
import d4tp_chart_style as d4

ENV = read_env_file(Path.home() / ".claude/d4tp-process/.env")
SER = {"CUUR0000SAA": "Clothing", "CUUR0000SA0": "All items"}
rows = []
for y0 in range(1913, 2026, 20):
    j = requests.post("https://api.bls.gov/publicAPI/v2/timeseries/data/", timeout=120, json={
        "seriesid": list(SER), "startyear": str(y0), "endyear": str(min(y0 + 19, 2025)), "annualaverage": True,
        "registrationkey": ENV["BLS_API_KEY"]}).json()
    assert j["status"] == "REQUEST_SUCCEEDED", j
    for s in j["Results"]["series"]:
        rows += [(int(d["year"]), s["seriesID"], float(d["value"])) for d in s["data"] if d["period"] == "M13"]
P = pd.DataFrame(rows, columns=["year", "series_id", "annual_average"]).drop_duplicates().sort_values(["series_id", "year"])
P.to_csv(ROOT / "analysis/spotlight/apparel_prices.csv", index=False)
W = P.pivot(index="year", columns="series_id", values="annual_average")
B0, LAST = 1990, int(W.index.max())
I = (100 * W.loc[B0:] / W.loc[B0]).rename(columns=SER)
ch = {k: 100 * (I[k][LAST] / 100 - 1) for k in SER.values()}

d4.use()
OUT = ROOT / "posts/spotlight-martinsville-henry/images"
fig, ax = d4.figure(); crow = []
for k, slot in (("All items", 0), ("Clothing", 1)):
    ax.plot(I.index, I[k], color=d4.SERIES[slot])
    lab = "All prices" if k == "All items" else "Clothing"
    d4.label_end(ax, LAST, I[k][LAST], f"{lab}\n{ch[k]:+.0f}%", slot, dx_pt=10)
    crow += [(str(y), round(v, 1), lab) for y, v in I[k].items()]
ax.axhline(100, color=d4.GRID, lw=1.2)
ax.set_xlim(B0, LAST); ax.set_ylim(0)
t = f"Since {B0}, clothing prices rose {ch['Clothing']:.0f}%; all prices rose {ch['All items']:.0f}%"
alt = (f"Line chart titled \"{t}.\" U.S. consumer prices, {B0} = 100. Clothing: 100 in {B0}, a high of "
       f"{I['Clothing'].max():.0f} in {int(I['Clothing'].idxmax())} and {I['Clothing'][LAST]:.0f} in {LAST}. "
       f"All prices: 100 in {B0}, {I['All items'][2000]:.0f} in 2000 and {I['All items'][LAST]:.0f} in {LAST}.")
assert len(alt) < 500
d4.save(fig, OUT / "06b-prices.png"); plt.close(fig)
pd.DataFrame(crow, columns=["date", "value", "series"]).to_csv(OUT / "06b-prices.csv", index=False)
d4.write_meta(OUT / "06b-prices", title=t, alt=alt,
              caption=f"U.S. consumer prices for clothing and for all goods and services, yearly averages, {B0} = 100. "
                      "The index adjusts for some changes in quality.",
              source="U.S. Bureau of Labor Statistics, Consumer Price Index for All Urban Consumers, series CUUR0000SAA and CUUR0000SA0",
              width="column", data_through=str(LAST), cadence="yearly")
print(t); print(alt); print({k: round(v, 1) for k, v in ch.items()})
print("apparel raw:", W["CUUR0000SAA"][[B0, int(W["CUUR0000SAA"].idxmax()), LAST]].to_dict(), "all:", W["CUUR0000SA0"][[B0, LAST]].to_dict())
