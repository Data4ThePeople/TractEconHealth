# Independent tie-out: posts/spotlight-pine-ridge/POST_v2.md

Run Dec. 8, 2026. Everything was recomputed from fresh downloads in `raw/` using the scripts in `scripts/`. I did not read the author's scripts, CSVs or TIEOUT.md. Outputs are in `c*_out.txt`; source text is in `raw/sources/txt/`.

## Summary

| # | Area | Result |
|---|------|--------|
| 1 | USDA farms (all numbers in the section and chart 05 alt text) | PASS (all 15 numbers) |
| 2 | Population estimates components (averages, % changes, "all but two", 13,671/13,360, 02b alt text) | PASS (one note) |
| 3 | County census counts 1920-2020 (01b alt text) | PASS |
| 4a | ACS key-measures table and B27010 uninsured with MOE | PASS |
| 4b | CDC PLACES tract values (40/22/40/25) | PASS |
| 4c | PLACES U.S. values (20/12/34/17) | PASS as a tract-weighted average; 2 of 4 differ from PLACES' own U.S. row (note) |
| 4d | CHR life expectancy 58.4 / 77.4 / 77.6, 2021-2023, gap 19.2 | PASS |
| 4e | USALEEP "about 21%" | PASS (2020 census counts) |
| 5 | SD DSS Medicaid (7,998, 55%, 60%, 14%, 16%, July 1, 2023, quote) | PASS (quote is cut off mid-sentence) |
| 6 | Quotes and sourced facts | Mostly PASS; 1 FAIL (gunnery-range gap), several citation and wording notes |
| 7 | Pine Ridge to Rapid City ~80 miles | PASS (79.5 miles) |

## 1. Farms (USDA 2022 Census of Agriculture, AMINDIAN.csv, Pine Ridge rows)

| Post | Computed |
|---|---|
| 271 farms; 158 Native, 58% | 271; 158; 58.3% |
| 85% of reservation acres in farms | 997,657 / 1,178,218 = 84.7% |
| 39% of sales, $28.2M of $73.1M | 38.6%; $28.234M of $73.059M |
| 8% of crop sales | 1,078 / 12,751 = 8.5% |
| 45% of livestock sales (alt text) | 27,156 / 60,309 = 45.0% |
| Most sales from livestock | 82.5% |
| About a tenth of land in farms is cropland | 168,551 / 1,664,345 = 10.1% |
| Native-run farms: 84% of their land on the reservation | 83.9% |
| Other farms: 38% | 38.0% |
| $94 / $24 sales per acre | $94.26 / $23.75 |
| $1.2M hired labor, Native-run | $1.220M |

Could not check: the USDA definition of the "Native" column. The CSV does not define it, and the NASS index page for the reservation tables returned 404. The post body says "at least one American Indian producer"; the method bullet says "American Indian or Alaska Native." That is consistent, but I could not confirm the USDA wording.

## 2. Births, deaths and moves (co-est2009 46113; co-est2020 and co-est2024 46102)

- 2001-2009 averages: births 376.0, deaths 122.6, net migration -116.3. Post: 376, 123, 116. PASS.
- 2021-2024 averages: births 243.0, deaths 203.0, net migration -111.8. Post: 243, 203, 112. PASS.
- Births -35.4% (post 35%). Deaths +65.6% (post 66%). PASS.
- Net migration was zero or above in 2 of 23 years in the series: 2002 (+77) and 2011 (+25). PASS.
- V2024 ESTIMATESBASE2020 = 13,671, POPESTIMATE2024 = 13,360. PASS.
- 02b alt text: births 335 (2001), 410/408 (2006/2007), 250 (2024); deaths 114 (2001), 222 (2021), 193 (2024). PASS.
- Note: "every year but two since 2001" covers 23 years, not 24. The year July 2009 to June 2010 is in no vintage file used: V2009 ends June 2009, and V2020's 2010 column is the partial April-June 2010. The result holds for the years the series has.

## 3. County census counts

