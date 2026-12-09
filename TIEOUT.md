# Tie-out

Claude's tie-out, November 15, 2026. `scripts/50_tieout.py` rebuilds every measure from the raw downloads with its
own code (no imports from the build scripts), recomputes each published number, decodes the data packed into
`dist/index.html`, and writes `analysis/tieout.json`. The independent tie-out by a fresh agent is reported
separately below once it is back.

Result codes: **match** (same value at the precision shown), **fixed** (was wrong, corrected in this pass),
**supported / partly supported / not supported / could not check** for words.

## Built data

| Check | Result |
|---|---|
| Tract measures rebuilt from raw ACS, PLACES and the relationship file vs. `tracts.parquet` (32 columns incl. both indexes) | match, all differences under 0.000001, same blanks |
| Same 77,918 tract IDs | match |
| County measures, both indexes and CHR values vs. `counties.parquet` | match |
| Viz data decoded from `dist/index.html` vs. the processed files | match, every value within half a storage step, no blank mismatches; 15 economic and 18 health measures (21 in the county view) |
| Rank correlation the page computes for its default views, from the decoded data | tracts 0.82 (77,708); counties 0.82, life expectancy 0.73, overdose -0.25, suicides -0.31 |

My first pass differed on three things. Each traced to my own code, not the build, and each pointed to a vague
line in `DATASETS.md`, now reworded: tract families are built for 50 states and DC only, the water-linking rule
for all-water tracts, and percentile ranks are taken after Kentucky and Pennsylvania drop out.

## Numbers in the findings, README and viz notes

| Claim | Published | Recomputed | Result |
|---|---|---|---|
| Tracts / counties shown | 77,918 / 2,948 | 77,918 / 2,948 | match |
| Tracts with income | 77,708 | 77,708 | match |
| Tract filter steps | 84,401; 83,344; 82,562; 77,919; 77,918 | same | match (step label fixed, see words) |
| County filter steps | 3,144; 3,136; 3,135; 2,948 | same | match |
| Rank correlation, income vs. health index | 0.82 | 0.816 | match |
| Same, economic index | 0.71 | 0.705 | match |
| Bend, share explained: bent line / straight line / log line | 67.1% / 60.3% / 65.2% | 67.1% / 60.3% / 65.2% (finer grid) | match |
| Bend location | about $110,000, range $109,000-$112,000 | $109,800 on a 901-point grid | match |
| Slope below / above, per $1,000 | 0.66 / 0.18, about 27% | 0.66 / 0.18, 27% | match |
| Rank correlation below / above the bend | 0.71 / 0.57 | 0.71 / 0.56 | match (0.565 rounds either way by bend choice) |
| Spread around the line, below / above | 18.6 / 12.5 | 18.6 / 12.6 | match |
| Income table (5 groups x 4 measures, group medians) | as in findings | identical | match |
| Diabetes drop, $31k to $56k / $102k to $197k | 6 / 2 points | 6.0 / 1.9 | match |
| Health index 10th-90th spread by income group | 26 / about 40 at $79,000 / 13 | 28 / about 40 at $72,000 / 17 | **fixed**: the old numbers came from the 50-group file while the sentence and the obesity numbers use the 20 groups |
| Obesity 10th-90th spread, lowest / highest group | 18.4 / 11.3 | 18.4 / 11.3 | match |
| State range | 0.55 ND to 0.86 NJ | 0.55 ND, 0.86 NJ | match |
| States with a bend fit; rising above the bend | 45; 45 | 45; 45 | match |
| Median slope above as share of below | 29% | 29% | match |
| Median gain from the bend; top and bottom states | 3.9; CT 11.9, CO 10.0, NJ 9.8; ND 0.4, MS 0.6, AR 0.7 | same | match |
| Finding 6 correlations (12 values) | as in findings | identical at 2 decimals | match |
| Within-county rank correlation, income / index | 0.74 / 0.79 | 0.742 / 0.786 | match |
| County table (8 values) | 0.82, 0.70, 0.73, 0.70, -0.25, -0.33, -0.31, -0.16 | 0.817, 0.704, 0.733, 0.698, -0.250, -0.327, -0.310, -0.156 | match |
| CHR blanks: overdose / suicide / life expectancy | 1,080 / 675 / 78 | same | match |
| Blank share and population share | 36.6%, 4.4%; 22.9%, 2.4%; 2.6%, 1.2% | same | match |
| Median population, blank vs. with value (overdose) | 8,160 / 49,431 | 8,160 / 49,432 | match |
| Viz note "more than 1 in 3" / "nearly 1 in 4" counties blank | | 36.6% / 22.9% | match |
| Viz note "a neighborhood of about 4,000 people" | | mean 4,036, median 3,817 | match |
| Overdose rates are crude; suicide gap | crude; 0.7 | max gap 0.00000000000003; 0.73 | match |
| Income allocated, national / typical / lowest / highest fifth | 37.8 / 37.4 / 41.3 / 33.9 | same | match |
| All income allocated | 17.8 | 17.8 | match |
| Employment, insurance, rent, SNAP allocation rows | as in DATASETS | identical | match |
| Employment allocation 2015-2019 / 2020-2024 | 9.0 / 11.5 | 9.0 / 11.5 | match |
| Income margin of error, typical / lowest / highest fifth | 20.5 / 27.4 / 17.6 | 20.6 / 27.4 / 18.0 | **fixed**: the coverage script counted Census annotation codes (negative numbers, used for top-coded incomes and too-few-cases tracts) as margins, which pulled the median down. Script corrected; 77,167 tracts have a real margin |
| Share above 200% of poverty, typical margin | 8.7 points | 8.7 | match |
| Margin over half the estimate: unemployment / SNAP / uninsured | 92.6 / 62.6 / 59.6 | same | match |
| Obesity interval width, value; relative width range | 9.8, 34.1; 19%-36% | same | match |
| PLACES file: tracts, matches, measures | 83,522; 83,508; 40 | same | match |
| Kentucky and Pennsylvania measures | 5, listed | same 5 | match |
| States missing social-needs measures | 9 listed | same 9 | match |
| Food insecurity coverage, "39 states and DC" | | 40 places | match |
| Tract families; one-to-one; largest | 68,562; 56,496; 67 | same | match (wording fixed, see words) |
| Counties with blank labor force change | CT planning regions, AK 02063 and 02066 | same 11 counties | match |
| All 2,948 county codes found in CHR | | yes | match |
| README: 15 economic and 18 health measures | | 15 and 18 in the page | match |

## Words

