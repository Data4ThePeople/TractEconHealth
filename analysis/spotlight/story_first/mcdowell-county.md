# Story-first read: McDowell County, West Virginia (R007)

Written 2026-12-06 under `~/.claude/d4tp-process/STORY_FIRST.md`, steps 1 to 6. This file only proposes. It builds no analysis and changes nothing in `POST.md`. The numbers marked "feasibility pull" are quick checks run for this read (script kept in the session scratchpad, not the repo). Each one needs a real script and a tie-out before it goes in the post.

---

## 1. The read

McDowell was built from nothing, for one product, by companies based somewhere else. U.S. Steel's Gary works and dozens of other company camps put up the houses, stores and doctors. Then the coal business kept needing fewer miners per ton, and later less coal from here. The urban posts are about places that something left. McDowell is closer to a place that never had a reason to exist apart from the mines. When the mining jobs shrank, the people who stayed were left with no other main employer, and federal checks became the county's biggest source of income. Today 53% of personal income in the county comes from government transfer payments (feasibility pull, BEA). In 1969 the figure was 19%.

How it differs from the other rural picks:
- Owsley County is small family farms held up by a federal crop program. There was no single employer.
- Clarksdale and Clarksville are cotton and race in the South.
- Pine Ridge is land taken by acts of Congress.
- Only McDowell was an industrial company county with one main product. It peaked at 98,887 people, the most of any of the 10 places.

**Overlap to manage:** Owsley's transfer share is even higher (64% in 2024 against McDowell's 53%; feasibility pull, BEA CAINC4). So "lives on federal checks" can't be McDowell's headline. Its distinct shape is the break: wages from local jobs fell from 64% of personal income in 1981 to 39% in 1989, the decade U.S. Steel closed its mines. Owsley's transfer share was already 34% in 1969.

---

## 2. Hedges and open brackets in the draft

| # | Hedge, quoted | What could answer it |
|---|---|---|
| 1 | "[Eric: a magazine puts the county's miners at 15,812 in 1950 and 7,118 in 1960 but names no source. The state mine reports for those years would confirm it. I left the counts out.]" | (a) BEA CAEMP25S county mining jobs, 1969-2000, already pulled. (b) For 1950 and 1960, county "employed persons by industry, mining" from the 1950 and 1960 census, through NHGIS county tables or the County and City Data Book 1952 and 1962. (c) The WV Department of Mines annual reports (pull list item 1). Census counts are by where people live, BEA counts are by where they work, and the state reports count men at mines. Name each one and don't mix them in one line. |
| 2 | "No source we read ties that drop to the floods." (population down 19% and housing down 17%, 2000-2010) | OpenFEMA Hazard Mitigation Assistance Mitigated Properties: count of homes bought out or torn down with FEMA money in McDowell after DR-1378 and DR-1410. Compare that count with the 2,260 housing units lost (13,582 to 11,322). Either answer works: buyouts explain a lot of the housing loss, or very little. |
| 3 | "We do not have tract health data from earlier decades, so we cannot show how health here changed over time." | True for tracts, not for the county. Options: IHME county life expectancy 1980-2014; CDC WONDER age-adjusted death rates for the county (Compressed Mortality 1968-1998, Underlying Cause of Death 1999 on). That gives a 55-year county health line next to the coal line. |
| 4 | "Life expectancy is where the sources disagree." (tracts 76.7 vs county 65.5) | See section 4. Three likely reasons to test: the five tracts leave out Welch; USALEEP is 2010-2015 and CHR is 2021-2023, after the overdose rise; USALEEP's small-tract noise. Compute county life expectancy for 2010-2015 from WONDER to compare the same years. If that county figure is near 70, the gap is mostly time, not place. |
| 5 | "The timing lines up, but no source we read connects them directly." (pills and job loss) | Peer-reviewed work: Metcalf and Wang, "Abandoned by Coal, Swallowed by Opioids?" (NBER Working Paper 26551, 2019), tests coal job loss against opioid deaths across counties. Not yet opened; verify before citing. Also check the injury pathway: mining injury rates and prescriptions. Keep the hedge if the literature doesn't settle it. |
| 6 | "the county averaged 799 coal miners, its lowest since at least 2000" | MSHA county employment goes back to 1983 in the full address-of-record files. The BEA mining series already gives 1969-2022 (with suppressed years 2007-2015). One series, one definition. |
| 7 | Gary closing (sourced to a book review), "County mining jobs fell from 5,814 in 1980 to 3,755 in 1982" | BEA gives 7,601 (1980) and 5,749 (1982), counting all mining jobs and proprietors. The drop is similar in percentage terms (24% vs 35%), but the counts differ. Use one series. Garay's book (pull list item 4) is the tier A source for the review's numbers. |
| 8 | Map caption: the tract with the federal prison "also holds downtown Welch and Kimball, so those towns are told with county data." | Not a hedge to fix, but the reader should know that the Walmart and the county seat sit outside the five tracts. The locator map should mark them. |

