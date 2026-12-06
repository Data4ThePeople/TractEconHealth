# Story-first read: Pine Ridge (spotlight-pine-ridge)

Written 2026-12-06 under `~/.claude/d4tp-process/STORY_FIRST.md`. No analysis has been built and `POST.md` is unchanged. The feasibility pulls listed below were run to check that the data exists, and their numbers are first looks, not tied out.

Inputs read: `posts/spotlight-pine-ridge/POST.md`; `analysis/spotlight/research/R046.md`, `deep/R046.md`, `sourced/R046.md`; and the El Segundo Barrio and North and East Flint posts as models.

---

## 1. The read

Every other place in this series lost something it once had: a plant, a payroll, a railroad, a tobacco quota. Pine Ridge is the one place whose starting point was set by the federal government on purpose. The treaty land base of about 25 million acres was cut by acts of Congress in 1877, 1889 and 1910, and by the 1942 gunnery range. The people stayed on what was left and their numbers grew, but the economy never had a high point to fall from. So the question here is not "what left?" It is who gets the use of the land that remains, and who pays for health care in a place where the federal government took on that duty by treaty. The draft tells the land story well up to 1968 and then stops. It never asks what the remaining land produces today, or for whom.

Why this fails the "fits any poor place" test: no other place in the series has a land base set and shrunk by treaty and statute, a federal agency (the Indian Health Service) as the main source of care, or a population that grew through the decades when the others emptied out.

---

## 2. Hedges and open brackets in the draft

| # | Hedge, quoted from the draft | What could answer it | Rank |
|---|---|---|---|
| H1 | "Those two figures add up to less than the land taken, and the sources we read do not explain the gap." (gunnery range: 341,726 taken; 202,357 returned plus 136,882 to the Badlands = 339,239) | Read Pub. L. 90-468 (82 Stat. 664) session-law text, not the U.S. Code note. Also read the NPS Badlands administrative history (Chapter on the gunnery range). The 2,487-acre gap may be land kept by the Air Force, or land returned to individual owners rather than the tribe. If no source explains it, keep the hedge. | Low |
| H2 | "[Eric: the number of occupiers (about 200) and the deaths of Frank Clearwater and Lawrence "Buddy" Lamont rest only on Wikipedia until the New York Times story of May 9, 1973, is pulled. I left them out.]" | Eric pulls the NYT May 9, 1973 story (TimesMachine). Second source: U.S. Marshals Service history page (blocked for tools). Open bracket; must be resolved before 2b. | Must do |
| H3 | "The dip in 1990 may be a counting problem rather than a real loss." | Two checks. (a) The Census Bureau's 1990 Post-Enumeration Survey undercount for American Indians on reservations (reported at about 12% in 1990; UNVERIFIED, needs the Census Bureau source). (b) Counts by age in 1980, 1990 and 2000 (NHGIS county tables): a real loss of people would show up as a missing age group carried forward in 2000; an undercount would not. Either answer is publishable. | Medium |
| H4 | "The latest county figure, 58.4 years for 2021-2023, comes from a different source and covers the pandemic years, so it should not be read as a straight continuation of that series." | Pull a consistent series. IHME county file for 1980-2014 (GHDx, free login, Eric to pull; already on the sourced pull list). For the recent years, the IHME Lancet 2022 county-by-race file (2000-2019) gives American Indian life expectancy by county with no pandemic years. County Health Rankings gives a confidence interval for 58.4; report it. | High (feeds analysis A4) |
| H5 | "The timing lines up with the gap in life expectancy, but neither source shows that one caused the other." | Keep the hedge. Analysis A2 replaces the national IHS spending comparison with a fairer one (see section 4) and adds who actually pays for care here now. | Keep |
| H6 | "Life expectancy in this county has been far below the U.S. figure for as long as the county records we found go back." | Same IHME pull as H4. The claim that the county was lowest "in every year since 1980" stays out unless the file shows it. | High |
| H7 | "The records show Pine Ridge poor at every point where we have data." | The draft's earliest poverty number is 2000. Pull county poverty and median family income for 1970 (1969 income), 1980, 1990 from NHGIS county tables, with the U.S. for comparison. That backs up or corrects the sentence. | High |
| H8 | "We use the county number because tract-level estimates cover only about a fifth of the people here." | Fine as is. No change. | None |
| H9 | "Survey estimates for small areas here carry wide margins of error." | Put the summed MOE in chart captions where it is above about 5 points (toolbox rule). Kyle's tract median income is $82,031 plus or minus $38,147. | Low |
| H10 | Whiteclay sales "by the tribe's lawyer's count." | Nebraska Liquor Control Commission records of beer shipments to the four licensees (state records; reported in news). Low value; the hedge is honest. | Low |
| H11 | Unstated gap: the post names the 1889 act's allotment language but says nothing about allotment, fractionated heirship, or how much of the reservation is tribal trust, individual trust and fee land today. The sourcing pass dropped "Pine Ridge acres lost to allotment sales" for lack of a source. | BIA land tenure counts for Pine Ridge and the Interior Department Land Buy-Back Program reports (fractionated tracts, owners and acres bought back on Pine Ridge). Needs a feasibility check; links not yet opened in this pass. | High (feeds A1) |
| H12 | Unstated gap: the 1910 Bennett County opening has no acreage. A search summary gave 169,592 acres, not opened. | Find the acreage in the 1910 act's legislative history or a Commissioner of Indian Affairs annual report. | Low |
| H13 | Relocation: "an estimated 100,000 Native Americans" is national. No Pine Ridge count. | BIA relocation records are not online in usable form. Keep national and say so. | Keep |