| Text | Where | Source | Result |
|---|---|---|---|
| "Every U.S. census tract and county plotted" | page description | filters drop tracts and counties; KY and PA out | **not supported, fixed** to "U.S. census tracts and counties plotted" |
| Economic index is "the twelve measures from median household income through cash public assistance" | viz notes | list also holds income per person, which is not in the index | **not supported, fixed**: now names the two measures left out; income per person now says "not in the index" |
| "two Alaska areas that did not exist in 2015-2019" | viz notes | they were split from Valdez-Cordova (02261) in 2019; the 2015-2019 file has 02261 | **partly supported, fixed** to "whose county codes are not in the 2015-2019 data" |
| "Households paying 30%+ of income for housing" | measure label | B25140 counts "Over 30 Percent" | **partly supported, fixed** to "over 30%" |
| "People above 200% of poverty line" | measure label, findings | C17002 "2.00 and over" | **partly supported, fixed** to "at or above" |
| "77,919 with PLACES estimates (Kentucky and Pennsylvania drop here)" | DATASETS | KY and PA do have 5 PLACES measures | **partly supported, fixed** to "estimates for the measures based on 2023 survey data" |
| "56,496 are a single tract that kept the same boundaries" | DATASETS | 56,496 pair one 2010 tract with one 2020 tract; 56,321 also keep the same tract code | **partly supported, fixed** |
| ACS release date "(check)" | DATASETS | Census Bureau: public release January 29, 2026 | **filled in** |
| "We flag tracts where ... coefficient of variation passes 30% ... (check)" | DATASETS | never run | **fixed**: run for income (4.8% of tracts) |
| Fourteen index measures "from obesity through short sleep" | viz notes | list order | supported |
| Food insecurity etc. only for 39 states and DC | viz notes, labels | PLACES file | supported |
| PLACES uses county and tract poverty | viz notes, findings, DATASETS | CDC FAQ, Dec 11, 2025, quoted in DATASETS | supported |
| Counted deaths "built from death certificates", "not modeled" | viz notes | CHR codebook: NCHS mortality files | supported |
| Year ranges on death measures (2021-2023, 2019-2023) | measure notes | CHR codebook as recorded in DATASETS | supported (not re-read in this pass) |
| "Kentucky and Pennsylvania are not shown" because no 2023-survey measures | viz notes | PLACES file | supported |
| "Short sleep (under 7 hours)", "Depression (ever diagnosed)" | labels | PLACES measure definitions | supported |
| Orange line "is the middle (median) [tract] at each step" | legend | page code: running median | supported |
| Chetty et al. find the link steepest at low incomes and continuing up | findings | `analysis/literature.md` notes | **partly supported, fixed**: "steepest at low incomes" holds per dollar, not per income percentile; reworded to "larger gains per dollar at lower incomes" |
| Kong and Zhang 2020 say the link is partly built in | findings | literature notes | supported as noted; not re-read in this pass |
| "steepest at the bottom, still rising at the top" | framing | findings 3-5 | supported |
| "Correlation is not cause" | viz notes | | supported |

## Not checked by Claude

- The page in a browser (hover text, state filter, county switch, link options). The decoded data and the
  page's rank correlation were checked in Python.
- The literature papers themselves, beyond the notes in `analysis/literature.md`.

## Independent tie-out (fresh agent, November 15, 2026)

The agent saw only `DATASETS.md`, `dist/index.html` and `README.md`, downloaded every source again, and rebuilt
with its own code. Its working notes stay outside the repo.

**Matched:**
- Every embedded value and blank in both views (33 tract and 36 county columns, within half a storage step).
- Both GEOID sets, every filter count and the family counts.
- Every number in the source coverage check.
- Every findings statistic it recomputed: correlations, bend fit, income groups, states, within-county results
  and the county table.
- The PLACES method claims, checked against CDC's pages.
- The County Health Rankings years.

**Differences found, and what was done:**

| Item | Result |
|---|---|
| Tract tooltip showed "DoÃ±a Ana, NM" (PLACES name read with the wrong text encoding) | **fixed** in the viz build |
| Rent share 51.0 and 9.0 are Census stand-ins for "50.0% or more" and "10.0% or less" (4,881 and 271 tracts) | **fixed**: tooltip shows the cap; viz notes and DATASETS say so |
| 541 tracts at the $250,001 income cap not noted on the page | **fixed**: tooltip shows "$250,000 or more"; notes say so |
| "Strongest link of any economic measure": income per person is 0.818 vs. 0.816 at tract level | **partly supported, fixed**: DATASETS now says tied at tract level, highest at county level; findings give both values |
| Median line took the upper middle value for even groups; legend said "middle tract" | **fixed**: true median, legend reworded |
| 49,431 should round to 49,432 | **fixed** |
| "Moved from December 2025" not on the Census page | **removed** |
| "Fewer than 10 deaths" cutoff not in the codebook (data fit it: smallest count shown is 10) | **partly supported, reworded** |
| "One more year of deaths than the 2025 release" | **not supported, removed** |
| "NCHS multiple cause of death files" (codebook: "NCHS - Mortality Files") | **reworded** |
| "Before 2024, under 50 total people" | **could not check, removed** |
| "Part of why unemployment relates weakly" | **reworded** to "may be part of why" |
| "Mostly small rural counties" (small checked, rural not) | **reworded** to "small" (DATASETS and viz notes) |
| Social-needs measure notes said "39 states" | **fixed** to "39 states and DC" |
| "Counted deaths ... not modeled" (life expectancy is a life-table figure; suicides age-adjusted) | **reworded** in viz notes |
| Gini index grouped under "Assistance and coverage" | **moved** to Income |
| Method lines open to more than one reading: rank base, percentile formula, bend grid, state bend refit, "some or all filled in" | **clarified** in DATASETS |

**The agent could not check:**
- ACS background claims ("about 1 in 8 households," 2020 weighting, CPI-U-RS, the 2015-2019 release date).
- The relationship file date and the CDC WONDER API limit.
- The README's rebuild steps (it was not shown the scripts).
- The page in a real browser. It ran the page's correlation and median-line code in Python instead, and those
  worked as described.

## Numbers added in the post (step 2a)

| Claim | Where | Recomputed | Result |
|---|---|---|---|
| 2,869 counties with income and life expectancy; rank correlation 0.73 | chart 01, post | 2,869; 0.733 (`scripts/31_charts.py`, same as `county_results.json`) | match |
| Middle county, lowest and highest of 20 income groups: 70.7 and 80.8 years, at about $41,000 and $113,000 | box, post, chart 01, alt text | 70.7, 80.8; $41,278, $112,816 | match |
| Life expectancy steeper at the low end, still rising at the top | post | county bend fit: 0.21 years per $1,000 below about $75,000, 0.07 above | match |
| Oliver County, N.D.: 1,839 people, 107.9 years, published range 79 to 137 | chart 01 label, alt text | CHR v147 107.92, 78.97 to 136.87; ACS population 1,839 | match |
| Typical tract obesity 34%, coronary heart disease about 6% | index section | medians 34.1, 6.2 | match |
| Every tract has all 14 health measures | index section | minimum health_n 14 | match |
| Dwyer-Lindgren 2017: 60% (socioeconomic and race group), 41% (log income alone), 2009 | box | JAMA full text, abstract and Tables 1-2 | supported |
| Chetty 2016: life expectancy rises with income at every level; tax records matched to death records | box | `analysis/literature.md` quote: "no dividing line above or below which higher income was not associated with higher life expectancy" | supported |


