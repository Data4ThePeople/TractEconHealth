# Story-first read: Uptown and South Central Butte, Montana (M002)

Written Dec. 10, 2026, when Butte became the last rural pick. Puerto Rico was set aside for time.

Inputs:
- `research/M002.md` (first pass)
- `deep/M002.md` (deep check, Nov. 19)
- the screen, plus the CDC WONDER death rates pulled Dec. 10 (`analysis/spotlight/pr/aadr_county_2020_2024.csv`, which covers all U.S. counties)

A sourcing pass is running, and its results will go in `sourced/butte_verify.md`. Every fact marked "lead" still needs to be checked on its source page before it goes in a post.

## 1. The read

Butte was built around copper underground, and one company, Anaconda, came to own the mines, the smelter and much of the town. Each step that followed needed fewer people:
- **1955:** open-pit mining at the Berkeley Pit began to replace the underground mines.
- **1950s-1970s:** the company tore down whole east-side neighborhoods to make room for the pit.
- **1971:** Chile took over Anaconda's mines there.
- **1975:** underground mining ended.
- **1977:** Atlantic Richfield (ARCO) bought Anaconda.
- **1980:** the Anaconda smelter closed.
- **April 22, 1982:** the pumps were shut off and the pit began to fill with acid water.

The federal government then listed the area as a Superfund site (1983, widened in 1987). People who stayed lived beside the pit while crews cleaned lead and arsenic out of their attics and yards. That cleanup widened again in September 2026.

**Thesis (rule 1): a cause outside, a result inside.** The country's copper came to rely less and less on Butte's underground mines. The causes were cheaper open-pit mining, foreign mines and the loss of Anaconda's Chilean mines (lead: the national driver needs a named source in the sourcing pass). In Butte, the company that owned the work also owned the ground. When the work stopped, it left the people a poisoned landscape to clean up, as well as fewer jobs.

**How it differs from the other rural picks**
- **McDowell:** coal for a buyer far away (U.S. Steel). In Butte, the company was the town, and the mining left a pollution cleanup inside people's homes.
- **Martinsville:** factories that moved production overseas, and an unemployment rate that misleads.
- **Helena and Clarksdale:** cotton labor and land ownership.
- **Pine Ridge:** treaty land.
- **Butte's own story:** the series' only hard-rock mining town, its only Superfund story and its first place in the Mountain West.

**Boundary: tracts 30093000101 and 30093000102, which rebuild old tract 1** (deep check). They line up with 1990 tract 1 (94.9%), so the place can be followed from 1990.
- **Tract 1.02** is the deep pocket: median household income $26,339; 41.7% of households get SNAP; 54.1% have Medicaid; 55.7% of people ages 25 to 54 are employed.
- **Tract 1.01** is better off: only 34.3% of its people are below 200% of the poverty line.
- **Charts:** report the pair together for history, and show 1.02 separately where the gap matters (rule 4).

## 2. Hedges and open questions in the sources

| Hedge | Analysis or check |
|---|---|
| Peak Anaconda employment in Butte is UNCONFIRMED. | Sourcing pass. Census county employment in mining, 1940-2000, from NHGIS (the McDowell method, `99dk`). |
| Jobs lost at the 1980 smelter closing and the 1982 pit shutdown are UNCONFIRMED. | Sourcing pass. BEA CAEMP25 mining jobs for Silver Bow County, 1969-2000. |
| The 1983 unemployment rate ("over 17%") is UNCONFIRMED. BLS county data start in 1990. | Drop it unless a dated source turns up. |
| The blood lead trend ("fell more than 80%") rests on a news report. | Pull the RMAP medical monitoring report or a peer-reviewed study. If they can't be found, give the trend in words with its source and no chart. |
| What the 186 "other noninstitutional" residents of tract 1.02 are. | Check in the sourcing pass. Note the group quarters in the method either way. |
| Public housing in the outline. | HUD Picture of Subsidized Households (the sourcing pass). |

## 3. The question only Butte raises

**Is the neighborhood's poor health tied to the mining legacy, or does it look like any poor neighborhood with the same smoking and poverty?**

Tract 1.02 has:
- **COPD:** 13.9%, compared with 6.5% for the median U.S. tract
- **Smoking:** 27.8%, compared with 13.0%
- **Fair or poor health:** 35.7%, compared with 19.4%

