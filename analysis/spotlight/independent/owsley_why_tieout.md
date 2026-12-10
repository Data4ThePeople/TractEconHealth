# Owsley County: independent tie-out of the Dec. 10, 2026 numbers

Run Dec. 10, 2026, by a fresh agent. It used only the post (`posts/spotlight-owsley-county/POST_v2.md`), the Owsley section of `DATASETS.md`, the chart CSVs in `posts/spotlight-owsley-county/images/`, and the raw sources. It did not open any project analysis scripts, tie-out scripts or analysis CSVs. Its own code and downloads are in `/Users/ericpachman/.claude/jobs/7509953d/tmp/indep_owsley/` (`code/bea.py`, `bea_out.txt`, `web/`).

## Data pulled

- BEA CAINC30, CAINC35 and CAINC45 were downloaded again from `https://apps.bea.gov/regional/zip/<table>.zip` on Dec. 10, 2026. All three downloads worked, so the fallback copies in `data/raw/bea/` were not needed. The files used were `CAINC30_KY_1969_2025.csv` (header: "Last updated: December 2, 2026"; zip entries dated 11-12-2026, the same byte size as the local copy), `CAINC35_KY_1969_2022.csv` (Nov. 16, 2023) and `CAINC45_KY_1969_2022.csv`.
- ACS 2020-2024 5-year (B23001, C27007, B27010) came again from the Census API, to check the alt text for the coverage chart.
- The web sources are listed under item 6.

## Result in one line

Every BEA number in items 1-5 matches. Every chart's alt text matches its CSV. Every quote I could open is verbatim. Two sources blocked automated reads (listed below). I found three wording issues and no number errors.

## 1. 1969 per person (CAINC30 lines 10, 50, 100)

| Measure | Owsley | Kentucky | Mine | Post |
|---|---|---|---|---|
| Transfers per person | $442.77 | $295.20 | Owsley is 50.0% higher (ratio 1.4999) | "about 50% higher" |
| Personal income minus transfers, per person | $850.50 | $2,741.61 | 31.0% of Kentucky | "31%" |

Using CAINC35 line 1000 instead of CAINC30 line 50 gives the same 1969 values. **Match.**

## 2. 2022 per resident (CAINC35, divided by CAINC30 line 100, 2022 population: Owsley 3,941, Kentucky 4,521,238)

| Line | Owsley mine | Owsley post | Kentucky mine | Kentucky post |
|---|---|---|---|---|
| 2110 Social Security | $3,848.8 | $3,849 | $3,969.1 | $3,969 |
| 2310 SSI | $1,378.8 | $1,379 | $261.5 | $262 |
| 2220 Public assistance medical care | $14,334.4 | $14,334 | $3,377.9 | $3,378 |

**Match.**

## 3. Medicaid (CAINC35 line 2220) vs. residents' net earnings (CAINC30 line 45), in thousands of dollars

| Year | Medicaid | Net earnings, residence | Medicaid larger? |
|---|---|---|---|
| 2014 | 32,424 | 40,208 | no |
| 2015 | 36,707 | 41,602 | no |
| 2016 | 34,802 | 42,132 | no |
| 2017 | 36,996 | 43,208 | no |
| 2018 | 37,449 | 46,437 | no |
| 2019 | 37,660 | 46,608 | no |
| 2020 | 45,906 | 46,120 | no (by $0.2M) |
| 2021 | 55,254 | 51,141 | **yes, first year** |
| 2022 | 56,492 | 54,942 | yes |

- The first year Medicaid is larger is 2021: $55.3M vs. $51.1M. The post says 2021, $55.3M vs. $51.1M. **Match.** Residents' earnings were larger in every year from 2014 to 2020, and in every year before that too. **Confirmed.**
- Related numbers, all **match**:
  - Medicaid was $22.3M in 2013 and $32.4M in 2014.
  - Earnings by place of work (line 180) were $30.1M in 2014. Medicaid was larger than them in every year from 2014 to 2022 and in no year before 2014.
  - In 2022, Medicaid was $56.5M, 30.3% of personal income, and earnings by place of work were $39.8M.
  - In 1990, earnings by place of work were $12.8M and Medicaid was $4.4M.

## 4. 2019 to 2020 changes (CAINC35, thousands of dollars)

