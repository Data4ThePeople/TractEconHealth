# Medicaid work rule: the high-unemployment county exception and a no-job test

Step 1 exploration, December 11, 2026. Scripts `scripts/wr01_*.py` to `wr04_build.py`; tie-out `scripts/wr99_tieout.py` (all checks pass). Numbers below come from `analysis/workrule/headline.json`. Not yet independently tied out; the C18120 method choice awaits Eric.

## The question

Starting January 1, 2027, the 2025 law requires adults ages 19 to 64 who get Medicaid through the expansion to show 80 hours a month of work or other approved activity. A state may excuse people for a month if they live in a county whose unemployment rate is "at or above the lesser of (AA) 8 percent; or (BB) 1.5 times the national unemployment rate" (Public Law 119-21, sec. 71119, new Social Security Act sec. 1902(xx)(3)(B)(ii)(II)(bb)).

The unemployment rate counts only people who are looking for work. It leaves out people who have stopped looking, along with people who are sick, disabled or caring for family. So a county where few adults have jobs can still have an ordinary unemployment rate. This memo measures how many counties that happens in.

## Method

**Unemployment test.** We used BLS Local Area Unemployment Statistics (LAUS) county unemployment rates, not seasonally adjusted, as published in December 2026. For each county we averaged the monthly rates from February 2025 to January 2026, the window KFF used. BLS never published October 2025 because of the 2025 lapse in appropriations, so the average covers 11 months. The national rate is the average of the U.S. rate (BLS series LNU04000000, not seasonally adjusted) over the same 11 months. A county passes if its average is at or above the lesser of 8% and 150% of the national rate. We compared at full precision, without rounding. As a check, we also used the latest 12 months for which county data exist, November 2025 to October 2026 (October 2026 is preliminary).

**What CMS's rule says about data.** The interim final rule (CMS-2454-IFC, 91 FR 33348, June 3, 2026; 42 CFR 435.555(d)(3)) says the state must show, "based on data from the U.S. Bureau of Labor Statistics or another reliable source such as a State labor department," that the county's rate meets the test. The preamble names BLS LAUS as the standard. The rule does not set a time window, an averaging method, seasonal adjustment or a schedule for re-checking. It applies to a "county or equivalent unit of local government" and does not mention Connecticut's planning regions. So any 12-month average, including ours and KFF's, is one reasonable reading, not the rule's own method.

**No-job share.** We used the Census Bureau's American Community Survey (ACS) 5-year estimates for 2020 to 2024.
- *Main measure, as specified:* table B23001, ages 20 to 64. Share without a job = 1 minus (armed forces + civilian employed) divided by everyone ages 20 to 64. We checked every cell against its Census label before use.
- *Check measure:* table C18120, the civilian population ages 18 to 64 not living in an institution. Share without a job = 1 minus employed divided by that population. This leaves out people in prisons, jails and nursing homes. B23001 counts them as "not working," but they are not subject to the work rule.
- Margins of error (90%) use the Census Bureau's standard formulas for sums and for proportions.

**People.** Population ages 20 to 64 comes from B23001. People ages 19 to 64 with Medicaid or other means-tested public coverage come from C27007 (cells 007 and 017, checked against labels).

**Places.** We started with every county and county equivalent in the 50 states and DC: 3,144 in the ACS. Kalawao County, Hawaii (about 80 people) has no BLS rate, which leaves 3,143. Puerto Rico's 78 municipios are dropped. Connecticut's nine planning regions are kept: since 2022 both BLS and the ACS report Connecticut by planning region, and the law allows a "county or equivalent unit."

**Expansion states.** KFF's Status of State Medicaid Expansion Decisions (November 6, 2026) lists 40 states and DC as having expanded. The 10 that have not: Alabama, Florida, Georgia, Kansas, Mississippi, South Carolina, Tennessee, Texas, Wisconsin, Wyoming. Our main counts cover the 41 expansion jurisdictions (2,173 counties). The law also covers adults 19 to 64 enrolled through a waiver that provides comparable coverage (sec. 1902(xx)(9)(A)(i)(II)). For that reason, KFF's May 2026 analysis counts Georgia (Pathways, a partial expansion that already has a work rule) and Wisconsin (covers adults up to the poverty line without expanding). We show those two states as a check below.

## The cut-offs

