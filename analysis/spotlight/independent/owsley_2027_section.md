# Independent tie-out: Owsley "What changes in 2027" (2026-12-11)

Independent pull and code only (no project scripts or data opened). Code and raw pulls:
`~/.claude/jobs/7509953d/tmp/indep_2027/` (acs.py, mcaid.py, bls.py, bls_raw.json, dl/ for law and rule text).

## 1. ACS 2020-2024 5-year (Census API, vintage 2024)

| Claim | Post | Independent | Source | Result |
|---|---|---|---|---|
| Owsley, ages 20-64 with a job | 43% | 42.6% (987 / 2,318) | S2301_C03_021E; B23001 sum matches | Match |
| Kentucky, ages 20-64 with a job | 71% | **70.2%** (S2301_C03_021E; B23001 civ. employed 1,833,779 / 2,612,225) | S2301 / B23001 | **Mismatch** |
| Owsley, ages 19-64, no job and public coverage | 49% | 48.9% ((133 + 1,008) / 2,334) | B27011 (_011 + _016) / _001 | Match |
| Kentucky, same | 17% | 16.7% ((47,442 + 387,724) / 2,612,144) | B27011 | Match |

- Kentucky 71% matches B27011's employed share for ages 19-64 (civilian noninstitutionalized): 71.3%. It does not match the 20-64 table, which gives 70%. Owsley gives 42.6% in both tables, so 43% holds either way. **Recommendation:** use B27011 for both numbers. It covers ages 19 to 64, the rule's own age range, so "43% of adults ages 19 to 64 had a job, compared with 71% in Kentucky" is correct, and the "closest age range in the Census table" clause can go. If the 20-64 table stays, Kentucky should be 70%.
- Margin of error: Owsley's no job plus public count is 1,141, with an MOE of about ±229 (combined from ±85 and ±213), so roughly 49% ± 10 points. "About half" is fair.
- Table: B27011, "Health Insurance Coverage Status and Type by Employment Status," universe civilian noninstitutionalized population 19 to 64. "No job" = unemployed + not in labor force. In the ACS, "public coverage" means Medicaid/means-tested, Medicare and VA care. People can have both public and private coverage.

### Is "on public coverage such as Medicaid" fair?
Yes. In Owsley, 57.1% of all ages 19-64 have Medicaid/means-tested coverage (C27007; Kentucky 24.0%), and 13.9% have Medicare (C27006; Kentucky 5.5%). Medicaid is the main type. A meaningful share of the 49% is on Medicare, though, most likely through disability.

