"""McDowell County, WV (FIPS 54047) coal mining from MSHA open government data.

Answers:
  Q1. Gary No. 2 mine (MSHA ID 4601419): status, operators, and production by year.
      County-wide production and average employees by year.
  Q2. Underground vs surface share of production and employees, earliest and latest year.

Sources (raw files saved under data/raw/msha/, treated as untrusted data):
  MSHA Open Government Data, https://arlweb.msha.gov/OpenGovernmentData/OGIMSHA.asp
    DataSets/Mines.zip                      mine ID, county, current type and status
    DataSets/MinesProdYearly.zip            annual production, avg employees, hours by
                                            mine and subunit, 2000 to present
    DataSets/ControllerOperatorHistory.zip  operator and controller history by mine
  EIA historical detailed coal production data (built from MSHA Form 7000-2),
    https://www.eia.gov/coal/data/public/xls/coalpublic{YEAR}.xls
    used for 1983-1999, which the MSHA yearly file does not cover. These files have
    production by mine and mine type but no employee counts.

Run with:  .venv/bin/python -I scripts/99dj_msha_mcdowell.py
Output:    analysis/spotlight/msha_mcdowell.csv (long format, see `table` column)
"""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "msha"
OUT = ROOT / "analysis" / "spotlight" / "msha_mcdowell.csv"

GARY2 = "4601419"
LATEST_FULL_YEAR = 2025  # MSHA file dated Dec 2026 has partial 2026 data
MINING_SUBUNITS = {"01", "02", "03", "04", "05", "06"}  # excludes shops, offices, prep plants


def read_pipe(path):
    return pd.read_csv(path, sep="|", dtype=str, encoding="latin-1")


def load_msha():
    mines = read_pipe(RAW / "Mines" / "Mines.txt")
    mcd = mines[(mines.STATE == "WV") & (mines.FIPS_CNTY_CD == "047") & (mines.COAL_METAL_IND == "C")]
    mcd = mcd[["MINE_ID", "CURRENT_MINE_NAME", "CURRENT_MINE_TYPE", "CURRENT_MINE_STATUS",
               "CURRENT_STATUS_DT", "CURRENT_OPERATOR_NAME", "PORTABLE_OPERATION"]]

    prod = read_pipe(RAW / "MinesProdYearly" / "MinesProdYearly.txt")
    prod = prod[prod.MINE_ID.isin(set(mcd.MINE_ID)) & (prod.C_M_IND == "C")].copy()
    for c in ["CALENDAR_YR", "ANNUAL_HRS", "ANNUAL_COAL_PROD", "AVG_ANNUAL_EMPL"]:
        prod[c] = pd.to_numeric(prod[c], errors="coerce").fillna(0)
    prod["CALENDAR_YR"] = prod.CALENDAR_YR.astype(int)
    prod = prod.merge(mcd[["MINE_ID", "CURRENT_MINE_TYPE", "PORTABLE_OPERATION"]], on="MINE_ID", how="left")
    return mcd, prod


def load_eia(years):
    frames = []
    for y in years:
        d = pd.read_excel(RAW / "eia_coalpublic" / f"coalpublic{y}.xls", header=3)
        d = d[d["Mine State"].astype(str).str.contains("West Virginia")
              & (d["Mine County"].astype(str).str.lower() == "mcdowell")]
        frames.append(d)
    eia = pd.concat(frames)
    eia["MSHA ID"] = eia["MSHA ID"].astype(str).str.zfill(7)
    return eia


