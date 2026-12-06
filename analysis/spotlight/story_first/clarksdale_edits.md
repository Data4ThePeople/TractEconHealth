# Clarksdale: proposed post edits from the story-first analyses

Dec. 6, 2026. These edits are proposed for `posts/spotlight-clarksdale/POST.md`. None of them is applied yet. Eric accepts or rejects each one by number.

All numbers are recomputed from the raw files by `scripts/99be_clarksdale_tieout.py`, and 65 of 65 match (`analysis/spotlight/tieout_clarksdale.csv`). Methods are in DATASETS.md under "Clarksdale." The independent tie-out has not run yet, so Step 1 stays open.

New charts are in `posts/spotlight-clarksdale/images/`:
- `00b-locator.png`
- `01c-population-race.png`
- `01d-farms-croppers.png`
- `05-land-jobs.png`
- `06-jobs-industry.png`

**What the analyses found**

1. **Land and jobs.** In 2022 dollars, the county's crop sales were $199M in 1969 and $195M in 2022. The low point was $89M in 2001. Farm jobs fell 85% over the same years, from 3,404 to 521. Pay for hired farm labor fell 81%. The 1949 census of crops sold gives a similar figure, $221M in 2022 dollars, but it comes from a different source. The farms sell about as much in crops as they did, with far fewer people working them.
2. **Who left, and when.** The county's Black population peaked in 1940 and fell 30% by 1970. The white population kept growing until 1960. It fell 71% from 1960 to 2020, and most of that drop came after 1990.
3. **Jobs after the farms.**
   - Farm jobs fell 70% from 1969 to 1990.
   - Factory jobs stayed between about 1,300 and 2,000 until 1995. From 2001 to 2022 they fell 52%.
   - Restaurant and hotel jobs fell 40% from 2001 to 2022, and retail jobs fell 30%.
   - The drop in health care jobs from 2020 to 2022 is mostly a change in how jobs are counted, not a cut. In 2021 the hospital came under an owner that the jobs data counts as local government. BEA's private health care line fell while local government jobs rose by 415. QCEW counts health care jobs from all owners at 1,618 in 2021 and 1,567 in 2022. The QCEW figures drop again to 1,216 in 2024. We did not find a source for that later drop, so it is not in the edits.
4. **What we could not get.** The county farm tables for 1954 and 1959 are not in NHGIS. The ICPSR file that has them needs a login. The scanned census volumes at the old Cornell address now redirect to a NASS page that does not have the 1959 files. So the farm and sharecropper series stops at 1950. Hopson's exact location is not on the map because we found no source that gives it.

---

## 1. Replace the county map with the locator map

**Original:**

> The map below shows the five tracts inside Coahoma County.
>
> ![Map of Coahoma County, Mississippi, with the five census tracts in this story shaded blue and outlined in white. They cover the town of Clarksdale and the farmland to its south and east. Main roads are drawn in gray.](images/01-map.png)
> *Tract and road lines from the Census Bureau.*

**Replacement:**

