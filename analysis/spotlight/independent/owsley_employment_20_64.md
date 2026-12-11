# Independent tie-out: Owsley coverage chart, "Have a job, ages 20 to 64"

Checked December 11, 2026, by an agent that did not open the project's scripts or CSVs. Its own code is in
`~/.claude/jobs/7509953d/tmp/indep_emp/` (`vars.py`, `compute.py`, `results.json`).

Source: Census Bureau API, ACS 5-year 2020-2024 (`/data/2024/acs/acs5`), pulled fresh. Geographies: Owsley County, KY
(state 21, county 189), Kentucky, United States. Cells were picked from the variable labels, not from the post.

## Method

- **Have a job (B23001):** numerator = "In Armed Forces" + "Civilian: Employed" for each male and female age band in range;
  denominator = the band totals. 20 to 64 uses the bands 20-21, 22-24, 25-29, 30-34, 35-44, 45-54, 55-59, 60-61, 62-64
  (18 denominator cells, 36 numerator cells). 25 to 54 uses 25-29 through 45-54 (8 and 16 cells).
- **Medicaid or other means-tested coverage, 19 to 64 (C27007):** "With Medicaid/means-tested public coverage" for 19-64,
  male + female, over 19-64 totals.
- **Uninsured, 19 to 64 (B27010):** "No health insurance coverage" for 19-34 and 35-64, over the 19-34 and 35-64 totals.
- **Margin of error (90%):** sums use the root of the sum of squared MOEs. Shares use the Census Bureau's proportion formula,
  MOE(p) = sqrt(MOE_num^2 - p^2 * MOE_den^2) / den. The term under the root was positive in every case, so the ratio
  fallback was not needed.

## Results

| Measure | Geography | Numerator | Denominator | Share | Chart | Match |
|---|---|---:|---:|---:|---:|---|
| Have a job, 20-64 | Owsley | 987 (±224) | 2,318 (±302) | 42.58% (±7.93) | 43% | Yes |
| Have a job, 20-64 | Kentucky | 1,846,842 | 2,612,225 | 70.70% | 71% | Yes |
| Have a job, 20-64 | U.S. | 146,090,107 | 194,954,288 | 74.94% | 75% | Yes |
| Medicaid/means-tested, 19-64 | Owsley | 1,333 (±217) | 2,334 (±205) | 57.11% (±7.84) | 57% | Yes |
| Medicaid/means-tested, 19-64 | Kentucky | 627,657 | 2,612,144 | 24.03% | 24% | Yes |
| Medicaid/means-tested, 19-64 | U.S. | 31,000,039 | 195,795,742 | 15.83% | 16% | Yes |
| Uninsured, 19-64 | Owsley | 186 (±95) | 2,334 (±264) | 7.97% (±3.97) | 8% | Yes |
| Uninsured, 19-64 | Kentucky | 217,575 | 2,612,144 | 8.33% | 8% | Yes |
| Uninsured, 19-64 | U.S. | 22,998,035 | 195,795,742 | 11.75% | 12% | Yes |
| Have a job, 25-54 | Owsley | 772 (±198) | 1,365 (±228) | 56.56% (±10.99) | 57% | Yes |
| Have a job, 25-54 | Kentucky | 1,309,315 | 1,723,758 | 75.96% | 76% | Yes |
| Have a job, 25-54 | U.S. | 103,967,514 | 130,787,631 | 79.49% | 79% | Yes |

All 12 bars match. No differences found.

## Caption check

- "The margin of error is about 8 points for Medicaid and for having a job at ages 20 to 64, and 11 points at ages 25 to 54":
  matches (7.84, 7.93 and 10.99 points).
- "Ages 20 to 64 is the closest Census age group to the 2027 work rule, which covers ages 19 to 64": supported.
  B23001's youngest band is 16 to 19, so 19-year-olds cannot be separated; the choices are 16-64 or 20-64, and 20-64
  misses only one year of age at the bottom. The top of the band (62 to 64) ends at 64, matching the rule.
  Wording note: 20 to 64 is a range built from several B23001 bands, not a single Census age group. "Closest age range
  in the Census table" would be more exact, but the current sentence is not wrong in substance.
- Rule ages: the Kentucky Health Benefit Exchange page (https://khbe.ky.gov/Enrollment/Pages/MedicaidChanges.aspx) was
  readable by automated fetch. It says "Starting January 1, 2027, some adults ages 19 to 64 will need to meet a new work
  or community engagement requirement." This confirms 19 to 64.
- Not checked: the chart image itself (`images/07-coverage.png`); this check used the alt text and caption in POST.md.
