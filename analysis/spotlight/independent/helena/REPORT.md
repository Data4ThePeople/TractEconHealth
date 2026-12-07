# Independent tie-out: posts/spotlight-helena-elaine/POST.md (2026-12-07)

Fresh agent, own code (`check.py`, `check_more.py`), fresh downloads (Census API: ACS 2020-2024 and 2008-2012, 2000 and 2010 SF1, 2020 PL; BEA CAINC4, CAEMP25S/N; Census popest co-est2009, co-est2020, cbsa-est2020; NBER cencounts; CHR 2026 supplement; IHME PDF; USALEEP US_A.CSV; PLACES 2025 live; 2020 place files). NHGIS county farm and race tables, county and tract time series and crosswalks read from the raw IPUMS extracts on disk. `results.csv`: 151 rows, 140 pass, 5 fail, 5 notes, 1 not checked. (Saved by the main session from the agent's report; the agent could not write this file.)

## Differences and what was done

| # | Finding | Action |
|---|---|---|
| 1 | Chart 04 title "10.6 years below the U.S.": unrounded CHR values 77.551 and 67.045 give 10.5 | Kept: the chart shows 77.6 and 67.0, and the series subtracts the shown figures. Flagged for Eric. |
| 2 | Key table U.S. life expectancy 78.7: population-weighted USALEEP tract mean is 78.647 (78.6); DATASETS.md does not say how 78.7 is built | Not changed (series-wide value used in every published post). Flagged for Eric. |
| 3 | Chart 03 alt text "about 30% in each year": values 31.0, 29.6, 33.6, 28.2 | Fixed: "between 28% and 34%". |
| 4 | "first state" and "volunteer" not in Gresham v. Azar | Fixed: added the Encyclopedia of Arkansas "Health and Medicine" link, which says both. |
| 5 | Federal law sentence not supported by the governor's release | The release does say expansion states must implement work programs by Jan. 1, 2027 (quoted in sourced/helena_verify.md); "passed in 2025" is not in it. Fixed: year dropped, law named. |
| 6 | Typo "Supreme Courtset" | Fixed. |

## Wording tightened
- Census report ranks micro areas separately: now "second-fastest-shrinking micro area ... No metro area lost as large a share"; "five fastest-shrinking micro areas".
- Neighbors 1920-1925: now "from 15% to 11%".
- Jan. 13, 1925 release: now "the six men in the Moore case".
- "Three in Helena-West Helena": now "three that take in much of Helena-West Helena and the land around it" (text, map subtitle, alt text, methods; part of the city is in tract 480100).
- IHME diabetes: now says the cause group and that rates are age-adjusted.

## Matched
Key table and intro values (ACS, PLACES); tract history 1990-2020-24; Medicaid 47.4/38.9/20.1/15.8; farms 1900-1950; race 1900-2020; county population and 1950-2020 rank (47th of 3,094, 4th in Arkansas); CBSA 2010-2020 rank (1st of 927); births, deaths and migration; BEA jobs and income (all exact); CHR life expectancy and ranks; IHME values; map distances; every quote verbatim on its cited page; no causal claims beyond the sources.

## Not checked
Health-index half of the screen; screen stability scores and dropped tracts (author's screen outputs); the four Library of Congress photo records (loc.gov returned 403; the main session read the records' rights statements by JSON on Dec. 7); NHGIS from a fresh IPUMS pull.
