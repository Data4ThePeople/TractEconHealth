# Independent tie-out: new numbers in spotlight-helena-elaine (Dec. 8, 2026)

Checker had not seen the writer's scripts or CSVs. All data pulled fresh into `raw/`. Code: `pop_check.py`, `snap_check.py`, `snap_state.py`, `ccd_check.py`, `acs_check.py`; route and geocoder calls were curl (outputs in `raw/route_*.json`, `raw/geo_*.json`). Full table in `results.csv`.

**Result: every checked claim matches. No differences. Nothing that could not be checked.**

## 1. Births, deaths, out-migration (PASS)
Phillips County (05107), sums of yearly columns.
- 2000s (co-est2009, BIRTHS2000..2009): births 3,776, deaths 2,894, natural increase **882** (post: about 880). Domestic migration **-6,446** (post: about 6,400). International +46; net migration -6,400.
- 2010s (co-est2020, 2010..2020): births 2,989, deaths 2,744, natural increase **245** (post: about 250). Domestic migration **-4,741** (post: about 4,700). International -14.
- Caveats: the 2000s file covers Apr. 1, 2000 to July 1, 2009 and the 2010s file Apr. 1, 2010 to July 1, 2020, so "2000 to 2009" and "2010 to 2020" are partial-year spans and July 2009 to April 2010 is in neither. The 2000s estimates overstate the decade's loss (July 2009 estimate 20,921 vs. 2010 census 21,757), so the 6,400 out-migration figure carries that error. The post's wording ("about") is fine.

## 2. SNAP (PASS)
County file `snap-zip-fns388a-2.zip`, row "0510701 AR EBT PHILLIPS COUNTY", column "Calc: SNAP Total PA and Non-PA People".
- Jan 2012: **8,398**. Jul 2025: **3,840**. Change **-54.3%** (post: 54% fewer).
- Latest county period: the FNS page reads "FY 89 through July 2025" and the zip's last file is JUL 2025. Yes, latest posted. (The page notes January data are reported in May, so Jan 2026 would normally be out by now; it is not posted.)
- County high since 2010: Jan 2012 (8,398) is the highest of the 32 periods Jan 2010-Jul 2025 (next: Jul 2010 8,384; Jan 2011 8,379). Sensible comparison point. Earlier highs were higher (11,019 in Jan 1993; 9,376 in Jan 2006).
- State: Arkansas persons, FY25.xlsx/FY26.xlsx sheet SWRO: Jul 2025 240,934; Aug 2026 215,950; **-10.4%** (post: 10%). Aug 2026 is the latest month on the page.
- Breaks to flag:
  - **Jan 2022 5,369 -> Jul 2022 3,981 (-26% in six months).** The state shows the same drop (309,537 Jan 2022 -> 190,976 Jun 2022 -> 235,309 Jul 2022), so it is a statewide drop in mid-2022, not a county coding problem. The cause is not in the data; the timing lines up with the end of pandemic-era SNAP rules, which the writer should confirm before saying so. A large share of the 2012-2025 decline happens in this one step; the 2012-to-Jan 2022 decline alone is 36%. The post's "54% fewer" is correct but readers may assume a steady decline.
  - Jul 2020 6,756, up from 5,858 in Jan 2020 (pandemic bump).
  - Public-assistance vs. non-PA split shifts sharply in Jul 2022 (PA 149 -> 617) while totals fall; the post uses totals only, so this does not affect it.
  - State monthly: Mar 2026 and Apr 2026 show identical households (118,566) and persons (222,385), which looks like a carried-forward figure. Does not affect the Jul 2025-Aug 2026 comparison. FNS marks recent months as subject to revision.

## 3. Road distance (PASS)
OSRM public demo server, car profile, fastest route:
- Elaine city internal point (Census 2024 Gazetteer, 34.308603, -90.853349) to Marvell-Elaine High School (CCD 2023, 34.561539, -90.915938): **24.5 miles**.
- Former Lucilia Wood Elementary in Elaine (CCD 2008, 34.3029, -90.8535) to the same school: **24.9 miles**.
- Elaine center to Marvell city internal point: 24.6 miles. Alternate routes ~28 miles.
Post: about 25 miles. PASS.

## 4. No vehicle, tract around Elaine (PASS)
- Census geocoder (Census2020 vintage) places both Elaine points in block group 051074806001, so tract **05107480600** (Census Tract 4806).
- ACS 2020-2024 5-year, B25044 (owner 003 + renter 010 over 001): 159 of 530 occupied households = **30.0%, MOE +/- 9.9 points** (counts: 159 +/- 63; 530 +/- 116). U.S.: **8.4%** (+/- 0.0). Post: 30% vs. 8%. PASS.
- For context: Elaine city 38.4% +/- 15.3. The tract MOE is wide (90% interval roughly 20%-40%); the gap with the U.S. is still well outside it.

## 5. Lake View enrollment fall 2003 (PASS)
CCD district enrollment 2003, leaid 0507650: **164** (post: 164). Also the district directory (164) and school directory: Lake View Elementary 72 + C.V. White High 92.

## 6. Marvell-Elaine schools in 2023 (PASS)
CCD school directory 2023, leaid 0509510 "MARVELL-ELAINE SCHOOL DISTRICT": two schools, Marvell-Elaine High (100 students) and Marvell-Elaine Elementary (142), both at 1018B Hwy 49, Marvell. No school in Elaine.
Extra: Elaine High School had 145 students in fall 2005 and is listed closed in 2006; Lucilia Wood Elementary (moved to the Marvell district in 2006) had 93 in fall 2008 and is closed in 2009. Matches the post's "2005-06" and "2008-09".

## Could not check
Nothing in scope. Not checked: the OpenStreetMap link in the post was not opened in a browser (its coordinates match the former Lucilia Wood school and Marvell-Elaine High School used above).