def main():
    rows = []
    mcd, prod = load_msha()
    eia = load_eia(range(1983, 2001))

    # ---- Q1: Gary No. 2 ------------------------------------------------------
    g_eia = eia[eia["MSHA ID"] == GARY2]
    for _, r in g_eia.iterrows():
        if int(r["Year"]) >= 2000:
            continue
        rows.append(dict(table="gary2_by_year", year=int(r["Year"]), mine_id=GARY2,
                         category=r["Mine Name"], operator=r["Operating Company"],
                         production_tons=r["Production (short tons)"], avg_employees=None,
                         source="EIA coalpublic (MSHA 7000-2)"))
    g_msha = prod[prod.MINE_ID == GARY2]
    for y, d in g_msha.groupby("CALENDAR_YR"):
        rows.append(dict(table="gary2_by_year", year=y, mine_id=GARY2, category="all subunits",
                         production_tons=d.ANNUAL_COAL_PROD.sum(),
                         avg_employees=d.AVG_ANNUAL_EMPL.sum(), source="MSHA MinesProdYearly"))
    status = mcd[mcd.MINE_ID == GARY2].iloc[0]
    rows.append(dict(table="gary2_status", year=None, mine_id=GARY2,
                     category=f"{status.CURRENT_MINE_TYPE}; {status.CURRENT_MINE_STATUS} "
                              f"as of {status.CURRENT_STATUS_DT}",
                     operator=status.CURRENT_OPERATOR_NAME, source="MSHA Mines"))
    hist = read_pipe(RAW / "ControllerOperatorHistory" / "ControllerOperatorHistory.txt")
    hist = hist[hist.MINE_ID == GARY2].sort_values("OPERATOR_START_DT",
                                                    key=lambda s: pd.to_datetime(s))
    for _, h in hist.iterrows():
        rows.append(dict(table="gary2_operator_history", year=None, mine_id=GARY2,
                         category=f"{h.OPERATOR_START_DT} to {h.OPERATOR_END_DT if isinstance(h.OPERATOR_END_DT, str) else 'end'}",
                         operator=h.OPERATOR_NAME, source="MSHA ControllerOperatorHistory"))

    # ---- County totals ------------------------------------------------------
    # 1983-1999 from EIA (production only, by EIA mine type)
    for y, d in eia[eia["Year"] < 2000].groupby("Year"):
        rows.append(dict(table="county_by_year", year=int(y), category="all",
                         production_tons=d["Production (short tons)"].sum(),
                         source="EIA coalpublic (MSHA 7000-2)"))
        for t, dt in d.groupby("Mine Type"):
            rows.append(dict(table="county_by_type", year=int(y), category=t,
                             production_tons=dt["Production (short tons)"].sum(),
                             source="EIA coalpublic (MSHA 7000-2)"))
    # 2000-latest from MSHA. Employees include all subunits (mines, shops, prep plants)
    # but not contractor employees, who MSHA reports separately.
    for y, d in prod.groupby("CALENDAR_YR"):
        rows.append(dict(table="county_by_year", year=y, category="all",
                         production_tons=d.ANNUAL_COAL_PROD.sum(),
                         avg_employees=d.AVG_ANNUAL_EMPL.sum(), hours=d.ANNUAL_HRS.sum(),
                         source="MSHA MinesProdYearly" + (" (partial year)" if y > LATEST_FULL_YEAR else "")))
        # by current MSHA mine type (Underground / Surface / Facility = prep plants etc.)
        for t, dt in d.groupby("CURRENT_MINE_TYPE"):
            rows.append(dict(table="county_by_type", year=y, category=t,
                             production_tons=dt.ANNUAL_COAL_PROD.sum(),
                             avg_employees=dt.AVG_ANNUAL_EMPL.sum(), hours=dt.ANNUAL_HRS.sum(),
                             source="MSHA MinesProdYearly"))
        # by subunit (where the work happens)
        for (sc, sd), dt in d.groupby(["SUBUNIT_CD", "SUBUNIT_DESC"]):
            rows.append(dict(table="county_by_subunit", year=y, category=f"{sc} {sd}",
                             production_tons=dt.ANNUAL_COAL_PROD.sum(),
                             avg_employees=dt.AVG_ANNUAL_EMPL.sum(), hours=dt.ANNUAL_HRS.sum(),
                             source="MSHA MinesProdYearly"))

    # Portable operations (highwall miners, augers) carry only their CURRENT county in
    # Mines.txt, so all their past production is assigned to McDowell if they sit there
    # now. Show the latest year without them as a sensitivity check.
    d = prod[(prod.CALENDAR_YR == LATEST_FULL_YEAR) & (prod.PORTABLE_OPERATION != "Y")]
    for t, dt in d.groupby("CURRENT_MINE_TYPE"):
        rows.append(dict(table="county_by_type_excl_portable", year=LATEST_FULL_YEAR, category=t,
                         production_tons=dt.ANNUAL_COAL_PROD.sum(),
                         avg_employees=dt.AVG_ANNUAL_EMPL.sum(), hours=dt.ANNUAL_HRS.sum(),
                         source="MSHA MinesProdYearly, PORTABLE_OPERATION != Y"))

    # cross-check year 2000: EIA vs MSHA county production
    e2000 = eia[eia["Year"] == 2000]["Production (short tons)"].sum()
    m2000 = prod[prod.CALENDAR_YR == 2000].ANNUAL_COAL_PROD.sum()
    rows.append(dict(table="check_2000_eia_vs_msha", year=2000, category="EIA minus MSHA",
                     production_tons=e2000 - m2000, source=f"EIA {e2000:.0f}; MSHA {m2000:.0f}"))

    out = pd.DataFrame(rows)
    out = out[["table", "year", "mine_id", "category", "operator", "production_tons",
               "avg_employees", "hours", "source"]]

    # ---- Q2: shares --------------------------------------------------------
    bt = out[out.table == "county_by_type"]
    for y in (1983, 2000, LATEST_FULL_YEAR):
        d = bt[bt.year == y].set_index("category")
        tot_p = d.production_tons.sum()
        tot_e = d.avg_employees.sum()
        for t in d.index:
            rows.append(dict(table="share_by_type", year=y, category=t,
                             production_tons=round(100 * d.production_tons[t] / tot_p, 1),
                             avg_employees=(round(100 * d.avg_employees[t] / tot_e, 1)
                                            if tot_e else None),
                             source="percent of county total"))
    out = pd.DataFrame(rows)[out.columns]
    OUT.parent.mkdir(parents=True, exist_ok=True)
    out.to_csv(OUT, index=False)

    pd.set_option("display.width", 220, "display.max_rows", 400, "display.max_colwidth", 50)
    for t in ["gary2_status", "gary2_operator_history", "gary2_by_year", "county_by_year",
              "share_by_type", "county_by_type_excl_portable", "check_2000_eia_vs_msha"]:
        print(f"\n== {t}")
        print(out[out.table == t].drop(columns="table").to_string(index=False))
    print("\n== county_by_type, 2000 and", LATEST_FULL_YEAR)
    print(bt[bt.year.isin([2000, LATEST_FULL_YEAR])].to_string(index=False))
    print("\n== county_by_subunit,", LATEST_FULL_YEAR)
    print(out[(out.table == "county_by_subunit") & (out.year == LATEST_FULL_YEAR)].to_string(index=False))


if __name__ == "__main__":
    main()