---

## 3. The question only McDowell raises

**Did McDowell's coal run out, or did coal just stop needing McDowell's people?**

Mine work moved from picks and loaders to continuous miners and longwalls. A county can keep producing coal while losing most of its miners, or lose the coal and the miners together. The two shapes call for different policy questions, and either one is worth publishing.

**Test:** coal tons per mining job, by year, in the county.

- Tons: WV Office of Miners' Health, Safety and Training, mine-level production summed to the county. Sheet 1883-2008 is consistent; don't join the 2009-2021 sheet without checking for the jump the sourcing pass flagged.
- Jobs: BEA CAEMP25S (SIC mining, 1969-2000) and CAEMP25N (NAICS mining, 2001-2022), county. 1950 and 1960 from census industry tables (hedge 1).

**Feasibility pull (to be rebuilt and tied out):**

| Year | Coal (million tons, state file) | Mining jobs (BEA) | Tons per job |
|---|---|---|---|
| 1969 | 13.2 | 6,465 | 2,042 |
| 1976 | n/a in table | 9,523 (peak) | 1,022 |
| 1980 | n/a in table | 7,601 | 1,211 |
| 1987 | 4.81 | 1,469 | 3,275 |
| 1990 | 7.26 | 1,676 | 4,332 |
| 2000 | 3.31 | 740 | 4,469 |

What it seems to show, to be checked: two different eras.
- In the 1970s, jobs rose while tons fell, so output per job fell by half. The obvious explanation to check is national: the 1969 Federal Coal Mine Health and Safety Act and the 1977-78 strike lowered output per miner everywhere. Compare with WV and U.S. figures from EIA or MSHA before saying anything about McDowell alone.
- From 1980 to 1990, mining jobs fell 78% while tons per job rose to more than 3.5 times the 1980 level (state the percentage, not the multiple, in the post). The coal didn't run out: in 1990 the county still mined 7.3 million tons. The jobs went faster than the coal did.

Add a second panel for what replaced the paychecks: BEA CAINC4 shares of county personal income.
- Transfers: 18.6% (1969), 30.7% (1981), 40.3% (1989), 53.1% (2024). U.S. 2024: 18.2%. WV 2024: 29.5%.
- Wages and salaries by place of work: 74.2%, 63.9%, 38.8%, 36.7%.

**What the data cannot show:**
- Whether the miners who lost jobs were the ones who left or the ones who stayed. County counts can't follow people.
- Whether transfers are mostly retirement, disability, Medicaid or food aid. BEA CAINC35 splits that out; pull it before saying which.
- Tons and jobs are counted differently (mines vs. jobs by place of work).
- BEA mining includes non-coal mining (small here).

Section framing: no blame on any one company beyond what the sources say. The system point is a county built around one industry, with no plan for the people when that industry needed fewer of them.

---

## 4. Striking numbers and the obvious explanation to test