---

## 3. The question only this place raises

**Who gets the use of the land that is left?**

The draft's spine is land: 25 million acres in 1868, cut down by Congress four times. A reader will finish it wondering what that land does for the people on it now. That question makes no sense in West Baltimore or Flint.

**Test (either answer is publishable).** Compare farms run by American Indian producers with all farms on the reservation, by acres, number of farms and sales.

- If Lakota-run operations hold most of the land and most of the sales, the remaining land base is working for residents. The story then is that it is too small, or produces too little, to support a growing population.
- If they hold most of the land but a small share of the sales, the income from reservation land flows mostly to others.

**Data, checked to exist:**

- USDA Census of Agriculture, *American Indian Reservations* report, 2022 (released 2024), Table 1. File: `https://www.nass.usda.gov/sites/default/files/publications/agcensus/2022/Online_Resources/American_Indian_Reservations/AMINDIAN.csv`. Pine Ridge is listed. The "Native" column means farms with at least one American Indian or Alaska Native producer (report introduction).
- The same report exists for 2017 (zip with `amin_all_tables.csv`, Pine Ridge listed) and 2012, so a trend is possible.
- First look at 2022 (not tied out):

| Measure | All farms | Native-run | Native share |
|---|---|---|---|
| Farms | 271 | 158 | 58% |
| Reservation acres in farms | 1,178,218 | 997,657 | 85% |
| Sales of products | $73.1 million | $28.2 million | 39% |
| Crop sales | $12.8 million | $1.1 million | 8% |
| Livestock sales | $60.3 million | $27.2 million | 45% |

  Native-run farms reported $27.8 million in production expenses against $28.2 million in sales.

- Read on this first look: Lakota-run operations hold most of the reservation land in farms but sell well under half of what is produced. Almost all crop sales go to other operators.
- Caveats:
  - Sales cover each farm's whole operation, including land off the reservation. Non-Native farms here hold 475,565 acres in total but only 180,561 of them on the reservation.
  - Some tribal land can be reported as one farm.
  - Expenses are not net income.
- Add to the land picture:
  - BIA land tenure or Land Buy-Back Program figures for tribal trust, individual trust and fee land (H11).
  - Residents' work in agriculture from ACS C24050 for the five tracts (toolbox pattern "what residents did").
  - The number of Native farms set against about 17,300 people. 158 operations cannot employ many households.

**What the data cannot show:**

- **Leases.** The Census of Agriculture does not say who holds BIA grazing and farming leases on trust land, or what lease income reaches tribal and individual Lakota landowners. BIA lease data is not public at the reservation level, so far as this pass found.
- **Who lives on the farms.** It does not say whether non-Native operators live on the reservation.
- **Undercount.** Census counts on reservations carry a known undercount: 5.64% for American Indians on reservations in 2020 (Census Bureau, already cited in the draft). ACS income and work figures for these tracts carry wide margins.

**Second question unique to this place (rank 2): who pays for care when the federal government promised it?**

- **The data quirk.** ACS counts a person whose only coverage is the Indian Health Service as uninsured (ACS subject definitions; UNVERIFIED citation, needs the Census Bureau page). A first pull for the five tracts, ACS 2020-2024, shows:
  - adults 19-64 uninsured: 56%, against 12% nationwide;
  - adults 19-64 with Medicaid: 20%;
  - children under 19 uninsured: 28%.
- **What the numbers likely measure.** These mostly reflect people who rely on IHS alone.
- **The timing.** South Dakota's Medicaid expansion took effect July 1, 2023, after voters passed Amendment D in November 2022 (UNVERIFIED in this pass, needs the SD DSS or ballot source). So the 2020-2024 ACS mostly predates it.
- **The test.** Did expansion move Pine Ridge adults onto Medicaid?
  - Data: South Dakota Department of Social Services Medicaid enrollment by county, monthly, 2022 to 2026, Oglala Lakota against the state.
  - Feasibility: not yet checked.
  - Either answer is publishable. A large rise means expansion reached people who had only IHS. A small rise means enrollment did not change much for them.
  - Why it matters: Medicaid pays IHS and tribal clinics for services, which IHS funding alone does not cover (UNVERIFIED in this pass; needs a CMS or IHS source).

