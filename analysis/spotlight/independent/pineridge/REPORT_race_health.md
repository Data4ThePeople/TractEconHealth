# Independent tie-out: Pine Ridge race and health additions (2026-12-08)

A fresh agent checked the work with its own code, in `race_health/`. It did not see Claude's scripts or outputs. It could not
write this file itself, so Claude saved its report here.

## Result
All 37 claims pass, and none fail. The claims covered:
- the race paragraph, chart 01d and its alt text
- the "only one of the 10 places that grew" sentence, and tract poverty
- the liver disease section: IHME rates, rank, change since 1980 and heavy drinking
- County Health Rankings v138 and v134: values, counts, range and years
- four news pages: quotes word for word, dates and claims
- chart 07 and its alt text

## Wording concerns
1. **The heading and chart title on liver disease** say "more lives" and "deaths." The source ranks the age-standardized rate, not the count.
2. **"Drug overdose deaths are lower here"** is stated flatly. The county's 95% range (13.5 to 48.6) includes the U.S. rate (32.0).
3. **The American Indian share "rose from 77% in 1930"** leaves out 1920 (89.8%) and the peak in 2010 (96.0%).
4. **v134** counts deaths by where the crash happened, not where people lived. It includes pedestrians. "Involved alcohol" means a blood alcohol level of 0.01 or above.
5. **The caption "Before 1960, the census did not count American Indians separately"** is too broad. The 1930-1950 censuses did count them; the NHGIS county tables used here do not split them out.
6. **"Stayed poor" holds**, but the post should not suggest poverty rose after 2000:
   - 2008-2012 was 46.7%.
   - The 2020-2024 margin is about ±7 points.
7. **The growth base for the five tracts is 1990**, crosswalked with a fit of 0.870. The county census, 9,902 to 13,672, also supports the growth claim.
8. **The emergency paragraph sits under the liver heading**, which could read as linking the two.

## Not checked
- **2020-2024 tract poverty:** the Census API needs a key, so this was rebuilt from the ACS summary file for B17001 instead. It came to 54.73%.
- **1990 and 2000 tract poverty and the populations:** read from `history_final.csv`, not rebuilt.
- **The IHME rank direction:** that rank 3,142 is the worst was inferred from the life expectancy table.