NBER cencounts, 46113: 1920 2,003; 1930 4,058; 1940 5,366; 1950 5,669; 1960 6,000; 1970 8,198; 1980 11,323; 1990 9,902. Census API: 2000 12,466; 2010 13,586; 2020 13,672 (46102). The alt text (2,003; about 11,300; about 9,900; 13,672) all PASS. Bennett County (46007): 1910 96, 1930 4,590, which matches the post. The post gives no link for those two numbers; the paragraph cites only the court cases.

## 4. ACS 2020-2024 5-year (five tracts summed; all five tracts returned, and the county has only these three tracts)

| Measure (table) | Five tracts | U.S. | Post |
|---|---|---|---|
| Median HH income (B19001, linear interpolation) | $38,678 (Pareto $38,586) | $80,734 (B19013) | $38,700 / $80,700 PASS |
| Poverty (B17001 002/001) | 54.7% +/-7.2 | 12.5% | 55% / 12% PASS |
| Unemployment (B23025 005/003) | 15.4% +/-5.1 | 5.2% | 15% / 5% PASS |
| SNAP households (B22003 002/001) | 42.2% +/-6.6 | 12.1% | 42% / 12% PASS |
| Vacant (B25002 003/001) | 16.1% +/-3.8 | 10.1% | 16% / 10% PASS |
| Uninsured 19-64 (B27010 (033+050)/(018+034)) | 55.7% +/-5.2 | 11.75% (SD 12.48%) | 56%, +/- about 5; SD and U.S. 12% PASS |
| Population (B01003) | 17,335 | | about 17,300 PASS |

PLACES 2025 release (data year 2023), crude prevalence, weighted by tract adults 18+: fair or poor health 39.6%, diabetes 21.6%, high blood pressure 39.5%, frequent mental distress 25.3%. Post: 40, 22, 40, 25. PASS.

PLACES U.S.: a tract-weighted average of all 78,815 U.S. tracts gives 20.2 / 12.0 / 34.1 / 16.8, which matches the post's 20 / 12 / 34 / 17. PLACES' own U.S. row (county file, crude, 2023) gives 19.2 / 12.0 / 34.4 / 15.6, so fair or poor health would be 19% and mental distress 16%. This is a method choice, not an error. The method note says only the Pine Ridge value is weighted by tract and does not say how the U.S. value was built.

County Health Rankings (Supplemental Release, March 2026, v147; the codebook gives 2021-2023): Oglala Lakota County 58.37, South Dakota 77.42, U.S. 77.55. Gap 19.18. PASS. Note: this file is CHR's March 2026 supplemental release, not an annual "2026" release. Its download page lists the 2025 release as the latest annual one.

USALEEP: estimates exist only for 2010 tracts Bennett 9412 and Jackson 9412; the Oglala Lakota tracts have none. Their 2020 census population is 1,861 + 1,794 = 3,655 of 17,327 (21.1%). PASS. ACS 2020-2024 counts would give 22.2%.

## 5. SD DSS Medicaid reports

- SFY2024 Appendix A: Oglala Lakota 7,409 / 13,434 = 55.2%. Statewide text: "14% of the population was enrolled for Medicaid in SFY 2024." PASS.
- SFY2025: 7,998 / 13,360 = 59.9%. Statewide 16%. PASS.
- "Medicaid expansion was implemented on July 1st 2023 in accordance with Constitutional Amendment D" (both reports). PASS.
- Quote: the words are verbatim, but the source sentence goes on: "...South Dakota Medicaid serves as the safety net for this population and for enrolled individuals will cover and..." The post closes the quote with a period where the source continues.

## 6. Sources and quotes

