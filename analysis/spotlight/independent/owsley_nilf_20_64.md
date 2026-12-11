# Independent check: Owsley County not in labor force, ages 20 to 64

Sentence checked (posts/spotlight-owsley-county/POST.md): "More than half of the county's adults in that age range, 52%, or about 1,200 people, were not in the labor force at all: they did not have a job and were not looking for one. In Kentucky, 26% were not in the labor force."

## Method

- Source: Census API, ACS 5-year 2020-2024 (`/data/2024/acs/acs5`), table B23001 (Sex by Age by Employment Status, population 16 and over).
- Cells found from variable labels, not hard-coded. Denominator: the 18 sex-by-age totals for 20 and 21, 22 to 24, 25 to 29, 30 to 34, 35 to 44, 45 to 54, 55 to 59, 60 and 61, 62 to 64 (male B23001_010, 017, 024, 031, 038, 045, 052, 059, 066; female 096, 103, 110, 117, 124, 131, 138, 145, 152). Numerator: the 18 matching "Not in labor force" cells (male 016, 023, ..., 072; female 102, 109, ..., 158).
- Margins of error: summed cells by root sum of squares; share MOE by the Census proportion formula. All at 90% confidence.
- Code: /Users/ericpachman/.claude/jobs/7509953d/tmp/indep_nilf/nilf.py (did not open project scripts or data).

## Results

| Place | Ages 20-64 | Not in labor force | Share |
|---|---|---|---|
| Owsley County (21189) | 2,318 (+/- 302) | 1,202 (+/- 249) | 51.9% (+/- 8.4 points) |
| Kentucky | 2,612,225 (+/- 6,271) | 678,547 (+/- 6,214) | 26.0% (+/- 0.2 points) |

## Verdict

- 52%: matches (51.86%).
- About 1,200 people: matches (1,202).
- Kentucky 26%: matches (25.98%).
- "More than half": true of the estimate, but the Owsley margin is wide. The 90% range is about 43% to 60%, so the true share could be below half. Consider softening to "About half" or keeping "52%" without "More than half". The margin on the count (+/- 249) also supports "about 1,200" rather than a precise figure.

## Definition

"Did not have a job and were not looking for one" is a fair plain-language version of the ACS definition. In ACS, people in the labor force are employed (including Armed Forces) or unemployed; unemployed means no job, actively looked for work in the past 4 weeks and available to start (or waiting to be recalled from layoff). Everyone else is not in the labor force. Small edge cases the plain wording skips: someone who looked but could not start work yet, or who only looked longer than 4 weeks ago, counts as not in the labor force. These do not make the sentence wrong. "Were not looking for one" could be read as "were not actively looking," which is closer to the definition, but the current wording is acceptable.
