"""Owsley County income by source, 1969-2025 (2026-12-06, story-first analysis A1 for R004).

Sources (BEA county personal income, files at https://apps.bea.gov/regional/zip/<table>.zip, copies in data/raw/bea/):
  CAINC30 (economic profile, 1969-2025, release Nov. 12, 2026): line 10 personal income; 45 net earnings by place of
    residence; 50 personal current transfer receipts; 90 dividends, interest and rent; 180 earnings by place of work.
  CAINC35 (transfer receipts detail, 1969-2022): 2220 public assistance medical care benefits (mostly Medicaid);
    2110 Social Security; 2210 Medicare.
  CAINC45 (farm income, 1969-2022): line 60 cash receipts from crops; 370 farm earnings.
Areas: Owsley County (21189), Kentucky (21000), United States (00000). All dollars are current (not adjusted).
Outputs: analysis/spotlight/income_owsley.csv (long: area, year, measure, value in thousands of dollars)
         analysis/spotlight/income_shares_owsley.csv (wide: shares for the charts and text)
"""
import csv, io, zipfile
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
BEA = ROOT / "data/raw/bea"
AREAS = {"21189": "Owsley County", "21000": "Kentucky", "00000": "United States"}
WANT = {
    "CAINC30": {"10": "personal_income", "45": "net_earnings_residence", "50": "transfers", "90": "div_int_rent",
                "180": "earnings_place_of_work"},
    "CAINC35": {"2220": "medicaid", "2110": "social_security", "2210": "medicare"},
    "CAINC45": {"60": "crop_receipts", "370": "farm_earnings"},
}


def read(table):
    z = zipfile.ZipFile(BEA / f"{table}.zip")
    rows = []
    for name in z.namelist():
        if not name.endswith(".csv") or "ALL_AREAS" in name: continue
        if not (name.startswith(f"{table}_KY_") or name.startswith(f"{table}_US_")): continue
        r = csv.reader(io.TextIOWrapper(z.open(name), encoding="latin-1"))
        h = next(r)
        years = [c for c in h if c.strip().isdigit()]
        for row in r:
            if len(row) < len(h): continue
            fips = row[0].strip().strip('"').strip()
            line = row[h.index("LineCode")].strip()
            if fips in AREAS and line in WANT[table]:
                for y in years:
                    v = row[h.index(y)].strip()
                    try: v = float(v)
                    except ValueError: v = None
                    rows.append(dict(area=AREAS[fips], year=int(y), measure=WANT[table][line], value=v))
    return rows


long = pd.DataFrame([x for t in WANT for x in read(t)]).drop_duplicates(["area", "year", "measure"])
long.to_csv(ROOT / "analysis/spotlight/income_owsley.csv", index=False)
W = long.pivot_table(index=["area", "year"], columns="measure", values="value").reset_index()
for m in ("transfers", "net_earnings_residence", "div_int_rent", "medicaid", "crop_receipts", "farm_earnings"):
    W[m + "_pct"] = 100 * W[m] / W.personal_income
W.to_csv(ROOT / "analysis/spotlight/income_shares_owsley.csv", index=False)

O = W[W.area == "Owsley County"].set_index("year")
K = W[W.area == "Kentucky"].set_index("year")
U = W[W.area == "United States"].set_index("year")
print("Transfer share of personal income (%):")
for y in (1969, 1980, 1990, 2000, 2004, 2014, 2022, 2025):
    print(y, round(O.transfers_pct[y], 1), round(K.transfers_pct[y], 1), round(U.transfers_pct[y], 1))
print("Crop receipts share of personal income (%):", {y: round(O.crop_receipts_pct[y], 1) for y in (1969, 1980, 1990, 2000, 2004, 2005, 2022)})
print("Farm earnings share (%):", {y: round(O.farm_earnings_pct[y], 1) for y in (1969, 1980, 1990, 2000, 2004)})
print("Medicaid vs earnings by place of work ($K):")
for y in (1990, 2000, 2010, 2014, 2018, 2019, 2020, 2021, 2022):
    print(y, O.medicaid[y], O.earnings_place_of_work[y])
cross = [y for y in O.index if y <= 2022 and O.medicaid[y] > O.earnings_place_of_work[y]]
print("Years Medicaid > earnings at work in county:", cross)
print("Medicaid share of PI 2022:", round(O.medicaid_pct[2022], 1), "2010:", round(O.medicaid_pct[2010], 1), "2013:", round(O.medicaid_pct[2013], 1))