**Third question (rank 3): do people stay?** The draft's section "People stay" says the population has grown. Census Bureau population estimates for the county (Vintage 2024, checked) show something new:

| | 2021 | 2022 | 2023 | 2024 |
|---|---|---|---|---|
| Births | 255 | 227 | 240 | 250 |
| Deaths | 222 | 205 | 192 | 193 |
| Net domestic migration | -125 | -94 | -125 | -103 |

- The estimate falls from 13,671 (2020 base) to 13,360 (2024).
- Deaths nearly equal births in a county whose median age is under 30 (ACS: 24 to 31 by tract, against 38.9 nationwide).
- Test: county components of change, 2000-2024 (Vintages 2009, 2020, 2024).
- Either answer is publishable:
  - Growth from births with steady out-migration means people leave, but not as fast as they are born.
  - Net in-migration in some decades means people come back.
- Caveat: the Census Bureau's estimates on reservations rest on records that may miss people, so say these are estimates.

---

## 4. Striking numbers and the obvious explanation to rule out

| Number in draft | Obvious explanation | Check | First result |
|---|---|---|---|
| Life expectancy 58.4 years (2021-2023), 19.2 years below the U.S. | Pandemic years; small county, wide interval; undercounted population | Life expectancy is built from death rates by age, so a young population does not lower it. An undercount of living people raises death rates and lowers life expectancy, so it could make the number too low; size unknown. Report the CHR confidence interval. Use the IHME series for the long view (H4). | Pending pull |
| Diabetes 22% of adults vs. 12% | Age mix | Age works the other way here. The county's PLACES 2023 age-adjusted diabetes rate is 23.8%, above the crude 21.1%, because the population is young. | Age does not explain it; the age-adjusted gap is larger. |
| 55% in poverty | Large households raise the poverty line for a family; cash income only (IHS care and housing aid are not counted) | Report household size (ACS B25010) and note the poverty measure counts cash only. | Pending |
| Unemployment 15% | Many adults are not counted in the labor force at all | Add the share of adults 16+ with a job (ACS B23025). That is the fairer measure where few jobs exist. | Pending |
| Population growth since 1920 | Undercount varies by census; boundary and name changes (Shannon County became Oglala Lakota, FIPS 46113 to 46102, in 2015) | Join both FIPS codes. Use components of change (section 3). | Recent estimates show a small decline since 2020. "People stay" may need rewording. |
| IHS spending 72% below "federal health spending nationwide" | The national figure is pulled up by Medicare for older people, so this compares unlike groups | Use a fairer pairing from the same USCCR report or IHS fact sheets: IHS per user vs. Medicaid per enrollee, or vs. VA per patient. Keep the USCCR quote that care "has been chronically underfunded." | Pending |
| 4.9 million cans, about 13,400 a day | Sales were to anyone who drove there, not only reservation residents | Keep "by the tribe's lawyer's count" and do not imply all were drunk on the reservation. | Wording only |
| Median household income $38,700 | Tract estimates are noisy (Kyle: $82,031, plus or minus $38,147) | Show the MOE; lean on poverty and the share below 200%. | Pending |

---

## 5. Pictures the story needs

1. **Locator map (rebuild 01-map).** The current map shows tracts and roads only. Add:
   - the reservation boundary (Census AIANNH 2810, Pine Ridge Reservation, 4,342.7 square miles of land in the 2024 Gazetteer);
   - Rapid City and the Black Hills (about 90 miles away);
   - Whiteclay, Nebraska, on the southern edge;
   - Wounded Knee and Badlands National Park (the old gunnery range);
   - a state inset.
   Measure the distance to Rapid City. Pattern: `scripts/99aa_locator_map_elsegundo.py`.
2. **The land base shrinking, in four panels.** 1868 Great Sioux Reservation, after 1877, after 1889, and today, with the 1942 gunnery range shown.
   - Source for the historic boundaries: Royce, *Indian Land Cessions in the United States* (18th Annual Report of the Bureau of American Ethnology, 1899), South Dakota plates. Public domain; copies at the Library of Congress.
   - Digitized polygons of the Royce cession areas may be available from the USDA Forest Service "Tribal Connections" data. UNCHECKED: confirm the download and license before use.
   - This is the picture a reader needs to believe "one federal act at a time."
3. **Land use today.** A chart from the Census of Agriculture table in section 3 (acres compared with sales, Native-run against all farms). Add 2012 and 2017 if the definitions match.
4. **Photo.** Candidates, licenses to confirm:
   - the Wounded Knee memorial and cemetery (Wikimedia Commons, several CC BY-SA uploads);
   - NPS photos of the gunnery range in Badlands National Park (NPS, public domain if federal staff work);
   - Red Cloud Indian School or Oglala Lakota College (Commons).
   Avoid poverty imagery. The deep file warns that Pine Ridge is often shown only through deficits.
