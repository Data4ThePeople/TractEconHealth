# Story first: Clarksdale (M016)

Story-first read, Dec. 6, 2026. Method: `~/.claude/d4tp-process/STORY_FIRST.md`. Nothing here is built or in the post yet. The quick pulls below are feasibility checks only. Each one needs a script, a chart and the tie-outs before it can be used.

Inputs read: `posts/spotlight-clarksdale/POST.md` (Nov. 19 draft), `analysis/spotlight/deep/M016.md`, `analysis/spotlight/sourced/M016.md`, and the story-first posts for El Segundo Barrio and North and East Flint.

---

## 1. The read

Clarksdale's economy never needed the people who did its work to own anything. Then it stopped needing their work. In 1900, 6% of Black farm households in Coahoma County owned land, and by 1930, 94% of farmers were tenants or sharecroppers. In 1944, the first cotton crop grown and picked fully by machine came off the Hopson plantation, just south of town. A first pull suggests the land around Clarksdale still sells about as much in crops as it did around 1970, after adjusting for inflation, while farm jobs fell 85% (see section 3).

How it differs from the other nine:
- **West Dayton, West Baltimore and North and East Flint:** the plants and the jobs left.
- **El Segundo Barrio:** the government kept tearing down its housing.
- **North Birmingham:** the closest kin, an industry that stayed next door but hired few residents. Clarksdale's residents were that industry's whole workforce, and a machine replaced them.
- **McDowell County:** machines also replaced miners there, but the coal and the company eventually left. In Clarksdale the farms are still there and still producing.
- **The town's split:** Clarksdale also split its institutions. In 1970 nearly all white students left the public schools for a new private academy. The money from the land, the schools and the people went separate ways.

The test for "fits any poor place": a place where the main industry is still producing at about the same level, inside the county, and most residents are still poor. That only fits a place where the work was done by hand and is now done by machine on land the residents never owned.

---

## 2. Hedges and open brackets in the draft

