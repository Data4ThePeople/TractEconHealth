# Independent tie-out: Pine Ridge 2b edits (2026-12-09)

Code and outputs: `analysis/spotlight/independent/pineridge/edits2b/` (acs.py, nhgis_poverty.py, farms_and_interest.py, usda_pineridge_rows.txt, raw_usda/AMINDIAN.csv).

## Differences found

1. **Opinion section, "roughly $106 million awarded."** $17.1 million plus 5% simple interest for 103 years (1877-1980) = **$105.2 million**. PBS NewsHour 2011 (linked in the post) calls the 1980 award **$105 million**. The Supreme Court opinion gives no total figure. Suggest "about $105 million."
2. **The opinion does not say "simple interest."** The Cornell text says only "an award of interest, at the annual rate of 5%, on the principal sum of $17.1 million, dating from 1877." Footnote 16 gives the Indian Claims Commission's $17.1 million value (Feb. 28, 1877) plus $450,000 for gold, less offsets. It gives no interest total. The opinion mentions simple vs. compound interest only in the Cherokee precedent. The $105 million figure only works with simple interest, so the claim holds by arithmetic, but the linked opinion does not state it.
3. **Chart 08 CSV, 1990 below poverty = 59.5.** My figure is 59.45%, so the post's 59% and the alt text are right. The CSV's one-decimal 59.5 would round to 60% if anyone works from it.

## Matches

- **Jobs (C24050, ACS 2024 5-year, pulled fresh, tracts summed):** 316/3,513 = 9.0% in agriculture, forestry, fishing, hunting and mining (U.S. 1.56%, "about 2%" OK); 1,688/3,513 = 48.0% in education, health care and social assistance.
- **USDA (fresh download, byte-identical to data/raw/pineridge/amindian2022.csv):** 271 farms, 158 Native. Farms 58.3%; reservation acres on farm 997,657/1,178,218 = 84.7%; sales $28,234k/$73,059k = 38.6%. Cropland 5.6% vs 21.5%. Crops $0.91 vs $24.55 per acre. Livestock $22.84 vs $69.71. Beef cows 20.3 vs 52.4 per 1,000 acres. Livestock is 83% of all sales ("most sales from livestock" OK).
- **Poverty 2020-2024 (C17002 and B17001):** 54.73% below 100%; 78.77% below 200%; U.S. 28.25%. All match (55%, 79%, 28%).
- **Poverty 2008-2012:** The 2020-to-2010 tract relationship file (Census rel2020, SD) shows the three 2020 Oglala Lakota tracts formed from 2010 tracts 46113940500, 940800 and 940900 (all of then-Shannon County). 46071941200 and 46007941200 are unchanged (99.99%+ of land in the same 2010 tract; slivers under 0.01%). Summed ACS 2012 5-year: below 100% 46.67% (C17002 and B17001 agree), below 200% 73.52%, U.S. below 200% 33.56%. These match the 47%, 74% and 33.6 in the CSV.
- **1990 and 2000:** Recomputed from the project's local NHGIS C20 nominal tract extract (`data/raw/nhgis/extract_c20/nhgis0011`). These are not freshly pulled from IPUMS. NHGIS 1990 and 2000 to 2010 crosswalks (wt_pop) put them on the same five 2010 tracts. Results: 1990 59.45% / 84.12%; 2000 51.27% / 77.08%. U.S. below 200%: 30.96% (1990), 29.65% (2000). All match. The U.S. range across the four points is 28.2-33.6%, so "between 28% and 34%" is OK.
- **Compound interest:** 17.1M x 1.05^103 = $2.603 billion; "about $2.6 billion" is OK.
- **Life expectancy:** The CHR 2026 supplement, v147_rawvalue, gives 58.37 (46102), 77.42 (46000) and 77.55 (00000). These round to 58.4, 77.4 and 77.6, all from one column of one file. The file has no year field, so the 2021-2023 period comes from CHR documentation, which I did not re-check. The gap 77.55 - 58.37 = 19.18, so "19.2" is OK.
- **Quotes (all fetched):**
  - Two Bulls, PBS Aug. 24, 2011: the quoted words are verbatim. "The Sioux never wanted the money because the land was never for sale" is on the page. "More than a billion dollars" is on the page.
  - ICT Oct. 13, 2023: Ben Fenner, a lawyer for the tribe, said "there hasn't been any real movement on the substantive order of the court." The post's excerpt is verbatim.
  - Interior, March 19, 2014: both phrases are verbatim ("highly-fractionated ... Indian Country"; "often lie idle").
  - GAO-19-464: "Most tribal lands only can be used as loan collateral in certain circumstances or with federal permission." The post's paraphrase is faithful.
  - HCN, Sept. 2009, Pine Ridge: the federal grazing program "leases land to mostly non-Native ranchers." The post's "often" is a fair paraphrase.
  - SD Searchlight via Yahoo, Oct. 22, 2025: $31.1M requested for FY2025; $4.2M offered, "the same amount offered in fiscal year 2024"; "For the third time since 2022" the tribe sued, filed "last week" (October 2025); about 150 officers in the 1990s and about 30 today. All match.
- **Text consistency:** No references to 01d, 02b, births, overdose or hired labor in POST.md. Every chart image exists, has a .meta.json, and its title equals the #### heading above it (9 of 9). The chart 08 alt text in the post is identical to the meta alt.

## Not checked

- Fresh IPUMS NHGIS pull for 1990/2000. I used the project's raw extract and crosswalks instead.
- CHR's year span for v147. It is not in the file.
- Unreferenced files still in images/ (01-map.png, 02-population.png, 03-low-income-vacancy.png).
