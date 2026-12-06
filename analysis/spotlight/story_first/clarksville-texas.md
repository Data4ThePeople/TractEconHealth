# Story first: Clarksville, Texas (M014)

Written 2026-12-06 under `~/.claude/d4tp-process/STORY_FIRST.md`. No analyses have been built and POST.md is unchanged. The quick checks below were run to test feasibility only. Every number in them needs to be rebuilt in a script and tied out before it goes into the post.

## 1. The read

Clarksville is a county seat. It served as the market, bank, school and hospital for a cotton county. As the county's farm population fell from 35,829 in 1920 to 14,298 in 1970, those institutions failed one at a time: the cotton trade in the 1930s, three banks from 1985 to 1990, two thirds of the school enrollment from 1990 to 2022, and the hospital in 2014. Each loss took something from the whole county, not just the town. In the middle of that run, a federal judge found that the town's public housing authority sorted tenants by race on purpose, and that HUD had kept housing segregated across 36 East Texas counties. The cities in this series are places that something left, like plants or jobs. Clarksville is different: it is a town whose own institutions emptied out, while the federal government's own housing kept its Black residents apart. Among the rural posts, Clarksdale is about farm labor no longer being needed, McDowell is about one company, Owsley is about one federal program and Pine Ridge is about land. Clarksville is about a service town losing what it served the county with.

Quick check of the test: a sentence about "a town whose bank, hospital and school emptied out, and whose federal housing a judge found segregated by design" does not fit West Dayton, El Segundo or the other rural picks.

## 2. Hedges and open brackets in the draft

| # | Hedge (quoted from POST.md) | What could answer it |
|---|---|---|
| H1 | "That estimate comes from a small sample of about 4,000 people, and it is uncertain. Other numbers from the same survey point the other way" | **Census SAIPE school district poverty** (model built on tax and SNAP records, not the ACS sample alone). Quick pull: Clarksville ISD, poverty among children 5-17 related to a householder: 34.7% (1997), 30.8% (2005), 33.6% (2012), 33.1% (2018), 34.6% (2023). Red River County, all ages: 23.4%, 18.8%, 20.8%, 18.2%, 18.4%. Add the Texas Education Agency share of students who are economically disadvantaged (TAPR) as a second record. This would replace the hedge in the opening with a steady, record-based number. Caveat: the district covers more land than the two tracts. |
| H2 | "[Eric: we could not confirm whether the new hospital opened. A Texas health agency licensing record would settle it.]" | Quick check: CMS Hospital General Information (data.cms.gov, dataset xubh-q36u) lists **no hospital in Red River County, Texas** and none in ZIP 75426. The only "Red River" match is Red River Parish, Louisiana. Next: Texas HHSC hospital license search for 3000 W. Main St., plus the Texarkana Gazette (2017) and Texas Observer pieces listed in `sourced/M014.md` for Eric to pull. CMS shows only Medicare-enrolled hospitals, so the state license record is still needed. |
| H3 | "The sources do not say what caused the other two." (bank failures) | FDIC failure records (who took over the deposits, and the type of transaction), FDIC *History of the Eighties*, Vol. 1, chapters on Texas and on farm bank failures, for the regional context. Do not assign a cause to a single bank unless a source does. FDIC Summary of Deposits (1994 to now) for the bank offices and deposits in Clarksville since then. |
| H4 | "The bank failures and the population loss came in the same years, but no source we found ties one to the other." | Keep the hedge. Data can show timing (town population by census, county labor force from BLS LAUS 1990 on, BEA county personal income from 1969) but not cause. Possible addition: BEA farm earnings and oil and gas earnings for the county, 1969-1995, to show whether the farm and energy busts that the Handbook names were visible in the county's income. |
| H5 | "since 2014, no confirmed hospital" | Same as H2. |
| H6 | "Earlier counts are fitted to today's tract lines" and the deep-check note that the tracts fell 17% from 2000 to 2010 "with no boundary change" | Quick check: group quarters were 204 people in 2000 and 189 in 2010 in tract 9505, so the group quarters did not drive the drop. Next: compare 2000 and 2010 occupied homes and people per home (the decompose pattern) and the town's own counts (3,883 to 3,285). |
| H7 | "The survey counts 1,692 people in tract 48387950502, while the 2020 census counted 2,178." | Use 2020 census counts for population everywhere (the El Segundo "one number" rule) and show margins of error on every ACS share. |

## 3. The question only this place raises

**Did the court-ordered fix to Clarksville's segregated public housing last, and who stayed in town as it shrank?**

