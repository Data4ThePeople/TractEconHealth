# Datasets

One section per dataset, written before any analysis and updated as the work turns up more. Items marked
**(check)** are confirmed from the downloaded data during the build and the result is written here.

## American Community Survey, 2020-2024 5-year estimates (U.S. Census Bureau)

**What it is.** Survey-based estimates for every census tract and county, pooled from responses collected January 2020
through December 2024. Each value describes the five-year period, not any single year.

**Where it comes from.** Census Data API, `https://api.census.gov/data/2024/acs/acs5`, one call per table and
state for `tract:*`. Free key (`CENSUS_API_KEY`). Script: `scripts/01_fetch_acs.py`. Tables: B01003 (total
population), B26001 (group quarters population), B19013 (median household income), C17002 (ratio of income to
poverty), B23001 (sex by age by employment status), B23025 (employment status), B25070 (gross rent as a share of
income), B25071 (median gross rent as a share of income), B25140 (housing costs as a share of income, by
tenure), B22003 (SNAP receipt), C27007 (Medicaid or means-tested coverage by sex and age), B27010 (health
insurance by age), B19057 (public assistance income), B19083 (Gini index), B19301 (per capita income).
Every estimate is saved with its margin of error, along with the table's variable labels. The same tables are
pulled for every county (`for=county:*`, one call per table) by `scripts/05_fetch_acs_county.py`. Allocation
tables for the coverage check (B99192, B99231, B992701, B99221, B992518) are pulled by
`scripts/04_fetch_allocation.py`.

**Version and vintage.** 2020-2024 5-year release, published January 29, 2026. The Bureau does not revise a published ACS release.

**Coverage.** 50 states and DC on 2020 census tract boundaries and 2024 county boundaries, where Connecticut's
nine planning regions replace its eight old counties. Puerto Rico is left out because PLACES does not
cover it. Every value is an estimate from a sample of about 1 in 8 households over five years. The Bureau
weights responses to match its own population estimates; values are not filled in for tracts with no sample.
A blank median means the sample was too small to compute it.

**Changes over time.** 2020 tracts differ from the 2010 tracts used in the 2015-2019 release (see the
relationship file below). In 2020 the pandemic cut in-person follow-up and response rates fell; the Bureau
used adjusted weights for 2020 and still includes 2020 in this five-year window. Income values are in 2024
dollars, adjusted by the Bureau using CPI-U-RS.

**Suppressed, censored or masked values.** Median household income is top-coded at $250,001 and bottom-coded
at $2,499; the API returns those bounds. Annotation codes in the margin of error fields (for example -555555555
for "controlled, no sampling error", -222222222 for "too few cases to compute", -666666666 for "cannot be
computed") are treated as missing for the estimate when they appear in the estimate field, and as a zero or
unknown margin otherwise. Top-coded incomes stay as published in every calculation; 541 analysis tracts sit at the $250,001 cap. The viz
and the hero do not draw those tracts when income is on the axis, since they would stack on one value, and say so;
they stay in the rank correlation and the median line.

**Missing data.** Tracts with zero population return zeros or null medians. These tracts are dropped by the
population filter (under 500 people).

**Revisions.** None. We pin the 2020-2024 release.

**Units and rounding.** Counts are whole numbers; medians in dollars; B25071 in percent to one decimal; the Bureau publishes 50.0% or more as 51.0 (4,881
analysis tracts) and 10.0% or less as 9.0 (271 tracts), and the viz shows those as the caps. Shares
we compute are rounded only for display.

**Known quirks.** Small tracts have large margins of error; a share computed from a few dozen households can
swing widely. Tracts dominated by group quarters (prisons, dormitories, nursing homes, military barracks)
describe institutions rather than neighborhoods, and household measures such as income and SNAP leave out
group quarters residents entirely. These are filtered out (group quarters 50% or more of total population).
The C27007 Medicaid table counts the civilian noninstitutionalized population, a different base from the
household tables.

**Uncertainty.** Margins of error are published at 90% confidence. Margins for sums use the Bureau's root of
summed squares; margins for shares use the Bureau's ratio formula. For median household income, the
coefficient of variation (margin of error divided by 1.645, over the estimate) passes 30% in 4.8% of the 77,167
analysis tracts with a published margin; see the source coverage check for the other measures.

**License and attribution.** Public domain. Credit: U.S. Census Bureau, American Community Survey 2020-2024
5-year estimates.

## American Community Survey, 2015-2019 5-year estimates (U.S. Census Bureau)

**What it is.** The last five-year release before the 2020-2024 window, so the two periods do not overlap.
Used for one measure only: change in the size of the labor force.

**Where it comes from.** `https://api.census.gov/data/2019/acs/acs5`, table B23025, all tracts and all counties.
Same scripts.

**Version and vintage.** Published December 2020. Not revised.

**Coverage.** 2010 census tract boundaries; 2019 county boundaries. Collected 2015 through 2019, before the
pandemic. For counties, labor force change matches the same county code in both periods. It is blank for
Connecticut's planning regions and for Alaska's Chugach (02063) and Copper River (02066) census areas, whose codes
do not appear in the 2015-2019 county file.

**Changes over time.** Tract boundaries differ from 2020-2024; handled by the tract families below. Population
controls in 2015-2019 come from estimates built on the 2010 census; 2020-2024 controls come from the 2020
census, so a part of any change can reflect the new base rather than real change.

**Suppressed, censored or masked values.** None for B23025 counts.

**Missing data.** Zero-population tracts return zeros.

**Revisions.** None.

**Units and rounding.** Whole persons.

**Known quirks.** Labor force is people 16 and over who are working or looking for work, so the measure moves
with population growth as well as with participation.

**Uncertainty.** Each period's estimate has its own margin of error; the change between them is noisier than
either. Change is computed for tract families, not single tracts, which pools sample and reduces noise.

**License and attribution.** Public domain. U.S. Census Bureau.

## 2020 census tract relationship file (U.S. Census Bureau)

**What it is.** One row for every piece of land or water shared by a 2010 tract and a 2020 tract, with the
area of each tract and of the shared piece.

**Where it comes from.**
`https://www2.census.gov/geo/docs/maps-data/data/rel2020/tract/tab20_tract20_tract10_natl.txt`, pipe-separated.
Script: `scripts/02_crosswalk.py`.

**Version and vintage.** 2020 relationship files, published 2021. Fixed.

**Coverage.** All 2010 and 2020 tracts.

**Changes over time.** Not applicable.

**Suppressed, censored or masked values.** None.

**Missing data.** None.

**Revisions.** None.

**Units and rounding.** Square meters.

**Known quirks.** Boundary edits often create tiny slivers of overlap. We link a 2010 tract and a 2020 tract
only when their shared land is at least 2% of either tract's land, or, when either tract is all water, their
shared water is at least 2% of either tract's water, then group
linked tracts into families. Families are built for 50 states and DC. Of 68,562 families, 56,496 pair one 2010 tract with one 2020 tract. The
largest family chains 67 tracts together. Labor force change is computed for each family and given to each
2020 tract in it. Ignoring slivers under 2% leaves a small mismatch at family edges.

**Uncertainty.** None published. Area is used only to decide links, not to split counts.

**License and attribution.** Public domain. U.S. Census Bureau.

## PLACES: Local Data for Better Health, census tract data, 2025 release (CDC)

**What it is.** Model-based estimates of the share of adults in each tract with a given health condition,
behavior or social need. These are not survey results for the tract. CDC fits a statistical model to a
national survey and uses it to predict a value for every tract.

**Where it comes from.** data.cdc.gov dataset `cwsq-ngmh` (long format, one row per tract and measure), pulled
with the Socrata API in pages of 200,000 rows. Script: `scripts/03_fetch_places.py`. Method pages:
https://www.cdc.gov/places/methodology/index.html, https://www.cdc.gov/places/faqs/index.html,
https://www.cdc.gov/places/current-release-notes/index.html.

**Version and vintage.** 2025 release (dataset last updated December 2025). 35 measures use 2023 BRFSS survey
data; five use 2022 BRFSS because the survey asks them every other year (all teeth lost, dental visits,
mammograms, colorectal cancer screening, short sleep). The model also uses ACS 2019-2023 data and 2020 census
block population counts. Each annual release refits the model, and CDC says the estimates should not be used
to track change in a place over time.

**Coverage.** 50 states and DC. Tracts with fewer than 50 adults get no estimate. 40 measures in the release.
Seven health-related social needs measures (food insecurity, loneliness, lack of social and emotional
support, housing insecurity, utility shutoff threat, transportation barriers, SNAP receipt) come from an
optional BRFSS module that only 39 states and DC ran. **Kentucky and Pennsylvania have only 5 of the 40 measures** in this release (the five based on 2022 BRFSS: all teeth
lost, dental visits, mammograms, colorectal screening, short sleep), so both states have no health index and are
left out of the tract analysis. We do not fill them from the 2024 release, which rests on 2022 survey data and an
earlier model fit, because that would mix years in one comparison. The seven social-needs measures are also missing in Colorado, Florida, Oregon,
South Dakota, Tennessee, Texas, Vermont, Washington and Wyoming. The file holds 83,522 tracts and 40 measures;
83,508 of the tract IDs match 2020 ACS tracts, so the release uses 2020 tract boundaries. The other 14 do not
appear in the ACS tract list.

How the estimates are made, in plain words: CDC fits a model for each measure to individual BRFSS answers,
using each person's age, sex, race and ethnicity, and education, plus the share of adults in their county
below 150% of the poverty line, with state and county effects. It then applies the model to the 2020 census
count of people of each age, sex and race in every block and adds the blocks up to tracts. CDC's FAQ (https://www.cdc.gov/places/faqs/index.html,
December 11, 2025) adds: "In the prediction step of the modeling process, we do use census-tract poverty
estimates." The methodology page and the 2022 PLACES paper (Greenlund et al.) name only the county poverty input,
and none of these say which tract poverty table or vintage is used. So tract-to-tract differences within a county come
from differences in who lives there (age, sex, race, education) and in tract poverty, not from asking people
in that tract. **This matters for this project:** part of any link between a tract's economic measures and its
PLACES health estimates is built in by the model. We disclose this, and we check the main result against
county death rates, which are counted rather than modeled.

**Changes over time.** 2025: "feelings of social isolation" renamed "feelings of loneliness" with a new
definition (always, usually or sometimes lonely); cervical cancer screening dropped.

**Suppressed, censored or masked values.** No estimate for tracts under 50 adults; those tracts are simply absent
from the file (the footnote field is empty on every row). These tracts are also removed by our population filter.

**Missing data.** Blank values for small tracts and for states that did not run the optional module.

**Revisions.** Each release replaces the last. We pin the 2025 release.

**Units and rounding.** Crude prevalence, percent of adults 18 and over, one decimal. Tract estimates are not
age-adjusted (CDC does not publish age-adjusted tract values), so tracts with older residents show more
chronic disease partly because of age.

**Known quirks.** CDC asks users not to rank places with these estimates and not to use them to evaluate local
programs, because the model cannot see local effects. Depression is "ever told by a health professional,"
a lifetime measure that also depends on access to care.

**Uncertainty.** 95% intervals from 1,000 simulated runs are published with each value. CDC validated the
model at state, county and city level; it reports "strong/moderate" agreement and gives no tract-level
validation. A 2017 Boston study found neighborhood-level agreement was weak for current smoking and frequent
mental distress.

**License and attribution.** Public domain (U.S. government). Credit: CDC, PLACES: Local Data for Better
Health, 2025 release.

## PLACES: Local Data for Better Health, county data, 2025 release (CDC)

**What it is.** CDC's own county estimates from the same model and survey years as the tract release, for the
same measures. Used for the county view's health measures and health index. These are not averages of tract
values.

**Where it comes from.** Socrata dataset `swc5-untb` on data.cdc.gov, crude prevalence. Script:
`scripts/06_fetch_places_county.py`. Updated December 4, 2025.

**Coverage.** 3,144 counties in the file. As with tracts, Kentucky and Pennsylvania lack the measures based on 2023
survey data, so they drop out. Connecticut appears as its nine planning regions, which match the ACS 2024 county
codes.

**Everything else** (model, intervals, quirks, license) is as described for the tract release above.

## Group quarters and population filters

Applied in `scripts/10_build.py`, logged in `data/processed/filter_log.csv`: 84,401 tracts in 50 states and DC;
83,344 with 500 or more people; 82,562 after dropping tracts where group quarters are half or more of the
population; 77,919 with PLACES estimates for the measures based on 2023 survey data (Kentucky and Pennsylvania drop
here); 77,918 with both indexes. Of those,
77,708 have a published median household income, the headline economic measure.

Counties, same filters, in `scripts/11_build_county.py`, logged in `data/processed/county_filter_log.csv`: 3,144
counties; 3,136 with 500 or more people; 3,135 after the group quarters filter; 2,948 with PLACES estimates for the measures based on 2023 survey data and both indexes.

## County Health Rankings, supplemental data release, March 25, 2026 (University of Wisconsin Population Health Institute)

**What it is.** County measures compiled from federal sources. We use three that are counts of deaths, not
model estimates: drug overdose deaths (measure 138, 2021-2023), suicides (measure 161, 2019-2023) and life
expectancy (measure 147, 2021-2023). Shown in the county view and used for the county check, never placed on
tracts.

**Where it comes from.**
`https://www.countyhealthrankings.org/sites/default/files/media/document/analytic_supplement_20260325%5B1%5D.csv`
and its codebook PDF. No login. The data come from NCHS mortality files and Census
population estimates. We use this rather than CDC WONDER because the WONDER API does not return county-level
results.

**Version and vintage.** Supplemental release of March 25, 2026.

**Coverage.** All counties. Deaths are counted in the county where the person lived.

**Changes over time.** Each release shifts the pooled years forward.

**Suppressed, censored or masked values.** Counties with too few deaths have no value. The codebook does not state the cutoff
for these measures; in this file the smallest death count with a value is 10. Of the 2,948 counties in the county view, overdose deaths are blank for 1,080,
suicides for 675 and life expectancy for 78. These are mostly small counties, which tilts the overdose and
suicide checks toward larger counties.

**Missing data.** Blank for suppressed counties.

**Revisions.** Pinned to this release.

**Units and rounding.** Overdose deaths and suicides per 100,000 people. The codebook does not say whether
they are age-adjusted, so we tested it: every overdose rate equals deaths over population times 100,000 (a crude
rate), and suicide rates do not (median gap 0.7 per 100,000), which fits an age-adjusted rate. Crude overdose rates
partly reflect each county's age mix. Life expectancy in years.

**Known quirks.** Connecticut's counties were replaced by planning regions in 2022. The supplement says
Connecticut data may be reported by county or planning region depending on the measure. All 2,948 county codes in
the county view matched a row in the file.

**Uncertainty.** Confidence intervals published per county.

**License and attribution.** Free to use with credit: County Health Rankings & Roadmaps, University of
Wisconsin Population Health Institute, 2026.

## Source coverage check (scripts/40_coverage.py, analysis/coverage.json)

How much of what we use was measured directly, how much the publisher filled in or modeled, and how large the
publisher's own uncertainty is. Run on the 77,918 tracts in the analysis.

**PLACES: none of the tract values are direct measurements.** Every tract number is a prediction from CDC's
model, which takes BRFSS survey answers (about 400,000 adults a year, nationwide), fits how each health measure
varies with age, sex, race and ethnicity, education and county and tract poverty, and then applies that fit to
each tract's population counts. A tract's value says what the model expects for people like the ones who live
there, in that county, at that poverty level. It does not come from surveying that tract. The 95% intervals CDC
publishes are wide: the typical tract's obesity interval spans 9.8 points around a value of 34.1%, and across the
14 health index measures the median interval runs 19% to 36% of the value. Because tract poverty is a model input,
part of the link between tract income and tract health is built into the estimates. The county life expectancy
check (below) uses counted deaths and is the result to lean on for that reason. The viz cannot show measured and
modeled values apart, because no tract value is measured.

**ACS: a large share of income answers are filled in by the Census Bureau.** When a household skips a question
or gives an answer that fails edits, the Bureau fills it in from a similar household nearby (hot-deck
allocation). Shares of answers allocated, from the B99 tables:

| Item | Nationally | Typical tract | Lowest-income fifth of tracts | Highest-income fifth |
|---|---|---|---|---|
| Household income, some or all filled in (all but "no income allocated") | 37.8% | 37.4% | 41.3% | 33.9% |
| Household income, all of it filled in | 17.8% | | | |
| Employment status | 11.5% | 10.4% | 10.9% | 10.0% |
| Any health insurance item | 20.3% | 19.5% | 18.9% | 19.3% |
| Gross rent | 17.8% | 15.6% | 16.2% | 16.0% |
| SNAP receipt | 2.9% | 2.3% | 2.6% | 2.1% |

Income is filled in more often in lower-income tracts; the other items differ little by income. Employment status allocation rose from 9.0% in 2015-2019 to 11.5%
in 2020-2024, so the labor force change measure compares two periods with different shares of filled-in answers.

**ACS sampling error is large at the tract level.** The typical tract's median household income has a 90% margin
of error of 20.6% of the estimate (27.4% in the lowest-income fifth of tracts, 18.0% in the highest), among the
77,167 tracts with a published margin (top-coded and other annotated tracts have none). The share above 200%
of poverty has a typical margin of 8.7 points. For the unemployment rate, the margin is more than half the
estimate in 92.6% of tracts, for SNAP in 62.6% and for uninsured in 59.6%. Noisy measures show weaker links to
anything, which may be part of why unemployment relates only weakly to health here. Larger error at the low end also
adds some spread among low-income tracts that comes from measurement, not from health.

**County Health Rankings: counted deaths, blanked when too few.** Overdose deaths are blank for 1,080 of
2,948 counties (36.6%, holding 4.4% of the population in the county view), suicides for 675 (22.9%, 2.4% of
population) and life expectancy for 78 (2.6%, 1.2%). Blank counties are small: median population 8,160 for blank
overdose counties against 49,432 for those with a value.

## Method (how the measures and indexes are built)

Tracts in `scripts/10_build.py`, counties in `scripts/11_build_county.py`, tests in `scripts/20_analysis.py`.

**Headline economic measure: median household income.** Its link to the health index is as strong as any
economic measure's (0.82 for tracts, tied with income per person; highest of all at the county level), it holds up against counted life expectancy at the county level, and readers know what it means.
The economic index stays in the viz as a second view.

**Economic measures (ACS 2020-2024 unless noted).** Median household income (B19013). People at or above 200% of the
poverty line: C17002 "2.00 and over" over the C17002 total. Prime-age labor force participation: B23001 people
25-54 in the labor force (including armed forces) over all people 25-54, both sexes. Prime-age employment: the same
base, with civilian employed plus armed forces on top. Unemployment rate: B23025 unemployed over civilian labor
force. Labor force change: B23025 labor force for each tract family in 2020-2024 over the same family in
2015-2019, minus one, blank when the family had under 100 people in the 2015-2019 labor force. Housing cost
burden: B25140 "Over 30 Percent" for owners with a mortgage, owners without, and renters, over all occupied units
minus "Not Calculated." Median rent as share of income: B25071. SNAP: B22003 households receiving over all
households. Medicaid: C27007 people with Medicaid or means-tested coverage (all age and sex groups) over the total.
Uninsured: B27010 "No health insurance coverage" (all age groups) over the total. Public assistance: B19057
households with cash public assistance over all households. Gini (B19083) and income per person (B19301) are shown
but not in the index.

**Health measures (PLACES 2025, crude prevalence, % of adults).** Obesity, diabetes, high blood pressure, coronary
heart disease, COPD, any disability, frequent physical distress, fair or poor health, depression, frequent mental
distress, current smoking, binge drinking, no leisure-time physical activity, short sleep. Food insecurity,
loneliness and lack of social and emotional support are shown but not in the index.

**Indexes.** Each measure is turned into a national percentile rank across the 77,919 tracts that pass the filters and have
PLACES estimates (rank divided by the number of tracts with a value, tied values averaged, 0 to 100), flipped where lower is better so that higher always means better. The index is the plain average of a
tract's ranks, and a tract needs at least 75% of the measures (9 of 12 economic, 11 of 14 health). Each index is
then stretched so the lowest tract is 0 and the highest is 100. Housing cost burden, median rent share and labor force change stay in the
economic index even though each relates only weakly to health, because the index was defined before the analysis
and dropping measures after seeing their link to health would tune the result.

**Counties.** The same ACS definitions, applied to county tables. Health measures are PLACES county estimates.
Both indexes are rebuilt with percentile ranks taken across counties.

**Shape tests.** Run with median household income on the x-axis (and repeated for the economic index). Binned
medians: 50 equal-count groups along income, with the 10th, 25th, 50th, 75th
and 90th percentile of the health index in each. Broken-line fit: a continuous line with one bend, the bend tried
at 91 evenly spaced dollar values between the 5th and 95th percentile of income, keeping the one with the smallest squared error;
200 bootstrap resamples give a range for the bend. Also a straight line on the log of income, for comparison. Spread: interquartile range of the leftover distance from
that line on each side of the bend. The bend is refit in each state with 200 or more tracts, and its gain is measured against a straight line in
that state. Rank (Spearman) correlations nationally, by state, below and above the bend,
and within counties (each tract's values minus its county average). County check: ACS county median household income
(and the county economic index) against the PLACES county health index and against County Health Rankings life
expectancy, overdose deaths and suicides.

---

# Community spotlight series (follow-on posts)

The sources below are used to pick and document 10 neighborhood spotlights. The income-health-viz post does not use them.

## PLACES: Local Data for Better Health, census tract data, 2024 release (CDC), Kentucky and Pennsylvania only

- **What:** the same model-based tract estimates as the 2025 release. Pulled from data.cdc.gov dataset ai6z-tcin by `scripts/71_fetch_places2024_kypa.py`.
- **Vintage:** BRFSS 2022 for most measures (some 2021). The 2025 release has no health estimates for these two states.
- **Use:** screening only. Each 2024 measure is placed in the national 2025 distribution. The index formula is then applied, and the result is placed in the national index distribution.
- **Caveat:** a Kentucky or Pennsylvania tract is compared against other states' figures from a year later. That's close enough to screen with. Any number shown for those places names the 2024 release.
- **Coverage:** 4,627 tracts after the same population and group quarters filters.

## Rural-Urban Commuting Area codes, 2020 (USDA Economic Research Service)

- **What:** a code from 1 to 10 for each 2020 tract, based on population density, urbanization and daily commuting (2020 census and ACS 2016-2020).
- **Source:** `RUCA-codes-2020-tract.csv` from ers.usda.gov.
- **Use:** codes 1-3 are urban, 4-6 micropolitan (small cities), 7-10 rural. Micropolitan places are assigned to a week by their story and flagged.
- **Quirk:** 63 qualifying tracts have no code.
- **Revision:** ERS revised the product on December 9, 2025, for a 1990 formatting error. The 2020 codes we use were not affected.

## 2020 census tract boundaries, cartographic boundary file 1:500,000 (U.S. Census Bureau)

- **What:** `cb_2020_us_tract_500k`. Used only to find tracts that share a border.
- **Rule:** two tracts are neighbors if they share more than 50 meters of edge, in an equal-area projection (EPSG 5070). Corner touches don't count.
- **Caveat:** the generalized lines are fine for adjacency. They are not used to measure area.

## NHGIS tract time series and tract crosswalk, 1970-2020 (IPUMS NHGIS, University of Minnesota)

- **Source:** extract nhgis0010, pulled by `scripts/70_fetch_nhgis.py` with the IPUMS API.
- **Nominal tract series, 1970-2000 decennial:**
  - Tables: total population (AV0, also 2010 and 2020), race (B18), persons below poverty (CL6) and poverty universe (AX6), median household income (B79, from 1980), median family income (AB2, from 1980), labor force and employment status (B84), and households by income (BS7).
  - "Nominal" means each year is on its own tract lines, linked by tract code only. A code match does not prove the same area, so finalists get a map overlay.
- **Standardized to 2010 tracts, 1990-2020:** population (CL8), race (CM1), occupancy (CM9), tenure (CN1). NHGIS standardized tables at tract level start in 1990 and cover only these census short-form items. Income, poverty and jobs are available only on each year's own tract lines.
- **Tract maps:** 1970, 1980 and 1990 tracts on the 2008 TIGER/Line basis, and 2010 tracts.
- **1990-2010 tract crosswalk** (`nhgis_tr1990_tr2010`): weights built from census blocks, giving the share of each 1990 tract's population that falls in each 2010 tract. NHGIS has no 1970 or 1980 tract crosswalk.
- **Coverage gap:** in 1970 only metro areas had tracts. All counties were tracted by 1990. Most rural tracts therefore start in 1990, and rural history before that comes from county data.
- **Citation:** Manson, Schroeder, Van Riper, Knowles, Kugler, Roberts and Ruggles. IPUMS NHGIS. Free for research with citation.

## Spotlight screen (`scripts/72_screen.py`)

- **Qualifying tract:** bottom 20% nationally on median household income and on the health index (ranks among the 77,708 published tracts; Kentucky and Pennsylvania placed as described above).
- **Neighborhood:** qualifying tracts that share a border, grouped. Groups over 8 tracts are split by starting at the deepest tract and adding the deepest neighbors until there are 8.
- **Depth:** the population-weighted average of the income and health percentiles. Lower is deeper.
- **Boundary stability, 1990 to 2020:**
  - The neighborhood's 2020 tracts are matched to 2010 tracts (each 2010 tract with half or more of its land in the neighborhood). Those are matched to 1990 tracts by population weight.
  - Score: the smaller of (a) the share of the neighborhood's 1990 population that comes from 1990 tracts at least 80% inside it, and (b) the share of those tracts' population that is inside it. This is multiplied by the 2010-2020 land match.
  - The neighborhood passes at 0.80.
  - Population loss, demolition or turnover never disqualify a place. Only boundaries do.
  - When the neighborhood is one piece of a larger old tract, it can be compared on the old tract's outline instead. That's a judgment call, recorded per spotlight.
- **Candidate list:** the deepest neighborhoods of at least 1,500 people.
  - 60 urban, at most 3 per urban area.
  - 45 rural (at most 4 per state) and 15 micropolitan (at most 2 per state).
  - Plus the seed places Eric named, found by the nearest neighborhood to a point.
- **Output:** `analysis/spotlight/clusters.csv` (all 4,053 neighborhoods) and `candidates.csv` (131).

## U.S. Small-area Life Expectancy Estimates Project (USALEEP), 2010-2015 (NCHS, CDC)

- **What:** life expectancy at birth for most 2010 census tracts, from 2010-2015 death records and the 2010 census. File `US_A.CSV` from ftp.cdc.gov.
- **Use:** one life expectancy figure per spotlight, the average over the neighborhood's 2010 tracts weighted by 2010 population.
- **Limits:** tracts with too few deaths have no estimate, and the "fit" column gives the share of population covered. NCHS publishes a standard error per tract, and small tracts carry wide ranges. It is a single period, not a trend.

## ACS 5-year tract counts for history: 2008-2012 (2010 tracts) and 2020-2024 (2020 tracts)

- **Source:** Census API (`scripts/73_fetch_history_extras.py`).
- **Variables:** poverty (B17001), civilian labor force and unemployed (B23025), total and Black alone population (B02001), occupancy (B25002), tenure (B25003).
- **Missing values:** negative annotation codes are set to missing.

## Spotlight then-and-now tables (`scripts/74_history.py`, `analysis/spotlight/history_long.csv`)

Census counts from each era are added up onto the same neighborhood. Rates are computed from the summed counts.
- **1970 and 1980:** an old tract counts if half or more of its area is inside the neighborhood outline. "Fit" is the area the old tracts and the outline share, divided by the area of the two together (overlap over union), so it drops if the old tracts spill outside the outline or leave part of it uncovered. Years with fit under 0.8 are not shown in the spotlights.
- **1990 and 2000:** NHGIS crosswalks move each year's counts onto the neighborhood's 2010 tracts by population weight.
- **2010 and 2020 census:** counts standardized to 2010 tracts.
- **ACS:** 2008-2012 on 2010 tracts, and 2020-2024 on the neighborhood's own tracts.
- **Comparability:** census poverty and labor force questions moved from the long-form census (1970-2000) to the ACS, which is a sample with margins of error. Small neighborhoods carry wide ranges. Before 1980, "Black" means a single race; 2000 and later use Black alone.

### Final tract sets (`scripts/75_final_sets.py`, `analysis/spotlight/final_sets.csv`, `history_final.csv`, `tables.md`)

After deep research, each finalist uses a cleaned tract list instead of its screen cluster. Tracts are dropped where a prison, jail, shelter, college or single public housing complex would drive the numbers, or where a tract belongs to a different neighborhood, city, state or nation. A tract may be added where it is the other half of a split tract, so that the outline matches older tracts (Butte, Clarksville), or where the screen cluster had to be rebuilt (Watts, Pine Ridge and Nubian Square in Boston). Stability is scored with the screen's rule. `74_history.py --file final_sets.csv --out history_final.csv` rebuilds the then-and-now tables on these sets, and `76_spotlight_tables.py` formats them for `SPOTLIGHTS.md`. Each set's current income and health rank is the median tract's national percentile.

### Source grading (`scripts/77_source_quality.py`, `analysis/spotlight/source_quality.csv`)

Each finalist's timeline entry is graded by its best source link:
- **A:** government, court, law, academic, university archive, Mapping Inequality.
- **B:** state history encyclopedias, newspapers, public radio, named nonprofits.
- **Weak:** Wikipedia, blogs, wikis, or no link.

An entry that points to a source "above" takes that source's grade. Finalists were ranked partly on the share of entries graded A or B, because each line of the published history will link to its source.

### Key measures table (`scripts/78_key_measures.py`, `analysis/spotlight/key_measures.csv`)

Each spotlight post opens with 5 economic and 5 health measures for the neighborhood, next to the U.S. value.
- **Economic (ACS 2020-2024 five-year):** median household income, poverty rate, unemployment rate, households on SNAP, homes vacant. Counts are summed over the pick's tracts and the rate is computed from the sums. The neighborhood's median income is interpolated within the B19001 income bins, the Census Bureau's method for derived medians. The U.S. median is the Bureau's own national figure (B19013).
- **Health:** life expectancy (USALEEP 2010-2015, tracts weighted by 2010 population, used only where estimates cover at least 80% of the population; otherwise County Health Rankings 2021-2023 for the county, with the U.S. value from the same source. McDowell County also uses the county figure (65.5), by Eric's decision on Nov. 19, 2026: its tract estimate (76.7, 2010-2015) is far above County Health Rankings and IHME's 2014 county figures (men 67.0, women 73.8).), and four CDC PLACES measures: fair or poor health, diabetes, high blood pressure, and frequent mental distress. PLACES values are 2025 crude prevalence, weighted by adult population; Kentucky uses PLACES 2024. The U.S. value is the same weighted average over all PLACES 2025 tracts, which do not include Kentucky or Pennsylvania.
- **Shown as:** a PNG panel at the top of each post (`scripts/82_key_table.py`, `posts/<slug>/images/00-key-measures.png`), economy on the left and health on the right, each row with the neighborhood value, the U.S. value, and a pair of bars scaled to the larger of the two.

### Spotlight post charts (`scripts/80_fetch_spotlight_extras.py`, `scripts/81_spotlight_charts.py`)

- **Mapping Inequality (University of Richmond Digital Scholarship Lab), national HOLC polygons:** https://dsl.richmond.edu/panorama/redlining/static/mappinginequality.json, saved to `data/raw/holc/mappinginequality.json`. Used for the urban maps, filtered by city and state. Map years come from each city's Mapping Inequality record or the sourcing pass: Dayton 1937, Baltimore 1937, Flint 1937, El Paso 1936, Birmingham "1930s" (exact year not confirmed).
- **TIGER/Line 2024 roads (U.S. Census Bureau),** by county: https://www2.census.gov/geo/tiger/TIGER2024/ROADS/. Urban maps draw primary roads (MTFCC S1100, freeways). Rural maps add secondary roads (S1200). These are today's roads, labeled that way.
- **County population, 1900-2020:** 1900-1990 from the Census Bureau's county census counts file as mirrored by NBER (https://data.nber.org/census/population/cencounts/cencounts.csv); 2000 and 2010 from the decennial SF1 (P001001) and 2020 from the redistricting file (P1_001N), Census API. Used for the rural posts, which have no tracts before 1990. Oglala Lakota County was Shannon County (46113) until 2015, and uses that code before 2020.
- **One health chart per post, chosen for the story.** Overdose deaths where they are part of the story (Baltimore, Flint, McDowell). West Dayton: four tract health measures over time (below). Otherwise: county life expectancy against the state and the U.S. (Clarksdale, Pine Ridge, Clarksville, Helena and Elaine; County Health Rankings 2026 supplement, v147, 2021-2023), or one CDC PLACES 2025 measure for the neighborhood, county, state and U.S., each an adult-weighted average of its tracts (Birmingham: COPD; El Paso: diabetes).
- **Drug overdose deaths:** CDC NCHS "Drug Poisoning Mortality by County," model-based death rates, 2003-2021 (data.cdc.gov dataset rpvx-m2md). The main county of each pick is shown next to the median of all county rates each year ("the middle U.S. county"). These are county-wide.
- **Tract health over time (West Dayton; `scripts/84_health_trend.py`, `analysis/spotlight/health_trend_U047.csv`):** crude prevalence for adults from every CDC 500 Cities release (data.cdc.gov 9z78-nsfp, vurf-k5wr, rja3-32tc, 6vp6-wxuq; survey years 2013-2017) and PLACES release (4ai3-zynv, 373s-ayzu, nw2y-v4gm, em5e-5hvn, ai6z-tcin, cwsq-ngmh; survey years 2017-2023). The six tracts' values are averaged, weighted by total population. Their 2010 and 2020 lines are the same. Where two releases share a survey year, the later release is kept. U.S.: the 500 Cities U.S. row (BRFSS direct estimate) for 500 Cities releases; the population-weighted mean of all tracts, computed by the CDC API, for PLACES releases. No tract health estimates exist before the 2016 500 Cities release. CDC's PLACES FAQ says "The current modeling procedure does not support using the estimates to track changes at the local level over time" (the population used in the model is fixed at the census), so the post reads only the gap to the U.S. within each release, not the change.
- **North Birmingham work, jobs, home values, schools and food insecurity** (U034). Work: `scripts/99e_labor_spotlight.py U034` (same method as West Baltimore; comparison is Jefferson County; 1940-1970 overlay fits 0.48-0.70, so only 1980 on is used), chart `scripts/99k_labor_chart_northbirmingham.py` -> `images/02c-work.png`. Manufacturing share of employed residents: `scripts/99d_fetch_nhgis_industry.py`, `scripts/99h_industry_spotlight.py` (1960 NT50, 1970 NT117, 1980 NT65, 1990 NP77, 2000 NP049C, ACS C24050; 1980 on used). Jobs located in the tracts and held by residents: `scripts/99f_lodes_spotlight.py` (RAC and WAC, CNS05 manufacturing) and `scripts/99g_lodes_od_spotlight.py` (LODES 8 OD main, Alabama, JT00, S000 and SI01), chart `scripts/99l_jobs_chart_northbirmingham.py` -> `images/02d-jobs-here.png`. Home values: `scripts/99i_fetch_nhgis_value.py`, `scripts/99j_value_spotlight.py` (1980 STF1 NT38, 1990 STF1 NH23, 2000 SF3 NH074B, ACS B25075; medians interpolated from summed distributions; 1990-2000 crosswalk weights wt_ownhu; CPI-U annual averages to 2024 dollars). Food insecurity: `scripts/92_transport_westdayton.py U034` (CDC PLACES 2025 release FOODINSECU, 2023, tract population weights; U.S. = tracts in the 40 states with the measure); chart `scripts/99s_value_food_charts_northbirmingham.py` -> `images/06-food-insecurity.png`, with West Baltimore and West Dayton from the same script. Home value chart: same script -> `images/05-home-values.png`. People and low income chart: `scripts/99q_people_income_chart_northbirmingham.py` -> `images/02-people-income.png`. Schools chart: `scripts/99r_schools_chart_northbirmingham.py` -> `images/02b-schools.png`. Schools: `scripts/99p_schools_geocoded_northbirmingham.py` (NCES CCD directory via Urban Institute Education Data Portal, Birmingham City Schools every year 1986-87 to 2023-24, plus county charter schools from 2017; each street address placed in a 2020 tract with the Census geocoder because directory coordinates are unreliable; before 1998 a school takes the address its NCES ID carries in the first later year; old Carver High, Eagan and Shields closed before addresses were recorded and are placed from Bhamwiki addresses; regular schools only, alternative and virtual schools excluded; students are those attending, not those living in the tracts).
- **West Baltimore work, 1940 to 2020-2024** (`scripts/99a_fetch_nhgis_labor_age.py`, `scripts/99b_fetch_nhgis_labor_early.py`, `scripts/99_labor_westbaltimore.py`, `scripts/99c_labor_chart.py`, `analysis/spotlight/labor_westbaltimore.csv`, chart `images/02c-work.png`): labor force participation (in labor force / adults) and share with a job (employed civilians plus armed forces / adults), West Baltimore and Baltimore city. 1940 NT22 (BUX; 14+; 'with a job' excludes public emergency work, shown separately), 1950 NT23 (B0N) and NT25 (B0P) (14+), 1960 NT39 (B82) (14+), 1970-2000 NHGIS time series B84 (16+; nominal tracts), ACS B23025 for 2008-2012 and 2020-2024. Geography: 1940-1980 map overlay (half-area rule; fit 0.87 for 1940-1960, 0.92 for 1970-1980), 1990-2000 NHGIS crosswalks to the 2010 tracts, ACS 2012 on 2010 tracts and 2024 on 2020 tracts. Prime age (25-54): 2000 SF3 PCT35 (GYA labor force status, GYC civilian employment, by sex by age) and ACS B23001 (2008-2012, 2020-2024); 1990 tract tables have no 25-54 split (NP66 is 16-64), so prime age starts in 2000. Baltimore city sums every city tract.
- **West Baltimore population before 1970** (`scripts/97_fetch_nhgis_early.py`, `scripts/98_population_early.py`, `analysis/spotlight/population_early_U039.csv`): NHGIS tract population for 1910 (1910_tPop_Misc NT1), 1930 (1930_tPop_Misc NT1), 1940 (1940_tPH_Major NT1), 1950 (1950_tPH_Major NT1) and 1960 (1960_tPH NTSUP2 total persons), with NHGIS tract maps (us_tract_<year>_tl2008). Same map-overlay rule as 1970 and 1980: an old tract is in if half or more of its area falls inside the 2020 outline; fit = overlap area / union area. Fit: 1910 0.74, 1930 0.50 (the 1930 file covers only part of the city), 1940-1960 0.87. Only 1940, 1950 and 1960 are charted (fit 0.8 or more). City totals check: 1910 558,485, 1940 859,100, 1950 949,708 (match published city counts), 1960 941,601 (published 939,024).
- **Then-and-now charts** use `history_final.csv` and hide years with fit under 0.8, as the tables do. Chart 03 shows the share below 200% of the poverty line (`below200.csv`, 1990 to 2020-2024, with the U.S. share as a dashed line); for West Dayton and West Baltimore (config `pov_line`) the U.S. line is dropped and the chart instead shows the poverty rate (below 100% of the line, `history_final.csv` measure poverty_rate, 1970 to 2020-2024; West Dayton 1970 fit 0.85, 1980 fit 0.91, 1990 fit 0.86; West Baltimore 1970 and 1980 fit 0.92, 1990 fit 0.99) and the share of homes vacant (decennial census for 1990, 2000 and 2010; ACS for 2020-2024). Its 2010 income point is the ACS 2008-2012 estimate. The key measures table keeps the poverty rate.

### Race by HOLC grade, Dayton, 1940 (`scripts/86_fetch_nhgis_1940.py`, `scripts/87_holc_race_1940.py`, `analysis/spotlight/holc_race_dayton_1940.csv`)

NHGIS dataset 1940_tPH_Major (tracts in major cities): NT1 population, NT2 white and nonwhite population, NT27/NT28 occupied homes by tenure and race, NT36 median home value; 1940 tract boundaries us_tract_1940_tl2008. Montgomery County, Ohio has 54 tracts in 1940. Each tract is overlaid on Dayton's 1937 HOLC areas (Mapping Inequality) in an equal-area projection (EPSG 5070), and its counts are split by the share of its land in each graded area, assuming residents are spread evenly within a tract. Land outside any graded area is left out. The post says "Black" for nonwhite because 5,180 of the county's 5,192 nonwhite households were Black (NT28). Check: assigning each tract wholly to its largest grade.

### Dayton 1940 and today, same land (`scripts/89_holc_then_now.py`, `analysis/spotlight/holc_zones_then_now.csv`, `analysis/spotlight/west_dayton_then_now.csv`)

1940: NHGIS 1940_tPH_Major (NT2, NT22, NT27, NT36, NT39), 1940 tract lines. Today: ACS 2020-2024 5-year by tract (B25003 tenure, B25077 median home value, B25058 median contract rent, B23025 employment, B02001 Black alone, B01003 population), cb_2020 tract lines. Counts are split by each tract's share of land in each zone (EPSG 5070) and pooled; medians are the median of tract medians among tracts with the most land in the zone. Zones: (1) the land under West Dayton's six 2020 tracts against the rest of the 1940 tracted area; (2) Dayton's 1937 HOLC areas in three groups: west side D areas (D10, D11), other D areas, and A, B and C areas. Dollar medians are compared as a ratio to the comparison zone, so inflation drops out. Home values in the D groups rest on 4 to 5 tracts today with wide margins, so the post uses home value only for the West Dayton land. Check: assigning each tract wholly to the zone covering most of its land.

### Food access, West Dayton (`scripts/91_food_map.py`, `analysis/spotlight/food_westdayton.csv`)

Stores today: USDA FNS SNAP retailer locator live feed (ArcGIS FeatureServer `snap_retailer_location_data`), pulled 2026-11-23 for the box -84.30,39.70,-84.15,39.81 (`data/raw/snap/snap_live_westdayton.json`). Full grocery store = USDA Supermarket or Super Store, plus Homefull's Gettysburg Grocery (GG's, USDA type Grocery Store, a full-service store opened January 2025). Gem City Market is drawn on its own. Smaller grocery = other USDA Grocery Store. Convenience or dollar = USDA Convenience Store or a name containing "Dollar". Closed stores: USDA SNAP retailer historical file 2005-2025 (`data/raw/snap/`, copied from the SNAP_Locations project), Supermarket, Super Store or Large Grocery Store addresses within half a mile of the six tracts whose latest record has an end date and that are not in the live feed at the same address or under the same name and street number. Fast food: OpenStreetMap `amenity=fast_food` via the Overpass API, pulled 2026-11-23 (`data/raw/osm/fastfood_westdayton.json`); volunteer-mapped, may miss places. Low-income, low-access flags: USDA ERS Food Access Research Atlas 2019 (`data/raw/usda_fara/`), fields LowIncomeTracts, LAhalfand10, LA1and10, on 2010 tracts, which match the six 2020 tracts. Inside means within the six tracts' outline; distances in EPSG 5070.

