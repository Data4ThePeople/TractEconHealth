# Story-first read: Owsley County, Kentucky

Written 2026-12-06, following `~/.claude/d4tp-process/STORY_FIRST.md`. The draft is `posts/spotlight-owsley-county/POST.md` (first draft, 2026-11-19). Research behind it: `analysis/spotlight/sourced/R004.md` and `deep/R004.md`.

No analysis has been built yet, and POST.md has not been changed. The feasibility numbers below come from quick pulls of BEA county files and the ACS, saved in this session's scratchpad. They are for scoping only. None goes into the post until it is rebuilt by a script and tied out.

---

## 1. The read

For most of the last century, the money in Owsley County was shaped by federal programs. From 1938 to 2004, a federal quota set how much tobacco each farm could grow and the price it got. Over the same years, payments from government to people grew from a third of the county's income to almost two thirds. Owsley had no big employer to lose: no plant like Flint or Birmingham, and no company that built the towns like U.S. Steel in McDowell County. What it had was small hillside farms, work in other counties, and federal rules. Its question is what a place's income is made of when the paycheck was never local, and what changes when the rules change. The rules include the tobacco buyout in 2004, Medicaid expansion in 2014, and the Medicaid work rules due in 2027.

**How it differs from McDowell County.** McDowell is a company place: coal and U.S. Steel built it, employed it and then left. Owsley never had that kind of employer. Its losses were a federal program ending and people leaving for work elsewhere.

**Fits any poor place?** No. The test only fits Owsley: income from federal farm rules, then from federal payments, with almost no local wage base between them. The early BEA pull already shows something unusual. Transfers were 34% of Owsley's personal income in 1969, when Kentucky as a whole was at 10%.

## 2. Hedges and open brackets in the draft

| # | Hedge, quoted from the draft | What could answer it |
|---|---|---|
| H1 | "[Eric: we could not get Owsley's tobacco farm counts or acres before 2017, so there is no tobacco chart. The 1997 and 2002 Census of Agriculture county tables would let us add one.]" | Census of Agriculture county tables for tobacco farms, acres and pounds, 1949-2002. Kentucky's annual burley production by county from the NASS Kentucky field office bulletins (older issues on USDA ESMIS at Cornell). NASS Quick Stats, which needs a free API key that Eric would have to register for. This session found no key in `.env`, the bulk files did not load, and the 2002 county PDF URLs returned 404. A fallback with no tobacco split: BEA CAINC45 crop cash receipts, 1969-2022, which is already pulled and works. |
| H2 | "Those years line up with the national farm debt crisis, but we did not find a source that ties the two together in Owsley." | Kentucky sources from the 1980s, such as UK Extension or Kentucky Agricultural Statistics on farm debt and burley quota cuts. Burley quotas were cut in the mid-1980s, and the No Net Cost Tobacco Program Act of 1982 is a lead to check. If nothing ties them, keep the hedge, or cut the paragraph down to the BEA numbers. |
| H3 | "That is one resident's view." (Walmart) | County Business Patterns retail establishments for Owsley, 1986 on, plus BEA retail earnings, would show whether local retail shrank. They cannot show why, so keep the attribution to the resident. |
| H4 | "Pills are counted where the pharmacy is, so some went to people from nearby counties." | Compare the number of pharmacies (CBP, NAICS 446110) with neighbor counties. If Owsley had one or two pharmacies serving a wider area, say so. Otherwise the hedge stays. |
| H5 | "The National Cancer Institute notes that rates in small counties are unstable." | Give the paper's own uncertainty interval: +99.7% (95% UI 73.7% to 130.8%), which is in sourced/R004 #9. Add county smoking rates (PLACES 2024 CSMOKING) as context, not as cause. |
| H6 | "The timing lines up with the loss of farm income, but no source we read ties any of them to the end of the tobacco program." | Replace this paragraph with analysis A1 (income by source), which shows what changed in the county's income and when. It does not claim cause. |
| H7 | "With about 4,000 people, survey estimates carry wide margins of error." | Add the MOEs to the chart notes (root sum of squares for the two tracts). |
| H8 | Starting in the 1960s and 1970s, men worked in coal mines in neighboring counties, and Owsley's own mines were "smaller" (Al Jazeera, tier B only). | BEA CAINC5S line 42, the adjustment for residence: residents' earnings from work in other counties, 1969-2000, joined to CAINC5N for 2001-2025. The pull works. It rose from $1.0M in 1969 to $13.5M in 2000 and $22.6M in 2025. Mining earnings inside Owsley itself rose to $1.9M of $7.4M in 1977, which argues against "smaller" for the late 1970s. Decennial county-to-county commuting flows (1970, 1980, 1990 via NHGIS; ACS county flows) would show where people drove to. |
| H9 | Census of Agriculture 153 farms (2017) to 84 (2022) | Check the 2012 and 2007 counts too, plus NASS's note on coverage adjustment. A 45% drop in five years in a small county may partly reflect how small farms were counted. See section 4. |

## 3. The question only this place raises

**What has Owsley's income been made of since 1969, and what changed when the tobacco program ended?**

