"""McDowell County (R007): homes standing empty over time, census counts (2026-12-06, at Eric's request).

Census counts of housing units by occupancy (vacant / all housing units):
- Five tracts, 1990-2020: NHGIS time series CM9 (housing units by occupancy), standardized to 2010 tracts, summed
  over the neighborhood's 2010 tracts (same tracts and method as the post's other tract history, scripts/74_history.py).
- McDowell County, West Virginia and the U.S., 1970-2020: NHGIS time series A43 (housing units by occupancy), nominal
  geography. McDowell's county boundary has not changed.
- McDowell County, 1940: 1940 census county table NT43 (dwelling units) and NT44 (occupied dwelling units),
  1940_cPHAE. The 1940 census counted "dwelling units," the forerunner of housing units. NHGIS has no county housing
  tables for 1950 or 1960, so the county series has a gap there.
- Why homes stand empty, 2020: NHGIS CN0 (vacant units by vacancy status, standardized to 2010 tracts) for the five
  tracts and AT1 (nominal) for the county. "Other vacant" = not for rent, not for sale, not rented or sold awaiting
  move-in, not seasonal, not for migrant workers.
Survey figures (ACS 5-year B25002) for 2008-2012 and 2020-2024 come from analysis/spotlight/vacancy_mcdowell.csv and
are drawn as separate open markers, not joined to the census lines.
Output: analysis/spotlight/vacancy_time_mcdowell.csv, posts/spotlight-mcdowell-county/images/05-vacancy.png
"""
import io, sys, time, zipfile, requests
from pathlib import Path
import pandas as pd
sys.path.insert(0, str(Path.home() / ".claude/d4tp-process"))
sys.path.insert(0, str(Path(__file__).parent))
from d4tp_env import read_env_file
ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw/nhgis/extract_vacancy_mcdowell"; RAW.mkdir(parents=True, exist_ok=True)
A = ROOT / "analysis/spotlight"
IMG = ROOT / "posts/spotlight-mcdowell-county/images"

if not list(RAW.rglob("*.csv")):
    K = read_env_file(Path.home() / ".claude/d4tp-process/.env")["IPUMS_API_KEY"]
    H = {"Authorization": K, "Content-Type": "application/json"}
    body = {"datasets": {"1940_cPHAE": {"dataTables": ["NT43", "NT44"], "geogLevels": ["county"]}},
            "timeSeriesTables": {"A43": {"geogLevels": ["nation", "state", "county"]},
                                 "AT1": {"geogLevels": ["nation", "state", "county"]},
                                 "CM9": {"geogLevels": ["tract"]}, "CN0": {"geogLevels": ["tract"]}},
            "timeSeriesTableLayout": "time_by_column_layout", "dataFormat": "csv_header",
            "description": "D4TP McDowell vacancy over time"}
    r = requests.post("https://api.ipums.org/extracts?collection=nhgis&version=2", headers=H, json=body, timeout=120)
    if r.status_code >= 300: sys.exit(f"{r.status_code} {r.text[:1500]}")
    n = r.json()["number"]; print("extract", n, flush=True)
    while True:
        s = requests.get(f"https://api.ipums.org/extracts/{n}?collection=nhgis&version=2", headers=H, timeout=120).json()
        if s["status"] == "completed": break
        if s["status"] in ("failed", "canceled"): sys.exit(str(s)[:1500])
        time.sleep(20)
    z = requests.get(s["downloadLinks"]["tableData"]["url"], headers=H, timeout=900); z.raise_for_status()
    zipfile.ZipFile(io.BytesIO(z.content)).extractall(RAW)
    for inner in list(RAW.rglob("*.zip")): zipfile.ZipFile(inner).extractall(inner.parent)

files = {p.name: p for p in RAW.rglob("*.csv")}
print(sorted(files))


def pct(v, o): return 100 * v / (v + o)