### Transportation and food insecurity, West Dayton and West Baltimore (`scripts/92_transport_westdayton.py`, `scripts/93_transport_chart.py`, `analysis/spotlight/transport_westdayton.csv`, `transport_westbaltimore.csv`)

Households with no vehicle: ACS 2020-2024 5-year B25044, owner (003) plus renter (010) no-vehicle households over all occupied (001), summed across the six tracts; Montgomery County and U.S. the same way, Census API. Lack of reliable transportation (LACKTRPT) and food insecurity (FOODINSECU): CDC PLACES 2025 release (data.cdc.gov cwsq-ngmh), 2023 survey year, crude prevalence for adults, averaged across the six tracts weighted by tract population. Comparison: all PLACES tracts with these measures (60,419 tracts in 40 states), weighted by tract population, via a SoQL sum. These are BRFSS social-needs questions, asked only in some states, so the comparison is not the whole U.S. Chart 05a: West Dayton vs. U.S. (vehicles) and vs. the 40-state figure (the two CDC measures), labeled "nationwide." The scripts take an area argument (U047 West Dayton, default; U039 West Baltimore, nine tracts from final_sets.csv, Baltimore city as the county). West Baltimore's chart is at posts/spotlight-west-baltimore/images/05a-transport.png. West Baltimore food access: USDA Food Access Research Atlas 2019 flags for the eight tracts it covers (tract 24510280600 was created in 2020), and counts by USDA store type of stores inside the nine tracts on the live SNAP retailer feed (FNS ArcGIS FeatureServer snap_retailer_location_data), pulled November 2026; no store map.

### Jobs held by West Dayton and West Baltimore residents (`scripts/94_lodes_westdayton.py`, `analysis/spotlight/lodes_westdayton.csv`, `lodes_westbaltimore.csv`)

LEHD LODES 8 residence area characteristics (RAC), Ohio, all jobs (S000, JT00), years 2002, 2005, 2007, 2010, 2012, 2015, 2022, from https://lehd.ces.census.gov/data/lodes/LODES8/oh/rac/. C000 all jobs, CNS05 manufacturing (NAICS 31-33), summed over 2020 blocks in the six tracts (first 11 digits of h_geocode). LODES 8 is on 2020 blocks for all years, so the land is the same. Counts are jobs held by residents, not people, and say nothing about where the jobs were. Federal jobs are included only from 2010 on, which barely touches manufacturing. Population comparison (about 22% fewer people, 2000 to 2010) is from `history_final.csv` (20,459 to 16,017). West Baltimore (argument U039): Maryland files (LODES8/md/rac), the nine tracts from final_sets.csv, Baltimore city as the comparison. West Baltimore unemployment in the post text: `history_final.csv` measure unemployment_rate for U039, 1970 to 2020-2024, same fit rule (1970 and 1980 fit 0.92, 1990 fit 0.99); 2010 is ACS 2008-2012. Not charted; the work chart (02c) replaced the unemployment chart.

### Below 200% of the poverty line (`scripts/83_below200.py`, `analysis/spotlight/below200.csv`)

Share of people whose family income is under twice the federal poverty line, for each pick, its main county and state, and the U.S.
- **1990 and 2000:** NHGIS time series C20, "Persons by Ratio of Income to Poverty Level [9]," nominal tracts and nation. Below 200% is the sum of the categories under 2.00; the universe is all nine. Moved onto each pick's 2010 tracts with the NHGIS 1990 and 2000 crosswalks (population weights), the same way as the poverty rate.
- **2008-2012 and 2020-2024:** ACS table C17002 (ratio of income to poverty level), summed over the pick's 2010 or 2020 tracts. Below 200% is C17002_002 through _007; the universe is C17002_001.
- **Not available:** 1970 and 1980 at the tract level. NHGIS's tract series for those years (C19) only splits at 0.75 and 1.25.
- **Checks:** the under-100% share from the same C17002 pull matches the key measures poverty rate (B17001), and the under-100% share from C20 matches the 1990 and 2000 poverty rates in `history_final.csv`.

### El Segundo Barrio: homes, crowding, birthplace, diabetes and the 1955 river (scripts 98 for U028, 99e, 99h, 99t-99y)