| Number in the draft | Obvious explanation | Test and early result |
|---|---|---|
| "A third of all homes stand empty" (33%) and vacancy "rose from 16% to 33%" | Survey vs count. 1990-2010 are census counts and 2020-2024 is the ACS, which is known to read higher on vacancy in small places. | **Feasibility pull: the 2020 census count for the five tracts is 19.6% vacant**, not 33%. The ACS also puts 78% of vacant homes in "other vacant." The rise from 18% to 33% is mostly a change of source. Recommend using the 2020 count (19.6%) and dropping the 33% line from the table, text and chart 03. This affects the table in the series template too. |
| Unemployment 6% vs 5% | Unemployment counts only people looking for work. | Feasibility pull: 31% of people 16 and older are in the labor force, against 64% in the U.S., and 29% have a job, against 60%. Show the share with a job instead, as in West Baltimore. |
| Population down 81% from 1950 (19,111 in 2020) | Prison inmates are counted in 2020. | The 2020 count includes 1,881 people in adult correctional facilities. Without them, the drop is larger. Say so in a note. County boundaries didn't change, so that check passes. |
| Diabetes 23%, high blood pressure 53%, fair or poor health 39% | Age. 25% of residents in the five tracts are 65 or older, against 17% in the U.S. (feasibility pull, ACS B01001). | Indirect standardization with WV BRFSS rates by age, as in El Segundo. Report how much age explains. |
| Low income 67% | Retirees on Social Security show up as low income; age again. | 54% of households get Social Security, against 31% in the U.S.; 18% get SSI, against 5% (feasibility pull, B19055 and B19056). SSI is the disability figure worth reporting. Split low income by age (B17024). |
| Life expectancy 65.5 (county, 2021-2023) vs 76.7 (tracts, 2010-2015) | Different years and places, and the overdose rise in between. | Hedge 4. |
| 96 pills per resident per year, 66th of 3,034 counties | Pharmacies in McDowell may serve Virginia neighbors, and the population base is small. | Compare McDowell with Tazewell and Buchanan counties in Virginia and with Mingo; check how many pharmacies made the purchases in the ARCOS pharmacy file. |
| Overdose 165 per 100,000 (2021) | CDC model estimates smooth small counties. | Pull CDC WONDER counts and crude rates with confidence intervals, and say when WONDER suppresses a number. |
| Coal output fell 28% from 1957 to 1958 | The 1958 national recession. | Compare the WV statewide drop the same year. If the state fell by a similar share, say so. |

---

## 5. Pictures the story needs

1. **Locator map near the top.** Shade the five tracts and mark Welch, Gary, Kimball (the former Walmart), the federal prison, the Tug Fork and Elkhorn Creek, the Virginia and Kentucky lines, and a state inset. Measure the road distance to the nearest four-lane highway or interstate (I-77 at Bluefield is the likely answer; confirm). Script pattern: `scripts/99aa_locator_map_elsegundo.py`. Census TIGER, public domain.
2. **Historical map.** USGS topoView 1:62,500 quadrangles for Welch and the Gary area from the 1910s-1920s, clipped and joined as in El Segundo, with today's tracts drawn on top. It shows how densely the camps filled the hollows. Public domain. Check which sheets exist with the S3 listing for `HistoricalTopo/GeoTIFF/WV/`.
3. **Photos.**
   - Russell Lee's 1946 photos for the federal Coal Mines Administration medical survey (National Archives, Record Group 245, public domain). He worked in southern West Virginia coal camps. Check which frames are captioned McDowell County, Gary, Bartley or other camps in the five tracts before using any.
   - Library of Congress Sanborn fire insurance maps of Welch, Gary or Keystone, where they exist before 1927 (public domain).
   - Wikimedia Commons photos of Gary, War or Welch today (check each license).
   - The Kimball War Memorial has its own story about Black miners and veterans. Only use it if the post discusses it.
4. **Before and after.** The same Gary hollow on a 1920s topo sheet and on today's imagery or a Commons photo. Or a 1946 Lee photo of a camp matched with a present-day photo of the same spot, if one exists with a clear license.
5. **Chart, to replace the template charts:** tons per mining job, with the income-shares panel (section 3).

---

## 6. Health access and policy