| | National figure | Cut-off | Points above national |
|---|---|---|---|
| Unemployment rate, Feb 2025 to Jan 2026 | 4.32% | 6.48% (150% of national; lower than 8%) | 2.2 |
| Unemployment rate, Nov 2025 to Oct 2026 | 4.27% | 6.40% | 2.1 |
| No-job share, ages 20-64 (B23001) | 25.1% | **37.6%** | 12.5 |
| No-job share, civilian, not in institutions, 18-64 (C18120) | 25.7% | **38.6%** | 12.9 |

How we built the no-job cut-off. The law's test is the lesser of two numbers. We applied the same two ratios to the national no-job share:
- (a) 8% is 185% of the national unemployment rate (8 / 4.32). Applied to the no-job share: 25.1% x 1.85 = 46.4%.
- (b) 150% of the national no-job share: 37.6%.
- The lesser is (b), 37.6%. Whenever the national unemployment rate is below 5.33%, the 150% arm is the one that applies, for both tests.

Two other ways to set the cut-off, same window:
- **Same distance in standard deviations.** Across all U.S. counties, the unemployment cut-off sits 1.73 standard deviations above the county average (average 4.20%, standard deviation 1.32 points). The same distance on the no-job share (average 28.5%, standard deviation 8.7 points) gives a cut-off of 43.5%.
- **Same share of counties.** 4.5% of all U.S. counties (142) pass the unemployment test. A cut-off of 45.7% lets the same top 4.5% of counties pass on the no-job share.

**Recommendation: use the civilian, not-in-institutions measure (C18120) with the 150% cut-off (38.6%).** It uses the same rule the law uses (150% of the national figure), so it is easy to explain. It also leaves out people in prisons and nursing homes. Under B23001, 211 counties pass the no-job test but not the unemployment test. Once those people are removed, 101 of the 211 drop out, and most of them are counties with large prisons. For example, Forest County, PA falls from 65.9% to 36.1%, and Brown County, IL falls from 55.0% to 22.7%. The other two cut-offs have no basis in the law. In this window they are also higher, so fewer counties pass.

## Headline counts, expansion states (41 jurisdictions)

| Group | Counties | States | People ages 20-64 | Ages 19-64 with Medicaid or means-tested coverage |
|---|---|---|---|---|
| (a) Pass the unemployment test | 121 | 24 | 5,414,103 (±9,112) | 1,773,640 (±10,089) |
| (b) Pass the no-job test only, **recommended measure** (C18120, 38.6%) | **114** | **19** | **1,084,915 (±4,531)** | **351,397 (±3,892)** |
| (b) Pass the no-job test only, B23001 measure (37.6%) | 211 | 25 | 2,457,525 (±6,658) | 677,955 (±5,659) |
| Reverse: pass unemployment only, recommended measure | 78 | 17 | 4,882,793 (±8,559) | 1,576,285 (±9,632) |
| Reverse: pass unemployment only, B23001 measure | 68 | 16 | 4,758,794 (±8,444) | 1,548,452 (±9,549) |
| Pass both, recommended measure | 43 | 16 | 531,310 | 197,355 |

In the 114 counties of group (b), about 476,000 adults ages 18 to 64 do not have a job. The margins for summed groups use the Census approximation and show sampling error only.

The reverse group is mostly large counties where unemployment is high but the share without a job is near the national level. They include the Bronx, NY (7.1% unemployment, 37.4% without a job, just under the cut-off), Central Valley counties in California such as Fresno, Kern and Tulare, and 23 Michigan counties.

**Sensitivity, group (b) counts (expansion states):**

| Version | Group (b) counties | People 20-64 | With Medicaid 19-64 |
|---|---|---|---|
| Recommended (C18120, 38.6%) | 114 | 1,084,915 | 351,397 |
| B23001, 37.6% | 211 | 2,457,525 | 677,955 |
| B23001, only counties whose whole 90% interval is above 37.6% | 112 | 1,149,345 | 341,580 |
| B23001, standard-deviation cut-off (43.5%) | 84 | 726,598 | 223,878 |
| B23001, matched share of counties (45.7%) | 61 | 503,174 | 150,078 |
| B23001, latest window (Nov 2025 to Oct 2026; unemployment test passes 114) | 217 | 2,470,596 | 671,902 |
| Adding Georgia and Wisconsin, recommended measure (unemployment test passes 123 counties in 25 states) | 127 | 1,162,405 | 363,498 |

## Owsley County, Kentucky (21189)