## Numbers added in the post (step 2e)

| Claim | Where | Recomputed | Result |
|---|---|---|---|
| Five lowest life expectancy counties, all South Dakota: Buffalo 52.9, Dewey 57.3, Oglala Lakota 58.4, Corson 58.5, Todd 58.5 | Common questions | CHR v147 for the 2,948 chart counties: 52.94, 57.30, 58.37, 58.51, 58.55 | match |
| Buffalo County range 48.8 to 57.1 | Common questions | v147_cilow 48.79, v147_cihigh 57.09 | match |
| Obesity 45.8% and 23.6%, diabetes 20.2% and 8.6%, lowest and highest of 20 income groups (about $31,000 and $197,000) | Common questions | 45.8, 23.6; 20.2, 8.6; $30,867, $197,000 | match |
| Fentanyl post is "An Interactive Map" by county | link text | its POST.md title | supported |
| County life expectancy bend about $75,000; above it rises about 36% as fast | chart 01 label, post, email | county_results.json: k $75,228, slope ratio 0.364 | match |
| No county tops about $182,000; 2,841 tracts do | post | county max $181,765; tracts above it 2,841 | match |


## Community spotlight series: the 10 picks (Step 1)

Script: `scripts/79_spotlight_tieout.py`, output `analysis/spotlight/tieout_spotlight.csv`. Every check recomputes a figure by a second path. 92 of 93 pass (rerun Dec. 7, 2026, with Helena-West Helena and Elaine, R030, in place of Owsley County).

| Check | Second path | Result |
|---|---|---|
| Poverty, unemployment, vacancy in the key measures table (10 picks, 30 values) | ACS 2020-2024 counts from the separate history pull, summed over the same tracts | match, all within 0.05 points |
| Neighborhood median household income (interpolated from B19001 bins) | Must sit inside the range of its tracts' own published medians | inside for all 10 |
| Fair or poor health, diabetes, high blood pressure, mental distress (9 picks, 36 values) | Same PLACES values, weighted by ACS total population instead of PLACES adult population | 35 within 1 point. Clarksville fair or poor health 29.4 vs. 30.7: the two tracts differ (36.1 and 23.2), and PLACES counts 2,178 people in tract 9505.02 where the ACS counts 1,692, which shifts the weights. We keep the PLACES adult weights. |
| Tract life expectancy (9 picks) | USALEEP US_A.CSV read directly, mapped to 2010 tracts, weighted by 2010 population | match, all within 0.05 years |
| Pine Ridge life expectancy | USALEEP covers 21% of the area's 2010 population, under our 80% rule, so the table uses County Health Rankings for Oglala Lakota County: 58.37 vs. U.S. 77.55 | used county figure, labeled |
| Population drop: West Dayton 74% since 1970, North Birmingham 67% since 1980, West Baltimore 59% since 1970, El Paso 58% since 1970, Flint 50% since 1990 | Recomputed from tables.md | match, all within 0.5 points |
| Timeline facts, dates and quotes | Sourcing pass: each entry opened at its source and graded (`analysis/spotlight/sourced/<id>.md`) | about 160 entries, 3 still weak (Clarksdale 2, McDowell 1), pull list in `analysis/spotlight/PULL_LIST.md` |

### Independent tie-out (fresh agent, blind to our numbers)

Code and output: `analysis/spotlight/independent/check.py`, `results.csv` and `REPORT.md`. The agent worked only from DATASETS.md and the tract lists. It pulled the ACS, PLACES and USALEEP data again from the source.

