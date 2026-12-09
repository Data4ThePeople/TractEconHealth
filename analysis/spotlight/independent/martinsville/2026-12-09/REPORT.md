# Independent tie-out, Martinsville why-check numbers (2026-12-09)

Fresh agent, own code (bea_seer.py, bls.py, acs_pull.py, acs_calc.py, cms_calc.py, relief_sensitivity.py), fresh downloads in raw/. Saved by Claude from the agent's returned report.

| # | Claim | Post | Independent | Result |
|---|---|---|---|---|
| 1 | 2002 rate, city + county / U.S. | 10.5% / 5.8% | 10.54% / 5.8% | pass |
| 2 | Factory jobs 1987-1993 | -23% | -23.24% | pass |
| 3 | 2020 w/o lines 2400+2700: transfers / wages | 37.4% / 38.6% | 37.42% / 38.59% | pass |
| 4 | Wage lead 1969 / 2019 | 81 / 3 pts | 81.27 / 3.01 | pass |
| 4 | U.S. transfers 1969 / 2025 | 8% / 19% | 7.88% / 18.67% | pass |
| 5 | Ages 25-54 peak, 2024, drop | 32,259 (1995); 20,968; 35% | same; 35.00% | pass |
| 5 | 65+ 1969 / 2024; share | 4,085 / 14,945; 6% / 24% | same; 5.86% / 23.64% | pass |
| 5 | 05b-age.csv (112 rows), alt text | | 0 differences | pass |
| 6 | Participation within age groups changed little except 16-24 | | 16-24 -6.6, 25-54 +0.7, 55-64 +2.8, 65+ +0.5 pts | pass |
| 7 | Medicare 2025, share; VA, U.S. | ~19,100, ~30%; ~20%, ~20% | 19,145, 30.35%; 19.47%, 20.33% | pass |
| 7 | Duals, share; VA, U.S. | ~4,000, 21%; 12%, 17% | 3,981, 20.79%; 11.94%, 17.34% | pass |
| 7 | Full / partial | ~2,400 / ~1,600 | 2,373 / 1,608 | pass |
| 7 | Medicare share, 8 tracts / U.S. | 26% / 18% | 26.37% / 18.38% | pass |
| 7 | CMS city/county split unreliable "from 2022" | | break is January 2023 (and January 2024) | difference, fixed |
| 8 | CAINC35 line 2700 holds economic impact payments | | yes (footnotes 6, 8); also Lost Wages Assistance; $18.7M in 2019, so an upper bound | pass |

Sensitivity: removing only the 2020 rise over 2019 in lines 2400 and 2700 gives transfers 37.94%, wages 38.27%; wages still ahead.
Not checked: margins of error for B23001 and C27006; whether the CMS national row includes territories (rounds to about 20% either way).