No other place in the series has a federal court finding about its own housing. The court record gives three points on the same complexes:
- The 1985 opinion's appendix lists the Clarksville sites as 0%, 100% and 100% Black (the date of the HUD data is not stated).
- In 1988 the sites were 33%, 48% and 89% Black (Tarlton Law Library).
- HUD's current Public Housing Developments file shows **College Heights, 96 units, 70% Black, average household income $19,482, 40% of residents 62 or older**, all in tract 9505.01. HUD now reports the units as one project, so a breakdown by site needs another source.

**Test (either answer is worth publishing):**
1. **The complexes then and now.** Put the 1985, 1988 and current shares side by side, and compare them with the town's Black share in each year. Today the town is 46% Black (2020 census), and College Heights is 70%. If the sites converged to the town's share, the order held. If they drifted back, it did not hold.
2. **The blocks around each former site.** Use 2020 census block counts by race (PL 94-171 is available at block level; 210 blocks in 9505.01). Place the three sites by address from the opinion or the HUD file, and compare them with blocks of 1990, 2000 and 2010 where the block lines allow. This shows whether the old sites are still mostly Black and mostly white.
3. **Who left town.** Use census counts by race for the city of Clarksville. Quick pull:
   - White alone: 2,073 (2000), 1,431 (2010), 1,147 (2020). That is a 45% drop.
   - Black alone: 1,638, 1,579, 1,313. That is a 20% drop.
   - So the town went from about 53% white and 42% Black in 2000 to about 40% white and 46% Black in 2020.
   - Next: extend to 1980 and 1990 from NHGIS place tables, the years just before and after the court case.
   - Caveat: the 2020 race question allowed more multiracial answers, so use "alone" counts and note the change.
4. **Who lives in subsidized housing now.** HUD Picture of Subsidized Households, PHA level, for vouchers and public housing: race, age, disability and income from 2000 on. This shows whether federal housing here now mostly houses older and disabled residents.

**What the data cannot show:** it cannot show why families moved or whether the same families stayed, since tract and block counts cannot follow people. It also cannot show whether any one person was sorted by race. That comes only from the court record. Block lines change between censuses, so some comparisons will be approximate.

## 4. Striking numbers and the obvious explanation to rule out

| Number in draft | Obvious explanation | Test |
|---|---|---|
| Life expectancy 71.3, the county's lowest tract (others 76.5-78.7) | **Nursing homes.** Quick check: the 2010 census (SF1 P42, nursing facilities) puts **all 161 of the county's nursing home residents in tract 9505**. The other three tracts have none. Deaths in a nursing home count where the home is. | Estimate how much the homes could lower the tract figure. Use the tract's 85+ population with and without the nursing home residents, and Texas nursing home death rates (or treat the USALEEP 85+ rate as an upper bound). If the gap mostly survives, say so. If it does not, drop "shortest in the county" from the opening. |
| Diabetes 20% vs 12%; high blood pressure 49% vs 34% | Age. PLACES is a model that uses age, sex, race and poverty, so part of the gap is built in by design. | Indirect standardization (El Segundo method): Texas BRFSS rates by age applied to the tracts' adults by age. Say in the methods that PLACES is a model. |
| Poverty 15% | Small sample (the H1 hedge) | SAIPE and TEA, as in H1. |
| Homes vacant 23% | Seasonal homes (hunting and weekend places in the countryside) | Quick check, ACS B25004 2020-2024: in 9505.01 (the town side), all 295 vacant homes are "other vacant," meaning not for rent, not for sale and not seasonal. In 9505.02, 119 of 254 are seasonal. Report the town side as empty homes, and leave the seasonal homes out of the claim. Sample is small, so show the MOE. |
| School enrollment down 64% (1,466 to 522) | Fewer children in the district, or children enrolled elsewhere (transfers to nearby districts, charters, home school) | Compare with the district's child population (ACS school district tables, SAIPE child counts) and the TEA transfer and charter data. Either answer changes the sentence. |
| Town down 42% since 1980 | Annexation or boundary change | Check the city boundary history (TIGER place outlines 1990, 2000, 2010, 2020). The tract series already sits on fixed lines. |

## 5. Pictures the story needs