- Unemployment rate, Feb 2025 to Jan 2026 average: 5.6%, below the 6.48% cut-off. Latest 12 months: 5.0%.
- Share of adults ages 20 to 64 with a job: 42.6% (B23001), so 57.4% without one (±7.9). U.S.: 74.9% with a job.
- Civilian, not-in-institutions measure: 57.7% without a job (±8.2). The whole interval is above the 38.6% cut-off.
- 1,333 people ages 19 to 64 have Medicaid or means-tested coverage.
- Owsley does not pass the unemployment test and does pass the no-job test, under every version above.

## Top 25 counties that pass the no-job test only (recommended measure, expansion states)

No-job share is C18120 with its 90% margin; the B23001 share is shown for comparison. Unemployment is the Feb 2025 to Jan 2026 average.

| County | State | No-job share (C18120) | No-job share (B23001) | Unemployment | People 20-64 | With Medicaid 19-64 |
|---|---|---|---|---|---|---|
| Oglala Lakota County | SD | 67.4 ± 6.0 | 65.9 | 5.3 | 7,195 | 1,433 |
| Owsley County | KY | 57.7 ± 8.2 | 57.4 | 5.6 | 2,318 | 1,333 |
| Todd County | SD | 55.5 ± 5.8 | 54.2 | 5.5 | 4,573 | 1,315 |
| Buchanan County | VA | 53.4 ± 5.9 | 56.3 | 5.7 | 11,186 | 3,415 |
| Knox County | KY | 51.6 ± 3.8 | 51.4 | 6.1 | 16,905 | 8,679 |
| Lexington city* | VA | 51.6 ± 8.3 | 39.9 | 5.1 | 4,109 | 515 |
| Breathitt County | KY | 51.4 ± 4.5 | 51.1 | 6.3 | 7,769 | 4,287 |
| Corson County | SD | 51.4 ± 3.6 | 50.1 | 4.2 | 1,820 | 625 |
| Eureka County | NV | 51.0 ± 8.5 | 45.7 | 5.6 | 832 | 208 |
| Jackson County | SD | 51.0 ± 8.4 | 50.8 | 3.5 | 1,507 | 213 |
| McCreary County | KY | 50.6 ± 4.9 | 57.5 | 5.9 | 10,188 | 4,332 |
| Sioux County | ND | 50.5 ± 4.3 | 49.6 | 3.0 | 1,949 | 740 |
| Knott County | KY | 50.3 ± 4.8 | 49.6 | 6.3 | 7,747 | 3,555 |
| Bell County | KY | 49.7 ± 4.1 | 50.3 | 6.1 | 13,495 | 5,671 |
| Bennett County | SD | 49.2 ± 9.4 | 48.1 | 2.7 | 1,571 | 309 |
| Wyoming County | WV | 49.1 ± 4.4 | 49.0 | 5.3 | 11,523 | 4,315 |
| Williamsburg city* | VA | 49.0 ± 3.1 | 35.3 | 5.0 | 8,065 | 909 |
| Floyd County | KY | 48.8 ± 3.0 | 48.9 | 6.0 | 19,821 | 7,809 |
| Lincoln County | WV | 48.6 ± 5.1 | 48.4 | 5.1 | 10,812 | 4,256 |
| Catron County | NM | 48.1 ± 12.4 | 48.8 | 5.6 | 1,715 | 842 |
| Lee County | VA | 47.8 ± 3.9 | 53.6 | 4.5 | 12,452 | 3,663 |
| Lee County | AR | 47.1 ± 8.3 | 63.0 | 6.3 | 4,823 | 1,334 |
| Pocahontas County | WV | 47.0 ± 5.3 | 49.7 | 5.1 | 4,043 | 1,375 |
| Buffalo County | SD | 46.8 ± 7.0 | 46.5 | 4.2 | 853 | 151 |
| Clay County | KY | 46.7 ± 3.8 | 52.1 | 6.2 | 12,302 | 4,972 |

\* College towns: more than 25% of adults 20 to 64 are ages 20 to 24 (U.S.: 11%). C18120 still includes students who live in dorms. Six counties in group (b) carry this flag: Lincoln Parish, LA; Adair County, MO; Prince Edward County, VA; and Lexington, Radford and Williamsburg cities, VA. The B23001 top 25 is in `top25_nojob_only.csv`.

## By state (expansion states with any qualifying county)

These use the recommended measure. "No-job only" = passes the no-job test but not the unemployment test. The B23001 column is the same count using B23001.