### Does the paragraph wrongly imply these people would lose coverage?
It does not say they would lose coverage, and the next sentence ("Many of them may qualify for an exemption") softens it. But "**each would have to show it**" overstates the burden in two ways:
1. Some of the 49% are not covered by the rule at all: people on Medicare (Kentucky's exemption list includes "Entitled or enrolled in Medicare Part A or enrolled in Part B"), SSI/SSDI recipients, and people on Medicaid through non-expansion categories. The rule applies only to the expansion group.
2. The law and the CMS rule require states to verify exemptions from data they already hold (ex parte) where they can. So not every exempt person has to show it themselves.
Suggested fix: "Some of them are not covered by the rule, such as people on Medicare, and many others may qualify for an exemption, though some would have to prove it." (Eric's prose: send as a numbered edit.)

## 2. High-unemployment exception

### The test in the law
Public Law 119-21, sec. 71119, new SSA sec. 1902(xx)(3)(B)(ii)(II)(bb): a county that, "subject to a request from the State to the Secretary ... has an unemployment rate that is at or above the lesser of-- (AA) 8 percent; or (BB) 1.5 times the national unemployment rate" (139 Stat. 308-309, from the govinfo text).
- "at least 8%, or at least 1.5 times the national rate" means the same as "at or above the lesser of" the two. **The post is correct.**
- Context the post leaves out: the exception is optional. A state must elect short-term hardship exceptions and then ask CMS to apply this one county by county. Kentucky lists it ("very high unemployment") but does not define it.

### CMS guidance
CMS interim final rule, 91 FR 33348 (June 3, 2026), 42 CFR 435.555(d)(3): the state shows, "based on data from the U.S. Bureau of Labor Statistics or another reliable source such as a State labor department," that the county rate is at or above the lesser of 8% or 1.5 times the national rate. The preamble makes BLS LAUS the standard. It lets states submit newer state data, and it says applying the exception is optional for a state even when a county qualifies. Approved counties get an automatic exception with no individual request.
- **The rule does not set an averaging period** (monthly vs. 12-month average) **or say whether to use the seasonally adjusted national rate.** Hardship is defined "for all or part of a month," and the preamble talks about data "for any month." So a state could argue from monthly figures. The only period CMS uses itself is the 2024 annual average, in its burden estimate. I found no later CMS guidance in 2026 that settles this.
- KFF (May 18, 2026) used a 12-month average, Feb 2025-Jan 2026. It did not give the national figure and said CMS guidance "may require a different method." It does not mention Kentucky or Owsley.

### BLS LAUS numbers (API pulled 2026-12-11; Owsley LAUCN211890000000003, not seasonally adjusted)
| Measure | Post | Independent |
|---|---|---|
| Owsley avg, Feb 2025-Jan 2026 (11 months, Oct 2025 not published) | about 5.6% | 5.56% (mean of monthly rates); 5.59% (pooled unemployed / labor force) |
| 1.5 x national avg, same months | about 6.5% | 6.48% with NSA national (LNU04000000, avg 4.32); 6.44% with SA (LNS14000000, avg 4.29) |
| Owsley "near 5%" | near 5% | Latest 12 months (Nov 2025-Oct 2026, Oct 2026 preliminary): 5.0%. Calendar 2025 (11 months): 5.7% |

- 5.6% and 6.5% tie out. "About 6.5%" is right with the NSA national rate. With the SA rate it rounds to 6.4%; either way the gap is about 1 point.
- "Near 5%" fits the latest 12 months but not the 5.6% average given a few sentences earlier. Suggest "between 5% and 6%," or tie it to a stated period.
- **Monthly caveat (this matters for "likely"):** Owsley's rate peaks in winter. By month, it was at or above 1.5 times the national NSA rate in Jan 2025 (6.6 vs 6.60), Feb 2025 (6.8 vs 6.75) and Mar 2025 (6.8 vs 6.30). Against the SA national rate it also qualified in June 2025 (6.2 vs 6.15). From April 2025 through October 2026 there was no month at or above 1.5 times the NSA national rate, and every month in 2026 falls short on both measures. So "would likely not qualify" holds on current data under either method. A monthly test in a weak winter could come close, since the rule starts in January. "Likely" is the right hedge. Consider saying the test's period is not fixed.

### Martinsville link
https://www.data4thepeople.com/p/spotlight-martinsville-henry exists: "Martinsville and Henry County: A Case Study in What the Unemployment Rate Leaves Out" (Dec 10, 2026). It says "the unemployment rate counts only people who are working or looking for work," which supports the post's sentence.

### Kentucky exemption list (khbe.ky.gov)
It includes "Receiving Supplemental Security Income (SSI), Social Security Disability Insurance (SSDI) or Social Security Retirement (SSR) due to disability," medically frail, and parent/caregiver of a child 13 or younger or a person with a disability. The post's summary matches.

## Summary of differences
1. Kentucky "71%" for ages 20-64 should be 70% (S2301). 71% is the B27011 ages 19-64 figure. Recommend B27011 for both, ages 19 to 64.
2. "each would have to show it" overstates the burden (Medicare/SSI people are outside the rule; states must check data first).
3. "near 5%" vs "about 5.6%" in the same paragraph: different periods, not stated.
4. Law test wording is correct. The CMS rule does not fix the averaging period. Monthly data show Owsley met the 1.5x test in early 2025 but not since spring 2025. Conclusion "likely not qualify" stands.
