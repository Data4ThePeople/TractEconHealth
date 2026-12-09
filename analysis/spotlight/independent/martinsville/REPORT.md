# Independent tie-out: posts/spotlight-martinsville-henry/POST.md (2026-12-07)

Fresh agent, own code (check.py and fetch_*.py), fresh downloads (Census API ACS 2020-2024 and 2008-2012, 2000/2010 SF1, 2020 PL; BLS API v2 LAUS and CES; BEA CAEMP25S/N, CAINC4; NBER cencounts; popest co-est2009/2020; CHR 2026 supplement; USALEEP; PLACES 2025; 2020 Virginia places). NHGIS extracts, crosswalks and 2020 tract shapes read from the main checkout's data/raw. results.csv: 156 PASS, 1 FAIL, 4 INFO. (Saved by the main session from the agent's report; the agent could not write this file.)

## Difference
- U.S. life expectancy in the key table (USALEEP): post 78.7, agent 78.6 (2010-population-weighted mean of 67,148 tracts, 78.647; plain mean 78.31). Series-wide value; not changed; flagged for Eric (same finding in the Helena tie-out).

## Wording and source notes, and what was done
1. "People working stayed about the same": ACS 9,608 to 9,271 (-3.5%, inside the margin of error of the difference, +/-981). Changed to "fell slightly, by about 3%, a change within the survey's margin of error."
2. Furniture: chart label -44% (1990-2025) vs. text -50% (from the 2000 peak). Text now gives both.
3. "A federal law passed in 2025": the DMAS FAQ gives no year. Changed to "A new federal law".
4. Stokes "cites local news reports": for the dates he cites the Bassett Historical Center and others. Changed to "cites the Bassett Historical Center and other published sources."
5. LAUS link pointed to the Henry County series only; the paragraph uses city plus county. Both series now linked.
6. The labor-force sentence is an accounting statement; no change.
7. DATASETS.md called the four city tracts "all four"; Martinsville has five (51690000500 is outside the set). Fixed.

## Matched
Key table (all 10 measures, both columns); tract population 1980-2020-24 (own 1980 overlay, fit 0.995); low income and vacancy; county population 1900-2020; BEA jobs and income; LAUS (all rates and counts); CES (13 figures); ACS B23025; income supports; coverage; population estimates; CHR life expectancy and ranks; diabetes chart; tract life expectancy 73.0 (87% coverage); land shares; income screen; tract codes. Federal Register (nine notices), EPA statement of basis, Stokes (2015), Sen. Warner (May 13, 2010) and the PMC study confirmed on their pages.

## Not checked
Health-index half of the screen; Martinsville counted apart from Henry County since 1930 (NBER agrees; no source opened that states it); map drawing beyond land shares.
