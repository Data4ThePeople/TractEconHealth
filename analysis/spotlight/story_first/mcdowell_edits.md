# McDowell County: proposed edits to POST_v2.md (steel driver, jobs, tie-out fixes)

Dec. 6, 2026. None of these is applied yet. Eric accepts or rejects each one by number.

Every number below is recomputed by `scripts/99de_mcdowell_tieout.py` (results in `analysis/spotlight/tieout_mcdowell.csv`). Every quote was checked against the page itself. New charts: `images/02b-coke-coal.png` and `images/02c-jobs-other.png`. Methods are in DATASETS.md under "McDowell County."

**Eric's question: why did U.S. Steel stop needing McDowell's coal?** The sources we read give three reasons. None of them says one reason outweighed the others.
1. **Steel shrank, and it used much less coke.** From 1973 to 1982, the coal used to make coke in the U.S. fell 57% (EIA). EIA says the 1980s drop in steel came as a fast-rising dollar, "among other factors, made imported steel more competitive." In 1983, one-third of U.S. steelworkers were on layoff (Cleveland Fed, 1985). U.S. Steel's payroll fell from 171,654 in 1979 to 53,000 in 1989 (Charleston Gazette review of Garay).
2. **Steel began to be made without coke.** Minimills melt scrap in electric furnaces, "an alternative to expensive coke ovens and blast furnaces" (Cleveland Fed). They made about 15% of U.S. steel in 1981 and about 70% in 2025 (EIA).
3. **The best coal at Gary was gone.** "By 1980, the best metallurgical coal in the Gary area had already been mined" (Gazette review of Garay). The state encyclopedia says the parent company "eventually decided that the operation was no longer profitable."

Machines are the fourth thread, and the post already covers them: coal output fell much less than mining jobs.

---

## 1. Opening paragraph: built to supply coal for American steel

**Original:**

> McDowell was built for one thing: to mine coal for companies based somewhere else. This post follows what happened when the coal business needed fewer of its people. The coal kept coming out of the ground longer than the jobs did. Paychecks gave way to government payments. Today those payments are the largest part of the county's income, and Medicaid covers about half of working-age adults. Each step below has a link to its source.

**Replacement:**

> McDowell was built to supply coal for American steel. Its mines dug a coal that was ideal for making coke, the fuel steel mills burn to make iron. This post follows what happened when the steel industry needed far less of that coal, and the mines needed far fewer people to dig it. Paychecks gave way to government payments. Today those payments are the largest part of the county's income, and Medicaid covers about half of working-age adults. Each step below has a link to its source.

## 2. "Built for coal": Pocahontas coal, and who built Gary

**Original:**

