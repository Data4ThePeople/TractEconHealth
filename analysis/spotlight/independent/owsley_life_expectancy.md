# Independent tie-out: Owsley County life expectancy

Checked December 11, 2026, with my own code (in `~/.claude/jobs/7509953d/tmp/indep_le/`). I did not open any project scripts or derived files.

## Sources pulled
- County Health Rankings & Roadmaps (CHR) supplement file, `data/raw/chr/analytic_supplement_20260325.csv`, measure v147 (Life Expectancy). The codebook (`docs/codebook_supp_2026.pdf`) gives the years as 2021-2023, the source as NCHS mortality files plus Census population estimates, and says `_cilow`/`_cihigh` are the bounds of a **95% confidence interval**.
- USALEEP Kentucky file, downloaded fresh from `https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Datasets/NVSS/USALEEP/CSV/KY_A.CSV` (download worked).
- 2010 Census SF1 tract population (P001001) from the Census API.

## Results

| Claim | Post | My value | Verdict |
|---|---|---|---|
| Owsley life expectancy, 2021-2023 | 64.9 | 64.929 | Matches |
| U.S. life expectancy (table) | 77.6 | 77.551 | Matches |
| Gap "about 13 years" | ~13 | 12.62 (12.7 from rounded values) | Fair |
| Range "about 62 to 68" | 62-68 | 95% CI 61.995 to 67.862 | Matches |
| Lowest of Kentucky's 120 counties | lowest of 120 | lowest; all 120 KY counties have a value | Matches |
| USALEEP 2010-2015, Owsley tracts, pop-weighted | 72.4 | 72.43 | Matches |
| Key table image and alt text | 64.9 vs. 77.6 yrs | same | Matches; bar ratio (~0.84) is consistent with 64.9/77.6 |

### Kentucky ranking (CHR supplement, v147)
1. Owsley 64.93 (95% CI 62.00-67.86)
2. Wolfe 66.34 (64.17-68.51)
3. Bell 66.40 (65.24-67.56)
4. Harlan 66.65
5. Floyd 66.82
6. Breathitt 66.91

Kentucky state value: 73.63. Nationally, Owsley ranks 16th lowest of 3,066 counties with a value.

### USALEEP detail
The 2010 tract IDs are **21189930100** and **21189930200** (same as the 2020 IDs the post lists; not 9501xx).

| Tract | e(0) | 2010 pop |
|---|---|---|
| 21189930100 | 77.3 | 2,612 |
| 21189930200 | 66.5 | 2,143 |

Weighted mean = 72.43 (simple mean 71.9). Tract populations sum to the 2010 county total of 4,755.

## Notes and judgment calls
- **"About 62 to 68":** fair. It is CHR's 95% confidence interval (62.0 to 67.9). The post calls it "the likely range" without naming the level; adding "95%" is optional.
- **"Lowest of Kentucky's 120 counties":** correct as a point estimate, and every one of the 120 counties has a value. Owsley's interval overlaps with Wolfe's (64.2-68.5) and several other counties, so it is not statistically distinguishable from the next few. The wording does not claim it is, so this is a caution, not an error.
- **Year match:** the older CHR 2025 annual file (`analytic_data2025_v3.csv`, 2020-2022 data) shows 64.5 for Owsley and 77.1 for the U.S. The post correctly uses the newer supplement (2021-2023). Make sure nothing else in the post cites the 2025 annual value.
- **Website check:** the CHR county page (countyhealthrankings.org/health-data/kentucky/owsley) loads but renders its data with JavaScript, so I could not read the value from it. I did not reach CDC WONDER. The confirmation rests on the CHR raw file.