| # | Hedge (quoted from the draft) | What could answer it |
|---|---|---|
| H1 | "[Eric: the story of Black families leaving Clarksdale by train for Chicago after cotton prices fell around 1920 rests on one page of Nicholas Lemann's *The Promised Land*. We could only read it secondhand, so I left it out until the book is pulled.]" | **Data can tell the leaving part without Lemann:** Coahoma County population by race in every census, 1900-2020 (NHGIS county tables; 1950 and 1960 race tables confirmed in the NHGIS catalog). This shows when Black residents left and how many. The train and the Chicago destination still need Lemann p. 6 (Eric's pull list, item 1). |
| H2 | "Historians disagree about which came first." (machines or migration) | **The data can't settle cause, but it can show timing:** decade by decade, cropper farms, all farms, cotton acres and Black population. Sources: NHGIS county agriculture tables for 1930 (NT002 farms by race and tenure, NT045 cotton acreage) and 1935; 1940-1959 from the Haines, Fishback and Rhode county farm file (ICPSR 35206, needs a free ICPSR login) or the Census of Agriculture volumes. If croppers fell before the pickers were sold (1949), that fits Holley's view. If the fall came after, that fits the other view. Either is worth reporting, and the text must say timing is not cause. |
| H3 | "[Eric: we have not sourced the other job losses of the 1970s to 2000s, such as other plant closings, the hospital or casino jobs. That would take the Clarksdale Press Register archive. The post works without them, but this is the thinnest stretch of the story.]" | **Most of the gap can be filled with jobs by industry from BEA, 1969-2022 (pulled; tables CAEMP25S and CAEMP25N):** farm jobs 3,404 (1969) to 521 (2022); manufacturing 1,674 to 562; accommodation and food 1,602 (2001) to 964; health care 1,680 (2020) to 1,203 (2022). County Business Patterns (1986 on) can date plant losses by count of establishments. Casino openings at Lula and the hospital's history still need news or state sources. **New lead:** the 477-job health care drop from 2020 to 2022 needs a check. It could be a hospital cut, or just a change in how BEA classified jobs. |
| H4 | "We do not have tract health data from earlier decades, so we cannot show how health here changed over time." | **County life expectancy over time:** IHME county estimates 1980-2014 (GHDx; download may need a free login), plus County Health Rankings releases since 2010 (the 2025 and 2026 files are in `data/raw/chr`; earlier releases are on the CHR site). That covers the county, not the tracts, and the text should say so. |
| H5 | "Earlier tracts do not line up well enough to compare" | Already handled. The 1980 tract fit is 0.774, under the 0.8 cutoff. The county series covers the long view. No new work. |
| H6 | (deep file, not in draft) The tract Black share jumps from 62% (1990) to 78% (2010), faster than the county (64% to 75%). | Check the 1990 crosswalk before using any race-by-tract chart. If it holds, it means white residents left the five tracts faster than the county as a whole, which fits the school story. |

---

## 3. The question only Clarksdale raises

**When the machines came, did the farm economy around Clarksdale shrink, or did it keep producing while the jobs went away?**

Why only here: the first all-machine cotton crop was grown inside tract 28027950300. In no other place in the series was the main industry's work done by residents' hands and then by machines on the same land.

**Test (either answer is worth publishing):**
- **The data:** Coahoma County crop sales, adjusted for inflation, against farm jobs and hired farm labor pay, from 1969 on. Then extend it back with cotton acres, farms and cropper farms, 1930-1959.
- **If sales held up while jobs fell:** the land still makes money, but it no longer needs the people who live next to it. The machine is the center of the story.
- **If sales fell too:** the farm economy itself shrank. The story is cotton's decline, and the machine is only one part of it.

**Feasibility pull (BEA CAINC45 and CAEMP25, 3-year averages, CPI-U from FRED, 2022 dollars). These are preliminary, not tied out:**

| Years | Crop sales | Hired farm labor pay | Farm jobs |
|---|---|---|---|
| 1969-1971 | $202M | $49.7M | 3,487 |
| 1979-1981 | $233M | $31.7M | 1,832 |
| 1989-1991 | $175M | $31.4M | 1,006 |
| 1999-2001 | $101M | $26.8M | 742 |
| 2009-2011 | $171M | $16.7M | 571 |
| 2020-2022 | $192M | $10.4M | 526 |

First look:
- Crop sales are about where they were around 1970, with a low point near 2000.
- Farm jobs fell 85%, and hired labor pay fell 79%.
- By 1969 the pickers were already in wide use, so the largest drop in farm work likely came earlier. That is why the 1930-1959 extension matters.

**Sources for the extension:**
- NHGIS 1930 county agriculture tables: NT002 farms by race and tenure, NT045 and NT046 cotton acres and production, NT139 farm labor spending. 1935 is also in NHGIS.
- Census of Agriculture 1940, 1945, 1950, 1954 and 1959 county tables. Get them from ICPSR 35206 or the scanned volumes. The Cornell archive returned a page, but the deep file found that it redirects, so this needs a check.
- Cotton acres after 1959 from NASS Quick Stats, which needs a free API key that is not in `.env` yet.

**A second either-answer test, on who runs the land now:**
- **1930:** farms by race and tenure of the operator (NHGIS NT002).
- **2022:** Census of Agriculture producers by race for Coahoma County, from NASS Quick Stats. That needs the key, or the county race profile, which returned 404 at the URL we tried, so the file needs to be found.
- **What it tells us:** if Black farmers run about the same small share now as then, the land never changed hands. If the share changed, that is news too.

**What the data cannot show:**
- BEA and Census of Agriculture data are for the whole county, not the five tracts.
- They cannot show who owns the land, as opposed to who operates it. Ownership needs county land records.
- They cannot follow the families who left. County counts by race show how many left and when, not where they went.
- Crop sales include soybeans, rice and corn, not only cotton, so the result is "the farms," not "cotton."
- A rise in farm payments in some years is not the same as farm income going to residents. The data does not say where farm income is spent or who receives it.

---

## 4. Striking numbers and the obvious explanation to rule out

| Number in the draft | Obvious explanation | How to check |
|---|---|---|
| County life expectancy 65.3 years (2021-2023), against the tracts' 71.3 (2010-2015) | **Different years and sources.** The county figure includes COVID-era deaths, and the tract figure ends in 2015. The draft can read as if the tracts are healthier than the county. | Put both on a timeline. Use CHR releases for 2016-2018 and 2019-2021, and IHME for 1980-2014, to show whether the gap with the U.S. was already this wide before COVID. Label the periods in the text. |
| Diabetes 23% vs. 12% U.S.; high blood pressure 55% vs. 34% | **An older population.** | Indirect standardization: Mississippi BRFSS rates by age group applied to the tracts' adults by age (`scripts/99v_diabetes_age_elsegundo.py` as the model). Race mix matters too. Report the age-only expected rate. |
| Poverty 43% (1990) to 38% (2020-2024) | **It didn't get worse**, which can look like the story is wrong. It may reflect who left. | Say it plainly, as the deep file advised: the decline shows in people, empty homes and life expectancy, not the poverty rate. The data can't follow families, so the text should not explain the drop. |
| Unemployment 10% | **Low participation can hide joblessness.** | Add the share of adults 16+ with a job (ACS B23025). Use the labor pattern from the West Baltimore work chart without copying its framing. |
| 5 tracts lost 33% of people since 1990 | **Smaller households, not just people leaving.** | Split the change into occupied homes and people per home (the El Segundo method). Vacancy rose from 6% to 16%, so fewer occupied homes probably plays a part. Test it. |
| Public schools more than 90% Black (2015) | **The county is 79% Black**, so a mostly Black public system is partly expected. | Compare the public school Black share with the share of school-age children who are Black (ACS B01001B), plus the private school share. NCES PSS and CCD by race since 1989 through the Urban Institute Education Data Portal (not yet checked) would extend the 2015 snapshot. |

---

## 5. Pictures the story needs

1. **Locator map near the top (standard).** Shade the five tracts. Mark the Hopson plantation inside tract 28027950300. Its location is approximate and must be checked on a map before labeling, per the deep file. Draw the Mississippi River, Highways 61 and 49, and the Illinois Central (now Canadian National) rail line, with a state inset. Measure the distance to Memphis, about 75 miles; check it before use. Sources: TIGER and OSM, both already in `data/raw`.
2. **A historical map.** USGS topoView sheets for Clarksdale from the 1930s to the 1950s, which are public domain. Older sheets mark buildings, so they should show the scattered sharecropper houses across the farmland. A recent sheet or aerial would show fields with almost none, which gives a before and after on the same land. Check which years exist in the topoView MS listing.
3. **Photos, all of which need a check that the item exists and is public domain:**
   - Library of Congress FSA/OWI photos of Coahoma County from the 1930s and 1940s. Dorothea Lange photographed near Clarksdale in 1936, and Marion Post Wolcott worked in the Delta in 1939-1940.
   - A Hopson-era picker photo, if International Harvester or USDA released one into the public domain.
   - A current photo of the Hopson commissary from Wikimedia Commons, if one exists under a CC license.
4. **A before and after.** The topo sheets above, or 1930s sharecropper housing (FSA) against a single machine in the same kind of field today. Use only items with confirmed licenses.

---

## 6. Health access and policy

- **Who pays for care.** Feasibility pull from ACS 2020-2024, table B27010, adults 19-64:

  | Place | Uninsured | Medicaid alone |
  |---|---|---|
  | Five tracts | 23% | 18% |
  | Coahoma County | 20% | 17% |
  | Mississippi | 16% | (not pulled) |
  | United States | 12% | 12% |

  For the full build, add C27007 by age and the comparison chart used for the five city neighborhoods.
- **Rules in Mississippi.**
  - **Medicaid expansion:** Mississippi has not expanded Medicaid. Confirm the status as of December 2026 with KFF before writing it.
  - **Who that leaves out:** in a non-expansion state, most adults without children can't get Medicaid at any income. Check Mississippi's parent income limit (KFF).
  - **2027 work requirements:** they apply only to the expansion group, so they would barely reach Clarksdale. Don't write about that risk here (STORY_FIRST pitfall from El Segundo).
- **Hospitals and clinics (research needed; none of this is confirmed):**
  - **Clarksdale's hospital:** its name, owner and recent service cuts, especially obstetrics, and whether the 2020-2022 BEA drop in health care jobs ties to it. The deep file found no listing on the Sheps Center closure list.
  - **Federally funded health centers:** find any clinics in Clarksdale, and check whether one carries Aaron Henry's name before saying so.
  - **Link back to 1967:** the 1967 hunger hearings led to community health centers in the Delta. Use this only if a primary or tier A source ties them together.
- **SNAP:** 28% of households get food stamps against 12% nationwide (already in the table). The 1967 thread (hunger, farm workers displaced) could connect to the food program today, but only with sourced facts and no commentary.

---

## 7. Charts and sections that copy the template

| Current item | Recommendation | Why |
|---|---|---|
| Chart 03, low income and vacancy | **Drop as a stand-alone chart** and keep the numbers in the text, or keep only vacancy in the decomposition chart. | It is the series template chart. Here low income is flat near 60%, so the chart carries little story. |
| Chart 02, tract population since 1990 | **Fold into the people chart.** Use the occupied homes and people per home split (section 4). | It is a template chart. The decomposition says more. |
| Chart 01b, county population 1900-2020 | **Keep and upgrade:** county population by race, 1900-2020. | It answers H1 with data and shows who left. |
| Chart 04, county life expectancy bars | **Replace with a timeline** of the county against Mississippi and the U.S. | The template bar chart hides when the gap opened (H4). |
| "Fewer jobs on the land" section | **Rebuild around the main test** (section 3) and BEA jobs by industry. | This is the center of the story, and right now it is the thinnest section. |
| Key measures table | **Keep.** | It is the series standard for every post. |

---

## Proposed analyses, ranked

1. **Is the land still paying while the jobs are gone?** Real crop sales against farm jobs and hired labor pay, 1969-2022 (BEA), extended back with farms, croppers and cotton acres, 1930-1959 (NHGIS, ICPSR 35206). This is the place's main question.
2. **Who left, and when.** Coahoma County population by race, 1900-2020 (NHGIS). It answers the Lemann hedge with data and shows timing next to the 1944 crop and the 1949 pickers.
3. **What jobs came after the farms.** BEA jobs by industry, 1969-2022, with County Business Patterns to date losses. It fills the draft's thinnest stretch (H3) and checks the 2020-2022 health care drop.
4. **Who farms the land, then and now.** Farm operators by race and tenure, 1930 against 2022. Needs a NASS key or the county race profile.
5. **Health over time and the age check.** County life expectancy timeline (IHME, CHR) and age-standardized diabetes and blood pressure.
6. **Coverage and Mississippi rules.** ACS coverage by age, KFF rules as of December 2026, and the hospital and clinic history.
7. **Schools today.** Public and private enrollment by race since 1989 (NCES through the Urban Institute portal), against the share of school-age children who are Black.
8. **Locator map, topo before and after, and FSA photos.**

Recommended order: 1, 2, 8 (map), 3, 5, 6, 4, 7.
