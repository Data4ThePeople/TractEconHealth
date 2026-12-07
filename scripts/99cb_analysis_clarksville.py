"""Clarksville, Texas (M014) story-first analyses, 2026-12-06. Inputs from scripts/99ca_fetch_clarksville.py.

Outputs (analysis/spotlight/):
  race_city_clarksville.csv        city of Clarksville population, white and Black, 1980-2020
  child_poverty_clarksville.csv    SAIPE poverty, children 5-17: Clarksville ISD, Red River County, U.S., 1995-2024;
                                   county all-ages poverty
  insurance_clarksville.csv        adults 19-64, uninsured and Medicaid: the two tracts, county, Texas, U.S.
  life_nursing_clarksville.csv     USALEEP 2010-2015 by 2010 tract: life expectancy, chance of dying before 65,
                                   life expectancy at 65, 2010 nursing home residents, and tract 9505 life expectancy
                                   if its death rates from 65 on matched the average of the county's other tracts
  housing_clarksville.csv          HUD public housing in the city today (College Heights) with the city's Black share
  er_drive_clarksville.csv         drive from the county courthouse to Paris Regional Health (OSRM)
"""
import json, sys
from pathlib import Path
import pandas as pd
sys.path.insert(0, str(Path(__file__).parent))
from common import ROOT, RAW

C = RAW / "clarksville"; A = ROOT / "analysis/spotlight"
J = lambda n: json.load(open(C / n))

# ---- city race, 1980-2020 (1980 and 1990 NHGIS place tables; 2000-2020 Census API)
nh = RAW / "nhgis/extract_clarksville/nhgis0024_csv"
d80 = pd.read_csv(nh / "nhgis0024_ds104_1980_place.csv", skiprows=[1], dtype=str, encoding="latin-1")
r80 = d80[(d80.STATE == "Texas") & (d80.PLACEA == "0840")].iloc[0]
d90 = pd.read_csv(nh / "nhgis0024_ds120_1990_place.csv", skiprows=[1], dtype=str, encoding="latin-1")
r90 = d90[(d90.STATE == "Texas") & (d90.PLACEA == "15160")].iloc[0]
assert r80.AREANAME == "CLARKSVILLE CITY" and r90.PLACE == "Clarksville city"
p00, p10, p20 = J("api_place_2000.json")[1], J("api_place_2010.json")[1], J("api_place_2020.json")[1]
race = pd.DataFrame([
    dict(year=1980, total=int(r80.C7L001), white=int(r80.C9D001), black=int(r80.C9D002)),
    dict(year=1990, total=int(r90.ET1001), white=int(r90.EUY001), black=int(r90.EUY002)),
    dict(year=2000, total=int(p00[1]), white=int(p00[2]), black=int(p00[3])),
    dict(year=2010, total=int(p10[1]), white=int(p10[2]), black=int(p10[3])),
    dict(year=2020, total=int(p20[1]), white=int(p20[2]), black=int(p20[3]))])
race["black_pct"] = 100 * race.black / race.total; race["white_pct"] = 100 * race.white / race.total
race.to_csv(A / "race_city_clarksville.csv", index=False)

# ---- SAIPE
sd = pd.DataFrame(J("api_sd_saipe.json")[1:], columns=J("api_sd_saipe.json")[0])
cty = pd.DataFrame(J("api_county_saipe.json")[1:], columns=J("api_county_saipe.json")[0])
us = pd.DataFrame(J("api_us_saipe.json")[1:], columns=J("api_us_saipe.json")[0])
pov = (sd.assign(year=sd.time.astype(int), isd_child_pct=pd.to_numeric(sd.SAEPOVRAT5_17RV_PT),
                 isd_child_poor=pd.to_numeric(sd.SAEPOV5_17RV_PT))[["year", "isd_child_pct", "isd_child_poor"]]
       .merge(cty.assign(year=cty.time.astype(int), county_child_pct=pd.to_numeric(cty.SAEPOVRT5_17R_PT),
                         county_all_pct=pd.to_numeric(cty.SAEPOVRTALL_PT))[["year", "county_child_pct", "county_all_pct"]], on="year", how="left")
       .merge(us.assign(year=us.time.astype(int), us_child_pct=pd.to_numeric(us.SAEPOVRT5_17R_PT),
                        us_all_pct=pd.to_numeric(us.SAEPOVRTALL_PT))[["year", "us_child_pct", "us_all_pct"]], on="year", how="left"))
