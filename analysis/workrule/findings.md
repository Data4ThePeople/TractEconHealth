# Medicaid work rule: the high-unemployment county exception and a no-job test

Step 1 exploration, December 11, 2026. Scripts `scripts/wr01_*.py` to `wr04_build.py`; tie-out `scripts/wr99_tieout.py` (all checks pass). Numbers below come from `analysis/workrule/headline.json`. Method decisions (Eric): people living in institutions (prisons, jails, nursing homes) are dropped, so the no-job share uses ACS table C18120 (Dec. 11, 2026). The unemployment test uses the latest 12 months of county data, November 2025 to October 2026; KFF's window, February 2025 to January 2026, is kept as a check (Dec. 14, 2026).

## The question

Starting January 1, 2027, the 2025 law requires adults ages 19 to 64 who get Medicaid through the expansion to show 80 hours a month of work or other approved activity. A state may excuse people for a month if they live in a county whose unemployment rate is "at or above the lesser of (AA) 8 percent; or (BB) 1.5 times the national unemployment rate" (Public Law 119-21, sec. 71119, new Social Security Act sec. 1902(xx)(3)(B)(ii)(II)(bb)).

The unemployment rate counts only people who are looking for work. It leaves out people who have stopped looking, along with people who are sick, disabled or caring for family. So a county where few adults have jobs can still have an ordinary unemployment rate. This memo measures how many counties that happens in.

## Method

**Unemployment test.** We used BLS Local Area Unemployment Statistics (LAUS) county unemployment rates, not seasonally adjusted, as published in December 2026. For each county we averaged the monthly rates over the latest 12 months for which county data exist, November 2025 to October 2026 (October 2026 is preliminary, and BLS revises county data each spring). The national rate is the average of the U.S. rate (BLS series LNU04000000, not seasonally adjusted) over the same 12 months. A county passes if its average is at or above the lesser of 8% and 150% of the national rate. We compared at full precision, without rounding. As a check, we also used the window KFF used, February 2025 to January 2026; BLS never published October 2025 because of the 2025 lapse in appropriations, so that average covers 11 months.

**What CMS's rule says about data.** The interim final rule (CMS-2454-IFC, 91 FR 33348, June 3, 2026; 42 CFR 435.555(d)(3)) says the state must show, "based on data from the U.S. Bureau of Labor Statistics or another reliable source such as a State labor department," that the county's rate meets the test. The preamble names BLS LAUS as the standard. The rule does not set a time window, an averaging method, seasonal adjustment or a schedule for re-checking. It applies to a "county or equivalent unit of local government" and does not mention Connecticut's planning regions. So any 12-month average, including ours and KFF's, is one reasonable reading, not the rule's own method.

**No-job share.** We used the Census Bureau's American Community Survey (ACS) 5-year estimates for 2020 to 2024.
- Table C18120, the civilian population ages 18 to 64 not living in an institution. Share without a job = 1 minus employed divided by that population. This leaves out people in prisons, jails and nursing homes, who are not subject to the work rule. We checked every cell against its Census label before use.
- Margins of error (90%) use the Census Bureau's standard formulas for sums and for proportions.

**People.** Population ages 20 to 64 comes from B23001 (used only for this count). People ages 19 to 64 with Medicaid or other means-tested public coverage come from C27007 (cells 007 and 017, checked against labels).

**Places.** We started with every county and county equivalent in the 50 states and DC: 3,144 in the ACS. Kalawao County, Hawaii (about 80 people) has no BLS rate, which leaves 3,143. Puerto Rico's 78 municipios are dropped. Connecticut's nine planning regions are kept: since 2022 both BLS and the ACS report Connecticut by planning region, and the law allows a "county or equivalent unit."

**Expansion states.** KFF's Status of State Medicaid Expansion Decisions (November 6, 2026) lists 40 states and DC as having expanded. The 10 that have not: Alabama, Florida, Georgia, Kansas, Mississippi, South Carolina, Tennessee, Texas, Wisconsin, Wyoming. Our main counts cover the 41 expansion jurisdictions (2,173 counties). The law also covers adults 19 to 64 enrolled through a waiver that provides comparable coverage (sec. 1902(xx)(9)(A)(i)(II)). For that reason, KFF's May 2026 analysis counts Georgia (Pathways, a partial expansion that already has a work rule) and Wisconsin (covers adults up to the poverty line without expanding). We show those two states as a check below.