> In 1901, U.S. Steel began building a huge coal works at Gary on more than 50,000 acres. Fully built, Gary Hollow had 12 company towns, and nearly 15,000 people lived there by the 1940s ([e-WV, "Gary"](https://www.wvencyclopedia.org/entries/2025); [e-WV, "U.S. Coal & Coke Company"](https://www.wvencyclopedia.org/entries/808)). For decades, Gary was West Virginia's most productive coal operation, and it fed U.S. Steel's mills ([e-WV, "U.S. Coal & Coke Company"](https://www.wvencyclopedia.org/entries/808)).

**Replacement:**

> McDowell sits on the Pocahontas No. 3 coal seam. Its low-sulfur, "smokeless" coal was perfect for making coke for steelmaking, and it was the U.S. Navy's chosen fuel in the age of steam ([e-WV, "Pocahontas No. 3 Coal Seam"](https://www.wvencyclopedia.org/entries/1821)). Steel mills burn coke in blast furnaces to turn iron ore into iron ([U.S. Energy Information Administration, 2026](https://www.eia.gov/todayinenergy/detail.php?id=67385)). In the early 1900s, about half of the coke made from West Virginia coal was made in McDowell County ([West Virginia Coal Heritage, "King Coal"](https://coalheritage.wv.gov/coal_history/Pages/King-Coal.aspx)).
>
> In 1901, a company backed by J. P. Morgan began building a huge coal works at Gary on more than 50,000 acres. It became U.S. Coal & Coke, an affiliate of U.S. Steel. Fully built, Gary Hollow had 12 company towns, and nearly 15,000 people lived there by the 1940s ([e-WV, "Gary"](https://www.wvencyclopedia.org/entries/2025); [e-WV, "U.S. Coal & Coke Company"](https://www.wvencyclopedia.org/entries/808)). For decades, Gary was West Virginia's most productive coal operation, supplying coal for U.S. Steel's mills ([e-WV, "U.S. Coal & Coke Company"](https://www.wvencyclopedia.org/entries/808)). From 1942 to 1945, Gary's mines produced a quarter of all the coal U.S. Steel used ([Charleston Gazette review of Ronald Garay's history of Gary, 2013](https://web.archive.org/web/20130529041545/http://www.wvgazette.com/Entertainment/Books/201302080136)).

**Why:** names the coal and ties it to steel, with sources read on the page. It also fixes a tie-out finding: e-WV says Morgan's company began building in 1901, and U.S. Coal & Coke was chartered in 1902 as a U.S. Steel affiliate. It does not say "U.S. Steel began building" in 1901.

## 3. Coal chart alt text: where the series ends

**Original:** "3.0 million in 2008, when the records end"

**Replacement:** "3.0 million in 2008, when the state series we use ends"

**Why:** the state also has a 2009-2021 file, but it counts mines differently, so we do not join it (tie-out finding). The chart title now says the same.

## 4. The 1980s population drop: soften "largest"

**Original:** "From 1980 to 1990, the county lost 29% of its people, its largest percentage drop of any decade"

**Replacement:** "From 1980 to 1990, the county lost 29% of its people, about the same share it lost in the 1960s"

**Why:** the 1980s drop (29.4%) is only 0.4 points larger than the 1960s drop (29.0%), so "largest" claims more than the data can carry.

## 5. New passage after the Gary paragraph: why the steel industry needed less of this coal

**Insert after the paragraph that ends "...the county lost 29% of its people, about the same share it lost in the 1960s ([U.S. Census Bureau county counts, via NBER](...))." and before "As the mining jobs went, the makeup of the county's income changed.":**

> Why did U.S. Steel stop needing so much of this coal? The sources we read point to three changes.
>
> First, the country's steel industry shrank, and it used much less coke. From 1973 to 1982, the coal used to make coke in the United States fell 57%, from 94 million tons to 41 million ([U.S. Energy Information Administration, Monthly Energy Review](https://www.eia.gov/totalenergy/data/browser/?tbl=T06.02)). The Energy Information Administration says steel fell in the 1980s as a fast-rising dollar, "among other factors, made imported steel more competitive than steel produced in the United States" ([EIA, 2026](https://www.eia.gov/todayinenergy/detail.php?id=67385)). Imports went from 13% of the steel the country used in 1973 to 20% in 1982 ([U.S. Geological Survey, iron and steel statistics](https://www.usgs.gov/media/files/iron-and-steel-historical-statistics-data-series-140)). In 1983, one-third of U.S. steelworkers were on layoff ([Federal Reserve Bank of Cleveland, 1985](https://www.clevelandfed.org/publications/economic-commentary/1985/ec-19850415-imports-and-domestic-steel)). U.S. Steel's own workforce fell from 171,654 in 1979 to 53,000 in 1989 ([Charleston Gazette, 2013](https://web.archive.org/web/20130529041545/http://www.wvgazette.com/Entertainment/Books/201302080136)).
>
> Second, more steel came to be made without coke. Newer mills called minimills melt scrap steel in electric furnaces. The Cleveland Fed described the electric furnace as "an alternative to expensive coke ovens and blast furnaces" ([Federal Reserve Bank of Cleveland, 1985](https://www.clevelandfed.org/publications/economic-commentary/1985/ec-19850415-imports-and-domestic-steel)). Minimills made about 15% of U.S. steel in 1981 and about 70% in 2025 ([EIA, 2026](https://www.eia.gov/todayinenergy/detail.php?id=67385)).
>
> Third, the best coal at Gary was running out. "By 1980, the best metallurgical coal in the Gary area had already been mined," according to a review of Ronald Garay's history of Gary ([Charleston Gazette, 2013](https://web.archive.org/web/20130529041545/http://www.wvgazette.com/Entertainment/Books/201302080136)). The state encyclopedia says Gary's parent company "eventually decided that the operation was no longer profitable" ([e-WV, "Gary"](https://www.wvencyclopedia.org/entries/2025)).
>
> The country did not stop using coal. Coal burned for electricity kept rising until 2007. Coal used to make steel did not. The chart below shows both.
>
> ![Two-panel line chart titled "From 1973 to 1982, coal used for steel fell 57%. Coal for power kept rising until 2007." Top panel: U.S. coal used to make coke for steel, in millions of short tons: 104 in 1950, 94 in 1973, 41 in 1982, 29 in 2000 and 14 in 2020. Bottom panel: U.S. coal burned to make electricity: 92 in 1950, 389 in 1973, 594 in 1982, a peak of 1,045 in 2007 and 436 in 2020.](images/02b-coke-coal.png)
> *U.S. totals, not McDowell County. Coke is made from metallurgical coal like McDowell's.*

**Why:** this answers what drove the decline, with each reason tied to a source that states it. The wording keeps timing apart from cause: it reports what each source says and does not rank the reasons. The chart shows Eric's point that the country kept needing coal for power, but not for steel.

**Note on the imports figure:** the Cleveland Fed, using steel industry (AISI) data, puts imports at 21.8% of U.S. use in 1982. The USGS series puts it at 20%. The text uses USGS because the chart and the other national numbers come from government series.

## 6. New sentence and chart: nothing replaced the mining jobs

**Insert right after edit 5's chart, before "As the mining jobs went, the makeup of the county's income changed.":**

> In McDowell, other work did not grow to take the place of mining. In 1980, the county had 8,203 jobs outside mining. By 1990 it had 6,296, and by 2022 it had 4,071 ([U.S. Bureau of Economic Analysis, county jobs by industry](https://apps.bea.gov/regional/downloadzip.htm)). The chart below shows mining jobs and all other jobs from 1969 to 2022.
>
> ![Line chart titled "As mining jobs fell, other jobs in McDowell did not grow." Jobs located in McDowell County. Mining jobs: 6,465 in 1969, a peak of 9,523 in 1976, 1,676 in 1990 and 823 in 2022. All other jobs: 7,541 in 1969, 8,203 in 1980, 6,296 in 1990 and 4,071 in 2022. The lines break in 2001, when industry codes changed, and in years when the data is withheld.](images/02c-jobs-other.png)
> *All other jobs means all jobs in the county minus mining jobs. Jobs include the self-employed.*

**Why:** this shows the point behind "never had a chance to reinvent itself" without saying it. Jobs outside mining peaked in 1980 and fell in nearly every period after.

## 7. Closing paragraph of "Still here"

**Original:**

> McDowell was built to mine coal. In 2022, the county had 823 mining jobs, down from 9,523 in 1976. Government payments to people now make up 55% of its income, and Medicaid covers about half of working-age adults in the five tracts.

**Replacement:**

> McDowell was built to supply coal for American steel. The country still makes steel, but most of it now comes from mills that do not use coke, and the coal the country uses to make coke fell 85% from 1973 to 2020. In 2022, McDowell had 823 mining jobs, down from 9,523 in 1976, and 4,071 jobs of any other kind. Government payments to people now make up 55% of its income, and Medicaid covers about half of working-age adults in the five tracts.

## 8. "How we built this": the two western tracts

**Original:**

> We left out tract 54047954503, which holds the federal prison. That tract also holds downtown Welch and Kimball, so those towns are told with county data.

**Replacement:**

> We left out tract 54047954503, which holds the federal prison. That tract also holds downtown Welch and Kimball, so those towns are told with county data. Two tracts in the western part of the county are also not in the story. Tract 54047954000 was not in the bottom 20% on both measures. Tract 54047953900 was, but our screen grouped it with neighboring tracts in Mingo County, West Virginia, and in Kentucky and Virginia.

**Why:** tie-out finding. The method named only the prison tract.

## 9. "How we built this": new method bullets

**Insert after the "Coal and mining jobs" bullet:**

> - **Steel and coke, U.S.** Coal used at coke plants and coal used for electricity are from the [U.S. Energy Information Administration, Monthly Energy Review, table 6.2](https://www.eia.gov/totalenergy/data/browser/?tbl=T06.02), annual totals in short tons. Steel imports as a share of U.S. use are imports divided by apparent consumption from the [U.S. Geological Survey, iron and steel statistics (Data Series 140)](https://www.usgs.gov/media/files/iron-and-steel-historical-statistics-data-series-140). These are national figures, not county figures.
> - **Jobs outside mining.** All jobs in the county minus mining jobs, from BEA tables CAEMP25S and CAEMP25N. Years when BEA withholds the mining count are left blank.

## 16. "Fewer people, emptier towns": empty homes over time, with a chart

Eric asked for a chart of the share of empty homes over time. All lines are census counts. The survey figures are shown as separate points and stay in the text, which explains why they run higher.

**Original:**

> In the 2020 census, 20% of homes in the five tracts stood empty, up from 16% in 1990 ([Census Bureau, 2020 census](https://api.census.gov/data/2020/dec/pl); [NHGIS (IPUMS)](https://www.nhgis.org/)). The Census Bureau's survey puts the share at 33% for 2020-2024, and that is the figure in the table at the top. The survey has run well above the census count here before: for 2008-2012 it put vacancy at 26%, when the 2010 census counted 18%. So the survey figure may overstate how many homes stand empty.

**Replacement:**

> Homes emptied out too. In 1940, the census counted 1% of the county's homes as vacant. In 1980 it was 7%, below the U.S. share of 9%. By 1990 it was 16%, and by 2020 it was 20%, compared with 10% nationwide. The five tracts in this story follow the county closely: 16% in 1990 and 20% in 2020 ([census counts via NHGIS (IPUMS)](https://www.nhgis.org/); [Census Bureau, 2020 census](https://api.census.gov/data/2020/dec/pl)). The chart below shows the share of empty homes from 1940 to 2020.
>
> ![Line chart titled "The share of empty homes in McDowell rose from 7% to 16% in the 1980s." Share of homes vacant, by census count. McDowell County: 1% in 1940, 7% in 1970 and 1980, 16% in 1990 and 20% in 2020, with no NHGIS county counts for 1950 or 1960. The five tracts: 16% in 1990 and 20% in 2020. United States, dashed: 8% in 1970 and 10% in 2020. Open circles show the Census Bureau's survey for the five tracts: 26% for 2008-2012 and 33% for 2020-2024.](images/05-vacancy.png)
> *Census counts of all homes, occupied or not. The 1940 census counted "dwelling units," an earlier term for homes. The survey figures are estimates and have run higher than the census count here.*
>
> Most of the empty homes are not on the market. In the 2020 census, 57% of the empty homes in the five tracts were "other vacant." That is the census term for empty homes that are not for rent or for sale, not waiting for a new owner or renter to move in, and not used for part of the year. Another 14% were seasonal homes ([census counts via NHGIS (IPUMS)](https://www.nhgis.org/)).
>
> The Census Bureau's survey puts the share of empty homes at 33% for 2020-2024, and that is the figure in the table at the top. The survey has run well above the census count here before: for 2008-2012 it put vacancy at 26%, when the 2010 census counted 18%. So the survey figure may overstate how many homes stand empty.

**Why:** Eric's request. The chart shows that the county's homes were nearly all occupied in 1940, stayed at or below the U.S. share through 1980, and then the empty share more than doubled in one decade (7% to 16%) and kept rising. The wording reports the timing and does not say why homes emptied. "Other vacant" answers the obvious question of whether these are vacation homes or homes for sale: most are neither.

## 17. "How we built this": method bullet for empty homes

**Insert after the "Jobs outside mining" bullet:**

> - **Empty homes over time.** Census counts of vacant homes divided by all homes. McDowell County and the U.S., 1970-2020, are from NHGIS time series A43. The five tracts, 1990-2020, are NHGIS counts fitted to 2010 tract lines (time series CM9), the same tracts used for the rest of the tract history. 1940 is from the 1940 census county tables (dwelling units and occupied dwelling units). NHGIS has no county housing counts for 1950 or 1960. The reasons homes stood empty in 2020 are from NHGIS time series CN0.

## 18. Hero alt text (Northfork, Carol Highsmith, 2015)

**Front matter `hero_alt`:**

> A row of two- and three-story brick storefronts on a quiet street in Northfork, West Virginia, in autumn, below a wooded hillside. The corner building's ground floor is boarded up, and faded lettering above it reads "The Clark National Bank." Next door are the Dinner Bucket miners restaurant and a Family Dollar store. A few people stand on the sidewalk.

## 19. "Built for coal": Gary coal camp photo, after the Gary paragraph

**Insert after the paragraph ending "...a quarter of all the coal U.S. Steel used (...)":**

> ![Black-and-white photo from 1946 looking down on a coal camp in Gary, West Virginia. A long line of railroad cars loaded with coal curves through the middle of the frame. Rows of small frame houses with patterned roofs fill the foreground, and a white wooden church and more houses stand on the hillside beyond the tracks. Corn grows in the yards.](images/photo-1946-gary-camp.jpg)
> *Houses, coal cars and a church at U.S. Coal & Coke's Gary Mines, Aug. 17, 1946. Photo by Russell Lee for the federal Coal Mines Administration's medical survey ([National Archives](https://catalog.archives.gov/id/540872)).*

## 20. "The coal kept coming. The jobs did not.": 1908 loading machine photo, after the section's first paragraph

**Insert after the paragraph that begins "After 1950, the state encyclopedia says, machines in the mines...":**

> ![Sepia photo from 1908 of a large coal-loading machine sitting on bare ground outside a mine in Gary, West Virginia. It has gears, chain-driven wheels and a toothed scoop at the front, with a conveyor running out the back. A worker stands at the right edge, and a stone wall and hillside are behind.](images/photo-1908-gary-loader.jpg)
> *A coal-loading machine in Gary, 1908. Lewis Hine's caption reads: "Machine used in Gary W. Va. mine that digs the coal and loads it on the car. With it 3 men can do the work of 50 in the old way. Yet they use boys to drive and trap." Hine photographed child labor for the National Child Labor Committee ([Library of Congress](https://www.loc.gov/pictures/item/ncl2004000098/)).*

## 21. "Fewer people, emptier towns": Keystone photo, after the section's first paragraph

**Insert after "From 2000 to 2010, the county's population fell 19% and its housing units fell 17% (...).":**

> ![Color photo from 2015 of a railroad crossing in Keystone, West Virginia, in autumn. Beyond the tracks are an old brick church with arched windows, an American flag and a plywood-covered front door, a pale green one-story building, and a brick building with a faded Coca-Cola sign painted on its side. Wooded hills rise behind.](images/photo-2015-keystone.jpg)
> *Buildings along the railroad in Keystone, Oct. 24, 2015. Photo by Carol M. Highsmith (West Virginia Collection within the Carol M. Highsmith Archive, [Library of Congress](https://lccn.loc.gov/2015634402), Prints and Photographs Division).*

## 22. "Health": company doctor photo, after the section's first paragraph

**Insert after the paragraph that begins "In the five tracts, 39% of adults say their health is fair or poor...":**

> ![Black-and-white photo from 1946 of a man in shirtsleeves carrying a doctor's bag as he walks up a wooden plank toward a small, weathered board house in Gary, West Virginia. A child stands on the porch, where pots and buckets sit on a shelf. A wooded hillside rises behind the house.](images/photo-1946-gary-doctor.jpg)
> *"Dr. R. V. Tokar, company doctor, making house call." Gary, Aug. 17, 1946. Photo by Russell Lee for the federal Coal Mines Administration's medical survey ([National Archives](https://catalog.archives.gov/id/540857)).*

## 23. "How we built this": photo credits

**Insert at the end of the method list:**

> - **Photos.** Hero: "Commercial block in the distressed Appalachian town of Northfork, West Virginia," Oct. 24, 2015, by Carol M. Highsmith ([Library of Congress](https://lccn.loc.gov/2015634401)), cropped. The Gary loading machine, 1908, by Lewis Wickes Hine (National Child Labor Committee Collection, Library of Congress). The Gary camp and company doctor, 1946, by Russell Lee (National Archives, Record Group 245). The Keystone photo, 2015, by Carol M. Highsmith. All are in the public domain and reached through [Wikimedia Commons](https://commons.wikimedia.org/wiki/Category:McDowell_County,_West_Virginia). Highsmith's photos carry no known restrictions on publication. All except the hero are resized only.

# 2b look-over (Eric's edit pass, 2026-12-07)

## 24. Move the 1908 photo below the population chart
The photo now sits between "The chart below shows the county's population in every census since 1900." and that chart. Move the photo and its caption to right after the chart's caption ("*Whole county, not just the five tracts in this story.*").

## 25. Section header at [add a section header here]
**Replacement:** `## Why steel needed less of McDowell's coal`

## 26. Bracket: share 65 and older (Social Security paragraph)
**Replace** "[what percent of the people here are 65+? ...]" **with:**
> A quarter of the people in the five tracts are 65 or older, compared with 17% nationwide ([Census Bureau, American Community Survey 2020-2024](https://www.census.gov/programs-surveys/acs)).

## 27. Closing header
**Original:** McDowell is a case study on what happens to a purpose built town when America no longer needs it
**Replacement:** What happens to a place built for one purpose when America no longer needs it

## 28. Opinion note typo
**Original:** Note: This section switches to my opinon.
**Replacement:** Note: This section switches to my opinion.

## 29. Typos and one logic word, "This post provides..." paragraph
**Original:** ...a town that had one purpose... despite eeking out an impoverished existence largely through government support.
**Replacement:** ...a county that had one purpose... while many eke out an impoverished existence largely through government support.

## 30. Typos and facts, "Now the people of this town..." paragraph
**Original:** Now the people of this town, whose ancestors were repsonsible for providing us with a key input to tyeh steel our ancestors needed decades ago, face a double whammy as the federal governmet tightens the clamps on Medicaid and the Social Security trust fund runs dry requiring cuts as soon as 2032.
**Replacement:** Now the people of this county, whose ancestors provided a key input to the steel the country needed decades ago, face a double whammy. The federal government is tightening the rules on Medicaid, and the Social Security retirement trust fund is projected to run out in late 2032. At that point it could pay only 78% of scheduled benefits unless Congress acts ([Social Security Trustees Report, 2026](https://www.ssa.gov/oact/TR/2026/II_A_highlights.html)).

## 31. Closing question: ancestors -> descendants
**Original:** Is this how America should treat the ancestors of the people who built this country?
**Replacement:** Is this how America should treat the descendants of the people who built this country?

## 32. Restore a short factual work-rules paragraph before the opinion section
The opinion now says the government is tightening Medicaid, but the facts behind it were cut. Add at the end of "Who pays for care":
> A federal law passed in 2025 requires states to tie Medicaid expansion coverage to work. In West Virginia, the rule starts Jan. 1, 2027: some adults ages 19 to 64 must complete 80 hours a month of work or approved activities unless they are exempt ([West Virginia Bureau for Medical Services](https://bms.wv.gov/new-medicaid-rules-are-coming)). Statewide, about 40,000 of the nearly 160,000 adults covered through the expansion, 25%, are at risk of losing coverage because state records do not show that they meet the rule or are exempt ([West Virginia Center on Budget & Policy, Nov. 10, 2026](https://wvpolicy.org/medicaid-changes-are-coming-hr-1-and-what-it-means-for-west-virginians/)). When Arkansas tried a similar rule in 2018, 18,164 people lost coverage that year ([KFF, 2019](https://files.kff.org/attachment/State-Data-for-Medicaid-Work-Requirements-in-Arkansas)).

## 33. Bracket: grocery stores that take SNAP (after the Walmart paragraph)
**Replace** "[can you do a quick search of how many SNAP accessible full grocery stores...]" **with:**
> Today, three supermarkets in McDowell County accept SNAP, the federal food aid program: two in Welch and one in War. Only the War store is inside the five tracts. Two smaller grocery stores, in Bradshaw and near Iaeger, also take SNAP. From the center of Iaeger, the nearest supermarket is about 11 miles away in a straight line, in neighboring Mingo County ([USDA SNAP Retailer Locator](https://www.fns.usda.gov/snap/retailer/historical-data)).

## 34. Bracket: underground or surface mines
**Intro, original:** Its mines [are these underground mines or surface mines?] dug a coal
**Replacement:** Its mines, mostly underground, dug a coal

**"Built for coal," add at the end of the first paragraph (after the "King Coal" citation):**
> Most of it was dug in underground mines. Surface mining spread slowly in southern West Virginia, where rugged land made it hard to bring in equipment and ship the coal out ([e-WV, "Surface Mining"](https://www.wvencyclopedia.org/entries/612)). As late as 1983, 93% of the coal mined in McDowell came from underground mines ([U.S. Energy Information Administration, mine-level data from federal mine reports](https://www.eia.gov/coal/data.php)).

## 35. Bracket: is Gary No. 2 still open?
**Original:** The Gary No. 2 mine reopened in 1987 under a new owner [is it still open today? ...] ([Charleston Gazette, 2013](...)).
**Replacement:**
> The Gary No. 2 mine reopened in 1987 under a new owner ([Charleston Gazette, 2013](https://web.archive.org/web/20130529041545/http://www.wvgazette.com/Entertainment/Books/201302080136)). It changed hands three more times and was sealed in 1999. In 2025, the closest coal operation still producing was a site recovering coal from old mine waste, with an average of 11 workers ([Mine Safety and Health Administration, mine data](https://arlweb.msha.gov/OpenGovernmentData/OGIMSHA.asp)).

## 36. Bracket: how 15,000 fits with nearly 100,000 (after "peaked at 98,887 in the 1950 census.")
**Replace the bracket with:**
> That year, 27,595 of the county's residents had jobs. About 18,000 of them, 65%, worked in mining. Stores and other trade employed 11%, and schools, health care and other professional work employed 6%. The average household had more than four people, so the county had about 3.6 residents for every job ([1950 census, West Virginia](https://www2.census.gov/library/publications/decennial/1950/population-volume-2/15191523v2p48ch2.pdf); [NHGIS (IPUMS)](https://www.nhgis.org/)).

## 37. Bracket: the jobs chart (start of "In McDowell, other work did not grow...")
**Original:** In McDowell, other work did not grow to take the place of mining [this chart is hard to square...]. In 1980, ... The chart below shows mining jobs and all other jobs from 1969 to 2022.
**Replacement:**
> Much of the job loss came before 1970. In 1950, 27,595 residents had jobs. By 1970, 10,779 did, and 44% of them worked in mining ([NHGIS (IPUMS)](https://www.nhgis.org/)). After that, other work did not grow to take the place of mining. In 1980, the county had 8,203 jobs outside mining. By 1990 it had 6,296, and by 2022 it had 4,071 ([U.S. Bureau of Economic Analysis, county jobs by industry](https://apps.bea.gov/regional/downloadzip.htm)). The chart below shows mining jobs and all other jobs from 1969, the first year of that series, to 2022.

# Independent tie-out fixes (new analyses, 2026-12-07)

## 38. SNAP paragraph: Bradshaw store is not "smaller"
**Original:** Two smaller grocery stores, in Bradshaw and near Iaeger, also take SNAP.
**Replacement:** Two other grocery stores, in Bradshaw and near Iaeger, also take SNAP.

## 39. 1950 paragraph: drop the implied "so"
**Original:** The average household had more than four people, so the county had about 3.6 residents for every job
**Replacement:** The average household had more than four people. The county had about 3.6 residents for every job

## 40. 1970 mining share: different table base
**Original:** By 1970, 10,779 did, and 44% of them worked in mining
**Replacement:** By 1970, 10,779 did, and about 44% of them worked in mining

## 41. Surface mining paraphrase: add the time frame the source gives
**Original:** Surface mining spread slowly in southern West Virginia, where rugged land made it hard to bring in equipment and ship the coal out
**Replacement:** In the years after World War I, surface mining failed to expand in southern West Virginia, where rugged land and poor roads and rails made it hard to bring in equipment and ship the coal out

## 42. "How we built this": method bullets for the new numbers
**Insert before the Photos bullet:**
> - **Jobs in 1950 and 1970.** Employed residents and jobs by industry from the printed 1950 census for West Virginia (Vol. II, Part 48, Table 43) and NHGIS tables for 1950 and 1970. The census counts workers where they live. The 1970 mining share uses the industry table's own total.
> - **Mines.** Underground share for 1983 from the U.S. Energy Information Administration's mine-level file, built from federal mine reports. Gary No. 2's later owners and its sealing date are from the Mine Safety and Health Administration's mine records, where it is listed as "Mine No 1 (2s1)"; we matched it to Gary No. 2 by its operator history (U.S. Steel until Aug. 9, 1987, Gary Enterprises from Aug. 10, 1987) and location. Worker counts are operators' average employees, not counting contractors.
> - **Grocery stores.** USDA SNAP retailer records through 2025 and USDA's live store locator as of Dec. 2, 2026. Supermarkets are USDA's Supermarket and Super Store types. Distances are straight lines from town centers. A SNAP authorization does not prove a store is open.
> - **Age.** Residents 65 and older from the Census Bureau's American Community Survey 2020-2024, table B01001.