The draft treats the 2004 buyout as the turning point. The test is to split county personal income into its parts each year, 1969 to 2025, and see whether 2004 shows up at all.

- **Test:** using BEA county income tables, chart each year's personal income by source: farm earnings, other earnings at work inside the county, earnings brought home from work in other counties (adjustment for residence), and transfers split into Social Security, Medicare, Medicaid, SSI, SNAP and veterans' benefits. Compare the transfer share with Kentucky and the U.S. each year.
- **Either answer is worth publishing:**
  - If farm income and crop receipts fall sharply after 2004 while transfers jump, the buyout is a real turning point in the data.
  - If tobacco was already a small part of income by 2000, the story changes. The quick pull shows crop cash receipts of $2.3M against personal income of $83M in 2000, under 3%. The shift to transfers would then predate the buyout by decades: 34% in 1969, 48% in 1990, 50% in 2004, 59% in 2014, 64% in 2025. In that case, the buyout mattered more for farm households and land use than for county income, and the post should say so. Early numbers point this way. That would overturn the draft's framing, which makes it the stronger finding, as with El Segundo.
- **A second, sharper test:** the buyout paid quota holders and growers over 10 years, 2005 to 2014. Did farm-related income drop when the payments stopped in 2014? This needs county Tobacco Transition Payment Program totals. EWG's farm subsidy site returned 403. Leads to check: USDA FSA payment files, and how BEA treated TTPP payments (as income or as a capital transfer). If BEA left TTPP out of personal income, the income series cannot show the buyout cash at all, and the post must say so.
- **Sources, checked as available:**
  - BEA CAINC30 (1969-2025): pulled.
  - CAINC35 (1969-2022): pulled.
  - CAINC45 (1969-2022): pulled.
  - CAINC5S (1969-2000): pulled.
  - CAINC5N (2001-2025): pulled.
  - All five are at `https://apps.bea.gov/regional/zip/<table>.zip`, with Kentucky (21000) and U.S. rows in the same files.
- **What the data cannot show:**
  - BEA counts dollars by county, not households. It cannot say which families lost tobacco income.
  - Transfers include Medicare and Medicaid payments to providers on behalf of residents. Medicaid's size partly reflects health care costs, not cash in hand.
  - Nothing here shows cause.
  - Dollars must be stated as current or adjusted. Use shares to avoid that problem.

Early figures from the pull, to be rebuilt:
- In 2022, Medicaid ("public assistance medical care benefits") came to $56.5M. That is more than all earnings from work inside the county ($39.8M) and about 30% of personal income.
- Medicaid jumped from $20.9M in 2010 to $32.4M in 2014 and $56.5M in 2022. Kentucky expanded Medicaid in 2014.

## 4. Striking numbers and the boring explanation to rule out

| Number in the draft | Obvious explanation to test |
|---|---|
| Transfers 55.1% of income (2009). The draft cites 34.9% in 1970. | **Age.** ACS 2020-2024 shows Owsley's 65-and-older share at 20.5% against 17.2% for the U.S. (DP05 label to be confirmed). That is older, but not by enough to explain 64% against Kentucky's 27%. **Medicaid expansion and national health costs** also push the share up everywhere. Compare the gap with Kentucky over time, not just the level. |
| Lung cancer deaths +99.7%, 1980-2014, the largest of any county | **Small numbers:** give the interval. **Smoking rates:** PLACES 2024. **Age.** The JAMA rates are already age-standardized, so say so. |
| Tract life expectancy 77.3 years in one tract against 66.5 in the other | **USALEEP standard errors are large** for small tracts, so pull the SE columns. **Group quarters:** check for a nursing home in either tract (2020 PL P5). |
| Unemployment 13% | **MOE on a small labor force.** Use the share of adults with a job instead. ACS DP03 shows 34.3% of people 16 and older employed against 59.7% nationally (label to be confirmed). Pair it with BLS LAUS county rates. |
| Poverty fell from 55.4% (1989, SAIPE) to 36% (ACS) | **Different sources.** Use one series: SAIPE 1989-2024, or decennial plus ACS. |
| Farms fell 45%, 2017 to 2022 | **Census of Agriculture coverage swings** for very small farms. Pull 2002, 2007 and 2012 to see the trend. |
| 119 pills per resident per year | **Pharmacy draws buyers from neighboring counties** (H4). |
| Overdose 78 per 100,000 (2021) | **CDC model estimates** for a county of 4,000 people. Say so, or drop the chart (section 7). |
| 24% of homes vacant | **Seasonal and hunting homes.** ACS B25004 splits vacancy by type. If much is "seasonal," the vacancy line misleads. |
| Third-lowest median income of 3,141 counties in 2000 | Kalawao, Hawaii, about 150 people, is first. Already handled. |

## 5. Pictures the story needs