PLACES is a model built on age, sex, race and smoking-related inputs, so it can't show pollution effects on its own.

- **Test:** compare tract 1.02's COPD and diabetes with U.S. tracts that have about the same smoking rate, age mix and income (matched comparison, or a residual from a simple fit across all tracts). Do the same for life expectancy (USALEEP).
- **Either answer is worth publishing.**
  - If Butte matches its matched tracts, the health gap looks like poverty and smoking, not the pit, and the post says so. That avoids an easy pollution story the data doesn't support.
  - If Butte is worse than its matched tracts, that is a measured gap worth reporting, with the caveat that the data can't name the cause.
- **What it can't show:** tract data can't link any person's illness to lead or arsenic.

## 4. Obvious explanations to check before any headline number

- **Group quarters in tract 1.02:** 100 people in correctional facilities (the prerelease center, which moved out in 2025) and 186 other noninstitutional residents. These affect disability and employment shares, so show the numbers with and without them where possible.
- **Small samples:** tract 1.02's income margin is plus or minus $10,200. Put margins of error in captions where they are large.
- **The 2010-2020 split of tract 1:** history is shown on the rebuilt outline only.

## 5. Proposed analyses (for Eric to pick by number)

1. **Locator map.** Shade the two tracts and mark Uptown, the Berkeley Pit, I-15 and I-90, with a state inset. The pit sits right at the neighborhood's east edge, so the map shows it.
2. **County population, 1900-2020, with the Butte city peak in 1920.** Silver Bow County went from 60,313 in 1920 to 35,133 in 2020, 42% fewer people. Sources: NBER county counts, Census 2020, NHGIS place tables. Rule 4: the city and county merged in 1977, so mark the break.
3. **Mining jobs over time.** Census employed residents in mining for 1940-2000 (NHGIS), BEA mining jobs for 1969-2022, and MSHA Continental Mine employment for 2000-2025 (320, then 6 in 2002, then 428 in 2025). This shows the steps the read describes.
4. **Poverty on the old tract 1 outline against the county, 1990-2024.** About one in three were poor for 30 years: 33.5% in 1990, 33.9% in 2000, 32.0% in 2008-2012 and 28.5% in 2020-2024. Show tract 1.02 alone at 39.6% for the last period.
5. **The cleanup timeline.**
   - EPA listing dates (1983 and 1987).
   - The start of cleanup in 1988.
   - What had been done by August 2019: 3,495 homes assessed, 795 attics, 484 yards and 150 lead paint jobs.
   - The 2026 cleanup change: the soil lead level went from 1,200 ppm to 456 ppm, adding more than 7,000 properties and about 15 years of work.
   This is the rule 7 link from past to today.
6. **Health against matched tracts.** This is the test in section 3: COPD, diabetes, smoking and fair or poor health, for tract 1.02, the county, Montana and the U.S., then against matched tracts.
7. **Death rates.**
   - **Silver Bow County, age-adjusted, 2020-2024:** 1,023 per 100,000, higher than 70% of U.S. counties and the 8th highest of Montana's 56 counties (computed Dec. 10 from CDC WONDER and Census, using the same method as the Puerto Rico work).
   - **Tract 1 life expectancy:** 70.4 years (USALEEP, 2010-2015), the lowest of the county's eight tracts.
   - Rule 5: rank, history (IHME county life expectancy since 1980) and breakdown.
8. **Who pays for care.**
   - **Tract 1.02:** 54.1% have Medicaid, compared with 18.9% for the median U.S. tract.
   - **Montana's rules:** Medicaid expansion and the 2027 federal work requirement. Check which rules apply in Montana and their dates (rule 6). Montana's own expansion law and any work-requirement history are leads to verify.
   - **The ending (rule 9):** set up with the policy facts.
9. **Photos.** Library of Congress FSA/OWI photos of Butte (Arthur Rothstein and Russell Lee are leads) and the HAER/HABS records of the headframes. loc.gov blocked automated fetches on Dec. 10, so Eric downloads, and Claude confirms place and rights from the item URL.

**Dropped from earlier posts, and why**
- **The unemployment rate as a misleading measure:** that was Martinsville's story.
- **Care jobs:** Martinsville.
- **SNAP grocery stores:** McDowell.
- **School closures:** Helena.

None of these is Butte's question.

**Recommended order:** 1, 2, 3, 4, 5, 6, 7, 8, with photos (9) placed where the history calls for them.