# --- five tracts (2010-standardized), same 2010-tract set as scripts/74_history.py
T20 = pd.read_csv(A / "final_sets.csv", dtype={"tracts": str}).set_index("cand_id").loc["R007"].tracts.split(";")
rel = pd.read_csv(ROOT / "data/raw/xwalk/tab20_tract20_tract10_natl.txt", sep="|", dtype=str, encoding="utf-8-sig",
                  usecols=["GEOID_TRACT_20", "GEOID_TRACT_10", "AREALAND_TRACT_10", "AREALAND_PART"])
for c in ["AREALAND_TRACT_10", "AREALAND_PART"]: rel[c] = rel[c].astype(float)
p = rel[rel.GEOID_TRACT_20.isin(T20)]
share = p.groupby("GEOID_TRACT_10").AREALAND_PART.sum() / p.groupby("GEOID_TRACT_10").AREALAND_TRACT_10.first()
S10 = list(share.index[share >= 0.5])
tr = pd.read_csv(files["nhgis0026_ts_geog2010_tract.csv"], encoding="latin-1", dtype=str, skiprows=[1])
tr["geoid10"] = tr.STATEA + tr.COUNTYA + tr.TRACTA
tr = tr[tr.geoid10.isin(S10)]
assert len(tr) == len(S10), (len(tr), S10)
rows = []
for y in (1990, 2000, 2010, 2020):
    o = pd.to_numeric(tr[f"CM9AA{y}"]).sum(); v = pd.to_numeric(tr[f"CM9AB{y}"]).sum()
    rows.append(dict(area="Five tracts", year=y, units=o + v, vacant=v, vacant_pct=pct(v, o)))
cn = {k: pd.to_numeric(tr[f"CN0{k}2020"]).sum() for k in ("AA", "AB", "AC", "AD", "AE", "AF")}
vac20 = sum(cn.values())

# --- county, state, nation 1970-2020 (nominal)
def ts(name, mask):
    d = pd.read_csv(files[name], encoding="latin-1", dtype=str, skiprows=[1])
    return d[mask(d)].iloc[0]
cty = ts("nhgis0026_ts_nominal_county.csv", lambda d: (d.STATEFP == "54") & (d.COUNTYFP == "047"))
wv = ts("nhgis0026_ts_nominal_state.csv", lambda d: d.STATEFP == "54")
us = ts("nhgis0026_ts_nominal_nation.csv", lambda d: d.index >= 0)
for nm, r in (("McDowell County", cty), ("West Virginia", wv), ("United States", us)):
    for y in (1970, 1980, 1990, 2000, 2010, 2020):
        o = float(r[f"A43AA{y}"]); v = float(r[f"A43AB{y}"])
        rows.append(dict(area=nm, year=y, units=o + v, vacant=v, vacant_pct=pct(v, o)))
c40 = pd.read_csv(files["nhgis0026_ds78_1940_county.csv"], encoding="latin-1", dtype=str, skiprows=[1])
c40 = c40[(c40.STATEA == "540") & (c40.COUNTYA == "0470")].iloc[0]
du, occ = float(c40.BXR001), float(c40.BXS001)
rows.append(dict(area="McDowell County", year=1940, units=du, vacant=du - occ, vacant_pct=100 * (du - occ) / du))
ct20 = {k: float(cty[f"AT1{k}2020"]) for k in ("AA", "AB", "AC", "AD", "AE")}
V = pd.DataFrame(rows).sort_values(["area", "year"])
V.to_csv(A / "vacancy_time_mcdowell.csv", index=False)
status = pd.DataFrame([dict(area="Five tracts", other_vacant=cn["AF"], seasonal=cn["AD"], for_rent=cn["AA"], for_sale=cn["AB"],
                            rented_sold=cn["AC"], migrant=cn["AE"], vacant=vac20),
                       dict(area="McDowell County", other_vacant=ct20["AE"], seasonal=ct20["AD"], for_rent=ct20["AA"], for_sale=ct20["AB"],
                            rented_sold=ct20["AC"], migrant=None, vacant=sum(ct20.values()))])
status["other_share"] = 100 * status.other_vacant / status.vacant
status["seasonal_share"] = 100 * status.seasonal / status.vacant
status.to_csv(A / "vacancy_status_2020_mcdowell.csv", index=False)
print(V.round(2).to_string()); print(status.round(1).to_string())

