# Independent tie-out: 06b-prices (CPI clothing vs. all prices), 2026-12-10

Code: `check_prices.py` (this folder). It pulls BLS API v2 for CUUR0000SAA and CUUR0000SA0, years 1906-2025 in 20-year requests with `annualaverage` on and `catalog` on, keeps period M13, rebases 1990 = 100, rounds to 1 decimal and compares with the built CSV. Raw pull: `raw_bls_m13.json`. My rebased values: `my_prices.csv`. I did not read `scripts/99io_apparel_prices.py` or `analysis/spotlight/apparel_prices.csv`.

Raw M13 values: apparel 1990 = 124.1, 2025 = 131.311; all items 1990 = 130.7, 2025 = 321.943.

## Results

| # | Item | My value | Built value | Result |
|---|------|----------|-------------|--------|
| 1 | CUUR0000SAA catalog title | "Apparel in U.S. city average, all urban consumers, not seasonally adjusted" | apparel / "Clothing" | Pass |
| 2 | CUUR0000SA0 catalog title | "All items in U.S. city average, all urban consumers, not seasonally adjusted" | all items / "All prices" | Pass |
| 3 | Apparel series first year (requested from 1906) | 1913 | 1913 | Pass |
| 4 | CSV: 72 rows (36 years x 2 series), 1990-2025 | 72 rows, all equal to 1 decimal | 72 rows | Pass (0 differences) |
| 5 | Title: clothing rose 6% since 1990 | +5.81% | 6% | Pass |
| 6 | Title: all prices rose 146% | +146.32% | 146% | Pass |
| 7 | PNG end label "Clothing +6%" | +5.81% | +6% | Pass |
| 8 | PNG end label "All prices +146%" | +146.32% | +146% | Pass |
| 9 | Alt: clothing 100 in 1990 | 100.0 | 100 | Pass |
| 10 | Alt: clothing high of 108 in 1993 | peak 1993, 107.74 | 108 in 1993 | Pass |
| 11 | Alt: clothing 106 in 2025 | 105.81 | 106 | Pass |
| 12 | Alt: all items 132 in 2000 | 131.75 | 132 | Pass |
| 13 | Alt: all items 246 in 2025 | 246.32 | 246 | Pass |
| 14 | Caption/meta: yearly averages, 1990 = 100, data through 2025 | M13, 1990 base, last year 2025 | same | Pass |
| 15 | Source line series IDs | CUUR0000SAA, CUUR0000SA0 | same | Pass |
| 16 | Alt text length | 227 characters | under 500 | Pass |
| 17 | "The index adjusts for changes in quality" | Supported, with a caveat (below) | caption | Pass with note |

## Quality-adjustment claim

URL: https://www.bls.gov/cpi/quality-adjustment/

Verbatim: "The hedonic quality adjustment method removes any price differential attributed to a change in quality"

Caveat: the same page's method list shows hedonic adjustment for some apparel items (for example "Men's suits", "Women's dresses", "Boys' shirts and sweaters") and "none" for others (for example "Men's accessories"). So BLS adjusts for quality in much of the apparel index, not in every item. "The index adjusts for changes in quality" is supported as a general statement; "adjusts for some changes in quality" would be more exact.

## Differences

- No numeric differences. Every CSV value, title number, label and alt-text number matches my computation.
- Wording only: the alt text calls the second line "All items" while the title, PNG label and CSV call it "All prices". Not a number error; flagged for consistency.
