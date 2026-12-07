# Independent tie-out: Helena "Fewer schools and fewer police officers"

Code in `code/`, downloads in `raw/`, item-by-item results in `results.csv`, series in `my_schools_by_year.csv`, `my_schools_list.csv`, `my_police_by_year.csv`.

## Differences

No number in the section, the two alt texts, the two charts or the method bullets differs from my recomputation.

Police numbers carry a caveat: the FBI CDE API (DEMO_KEY) returned HTTP 429 (retry-after about 25,000 seconds), so the police series was computed from copies of the cached files in `data/raw/fbi_pe/` with my own code. They are **not independently downloaded**. Within those files, the numbers are internally consistent (officers + civilians over listed population equals the FBI's own rate field every year).

## Wording notes

1. **Chart 10 title starts at a one-year peak.** "Police officers fell from 40 in 2009 to 11 in 2024." 2009 (40) is the highest year in the whole 1985-2024 series; 2008 was 30 and 2010 was 29. The same is true of the body sentence "reported 40 officers in 2009." A fairer start: "about 30 a year from 2006 to 2012" (range 29-40), or compare averages.
2. **"The police chief fired four patrol officers."** WREG says the officers "were fired" and quotes Chief Vincent Bell, but does not say who fired them; the ASP release says the department terminated them. Safer: "the department fired four patrol officers."
3. **Lake View quote and date.** The EOA entry places the consolidation sentence after the 2006 legislation and 2007 special masters' report, so a reader of the source could think it happened after 2007. CCD (Lake View schools under the Barton-Lexa district from fall 2004) and Wikipedia both support July 1, 2004. The post is right; just be aware the quote, out of order, says "final series of reforms."
4. **"KIPP Delta ... had 869 students in 2023."** 869 is the Helena (Phillips County) schools only. KIPP Delta as a whole had 1,307 in fall 2023 (Blytheville schools add 438). Suggest "869 students in its Helena schools."
5. **"Last listed in federal school records."** Elaine High is still listed in fall 2006 (2006-07) with closed status and no enrollment; the elementary is listed as closed in fall 2009. The last year *with students* is what matches 2005-06 and 2008-09. Suggest "last reported students for ..."
6. **"Nine schools" in 1986** includes Jefferson Kindergarten, a kindergarten-only building. Fine as stated, but "nine schools" counts buildings by NCES ID; two later drops (2012, 2017) involve re-IDs, as the method bullet notes.
7. **Officers vs. staff.** The body says "full-time officers"; the chart and method say "full-time sworn officers." Civilians are excluded correctly. The WREG "seven patrol officers" and the FBI's 11 officers measure different things (patrol only vs. all sworn incl. chief and supervisors) and different dates; the post does not set them against each other, which is good.
8. **Rate comparison.** "About 2 in the 1990s" is right for 1990-1999 (1.63-2.29). The rate uses the FBI's listed population, which the method bullet says. No causal claim is made about crime or the firings; I found none implied.
9. **2006 code switch** (police): 2006 comes from AR0540200 (pop 13,718), 2007 on from AR0540100. The chart groups 2006 with the merged department, consistent with the Jan 1, 2006 merger. OK.

## Not in the post, but in DATASETS.md

- DATASETS says "Elaine's department and the county sheriff are not included," which implies AR0540300 is Elaine. AR0540300's FBI population in 2010 is 1,186, which equals the 2010 census count for **Marvell** (Elaine was 636). AR0540300 appears to be Marvell, not Elaine. Not used in the post; fix the note if it refers to that code.

## What matched

- Schools (independently downloaded, 38 years of the Arkansas CCD directory): 7,641 (1986), 2,698 (2023), -64.7%; 1990-2020 enrollment -55.1%; HWH district 4,759 in 9 schools to 977 in 2; KIPP 69 in 2002, peak 1,009 in 2015, 869 in 2023; Elaine High last with students 2005-06, Lucilia Wood Elem 2008-09; Marvell-only since 2009. Pre-2002 five-district rule: I found no schools in Phillips County towns outside those districts in any year. Chart 09 lines and labels match.
- County population (Census): 2020 16,568 (API), 1990 28,838 census count (Census CO-99-8 file shows revised base 28,830); -42.5% either way.
- Census places: 2000 Helena 6,323, West Helena 8,689; 2010 Helena-West Helena 12,282 (API) equal FBI listed populations.
- Police (from cached files): every number in the body, alt text and chart.
- Sources: EOA Elaine (2006), EOA Helena-West Helena (2005 vote, Jan 1, 2006), EOA Lake View quote verbatim and 1992 suit, Wikipedia July 1, 2004, WREG Feb 7, 2024 (four patrolmen, seven patrol officers), ASP Feb 16, 2024 (department requested, use of force, Dec 19, 2023).

## Could not check

- FBI police employee data from the API (rate-limited). A second attempt via the CDE web app endpoints was blocked by the tool permission system, so I did not pursue it.
- Agency names for AR0540100/AR0540200 from an official FBI source: none found by search; identity rests on the population match.
- 1990 county count via the Census API (no 1990 endpoint); used the Census Bureau CO-99-8 text file instead.