PASS (verbatim or matching):
- 1851 treaty (Kappler): Sept. 17, 1851; nations "recognize and acknowledge ... as their respective territories"; U.S. right "to establish roads, military and other posts"; footnote "changing the annuity in Article 7 from fifty to ten years". $50,000 is "fifty thousand dollars per annum".
- 1868 treaty (archives.gov): April 29, 1868; "for the absolute and undisturbed use and occupation"; Art. XII "at least three fourths of all the adult male Indians"; Art. XIII quote verbatim, but the source sentence continues ", as herein contemplated, and that such appropriations..."; Art. IX: after ten years, withdrawal and "ten thousand dollars per annum ... education". Note: archives.gov writes "three fourths" without a hyphen; the post does not quote it.
- Rosebud v. Kneip: "some 25 million acres"; "approximately one-half was 'restored to the public domain'"; "six separate reservations were carved out of the remainder." Also "approximately 7.5 million acres" for the Black Hills (see the citation note below).
- U.S. v. Sioux Nation: "signed by only 10% of the adult male Sioux population"; Act of February 28, 1877; "award of interest, at the annual rate of 5%, on the principal sum of $17.1 million, dating from 1877"; affirmed.
- Putnam (8th Cir., Oct. 14, 1957): treats the Bennett County allotments as within the Pine Ridge Reservation; Act of May 27, 1910 (surplus and unallotted lands in Bennett County); Pine Ridge "created by the Act of Congress of March 2, 1889."
- Cook v. Parkinson (8th Cir., decided Oct. 29, 1975): "pursuant to the Act of 1910 Bennett County was not only opened to settlement but in our view was removed by cession from the Pine Ridge Indian Reservation." It is the same court as Putnam.
- IBIA 39 IBIA 301 (April 8, 2004): "The parties do not dispute that the Pine Ridge Reservation was judicially diminished and that Bennett County was removed from the reservation." The quoted words are verbatim.
- Wounded Knee (EGP): Dec. 29, 1890; "more than 250, and possibly as many as 300"; "the Seventh Cavalry lost twenty-five men." Wounded Knee is in Oglala Lakota County, which is all in the five tracts.
- NPS: 341,726 acres; "125 families were relocated from their farms and ranches in the 1940s."
- Meadows (Fall 2023): 1942; 341,726; 1968: 202,357 acres returned to the Oglala Lakota Nation and 136,882 acres made Badlands National Monument.
- Fixico (EGP): 1952 to 1973, "an estimated 100,000"; the source lists Chicago, Los Angeles, Seattle and Denver among other cities; Rapid City "10,000 to 12,000, mainly Lakotas", in the late 1990s.
- Census 2022 release: AIAN alone or in combination on reservations, undercount "5.64%".
- Census glossary: quote verbatim.
- USCCR Broken Promises: "Native American health care has been chronically underfunded"; $2,834 vs $9,990 (2016) and $3,332 vs $9,207 (2017), on printed pp. 66-67 (PDF pp. 78-79). (9,990 - 2,834) / 9,990 = 71.6%, so "about 72% less" holds.
- PL 119-21: sec. 71119 heading "Requirement for States to Establish Medicaid Community Engagement Requirements for Certain Individuals"; "specified excluded individual" (II) lists Indian or Urban Indian (IHCIA sec. 4(13), (28)), California Indian (sec. 809(a)), and anyone "determined eligible as an Indian for the Indian Health Service." Sec. 10102 "Modifications to SNAP Work Requirements for Able-Bodied Adults" adds exceptions (F) Indian or Urban Indian and (G) California Indian.
- Life expectancy: ICT gives Oglala Lakota 66.8 (2014, lowest in the country) and 61.3 (1980). JAMA (PMC5543324) gives the U.S. at 73.8 (1980) and 79.1 (2014). Gaps of 12.5 and 12.3 years make "about 12 years at both ends" correct. JAMA itself does not name the county in its text; only the "Dakotas" are named as lowest.
- data.gov link title: "Tribal Lands Ceded to the United States (Feature Layer)". PASS.

## 7. Distance

2020 Gazetteer internal points: Pine Ridge CDP to Rapid City city = 79.5 miles (haversine). PASS.

## Full list of differences and flags

