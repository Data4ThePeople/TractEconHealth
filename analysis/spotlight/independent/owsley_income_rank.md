# Independent tie-out: Owsley County median household income rank

Checked 2026-12-11 by an agent that did not see the project's scripts or outputs.
Source: Census API, ACS 5-year 2024 (2020-2024), table B19013 (`B19013_001E`, `B19013_001M`),
`for=county:*` and `for=us:1`. Code: `~/.claude/jobs/7509953d/tmp/indep_rank/rank.py` (own code, pulled fresh).

Method: all county rows, drop state 72 (Puerto Rico), keep rows with a positive estimate,
sort ascending.

| Item | Independent value | Post says | Difference |
|---|---|---|---|
| County rows, 50 states + D.C. | 3,144 | | |
| Counties with a valid median | 3,143 (De Baca County, NM has no estimate: -666666666) | 3,143 | none |
| Owsley median household income | $22,188 | about $22,200 | none (rounding) |
| Owsley rank | 1st (lowest) | lowest | none |
| Next lowest | Randolph County, GA, $28,380 (MOE $13,486) | | |
| Gap to next lowest | $6,192 | about $6,200 | none (rounding) |
| Owsley margin of error | $9,297 | about $9,300 either way | none (rounding) |
| U.S. median | $80,734 (MOE $166) | $80,700 (table) | none (rounding) |
| Owsley as share of U.S. | 27.5% | 27% | none (27.48%, rounds to 27%) |

Next four lowest: Lake County, TN $28,814; Greene County, AL $29,200; Wolfe County, KY $30,417; Bullock County, AL $31,310.

## Wording check

- "Lowest estimate": fair and appropriately hedged. Owsley's 90% interval is $12,891 to $31,485.
  It overlaps Randolph County, GA (90% interval $14,894 to $41,866); the difference is not
  statistically significant (z = 0.62 using SE = MOE/1.645). None of the next five differ
  significantly from Owsley (z from 0.62 to 1.10). 65 counties have a 90% interval whose low end
  falls at or below Owsley's high end. So Owsley cannot be called the lowest-income county with
  confidence, only the lowest estimate, which is what the post says.
- "Margin of error is about $9,300 either way": accurate. ACS margins are published at the 90%
  confidence level, and the figure applies in both directions. The post does not say "90%";
  that is optional, but adding "(at 90% confidence)" would be more precise.

## Result

All values in the claim match. No differences beyond rounding.