| Check | Result |
|---|---|
| Key measures table, 100 values (10 picks x 10 measures) plus U.S. values | The 90 values for the nine picks other than Helena and Elaine match to 0.05 or better (median income to the dollar). Helena and Elaine (R030), which replaced Owsley County on Dec. 7, 2026, is checked by `scripts/99gz_helena_tieout.py` and the Helena independent tie-out below. |
| Then-and-now history, 173 values (population, share Black, poverty, 1970 to 2020-2024) | all match |
| 1970 and 1980 fit | Values match. The agent's fit is higher than ours for 10 pick-years because DATASETS.md described fit loosely. Our code uses overlap over union, which is stricter. DATASETS.md now says so. Under our rule, North Birmingham 1970 (0.67), Flint 1970 and 1980 (0.80, just under) and Clarksdale 1980 (0.77) stay hidden. |
| Could not check | 1970 and 1980 for the 5 rural picks (no tracts then, and Helena's 1980 fit is 0.023); margins of error; Pine Ridge tract life expectancy (21% coverage, county figure used by both). |
| Flags raised | Clarksville TX: ACS poverty 23.1% (2008-2012) to 14.8% (2020-2024) while SNAP stays near 29%; the area has about 4,000 people, so the margin of error is likely wide. Two 9-byte NHGIS 1970 and 1980 crosswalk files in `data/raw/nhgis/` are failed downloads ("Not Found"), not crosswalks. |

### Changes after Eric's read (Nov. 19, 2026)

| Change | Check | Result |
|---|---|---|
| McDowell life expectancy switched to the county figure | key_measures.csv R007 vs. CHR v147 fipscode 54047 | 65.54 = 65.54; U.S. 77.55. Own tie-out rerun: 87 of 88 pass (the USALEEP check now skips R007; the Clarksville gap is unchanged and explained) |
| New health charts | values printed by 81_spotlight_charts.py vs. a separate PLACES and CHR read | Birmingham COPD 15.2 / 7.2 / 8.3 / 6.6; El Paso diabetes 31.5 / 16.2 / 12.9 / 12.0; life expectancy Coahoma 65.3, Mississippi 72.5; Oglala Lakota 58.4, South Dakota 77.4; Red River 70.6, Texas 77.2; U.S. 77.6. All match |
| Share below 200% of the poverty line (chart 03, all 10 posts) | Under-100% share from the same C17002 pull vs. key measures poverty (B17001), 4 picks; under-100% share from NHGIS C20 vs. history_final poverty, 1990 and 2000, 4 picks | all match to 0.1 point. Alt text values are generated from below200.csv and history_final.csv with the chart's own rounding |
| West Dayton health over time (chart 04, Nov. 23) | first and last values from a separate read: 2023 from the local PLACES 2025 file, 2014 from per-tract 500 Cities 2016 queries | diabetes 24.8 / 29.0, COPD 13.1 / 15.2, frequent mental distress 18.9 / 22.6, high blood pressure 2023 54.9: all match |
| Dayton 1940 race by HOLC grade (West Dayton post) | area split vs. whole-tract assignment to the largest grade | nonwhite share: A 1.0 / 0.9, B 0.3 / 0.3, C 0.5 / 0.5, D 24.8 / 23.2. D holds 96.5% of nonwhite residents in graded areas. Post rounds to about 25%, 1% or less, 97%: consistent |
| Dayton then and now, same land (West Dayton post, chart 01c) | land-share split vs. whole-tract assignment to the zone covering most of each tract | homeownership 1940 / now: west side D 31.0 / 38.0 vs. 30.7 / 36.0; other D 23.5 / 44.2 vs. 25.7 / 39.8; A-C 51.7 / 54.7 vs. 53.0 / 54.8. Same direction: other D areas rose more. West Dayton land: own 38.7 / 34.0 vs. rest 41.8 / 49.9; home value 73% / 58% of the rest |
| West Dayton food access (post text and map 05) | USDA atlas flags read straight from the CSV; store counts printed by the script and checked on the map | low income 6 of 6; low access at half mile 5 of 6 (all but tract 2), at 1 mile 2 of 6 (41, 703). Inside the tracts: 0 full grocery, 2 smaller grocery, 11 convenience or dollar, 2 fast food. Kroger 900 N. Gettysburg in tract 3800, USDA end date 2008-10-15, matches WYSO 2017. Gem City 0.48 miles outside |
| West Dayton transportation and food insecurity (post text and chart 05a) | ACS and PLACES pulled by script; tract values listed in the CSV and the weighted average recomputed by hand from them | no vehicle 21.1% (1,228 of 5,824) vs. county 8.5%, U.S. 8.4%; LACKTRPT 23.9% (tracts 21.5-26.5) vs. 9.2%; FOODINSECU 46.6% (tracts 42.1-49.8) vs. 17.2% |
| West Baltimore transportation and food insecurity (Food section text and chart 05a) | Same scripts with U039; ACS tract sums and PLACES tract rows in the CSV | no vehicle 60.2% (5,529 of 9,177) vs. Baltimore city 26.7%, U.S. 8.4%; LACKTRPT 24.5% vs. 9.2%; FOODINSECU 49.5% vs. 17.2% (9 tracts) |
| West Baltimore food access (Food section) | FARA 2019 CSV filtered to the nine tracts; live SNAP feed (FNS ArcGIS) filtered to stores inside the dissolved tract outline | FARA: 8 of 9 tracts present (24510280600 created 2020), all 8 LowIncomeTracts=1, LAhalfand10=1 in 4 (150100, 150200, 160300, 160400); SNAP inside: 1 Supermarket (Save A Lot, 1101 Pennsylvania Ave), 4 Grocery Store, 20 Convenience Store, 1 Farmers and Markets |
| West Dayton residents' jobs, 2002-2010 (post text, The jobs go) | LODES RAC summed by script; county shares printed as a check | jobs 7,958 to 4,549 (-42.8%); manufacturing 1,076 to 415 (-61.4%), share 13.5% to 9.1% (county 15.3% to 10.6%); population 20,459 to 16,017 (-21.7%) |
| West Baltimore residents' jobs, 2002-2022 | LODES RAC (Maryland) summed by script; Baltimore city printed as a check | jobs 8,769 (2002) to 5,987 (2022), -31.7%; manufacturing 494 (5.6%) to 257 (4.3%); city manufacturing 18,412 to 8,873 |
| West Baltimore unemployment (post text, The jobs leave) | history_final.csv rows printed by script | 8.33 (1970), 22.32 (1980), 17.78 (1990), 20.93 (2000), 25.71 (2008-2012), 12.85 (2020-2024) |
| West Baltimore population 1940-1960 (chart 02, People leave) | Overlay script prints chosen tracts, fit and sums; city totals compared with published census counts | 1940 81,689; 1950 85,527; 1960 63,574 (fit 0.871, 12 tracts each); 1950 to 2020-2024 -77.9%; 1950s -25.7%; 1960s -27.5% |
| West Baltimore work (chart 02c, The jobs leave) | Script prints a measure-by-year pivot; city totals checked for plausibility | With a job, West Baltimore: 53.1, 55.0, 52.1, 44.6, 34.3, 40.0, 36.4, 37.9, 42.5 (1940-2020-24); city 50.5, 53.5, 53.8, 56.1, 50.9, 55.1, 50.5, 54.2, 59.1. Labor force: 62.0, 60.6, 59.0, 48.6, 44.1, 48.6, 46.0, 51.0, 48.7. Prime-age with a job 2020-24: 58.6 vs. city 77.6; men 57.2 vs. 78.4 |
| North Birmingham work, jobs, home values (new section The jobs next door) | Scripts print pivots; county home value medians checked against published ACS B25077 | With a job 42.7/55.0 (1980), 43.4/58.6 (2020-24); prime age 64.2/78.1; LFP 51.2 -> 46.4; unemployment 16.6 (1980), 29.3 (2008-12), 6.5 (2020-24); jobs in tracts held by residents 346/10,211 (2002), 128/6,617 (2022); mfg share of employed residents 26.0/18.4 (1980), 10.0/8.7 (2020-24); median value 2024$ 78,000/149,300 (1980), 72,900/240,000 (2020-24); county ACS check 142,307 vs 142,300 (2012), 240,030 vs 240,000 (2024) |
| North Birmingham food insecurity | Script prints | FOODINSECU 54.5 (North Birmingham), 49.5 (West Baltimore), 46.6 (West Dayton), 17.2 (U.S., 40 states) |
| North Birmingham schools | Script prints yearly counts | Regular schools inside the tracts and students: 10 and 4,423 (1986-87); 8 and 3,434 (1990-91); 7 and 3,111 (2000-01); 4 and 2,352 (2010-11); 2 and 1,280 (2020-21); 3 and 1,518 (2023-24, incl. i3 Academy charter, 420) |
| El Segundo homes, people per home, crowding, birthplace (charts 02-people-homes, 03b, 03c) | Scripts print each series; 2020 decennial counts checked against 2020-2024 ACS for size | Homes 13,251 (1960), 9,512, 7,942, 7,366, 6,787, 6,274 (2010), 6,540 (2020); people per occupied home 4.40, 3.87, 3.45, 3.54, 3.23, 3.02, 2.62; population 1960 50,505 (fit 0.942); crowded 54.4/25.1 (1960), 8.8/5.3 (2020-24); poverty U.S.-born 58.51 (5,412/9,249; MOE 6.9), foreign-born 57.2 (MOE 10.6), county 17.5/23.2; same home 5 years earlier 41.2/31.7 (1960), 55.9/55.2 (2000); foreign-born arrived 2010 or later 22.4/22.9; split of 1960-2020 drop: homes 57%, people per home 43% |
| El Segundo diabetes and age (chart 04b) | Script prints | 65+ share 28.7 vs 17.7; expected at Texas 2023 rates 14.2; PLACES observed 31.5 (county 16.2, expected 12.0) |
| El Segundo manufacturing share and work | Scripts print pivots | Manufacturing share of working residents 30.3/17.3 (1970), 30.1/18.8 (1980), 8.8/6.5 (2020-24); working residents 8,273 (1970), 4,291 (2020-24); with a job 47.2 (1960), 32.1 (2000), 38.7 vs county 59.0 (2020-24); prime age 58.3 vs 75.9 |
| El Segundo health insurance (chart 07, Sick and uninsured) | Script prints a measure-by-area pivot with margins of error | Uninsured 19-64: 58.2 (MOE 7.6) / 30.5 / 22.8 / 11.7 (El Segundo, county, Texas, U.S.); children uninsured 15.9, on Medicaid 77.9; adults on Medicaid 15.1; employer-only 19-64 10.7 vs U.S. 57.3; noncitizens uninsured 48.4 (MOE 13.4); KFF 15% FPL and $4,098 quote checked on the page; work requirement scope checked on KFF page (expansion group or waiver) |
| El Segundo independent tie-out, 2026-11-26 (fresh agent, own code from raw ACS, NHGIS, PLACES, BRFSS, QCEW and source documents) | Every value in the post, charts, alt text; quotes and page cites; policy claims | All numbers matched except: U.S.-born poverty shown as 58% (58.51%, stored rounded then rounded again) **fixed** to 59%; 03c margins overstated (10/14) **fixed** to 7/11 with the proportion formula; 1960 counts may include land ceded in 1967 **noted** in chart and text; citation placement (4.34 miles to IBWC, "net" 437 removed, DOL 1999 dropped for Levi figures) **fixed**; three overstated claims (substandard, Tays "still in use", Farah 1974-77) **fixed**; homes after 2010 total vs occupied **fixed**; "only 15%" Medicaid **fixed**; subsidy end date link **fixed**. Texas Observer and El Paso Inc. checked by Claude on archived pages; Mapping Inequality and USALEEP not rechecked here (covered by the Nov. 19 tie-out). |
| North and East Flint story-first numbers, 2026-11-26 (Claude's own, `scripts/99ag_flint_tieout.py`) | 2020 and 2010 counts re-pulled from the redistricting files for the same tracts vs. NHGIS; ACS C27007 and B27010 re-pulled by a separate query; 34 post sentence numbers checked against the analysis CSVs at display rounding | 45 of 45 match. 2020: people 11,704, white 4,886, Black 5,476, homes 5,794, vacant 968; 2010: 16,483, 7,913, 7,266, 8,297. Medicaid 19-64 65.9 (MOE 4.7), uninsured 10.7 (MOE 2.8), employer-only 19.5. Change in people -12.9/-19.7/-29.0 (rest of Flint 2010s -19.1); children 2010s -30.6, adults -28.3; Black 2010s -24.6; homes -43.1% since 1990, 2,503 lost in the 2010s; Wards 3+4 85.1% of tract land, Ward 5 10.7%; 534 single-family demolition permits 2015-2019. A first run failed two B27010 checks because the check summed ages 19-34 only; the check was fixed, not the post. |
| North and East Flint words check, 2026-11-26 (fresh agent; MCRC, FWATF, Highsmith dissertation and 2009 article, Hanna-Attisha, CMS, MDHHS, KFF, Michigan Public, City of Flint, Flint Beat, RACER, Commons) | Every sourced sentence, quote, page cite, alt text and photo credit | 15 findings, all **fixed**: interchange was in Floral Park, not St. John (Highsmith p. 413), and the reasons quote now comes from Highsmith; FWATF pages switched to printed numbers (39; 7, 16, 21); 1977 cite pp. 464 and 476; Buick City $300 million and 1985 opening reworded; RACER "sold most of the site"; "peak" dropped from 1960 population; $580 earnings route added; 625,000 attributed to the October 2026 release; Sentinel credit; hero alt and photo credits added; "hazardous" quote marks dropped from the MCRC sentence; permit and ward layers attributed to ArcGIS with publisher unconfirmed. Tract 22 location of the Wards 3-4-5 point is our own overlay (not checkable against the study). |
| North and East Flint independent tie-out, 2026-11-26 (fresh agent, own code from NHGIS, Census API 2000/2010/2020 and ACS 2012/2024, fresh TIGER, PLACES, USALEEP, CDC API, HOLC, ward and permit files, source PDFs) | Every number in the post, charts and alt text | All computed numbers match. Differences: Buick City map point was 902 E. Hamilton, not an address RACER lists; **fixed** to 1051 E. Hamilton (RACER; tract 980100, the plant site) and wording "an address RACER lists." 534 single-family permits cover 519 parcels; **fixed** to "houses on 519 parcels." HOLC map alt text omitted C grades (tracts: 22.5% D, 16.3% C, 0.5% B, 55.5% not graded); **fixed**. 1977 page cite and task force page numbers (already fixed per words check). U.S. life expectancy 78.65 by the agent's 2010-population weighting vs 78.7 in the series table; **no change** (same 78.7 in all five posts; gap rounds to 8.8 either way). Not checked: CMS waiver letter (access denied; checked by the words check from a saved copy), journal note 26 (paywalled; same figures in dissertation p. 472 note 151), the health-index half of the bottom-20% claim. |
| North and East Flint food and water additions, 2026-11-26 (Claude's own, `scripts/99ag_flint_tieout.py`, 20 new checks) | PLACES FOODINSECU, FOODSTAMP, LACKTRPT re-read from the parquet for here, Genesee, Michigan, U.S.; tract range; USDA Atlas half-mile and 1-mile flags; SNAP records at 1916 Davison Rd and 3838 Richfield Rd | 65 of 65 match overall. Food insecure 47.5 / 20.9 / 16.8 / 17.0; food stamps 54.0 / 21.3 / 16.1 / 14.2; transportation 24.6 / 11.1 / 9.1 / 9.1; tract range 33.6 to 63.3; LILA half mile 8 of 8, 1 mile 4 of 8. The first draft said "at least 34%" in every tract (min 33.6); **fixed** to "ranges from 34% to 63%." |
| North and East Flint food independent tie-out, 2026-11-26 (fresh agent, own code; PLACES checked live against Socrata cwsq-ngmh) | Every number and claim in the food paragraphs, chart, alt text, caption and Food bullet | All numbers match. Davison Road Kroger is about 6 m outside the eight tracts (tract 002600, across Davison Rd from 002300), not inside; **fixed** to "just outside these tracts." Marketplace's eight months reach back to fall 2014; **fixed** to "By May 2015." Not checked: 2010 vs 2020 tract fit for the Atlas codes (same codes); Atlas and SNAP files not re-downloaded. |
| North and East Flint food and water words check, 2026-11-26 (fresh agent; Scientific American, Michigan Public, CDC PLACES definitions, ERS documentation, Marketplace) | New water and food sentences | 15 findings; **fixed**: "The lead came from pipes" opener now attributed to Edwards; road salt is his point about U.S. rivers, not a Flint finding; "other contaminants"; Oct. 16, 2015 date; food insecurity gloss now CDC's numerator (food ran out, no money to buy more); transportation gloss; USDA flag defined as 500 people or a third of residents beyond half a mile; alt text and legend wording matched. Kroger at 3838 Richfield Rd (inside tract 002400, SNAP-authorized since 1991, no end date) now named in the post; Eric confirmed it is open (2026-11-26), and confirmed Royal Fresh at 1916 Davison Rd is open. |
| North and East Flint GM share of county jobs, 2026-11-26 (Claude's `scripts/99ag_flint_tieout.py`; fresh tie-out agent with its own QCEW download; fresh words-check agent) | 33,000 GM workers (Highsmith p. 9) over 175,246 QCEW 1997 Genesee jobs; Lexington comparison (3,212 positions, 27% of March 2025 Dawson County jobs) | All match: 18.83% (about 19%); agent recomputed Lexington 3,212 / 11,868 = 27.06% from the QCEW API; Lexington link loads. Words check **fixed**: "much of the county's work" changed to "a large share of the county's jobs"; "average number of jobs"; "similar reliance" (GM many plants, Tyson one); March 2025 restored to the Lexington share; method bullet spells out rounded count over 12-month average vs one month. Not checkable: whether Highsmith's 33,000 is a point-in-time or payroll count; his p. 9 says "following the closure" of Buick City while p. 479 dates the closing to 1999, and the post says only "fell to 33,000 in 1997." |
| North and East Flint Medicaid expansion comparison and "What could happen after March 1", 2026-11-27 (Claude's `scripts/99ag_flint_tieout.py`, 15 new checks; fresh tie-out agent with own ACS and CMS pulls; fresh words-check agent) | Five-neighborhood Medicaid and uninsured 19-64 (ACS C27007, B27010); Michigan unwinding renewals June 2023-May 2024 (CMS renewal file, updated rows); share of decisions over 45 days, Michigan vs Ohio monthly median (CMS PI file); budget, staffing, quotes, Arkansas, Michigan 2020, CHRT, Urban, court ruling and CMS option against sources | 81 of 81 match. Agent: all 10 ACS shares match (MOE 2.2-7.6); 1,100,145 disenrolled, 80.4% procedural (Original-only rows would give 168,440 and 15.0%, so the updated rows matter); MI median 2.7%, OH 15.2%; quotes exact. **Fixed**: request and enacted budget cover SNAP and Medicaid work rules; Urban framed as fewer with Medicaid in 2028 than without the rules, range depends on state mitigation; ruling date not in the cited AG release, now "announced Nov. 2" with the release's quoted words; expansion paragraph no longer implies cause; El Segundo immigration sentence replaced; "faster than Ohio"; Sommers wording ("no clear change," red tape suggestion); 2020 rule "blocked on March 4, 2020"; plain words for procedural and disenrolled; CHRT caveat on the 40,000; six-month renewal start cited to testimony; chart title and subtitle. Ohio county JFS role cited to the Ohio Auditor 2020 report (PDF did not download; quote seen in search excerpt). West Dayton and El Segundo both have 7,033 adults 19-64; both pulls independent, coincidence. Not checked: KFF expansion page (loads by script; status well established); scope of the court's stay beyond the release's words. |
| Clarksdale story-first analyses, 2026-12-06 (Claude's `scripts/99be_clarksdale_tieout.py`, 65 checks) | Population by race 1900-2020 (NHGIS county tables and B18); farms and sharecropper farms 1920-1950 (NHGIS agriculture tables); crop receipts, hired farm labor and farm jobs 1969-2022 (BEA CAINC45, CAEMP25S/N) in 2022 dollars (CPI-U annual average); 1949 crops sold (1950 Census of Agriculture); jobs by industry (SIC and NAICS kept apart); health care jobs by owner (QCEW 2019-2024) | 65 of 65 match. BEA's 2020-2022 drop in private health care jobs (1,864 in 2019 to 1,203 in 2022) lines up with the hospital's move to a public owner in 2021: local government jobs rose from 1,524 to 1,939, and QCEW counts 471 hospital jobs under local government in 2022. Health care jobs from all owners were 1,618 in 2021 and 1,567 in 2022. Independent tie-out done 2026-12-06 (next row). |
| Clarksdale independent tie-out, 2026-12-06 (fresh agent, own code, fresh downloads: BEA CAINC45/CAEMP25S/N zips, FRED CPIAUCNS, QCEW 2014-2024, NHGIS extract 23) | All five Clarksdale CSVs (about 830 cells) and every labeled value on charts 01c, 01d, 05 and 06 | All values match; no numeric differences. Findings fixed: (1) cotton acres tables and crop years 1929/1934 documented, `cotton_crop_year` column added; (2) farm operator race is NHGIS "Colored"/"Non-white", column renamed `nonwhite_operated`, edit 3 wording fixed; (3) `nonwhite_full_owner` defined as full owners only; (4) 1900 NT7 "Other Colored" read as all nonwhite, documented; (5) chart 06 note on the 2021-22 government rise; (6) "one race" wording now "from 2000 on" in chart 01c, edit 5 and DATASETS; (7) 2024 QCEW drop (1,216) noted, no post claim; (8) 1944 and 1949 markers sourced to Holley (EH.Net), already cited in the post; (9) "farm owners" changed to "farm operators". Hospital sale confirmed in CHS 2020 Form 10-K, which replaces the Becker's citation (Becker's returned 403). Not checked: locator map geometry (tract count only). |
| McDowell County story-first analyses, 2026-12-06 (Claude's `scripts/99de_mcdowell_tieout.py`, 50 checks) | Coal tons re-summed with openpyxl from the state workbook; BEA CAEMP25S/N and CAINC4 re-read with the csv module; ACS 2020-2024 and 2020 PL re-pulled from the Census API; history_final, below200 and key_measures rows checked against the text of POST_v2.md | 50 of 50 pass: tons 20.24/14.57 (1957/58), 9.2/7.3 (1980/90, -21%); mining jobs 9,523 peak (1976), 7,601/1,676 (1980/90, -78%), 823 (2022); wages share 74/64/39/35 and transfers 19/31/40/55 (1969/1981/1989/2025), U.S. transfers 19 (2025); Social Security 54 vs 31, SSI 18 vs 5; Medicaid 19-64 53/50/24/16; uninsured 19-64 15 vs 12; vacancy 20 (2020 census) vs 33 (ACS 2020-24), 16 (1990), 18 (2010), 26 (ACS 2008-12); tract population 21,885 to 10,469 (-52%). Independent tie-out not yet run. |
| McDowell steel driver, jobs outside mining and tie-out fixes, 2026-12-06 (Claude's `scripts/99de_mcdowell_tieout.py`, second pass, 30 new checks) | EIA MER table 6.2 re-read with the csv module; USGS DS140 re-read with openpyxl; BEA CAEMP25S/N re-read with the csv module; NBER county counts; Census API SF1 2000/2010; WaPo ARCOS county_annual14 and pop_counties re-read with the csv module; text checked against POST_v2.md or `analysis/spotlight/story_first/mcdowell_edits.md` | 80 of 80 pass: coke-plant coal 94 (1973) to 41 (1982), -57%, -85% by 2020; 104/29/14 (1950/2000/2020); power coal 92/389/594/1,045/436, peak 2007; steel imports 13% (1973), 20% (1982); jobs outside mining 7,541/8,203/6,296/4,071 (1969/1980/1990/2022), peak 1980; 1980s drop 29.4% vs 1960s 29.0%; 2000-10 people -19%, housing units -17%; pills 15.2M, 96 per resident per year, rank 66 of 3,034. Independent tie-out fixes folded in: 1901 builder wording, key measures panel relabeled "McDowell's coal camps" (R007 only), coal series end relabeled, withheld mining years shown as gaps, two western tracts explained, ARCOS and SF1 sources documented. |
| McDowell life expectancy rank and empty homes over time, 2026-12-06 (Claude's `scripts/99de_mcdowell_tieout.py`, third pass, 17 new checks) | CHR 2026 supplement v147 re-read with the csv module; NHGIS extract 26 (A43, CM9, CN0, 1940 NT43/NT44) re-read with the csv module, 2010-tract set rebuilt from the Census 2020-2010 tract relationship file; text checked against POST.md or `analysis/spotlight/story_first/mcdowell_edits.md` | 97 of 97 pass: McDowell life expectancy in the lowest 0.75% of 3,066 counties, lowest in West Virginia, Mingo 65.7; county vacant 1% (1940), 7% (1970, 1980), 16% (1990), 20% (2020); U.S. 8% (1970), 9% (1980), 10% (2020); tracts 16% (1990), 18% (2010), 20% (2020), matching the tract history; 2020 other vacant 57% and seasonal 14% of empty homes in the tracts. Independent tie-out of edits 15-17 not yet run. |
| Clarksville story-first analyses, 2026-12-06 (Claude's `scripts/99cd_clarksville_tieout.py`, 61 checks) | Every new number in POST_v2: OSRM drive (30.8 mi, 37.9 min); SAIPE district and U.S. child poverty range and labeled years; city race 1980-2020 from the NHGIS place files and Census API read with the csv/json modules; College Heights from the HUD layer; USALEEP life tables re-read (71.3, 28 per 100 before 65, others 17-25, counterfactual 73.8); 2010 nursing facility residents (161, all in 9505); uninsured 19-64 (22 / 25 / 12); tract poverty 14.8% with a 7-point margin; enrollment 1990 and 2022 re-pulled from the Urban Institute API | 61/61 match. Independent tie-out not yet run. |
| Pine Ridge story-first analyses, 2026-12-06 (Claude's `scripts/99fe_pineridge_tieout.py`, 40 checks) | 2022 Census of Agriculture reservation table re-read with the csv module; county population estimates components (Vintages 2009, 2020, 2024); ACS B27010 re-pulled tract by tract; SD DSS Medicaid Reports SFY 2024 and 2025 re-parsed; 1868 treaty and Public Law 119-21 text; Pine Ridge to Rapid City distance | 40 of 40 pass. Native-run farms 158 of 271 (58%), 85% of reservation farm acres, 39% of sales ($28.2M of $73.1M), 8% of crop sales, 45% of livestock sales; land on the reservation 84% (Native-run) vs 38% (other); sales per acre $24 vs $94; births 376 to 243 a year (-35%), deaths 123 to 203 (+66%), net moves -116 and -112 (2001-09 vs 2021-24); estimate 13,671 (April 2020) to 13,360 (2024); uninsured 19-64 55.7% (MOE 5.2) vs 12.5% SD, 11.7% U.S.; SD Medicaid enrolled 55.2% (SFY24) and 59.9% (SFY25, 7,998 of 13,360) vs 14% and 16% statewide; Article XIII and DSS quotes verbatim; sec. 71119 and 10102 exclusions present. Independent tie-out not yet run. |
| Pine Ridge look-over edits, 2026-12-08 (same script, 43 checks) | PBS NewsHour 2011 and ICT 2025 quotes in `sourced/pineridge_verify.md` | 43 of 43 pass. Black Hills award not taken; fund more than $1 billion (2011). |
| Pine Ridge independent tie-out, 2026-12-08 (fresh agent, own code, `analysis/spotlight/independent/pineridge/REPORT.md`) | USDA AMINDIAN.csv, co-est 2009/2020/2024, NBER cencounts, ACS 2020-2024 (B19001, B17001, B23025, B22003, B25002, B27010), PLACES 2025, CHR 2026, SD DSS Medicaid Reports 2024-2025, every linked source | All computed numbers match. 1 fail: gunnery range gap (2,487 acres) is explained by Meadows (2,486 acres kept on Bouquet Table). Citation, quote-ending and wording notes: Eric accepted edits 8-17, all applied; Claude's tie-out 48/48. Could not check: USDA definition of the Native column (NASS page 404), map geometry, CHR measure page (403; years confirmed from codebook). |
| Helena-West Helena and Elaine story-first analyses, 2026-12-07 (Claude's `scripts/99gz_helena_tieout.py`, 133 checks) | NHGIS farm and race tables re-read with the csv module; county counts (NBER 1950, fresh Census API 2010 and 2020); CBSA ranks rebuilt from fresh API counts; popest components; BEA CAEMP25S/N and CAINC4 re-read with the csv module; CHR v147 and the IHME PDF; fresh ACS pulls for the four tracts, county and U.S.; 2020 census vacancy; map distances; every quoted passage checked word for word against `sourced/helena_verify.md` and `helena_lakeview.md`; schools (CCD raw JSON) and police (FBI raw JSON) recomputed from the cached files, with FBI agency codes checked against 2000 and 2010 census city counts | 133 of 133 pass (99 after the first independent tie-out; 34 schools and police checks added Dec. 7, 2026, bridge photo cut) |
| Helena-West Helena and Elaine independent tie-out, 2026-12-07 (fresh agent, own code, fresh downloads; `analysis/spotlight/independent/helena/`) | 151 rows: 140 pass, 5 fail, 5 notes, 1 not checked. Fixed: chart 03 alt text range, "first state" source, federal law sentence, a typo, and five wording points (micro-area ranking, neighbors' 1920-25 drop, the Moore defendants, tracts vs. city limits, IHME cause group). Kept and flagged: chart 04 "10.6 years" (difference of the shown, rounded values; unrounded 10.5) and the series-wide U.S. tract life expectancy of 78.7 (agent's population-weighted mean is 78.6). Not checked: health index, screen stability, LOC records (403). | see `REPORT.md` |
| Helena-West Helena and Elaine schools and police section, independent tie-out, 2026-12-07 (fresh agent, own code; all 38 CCD years downloaded fresh; `analysis/spotlight/independent/helena_schools_police/`) | No number differences. Police numbers checked from the cached FBI files only (API demo key rate-limited); agency identity rests on the population match. Wording fixed: police title and text no longer start at the 2009 one-year high (now "29 to 40 a year in 2006-2012"); "the department fired"; KIPP's 869 is its Helena schools only; Elaine schools "last reported students"; FBI 2023 count dated before the firings; DATASETS notes AR0540300 is Marvell. Claude's tie-out rerun: 135 of 135. | see `REPORT.md` |
| Helena-West Helena and Elaine history edits, independent tie-out, 2026-12-07 (fresh agent, fresh fetches of the Encyclopedia of Arkansas Elaine and Moore v. Dempsey entries, Cornell 261 U.S. 86, and EJI) | 11 claims in the grand jury and Moore v. Dempsey paragraphs: all pass, including the six Moore names, the Jan. 13, 1925 release, the Arkansas Supreme Court freeing the Ware six, and EJI's "No white attackers were prosecuted". Fixed: 6-to-2 vote now cites the EoA Moore v. Dempsey entry (Cornell gives no count); Holmes framing now includes his second condition (state courts failed to correct the wrong). Not checked: which justice did not take part (6-to-2 rests on EoA alone). | agent report in session |
| Helena-West Helena and Elaine new numbers from 2b, independent tie-out, 2026-12-08 (fresh agent, own code, fresh downloads; `analysis/spotlight/independent/helena_new_numbers/`) | 9 checks, all pass: births minus deaths (882, 245) and net domestic moves (-6,446, -4,741); SNAP Phillips 8,398 (Jan 2012) and 3,840 (Jul 2025, latest county period), Arkansas -10.4% Jul 2025 to Aug 2026; Elaine to Marvell 24.5-24.9 road miles (OSRM); no vehicle 30.0% +/-9.9 (tract 05107480600, geocoder-confirmed) vs. U.S. 8.4%; Lake View 164 students fall 2003; Marvell-Elaine's two schools both in Marvell in 2023. Flagged, no number changes: a statewide one-time SNAP drop Jan-Jul 2022 (county -26%), reason not sourced; March and April 2026 state counts identical. Claude's tie-out: 145 of 145. | see `REPORT.md` |
| Helena-West Helena and Elaine Lake View schools and War Department, independent tie-out, 2026-12-08 (fresh agent, fresh CCD pulls 2003-2024 and OSRM routes; `analysis/spotlight/independent/helena_lakeview_barton/`) | 4 checks, all pass: Lake View's two schools open in 2003-04, under Barton-Lexa with 102 students in 2004-05 (status 5, changed agency), closed (status 2) in 2005-06, gone after; Barton district's two schools both in Barton (2024 file gives mailing city Lexa); 10.6-10.7 road miles from Lake View; "War Department" correct for 1919. Not checked by the agent: the Encyclopedia of Arkansas page (Cloudflare); its "Department of War" wording is in `sourced/helena_verify.md` from an earlier fetch. Claude's tie-out: 149 of 149. | see `REPORT.md` |
| Pine Ridge race and health independent tie-out, 2026-12-08 (fresh agent, own code, `analysis/spotlight/independent/pineridge/REPORT_race_health.md`) | NHGIS county race tables 1920-2020; ACS 2020-2024 B17001 summary file; IHME 2015 county profile PDF; CHR 2026 supplement v138, v134; Hub City/AP 2020, SDPB 2023 (two), Prism 2025 | 37 of 37 pass. Wording concerns (rate vs. count heading, overdose CI includes U.S., 1920 share, caption scope, emergency paragraph placement) sent to Eric as edits 24-28. Not rebuilt: 1990/2000 tract poverty and populations (read from history_final.csv). Claude's tie-out 70/70. |
| Pine Ridge chart rebuild independent tie-out, 2026-12-09 (fresh agent, own code, `analysis/spotlight/independent/pineridge/REPORT_charts_v2.md`) | Same raw sources as the charts: ACS 2020-2024 (incl. B19001 via API), PLACES 2025, CHR 2026, NBER cencounts and Census API counts, NHGIS race tables, co-est 2009/2020/2024, USDA AMINDIAN, SD DSS Medicaid PDFs, IHME 2015 PDF, Royce geojson, TIGER | 179 of 179 chart values match. Fixed: 06 y-axis back to 0-70%; 01c labels repointed, acreages dropped from CSV; label overlaps in 00b, 01d, 02b, 07; key-measures CSV dates; dropped caveats restored to captions; 01c alt 'pink' to 'blue'. Wording items to Eric: 02b title, 05 title, 00b alt (Rapid City off the map). Could not check: IHME rank direction (inferred from rates), map details by eye. |
| Pine Ridge 2b edits, 2026-12-09 (Claude's `scripts/99fe_pineridge_tieout.py`, 69 checks) | AMINDIAN re-read (cropland, crop and livestock sales, beef cows); ACS C24050 tract by tract; below200.csv and history_final.csv; quotes in `sourced/pineridge_verify.md`; 1877-1980 interest math | 69 of 69 pass. Cropland 6% vs 21% (corrected from 22% in the proposed text); crops $1 vs $25 an acre; livestock $23 vs $70; beef cows 20 vs 52 per 1,000 acres; farm jobs 9% vs 2% U.S.; schools, health and social services 48%; below twice the poverty line 79% vs 28% U.S.; compound 5% 1877-1980 about $2.6 billion vs $106 million awarded. Births, deaths, overdose and hired-labor checks removed with the cut text. Independent tie-out pending. |
| Pine Ridge 2b edits independent tie-out, 2026-12-09 (fresh agent, own code, `analysis/spotlight/independent/pineridge/REPORT_2b_edits.md`) | ACS 2024 C24050, C17002, B17001 pulled fresh; ACS 2008-2012 on 2010 tracts via the 2020-2010 relationship file; USDA AMINDIAN re-downloaded (byte-identical); project NHGIS extract for 1990 and 2000; CHR 2026 v147; Supreme Court opinion; every new linked source | All numbers match: jobs 9.0% vs 1.56% U.S., 48.0%; farm shares and per-acre figures; poverty 54.7%/78.8% (2020-24), 46.7%/73.5% (2008-12), 59.45%/84.1% (1990), 51.3%/77.1% (2000); compound $2.60 billion; quotes verbatim. Wording items to Eric: '$106 million' vs $105 million (PBS; land plus simple interest = $105.2M; $106.0M includes $450,000 for gold), 'simple interest' not stated in the opinion. Not checked: fresh IPUMS pull for 1990/2000; CHR year field. |