> The map below shows where the five tracts sit in Coahoma County, between the Mississippi River and the farmland to the south and east of town.
>
> ![Map titled "Clarksdale and the farmland around it." It shows Coahoma County, Mississippi, with the Mississippi River along its western edge. The five census tracts in this story are shaded pink: four small tracts in the town of Clarksdale, outlined by a dashed city line, and one large tract of farmland south and east of town. U.S. 61 and U.S. 49 cross the tracts, and rail lines run alongside them. An inset shows the county's place in northwest Mississippi.](images/00b-locator.png)
> *Tract, road, rail and water lines from the Census Bureau.*

## 2. Check the 1930 tenant share against the census

**Original:**

> By 1930, 94% of all farmers in the county were tenants or sharecroppers, and the county had only 462 factory workers ([Mississippi Encyclopedia, "Coahoma County"](https://mississippiencyclopedia.org/entries/coahoma-county/)).

**Replacement:**

> By 1930, 96% of the county's farms were run by tenants or sharecroppers ([1930 Census of Agriculture, via NHGIS](https://www.nhgis.org/)), and the county had only 462 factory workers ([Mississippi Encyclopedia, "Coahoma County"](https://mississippiencyclopedia.org/entries/coahoma-county/)).

**Why:** the 1930 farm census counts 8,931 tenant farms out of 9,319, which is 95.8%. The encyclopedia's 94% may round a different count, or it may count farmers in a different way. Keep the encyclopedia's figure only if you want to stay with that source.

## 3. New paragraph and chart after the 1930 sentence: sharecroppers ran most farms

**Insert after edit 2's sentence:**

> Most of those tenants were sharecroppers. A sharecropper family worked a plot on someone else's land and paid with part of the crop. The census counted each family's plot as its own farm. In 1930, sharecroppers ran 7,640 of the county's 9,319 farms, 82%. Farmers the census counted as "colored," a group that was mostly Black, ran 8,440 farms. Only 114 of them owned all the land they farmed ([1930 Census of Agriculture, via NHGIS](https://www.nhgis.org/)). The chart below shows farms and sharecropper farms in each farm census from 1900 to 1950.
>
> ![Line chart titled "In 1930, sharecroppers ran 82% of the county's farms." All farms in Coahoma County: 4,055 in 1900, 6,726 in 1910, 8,628 in 1920, 9,319 in 1930, 8,147 in 1935, 7,758 in 1940 and 6,411 in 1950. Farms run by sharecroppers, counted only in some years: 5,377 in 1920, 7,640 in 1930, 6,722 in 1935 and 4,971 in 1950.](images/01d-farms-croppers.png)
> *Census of Agriculture county tables, via NHGIS. The census did not count sharecroppers separately in 1900, 1910 or 1940.*

**Why:** the draft says the land was worked by people who did not own it but gives only one share. This shows the scale, and it is the base the 1969-2022 chart in edit 7 builds on.

## 4. Replace the Lemann bracket with who left, and when

**Original:**

> [Eric: the story of Black families leaving Clarksdale by train for Chicago after cotton prices fell around 1920 rests on one page of Nicholas Lemann's *The Promised Land*. We could only read it secondhand, so I left it out until the book is pulled.]

**Replacement:** delete the bracket here. The census counts in edit 5 tell when people left without relying on Lemann. The train and Chicago details can be added later if you pull page 6 of the book.

## 5. Replace the county population chart with population by race

**Original:**

> Coahoma County's population peaked at 49,361 in the 1950 census ([U.S. Census Bureau county counts, via NBER](https://data.nber.org/census/population/cencounts/cencounts.csv)). The chart below shows the county's population in every census since 1900.
>
> ![Line chart of Coahoma County's population in each census from 1900 to 2020. It rises from 26,293 in 1900 to a peak of 49,361 in 1950, then falls in every census after, to 21,390 in 2020.](images/01b-county-population.png)
> *Whole county, not just the five tracts in this story.*

**Replacement:**

> Coahoma County's population peaked at 49,361 in the 1950 census ([U.S. Census Bureau county counts, via NBER](https://data.nber.org/census/population/cencounts/cencounts.csv)). But the county's Black population had already peaked a decade earlier, at 37,267 in 1940. By 1970 it was 26,013, 30% lower. The white population kept growing until 1960, when it reached 14,630. It then fell 71% by 2020, most of it after 1990 ([decennial census county counts, via NHGIS](https://www.nhgis.org/)).
>
> These counts show when people left, not why they left. The chart below shows both groups in every census since 1900, with the 1944 Hopson crop and the first picker sales in 1949 marked.
>
> ![Line chart titled "Coahoma County's Black population peaked in 1940, its white population in 1960." Black residents: 23,183 in 1900, rising to a peak of 37,267 in 1940, then falling to 26,013 in 1970 and 16,281 in 2020. White residents: 3,081 in 1900, rising to a peak of 14,630 in 1960, then falling to 4,312 in 2020. Dotted lines mark 1944, the first crop grown and picked by machine, and 1949, when pickers went on sale.](images/01c-population-race.png)
> *Whole county, not just the five tracts in this story. From 2000 on, when people could first list more than one race, counts are for people who listed one race.*

**Why:** the total population hides two different timelines. Black residents began leaving in the 1940s, before pickers went on sale. White residents mostly left after 1990, which matches the tract shift the deep file flagged (Black share in the tracts rising from 62% to 78%). The wording keeps timing separate from cause, as the "Historians disagree" paragraph does.

## 6. "Historians disagree" paragraph: no change

The paragraph stays as written. Edit 5 adds the county timing next to it and does not take a side.

## 7. Rebuild the start of "Fewer jobs on the land" around the main question

**Insert at the top of the section, before "By 1980, farm jobs had fallen sharply...":**

> The farms around Clarksdale still sell about as much in crops as they did in 1969. In 2022 dollars, the county's crops sold for $199 million in 1969 and $195 million in 2022. Sales swing a lot from year to year, as the chart shows, and dipped to $89 million in 2001 before coming back. Over the same years, farm jobs, counting the people who run farms, fell 85%, from 3,404 to 521 ([U.S. Bureau of Economic Analysis, county farm income and jobs](https://apps.bea.gov/regional/downloadzip.htm)). The money paid to hired farm workers fell 81% after adjusting for inflation, from $52 million to $9.8 million. The chart below shows crop sales and farm jobs from 1969 to 2022.
>
> ![Two-panel line chart titled "Crop sales are close to where they were in 1969. Farm jobs fell 85%." Top panel: Coahoma County crop sales in 2022 dollars, $199 million in 1969, a low of $89 million in 2001, and $195 million in 2022. Bottom panel: farm jobs, including farm operators, 3,404 in 1969 falling to 521 in 2022.](images/05-land-jobs.png)
> *Crop sales include all crops, not only cotton. Dollars adjusted with the consumer price index.*
>
> The 1950 farm census shows a similar level of sales before the pickers took over: about $221 million in crops sold in 1949, in 2022 dollars ([1950 Census of Agriculture, via NHGIS](https://www.nhgis.org/)). That year, sharecroppers still ran 4,971 of the county's 6,411 farms, 78%.

**Why:** this is the place's central question: did the farm economy shrink, or did it keep producing while the jobs left? The data shows the second. The 1949 figure comes from a different source, so it stays in the text and off the chart.

## 8. Replace the Press Register bracket with jobs by industry

**Original:**

> [Eric: we have not sourced the other job losses of the 1970s to 2000s, such as other plant closings, the hospital or casino jobs. That would take the Clarksdale Press Register archive. The post works without them, but this is the thinnest stretch of the story.]

**Replacement:**

> Factory jobs lasted longer than farm jobs. The county had 1,674 manufacturing jobs in 1969 and 1,730 in 1995, then 1,295 in 2000. In 2001 the government changed how it sorts jobs into industries, so the counts before and after are not exactly the same. From 2001 to 2022, manufacturing jobs fell 52%, from 1,169 to 562. Restaurant and hotel jobs fell 40%, from 1,602 to 964, and retail jobs fell 30%. All told, the county had 15,429 jobs in 1969 and 10,894 in 2022, 29% fewer ([U.S. Bureau of Economic Analysis, county jobs by industry](https://apps.bea.gov/regional/downloadzip.htm)). The chart below shows farm, factory and government jobs from 1969 to 2022.
>
> ![Line chart titled "Farm jobs fell first. Factory jobs fell later." Jobs in Coahoma County, 1969 to 2022, with a break at 2001 when industry codes changed. Farm jobs: 3,404 in 1969, 762 in 2000 and 521 in 2022. Manufacturing jobs: 1,674 in 1969, 1,295 in 2000 and 562 in 2022. Government jobs: 2,781 in 1969, 2,476 in 2000 and 2,237 in 2022. A note says the government rise in 2021-2022 is mostly the hospital moving to a public owner.](images/06-jobs-industry.png)
> *Jobs located in the county, held by people who live anywhere. Government jobs rose in 2021 and 2022 mostly because the county hospital moved to a public owner, so its jobs are now counted as government jobs.*

**Why:** this fills the stretch the draft calls its thinnest. Specific plant closings and casino openings still need news sources. They can go in later if you pull the Press Register.

## 9. A health care sentence for the Health section (optional)

**Insert at the end of the Health section, after the life expectancy chart:**

> Health care is now one of the county's larger employers. Counting public and private employers together, health care jobs were 1,618 in 2021 and 1,567 in 2022 ([Bureau of Labor Statistics, Quarterly Census of Employment and Wages](https://www.bls.gov/cew/)). On Feb. 1, 2021, Community Health Systems sold Northwest Mississippi Medical Center, the 181-bed hospital in Clarksdale, to Delta Health System ([Community Health Systems, 2020 annual report (Form 10-K)](https://www.chs.net/_assets/docs/CYH_2020Report_10K.pdf)).

**Why:** without this, a reader of the BEA data would see a 35% drop in health care jobs from 2019 to 2022 that is mostly a change in how the jobs are counted. Health care jobs from all owners fell to 1,216 in 2024. We did not find a source for that drop, so the sentence makes no claim about 2024. This sentence could also go into the closing section on coverage, if that section is built later.

## 10. New method bullets for "How we built this"

**Insert after the "Then and now" bullet:**

> - **Farms and sharecroppers, and people by race.** County farm counts by tenure, 1900-1950, and county population by race, 1900-2020, are from the census, via [NHGIS (IPUMS)](https://www.nhgis.org/). The census counted each sharecropper's plot as a farm. It did not count sharecroppers separately in 1900, 1910 or 1940. From 2000 on, when people could first list more than one race, race counts are for people who listed one race. Farm operators by race are those the census counted as "colored" (1900-1935) or "nonwhite" (1940-1950), not Black alone.
> - **Farm sales and jobs.** Farm jobs include farm operators (owners and tenants who run farms) as well as hired workers. Crop sales, hired farm labor costs and jobs by industry are from the [U.S. Bureau of Economic Analysis](https://apps.bea.gov/regional/downloadzip.htm), tables CAINC45, CAEMP25S (1969-2000) and CAEMP25N (2001-2022), for the whole county. Jobs are counted where they are located. The industry codes changed in 2001, so we do not join the two series. Dollars are adjusted to 2022 with the annual average of the consumer price index for all urban consumers ([FRED, CPIAUCNS](https://fred.stlouisfed.org/series/CPIAUCNS)). The 1949 sales figure is the value of crops sold from the 1950 Census of Agriculture.
> - **Health care jobs.** [Bureau of Labor Statistics, Quarterly Census of Employment and Wages](https://www.bls.gov/cew/), county annual averages, all owners. The BEA counts jobs at public hospitals as government jobs, not health care jobs.

## 11. Retire the old charts

The two old charts below are no longer referenced if edits 1 and 5 are accepted. The files stay on disk.
- `01-map.png`
- `01b-county-population.png`

## 12. Source for the 1900 ownership sentence (accepted and applied Dec. 6)

**Original:**

> Only 235 of its 3,797 Black farm households, 6%, owned land.

**Replacement:**

> Only 235 of its 3,797 Black farm households, 6%, owned land ([Mississippi Encyclopedia, "Coahoma County"](https://mississippiencyclopedia.org/entries/coahoma-county/); [1900 Census of Agriculture, via NHGIS](https://www.nhgis.org/)).