| State | Counties | Pass unemployment test | No-job only | People 20-64 in no-job-only counties | With Medicaid 19-64 | No-job only (B23001) | Unemployment only |
|---|---|---|---|---|---|---|---|
| KY | 120 | 10 | 23 | 236,706 | 97,340 | 29 | 0 |
| VA | 133 | 2 | 13 | 139,512 | 34,395 | 20 | 2 |
| WV | 55 | 5 | 13 | 105,945 | 33,662 | 19 | 0 |
| AR | 75 | 2 | 12 | 78,232 | 22,677 | 20 | 0 |
| LA | 64 | 5 | 11 | 132,400 | 45,285 | 23 | 2 |
| SD | 66 | 0 | 8 | 19,996 | 4,562 | 9 | 0 |
| MO | 115 | 1 | 7 | 54,886 | 10,750 | 13 | 0 |
| NM | 33 | 1 | 6 | 83,334 | 38,242 | 9 | 0 |
| MT | 56 | 1 | 4 | 25,531 | 8,378 | 6 | 0 |
| OK | 77 | 0 | 3 | 27,974 | 4,881 | 15 | 0 |
| CO | 64 | 2 | 3 | 9,949 | 2,349 | 5 | 0 |
| NC | 100 | 0 | 2 | 69,465 | 16,336 | 13 | 0 |
| IL | 102 | 1 | 2 | 4,666 | 1,696 | 7 | 1 |
| ND | 53 | 0 | 2 | 8,095 | 2,735 | 2 | 0 |
| NV | 17 | 3 | 1 | 832 | 208 | 4 | 1 |
| AZ | 15 | 3 | 1 | 56,673 | 18,004 | 3 | 2 |
| CA | 58 | 21 | 1 | 8,065 | 3,671 | 3 | 19 |
| UT | 29 | 1 | 1 | 7,646 | 1,771 | 2 | 1 |
| OH | 88 | 4 | 1 | 15,008 | 4,455 | 1 | 2 |
| MD | 24 | 0 | 0 | 0 | 0 | 2 | 0 |
| PA | 67 | 0 | 0 | 0 | 0 | 2 | 0 |
| ID | 44 | 1 | 0 | 0 | 0 | 1 | 1 |
| NE | 93 | 0 | 0 | 0 | 0 | 1 | 0 |
| OR | 36 | 4 | 0 | 0 | 0 | 1 | 3 |
| WA | 39 | 2 | 0 | 0 | 0 | 1 | 1 |
| AK | 30 | 13 | 0 | 0 | 0 | 0 | 9 |
| MA | 14 | 1 | 0 | 0 | 0 | 0 | 1 |
| MI | 83 | 28 | 0 | 0 | 0 | 0 | 23 |
| MN | 87 | 5 | 0 | 0 | 0 | 0 | 5 |
| NJ | 21 | 4 | 0 | 0 | 0 | 0 | 4 |
| NY | 62 | 1 | 0 | 0 | 0 | 0 | 1 |

The remaining expansion jurisdictions (CT, DC, DE, HI, IN, IA, ME, NH, RI, VT) have no county that passes either test. The full table is in `state_table.csv`.

**Which states plan to use the exception.** KFF's survey (published April 30, 2026; cited in its May 18 brief) found that 27 states plan to adopt the high-unemployment exception and 12 had not decided. Four do not plan to: Indiana, Iowa, Missouri and Oklahoma. KFF does not name the 27 or the 12 in the text we could read; only Nebraska is named as adopting. In our results, Missouri (7 counties) and Oklahoma (3) have no-job-only counties, but those two states have said they will not use the exception at all.

## How our count compares with KFF's

KFF (May 18, 2026) found 133 counties in 22 states that meet the unemployment test, using the same window and counting Georgia and Wisconsin. With those two states added, we find 123 counties in 25 states. Rounding the county averages or the cut-off to one decimal raises ours to 128. We could not account for the rest of the gap. Possible reasons:
- BLS may have revised the county data after May. We used the series as published in December 2026; KFF used it as of May.
- KFF does not state its national rate, how it handled the missing October, or whether it rounded.

## Caveats