1. **FAIL: gunnery range gap.** The post says "Those two figures add up to less than the land taken, and the sources we read do not explain the gap." The gap is 341,726 - 202,357 - 136,882 = 2,487 acres. The cited Meadows article explains it: "In 1978, all remaining badland Bombing Range lands were declared excess except for 2,486 acres on Bouquet Table, formally known as the Impact Area and renamed the Air Force Retained Area or Badlands Gunnery Range." Its photo caption adds "The U.S. Air Force still owns 2,500 acres." So the gap is the land the Air Force kept.
2. **Citation: 7.5 million acres.** It is cited to U.S. v. Sioux Nation, which does not give the acreage. Rosebud v. Kneip (cited elsewhere in the post) has "approximately 7.5 million acres."
3. **Citation: "Starting in 1942."** It is cited to NPS, which says "the early 1940s" and does not give 1942. Meadows has 1942.
4. **Wording: 341,726 acres "of the reservation."** NPS says the 341,726 acres included "337 acres from then Badlands National Monument." This is very small; the post could say "on" or "including" instead.
5. **Citation: 16 U.S.C. 441m** does not give the 202,357 or 136,882 acreages; it covers former owners' purchase rights under the Aug. 8, 1968 law. The acreages come from Meadows. The joint citation is fine, but 441m alone does not support the numbers.
6. **Quotes cut off mid-sentence.** Art. XIII and the SD DSS sentence both continue in the source after the point where the post closes the quote with a period. The words are verbatim.
7. **IBIA paraphrase.** The post says the parties "agreed"; the source says the parties "do not dispute." Close, but the source wording is not "agreed."
8. **Over-certainty: "More than half of the people in these tracts live below the poverty line."** The estimate is 54.7% with a 90% MOE of +/-7.2 (range 47.5% to 61.9%), so "more than half" is not certain. The uninsured share (55.7% +/- 5.2) is stated with its MOE; poverty is not.
9. **Unsupported speculation: "The dip in 1990 may be a counting problem rather than a real loss."** The 5.64% undercount figure is for 2020. None of the cited sources addresses the 1990 count. The "may" hedges it, but nothing supports it.
10. **Implied causation: "the land that is left provides little paid work. That shapes who stays."** The only figure behind it is $1.2M in hired labor for Native-run farms (all farms: $3.1M). No source links farm work to who stays or leaves. Also "For the people who stay, much depends on the second promise" is an unsupported framing claim. (The funding and life expectancy sentence is properly hedged.)
11. **Map alt text: "one small tract near Allen is left out."** In the 2020 Census relationship file, the tracts inside the Pine Ridge Reservation (AIANNH 2810) are the five in the post, plus Bennett County tract 9410 (all 23 sq km inside; 1,520 people in 2020; it holds the city of Martin, about 12 miles from Allen), plus a 2 sq km sliver of Sheridan County, Nebraska tract 31161951700. "Near Allen" is loose; "around Martin" would be more exact. The "How we built this" area bullet says all five tracts are on the reservation, which is true, but it does not say the Martin tract is left out. The five tracts hold 99.8% of the reservation's land area, so "nearly all" holds.
12. **Note: "every year but two since 2001"** covers 23 observed years. July 2009 to June 2010 is not in any of the vintage files used.
13. **Note: undercount group.** The source group is "American Indian or Alaska Native alone or in combination" living on reservations. The post says "American Indian people living on reservations."
14. **Note: PLACES U.S. comparison.** The post's 20% (fair or poor health) and 17% (mental distress) match a tract-weighted U.S. average. PLACES' published U.S. crude values are 19.2% and 15.6%. The method should say which was used.
15. **Wording (judgment): "Within nine years, Congress began to take back the land."** "Take back" suggests the land was the United States' to reclaim. The sources describe a taking (Sioux Nation) and removal or restoration to the public domain (Kneip).
16. **Note: JAMA vs ICT.** The 61.3 / 66.8 county values and "lowest in 2014" come from ICT, which drew on the IHME spreadsheets. The JAMA article supplies the U.S. 73.8 / 79.1 values. Both are cited together, which is fine.

## Could not check

- The USDA definition of the "Native" column in AMINDIAN.csv. It is not in the file, and the NASS reservations index page returned 404.
- Map geometry (Badlands National Park partly inside the reservation; the Royce areas in the 01c map). I did not rebuild these in GIS. Meadows and NPS do describe former range land becoming the monument.
- The CHR measure page for life expectancy (403). The data years were confirmed from the CHR supplemental codebook PDF instead.
