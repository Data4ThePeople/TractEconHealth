# Independent tie-out: "Tobacco paid more than other crops, but not much" (Owsley County, KY, FIPS 21189)

Run December 11, 2026 by a fresh agent. It did not open the project's scripts, analysis CSVs, or data/raw/nass or data/raw/bea. Data were pulled fresh:

- USDA NASS Quick Stats API, source CENSUS, year 1997, KY county 189 (key read from the central .env).
- BEA CAINC45 (KY file 1969-2022, last updated November 16, 2023) and CAINC30 (KY file 1969-2025), downloaded from apps.bea.gov/regional/zip/.
- Code and downloads: /Users/ericpachman/.claude/jobs/7509953d/tmp/indep_money/ (code/nass.py, code/bea.py, code/bea2.py).

## Values

| Claim | Source field | Recomputed | Post | Result |
|---|---|---|---|---|
| Tobacco farms, 1997 | NASS TOBACCO - OPERATIONS WITH AREA HARVESTED (and OPERATIONS WITH SALES) | 222 | 222 | Match |
| Tobacco acres harvested, 1997 | NASS TOBACCO - ACRES HARVESTED | 888 | 888 | Match |
| Acres per tobacco farm | 888 / 222 | 4.0 | about 4 | Match |
| Tobacco sales, 1997 | NASS TOBACCO - SALES, MEASURED IN $ | $2,416,000 | $2.4 million | Match |
| Sales per tobacco farm | 2,416,000 / 222 | $10,883 | about $10,900 | Match |
| Realized net income, 1980 | CAINC45 line 290 | $1,055,000 | about $1.1 million | Match |
| Realized net income, 1990 | CAINC45 line 290 | $327,000 | $327,000 | Match |
| Realized net income, 1997 | CAINC45 line 290 | $121,000 | $121,000 | Match |
| Farms, 1997 Census | NASS FARM OPERATIONS - NUMBER OF OPERATIONS | 260 | 260 | Match |
| Realized net income per farm, 1997 | 121,000 / 260 | $465 | about $465 | Match |
| Crop receipts / personal income, 1969 | CAINC45 line 60 / CAINC30 line 10: 892 / 6,531 | 13.7% | 14% | Match |
| Same, 1990 | 2,501 / 42,139 | 5.9% | 6% | Match |
| Same, 2000 | 2,348 / 83,270 | 2.8% | 3% | Match |
| Tobacco sales / personal income, 1997 | NASS 2,416 / CAINC30 line 10 70,118 | 3.4% | about 3% | Match (rounds to 3%) |

No numeric differences found.

Context numbers (not in the post): 1997 Census crop sales $2,561,000 (tobacco was 94% of it); all farm sales $2,769,000. BEA 1997 crop cash receipts $2,474,000, close to the NASS tobacco figure, so mixing NASS tobacco sales with BEA personal income in one ratio is reasonable.

## Wording

1. **"before any costs" for the $2.4 million.** Fair. The Census "sales" item is the gross market value of products sold, before any expenses. One nuance a reader would not need: growers who rented quota paid lease costs out of this figure.

2. **"cleared" for realized net income.** Acceptable in plain language for "income minus production expenses." But two features of the 1997 figure make it weaker evidence than the sentence implies (see 4 and 5).

3. **"add up everything Owsley's farms took in, from crops, livestock and other farm income, and subtract what they spent to produce it."** Mostly accurate. CAINC45 line 290 = cash receipts from marketings (crops + livestock) + other income (line 120) - production expenses (line 150). "Other farm income" technically covers line 120, but "took in" reads as cash, and line 120 is mostly not cash from farming:
   - 1997 other income was $527,000: government payments $27,000 and imputed and miscellaneous income $500,000 (imputed rental value of farm dwellings, machine hire and custom work, and similar).
   - The $500,000 of imputed and miscellaneous income is about four times the $121,000 total. Without line 140, 1997 realized net income would be about -$379,000.
   Recommended fix: "add up what Owsley's farms took in from selling crops and livestock, plus government payments and other farm income, some of it estimated rather than cash, and subtract what they spent to produce it."

4. **1997 is an unusual low year.** Realized net income excludes inventory change. In 1997, crop inventory rose by $857,000 (line 260), the largest crop inventory build in the series, so much of the year's crop was not counted as sold that year. Net income including inventory change, and farm proprietors' income (line 340), were both $968,000 in 1997. Neighbor years of realized net income: 1996 $990,000, 1998 $1,212,000, 2000 $1,011,000. The sentence "in 1997 it was $121,000, about $465 per farm" is accurate to the table but reads as typical when it is an outlier. Recommend either noting that 1997 was a low year, using a multi-year average (1995-1999 realized net income averaged about $673,000), or using farm proprietors' income instead. The 1980 to 1990 decline holds up, and realized net income was negative in 1987-1989.

5. **"$465 per farm"** divides a BEA county total by the Census farm count. That is a reasonable approximation, but it should be read as rough.

6. **"In 1969, all crop sales together came to 14%..."** Fine. "Crop sales" for BEA cash receipts from crops is fair. Note that 1970 (18.7%) and 1972 (16.8%) were higher than 1969, so 1969 is a starting point, not the peak; the post does not claim it was the peak.

## Full BEA series used (thousands of dollars)

| Year | Crop receipts | Personal income | Crops % PI | Realized net income | Govt payments | Imputed & misc | Inventory change | Farm proprietors' income |
|---|---|---|---|---|---|---|---|---|
| 1969 | 892 | 6,531 | 13.66 | 737 | 129 | 234 | -172 | 562 |
| 1980 | 2,139 | 23,160 | 9.24 | 1,055 | 18 | 176 | -223 | 830 |
| 1987 | 1,604 | 34,734 | 4.62 | -49 | 18 | 260 | 117 | 68 |
| 1990 | 2,501 | 42,139 | 5.94 | 327 | 39 | 168 | 104 | 431 |
| 1995 | 2,671 | 61,091 | 4.37 | 267 | 10 | 359 | -391 | -124 |
| 1996 | 3,345 | 65,115 | 5.14 | 990 | 6 | 451 | -62 | 927 |
| 1997 | 2,474 | 70,118 | 3.53 | 121 | 27 | 500 | 847 | 968 |
| 1998 | 3,567 | 73,263 | 4.87 | 1,212 | 38 | 515 | -491 | 721 |
| 1999 | 2,830 | 78,681 | 3.60 | 776 | 143 | 669 | -598 | 178 |
| 2000 | 2,348 | 83,270 | 2.82 | 1,011 | 712 | 420 | 164 | 1,175 |