## The cut-offs

| | National figure | Cut-off | Points above national |
|---|---|---|---|
| **Unemployment rate, Nov 2025 to Oct 2026 (headline)** | 4.27% | **6.40%** (150% of national; lower than 8%) | 2.1 |
| Unemployment rate, Feb 2025 to Jan 2026 (KFF's window, check) | 4.32% | 6.48% | 2.2 |
| No-job share, civilian, not in institutions, 18-64 (C18120) | 25.7% | **38.6%** | 12.9 |

The no-job cut-off does not change with the window, because the national no-job share comes from the 2020-2024 ACS. How we built it: the law's test is the lesser of two numbers, and we applied the same two ratios to the national no-job share.
- (a) 8% is 187.5% of the national unemployment rate (8 / 4.27). Applied to the no-job share: 25.7% x (8 / 4.27) = 48.3%. (With KFF's window, 47.7%.)
- (b) 150% of the national no-job share: 38.6%.
- The lesser is (b), 38.6%, in both windows. Whenever the national unemployment rate is below 5.33%, the 150% arm is the one that applies, for both tests.

**Why institutions are dropped.** Table B23001 (all adults ages 20 to 64) counts people in prisons and nursing homes as not working. With it, 211 counties would pass the no-job test but not the unemployment test; 101 of them drop out once people in institutions are removed, most of them counties with large prisons (for example, Forest County, PA falls from 65.9% to 36.1% without a job). People in institutions are not subject to the work rule, so they are left out.

## The proposed rule: exempt if either test is met (Eric, Dec. 11, 2026)

This is the spine of the post (Eric, Dec. 11, 2026).

The unemployment rate catches counties with recent economic hardship. The share without a job catches counties with long-term hardship, where many adults have stopped looking for work. Under the proposed rule, a county qualifies if it meets either test.

| Expansion states (40 and D.C.) | Counties | States | People ages 20-64 | Ages 19-64 with Medicaid or means-tested coverage |
|---|---|---|---|---|
| Current law: meets the unemployment test | 114 | 24 | 4,450,065 | 1,530,955 |
| Proposed rule: either test | **232** | **29** | **5,533,603 (±9,458)** | **1,874,153 (±10,073)** |
| Added by the proposed rule | 118 | 18 | 1,083,538 | 343,198 |

- The proposed rule covers 10.7% of the 2,173 counties in expansion states, 3.9% of their people ages 20 to 64 and 7.3% of those with Medicaid or means-tested coverage.
- No county that meets the unemployment test would lose that status, because the unemployment test stays.
- Counting Georgia and Wisconsin as well: 247 counties in 31 states, 5,618,553 people ages 20 to 64 and 1,886,761 with Medicaid or means-tested coverage.
- With KFF's window instead: 121 counties meet the unemployment test, the no-job test adds 114, and either test covers 235 counties in 28 states with 2,125,037 people with Medicaid or means-tested coverage.

By state, proposed rule (top 10 by counties):

| State | Meet the unemployment test | Added | Total, either test | People 20-64 | With Medicaid 19-64 |
|---|---|---|---|---|---|
| KY | 8 | 25 | 33 | 313,018 | 127,596 |
| CA | 19 | 1 | 20 | 2,591,579 | 839,886 |
| MI | 20 | 0 | 20 | 151,969 | 43,712 |
| WV | 4 | 14 | 18 | 143,168 | 48,644 |
| LA | 4 | 12 | 16 | 155,138 | 54,440 |
| VA | 2 | 12 | 14 | 142,391 | 35,477 |
| AR | 3 | 11 | 14 | 91,642 | 27,668 |
| AK | 14 | 0 | 14 | 42,284 | 15,675 |
| MN | 12 | 0 | 12 | 127,339 | 28,951 |
| MO | 0 | 8 | 8 | 59,110 | 11,521 |

Full counts are in `state_table.csv` (`cni_` columns; `kff_window_` columns for the check).

## Headline counts, expansion states (41 jurisdictions)

| Group | Counties | States | People ages 20-64 | Ages 19-64 with Medicaid or means-tested coverage |
|---|---|---|---|---|
| (a) Pass the unemployment test | 114 | 24 | 4,450,065 (±8,274) | 1,530,955 (±9,294) |
| (b) Pass the no-job test only (38.6%) | **118** | **18** | **1,083,538 (±4,584)** | **343,198 (±3,884)** |
| Reverse: pass unemployment only | 75 | 19 | 3,917,378 | 1,325,401 |
| Pass both | 39 | 14 | 532,687 | 205,554 |

In the 118 counties of group (b), about 472,000 adults ages 18 to 64 do not have a job. The margins for summed groups use the Census approximation and show sampling error only.

The reverse group is mostly larger counties where unemployment is high but the share without a job is near the national level. They include the Bronx, NY (7.0% unemployment, 37.4% without a job, just under the cut-off), Central Valley counties in California such as Fresno, Kern and Tulare, and 15 Michigan counties.

## Owsley County, Kentucky (21189)

- Unemployment rate, Nov 2025 to Oct 2026 average: 5.0%, below the 6.40% cut-off. KFF's window: 5.6%.
- Civilians ages 18 to 64 not in institutions: 57.7% without a job (±8.2). The whole interval is above the 38.6% cut-off.
- 1,333 people ages 19 to 64 have Medicaid or means-tested coverage.
- Owsley does not pass the unemployment test and does pass the no-job test, in both windows.

## Top 25 counties that pass the no-job test only (expansion states)

No-job share is C18120 with its 90% margin. Unemployment is the Nov 2025 to Oct 2026 average.

| County | State | No-job share | Unemployment | People 20-64 | With Medicaid 19-64 |
|---|---|---|---|---|---|
| Oglala Lakota County | SD | 67.4 ± 6.0 | 5.0 | 7,195 | 1,433 |
| Owsley County | KY | 57.7 ± 8.2 | 5.0 | 2,318 | 1,333 |
| Todd County | SD | 55.5 ± 5.8 | 5.2 | 4,573 | 1,315 |
| Knox County | KY | 51.6 ± 3.8 | 5.9 | 16,905 | 8,679 |
| Lexington city* | VA | 51.6 ± 8.3 | 5.4 | 4,109 | 515 |
| Breathitt County | KY | 51.4 ± 4.5 | 5.7 | 7,769 | 4,287 |
| Corson County | SD | 51.4 ± 3.6 | 3.8 | 1,820 | 625 |
| Eureka County | NV | 51.0 ± 8.5 | 5.0 | 832 | 208 |
| Jackson County | SD | 51.0 ± 8.4 | 3.8 | 1,507 | 213 |
| McCreary County | KY | 50.6 ± 4.9 | 5.8 | 10,188 | 4,332 |
| Sioux County | ND | 50.5 ± 4.3 | 2.9 | 1,949 | 740 |
| Knott County | KY | 50.3 ± 4.8 | 6.0 | 7,747 | 3,555 |
| Harlan County | KY | 49.8 ± 3.2 | 6.1 | 14,170 | 6,210 |
| Bell County | KY | 49.7 ± 4.1 | 5.8 | 13,495 | 5,671 |
| Bennett County | SD | 49.2 ± 9.4 | 2.8 | 1,571 | 309 |
| Wyoming County | WV | 49.1 ± 4.4 | 5.9 | 11,523 | 4,315 |
| Roane County | WV | 49.1 ± 3.8 | 6.2 | 7,482 | 2,525 |
| Williamsburg city* | VA | 49.0 ± 3.1 | 5.4 | 8,065 | 909 |
| Floyd County | KY | 48.8 ± 3.0 | 5.8 | 19,821 | 7,809 |
| Lincoln County | WV | 48.6 ± 5.1 | 5.1 | 10,812 | 4,256 |
| Catron County | NM | 48.1 ± 12.4 | 6.3 | 1,715 | 842 |
| Lee County | VA | 47.8 ± 3.9 | 4.9 | 12,452 | 3,663 |
| Esmeralda County | NV | 47.6 ± 16.5 | 6.2 | 641 | 116 |
| Lee County | AR | 47.1 ± 8.3 | 6.0 | 4,823 | 1,334 |
| Menifee County | KY | 47.1 ± 6.3 | 6.3 | 3,334 | 1,283 |

\* College towns: more than 25% of adults 20 to 64 are ages 20 to 24 (U.S.: 11%). C18120 still includes students who live in dorms. Counties in group (b) with this flag: Lincoln Parish, Louisiana, Adair County, Missouri, Prince Edward County, Virginia, Lexington city, Virginia, Radford city, Virginia, Williamsburg city, Virginia.

## By state (expansion states with any qualifying county)

"No-job only" = passes the no-job test but not the unemployment test.

| State | Counties | Pass unemployment test | No-job only | People 20-64 in no-job-only counties | With Medicaid 19-64 | Unemployment only |
|---|---|---|---|---|---|---|
| KY | 120 | 8 | 25 | 254,210 | 104,833 | 0 |
| WV | 55 | 4 | 14 | 113,427 | 36,187 | 0 |
| LA | 64 | 4 | 12 | 137,554 | 47,210 | 2 |
| VA | 133 | 2 | 12 | 128,326 | 30,980 | 1 |
| AR | 75 | 3 | 11 | 73,029 | 21,240 | 0 |
| MO | 115 | 0 | 8 | 59,110 | 11,521 | 0 |
| SD | 66 | 0 | 8 | 19,996 | 4,562 | 0 |
| NM | 33 | 4 | 4 | 38,555 | 15,590 | 1 |
| MT | 56 | 1 | 4 | 25,531 | 8,378 | 0 |
| CO | 64 | 2 | 3 | 9,949 | 2,349 | 0 |
| OK | 77 | 1 | 3 | 27,974 | 4,881 | 1 |
| NV | 17 | 1 | 3 | 29,189 | 7,803 | 1 |
| OH | 88 | 0 | 3 | 68,751 | 21,455 | 0 |
| IL | 102 | 1 | 2 | 4,666 | 1,696 | 1 |
| NC | 100 | 0 | 2 | 69,465 | 16,336 | 0 |
| ND | 53 | 0 | 2 | 8,095 | 2,735 | 0 |
| CA | 58 | 19 | 1 | 8,065 | 3,671 | 17 |
| UT | 29 | 1 | 1 | 7,646 | 1,771 | 1 |
| MI | 83 | 20 | 0 | 0 | 0 | 15 |
| AK | 30 | 14 | 0 | 0 | 0 | 10 |
| MN | 87 | 12 | 0 | 0 | 0 | 12 |
| AZ | 15 | 5 | 0 | 0 | 0 | 3 |
| OR | 36 | 3 | 0 | 0 | 0 | 2 |
| ID | 44 | 2 | 0 | 0 | 0 | 2 |
| WA | 39 | 2 | 0 | 0 | 0 | 1 |
| NJ | 21 | 2 | 0 | 0 | 0 | 2 |
| NE | 93 | 1 | 0 | 0 | 0 | 1 |
| MA | 14 | 1 | 0 | 0 | 0 | 1 |
| NY | 62 | 1 | 0 | 0 | 0 | 1 |

The remaining expansion jurisdictions (CT, DC, DE, HI, IA, IN, MD, ME, NH, PA, RI, VT) have no county that passes either test. The full table is in `state_table.csv`.

**Which states plan to use the exception.** KFF's survey (published April 30, 2026; cited in its May 18 brief) found that 27 states plan to adopt the high-unemployment exception and 12 had not decided. Four do not plan to: Indiana, Iowa, Missouri and Oklahoma. KFF does not name the 27 or the 12 in the text we could read; only Nebraska is named as adopting. In our results, Missouri (8 counties) and Oklahoma (3) have no-job-only counties, but those two states have said they will not use the exception at all.

## How our count compares with KFF's

KFF (May 18, 2026) found 133 counties in 22 states that meet the unemployment test, using February 2025 to January 2026 and counting Georgia and Wisconsin. With the same window and those two states added, we find 123 counties in 25 states. Rounding the county averages or the cut-off to one decimal raises ours to 128. We could not account for the rest of the gap. Possible reasons:
- BLS may have revised the county data after May. We used the series as published in December 2026; KFF used it as of May.
- KFF does not state its national rate, how it handled the missing October, or whether it rounded.

## Caveats

1. **Different periods.** The unemployment rates cover November 2025 to October 2026. The ACS no-job shares are an average over 2020 to 2024, a period that includes the pandemic. The two measures do not describe the same months.
2. **Small counties, wide margins.** Of the 118 group (b) counties, 70 have a 90% interval that crosses the 38.6% cut-off, and 48 are above it across the whole interval. Each county's margin is in `county_table.csv` (`cni_nojob_moe`).
3. **Many people without a job may already be exempt.** The no-job share counts students, people with disabilities, caregivers and early retirees. The law exempts many of these groups on its own terms. In the 118 group (b) counties, 35.9% of adults 18 to 64 without a job report a disability, compared with 24.0% nationally. A high no-job share shows that few local adults are working. It does not show how many Medicaid enrollees would lose coverage.
4. **Colleges.** C18120 still counts students living in dorms (six college counties flagged above).
5. **The Medicaid count is not expansion enrollment.** C27007 counts everyone 19 to 64 who reports Medicaid or other means-tested coverage. That includes people covered because of a disability, a pregnancy or as parents, who are not subject to the rule. People also tend to under-report Medicaid in surveys. And 2020 to 2024 includes the years when states could not remove people from Medicaid (through spring 2023), so more people had coverage than today. Treat these as a rough size of the population, not a count of people the rule would affect.
6. **The exception is optional.** States must ask CMS for it, county by county, and four states have said they will not use it. CMS has not set a time window or a re-check schedule, so which counties qualify could change with the window a state picks.
7. **Monthly average method.** We averaged the monthly rates. In KFF's window, dividing total unemployed by total labor force over the same months gives the same 121 counties as averaging.
8. **No causal claim.** These numbers show where few adults have jobs. They do not show why.

## Files

- `analysis/workrule/county_table.csv`: every county (50 states and DC), both measures, margins, and pass/fail flags for each test version.
- `analysis/workrule/state_table.csv`: expansion states.
- `analysis/workrule/top25_nojob_only_cni.csv`.
- `analysis/workrule/headline.json`: every number above.
- Raw downloads in `data/raw/workrule/` (not in git).

## Sources (all accessed December 11, 2026)

- Public Law 119-21, sec. 71119 (139 Stat. 308-312): https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm
- CMS, Medicaid Program; Community Engagement Requirement for Certain Individuals, interim final rule, 91 FR 33348 (June 3, 2026): https://www.federalregister.gov/documents/2026/06/03/2026-11094/medicaid-program-community-engagement-requirement-for-certain-individuals . The site blocked automated reading; we read a copy of the official PDF at https://www.aapc.com/codes/webroot/upload/general_pages_docs/document/2026-11094.pdf . Rule text 91 FR 33473; data discussion 91 FR 33386-33387; burden estimate 91 FR 33439.
- CMS fact sheet on the interim final rule: https://www.cms.gov/newsroom/fact-sheets/medicaid-community-engagement-requirement-certain-individuals-interim-final-rule-comment-period-cms
- BLS LAUS county data files: https://download.bls.gov/pub/time.series/la/ (la.data.64.County, la.area)
- BLS API v2, series LNU04000000: https://api.bls.gov/publicAPI/v2/timeseries/data/
- Census Bureau ACS 2020-2024 5-year, tables C18120, C27007, and B23001 (population ages 20 to 64 only): https://api.census.gov/data/2024/acs/acs5
- KFF, Status of State Medicaid Expansion Decisions (November 6, 2026): https://www.kff.org/medicaid/status-of-state-medicaid-expansion-decisions/
- KFF, State Activity Around Expanding Medicaid (state list): https://www.kff.org/affordable-care-act/state-indicator/state-activity-around-expanding-medicaid-under-the-affordable-care-act/
- KFF, A Look at the High Unemployment Hardship Exception to Medicaid Work Requirements Based on Unemployment Data from February 2025 to January 2026 (May 18, 2026): https://www.kff.org/medicaid/a-look-at-the-high-unemployment-hardship-exception-to-medicaid-work-requirements-based-on-unemployment-data-from-february-2025-to-january-2026/
- KFF, An Early Look at Policy Decisions as States Get Ready to Implement Work Requirements (April 30, 2026): https://www.kff.org/medicaid/an-early-look-at-policy-decisions-as-states-get-ready-to-implement-work-requirements/
- KFF, Medicaid Work Requirements Tracker overview (December 10, 2026): https://www.kff.org/medicaid/medicaid-work-requirements-tracker-overview/