1. **Different periods.** The unemployment rates cover February 2025 to January 2026. The ACS no-job shares are an average over 2020 to 2024, a period that includes the pandemic. The two measures do not describe the same months.
2. **Small counties, wide margins.** Of the 114 group (b) counties (recommended measure), 69 have a 90% interval that crosses the 38.6% cut-off, and 45 are above it across the whole interval. For B23001, 99 of 211 cross. Each county's interval is in `county_table.csv` (`ci_lo`, `ci_hi`, `ci_crosses_cut` for B23001; `cni_nojob_moe` for C18120).
3. **Many people without a job may already be exempt.** The no-job share counts students, people with disabilities, caregivers and early retirees. The law exempts many of these groups on its own terms. In the 114 group (b) counties, 34.7% of adults 18 to 64 without a job report a disability, compared with 24.0% nationally. A high no-job share shows that few local adults are working. It does not show how many Medicaid enrollees would lose coverage.
4. **Prisons and colleges.** B23001 counts people in prisons and nursing homes as not working, which is why we recommend C18120. C18120 still counts students living in dorms (six college counties flagged above).
5. **The Medicaid count is not expansion enrollment.** C27007 counts everyone 19 to 64 who reports Medicaid or other means-tested coverage. That includes people covered because of a disability, a pregnancy or as parents, who are not subject to the rule. People also tend to under-report Medicaid in surveys. And 2020 to 2024 includes the years when states could not remove people from Medicaid (through spring 2023), so more people had coverage than today. Treat these as a rough size of the population, not a count of people the rule would affect.
6. **The exception is optional.** States must ask CMS for it, county by county, and four states have said they will not use it. CMS has not set a time window or a re-check schedule, so which counties qualify could change with the window a state picks.
7. **Monthly average method.** We averaged the 11 published monthly rates. Dividing total unemployed by total labor force over the same months gives the same 121 counties.
8. **No causal claim.** These numbers show where few adults have jobs. They do not show why.

## Files

- `analysis/workrule/county_table.csv`: every county (50 states and DC), both measures, margins, and pass/fail flags for each test version.
- `analysis/workrule/state_table.csv`: expansion states.
- `analysis/workrule/top25_nojob_only_cni.csv` (recommended) and `top25_nojob_only.csv` (B23001).
- `analysis/workrule/headline.json`: every number above.
- Raw downloads in `data/raw/workrule/` (not in git).

## Sources (all accessed December 11, 2026)

- Public Law 119-21, sec. 71119 (139 Stat. 308-312): https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm
- CMS, Medicaid Program; Community Engagement Requirement for Certain Individuals, interim final rule, 91 FR 33348 (June 3, 2026): https://www.federalregister.gov/documents/2026/06/03/2026-11094/medicaid-program-community-engagement-requirement-for-certain-individuals . The site blocked automated reading; we read a copy of the official PDF at https://www.aapc.com/codes/webroot/upload/general_pages_docs/document/2026-11094.pdf . Rule text 91 FR 33473; data discussion 91 FR 33386-33387; burden estimate 91 FR 33439.
- CMS fact sheet on the interim final rule: https://www.cms.gov/newsroom/fact-sheets/medicaid-community-engagement-requirement-certain-individuals-interim-final-rule-comment-period-cms
- BLS LAUS county data files: https://download.bls.gov/pub/time.series/la/ (la.data.64.County, la.area)
- BLS API v2, series LNU04000000: https://api.bls.gov/publicAPI/v2/timeseries/data/
- Census Bureau ACS 2020-2024 5-year, tables B23001, C18120, C27007: https://api.census.gov/data/2024/acs/acs5
- KFF, Status of State Medicaid Expansion Decisions (November 6, 2026): https://www.kff.org/medicaid/status-of-state-medicaid-expansion-decisions/
- KFF, State Activity Around Expanding Medicaid (state list): https://www.kff.org/affordable-care-act/state-indicator/state-activity-around-expanding-medicaid-under-the-affordable-care-act/
- KFF, A Look at the High Unemployment Hardship Exception to Medicaid Work Requirements Based on Unemployment Data from February 2025 to January 2026 (May 18, 2026): https://www.kff.org/medicaid/a-look-at-the-high-unemployment-hardship-exception-to-medicaid-work-requirements-based-on-unemployment-data-from-february-2025-to-january-2026/
- KFF, An Early Look at Policy Decisions as States Get Ready to Implement Work Requirements (April 30, 2026): https://www.kff.org/medicaid/an-early-look-at-policy-decisions-as-states-get-ready-to-implement-work-requirements/
- KFF, Medicaid Work Requirements Tracker overview (December 10, 2026): https://www.kff.org/medicaid/medicaid-work-requirements-tracker-overview/
