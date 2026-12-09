# Independent tie-out: Pine Ridge charts rebuilt in the new design (2026-12-09)

A fresh agent that had not seen the chart scripts or Claude's tie-out recomputed every chart value from raw data with
its own code. It did not read the 99f*, 81 or 82 scripts or the tie-out CSV, and it changed no repo file. Claude saved
this report from the agent's reply. The agent's own code and outputs were in the session scratchpad.

## Values: 179 of 179 match

| Chart | Values | Recomputed from | Result |
|---|---|---|---|
| 00-key-measures | 20 | ACS 2024 tract/county files, B19001 via Census API (interpolated median), PLACES 2025 tract (weighted by adults), CHR v147 | 20/20 |
| 00b-locator | 1 | 2020 place centroids, EPSG:5070 | 79.8 miles |
| 01c-land-base | 4 | Royce geojson areas; TIGER 2024 AIANNH 2810 | match (acreages later dropped from the CSV) |
| 05-land-farms | 5 | USDA AMINDIAN 2022 | 58 / 85 / 39 / 45 / 8% |
| 01b-county-population | 11 | NBER cencounts 1920-1990; Census counts 2000-2020 | 11/11 |
| 01d-race | 22 | NHGIS 1920-1960 tables and time series | 22/22 |
| 02b-births-deaths | 69 | co-est 2009, 2020, 2024 | 69/69 |
| 06-coverage | 7 | B27010; SD DSS Medicaid reports | match |
| 04-life-expectancy | 3 | CHR v147 | 58.4 / 77.4 / 77.6; gap 19.2 |
| 07-liver | 6 | IHME 2015 profile PDF | match; rank 3,142 for both sexes |

Notes that change no displayed figure: U.S. vacancy matches the national API figure while the other U.S. key values
match a sum of county files (all round the same); SD statewide Medicaid shares are the report's own rounded figures;
the SFY 2024 county denominator looks like an earlier Census vintage (55.3% vs. 55.2%).

## Old vs. new images, and what Claude did

| Finding | Action |
|---|---|
| 06 y-axis changed from 0-70% to 0-75% | Fixed: back to 0-70% |
| Tick steps changed on 05, 01d, 02b (ranges the same) | Kept: look only |
| Colors changed; text moved out of images; key measures one column | Expected under the new design |
| Caveats dropped from captions (02b estimates not counts; 06 expansion date; 01c North Dakota; 05 off-reservation land) | Fixed: restored to the meta captions |
| 01c labels pointed at the wrong areas; empty space | Fixed: labels below the map with leader lines |
| 01d "1,799" crossed by line; gridlines past the axis | Fixed |
| 02b labels away from or touching marks | Fixed |
| 00b "Wounded Knee" near the left-out square | Fixed: label moved left |
| 07 "231.0" touched the 250 gridline | Fixed: labels inside tall bars |
| 06 panel titles tight against tick labels | Fixed by the 0-70% scale |
| 00-key-measures CSV dated every row 2020-2024 | Fixed: PLACES rows 2023, life expectancy 2021-2023 |
| 01c CSV carried Royce acreages that DATASETS.md says are not used | Fixed: CSV lists Royce area numbers |

## Words

| Chart | Finding | Action |
|---|---|---|
| 01c alt | Said "today, in pink"; image is blue | Fixed (part of accepted edit 1) |
| 02b title | "more people moving away" reads as a rising trend; net out-movement averaged 116 a year in 2001-09 and 112 in 2021-24 | Sent to Eric |
| 00b caption | "white square near Allen": it is the Martin tract, about 12 miles from Allen | Fixed: location dropped |
| 00b alt | Rapid City is described but not drawn on the map | Sent to Eric |
| 05 title | "85% of farmland" is 85% of reservation acres in farms (71% of all land those farms operate) | Sent to Eric |
| 06 title | Panels cover different places and years | Covered by the post caption and chart caption |

All alt texts under 500 characters; all titles 60 characters or fewer; each `####` title line in POST.md matches its
meta title.

## Could not check

- IHME rank direction: the PDF gives rank 3,142 of 3,142 but does not say which end is worst; the rates support "highest."
- Map details (roads, landmarks, Badlands extent, state lines) checked by eye only.
- The source of the DSS county denominators.