# --- chart 05-vacancy.png
import matplotlib.pyplot as plt
from common import ROOT as _R
from plot_style import use_house_style, titleblock, credit, INK, INK_DIM, GRID, BLUE, MAGENTA, YELLOW, SURFACE, MUTED
use_house_style()
S = pd.read_csv(A / "vacancy_mcdowell.csv")
acs = {"2008-2012": (2010, float(S.loc[S.period == "2008-2012", "vacant_pct"].iloc[0])),
       "2020-2024": (2022, float(S.loc[(S.period == "2020-2024") & S.source.str.startswith("ACS survey (B25002"), "vacant_pct"].iloc[0]))}
fig, ax = plt.subplots(figsize=(10, 6.6)); fig.subplots_adjust(left=0.08, right=0.8, top=0.78, bottom=0.15)
ax.grid(axis="y", color=GRID, linewidth=0.6); ax.tick_params(length=0)
for sp in ("left", "bottom"): ax.spines[sp].set_color(GRID)


def lab(x, y, color, dy=9, txt=None):
    ax.plot([x], [y], "o", ms=6, color=color, mec=SURFACE, mew=1.5)
    ax.annotate(txt or f"{y:.0f}%", (x, y), xytext=(0, dy), textcoords="offset points", ha="center", color=INK, fontsize=9.5)


c = V[V.area == "McDowell County"].set_index("year").vacant_pct
ax.plot(c.loc[1970:].index, c.loc[1970:].values, color=YELLOW, lw=2.2)
lab(1940, c[1940], YELLOW, txt=f"{c[1940]:.0f}%\n1940")
for y in (1990, 2020): lab(y, c[y], YELLOW, dy=11)
for y in (1970, 1980): lab(y, c[y], YELLOW, dy=-17)
t = V[V.area == "Five tracts"].set_index("year").vacant_pct
ax.plot(t.index, t.values, color=MAGENTA, lw=2.2)
for y in (1990, 2020): lab(y, t[y], MAGENTA, dy=-17)
u = V[V.area == "United States"].set_index("year").vacant_pct
ax.plot(u.index, u.values, color=INK_DIM, lw=1.6, ls="--")
lab(1970, u[1970], INK_DIM, dy=9); lab(2020, u[2020], INK_DIM, dy=-17)
for k, (x, y) in acs.items():
    ax.plot([x], [y], "o", ms=7, mfc="none", mec=MAGENTA, mew=1.6)
    ax.annotate(f"{y:.0f}%\n{k} survey", (x, y), xytext=(0, 9), textcoords="offset points", ha="center", color=INK_DIM, fontsize=8.5)
ax.text(2025, c[2020] + 0.8, "McDowell County", color=YELLOW, fontsize=10, va="bottom")
ax.text(2025, t[2020] - 1.6, "Five tracts in\nthis story", color=MAGENTA, fontsize=10, va="top")
ax.text(2025, u[2020], "United States", color=INK_DIM, fontsize=10, va="center")
ax.set_xlim(1935, 2024); ax.set_ylim(0, 40); ax.set_xticks([1940, 1950, 1960, 1970, 1980, 1990, 2000, 2010, 2020])
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:.0f}%"))
ax.annotate("No NHGIS county\nhousing counts\nfor 1950 or 1960", (1955, 4), color=INK_DIM, fontsize=8.5, ha="center")
titleblock(fig, f"The share of empty homes in McDowell rose from {c[1980]:.0f}% to {c[1990]:.0f}% in the 1980s",
           "Share of all homes that stood vacant, by census count. Lines join census years. Open circles are the\n"
           "Census Bureau's survey, which has run higher than the census count here. 1940 counts dwelling units.")
credit(fig, "Source: Census counts via NHGIS (IPUMS): 1940 county tables; time series A43 (county, U.S.) and CM9 (tracts,\n"
            "fitted to 2010 tract lines); American Community Survey 2008-2012 and 2020-2024, table B25002.")
fig.savefig(IMG / "05-vacancy.png"); plt.close(fig)
print("chart saved")
