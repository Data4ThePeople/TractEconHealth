# Independent tie-out: Owsley farm-county paragraph (1930-1940)

Paragraph checked: first paragraph under "## A crop the government set" in
`posts/spotlight-owsley-county/POST.md`.

Method: a fresh IPUMS NHGIS extract (#34) pulled through the API, county level,
with my own code. I did not open the project's scripts, analysis files, or
earlier NHGIS extract. Code and download:
`~/.claude/jobs/7509953d/tmp/indep_farms/` (`code/meta.py`, `code/extract.py`,
`code/compute.py`).

Tables used (Owsley County, KY, GISJOIN G2101890):

- 1930_cPAE NT1 (total population), NT26A/NT26B (rural farm, rural nonfarm, urban farm), NT59 (farms)
- 1930_cAg NT001 (farms, 1930), NT044 (farms reporting tobacco and potatoes, 1929), NT154 (total population), NT036 (corn)
- 1940_cPHAE NT1 (total population), NT16 (farm population, urban and rural), NT52 (population by year, 1930 and 1940)

## Values

| Item | Independent value | Post | Difference |
|---|---|---|---|
| 1930 total population | 7,223 (1930_cPAE NT1; 1930_cAg NT154; 1940 volumes NT52) | 7,223 | none |
| 1930 farm population | 6,803 rural farm; urban farm 0 (no urban population) | (implied) | |
| 1930 share on farms | 6,803 / 7,223 = 94.19% | 94% | none |
| 1940 total population | 8,957 (1940_cPHAE NT1 and NT52) | 8,957 | none |
| 1940 farm population | 8,221 rural farm + 0 urban farm | (implied) | |
| 1940 share on farms | 8,221 / 8,957 = 91.78% | 92% | none |
| Farms, 1930 census | 1,351 (1930_cAg NT001; 1930_cPAE NT59 agrees) | 1,351 | none |
| Farms growing tobacco, 1929 | 336 | 336 | none |
| Tobacco share of farms | 336 / 1,351 = 24.87% | 25% | none |
| Farms growing potatoes (Irish), 1929 | 1,134 (83.9% of farms) | 1,134 | none |

All numbers match.

Outside check on total population: Wikipedia's historical population table for
Owsley County (sourced to the U.S. decennial census via the University of
Virginia Historical Census Browser) lists 7,223 for 1930 and 8,957 for 1940.
The Census Bureau text file of 1900-1990 county counts no longer loads at its
old URL, so I could not pull it directly.

### NHGIS labeling problem (worth knowing)

In 1930_cPAE, the NHGIS variable labels are shifted. The column labeled
"1920 Rural" (BD1002) holds 7,223, the 1930 total, and "1930 Rural" (BD1004)
holds 7,820, the 1920 total. In all 3,105 counties with data, the two "1920"
columns add to the 1930 total; the "1930" columns never do. In the same way,
"Rural farm" (BD2001) is 0, "Rural non-farm" (BD2002) is 6,803, and "Urban farm"
(BD3001) is 420, which is impossible for a county with no urban population.
Checked against Fayette and Jefferson counties, the true mapping is BD2001 =
urban farm, BD2002 = rural farm, BD3001 = rural nonfarm. Read that way, Owsley
had 6,803 rural farm and 420 rural nonfarm people, which sums to 7,223. If the
project's code reads the labels literally it would get the wrong answer; the
post's 94% shows it did not.

## Quota years

- Start: USDA ERS (Amber Waves, Feb. 2005, "Long-Lived Tobacco Program To
  End") says the federal tobacco program was "in place since 1938." The quota
  authority was Title III of the Agricultural Adjustment Act of 1938
  (7 U.S.C. 1311-1314).
- End: the same ERS article says the law (Title VI of the American Jobs
  Creation Act of 2004, P.L. 108-357, the Fair and Equitable Tobacco Reform
  Act) "eliminates tobacco quota and price support programs at the end of the
  2004 crop year." The U.S. Code shows 7 U.S.C. 1311 repealed by P.L. 108-357,
  Oct. 22, 2004.
- 66 years: 2004 minus 1938 = 66, so the count holds as a span. One wrinkle:
  growers voted down quotas for the 1939 crop (Time magazine and USDA
  histories describe the 1939 referendums; Congress then moved quotas to
  acreage allotments starting in 1940). If that lapse covered burley, quotas
  ran on 1938 plus 1940-2004, which is also 66 crop years. Either way, 66
  stands. I did not find a primary source giving the separate burley vote for
  1939.
- "Started a decade later": 1938 is 9 years after the 1929 crop year. "About a
  decade later" would be more exact, but this is minor.

## Main cash crop source

The Owsley County Agriculture Development Council's Comprehensive Plan
(kyagr.com, revised June 12, 2025) says: "Tobacco has been the mainstay of
agriculture in the county until now" and "Owsley County was one of the most
tobacco dependent counties but now has no Tobacco on record being produced."
It also refers to "the transition from a tobacco dependent economy." This
supports tobacco as the county's main cash crop during the quota era, though
it gives no dates or dollar figures. I did not find county-level cash receipts
by crop for any quota-era year; NHGIS county agriculture data stop at 1935,
and the 1997 and 2002 Census of Agriculture county profiles I tried did not load.

## Wording concerns

1. "Owsley has always been a farm county." Two issues.
   - "Has always been" is present perfect, so it says Owsley is still a farm
     county. The 2025 county plan counts 84 farms, and the 2022 Census of
     Agriculture county profile puts total farm sales near $1.5 million. Farming
     is no longer a main source of jobs or income, so the present tense
     overreaches.
   - "Always": the county was formed in 1843, and farm population was first
     counted in 1920, so "always" rests on inference before then. Eastern
     Kentucky also had a logging boom around 1900-1920; I did not check its
     size in Owsley. A safer version: "Owsley was long a farm county."
2. "A federal tobacco quota ... would set the county's main cash crop for the
   next 66 years." The quota limited how much tobacco each farm could sell and
   propped up the price. It did not choose tobacco for the county. Farmers
   chose it because a quota farm got a guaranteed price on a small plot. "Set"
   reads as though the government picked the crop, which implies more cause
   than the sources show. The section heading ("A crop the government set")
   makes the same point more strongly. Something like "A federal tobacco quota
   that started about a decade later made tobacco the county's main cash crop
   for the next 66 years" is closer, but still claims a cause. If the post
   elsewhere shows how the quota made tobacco pay on small hill farms, that
   would back it up. Without that, "would shape farming in the county for the
   next 66 years" is safer.
3. "Tobacco was not yet on most of those farms." 25% in 1929 supports this.
   Context: 92% of farms grew corn (1,247) and 49% grew sweetpotatoes (658),
   so potatoes were not the only crop more common than tobacco.
4. "In 1929, 336 of the county's 1,351 farms": the 1,351 is the farm count
   from the April 1930 census. The crop counts are for the 1929 crop year on
   those farms. This matches how the census reports it and is fine.