pov.to_csv(A / "child_poverty_clarksville.csv", index=False)

# ---- insurance, adults 19-64
rows = []
for g, lab in (("tract", "Two tracts"), ("county", "Red River County"), ("state", "Texas"), ("us", "United States")):
    d = pd.DataFrame(J(f"api_ins_{g}.json")[1:], columns=J(f"api_ins_{g}.json")[0])
    n = lambda c: pd.to_numeric(d[c]).sum()
    adults = n("B27010_018E") + n("B27010_034E")
    rows.append(dict(area=lab, adults_19_64=adults, uninsured=n("B27010_033E") + n("B27010_050E"),
                     uninsured_pct=100 * (n("B27010_033E") + n("B27010_050E")) / adults,
                     medicaid=n("C27007_007E") + n("C27007_017E"),
                     medicaid_pct=100 * (n("C27007_007E") + n("C27007_017E")) / (n("C27007_006E") + n("C27007_016E"))))
pd.DataFrame(rows).to_csv(A / "insurance_clarksville.csv", index=False)

# ---- life expectancy and the nursing home check (USALEEP 2010-2015, 2010 tracts)
lb = pd.read_csv(RAW / "usaleep/TX_B.CSV", dtype={"Tract ID": str})
lb = lb[lb["Tract ID"].str.startswith("48387")]
gq = pd.DataFrame(J("api_gq_2010.json")[1:], columns=J("api_gq_2010.json")[0])
gq["tid"] = "48387" + gq.tract
out = []
for tid, t in lb.groupby("Tract ID"):
    t = t.set_index("Age Group")
    l0, l65 = t.loc["Under 1", "l(x)"], t.loc["65-74", "l(x)"]
    g = gq[gq.tid == tid].iloc[0]
    out.append(dict(tract=tid, e0=t.loc["Under 1", "e(x)"], die_before_65_pct=100 * (1 - l65 / l0), e65=t.loc["65-74", "e(x)"],
                    T0=t.loc["Under 1", "T(x)"], T65=t.loc["65-74", "T(x)"], l65=l65,
                    pop_2010=int(g.P001001), nursing_home_2010=int(g.P042005)))
le = pd.DataFrame(out)
oth = le[le.tract != "48387950500"]; t5 = le[le.tract == "48387950500"].iloc[0]
e65_other = oth.e65.mean()
le["e0_if_other_65plus"] = None
le.loc[le.tract == "48387950500", "e0_if_other_65plus"] = (t5.T0 - t5.T65 + t5.l65 * e65_other) / 100000
le["e65_other_tracts_mean"] = e65_other
le.to_csv(A / "life_nursing_clarksville.csv", index=False)

# ---- public housing today
hud = [f["attributes"] for f in J("hud_public_housing.json")["features"]]
ch = [h for h in hud if (h["PROJECT_NAME"] or "").strip() == "COLLEGE HEIGHTS"]
assert len(ch) == 1
h = ch[0]
pd.DataFrame([dict(project="College Heights", housing_authority=h["FORMAL_PARTICIPANT_NAME"], units=h["TOTAL_UNITS"],
                   occupied=h["TOTAL_OCCUPIED"], people=h["PEOPLE_TOTAL"], black_pct=h["PCT_BLACK"], age62plus_pct=h["PCT_AGE62PLUS"],
                   avg_household_income=h["HH_INCOME"], tract=h["TRACT2KX"], city_black_pct_2020=race.set_index("year").black_pct[2020])]
             ).to_csv(A / "housing_clarksville.csv", index=False)

# ---- drive to the nearest ER we confirmed
r = J("osrm_route_paris.json")["routes"][0]
pd.DataFrame([dict(start="Red River County Courthouse, 400 N Walnut St, Clarksville", end="Paris Regional Health, 865 Deshong Dr, Paris",
                   miles=r["distance"] / 1609.344, minutes=r["duration"] / 60)]).to_csv(A / "er_drive_clarksville.csv", index=False)

print(race.round(1).to_string(index=False)); print(pov.round(1).tail(6).to_string(index=False))
print(pd.read_csv(A / "insurance_clarksville.csv").round(1).to_string(index=False))
print(le.drop(columns=["T0", "T65"]).round(2).to_string(index=False))
print(pd.read_csv(A / "housing_clarksville.csv").to_string(index=False)); print(pd.read_csv(A / "er_drive_clarksville.csv").round(1).to_string(index=False))