- **Homes and people per home, 1960-2020.** NHGIS tract tables (`scripts/99t_fetch_nhgis_housing_nativity.py`): 1960 total housing units (CA5) and occupied units by persons in unit (CAS); NHGIS nominal time series A41 (housing units), A43 (occupancy), AU9 (group quarters) and AT5 (nativity) for 1970-2000; 2010 SF1 and 2020 DHC counts (H001/H1 units, H003/H3 occupied, P016/P15 people in households) from the Census API (`scripts/99u_elsegundo_recent.py`). People per occupied home = people in households / occupied homes; 1960 uses all people because the extract has no 1960 group quarters count. 1960 population is from `scripts/98_population_early.py U028` (fit 0.942). NHGIS draws the 1960 tract shapes to today's border, so the overlay cannot see land along the old river channel that went to Mexico in 1967; the 1960 counts may include homes there, and the post says so. Geography as in the other then-and-now numbers: map overlay for 1960-1980, NHGIS crosswalks to 2010 tracts for 1990-2000 (household weights for homes, population weights for people). The split of the drop in people in households into fewer homes and fewer people per home uses logs (ln ratio of homes over ln ratio of people).
- **Crowding and plumbing.** More than 1.00 person per room, share of occupied homes: 1960 B76, 1970 CV7, 1980 C8G, 1990 ESP, 2000 GA3, ACS B25014. Plumbing definitions change across censuses (1960 counts homes lacking or sharing hot water, a private toilet, bath or running water; later years count homes lacking complete plumbing), so only the direction of the trend is used. ACS 2020-2024 B25047: 423 homes lacking complete plumbing (margin of error about 143), 6.5% with a margin of about 2.2 points.
- **Birthplace and moving.** Foreign born: 1960 B8J (foreign stock table), AT5 1970-2000, ACS B05002. Same home five years earlier: 1960 B8U, 1970 C15, 1980 DG7, 1990 E3O, 2000 GJG. Recent arrivals: 1990 E3F, 2000 GJE, ACS B05005. Poverty by place of birth: ACS B17025 (2008-2012 and 2020-2024), summed across the tracts; margins of error: root sum of squares of the tract margins for numerator and denominator, then the Census Bureau proportion formula (ratio formula if the term under the root is negative). 2020-2024: about 7 points for U.S.-born, 11 for foreign-born; plumbing 2.2 points (about 4.3% to 8.6%). Shares are stored to three decimals and rounded only for display. ACS B07003 (same home a year earlier) and B25038 (year householder moved in) for 2020-2024.
- **Diabetes and age** (`scripts/99v_diabetes_age_elsegundo.py`). PLACES gives tract diabetes only as a crude rate, so we use indirect standardization: Texas BRFSS 2023 diabetes rates by age group (data.cdc.gov dttw-5yxu) applied to the neighborhood's adults by age (ACS 2020-2024 B01001). BRFSS suppresses Texas ages 18-24 in 2023; that group gets the 25-34 rate. The observed rate is the PLACES 2025 tract estimate weighted by PLACES adult population, as in chart 04. PLACES itself is a model that uses age, sex, race and ethnicity, so its estimate already reflects the age mix.
- **Manufacturing share of working residents and work, 1960-2020-2024**: `scripts/99h_industry_spotlight.py U028` and `scripts/99e_labor_spotlight.py U028`, same method as North Birmingham.
- **River map** (`scripts/99w_river_map_elsegundo.py`). USGS Historical Topographic Map Collection, El Paso, Tex. and Ysleta NW, Tex.-Chih., 1:24,000, both 1955 (public domain), joined at latitude 31 deg 45 min and warped to UTM zone 13N. Today's border is the Texas outline from the Census Bureau's 2020 cartographic state file (1:500,000, so it is generalized). The westernmost tip of the tracts lies off the El Paso sheet.
- **Food insecurity is not available for Texas** in PLACES (40 states only).
- **Locator map and distance to the border** (`scripts/99aa_locator_map_elsegundo.py`). The international border is the outer edge of Texas and New Mexico together in the Census Bureau's 2020 cartographic state file; roads are TIGER/Line 2024 interstates and U.S. highways for El Paso County. Farthest point of the six tracts from the border: 2,182 m (1.36 miles), measured in UTM zone 13N.
- **Health insurance** (`scripts/99z_insurance_elsegundo.py`). ACS 2020-2024 C27007 (Medicaid or other means-tested coverage by age), B27010 (uninsured and employer-only coverage by age), B27020 (uninsured by nativity and citizenship), summed across the six tracts, with El Paso County, Texas and the U.S. Margins of error combined as root sum of squares.

### North and East Flint: people, children, race, homes, residents' work, Medicaid and the locator map (scripts 99ab-99ae, 99e and 99h for U013)

- **People, race and homes, 1990-2020** (`scripts/99ab_flint_people_homes.py`). NHGIS time series standardized to 2010 tracts (CL8 total population, CM1 White alone and Black alone, CM9 occupied and vacant housing units), 1990, 2000, 2010 and 2020 census counts. Areas on 2010 tracts: here = 2010 tracts with half or more of their land inside the eight 2020 tracts (the same eight tracts); rest of Flint = other 2010 tracts with half or more of their land inside the city of Flint's 2020 boundary (Census Bureau cartographic place file); Genesee County = all tracts. Percent change by decade from those counts. The counts show when the population fell, not why; they include deaths as well as moves.
- **Children under 18.** 2000 SF1 P014 (single years under 18 summed), crosswalked to 2010 tracts with NHGIS population weights; 2010 and 2020 redistricting files (total minus 18 and over). The 2020 counts are apportioned to 2010 tracts by land share; for the eight tracts this matches the direct 2020 count (3,289).
- **Residents' work.** `scripts/99e_labor_spotlight.py U013` and `scripts/99h_industry_spotlight.py U013`. Only 1990 and later are used: the 1940-1980 overlays fit today's outline at 0.72 to 0.80, below the 0.8 rule. Working residents 16 and over, the employment rate for ages 25 to 54 (ACS B23001), and the manufacturing share of working residents (1990 NP77).
- **Health insurance** (`scripts/99ac_insurance_northflint.py`). ACS 2020-2024 C27007 (Medicaid or other means-tested coverage by age) and B27010 (no coverage by age; employer coverage alone), summed across the eight tracts, with margins of error by root sum of squares and the Census proportion formula. Compared with Genesee County, Michigan and the U.S.
- **Locator map** (`scripts/99ad_locator_map_northflint.py`). 2020 tracts, the city of Flint boundary, TIGER/Line 2024 roads (interstates and U.S. highways) and 2023 area water (Flint River). City Hall (1101 S. Saginaw St.) and the Buick City site (1051 E. Hamilton Ave., an address RACER Trust lists) placed with the Census Bureau geocoder.
- **Wards and lead** (`scripts/99af_flint_wards_demolitions.py`). Flint's 2012 ward boundaries ("City of Flint - Old Wards," posted on ArcGIS Online, item 47808bf632e043d995516693c1697064; publisher not confirmed; in use in 2015) overlaid on the eight tracts by land area. Ward lead figures are Table 2 of Hanna-Attisha et al., AJPH 2016 (share of water samples over 15 ppb; share of tested children under 5 with elevated blood lead in 2013 and 2015). Land share is not population share. The point where Wards 3, 4 and 5 meet is tested for being inside the tracts.
- **Demolition permits** (same script). "Building Permits 2015-2019" layer posted on ArcGIS Online for Genesee County (item f61da1745517400c93af76217795f35d; issuer not confirmed), demolition categories, City of Flint addresses, placed by the permit's map coordinates and counted inside the eight tracts. Permits, not confirmed completions; 534 single-family permits cover 519 distinct parcels, and the post uses parcels. No address-level records were found for 2010-2014.
- **Life expectancy by tract.** USALEEP 2010-2015 (2010 tract IDs), seven of the eight tracts; 001800 has no estimate.
- **GM's share of county jobs** (`scripts/99ai_gm_share_flint.py`). 33,000 GM workers in Genesee County in 1997 (Highsmith 2009 dissertation, p. 9) over 175,246 jobs located in the county, the BLS QCEW 1997 SIC-based annual average, total covered employment, all ownerships (own_code 0, agglvl 26; data/raw/qcew/sic_1997_annual_by_area.zip). The comparison with Dawson County, Nebraska (3,212 Tyson positions, about 27% of jobs located in the county in March 2025) is from the published Lexington post and uses the same kind of QCEW count; Flint uses an annual average, Lexington one month.
- **Low-income chart** (`scripts/99al_lowincome_chart_northflint.py`). At Eric's request the Flint version of chart 03 drops the vacancy line: share below 200% of the poverty line, North and East Flint and the U.S., from below200.csv (same data as the series chart). Vacancy is covered in the homes chart (02b).
- **Expansion comparison** (`scripts/99aj_insurance_five_cities.py`). ACS 2020-2024 C27007 (Medicaid or other means-tested coverage, ages 19-64: cells 007+017 over 006+016) and B27010 (no coverage, 19-64: 033+050 over 018+034), summed across each spotlight's tracts (West Dayton U047, West Baltimore U039, North and East Flint U013, North Birmingham U034, El Segundo Barrio U028) and for their states; margins of error by root sum of squares and the Census proportion formula. Expansion status from KFF's Status of State Medicaid Expansion Decisions (Ohio, Maryland and Michigan expanded; Alabama and Texas have not). Chart 07b.
- **Michigan Medicaid operations** (`scripts/99ak_mi_medicaid_admin.py`). CMS Medicaid and CHIP renewal data, October 2026 release (download.medicaid.gov/data/renewal-dataset-october-2026-release.csv): Michigan renewals due June 2023 through May 2024, Updated rows where present, disenrolled total, procedural and ineligible. CMS Performance Indicator data, October 2026 release (pi-dataset-october-2026-release.csv): share of Medicaid and CHIP determinations processed in more than 45 days among all determinations by processing time, by month, January 2023 through July 2026, Michigan and Ohio; the post reports each state's monthly median. Staffing, budget, office and policy facts come from cited documents (MDHHS testimony of April 28, 2026; House Fiscal Agency FY27 enacted summary; Auditor General 2022; MDHHS pages and releases; CMS and Michigan Attorney General releases).
- **Food** (`scripts/99ah_food_northflint.py`). CDC PLACES 2025 tract file (2023 BRFSS-based model estimates for adults): FOODINSECU (food insecurity in the past 12 months), FOODSTAMP (received food stamps in the past 12 months), LACKTRPT (lack of reliable transportation in the past 12 months), weighted by each tract's adult population (totalpop18plus); Genesee County, Michigan and the U.S. are all tracts in each. The tract range and the U.S. percentile of the middle tract are reported. USDA Food Access Research Atlas, 2019 (2010 tract codes, which match the eight tracts): LILATracts_halfAnd10 and LILATracts_1And10 (low income and low access, urban half mile and 1 mile), and lahunvhalfshare (housing units with no vehicle and more than half a mile from a supermarket). USDA SNAP retailer historical file, 2005-2025: Supermarket, Super Store and Large Grocery Store records with a Flint address within 1 mile of the eight tracts (analysis/spotlight/grocers_northflint.csv). A record's end date can lag a closing or mark an owner change, so closings in the post come from news reports (Marketplace, 2015, for the Davison Road Kroger), and the SNAP file is used only to show that other grocers later held the Davison Road address. These measures replace the county overdose chart in this post.

### Clarksdale: land and jobs, farms and sharecroppers, people by race, jobs by industry, health care jobs and the locator map (scripts 99ba-99be for M016)