1. **Locator map, rebuilt.** It currently shows only the county. Add the neighboring coal counties where men worked (Breathitt, Perry and others, after the commuting-flow check), the South Fork of the Kentucky River, Booneville, and the nearest hospitals with drive distances (section 6). Add a state inset.
2. **Historical topo, before and after on the same land.** USGS topoView has Booneville-area 7.5- and 15-minute sheets from the 1950s (public domain), with woodland shown in green. Lay current NLCD forest cover, or 2022 NAIP imagery (public domain), over the same frame. This would show whether the cleared hillside plots of the farm era have gone back to woods. If the 1950s sheet shows no clear difference, drop the idea rather than force it. Use the 99w El Segundo river map method.
3. **Photo.** Candidates to check:
   - Library of Congress FSA/OWI photos of eastern Kentucky tobacco farms (Marion Post Wolcott worked in nearby Breathitt County around 1940), if any are in or near Owsley.
   - Wikimedia Commons: Owsley County Courthouse in Booneville, and burley tobacco barns in eastern Kentucky (check license and place).
   - The 1960s War on Poverty press coverage of eastern Kentucky is a lead only.
4. **Income-by-source chart** (analysis A1): stacked shares, 1969-2025, with 1938 noted in the text, and 2004 and 2014 marked.

## 6. Health access and policy thread

- **Who pays.** ACS 2020-2024 (DP03): 95.2% of Owsley residents have health insurance, and 73.3% have public coverage, against 36.7% nationally. Only 4.8% are uninsured, against 8.4% in the U.S. That is the opposite of El Segundo. Kentucky expanded Medicaid in 2014. Pull C27007 and B27010 for ages 19-64 (Medicaid and uninsured), in the same format as Flint chart 07, so Owsley can join the expansion comparison (07b).
- **Kentucky has been here before.** In 2018, Kentucky was the first state approved to tie Medicaid to work ("Kentucky HEALTH"). A federal court blocked it in June 2018 (Stewart v. Azar), and the state later ended it. This is unique to Kentucky in the series. Every step must be verified against the court opinion and CMS or state pages before use. Also check whether Kentucky passed its own law (2024 HB 695 is a lead) asking to restart work rules.
- **The 2027 federal rule.** It applies to expansion adults ages 19-64, so it does apply here, unlike in Texas. Check Kentucky's start date, its renewal schedule (six-month renewals), and whether it takes the federal option through June 30, 2027. The Nov. 2, 2026 court ruling on medically frail exemptions: was Kentucky a plaintiff? Use the Flint post's sources as the model. The share of working-age adults with a job will matter (A4).
- **Clinics and hospitals.** BEA shows almost no hospital earnings in Owsley, while ambulatory health care is large ($7.7M in 2024). Check:
  - whether Owsley has a hospital (CMS Provider of Services file);
  - which clinics are there (HRSA health center sites; the Kentucky CHFS licensed facility list);
  - the drive to the nearest hospital and emergency room.
  - HRSA HPSA designations for primary care and mental health.
  - Name nothing until it is checked.
- **Medicaid as the local economy.** If A1 holds up, Medicaid payments now exceed all wages paid inside the county. That ties the policy thread to the income story. Changes to Medicaid would affect both residents' coverage and the clinics that employ people here. State this only as what the numbers show.

## 7. Template copies to drop or change

- **03-low-income-vacancy** (the series chart 03): drop the vacancy line unless B25004 shows that the vacancies are not seasonal. The low-income line can stay or be replaced by the SAIPE poverty series from 1989.
- **02-population** (tract population from 1990): drop it. The two tracts are the whole county, so it repeats 01b over a shorter span.
- **04-overdose**: drop it as a template chart. Owsley's distinct health finding is lung cancer, plus the tract life expectancy gap. Keep the pill sentence with its hedge.
- **"Health" closing paragraph** ("timing lines up..."): replace it with the A1 findings.
- **Keep:** the key measures table (series standard), and 01b, the county population from 1900, which is Owsley's own long view.

## Proposed analyses, ranked by value

1. **A1. Income by source, 1969-2025** (BEA CAINC30, CAINC35, CAINC45, CAINC5S, CAINC5N; Owsley, Kentucky, U.S.). This is the either-answer test of whether 2004 was the turning point, and it shows when transfers and Medicaid took over. Data pulled, feasible today.
2. **A2. Medicaid and coverage, ages 19-64** (C27007, B27010), added to the five-city expansion chart, plus the Kentucky HEALTH history and the 2027 rule. It is Kentucky-specific and ties into A1.
3. **A3. Tobacco itself, 1949-2002** (Census of Agriculture county tables, or NASS Kentucky burley bulletins). It closes H1. It needs a source that loads, or a NASS key from Eric. Without it, use CAINC45 crop receipts, with no tobacco split, and say so.
4. **A4. Work and commuting**: the adjustment for residence, 1969-2025; county commuting flows; and the employment rate against Kentucky and the U.S. It tests the coal-commuting claim (H8) and frames the 2027 work rule.
5. **A5. Rule-outs**: vacancy by type (B25004), USALEEP standard errors, group quarters, and the farm count trend 2002-2022.
6. **A6. Before-and-after land map** (1950s topo against NLCD or NAIP). Build it only if the old sheet shows the farm clearings.
7. **A7. Health access map**: hospitals and clinics with drive times, folded into the locator map.
