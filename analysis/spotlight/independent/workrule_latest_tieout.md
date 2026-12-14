# Independent tie-out: Medicaid work rule memo, latest 12-month window

December 14, 2026. Fresh agent. Read only the DATASETS.md work-rule section and `analysis/workrule/findings.md`. Did not open the project's scripts, data, dist, or any CSV/JSON under `analysis/workrule/` or `posts/`. Raw data pulled again and recomputed with new code (kept outside the repo, in the job's tmp folder `indep_latest/`).

## Sources pulled

- BLS API v2, county LAUS series `LAUCN{fips}0000000003` (not seasonally adjusted) and `LNU04000000`, 2025-2026, pulled December 14, 2026. 3,143 county series returned 12 of 12 months for Nov 2025 to Oct 2026. Only `LAUCN150050000000003` (Kalawao, HI) does not exist. October 2025 is missing for every county (11 months in KFF's window).
- Census API, ACS 2024 5-year: C18120_001/003 (E and M), C27007_007/017, and the 18 B23001 sex-by-age totals for ages 20-64 (selected by label). Cell labels checked.
- Expansion states: all states except AL, FL, GA, KS, MS, SC, TN, TX, WI, WY. Puerto Rico dropped; Connecticut planning regions kept.

## Result: every checked number matches. No differences found.

| Claim | Memo | Recomputed (full precision) | Match |
|---|---|---|---|
| National rate, Nov 2025-Oct 2026 | 4.27% | 4.266667 (sum of 12 months = 51.2) | Yes |
| Unemployment cut-off | 6.40% | 6.400000 (1.5x; lower than 8) | Yes |
| National rate, KFF window | 4.32% | 4.318182 (11 months) | Yes |
| Cut-off, KFF window | 6.48% | 6.477273 | Yes |
| National no-job share (C18120) | 25.7% | 25.748986% | Yes |
| No-job cut-off | 38.6% | 38.623479% | Yes |
| 8% arm, scaled | 48.3% (47.7% KFF) | 48.279349% (47.703385%) | Yes |
| Points above national | 2.1 / 2.2 / 12.9 | 2.133 / 2.159 / 12.874 | Yes |
| 8 / national rate | 187.5% | 187.5% | Yes |
| Break-even national rate | 5.33% | 5.333 | Yes |
| Whitley County, KY just under | 38.6230% vs 38.6235% | 38.62297% vs 38.62348% | Yes |
| Counties in study / expansion | 3,143 / 2,173 in 41 | 3,143 / 2,173 in 41 | Yes |
| (a) Unemployment test | 114 in 24 states; 4,450,065 (±8,274); 1,530,955 (±9,294) | same | Yes |
| (b) No-job only | 118 in 18; 1,083,538 (±4,584); 343,198 (±3,884) | same | Yes |
| Reverse (unemployment only) | 75 in 19; 3,917,378; 1,325,401 | same | Yes |
| Both | 39 in 14; 532,687; 205,554 | same | Yes |
| Either | 232 in 29; 5,533,603 (±9,458); 1,874,153 (±10,073) | same | Yes |
| Shares of expansion states | 10.7% / 3.9% / 7.3% | 10.68% / 3.93% / 7.34% | Yes |
| With GA and WI, either | 247; 31 states; 5,618,553; 1,886,761 | same | Yes |
| KFF window, expansion | 121 meet; 114 added; 235 in 28 states; 2,125,037 | same | Yes |
| KFF window with GA and WI, unemployment test | 123 in 25 states | same | Yes |
| Adults 18-64 without a job, group (b) | about 472,000 | 471,967 | Yes |
| Margins in group (b) | 70 cross; 48 fully above | 70 cross; 48 fully above | Yes |
| Owsley County, KY | 5.0% (KFF 5.6%); 57.7% ±8.2; 1,333 | 4.9917 (5.5636); 57.739% ±8.169; 1,333; fails U, passes N in both windows | Yes |
| Bronx, NY | 7.0%; 37.4% | 7.0167; 37.421%; passes U, fails N | Yes |

Margin note: the B23001 margins match only when the Census code -555555555 (controlled estimate, no sampling error) is set to 0 before summing. The memo's figures match that treatment.

Boundary check: with exact decimal sums, the 6.40% cut-off is exactly 76.8 over 12 months. The county nearest it is Hidalgo County, NM (76.9 sum, 6.408%, passes). So floating-point rounding near the cut-off does not affect any county.

## By state (both memo tables)

All of these match: counties, pass the unemployment test, no-job only, people 20-64 and Medicaid 19-64 in no-job-only counties, unemployment only, and either-test totals.

| State | Counties | Pass U | No-job only | People (no-job only) | Medicaid (no-job only) | U only | Either | People (either) | Medicaid (either) |
|---|---|---|---|---|---|---|---|---|---|
| KY | 120 | 8 | 25 | 254,210 | 104,833 | 0 | 33 | 313,018 | 127,596 |
| WV | 55 | 4 | 14 | 113,427 | 36,187 | 0 | 18 | 143,168 | 48,644 |
| LA | 64 | 4 | 12 | 137,554 | 47,210 | 2 | 16 | 155,138 | 54,440 |
| VA | 133 | 2 | 12 | 128,326 | 30,980 | 1 | 14 | 142,391 | 35,477 |
| AR | 75 | 3 | 11 | 73,029 | 21,240 | 0 | 14 | 91,642 | 27,668 |
| SD | 66 | 0 | 8 | 19,996 | 4,562 | 0 | 8 | 19,996 | 4,562 |
| MO | 115 | 0 | 8 | 59,110 | 11,521 | 0 | 8 | 59,110 | 11,521 |
| NM | 33 | 4 | 4 | 38,555 | 15,590 | 1 | 8 | 98,266 | 44,618 |
| CA | 58 | 19 | 1 | 8,065 | 3,671 | 17 | 20 | 2,591,579 | 839,886 |
| MI | 83 | 20 | 0 | 0 | 0 | 15 | 20 | 151,969 | 43,712 |

AK (14 / 42,284 / 15,675) and MN (12 / 127,339 / 28,951) in the top-10 table also match. The rest of the memo's state table (MT, CO, OK, NV, OH, IL, NC, ND, UT, AZ, OR, ID, WA, NJ, NE, MA, NY) matches on counts. The 12 jurisdictions with no qualifying county (CT, DC, DE, HI, IA, IN, MD, ME, NH, PA, RI, VT) match.

## Top 25, first 10 rows

All match after rounding: no-job share ± margin, unemployment, people 20-64 and Medicaid 19-64, in the same order: Oglala Lakota SD (67.44 ±5.96, 5.01, 7,195, 1,433), Owsley KY, Todd SD, Knox KY, Lexington city VA, Breathitt KY, Corson SD, Eureka NV, Jackson SD, McCreary KY (50.63 ±4.87, 5.82, 10,188, 4,332). Rows 11-12 (Sioux ND, Knott KY) also match.

## Not checked

The disability shares (35.9% vs. 24.0%), the college-town flags, the B23001 institution comparison (211 / 101 counties, Forest County PA), and the KFF rounding sensitivity (128) were outside this brief.