| Line | 2019 | 2020 | Change, mine | Post |
|---|---|---|---|---|
| 1000 All transfers | 83,563 | 104,811 | +21,248 | +$21.2M |
| 2220 Medicaid | 37,660 | 45,906 | +8,246 | +$8.2M |
| 2700 Other transfers from government | 207 | 3,453 | +3,246 | +$3.2M |
| 2400 Unemployment insurance | 268 | 3,289 | +3,021 | +$3.0M |
| 2330 SNAP | 1,890 | 3,972 | +2,082 | +$2.1M |

- All **match**.
- CAINC30 line 50 rose $21.31M. That fits the DATASETS note: the two tables come from different releases.
- The claim that pandemic aid added "most of the rest" holds. The rest, after Medicaid, is $13.0M, and the three pandemic lines total $8.35M, or 64% of it. The other increases were Medicare (+$2.2M), SSI (+$0.3M), veterans' benefits (+$0.4M), payments from nonprofits (+$1.6M) and Social Security (+$0.2M).
- BEA's CAINC35 footnote 6 says line 2700 includes other refundable tax credits. Footnote 8 lists Economic Impact Payments (2020-2022) among those credits, and footnote 6 also names Lost Wages Assistance. That supports "stimulus checks and other new payments."
- Transfer share of personal income (CAINC30 line 50 / line 10):
  - 2013: 54.39%, 2014: 58.77%. The post says 54% to 59%. **Match.**
  - 2019: 58.87%, 2020: 64.60%. The post says 59% to 65%. **Match.**
  - Other years, all **match**: 34.24% in 1969, 47.87% in 1990, 49.90% in 2004, 64.32% in 2025. Kentucky was 9.72% in 1969 and 26.83% in 2025.
- Government's share of all transfers in 2022 (line 2000 / line 1000) was 98.2%, against the post's 98%. **Match.**

## 5. Government payments to farms (CAINC45 line 130, thousands of dollars)

- 2004: 65. The post says $65,000. **Match.**
- 2005-2014, by year: 293, 333, 271, 540, 417, 329, 351, 310, 318, 315. The minimum is 271 and the maximum is 540; the post says $271,000 to $540,000. **Match.**
- 2015: 45. The post says $45,000. **Match.**
- Crop sales (line 60) as a share of personal income, all **match**:
  - 1969: 13.66%, post 14%
  - 1990: 5.94%, post 6%
  - 2000: 2.82%, post 3%
  - 2005: 0.91%, post "under 1%"
  - 1997: crop sales of $2.47M were 3.5% of personal income. The post's tobacco figure ($2.4M, "about 3%") comes from NASS, which I did not pull.

## 6. Sources for "A crop the government set," "The quota ends" and "What changes in 2027"

