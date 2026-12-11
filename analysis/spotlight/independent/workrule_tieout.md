# Independent tie-out: Medicaid work rule memo

December 11, 2026. A fresh agent pulled all data again and wrote its own code. It read only the method in `DATASETS.md` ("Medicaid work rule: high-unemployment exception vs. share without a job") and the claims in `analysis/workrule/findings.md`. It did not open the project's scripts, `analysis/` outputs or `data/`. The code and raw pulls are outside the repo, in `~/.claude/jobs/7509953d/tmp/indep_workrule/`.

## Sources pulled

- BLS LAUS county rates. The flat file `download.bls.gov/pub/time.series/la/la.data.64.County` returned **403 (blocked)**, so it was not used. The same rates came from the BLS API v2 (series `LAUCN<fips>0000000003`, 2025-2026), one call per 50 counties. October 2025 is "-" (lapse in appropriations) for every series.
- BLS API v2, LNU04000000.
- Census API, ACS 2020-2024 5-year: C18120, C27007, B23001 (county and U.S.). Cells were picked by label: C18120_001 "Total", C18120_003 "In the labor force: Employed"; C27007_007 and _017 "19 to 64 years: With Medicaid/means-tested public coverage"; B23001 the 18 sex-by-age cells from "20 and 21 years" to "62 to 64 years".
- KFF state indicator page: 41 adopted (including DC); not adopted: AL, FL, GA, KS, MS, SC, TN, TX, WI, WY. The KFF status page (Nov. 6, 2026) gives 41 and 10 but lists the states only in an image.

## Method used

Simple mean of the 11 monthly rates, Feb 2025 to Jan 2026, without October. Pass at or above min(8, 1.5 x national), full precision. No-job share = 1 - employed / total (C18120). Margin of a ratio uses the Census proportion formula (ratio formula if the term under the root is negative). Margins of sums use the root of summed squares, with Census sentinel margins (negative codes for controlled cells) set to 0. Kalawao County, HI has no BLS series and Puerto Rico is dropped: 3,143 counties, 2,173 in expansion states.

## Results

| Claim | Memo | Independent | Match |
|---|---|---|---|
| National unemployment, Feb 2025-Jan 2026 (11 months) | 4.32% | 4.3182% | Yes |
| Unemployment cut-off | 6.48% | 6.4773% | Yes |
| National no-job share (C18120) | 25.7% | 25.749% | Yes |
| No-job cut-off (150%) | 38.6% | 38.6235% | Yes |
| 8% arm scaled to no-job share | 47.6% | 47.70% | Yes (47.7 vs 47.6 is rounding of 8/4.32 = 1.85; does not affect the cut-off) |
| Expansion states | 40 + DC | 40 + DC, same 10 non-expansion states | Yes |
| Counties in scope / expansion | 3,143 / 2,173 | 3,143 / 2,173 | Yes |
| (a) Pass unemployment test | 121 in 24 states | 121 in 24 states | Yes |
| (a) People 20-64 / Medicaid 19-64 | 5,414,103 (±9,112) / 1,773,640 (±10,089) | same | Yes |
| (b) No-job only | 114 in 19 states | 114 in 19 states | Yes |
| (b) People 20-64 | 1,084,915 (±4,531) | 1,084,915 (±4,531) | Yes |
| (b) Medicaid 19-64 | 351,397 (±3,892) | 351,397 (±3,892) | Yes |
| (b) Adults 18-64 without a job | about 476,000 | 476,445 | Yes |
| Reverse (unemployment only) | 78 in 17 states | 78 in 17 states; 4,882,793 / 1,576,285 | Yes |
| Both | 43 in 16 states | 43 in 16 states; 531,310 / 197,355 | Yes |
| No-job only by state | KY 23, VA 13, WV 13, AR 12, LA 11, SD 8 | KY 23, VA 13, WV 13, AR 12, LA 11, SD 8 (rest also match the state table: MO 7, NM 6, MT 4, CO 3, OK 3, IL 2, NC 2, ND 2, AZ/CA/NV/OH/UT 1) | Yes |
| Unemployment pass and reverse by state | state table | all 24 and 17 state counts match | Yes |
| Owsley County, KY (21189) | 5.6%; 57.7% ±8.2; 1,333 Medicaid; 2,318 people 20-64 | 5.564%; 57.74% ±8.17; 1,333; 2,318 | Yes |
| Margin crosses 38.6% | 69 of 114 (45 fully above) | 69 of 114 (45 fully above) | Yes |
| Check with GA and WI | 123 in 25 states; (b) 127, 1,162,405, 363,498 | same | Yes |
| Bronx | 7.1%, 37.4% | 7.12%, 37.42% | Yes |

## Differences

None in the numbers checked.

## Notes (not errors)

1. The BLS flat-file site blocked this agent (403). The API serves the same one-decimal monthly rates, so the result should not depend on which route is used, but the flat file itself was not checked.
2. Several counties sit close to a cut-off, so precision matters. Whitley County, KY has a no-job share of 38.6230%, just under the 38.6235% cut-off; with the cut-off rounded to 38.6% it would pass. On the unemployment side, Lincoln County, MT averages 6.4818% (passes) and Monroe County, OH and Tehama County, CA 6.4636% (fail). The memo's rule of comparing at full precision is what makes the counts match.
3. The 8% arm figure in the memo (47.6%) uses the rounded ratio 1.85; at full precision it is 47.7%. Either way 150% is the lesser.
