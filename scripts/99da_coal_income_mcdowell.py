"""McDowell County (R007): coal tons, mining jobs and where income comes from (2026-12-06, story-first).

Inputs
- Coal tons: West Virginia Office of Miners' Health, Safety and Training, "Coal Production in WV 1883-2021.xlsx",
  sheet "1883-2008", mine-level rows with County == "MCDOWELL", summed by year. The "2009-2021" sheet is not joined:
  statewide it jumps from 96.6 million tons (2008) to 144.0 million (2009), so the two sheets do not count the same
  mines. The 1883-2008 sheet also runs below federal statewide totals in later years (it is a floor, not a full count).
- Mining jobs: BEA CAEMP25S line 200 (Mining, SIC, 1969-2000) and CAEMP25N line 200 (Mining, quarrying, and oil and
  gas extraction, NAICS, 2001-2022), county 54047. Jobs located in the county; wage and salary jobs plus proprietors.
  (D) = suppressed, left blank. The two industry systems are not spliced.
- Income: BEA CAINC4 (released Nov. 2026, 1969-2025): line 10 personal income, line 47 personal current transfer
  receipts, line 50 wages and salaries (by place of work). County 54047, West Virginia 54000, U.S. 00000.

Outputs: analysis/spotlight/coal_jobs_mcdowell.csv, analysis/spotlight/income_sources_mcdowell.csv
"""
import sys, zipfile
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).parent))
from common import ROOT, RAW

A = ROOT / "analysis/spotlight"
X = RAW / "wv_coal" / "Coal Production in WV 1883-2021.xlsx"


def bea(zname, member, fips, lines):
    with zipfile.ZipFile(RAW / "bea" / zname) as Z:
        d = pd.read_csv(Z.open(member), encoding="latin1", dtype=str)
    d.columns = [c.strip() for c in d.columns]
    d["GeoFIPS"] = d.GeoFIPS.str.replace('"', "").str.strip()
    d["LineCode"] = d.LineCode.str.strip()
    d = d[d.GeoFIPS.isin(fips) & d.LineCode.isin([str(x) for x in lines])]
    yrs = [c for c in d.columns if c.isdigit()]
    long = d.melt(id_vars=["GeoFIPS", "LineCode"], value_vars=yrs, var_name="year", value_name="v")
    long["year"] = long.year.astype(int)
    long["v"] = pd.to_numeric(long.v.str.strip(), errors="coerce")   # (D), (NA) -> NaN
    return long


# coal tons, McDowell, state records 1883-2008
s = pd.read_excel(X, "1883-2008")
m = s[s.County.astype(str).str.upper().str.strip() == "MCDOWELL"]
yrs = [c for c in s.columns if isinstance(c, int)]
tons = m[yrs].apply(pd.to_numeric, errors="coerce").sum().sort_index()
tons.index.name = "year"

# mining jobs
j1 = bea("CAEMP25S.zip", "CAEMP25S_WV_1969_2000.csv", ["54047"], [200])
j2 = bea("CAEMP25N.zip", "CAEMP25N_WV_2001_2022.csv", ["54047"], [200])
jobs = pd.concat([j1.assign(system="SIC"), j2.assign(system="NAICS")]).set_index("year")

C = pd.DataFrame({"year": range(1900, 2023)}).set_index("year")
C["coal_tons"] = tons.reindex(C.index)
C.loc[C.index > 2008, "coal_tons"] = np.nan
C["mining_jobs"] = jobs.v.reindex(C.index)
C["industry_system"] = jobs.system.reindex(C.index)
C["tons_per_job"] = C.coal_tons / C.mining_jobs
C.reset_index().to_csv(A / "coal_jobs_mcdowell.csv", index=False)

# income shares
inc = bea("CAINC4.zip", "CAINC4__ALL_AREAS_1969_2025.csv", ["54047", "54000", "00000"], [10, 47, 50])
P = inc.pivot_table(index=["GeoFIPS", "year"], columns="LineCode", values="v").reset_index()
P["area"] = P.GeoFIPS.map({"54047": "McDowell County", "54000": "West Virginia", "00000": "United States"})
P = P.rename(columns={"10": "personal_income_k", "47": "transfers_k", "50": "wages_k"})
P["transfers_pct"] = 100 * P.transfers_k / P.personal_income_k
P["wages_pct"] = 100 * P.wages_k / P.personal_income_k
P[["area", "GeoFIPS", "year", "personal_income_k", "transfers_k", "wages_k", "transfers_pct", "wages_pct"]] \
    .to_csv(A / "income_sources_mcdowell.csv", index=False)

if __name__ == "__main__":
    pd.set_option("display.width", 200)
    print(C.loc[[1950, 1957, 1958, 1969, 1970, 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1985, 1987, 1990, 1995, 2000, 2001, 2005, 2008, 2016, 2022]].round(1).to_string())
    print("peak jobs", C.mining_jobs.idxmax(), C.mining_jobs.max())
    q = P.set_index(["area", "year"])[["transfers_pct", "wages_pct"]].round(1)
    print(q.loc[(slice(None), [1969, 1981, 1989, 2000, 2024, 2025]), :].to_string())