- **Farm income and farm jobs, 1969-2022** (`scripts/99bb_land_jobs_race_clarksdale.py`, `analysis/spotlight/land_jobs_clarksdale.csv`). U.S. Bureau of Economic Analysis county tables as served at apps.bea.gov/regional/zip (files released Nov. 16, 2023; data through 2022; copies in `data/raw/bea/`). CAINC45 (farm income and expenses) line 60, cash receipts from crops, and line 210, hired farm labor expenses. CAEMP25S line 70 (1969-2000) and CAEMP25N line 70 (2001-2022), farm employment: wage and salary jobs plus farm proprietors. Proprietors are farm operators, owners and tenants alike, so charts say "farm operators," not "farm owners." Coahoma County, FIPS 28027. Crop receipts cover all crops, not only cotton.
- **Inflation.** Dollars are converted to 2022 dollars with the annual average of the Consumer Price Index for All Urban Consumers, not seasonally adjusted (BLS series CUUR0000SA0, as FRED series CPIAUCNS; `data/raw/bea/cpi.csv`).
- **1949 crops sold.** Value of all crops sold, 1949, from the 1950 Census of Agriculture (NHGIS 1950_cPHA, table NT50), converted with the same CPI. This is a Census of Agriculture value, not a BEA cash receipt, so it is shown in text only, not on the 1969-2022 chart.
- **Farms, tenure and sharecroppers, 1900-1950** (`scripts/99ba_fetch_nhgis_clarksdale.py`, `analysis/spotlight/farms_tenure_clarksdale.csv`). NHGIS county agriculture tables: 1900_cPHAM NT50 and NT51 (farms by race and tenure of farmer), 1910_cPHA NT48 and NT52, 1920_cPHAM NT44, NT55 and NT60 (tenant type), 1930_cAg NT002 (farms by race and tenure of operator, including croppers) and NT045 (cotton acres), 1935_cAg NT002, NT004, NT018 and NT033 (cotton acres), 1940_cPHAE NT86, NT87 and NT92, 1950_cPHA NT73, NT76, NT77 and NT78A/B. Cotton acres are for crop years 1929 and 1934 (the 1930 and 1935 censuses report the prior year's crop); the CSV has a `cotton_crop_year` column. `nonwhite_operated` is farms whose operator the census counted as "Colored" (1900, 1930, 1935) or "Non-white" (1940, 1950); it is not Black alone, so the post does not call it Black. `nonwhite_full_owner` counts full owners only; part owners (30 in 1900, 13 in 1930, 17 in 1935) are excluded. The census counted each sharecropper's plot as a farm. Croppers are counted separately in 1920, 1930, 1935 and 1950; 1900 and 1910 have no cropper category, and 1940 combines share tenants and croppers, so those years have no cropper count. The 1954 and 1959 county farm tables are not in NHGIS; the ICPSR county file (study 35206) needs a login, and the scanned Census of Agriculture volumes at the old Cornell archive address now redirect to a NASS page without the 1959 files. Those years are left out.
- **Population by race, 1900-2020** (`analysis/spotlight/race_county_clarksdale.csv`). NHGIS county tables 1900-1960 (1900_cPHAM NT1 and NT7; 1910_cPHA NT11; 1920_cPHAM NT5; 1930_cPAE NT5; 1940_cPHAE NT6; 1950_cPHA NT6; 1960_cPop NT13) and NHGIS time series B18 (persons by race) and A00 (total) for 1970-2020. The census word in 1900-1960 is "Negro"; we write Black. 1900 white = total minus all nonwhite. NHGIS labels the 1900 NT7 columns "Other Colored," but their values (23,212) only make sense as all nonwhite people; read literally, the white count would be negative. We read them as all nonwhite. From 2000 on, when people could first list more than one race, B18 counts people who listed one race; people who listed two or more races are in neither line. Before 2000 everyone listed one race. Chart 01c marks 1944 (first cotton crop grown and picked by machine, Hopson Planting Company) and 1949 (International Harvester begins selling pickers), both from [Holley, EH.Net Encyclopedia](https://eh.net/encyclopedia/mechanical-cotton-picker/), as cited in the post.
- **Jobs by industry, 1969-2022** (`analysis/spotlight/industry_jobs_clarksdale.csv`). BEA CAEMP25S (1969-2000, SIC industries) and CAEMP25N (2001-2022, NAICS industries), jobs located in the county (by place of work, not where workers live). The two industry systems are not spliced: lines on the chart break at 2001. Farm, government and total jobs are defined the same way in both. SIC retail includes restaurants; SIC services include health care, so health care and accommodation and food services start in 2001. BEA suppresses some cells as (D); those years are blank.
- **Health care jobs by owner, 2014-2024** (`analysis/spotlight/health_jobs_clarksdale.csv`). BLS Quarterly Census of Employment and Wages, annual county files (data.bls.gov/cew/data/api/<year>/a/area/28027.csv; `data/raw/qcew/coahoma/`), NAICS 62 and its subsectors, by owner (private, local, state, federal). BEA's health care line covers private employers only; publicly owned hospitals count under government. On Feb. 1, 2021, Community Health Systems sold Northwest Mississippi Medical Center (181 licensed beds) in Clarksdale to affiliates of Delta Health System ([Community Health Systems, 2020 annual report (Form 10-K)](https://www.chs.net/_assets/docs/CYH_2020Report_10K.pdf); CHS had acquired it June 1, 2019), and from 2021 QCEW counts hospital jobs under local government. Total health care jobs = all owners summed; QCEW suppressed small local-government cells before 2021 (reported as 0), so totals start in 2021. All-owner health care jobs were 1,618 (2021), 1,567 (2022), 1,494 (2023) and 1,216 (2024); local-government hospital jobs fell from 493 to 246 in 2024. We found no source for the 2024 drop, so the post makes no claim about 2024. Chart 06 notes that the 2021-2022 rise in government jobs is mostly this ownership change.
- **Locator map** (`scripts/99bd_locator_map_clarksdale.py`). 2020 tracts; Clarksdale city boundary (cartographic place file, 2020); county outline = union of Coahoma County tracts; TIGER/Line 2024 roads (U.S. 61 and U.S. 49), 2024 rail lines (national file) and 2023 area water (Mississippi River). The Hopson plantation is not marked because we did not find a source that gives its exact location.
- **Tie-out** (`scripts/99be_clarksdale_tieout.py`, `analysis/spotlight/tieout_clarksdale.csv`). Recomputes each number proposed for the post from the raw files with separate parsing.

### Clarksville: child poverty, who stayed, public housing today, the nursing home check, insurance and the drive to an ER (scripts 99ca-99cd for M014)

- **Raw data** (`scripts/99ca_fetch_clarksville.py`, `data/raw/clarksville/`). Census API: SAIPE school district file (Clarksville ISD, LEA 4814190; SAEPOVRAT5_17RV_PT and SAEPOV5_17RV_PT, related children 5-17 in families in poverty), SAIPE county (Red River, 48387) and U.S. files (SAEPOVRTALL_PT, SAEPOVRT5_17R_PT), 1995-2024; city of Clarksville (place 48-15160) race counts from 2000 SF1 P003, 2010 SF1 P003 and 2020 PL P1 (one race alone); 2010 SF1 P42 group quarters (P042005, nursing facilities) by tract; ACS 2020-2024 B17001 (poverty, with margins), B22003 (SNAP), B27010 (no insurance, 19-34 and 35-64) and C27007 (Medicaid, 19-64) for the two tracts, county, Texas and U.S. NHGIS 1980 STF1 (NT1A, NT7) and 1990 STF1 (NP1, NP6) place tables (extract 24). USALEEP Texas life tables (TX_B.CSV). HUD Public Housing Developments (HUD eGIS ArcGIS service, `CURCNTY='387'`). Census geocoder for the Red River County Courthouse (400 N Walnut St) and Paris Regional Health (865 Deshong Dr, Paris). Driving route from the OSRM public demo server (router.project-osrm.org, OpenStreetMap roads), saved as returned. TIGER/Line 2024 Red River County roads and the 2020 Texas place file.
- **Child poverty** (`analysis/spotlight/child_poverty_clarksville.csv`). SAIPE has no school district estimates for 1996 or 1998. The district covers more land than the two tracts. SAIPE is a model that combines ACS, federal tax and SNAP records; it is used here because the tract ACS poverty rate (14.8%, margin about 7 points, derived-proportion formula) rests on a small sample.
- **Who stayed** (`analysis/spotlight/race_city_clarksville.csv`). City of Clarksville, not the tracts. 1980 and 1990 white and Black are the census race categories; 2000-2020 are white alone and Black alone (one race).
- **Public housing today** (`analysis/spotlight/housing_clarksville.csv`). HUD reports one development for the Housing Authority of the City of Clarksville, College Heights, 96 units. HUD's PCT_BLACK and PCT_AGE62PLUS describe households by the head of household; HH_INCOME is average household income. The 1988 shares by complex in the post are from the Tarlton Law Library case summary.
- **Nursing home check** (`analysis/spotlight/life_nursing_clarksville.csv`). USALEEP 2010-2015 abridged life tables for the county's four 2010 tracts. Chance of dying before 65 = 1 - l(65)/l(0). The counterfactual keeps tract 9505's T(0) - T(65) and replaces its remaining years after 65 with l(65) times the mean e(65) of the other three tracts. In 2010 all 161 nursing facility residents in the county lived in tract 9505 (the two 2020 tracts).
- **Insurance** (`analysis/spotlight/insurance_clarksville.csv`). Uninsured 19-64 = (B27010_033 + B27010_050) / (B27010_018 + B27010_034); Medicaid 19-64 from C27007 (007 + 017 over 006 + 016). Tract values summed.
- **The drive** (`analysis/spotlight/er_drive_clarksville.csv`). OSRM distance and duration, no traffic. Paris Regional Health's emergency room is listed on its own site. CMS's hospital file (data.cms.gov) refused automated downloads on Dec. 6, 2026, so the claim is "the nearest open emergency room we could confirm," not a full search of every hospital.
- **Charts** (`scripts/99cc_charts_clarksville.py`): 00b-locator.png, 05-who-stayed.png, 06-child-poverty.png. Tie-out: `scripts/99cd_clarksville_tieout.py`, `analysis/spotlight/tieout_clarksville.csv`.

### McDowell County: coal and mining jobs, the steel and coke driver, jobs outside mining, income sources, vacancy, care, pills and the locator map (scripts 99da-99dh for R007)

- **Coal mined, 1883-2008** (`scripts/99da_coal_income_mcdowell.py`, `analysis/spotlight/coal_jobs_mcdowell.csv`). West Virginia Office of Miners' Health, Safety and Training, "Coal Production in WV 1883-2021.xlsx" (`data/raw/wv_coal/`), sheet "1883-2008", mine-level rows with County "McDowell" (matched without regard to case), summed by year. The "2009-2021" sheet is not joined: statewide it jumps from 96.6 million tons (2008) to 144.0 million (2009), so the two sheets are not on the same basis. The 1883-2008 sheet also runs below federal statewide totals in later years (106.5 million tons statewide in 2000 in the sheet), so county tons are a floor. MSHA quarterly production for McDowell (5.2 million tons in 2000) starts only in 2000 and is not used.
- **Mining jobs, 1969-2022.** BEA CAEMP25S line 200 (Mining, SIC, 1969-2000) and CAEMP25N line 200 (Mining, quarrying, and oil and gas extraction, NAICS, 2001-2022), county 54047: wage and salary jobs plus proprietors (the self-employed), located in the county. (D) cells are blank. The two industry systems are not spliced.
- **Income sources, 1969-2025.** BEA CAINC4 (`data/raw/bea/CAINC4.zip`, data through 2025): line 50 wages and salaries (by place of work) and line 47 personal current transfer receipts, each over line 10 personal income, for McDowell County, West Virginia and the U.S. (`analysis/spotlight/income_sources_mcdowell.csv`).
- **Vacancy, census count vs survey** (`scripts/99db_vacancy_care_mcdowell.py`, `analysis/spotlight/vacancy_mcdowell.csv`). 2020 redistricting file table H1 (H1_003N over H1_001N) for the five tracts: 19.6% (1,093 of 5,574). 1990-2010 census counts and the ACS 2008-2012 figure from `history_final.csv`. ACS 2020-2024 B25002: 32.8% (1,875 of 5,724); B25004 "other vacant" is 77.7% of vacant homes. The key measures table uses the ACS figure (`scripts/78_key_measures.py`, B25002, same method in all 10 posts); the post text gives the census count.
- **Care and income support** (`analysis/spotlight/care_mcdowell.csv`). ACS 2020-2024, five tracts summed, McDowell County, West Virginia and the U.S.: C27007 Medicaid or other means-tested coverage, all ages (cells 004, 007, 010, 014, 017, 020 over 001) and ages 19-64 ((007+017)/(006+016)); B27010 no health insurance, ages 19-64 ((033+050)/(018+034)); B19055 households with Social Security income; B19056 households with Supplemental Security Income. Margins of error by root sum of squares and the Census proportion formula. Medicaid expansion status from KFF.
- **Charts** (`scripts/99dd_charts_mcdowell.py`): 02-coal-jobs.png, 03-income.png, 04-medicaid.png. The coal panel says the state series we use ends in 2008; withheld BEA mining years show as gaps, not joined lines.
- **Locator map** (`scripts/99dc_locator_map_mcdowell.py`). 2020 tracts; 2020 West Virginia places (label points); TIGER/Line 2024 roads for McDowell County where RTTYP is U or S; TIGER/Line 2024 linear water (Tug Fork, Dry Fork, Elkhorn Creek). County outline = union of the county's 2020 tracts. The dashed outline is tract 54047954503 (Welch, Kimball, the federal prison), left out of the story.
- **2027 work rules (policy sources, read Dec. 6, 2026).** West Virginia start date, ages, hours and renewal timing: West Virginia Bureau for Medical Services, "New Medicaid Rules Are Coming" (bms.wv.gov, undated, 2026). Six-month eligibility checks and exemptions: Mountain State Spotlight, Aug. 27, 2025. About 160,000 expansion adults and about 40,000 (25%) at risk: West Virginia Center on Budget & Policy, Nov. 10, 2026, citing estimates shared by the West Virginia Department of Human Services. KFF's estimate of nearly 55,000 West Virginians losing Medicaid over the next decade: as reported by Mountain State Spotlight, Aug. 27, 2025. Arkansas 2018 (18,164 lost coverage): KFF, 2019. The tract comparison (53% vs. 24%) is the care table above. No county-level expansion enrollment was found, so the post does not estimate local losses.
- **Population and housing units, 2000-2010.** Census API, decennial SF1, McDowell County: P001001 (people) and H001001 (housing units), 2000 and 2010. People fell 19% and housing units 17%.
- **Decade population drops.** NBER copy of the Census Bureau county counts (`data/raw/county_pop/cencounts.csv`), pop1960, pop1970, pop1980, pop1990: the 1960s drop is 29.0% and the 1980s drop 29.4%, so the post calls them about the same.
- **Steel and coke, U.S., 1950-2020** (`scripts/99dg_steel_coke_mcdowell.py`, `analysis/spotlight/steel_coke_us.csv`, chart 02b-coke-coal.png). EIA Monthly Energy Review table 6.2, coal consumption by sector (`data/raw/eia/MER_T06.02.csv`, downloaded Dec. 6, 2026 from eia.gov/totalenergy/data/browser/csv.php?tbl=T06.02), annual rows (YYYY13), thousand short tons: CLKCPUS coal consumed at coke plants, CLEIPUS electric power sector. USGS Iron and Steel Statistics, Data Series 140 (`data/raw/usgs/ds140-iron-steel-2021.xlsx`, last modified June 29, 2023), sheet Steel: imports over apparent consumption (metric tons); sheet Pig Iron: primary production. Imports share uses USGS; the Cleveland Fed (AISI data) gives 21.8% for 1982 against USGS's 20.1%. National figures only.
- **Why the steel industry needed less of this coal (sources, read on the page Dec. 6, 2026).** EIA, Today in Energy, March 25, 2026, "U.S. coke production and consumption have declined more than 75% since 1980" (strong dollar made imports more competitive in the 1980s; then the shift to electric arc furnace minimills, about 15% of U.S. steel in 1981 and about 70% in 2025). Federal Reserve Bank of Cleveland, Economic Commentary, April 15, 1985, Amy Kerka, "Imports and Domestic Steel" (one-third of steelworkers on layoff in 1983; the electric furnace as "an alternative to expensive coke ovens and blast furnaces"). Charleston Gazette, Feb. 9, 2013, Paul J. Nyden, review of Ronald Garay, U.S. Steel and Gary, West Virginia (2011), Wayback copy: best metallurgical coal in the Gary area mined out by 1980; U.S. Steel employment 171,654 (1979) to 53,000 (1989); Gary's mines produced a quarter of the coal U.S. Steel used, 1942-45. e-WV, "Gary" (parent company decided the operation was no longer profitable; Morgan's company began building in 1901; U.S. Coal & Coke an affiliate of U.S. Steel), "U.S. Coal & Coke Company" (chartered January 1902), "Pocahontas No. 3 Coal Seam" (low-volatile, low-sulfur smokeless coal, perfect for coke for steelmaking, Navy fuel). West Virginia Coal Heritage, "King Coal" (about half of the state's coke production in McDowell in the early 1900s). The post reports each reason as its source states it and does not rank them.
- **Jobs outside mining, 1969-2022** (`scripts/99dh_jobs_industry_mcdowell.py`, `analysis/spotlight/industry_jobs_mcdowell.csv`, `jobs_mining_other_mcdowell.csv`, chart 02c-jobs-other.png). BEA CAEMP25S and CAEMP25N, West Virginia files, county 54047: line 10 total employment minus line 200 mining. Blank when mining is withheld (D): 2003, 2005, 2007-2010, 2012, 2013, 2021. SIC and NAICS not spliced; the chart breaks at 2001.
- **Pills, 2006-2012.** The Washington Post's release of DEA ARCOS data (github.com/wpinvestigative/arcos-api, folder data): county_annual14.csv (DOSAGE_UNIT by county and year, 2006-2014 release, filtered to 2006-2012) and pop_counties_20062014.csv (ACS B01003 population). Rate = pills summed over 2006-2012 divided by population summed over the same years. McDowell: 15.2 million pills, about 96 per resident per year, 66th highest of the 3,034 counties with both files. Raw copies in `data/raw/arcos/`.
- **Tract choice.** Besides the prison tract (54047954503), two western tracts are out: 54047954000 did not qualify (not in the bottom 20% on both income and the health index), and 54047953900 qualified but the screen grouped it into a Mingo County neighborhood with Kentucky and Virginia tracts (`analysis/spotlight/candidates.csv`, R003).
- **Empty homes over time** (`scripts/99di_vacancy_mcdowell.py`, `analysis/spotlight/vacancy_time_mcdowell.csv`, `vacancy_status_2020_mcdowell.csv`, chart `05-vacancy.png`; NHGIS extract 26 in `data/raw/nhgis/extract_vacancy_mcdowell/`). Census counts, vacant housing units divided by all housing units. McDowell County and the U.S., 1970-2020: NHGIS time series A43 (housing units by occupancy), nominal geography; McDowell's county boundary has not changed. Five tracts, 1990-2020: NHGIS time series CM9, standardized to 2010 tracts, summed over the 2010 tracts with half or more of their land inside the five 2020 tracts (same set as `scripts/74_history.py`); these match the tract history (15.7%, 17.8%, 18.1%, 19.6%). McDowell County 1940: 1940_cPHAE tables NT43 (dwelling units, 20,291) and NT44 (occupied dwelling units, 20,022); the 1940 census counted dwelling units, the forerunner of housing units. NHGIS has no county housing tables for 1950 or 1960, so the county series has a gap. Vacancy status, 2020: NHGIS CN0 (standardized to 2010 tracts) for the five tracts; "other vacant" (CN0AF) is not for rent, for sale, rented or sold awaiting occupancy, seasonal, or for migrant workers. Survey points (ACS B25002, 2008-2012 and 2020-2024) are drawn as separate markers, not joined to the census lines.
- **Tie-out** (`scripts/99de_mcdowell_tieout.py`, `analysis/spotlight/tieout_mcdowell.csv`). Recomputes each new number in `posts/spotlight-mcdowell-county/POST_v2.md` with separate parsing (openpyxl, the csv module, fresh Census API calls) and checks that the text matches. Second pass (Dec. 6): adds the steel and coke series, jobs outside mining, decade drops, 2000-2010 housing units and the ARCOS pill rank; numbers proposed in `analysis/spotlight/story_first/mcdowell_edits.md` are checked against that file until applied. 80 of 80 pass.

- **Residents 65 and older** (`scripts/99dm_age65_mcdowell.py`, `analysis/spotlight/age65_mcdowell.csv`). ACS 2020-2024 B01001, cells 020-025 and 044-049 over 001, for the five tracts summed, McDowell County, West Virginia and the U.S.: five tracts 25.0%, county 21.9%, U.S. 17.2%.
- **Grocery stores that accept SNAP** (`scripts/99dl_snap_mcdowell.py`, `analysis/spotlight/snap_mcdowell.csv`, `snap_mcdowell_summary.csv`). USDA FNS Historical SNAP Retailer Locator Data 2005-2025 (records through Dec. 31, 2025) plus the FNS live retailer locator layer for McDowell County (last edited Dec. 2, 2026). Full grocery = FNS store types Supermarket, Super Store, Large Grocery Store; Medium Grocery counted separately. Stores assigned to 2020 tracts by their FNS points. Today: three supermarkets/super stores (two in Welch, tract 954503, outside the story tracts; Grants in War, inside), plus grocery stores in Bradshaw (SUNAMCO II, size class not shown in the live layer) and near Iaeger (Salyers, Medium; its FNS point falls just inside Wyoming County). Nearest supermarket distances are straight-line miles from town centers (Census places) to stores authorized at the end of 2025 in WV, VA and KY. Authorization is not proof a store is open.
- **Mines: Gary No. 2 and underground share** (`scripts/99dj_msha_mcdowell.py`, `analysis/spotlight/msha_mcdowell.csv`). MSHA Open Government Data (Mines, MinesProdYearly, ControllerOperatorHistory; files dated Dec. 4, 2026): Gary No. 2 is MSHA ID 4601419, "Abandoned and Sealed" April 5, 1999; operators after U.S. Steel: Gary Enterprises (1987), Harman Branch (1993), Rock Consultants (1994), Falcon Energy (1995). The nearest producing operation in 2025 is the Alpheus refuse facility (4608438), 11 average employees. Underground share of McDowell coal, 1983: EIA mine-level file coalpublic1983.xls (from MSHA Form 7000-2), 92.6% of tons. MSHA employee counts are operators' average employees, contractors excluded.
- **Jobs by industry, 1940-1970** (`scripts/99dk_mcdowell_1950_jobs.py`, `analysis/spotlight/mcdowell_1950_jobs.csv`). Employed residents: NHGIS 1940_cPHAE NT27, 1950_cPHA NT30, 1970_Cnt4Pa NT115; 1960 from the printed table. Industry: printed census volumes (NHGIS has no county industry tables for these years): 1940 Vol. II Part 7 Table 23; 1950 Vol. II Part 48 Table 43; 1960 Vol. I Part 50 Table 85; 1970 NHGIS NT117 (share uses that table's own total, 10,476). 1950: 27,595 employed, mining 18,016 (65.3%), trade 11.2%, professional 5.6%. Households 1950: NHGIS NT21/NT22, 97,044 people in 22,302 households (4.35). Workers counted where they live.

### Pine Ridge: who farms the land, jobs, poverty, who pays for care, the locator map and the land base maps (scripts 99fa-99fe for R046)

- **Farms on the reservation, 2022** (`scripts/99fa_land_people_pineridge.py`, `analysis/spotlight/land_pineridge.csv`). USDA NASS, 2022 Census of Agriculture, American Indian Reservations, Table 1 (https://www.nass.usda.gov/sites/default/files/publications/agcensus/2022/Online_Resources/American_Indian_Reservations/AMINDIAN.csv, latin-1 text; copy in `data/raw/pineridge/amindian2022.csv`), rows for Pine Ridge. "Native" = farms with at least one American Indian or Alaska Native producer (the post says Native-run); "Non_Native" = all other farms. Farms, land in farm acres, reservation acres on farm, market value of products sold, of crops and of livestock, hired farm labor, total cropland. Sales and land in farms cover each farm's whole operation on and off the reservation; reservation acres are the part on the reservation. Sales per acre = sales over all land in farms; crop and livestock sales per acre, the cropland share (total cropland over land in farms) and beef cows per 1,000 acres (beef cows, number) use the same base, for Native and Non_Native separately. The census does not report who holds BIA leases on trust land or lease income. Reasons for the per-acre gap (fractionated trust land, collateral limits, BIA grazing leases) are sourced, not computed: Interior 2014, GAO-19-464, High Country News 2009, quotes in `analysis/spotlight/sourced/pineridge_verify.md`.
- **Jobs by industry, 2020-2024** (computed in `scripts/99fe_pineridge_tieout.py` from the Census API). ACS 5-year C24050, employed civilians 16 and older, summed across the five tracts and for the U.S.: farming and related work = _002 (agriculture, forestry, fishing and hunting, and mining) over _001; schools, health care and social services = _011 over _001.
- **Poverty and twice the poverty line, 1990 to 2020-2024** (`scripts/99fi_poverty_pineridge.py`, chart 08-poverty.png). Below the poverty line from `analysis/spotlight/history_final.csv` (74_history.py; NHGIS 1990 and 2000 crosswalked to 2010 tracts, ACS 2008-2012 on 2010 tracts, ACS 2020-2024 on 2020 tracts); below twice the poverty line for the tracts and the U.S. from `analysis/spotlight/below200.csv` (83_below200.py; NHGIS C20 for 1990 and 2000, ACS C17002 after).
- **Population by race, 1920-2020** (`scripts/99ff_race_pineridge.py`, `analysis/spotlight/race_pineridge.csv`; numbers in the text, no chart). NHGIS county tables for Shannon County (46113; Oglala Lakota County, 46102, from 2015): 1920 ds43 A7L001, A8L001-006; 1930 ds54 BDP001, BEP001-006; 1940 ds78 BV7001, BYA001-004; 1950 ds84 B3P001-008 (total = sum of the table); 1960 ds91 B5O001, B5S001-014; 1970-2020 time series A00AA (total), B18AA (white alone), B18AC (American Indian and Alaska Native alone). Before 1960 the tables do not split out American Indians, so American Indian = total minus white minus Negro (1920, 1930) or the table's "other" (1940, 1950); in 1960 the county had 5,042 Indian residents and none of other races besides white and Negro. Everyone else = total minus American Indian, which from 2000 includes people of more than one race. 1910 is left out (the table shows 0 for Shannon County, then unorganized).
- **Alcohol** (`scripts/99fg_health_pineridge.py`, chart 07-liver.png). Liver disease deaths and heavy drinking from the [IHME US County Profile for Oglala Lakota County (2015)](https://www.healthdata.org/sites/default/files/files/county_profiles/US/2015/County_Report_Oglala_Lakota_County_South_Dakota.pdf), read from the PDF text into `analysis/spotlight/health_ihme_pineridge.csv`: cirrhosis and other chronic liver disease deaths per 100,000, age-standardized, 2014, with national rank of 3,142 and % change since 1980; heavy drinking prevalence, 2012. Alcohol-impaired driving deaths (v134, 2019-2023) from the County Health Rankings 2026 release (`data/raw/chr/analytic_supplement_20260325.csv`), for 46102, South Dakota and the U.S., into `analysis/spotlight/health_chr_pineridge.csv`. Emergency declarations and the 2023 policing ruling: verbatim quotes and links in `analysis/spotlight/sourced/pineridge_health_verify.md`; what followed (BIA funding offers, third lawsuit, police staffing; South Dakota Searchlight 2025, ICT 2023) in `sourced/pineridge_verify.md`.
- **Who pays for care** (`scripts/99fb_coverage_pineridge.py`, `analysis/spotlight/coverage_pineridge.csv`). ACS 2020-2024 5-year, five tracts summed, Oglala Lakota County, South Dakota and the U.S.: B27010 no coverage, ages 19-64 ((033+050)/(018+034)) and under 19 (017/002); C27007 Medicaid or other means-tested coverage, 19-64 ((007+017)/(006+016)). Margins of error by root sum of squares and the Census proportion formula. The ACS counts people whose only coverage is the Indian Health Service as uninsured (Census Bureau, Health Insurance Glossary). South Dakota Department of Social Services, Medicaid Report SFY 2024 and SFY 2025 (dss.sd.gov/docs/medicaid/reports/<year>_Medicaid_Report.pdf), Appendix A: average monthly people enrolled in medical services by county over the Census county estimate; statewide share and the July 1, 2023 expansion date from the same reports. The reports for earlier years did not download (the site returned a web page), so there is no pre-expansion county figure. Work requirement exclusion: Public Law 119-21, section 71119 (new Social Security Act 1902(xx)(9)(A)(ii)(II), Indians, Urban Indians, California Indians and people determined eligible for IHS); SNAP: section 10102.
- **Treaty text.** 1868 Fort Laramie Treaty, Articles II, IX, XII and XIII, from the National Archives transcription (archives.gov/milestone-documents/fort-laramie-treaty).
- **Black Hills award not accepted** (`analysis/spotlight/sourced/pineridge_verify.md`). Verbatim quotes from PBS NewsHour (Aug. 24, 2011; fund worth more than $1 billion) and ICT (April 30, 2025). No official current balance is public; the 2011 figure is given with its year. The same file holds the Meadows (Smithsonian, 2023) gunnery range passages (1942 taking; 1968 return; 2,486 acres on Bouquet Table kept in 1978), the NPS passage, Rosebud Sioux Tribe v. Kneip (7.5 million acres) and the 2004 IBIA wording on Bennett County.
- **Locator map** (`scripts/99fc_maps_pineridge.py`, 00b-locator.png). 2020 tracts; Census TIGER/Line 2024 AIANNH (Pine Ridge Reservation, AIANNHCE 2810, reservation part); 2020 South Dakota places (centroids for labels and the 80-mile straight-line distance from Pine Ridge to Rapid City, EPSG:5070); TIGER/Line 2024 area landmarks (Badlands Natl Pk) and primary and secondary roads for South Dakota.
- **Land base maps** (same script, 01c-land-base.png). U.S. Forest Service "Tribal Lands Ceded to the United States" (EDW_TribalCessionLands_01 MapServer layer 0, a digitization of Royce, Indian Land Cessions in the United States, 1899), queried for cessions listing Sioux in a box around the Dakotas (`data/raw/pineridge/royce_sioux.geojson`). Royce areas 598 and 599 (agreement of Sept. 26, 1876, made law Feb. 28, 1877), 699 (March 2, 1889, opened), 700-705 (March 2, 1889, the six reservations; 700 = Pine Ridge). The 1868 panel is the union of those areas, i.e. the part of the Great Sioux Reservation the later acts divided as Royce mapped it; it is not an independent 1868 survey. No acreage from these polygons is used in the post.
- **Photos.** Library of Congress, FSA/OWI, John Vachon, November 1940, no known restrictions: hero from master TIFF fsa 8c18367 (LOC 2017811356, "The Pine Ridge area"), cropped to the land and sky inside the film border and resized to 1680x1080; body photo 03b-boardwalk-1940.jpg from master TIFF fsa 8a32732 (LOC 2017746443), cropped inside the film border, then to its top 1100x825 (4:3) on 2026-12-09 so it is not so tall on the page (Eric); the lower part was boardwalk planks only.
- **Chart design** (`scripts/99fh_charts_v2_pineridge.py`, from December 9, 2026). Draws the post's charts in the new site design (`~/.claude/d4tp-process/CHARTS.md`) from the same inputs as the scripts above, which now draw only to `images/old-style/` (not committed). Each chart has a CSV (date, value, series) and a `.meta.json` (title, caption, source, alt). The CSV for 01c-land-base lists Royce area numbers, not acreages. Chart titles appear in the post as `####` headings above each chart. Charts cut in 2b (01d race, 02b births and deaths, 2026-12-09) are skipped. Chart 05 shows three shares: farms, reservation farmland and all farm sales.
- **Tie-out** (`scripts/99fe_pineridge_tieout.py`, `analysis/spotlight/tieout_pineridge.csv`). Recomputes each new number in `posts/spotlight-pine-ridge/POST.md` with separate parsing (csv module, pypdf, a second tract-by-tract Census API query, the treaty and law text) and checks that the text matches.

### Helena-West Helena and Elaine: farms by race and tenure, people by race, population loss, jobs, income, life expectancy, care, schools, police, SNAP, getting to school from Elaine and the locator map (scripts 99ga-99go and 99gz for R030)

- **Tract set.** Four 2020 tracts in Phillips County, Arkansas: 05107480300, 05107480400, 05107480500, 05107480600. The screen's cluster also held 05107480201 (half of 2010 tract 05107480200; with it, the set's 1990 stability score was 0.751, under the 0.80 rule), two Lee County tracts (05077470300, 05077470400) and one Coahoma County, Mississippi, tract (28027950100); all four were dropped. Stability of the final set is 0.997. The 1980 fit is 0.023, so the post uses 1990 forward for tracts.
- **Farms by race and tenure, 1900-1950** (`scripts/99ga_fetch_nhgis_helena.py` for 1910, 1920 and 1925; 1900, 1930, 1935, 1940 and 1950 from the Clarksdale extract; `scripts/99gd_farms_tenure_helena.py`, `analysis/spotlight/farms_tenure_helena.csv`). NHGIS Census of Agriculture county tables: 1900 ds31 AZO001-012 (white and colored owners, part owners, owner and tenant, managers, cash tenants, share tenants); 1910 ds36 A1S (farmers), A1T (owners), A1V (tenants), by race and nativity; 1920 ds210 AB3R (farms by race) and AB38 (owners and tenants by race); 1925 ds211 AB7N001-017; 1930 ds212 AB96001-017; 1935 ds213 ACIJ001-010; 1940 ds78 BY2002 and 1950 ds84 B32002 (nonwhite operators only). Owners = full owners plus part owners (1900 also "owner and tenant"). Operators = all farms run by that race, including managers. Areas: Phillips (05107); six Arkansas Delta neighbors summed (Lee 05077, Monroe 05095, St. Francis 05123, Crittenden 05035, Desha 05041, Chicot 05017); Coahoma (28027) and Tunica (28143), Mississippi, summed; Arkansas (all counties with state code 05). The census race category is "colored" (1900, 1925-1935), "Negro and other nonwhite" (1910, 1920) or "nonwhite" (1940, 1950). Chart: `scripts/99gi_farm_owner_chart_helena.py`, 06-farm-owners.png.
- **Phillips County population by race, 1900-2020** (same script, `analysis/spotlight/race_county_helena.csv`). Black population: 1900 ds31 AZ3003+AZ3004; 1910 ds37 A30003+A30004; 1920 ds43 A8L005+A8L006; 1930 ds54 BEP005+BEP006; 1940 ds78 BYA003; 1950 ds84 B3P003+B3P007; 1960 ds91 B5S002+B5S009; 1970-2020 NHGIS time series B18AB. Totals from the same tables or time series A00AA.
- **Population loss and moving away** (`scripts/99gc_population_helena.py`, `analysis/spotlight/population_helena.csv`). County loss 1950-2020: 1950 from the NBER cencounts file, 2020 census from the Census API; 3,094 counties are in both, ranked by percent change. Metro and micro areas: the counties in each area as listed in the Census Bureau's `cbsa-est2020-alldata.csv` (2020 delineation; the 2009 file lists counties for metro areas only), with 2000, 2010 and 2020 census counts summed by area; 927 areas. Helena-West Helena's micro area is Phillips County alone. The Census Bureau's own 2000-2010 ranking (report C2010SR-01, Table 2.3, 2009 delineation) puts it second at -17.7%, which is what the post cites. Population estimates are not used for ranks: from April 2000 to the July 2009 estimate they show -20.9%, more than the census count. Births, deaths and net domestic and international migration are sums of the yearly columns in `co-est2009-alldata.csv` (2000-2009) and `co-est2020-alldata.csv` (2010-2020), county 05107 (www2.census.gov/programs-surveys/popest/datasets/).
- **Jobs and income** (`scripts/99ge_jobs_income_helena.py`, `analysis/spotlight/jobs_helena.csv`, `income_sources_helena.csv`; chart 05-jobs.png). BEA CAEMP25S (Arkansas file, 1969-2000) and CAEMP25N (2001-2022), county 05107: line 10 total, 70 farm, manufacturing (SIC line 400, NAICS line 500), government (SIC line 900, NAICS line 2000). Manufacturing and government are not joined across 2000-2001. BEA CAINC4, 1969-2025, lines 10, 30, 47 and 50, for 05107, Arkansas 05000 and U.S. 00000. Chart 07-income-sources.png (`scripts/99gj_income_medicaid_charts_helena.py`).
- **Life expectancy** (`scripts/99gf_life_expectancy_helena.py`, `analysis/spotlight/life_expectancy_helena.csv`). County Health Rankings 2026 supplement v147 (2021-2023), all county rows with a value (3,066), state rows dropped. IHME county profile for Phillips County (2015), downloaded to `data/raw/ihme/`, page 1 life expectancy table and page 4 diabetes, urogenital, blood and endocrine disease mortality table, read from the PDF text layer: 2014 values, national rank of 3,142 counties and percent change 1980-2014.
- **Care and income support** (`scripts/99gg_insurance_helena.py`, `analysis/spotlight/insurance_helena.csv`; `scripts/99gh_income_supports_helena.py`, `analysis/spotlight/income_supports_helena.csv`; chart 08-medicaid.png). ACS 2020-2024 5-year, four tracts summed, Phillips County, Arkansas and U.S. Same cells and margin of error method as North Flint (`scripts/99ac_insurance_northflint.py`): C27007 007+017 over 006+016 for Medicaid or other means-tested coverage, ages 19-64. Households: B22003 (SNAP), B19056 (SSI), B19055 (Social Security), B19057 (cash public assistance), B19059 (retirement income), B19051 (earnings), each cell 002 over 001.
- **Facts from sources** (`analysis/spotlight/sourced/helena_verify.md`, `helena_lakeview.md`). Verbatim quotes with page dates from the Encyclopedia of Arkansas (Elaine massacre, Moore v. Dempsey, Southern Tenant Farmers' Union, Cotton Industry, Helena-West Helena, Phillips County, Elaine, Lake View), Cornell LII (261 U.S. 86), EH.Net (Holley, 2003), Census report C2010SR-01, ACHI travel-time infographic (June 2026), Sheps Center rural emergency hospital list, Arkansas Advocate (Oct. 6, 2025, and July 28, 2026, via public radio and States Newsroom), UAMS (June 25, 2026), Gresham v. Azar (D.C. Cir., Feb. 14, 2020), Supreme Court docket 20-38, the Arkansas governor's office (June 26, 2026), EoA "School Consolidation" and "Sharecropping and Tenant Farming", the Equal Justice Initiative, Georgetown CCF (July 20, 2018, and March 19, 2021), KFF (Dec. 18, 2018), Arkansas DHS (ARHOME FAQ, requirement page, town halls release), KATV (Nov. 10, 2026) and Arkansas Advocates for Children and Families (May 19, 2026).
- **Locator map** (`scripts/99gb_locator_map_helena.py`). 2020 tracts and places (Arkansas and Mississippi cartographic boundary files), states, TIGER/Line 2024 roads for Phillips County (U.S. 49), TIGER/Line 2023 area water (Mississippi River). Straight-line distances are between town centroids in UTM zone 15N.
- **Schools, 1986-2023** (`scripts/99gk_schools_helena.py`, `analysis/spotlight/schools_helena.csv`, `schools_helena_list.csv`; chart 09-schools.png via `scripts/99gm_schools_police_charts_helena.py`). NCES Common Core of Data school directory through the Urban Institute Education Data Portal API (`schools/ccd/directory/{year}/?fips=5`), every Arkansas school each year, cached in `data/raw/ccd/`. Year is the fall the school year began. A school is in Phillips County if county_code is 5107; the directory has no county_code before 2002, so for 1986-2001 a school counts if its district is one of the five with schools in the county in 2002 (Barton-Lexa 0502730, Elaine 0505740, Helena-West Helena 0507680, Lake View 0507650, Marvell 0509510). Enrollment is CCD fall membership; schools with zero or missing enrollment are not counted as open. A school no longer listed with students is treated as closed; reorganized schools can get new IDs (Helena-West Helena's schools did in 2012 and 2017).
- **Police officers, 1985-2024** (`scripts/99gl_police_helena.py`, `analysis/spotlight/police_helena.csv`, `police_helena_agencies.csv`; chart 10-police.png). FBI UCR police employee data from the Crime Data Explorer API (`api.usa.gov/crime/fbi/cde/pe/agency/{ORI}?from=1985&to=2024`, demo key), cached in `data/raw/fbi_pe/`. Full-time sworn officers (male plus female) as of October 31. AR0540100 is Helena through 2005 and Helena-West Helena from 2007; AR0540200 is West Helena through 2005 and the merged department in 2006; codes matched to cities by the FBI's listed population (6,323 and 8,689 in 2000, 12,282 in 2010, each equal to the census count). Before 2006 the two are added together. Rate per 1,000 uses the FBI's listed population. AR0540300 matches Marvell (FBI population 1,186 in 2010, equal to Marvell's census count) and is kept for reference only. Elaine's department and the county sheriff are not included.
- **SNAP participation** (`scripts/99gn_snap_helena.py`, `analysis/spotlight/snap_helena.csv`, `snap_arkansas_monthly.csv`). USDA Food and Nutrition Service county-level counts for January and July (form FNS-388A), one zip of every period from January 1989 to July 2025 (`snap-zip-fns388a-2.zip`); Phillips County is the row coded 0510701; persons are the "Calc: SNAP Total PA and Non-PA People" column. Arkansas monthly persons from the FNS state-level zip (`snap-zip-fy69tocurrent-11.zip`, FY25.xlsx and FY26.xlsx, sheet SWRO); August 2026 is FNS's initial figure. Both cached in `data/raw/snap/`. FNS marks all of it subject to revision. The post compares January 2012 (the county high in this series since 2010) with July 2025, the latest county period.
- **Getting to school from Elaine** (`scripts/99go_access_helena.py`, `analysis/spotlight/access_helena.csv`). Road distance: OSRM car route on OpenStreetMap data from the former Lucilia Wood Elementary School in Elaine (CCD 2008 location) to Marvell-Elaine High School (CCD 2023 location), 24.9 miles; cached in `data/raw/access_helena/`. No vehicle: ACS 2020-2024 table B25044, owner plus renter households with no vehicle over all occupied households, for tract 05107480600 (the tract around Elaine; 30.0%, margin of error about 10 points), Elaine city (38.4%, about 15 points, not used for its wide margin), Phillips County and the U.S. (8.4%). Lake View's 164 students in fall 2003 are from the CCD school files above (district 0507650). Lake View to Barton: OSRM car route from the Lake View schools (CCD 2003 location) to Barton Elementary and High School (CCD 2023 location, district 0502730, now Barton School District), 10.5 miles; Lake View's two schools report students under Barton-Lexa in fall 2004, are listed as closed (CCD school status 2) in 2005, and are not listed after.
- **Photos.** Library of Congress items 2020638851 (Elaine, 1919, American Red Cross), 2017781834 (Lakeview, 1938, Russell Lee, FSA) and 2002709290 (Helena, 1927); each record states no known restrictions on publication. Hero: Library of Congress item 2017781875 (Lakeview Cooperative Association store, December 1938, Russell Lee, FSA), master TIFF 8b20886u, cropped to 1680x1080; same rights statement.
- **Tie-out** (`scripts/99gz_helena_tieout.py`, `analysis/spotlight/tieout_helena.csv`). Recomputes each number in `posts/spotlight-helena-elaine/POST.md` with separate parsing (csv module for NHGIS, BEA, CHR and Census estimates files), fresh Census API calls (2010 and 2020 census, ACS 2020-2024) and the IHME PDF, and checks the post's exact wording. Every passage in quotation marks in the body must appear word for word in the sourced notes.

### Martinsville and Henry County: unemployment and the labor force, U.S. industry jobs, local jobs and income, population, life expectancy, care and the locator map (scripts 99ha, 99ia-99iz for T05)

- **The tract set.** T05 is screen cluster 768 as is: 8 tracts, 51690000100-000400 (four of the city of Martinsville's five tracts, about 74% of the city's land; 51690000500 is not in the set) and 51089010100, 010800, 011000 and 011200 (Henry County, around the city, including Fieldale and part of Collinsville). Same codes in 2010 and 2020. Stability 1.000. Added to `scripts/75_final_sets.py`, the PICKS lists of 78, 79 and 83, the CFG of 81 (no 01b chart from 81; 99ia draws it) and PANEL_NAME of 82.
- **City plus county.** Martinsville is an independent city, counted apart from Henry County from the 1930 census on. Every county-level series adds the two: census counts, population estimates, LAUS. BEA already reports them as one area, 51929 ("Henry + Martinsville").
- **Unemployment and the labor force** (`scripts/99ha_unemployment_martinsville.py`, `scripts/99ib_unemployment_chart_martinsville.py`, `analysis/spotlight/unemployment_martinsville.csv`, `labor_martinsville.csv`). BLS LAUS annual averages (period M13), 1990-2025, via the BLS API v2: LAUCN51690000000000 and LAUCN51089000000000 with suffixes 3 (rate), 4 (unemployed), 5 (employed), 6 (labor force). People by where they live. The rate in the post is the sum of unemployed over the sum of the labor force for the two places. The city is not shown alone over time: its share of the two places' employed residents goes from 18.9% (2015) to 22.2% (2016) while the total is smooth. U.S. rate: LNU04000000, annual average.
- **Tract employment status** (`scripts/99ic_epop_martinsville.py`, `analysis/spotlight/epop_martinsville.csv`). ACS 5-year 2008-2012 and 2020-2024, table B23025: employed (004) and labor force (002) over population 16 and over (001), unemployed (005) over civilian labor force (003). Tract counts summed; margins of error by root sum of squares, then the Census proportion formula. Also Martinsville city, Henry County, Virginia and the U.S.
- **U.S. jobs by industry** (`scripts/99id_us_industry_jobs.py`, `analysis/spotlight/us_industry_jobs.csv`). BLS CES national, not seasonally adjusted, all employees, annual averages, 1990-2025: CEU3231500001 (apparel), CEU3231300001 (textile mills), CEU3133700001 (furniture), CEU3000000001 (all manufacturing).
- **Jobs located in the area, and income sources** (`scripts/99ie_jobs_income_martinsville.py`, `analysis/spotlight/jobs_martinsville.csv`, `income_sources_martinsville.csv`). BEA CAEMP25S (1969-2000, SIC; total line 10, manufacturing line 400) and CAEMP25N (2001-2022, NAICS; total line 10, manufacturing line 500), area 51929; wage and salary jobs plus the self-employed, by place of work; not spliced. The post's 81% drop compares 1987 (SIC) with 2022 (NAICS) and says so. Income: BEA CAINC4, 1969-2025, line 50 wages and salaries (place of work) and line 47 personal current transfer receipts, each over line 10; line 30 per capita income over the U.S. value. Areas 51929, 51000, 00000.
- **Population and components** (`scripts/99ia_population_martinsville.py`, `analysis/spotlight/population_martinsville.csv`, `components_martinsville.csv`). Census county counts 1900-1990 (NBER `cencounts.csv`) and 2000-2020 (`county_pop_2000_2020.csv`, Census API), 51089 plus 51690. Components: Census Bureau county population estimates, vintage 2009 (2000-2009) and vintage 2020 (2010-2020), births, deaths, natural increase, net domestic and net international migration, summed over the years and the two places. The components do not add to the total change exactly; the estimates carry a residual.
- **Life expectancy** (`scripts/99if_life_expectancy_martinsville.py`, `analysis/spotlight/life_expectancy_martinsville.csv`). County Health Rankings 2026 supplement, v147 (2021-2023). Ranks among county rows with a value (3,066; state rows dropped), Virginia's independent cities counted as counties (133 in Virginia). IHME 2015 county profiles (2014 values) are saved in the CSV but not used in the post. The key table keeps the USALEEP 2010-2015 tract estimate (73.0, fit 0.867), which is higher than both county figures; the post says the two should not be compared.
- **Care and income supports** (`scripts/99ig_coverage_supports_martinsville.py`, `analysis/spotlight/coverage_supports_martinsville.csv`). ACS 2020-2024: C27007 (Medicaid or other means-tested coverage, ages 19-64: lines 007 and 017 over 006 and 016), B27010 (no coverage, 033 and 050; employer coverage alone, 020 and 036; over 018 and 034), B19051 (earnings), B19055 (Social Security), B19056 (SSI), B19059 (retirement), B19057 (cash assistance), B22003 (SNAP). Tracts summed; MOEs as above.
- **Locator map** (`scripts/99ih_locator_map_martinsville.py`). 2020 cartographic tracts, places (`cb_2020_51_place_500k`) and states; TIGER/Line 2024 roads (names "US Hwy 220" and "US Hwy 58" exactly) and TIGER/Line 2023 linear water ("Smith Riv") for 51089 and 51690. The script prints each tract's overlap with each town: the 8 tracts hold about 74% of Martinsville's land, about 48% of Collinsville's and all of Fieldale's; none of Bassett.
- **History sources.** Company dates and the Walker quote: Stokes, 2015 Virginia Tech dissertation (vtechworks bitstream edf4fb36). DuPont nylon dates: EPA statement of basis (2015, archived). Trade certifications: Department of Labor notices in the Federal Register (94-24497, 95-3645, 98-33312, 01-32210, 01-16072, 02-719, E6-18226, E7-6430, 2010-12889). Stanley layoff: Sen. Warner statement, May 13, 2010. Virginia Medicaid expansion date: Inquiry (2022), PMC9134455. Work requirement: DMAS FAQ updated September 2026.
- **Why-check data** (`scripts/99ii_why_data_martinsville.py`, `analysis/spotlight/why_martinsville.csv`; fresh downloads in data/raw/why_martinsville/). BEA CAINC4 lines 10, 47, 50 for area 51929 and the U.S., 1969-2025 (shares of personal income). BEA CAINC35 (vintage ending 2022) lines 2400 (unemployment insurance) and 2700 (other government transfers, which hold the economic impact payments; an upper bound for them) for 2019-2022; "without pandemic relief" removes both lines in full. ACS 5-year B23001 (labor force by sex and age), 2008-2012 and 2020-2024, Henry County plus Martinsville city; shift-share holds 2008-2012 participation by sex and age fixed. BLS LAUS annual averages 1990-2025 for both places (the 2002 peak of 10.5% is the summed unemployed over the summed labor force; U.S. LNU04000000 5.8%).
- **Ages** (`scripts/99ik_age_martinsville.py`, `analysis/spotlight/age_martinsville.csv`; chart 05b-age). NCI SEER U.S. county population estimates, single ages, 1969-2024 (va.1969_2024.singleages.through89.90plus.txt.gz; Census Bureau estimates). Fixed-width layout from the SEER data dictionary: year 1-4, county FIPS 7-11, age 17-18 (90 = 90+), population 19-26. SEER reports Henry County and Martinsville city as one area, code 51913, for 1969-1979 (SEER "Modifications to the County Population Data", saved in sourced/martinsville_context/); from 1980 the two are separate and summed. Ages 25-54 and 65+ summed over all races, origins and sexes. These are July estimates, not census counts, so they differ slightly from the decennial counts in 01b.
- **Medicare and dual eligibles** (`scripts/99il_medicare_duals_martinsville.py`, `analysis/spotlight/medicare_duals_martinsville.csv`). CMS Medicare Monthly Enrollment (data.cms.gov dataset d7fabe1e, release through August 2026), 2025 annual person-year counts; fields TOT_BENES, DUAL_TOT_BENES, FULL_DUAL_TOT_BENES, PART_DUAL_TOT_BENES (full = QMB Plus + SLMB Plus + other full; partial = QMB only + SLMB only + QDWI/QI; the script checks both sums). Henry County and Martinsville city are summed and never shown apart: from January 2023 CMS assigns many Henry County residents to the city (monthly rows: the city's share was steady at about 20% through 2022, then jumped in January 2023 and January 2024) (2025 city aged enrollees 4,441 vs. a 65+ population of 2,891; the city count rose 38% from 2022 to 2024 while the county fell 7% and the sum moved 2%). Shares use Census vintage 2025 county estimates for July 1, 2025 (63,091 for the two). Counts of 1-10 are suppressed by CMS. Tract and comparison shares with Medicare: ACS 2020-2024 C27006 (cells 004, 007, 010, 014, 017, 020 over 001), MOE as in 99ig. Definitions from CMS's dual eligibility categories PDF (revised Jan. 15, 2025).
- **Care jobs** (`scripts/99im_care_jobs_martinsville.py`, `analysis/spotlight/care_jobs_martinsville.csv`; charts by `scripts/99in_care_charts_martinsville.py`: 10-aides (OEWS) and 10a-care-pay (QCEW 62412 vs. 31-33 average annual pay, Martinsville + Henry County, 2025); raw in data/raw/care_jobs_martinsville/). BLS QCEW annual-by-area files, NAICS-based, 1990-2025, areas 51690, 51089, 51000 and US000, ownership code 5 (private). Industries 10, 31-33, 62, 621, 6216, 622, 623, 6231-6233, 6239, 624, 6241, 62412. City and county are summed only when both have a published (undisclosed-flag-free) row; combined pay is total wages over employment; nothing imputed. The post uses 62412 (services for the elderly and persons with disabilities) for 2007 and 2025 and 31-33 average pay for 2025. The post states that QCEW sorts jobs by the employer's industry and OEWS by occupation, and that the OEWS pay figures are regional medians, not local averages. 62412 here shows about one worker per establishment (1,237 establishments, 1,215 jobs in 2025); the reason is not confirmed, so the post does not describe who the employers are. 623 and 6231 are not used: suppressed in most years and shifting between city and county. BLS OEWS May 2025 via the BLS API v2 for the Southwest Virginia nonmetropolitan area (5100001; 16 counties and cities per the BLS area definitions, saved in sourced/martinsville_context/), Virginia and the U.S.: SOC 31-1120, 31-1131, 29-2061, 29-1141, 21-1093, 51-0000 and all occupations. U.S. employment per 1,000 jobs is computed (BLS does not publish it). Martinsville and Henry County are 18.0% of the area's people (Census vintage 2025).
- **History sources added by the why check** (2026-12-09, `analysis/spotlight/story_first/martinsville_why_edits.md`; texts in `analysis/spotlight/sourced/martinsville_context/`). Federal Register (Labor Department certifications, the 2005 wooden bedroom furniture order), SEC 10-K filings of Hooker, Bassett and Stanley, Roanoke Times 1996 (Wayback copies of the Virginia Tech archive, which now returns 410), Women's Wear Daily 2000, Martinsville-Henry County Historical Society, CRS (NAFTA), Public Law 106-200, WTO, Code of Virginia 23.1-3111, VEDP and the Governor's office (Commonwealth Crossing announcements), WSLS 2019 and 2023 (reversion), Public Law 119-21. Stanley's CDSOA total (about $80 million) is our sum of the yearly amounts in its 10-Ks, 2005-2012. No HOLC map exists for Martinsville (Mapping Inequality's Virginia cities checked).
- **Opinion section quote** (2026-12-10). Federal Reserve Chairman Kevin Warsh, press conference opening statement, Dec. 9, 2026, page 2 (federalreserve.gov FOMCpresconf20261209.pdf, marked PRELIMINARY; text in `analysis/spotlight/sourced/martinsville_context/Fed_Warsh_presconf_2026-12-09_opening_PRELIMINARY.txt`). Quoted word for word; recheck against the final transcript before the Prismic push.
- **U.S. clothing prices** (2026-12-10, Eric's request; `scripts/99io_apparel_prices.py`, `analysis/spotlight/apparel_prices.csv`, chart `06b-prices`). BLS Consumer Price Index for All Urban Consumers, U.S. city average, not seasonally adjusted, annual averages (period M13) from the BLS API v2: CUUR0000SAA (apparel) and CUUR0000SA0 (all items). The apparel series starts in 1913; the chart starts in 1990, to match the U.S. industry jobs chart, with both series rebased to 1990 = 100. BLS adjusts some apparel items for quality changes, such as men's suits and women's dresses, but not others, such as men's accessories ([BLS, quality adjustment](https://www.bls.gov/cpi/quality-adjustment/)), so the index is closer to the price of comparable clothing than to total spending on clothes. National, not Martinsville.
- **Heyday employers** (2026-12-10, Eric's request; texts in `analysis/spotlight/sourced/martinsville_context/`). American of Martinsville plant dates: Cardinal News, Sept. 29, 2025. Marshall Field towel mill (1916, later Fieldcrest Cannon): Education Week, Nov. 13, 2002. Tultex founding (1937): Roanoke Times, Feb. 4, 1996 (Wayback). Bassett Furniture's 3,500 workers at 10 plants in 1974: Martinsville-Henry County Historical Society, "Looking Back" (50 years ago). Education Week puts DuPont's workforce at about 5,000; the post uses the plant manager's 4,600 from the Roanoke Times, June 27, 1996.
- **Chart design** (`scripts/99ij_charts_v2_martinsville.py`, from December 9, 2026). Draws the post's 11 charts in the new site design (`~/.claude/d4tp-process/CHARTS.md`) from the CSVs the older scripts write (key_measures, population_martinsville, jobs_martinsville, us_industry_jobs, labor_martinsville, income_sources_martinsville, history_final, below200, coverage_supports_martinsville) and the PLACES 2025 tract file; same numbers, ranges, scales and chart types. Each chart writes a PNG, a CSV and a .meta.json (title, caption, source, alt). Titles appear in the post as headings above each chart. The older scripts (81, 82, 99ia, 99ib, 99id, 99ie, 99ig, 99ih) now draw into images/old-style/, which is not committed.
- **Tie-out** (`scripts/99iz_martinsville_tieout.py`, `analysis/spotlight/tieout_martinsville.csv`). Fresh BLS and Census API pulls, BEA zips with the csv module, popest and CHR files with the csv module; series outputs for tract history and the key table. Lists any number in the post body that no check covers.

### Uptown and South Central Butte: population, mining jobs, poverty, similar-tract health, death rates, life expectancy, Medicaid and the locator map (scripts 99ja, 99jb, 99jz for M002)

- **The tract set.** M002 is 2020 tracts 30093000101 and 30093000102 (deep-research keep list), which together are 2010 tract 1. The NHGIS crosswalk sends 94.9% of 1990 tract 1's people to 2010 tract 1. Stability 0.916, 2010-2020 land match 0.966. 1980 is not shown (fit 0.282). Added to the PICKS lists of 78, 79 and 83 and the county map of 83 (30093). Tract 1.02 had 100 people in a correctional facility and 186 in other noninstitutional group quarters in the 2020 census (PL P5).
- **Population** (`analysis/spotlight/butte/population.csv`). Census county counts 1900-1990 (NBER `cencounts.csv`) and 2000-2020 (`county_pop_2000_2020.csv`, Census API), county 30093. City-county consolidation in 1977 did not change the county line.
- **Mining jobs** (`analysis/spotlight/butte/mining_jobs.csv`). BEA CAEMP25S (1969-2000, SIC) and CAEMP25N (2001-2022, NAICS), Montana files, area 30093, line 200 (mining) and line 10 (total). Jobs by place of work, including the self-employed. (D) cells left blank. Not spliced; the post's 94% drop compares 1974 and 1984, both SIC.
- **Poverty** (`analysis/spotlight/butte/poverty.csv`). Tract: `history_final.csv` (74_history.py; 1990 and 2000 NHGIS nominal tracts with the NHGIS crosswalk, 2008-2012 ACS on 2010 tract 1, 2020-2024 ACS on 1.01 + 1.02). County and U.S. for 1990 and 2000: sums over every nominal tract in the NHGIS time-series file `nhgis0010_ts_nominal_tract.csv`, CL6AA (below poverty) over AX6AA (poverty universe), GJOIN starting G3000930 for the county. 2008-2012 and 2020-2024: ACS B17001 from the Census API. Tract 1.02 alone for 2020-2024.
- **Similar-tract health** (`analysis/spotlight/butte/health.csv`). CDC PLACES 2025 tract estimates in `data/processed/tracts.parquet`. Similar tracts: every other U.S. tract in tracts.parquet (which keeps tracts with 500+ people and group quarters under half) with adult smoking within 2 points of tract 1.02 and share of people at or above 200% of poverty (ACS 2020-2024) within 5 points; 299 tracts, 1.02 itself excluded. Medians of each measure, and the share of similar tracts above 1.02.
- **Death rates** (`analysis/spotlight/butte/deaths.csv`). Age-adjusted death rate 2020-2024 from `analysis/spotlight/pr/aadr_county_2020_2024.csv` (99prc_pr_health.py): CDC WONDER provisional deaths by county and ten-year age group over Census V2024 single-year-of-age population (cc-est2024-syasex, July 1 2020-2024), 2000 U.S. standard; suppressed cells filled at the national rate for the age group, clipped to 1-9. Ranks among 3,131 U.S. counties and Montana's 56. USALEEP 2010-2015 for the county's eight 2010 tracts.
- **Medicaid** (`analysis/spotlight/butte/medicaid.csv`). ACS 2020-2024 C27007, ages 19-64 (cells 007 and 017 over 006 and 016), and all ages; tracts summed; county, Montana, U.S. Montana rules: DPHHS release June 30, 2026 and DPHHS FAQ (community engagement from July 1, 2026; hold-harmless July-September 2026; six-month renewals from January 2027); HELP Act (SB 405, 2015), 138% of poverty (DPHHS HELP Plan page).
- **Locator map** (`scripts/99jb_charts_butte.py`). 2020 cartographic tracts and states; TIGER/Line 2024 roads for 30093 (names "I- 15" and "I- 90" exactly). The Berkeley Pit is not in TIGER area water, so it is a marked point at 46.0169, -112.5108; Uptown is a point at Park and Main streets (46.0130, -112.5348).
- **History sources** (sourcing pass and why check, 2026-12-10; `analysis/spotlight/sourced/butte_verify.md`, `analysis/spotlight/story_first/butte_why_edits.md`, texts in `analysis/spotlight/sourced/butte_context/`). NPS Butte-Anaconda NHL nomination; MBMG OFR 705 plate 1 and Bulletin 138; Gammons and Duaime 2020; Montana Historical Society (Stories of the Land; Finn 1998 and Shovers 1998 in its journal); Census 1930 and 1950 volumes; U.S. Senate hearing, Nov. 25, 1974; Montana Senate Taxation minutes, Feb. 18, 1983; High Country News 1980, 1995, 2000; KXLF; Tilton and Landsberg, RFF 1997; EPA site pages, 2002 release, 2026 ROD amendment and news release; Second Butte RMAP Medical Monitoring Study (2020; funded by Atlantic Richfield); HUD vouchers by tract; Montana DPHHS (release June 30, 2026, FAQ, HELP Plan page, HELP close-out report on Medicaid.gov). The cleanup counts are from bpsou.com, which blocks automated checks.
- **Charts** (`scripts/99jb_charts_butte.py`). Site design per CHARTS.md; each chart writes a PNG, a CSV and a .meta.json to `posts/spotlight-butte/images/`.
- **Tie-out** (`scripts/99jz_butte_tieout.py`, `analysis/spotlight/tieout_butte.csv`). Fresh Census API pulls (ACS B17001, C27007 by label, B22003; 2000 SF3 P087; 2020 PL), BEA zips and NBER counts with the csv module, USALEEP raw, the matched set recomputed from tracts.parquet.

### Owsley County: income by source, Medicaid and work, tobacco and farms, and the locator map (scripts 99ea-99ef for R004)

- **Income by source, 1969-2025** (`scripts/99ea_income_owsley.py`, `analysis/spotlight/income_owsley.csv`, `income_shares_owsley.csv`). U.S. Bureau of Economic Analysis county personal income tables as served at apps.bea.gov/regional/zip (copies in `data/raw/bea/`): CAINC30, economic profile, 1969-2025 (file dated Nov. 12, 2026), lines 10 (personal income), 45 (net earnings by place of residence), 50 (personal current transfer receipts), 90 (dividends, interest and rent) and 180 (earnings by place of work); CAINC35, transfer receipts detail, 1969-2022, lines 2220 (public assistance medical care benefits, which the post calls Medicaid payments), 2110 (Social Security), 2210 (Medicare), 2000 and 1000 (government transfers and all transfers); CAINC45, farm income, 1969-2022, lines 60 (cash receipts from crops) and 370 (farm earnings). Owsley County (21189), Kentucky (21000) and the United States (00000). Shares are of personal income, which counts income received by people who live in the county. Earnings by place of work count work located in the county, wherever the worker lives. Dollars are current, not adjusted for inflation. Medicaid and Medicare payments are counted as income of the residents whose care they pay for; most of the money goes to providers. Transfer receipts include small payments from nonprofits and businesses; 98% came from government in 2022. We did not confirm whether BEA counts the 2005-2014 Tobacco Transition Payment Program payments as personal income, so the post makes no claim about them.
- **Coverage and work, 2020-2024** (`scripts/99eb_insurance_owsley.py`, `analysis/spotlight/insurance_owsley.csv`). ACS 5-year, same cells and method as the five-city comparison (`scripts/99aj_insurance_five_cities.py`): C27007 cells 007 + 017 over 006 + 016 (Medicaid or other means-tested public coverage, ages 19-64); B27010 cells 033 + 050 over 018 + 034 (no health insurance, 19-64); B23001, armed forces plus civilian employed over population, ages 25-54 (as in `scripts/99e_labor_spotlight.py`). Owsley's two tracts are the whole county, so the county row is used. Margins of error by root sum of squares and the Census proportion formula: about 8 points for Medicaid and 11 for having a job.
- **Tobacco and farms** (`scripts/99ee_tobacco_owsley.py`, `analysis/spotlight/tobacco_owsley.csv`, raw responses in `data/raw/nass/`). USDA NASS Quick Stats API, Kentucky, Owsley County, domain TOTAL. SURVEY: "TOBACCO, AIR-CURED LIGHT BURLEY (TYPE 31)" acres harvested and production in pounds, 1972-2014, the only years Quick Stats returns for this county. CENSUS (Census of Agriculture): "TOBACCO - OPERATIONS WITH AREA HARVESTED", acres, pounds and sales, 1997-2012; "FARM OPERATIONS - NUMBER OF OPERATIONS", 1997-2022. Quick Stats returns no tobacco rows for Owsley in the 2017 or 2022 census.
- **Policy sources.** Kentucky's 2027 rule: Kentucky Health Benefit Exchange, "Medicaid Changes" page (read Dec. 6, 2026). Kentucky HEALTH, 2018-2019: KFF issue brief on Stewart v. Azar (July 2, 2018); Associated Press via PBS NewsHour (Nov. 21, 2018); American Hospital Association news (Dec. 17, 2019). Arkansas 2018: KFF (2019). The Sommers et al. (NEJM, 2019) finding that more than 95% already met the rule or should have been exempt is not used in this post: the independent tie-out could not read the sentence on the journal page (blocked), and neither could Claude. Kentucky's 2014 expansion: KFF State Health Facts, status of state action on the Medicaid expansion. History and farm sources: Owsley County Agriculture Development Council, county plan (2025, revised June 12, 2025; the manufacturing and commute facts are on PDF page 2); Al Jazeera, "Inside Owsley" (Nov. 8, 2016); Pub. L. 108-357, Title VI (Fair and Equitable Tobacco Reform Act of 2004: sec. 622, $7.00 a pound to quota holders; sec. 623, $3.00 a pound to producers; fiscal years 2005-2014; sec. 643, 2005 and later crops); Federal Register, April 4, 2005 (about $9.6 billion in payments).
- **Key measures table for Owsley** (`scripts/99eg_key_measures_owsley.py`, run after `78_key_measures.py`; patches only the R004 rows). Median household income is the Census Bureau's published county median (ACS 2020-2024, B19013, county 21189: $22,188, 27% of the U.S. $80,734), because the two tracts are the whole county; the other posts interpolate from B19001 because their tract sets are not published areas. The U.S. health values come from PLACES 2024 (data.cdc.gov ai6z-tcin), crude prevalence over all tracts weighted by total population, the same release and weight as Owsley's tracts: fair or poor health 19.2%, diabetes 12.1%, high blood pressure 32.9%, frequent mental distress 17.0% (response saved to `data/raw/places/places_2024_us_weighted.json`).
- **2000 income ranking.** Census 2000 SF3 P053001 (median household income) for all counties from the Census API, Puerto Rico excluded and Kalawao County, Hawaii, included: 3,141 counties; Owsley is third lowest, after Kalawao, Hawaii, and Buffalo, South Dakota.
- **Locator map** (`scripts/99ec_locator_map_owsley.py`). 2020 tracts and counties (cartographic boundary files), Booneville (Kentucky places, 2020), TIGER/Line 2024 roads for Owsley (State Hwy 11, 28 and 30), TIGER/Line 2023 linear and area water (South Fork Kentucky River). Neighbors are the counties that touch Owsley.
- **Tie-out** (`scripts/99ef_owsley_tieout.py`, `analysis/spotlight/tieout_owsley.csv`). Recomputes each new number in `POST_v2.md` from the raw files with separate parsing, and pulls the ACS again.
- **Restored 2026-12-10.** Owsley came back as the last rural spotlight after Butte was set aside. `scripts/75_final_sets.py` again sets R004 to both tracts (the Helena swap had left the deep-research single tract); R004 is back in the PICKS lists of 78, 79 and 83 and the county map of 83 (21189). Key measures match the Dec. 6 values exactly.
