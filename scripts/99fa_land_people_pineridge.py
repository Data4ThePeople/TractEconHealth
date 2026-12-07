"""Pine Ridge story-first data (2026-12-06): who uses the farmland on the reservation, and do people stay.

1. Farms on the Pine Ridge Reservation, 2022. USDA NASS, 2022 Census of Agriculture, American Indian Reservations,
   Table 1 (AMINDIAN.csv, https://www.nass.usda.gov/sites/default/files/publications/agcensus/2022/Online_Resources/
   American_Indian_Reservations/AMINDIAN.csv; copy in data/raw/pineridge/amindian2022.csv). "Native" = farms with at least
   one American Indian or Alaska Native producer; "Non_Native" = all other farms. Sales and total land in farms cover each
   farm's whole operation, on and off the reservation; "Reservation acres on farm" is the part on the reservation.
   Output: analysis/spotlight/land_pineridge.csv
2. People: Census Bureau county population estimates, components of change, Oglala Lakota County (FIPS 46102; Shannon
   County, 46113, before 2015). Vintage 2009 (2001-2009), Vintage 2020 (2011-2020), Vintage 2024 (2021-2024) files from
   www2.census.gov/programs-surveys/popest/datasets/ (copies in data/raw/pineridge/). Each year runs July 1 to June 30;
   the partial first year of each vintage (2000, 2010 and 2020 stubs) is left out. Vintages are not revised to one
   another, so the population lines do not join; births, deaths and moves are the yearly flows each vintage reports.
   Output: analysis/spotlight/people_flow_pineridge.csv
"""
import sys
from pathlib import Path
import pandas as pd
sys.path.insert(0, str(Path(__file__).parent))
from common import ROOT, RAW

R = RAW / "pineridge"; A = ROOT / "analysis/spotlight"

# 1. farms
d = pd.read_csv(R / "amindian2022.csv", encoding="latin1")
d = d[d.Tribe == "Pine Ridge"].set_index("Characteristic")
keep = {"Farms": "farms",
        "Land in farm - acres": "land_acres_all",
        "Reservation acres on farm - acres": "land_acres_reservation",
        "Market value of agricultural products sold (000s $)": "sales_000",
        "Market value of Crops, including nursery and greenhouse crops sold (000s $)": "crop_sales_000",
        "Market value of Livestock, poultry, and their products sold (000s $)": "livestock_sales_000",
        "Total farm production expenses (000s $)": "expenses_000",
        "100 percent of land on reservation": "farms_all_land_on_res",
        "Total cropland - acres": "cropland_acres",
        "Hired farm labor (000s $)": "hired_labor_000"}
rows = []
for k, nm in keep.items():
    r = d.loc[k]
    rows.append(dict(measure=nm, all=float(r.All), native=float(r.Native), non_native=float(r.Non_Native)))
L = pd.DataFrame(rows).set_index("measure")
L["native_share_pct"] = 100 * L.native / L["all"]
per = pd.DataFrame({"measure": ["sales_per_acre_all_land"], "all": [1000 * L.loc["sales_000", "all"] / L.loc["land_acres_all", "all"]],
                    "native": [1000 * L.loc["sales_000", "native"] / L.loc["land_acres_all", "native"]],
                    "non_native": [1000 * L.loc["sales_000", "non_native"] / L.loc["land_acres_all", "non_native"]]}).set_index("measure")
off = pd.DataFrame({"measure": ["share_of_land_on_reservation_pct"],
                    "all": [100 * L.loc["land_acres_reservation", "all"] / L.loc["land_acres_all", "all"]],
                    "native": [100 * L.loc["land_acres_reservation", "native"] / L.loc["land_acres_all", "native"]],
                    "non_native": [100 * L.loc["land_acres_reservation", "non_native"] / L.loc["land_acres_all", "non_native"]]}).set_index("measure")
L = pd.concat([L, per, off])
L.to_csv(A / "land_pineridge.csv")
print(L.round(1).to_string())

# 2. people
def comp(f, fips, years):
    x = pd.read_csv(R / f, encoding="latin1", dtype={"STATE": str, "COUNTY": str})
    x = x[(x.STATE == "46") & (x.COUNTY == fips)].iloc[0]
    return pd.DataFrame([dict(year=y, vintage=f.split("-")[1], population=x[f"POPESTIMATE{y}"], births=x[f"BIRTHS{y}"],
                              deaths=x[f"DEATHS{y}"], net_moves=x[f"NETMIG{y}"], domestic_moves=x[f"DOMESTICMIG{y}"]) for y in years])

P = pd.concat([comp("co-est2009-alldata.csv", "113", range(2001, 2010)),
               comp("co-est2020-alldata.csv", "102", range(2011, 2021)),
               comp("co-est2024-alldata.csv", "102", range(2021, 2025))])
P["natural_increase"] = P.births - P.deaths
P.to_csv(A / "people_flow_pineridge.csv", index=False)
print(P.to_string(index=False))
for lo, hi in ((2001, 2009), (2011, 2019), (2021, 2024)):
    s = P[(P.year >= lo) & (P.year <= hi)]
    print(f"{lo}-{hi}: avg births {s.births.mean():.0f}, deaths {s.deaths.mean():.0f}, net moves {s.net_moves.mean():.0f}; "
          f"sum births {s.births.sum()}, deaths {s.deaths.sum()}, moves {s.net_moves.sum()}")