- **Who pays for care now.** Feasibility pull (ACS C27007): 52.7% of residents in the five tracts are covered by Medicaid, all ages. Next, pull C27007 and B27010 by age, and compare with the county, West Virginia and the U.S.
- **Expansion and the 2027 work rules.** West Virginia expanded Medicaid in 2014. The federal work rules apply only to expansion adults ages 19 to 64. Before writing about the risk:
  - check how many McDowell residents are in that group, from the WV Department of Human Services county enrollment reports, if they are published by county;
  - check how exemptions for disability, caregiving and medical frailty would apply where 18% of households get SSI;
  - check the date and status of every rule (start date, any court stay, state options), as Flint did.

  The core question: in a county where 29% of adults 16 and older have a job, how many expansion adults would have to prove work, and how many are exempt? Either answer is publishable.
- **Black lung.** NIOSH Coal Workers' Health Surveillance Program reports on the rise of severe black lung in central Appalachia since 2000. Federal black lung benefit counts (DOL OWCP) may exist only by state; check for county data. Tie to the miners who stayed, without saying more than the sources do.
- **Hospitals and the company doctor before them.** Research needed, nothing verified yet:
  - the company doctor payroll checkoff in the camps;
  - the 1946 federal medical survey of the coal industry (the Boone report, which the Russell Lee photos came from);
  - the UMWA Welfare and Retirement Fund and its Miners Memorial Hospitals (check whether any was in McDowell);
  - which hospitals serve the county today, including Welch Community Hospital and its ownership, and any closures.

  This is the "who pays for care" thread over a century: the company, then the union fund, then Medicaid and Medicare. Every link needs a source.
- **Disability.** SSA county reports on SSI and on Social Security disability beneficiaries (OASDI Beneficiaries by State and County) give county counts by year. A line next to mining jobs would show whether disability rolls grew as jobs fell. The data can't show why any one person qualified.

---

## 7. Charts and sections to drop or rework

- **Chart 03, low income and vacancy.** This is the series template, and its vacancy line rests on the source change shown in section 4. Drop it. Keep the low-income share as a sentence, split by age.
- **Chart 02, tract population 1990-2024.** It repeats the county chart's story over a shorter span. Fold the tract numbers into the text, or add them as a second line on the county chart.
- **Chart 04, overdose model estimates.** Rebuild it from WONDER counts, or replace it with a county health line over 50 years (hedge 3), which fits this story better. Keep the pill shipments either way.
- **"Pills, a prison and a store."** This section is a grab bag. Split it:
  - The Walmart closing goes with the jobs and income panel.
  - The prison becomes a note on population counts.
  - The pills go with health.
- **Key measures table: unemployment row.** It misleads here (section 4). Raise with Eric whether the series table should show the share with a job instead. That change would touch all 10 posts, so it is his call.

---

## Proposed analyses, ranked by value

1. **Tons per mining job and the income shift,** 1950-2024 (section 3). This is the question only McDowell raises, and the data is public and already partly pulled.
2. **Vacancy check: census count vs survey** (section 4). It corrects a number in the table and in chart 03. It is small to build and changes what the post says.
3. **Who pays for care, by age, plus the work-rule check for expansion adults** (section 6). This is the closing section, as in El Segundo and Flint.
4. **County health over 50 years:** WONDER death rates, IHME life expectancy, and same-years life expectancy to settle hedge 4.
5. **Age-standardized diabetes, blood pressure and COPD** (section 4).
6. **FEMA flood buyouts vs housing loss, 2000-2010** (hedge 2).
7. **Share with a job replacing unemployment,** plus the SSI and disability line.
8. **Pills:** compare with neighboring Virginia counties and check pharmacy concentration.
9. **Locator map, 1920s topo map of Gary Hollow, and Russell Lee photos** (section 5). These are visuals, not analyses, but the locator map is standard and should be built first.

**Research leads, all unverified:**
- the Appalachian Land Ownership Task Force study (1981) and "Who Owns West Virginia?" (2013) on absentee land and mineral ownership in McDowell;
- Metcalf and Wang (NBER 26551);
- the history of company and union health care;
- Myers's dissertation (pull list item 2).

Every claim needs the page opened and checked before it enters the post.