1. **Locator map with the nearest hospitals.** Show the tracts, the town and US 82, the state inset, and the drive distance to the nearest open emergency rooms: Paris Regional Health in Paris, the Mount Pleasant hospital and the Texarkana hospitals. Name each one only after checking it in the CMS file. Measure the drive distance with a routing service, not a straight line. This is the "measure the distance that matters" picture.
2. **Historical map: the 1920 Sanborn fire insurance map of Clarksville** (Library of Congress, public domain, `loc.gov/item/sanborn08465_007/`). 1920 was the county's peak cotton year. It should show gins, the cotton yard and the compress near the depot. The 1942 edition (`sanborn08465_009`) could be a before-and-after of the same blocks. Check what the sheets actually show before planning the image.
3. **Court record as an image.** The appendix table from the 1985 opinion (Tarlton PDF, a public court record) listing the Clarksville sites by race. Show a crop with the source.
4. **Photos.** Wikimedia Commons has a June 2018 set of Clarksville photos, including the Red River County Courthouse (for example, "Clarksville June 2018 32 (Red River County Courthouse).jpg"). Check the license and author on each file page. Look for a photo of the former hospital building at 3000 W. Main and of downtown storefronts. HUD or Texas Historical Commission images of College Heights only if the license is clear.
5. **Drop** the stand-alone county life expectancy bar chart (see section 7).

## 6. Health access and policy thread

- **Coverage.** Pull ACS B27010 and C27007 for the two tracts and the county: uninsured and Medicaid by age. Then compare with the five city neighborhoods' table (`insurance_five_cities.csv`) to keep the series' expansion thread going.
- **Texas rules.** Texas did not expand Medicaid. Adults under 65 without children generally cannot get Medicaid at any income, and the parent limit is very low. Check the current limits and their date on KFF. The 2027 work rules apply only to expansion adults, so they barely touch Texas. Say that plainly, as El Segundo did.
- **Who pays when there is no hospital.** Look up the Texas County Indigent Health Care Program (HHSC). Counties without a hospital district must cover care for some very low-income residents. Check whether Red River County runs it, its income limit, and what it spent, from HHSC annual reports. Also check whether the county has a hospital district.
- **The closed hospital.** ETMC cited low ER use and Medicare and Medicaid payment cuts (KETR). For context, pull the Sheps Center count of Texas rural hospital closures since 2005, and check where Texas ranks. Published studies link Medicaid expansion with fewer rural hospital closures (for example, Lindrooth et al., *Health Affairs*, 2018). Cite such a study for what it found, and do not say the non-expansion closed this hospital.
- **Where people go now.** Show the drive distance to the nearest ER on the locator map. Check whether the county has EMS run-time records, and whether there is a rural health clinic or federally qualified health center in Clarksville (HRSA data warehouse).
- **Optional, lower value:** county death rates before and after 2014 (CDC WONDER) against similar rural Texas counties. The numbers are small (about 11,600 people), and the result could easily be read as cause. Only show it if the comparison is clean, and either way say it cannot show cause.

## 7. Template parts to drop or change

- **Chart 03 (low income plus vacancy).** This is the series template. Keep the 200% line only if SAIPE does not replace it. Drop the vacancy line, and use the vacancy status split in text instead.
- **Chart 04 (county life expectancy bar: county, Texas, U.S.).** This is template, and it is county-wide. Replace it with the county's four tracts side by side, plus the nursing home check.
- **Chart 01b (county population 1900-2020).** Keep it, but be aware it looks like Clarksdale's cotton-county chart. Let the 1920 Sanborn map carry the cotton era, and do not add a cotton bales or tenancy chart, which is Clarksdale's story.
- **"What has changed" closing.** It restates the post. Replace it with the health access and policy thread (section 6), the way El Segundo and Flint close.
- **Key measures table.** This is the series standard, so keep it. Change the poverty row note once SAIPE is in.

## Proposed analyses, ranked by value

1. **Poverty reality check (SAIPE plus TEA), fixing the opening hedge.** This is cheap and already pulled in part. It changes how the post opens.
2. **Housing then and now, and who left town by race (the unique question, section 3).** This is the strongest new finding available for this place.
3. **Hospital: is there one now, the distance to the nearest ER, coverage and the Texas indigent care rules.** This settles the bracket and gives the post its closing section.
4. **Life expectancy nursing home check.** This protects the opening claim.
5. **Locator map with ER distances and the 1920 Sanborn map.**
6. **Banks: what FDIC records say and what remains (Summary of Deposits).**
7. **School enrollment against child population.**
8. **Diabetes and blood pressure age check.**

Recommended order: 1, 4 and 2 first (they decide what the opening and spine say), then 3 and 5, then 6-8 if time allows before the publish date.