5. **Life expectancy over time.** Replace the bar chart (04) with a line: county against the U.S., 1980-2014 (IHME), with the 2021-2023 point kept separate and labeled as a different source.

---

## 6. Health access and policy thread

To verify before drafting. Nothing here is confirmed in this pass except the ACS numbers in section 3.

- **IHS.**
  - What it is: a federal agency, not insurance. It runs the Pine Ridge Hospital in Pine Ridge village and clinics in Kyle and Wanblee (UNVERIFIED; check the IHS Great Plains Area facility list).
  - Funding: set each year by Congress, not by need (USCCR, *Broken Promises*, 2018, already cited).
  - Advance appropriations: Congress started some advance funding for IHS in fiscal year 2024 (UNVERIFIED; check the IHS budget documents).
- **Pine Ridge Hospital and CMS.** There were federal findings about the Pine Ridge Hospital emergency room around 2015-2016 (UNVERIFIED; check CMS and HHS Office of Inspector General reports). Use only if found on a federal page.
- **South Dakota Medicaid expansion.**
  - Took effect July 1, 2023, under Amendment D (UNVERIFIED).
  - In 2024, voters passed Amendment F, which lets the state seek work requirements for expansion adults (UNVERIFIED).
  - Check whether a 2025-2026 state measure would end expansion if the federal share falls (UNVERIFIED).
- **Federal work rules (2025 law, starting with renewals in 2027).** The work requirement exempts people who are American Indian, Urban Indian or California Indian, or who are eligible for IHS services (UNVERIFIED; check the statute text, CMS guidance and KFF).
  - If confirmed, the national risk that the Flint post describes mostly does not reach Lakota adults on Pine Ridge.
  - This is the El Segundo lesson again: check that a rule applies before writing about its risk.
  - It may still reach non-Native expansion adults in Bennett and Jackson counties.
  - Six-month renewals may still apply to everyone (check).
- **What to pull.**
  - ACS B27010 and C27007 for the five tracts, county, state and U.S. (first look in section 3).
  - SD DSS monthly Medicaid enrollment by county.
  - IHS Great Plains Area user population and per-user spending.
  - Note in the post that ACS counts IHS-only as uninsured.

---

## 7. Template copies to drop or change

- **Chart 03, vacancy line.** Vacancy was West Dayton's measure of a place people left. On a reservation, vacant units mostly mean housing that cannot be lived in or is held for family. It answers no question in this story. Drop the line. Keep the share below 200% of poverty, and extend it back to 1970 at the county level (H7).
- **Key measures table, "homes vacant" row.** Same reason. Replace it with "adults 16+ with a job" or "adults 19-64 with no coverage but IHS" (labeled carefully).
- **Chart 02, tract population 1990-2020.** This repeats chart 01b at smaller scale. Keep one: the county series from 1920, plus the components of change.
- **Chart 04, life expectancy bar.** This is the series template. Replace it with the time series (picture 5).
- **"What has changed."** This is a generic closing. Replace it with the health access section (section 6), which is where the story now ends: land, then care.

---

## Ranked proposed analyses

1. **A1. Who uses the land that is left.** Census of Agriculture 2022, plus 2017 and 2012 if comparable: Native-run against all farms by acres and sales. Add BIA land tenure and Buy-Back figures, and residents' agriculture jobs (ACS C24050). Answers H11 and the post's main question.
2. **A2. Who pays for care.** ACS coverage by age, flagged for the IHS-only quirk; SD Medicaid enrollment by county before and after July 2023; the work-rule exemption for American Indians checked on the statute; a fairer IHS spending comparison.
3. **A3. Do people stay?** County components of change 2000-2024 (births, deaths, migration), plus age structure. Revises or confirms "People stay."
4. **A4. Life expectancy as one series.** IHME 1980-2014 county against the U.S. (Eric to pull from GHDx), with the CHR interval for 2021-2023. Replaces bar chart 04 and answers H4 and H6.
5. **A5. The land base map.** Four panels from 1868 to today, from Royce and Census AIANNH boundaries.
6. **A6. Poverty back to 1970.** County poverty and income from NHGIS, 1970 to 2020, against the U.S. (H7).
7. **A7. Locator map rebuild.** Reservation, Rapid City, Black Hills, Whiteclay, Wounded Knee, Badlands.

**Recommended order:** A7 and A1 first (map, then land), then A2, A3, A4, A6 and A5. A4 waits on Eric's GHDx pull, and the H2 bracket waits on his NYT pull.

Feasibility pulls used in this note were run in a scratch folder. No project data or scripts were written.