| Claim in post | Source text found | Result |
|---|---|---|
| Burley basic quota 704.5M lbs (1997), 247.4M (2000), 65% lower | ERS TBS yearbook Dec. 2001, Table 12, "Burley, type 31", Basic quota: 1997 704.5; 2000 247.4 (footnote 4: "Subject to revision"). 247.4/704.5 − 1 = −64.9% | **Match** |
| "fell 50% from 1997 to 2002" | FR Apr. 4, 2005: "Between 1997 and 2002 there was a 50-percent decline in marketing quotas." | **Match** |
| Quote: "The continued decline of quotas cast doubt on the continued viability of the quota and price support system." | Present verbatim in FR Apr. 4, 2005 (Cost/Benefit Assessment section) | **Verbatim** |
| Price support made U.S. leaf costlier than imports; import limits eased | FR: "Largely because of the CCC price support program, domestic tobacco is higher-priced than imported tobacco ... import restrictions have been reduced and demand for domestic tobacco declined in favor of cheaper imports." | Supported (the FR does not name cigarette makers as the buyers; the post's wording is a fair reading) |
| 1938 Act quotas; later laws added price support | FR: quota and price support programs "authorized by Title III of the Agricultural Adjustment Act of 1938 ... and the Agricultural Act of 1949" | Supported |
| About $9.6 billion in payments | FR: "The total of payments to quota owners and producers is about $9.6 billion" | **Match** |
| Money came from assessments, "not from taxpayers" | FR: funding "primarily derived from assessments levied upon manufacturers and importers." Snell 2025: "Unlike other direct government payments to farmers which were provided by taxpayer dollars, the tobacco buyout ... was funded by assessments on domestic tobacco companies" | Supported by Snell 2025. The FR says "primarily," so the post is slightly firmer than the FR (see note C) |
| Oct. 22, 2004; $7 and $3 a pound; 10 years; 2005 crop | Pub. L. 108-357: "Approved October 22, 2004"; "$7.00 per pound"; "$3.00 per pound"; "fiscal years 2005 through" [2014]; sec. 643 "2005 and subsequent crops" | **Match** |
| 1929-1932: prices fell more than 50%, net income fell more than two-thirds; two-thirds grower vote (ERS AIB-485) | **Could not check.** ageconsearch.umn.edu returned a bot check to curl and HTTP 403 to the fetch tool | **Blocked.** See below |
| 100 acres corn / 50 acres hay = 5 acres burley; quote "do not offer a viable alternative to most small Kentucky farms" | AEC-83 (Snell and Goetz, copyright 1997): "farmers would have to produce around 50 acres of either hay or double-crop wheat and soybeans or 100 acres of corn to generate the same net return to land, capital and management of 5 acres of burley tobacco." The quote is present verbatim (it refers to "Other traditional Kentucky crops, such as corn, soybeans, and wheat") | **Match / verbatim** |
| Quota rent and sale only within the county; sale from the 1991 crop | AEC-76: sale "within the same county," taking effect "for the 1991 and subsequent crops"; before that, holders were "forced to rent or lease their quota to another grower in the same county" | **Match** |
| Kentucky in the 1990s: a quarter to a third of burley quota rented | Snell and Green, 2000, Table 2, percent of effective quota leased: 25.3, 24.1, 26.8, 29.5, 32.3, 30.0, 25.2, 27.1, 28.3 (1991-1999); 35.5 (2000) | Supported (1992 is 24.1%, just under a quarter) |
| Quote: tobacco "has been the mainstay of agriculture in the county" | Owsley ADC plan: "Tobacco has been the mainstay of agriculture in the county until now." | Verbatim, but cut before "until now" (see note A) |
| Vegetables and cattle "almost always in addition to tobacco" | ADC: "these alternatives were almost always in addition to tobacco" | **Match** (paraphrase, no quote marks) |
| Quote: "was one of the most tobacco dependent counties but now has no Tobacco on record being produced" | Present verbatim; the next sentence is "This accounts for the majority of the county's loss of farm income." | **Verbatim**; the "most of the county's loss of farm income" paraphrase is supported |
| No large plants; 25 minutes or more to work; p. 2 | ADC PDF page 2: "Owsley County has no large manufacturing plants and many Owsley Countians drive 25 minutes or more to work each day" | **Match** |
| Quote: "drove up the price of coal and generated an enormous boom in the coal economy"; 1983 bust | Black, McKinnish and Sanders: present verbatim; "By 1983, however, oil prices had declined, alternative mines had opened in the western United States, and improvements in mining technology had reduced the demand for coal workers. The coal boom reversed into a bust." | **Verbatim / match** |
| Population 8,957 (1940), 5,023 (1970, 44% lower), 5,709 (1980), 5,036 (1990) | Census county file ky190090.txt (Wayback): 1940 8957, 1970 5023, 1980 5709, 1990 5036; 5023/8957 − 1 = −43.9% | **Match** |
| Quote: "Quotas dropped substantially in 1999 as manufacturers lowered purchase intentions in response to declining cigarette consumption in the U.S. and lower export volume" | ERS Agricultural Outlook, Jan.-Feb. 2000 (curl got a bot check; the fetch tool returned the PDF, which I parsed locally). Present verbatim | **Verbatim** |
| Burley quota "set mostly from how much leaf cigarette makers said they planned to buy, plus exports" | Same source: quotas "are determined by manufacturers' purchase intentions, loan stocks, exports, and some discretion by the Secretary of Agriculture" | Supported; the post leaves out loan stocks |
| Work rule from Jan. 1, 2027; states can start sooner; exemption to end of 2028 for good faith; CBO $326 billion over 10 years | KFF 2025: "starting January 1, 2027, with the option for states to implement requirements earlier"; "until no later than December 31, 2028, if the state is demonstrating a 'good faith' effort"; "$326 billion over ten years" | **Match** |
| "the largest savings in the law" | KFF: work requirements are "the largest source of Medicaid savings" and "the largest share of the estimated $911 billion in total Medicaid cuts" | **Wording difference** (see note B) |
| Kentucky: 19-64, income-only, 80 hours, month before applying, 3 of 6 months before renewing; exemptions (SSI or Social Security disability, medically frail, parent or caregiver of a child 13 or younger or of a disabled person, high-unemployment short-term exception) | KHBE "Medicaid Changes" page (curl worked): all present | **Match** |
| "Starting the same day, these adults will also renew their coverage every six months" | KHBE: "If you enroll on or after January 1, 2027, you will renew your Medicaid every six months. If you were already enrolled before January 1, 2027, you will keep your current 2027 renewal month. After your eligibility is renewed, you will move to the six-month renewal." | **Nuance** (see note D) |
| Owsley 57% of adults 25-54 with a job vs. Kentucky 76% | ACS 2020-2024 B23001, recomputed: Owsley 56.56%, Kentucky 75.96% | **Match** |
| Arkansas: 18,164 lost coverage in 2018 | KFF 2019 PDF: "A total of 18,164 individuals lost coverage in 2018" | **Match** |
| Sommers et al., NEJM 2019 (>95%, no employment change) | Not attempted: DATASETS says the journal page blocks automated reads, and these are paraphrased without quote marks | Not checked |

### Blocked source: ask Eric

- **ERS AIB-485 (1984)**, https://ageconsearch.umn.edu/record/305760/files/aib485.pdf. Look for three things:
  - A sentence saying farm prices fell by more than half (more than 50%) from 1929 to 1932.
  - A sentence saying farm operators' net income fell by more than two-thirds over 1929-1932.
  - A sentence saying tobacco marketing quotas took effect only when two-thirds of growers voting in a referendum approved them.

### Notes on wording, not numbers

- **A. "mainstay" quote.** The source sentence ends "...the mainstay of agriculture in the county until now." The post's quote is verbatim, but it ends before "until now." In the post, the quote describes the quota years, which fits the source's meaning, so this looks acceptable. Eric may want to know about the cut.
- **B. "the largest savings in the law."** KFF says the work rule is the largest source of savings among the law's *Medicaid* provisions, not among the whole law. A suggested fix is "the largest Medicaid savings in the law."
- **C. "not from taxpayers."** Snell (2025) supports this as written. The Federal Register, also cited, says "primarily derived from assessments."
- **D. Six-month renewals.** For adults already enrolled, the change starts at their first renewal in 2027, not on Jan. 1. People who enroll on or after Jan. 1 renew every six months from the start.

## 7. Chart alt text vs. chart CSVs

| Chart | Result |
|---|---|
| 00-key-measures | All match: income $22,188 → $22,200 and $80,734 → $80,700; poverty 36.1/12.5 → 36/12; unemployment 12.6/5.2 → 13/5; SNAP 37.8/12.1 → 38/12; vacant 23.6/10.1 → 24/10; life expectancy 72.4/78.7; fair or poor 33.4/19.2; diabetes 18.2/12.1; blood pressure 46.7/32.9 → 47/33; mental distress 20.1/17.0 |
| 00b-locator | Two tracts, as stated |
| 01b-county-population | 6,874 (1900), 8,957 (1940), 5,023 (1970, "about 5,000"), 5,709 (1980, "about 5,700"), 4,051 (2020). Match |
| 04-tobacco | 1,961,000 (1972, "about 2.0 million"), 2,600,000 (1982), 1,553,000 (1999, "1.6 million"), 204,800 (2005, "205,000"), 215,000 (2014). All farms 260/227/195/163/153/84; tobacco farms 222/163/26/15. Match. The body text also matches: the minimum for 1972-1999 is 1,233,000 (1986), within "about 1.2 million"; 2000 is 870,600 ("0.9 million") |
| 05-transfers-share | Owsley 34.24, 47.87, 49.90, 58.77, 64.32; Kentucky 9.72 → 10 and 26.83 → 27; U.S. 7.88 → 8 and 18.67 → 19. The CSV also matches my BEA recompute. Match |
| 06-medicaid-earnings | Earnings 12.814/30.066/39.831 and Medicaid 4.37/32.424/56.492. Match, and they agree with BEA |
| 07-coverage | Medicaid 57.1/24.0/15.8 → 57/24/16; uninsured 8.0/8.3/11.7 → 8/8/12; job 56.6/76.0/79.5 → 57/76/79. The U.S. CSV value 79.5 would round to 80, but the API value is 79.493, so 79% is right. My ACS recompute: Owsley 57.11/7.97/56.56, Kentucky 24.03/8.33/75.96, U.S. 15.83/11.75/79.49. Match |

## Differences found

No number differences. Wording items for Eric: B (largest savings "in the law" vs. Medicaid savings), D (the six-month renewal start for current members), A and C (minor). Still open: the AIB-485 sentences, which need a manual check.
