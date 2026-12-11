# Independent tie-out: proposed "either test" work-rule exemption

Run December 11, 2026, by a fresh agent that did not open the project's scripts, data or analysis outputs. Inputs were only the method in `DATASETS.md` ("Medicaid work rule" section) and the claims in `analysis/workrule/findings.md` ("The proposed rule: exempt if either test is met").

## How it was recomputed

- BLS API v2: `LNU04000000` and `LAUCN<fips>0000000003` for every non-Puerto Rico county in the ACS county list (3,144 series; only Kalawao County, HI returned no data). Simple mean of the 11 published monthly rates, February 2025 to January 2026 (October 2025 is "-", lapse in appropriations).
- Census API, ACS 2024 5-year: C18120_001/003 (county and U.S.), B23001 cells for ages 20-64 (male 010-066, female 096-152), C27007_007 + C27007_017. Margins combined as root sum of squares, with negative MOE codes (controlled cells) treated as 0.
- Cut-offs compared at full precision, no rounding.
- Expansion universe: 50 states + DC minus AL, FL, GA, KS, MS, SC, TN, TX, WI, WY.

Own code and raw pulls: `~/.claude/jobs/7509953d/tmp/indep_either/` (not in the repo).

## Cut-offs

| Item | Recomputed |
|---|---|
| U.S. rate, mean of 11 months | 4.318181...% |
| Unemployment cut-off, min(8, 1.5 x U.S.) | 6.477272...% |
| U.S. share without a job (C18120) | 25.748986...% |
| No-job cut-off, 1.5 x U.S. share | 38.623479...% |
| 8% arm scaled (share x 8 / U.S. rate) | 47.703...% (not binding) |

Counties in the full universe: 3,143. Expansion counties: 2,173. Whitley County, KY: 38.62297%, just under the cut-off, as the method says.

## Results vs. claims

| Claim | Claimed | Recomputed | Match |
|---|---|---|---|
| Today's rule: counties / states | 121 / 24 | 121 / 24 | Yes |
| Today's rule: people 20-64 / Medicaid 19-64 | 5,414,103 / 1,773,640 | 5,414,103 / 1,773,640 | Yes |
| Either test: counties / states | 235 / 28 | 235 / 28 | Yes |
| Either test: people 20-64 | 6,499,018 (±10,177) | 6,499,018 (±10,177) | Yes |
| Either test: Medicaid 19-64 | 2,125,037 (±10,814) | 2,125,037 (±10,814) | Yes |
| Added: counties / states / people / Medicaid | 114 / 19 / 1,084,915 / 351,397 | 114 / 19 / 1,084,915 / 351,397 | Yes |
| Share of 2,173 counties | 10.8% | 10.81% | Yes |
| Share of people 20-64 | 4.6% | 4.61% | Yes |
| Share of Medicaid count | 8.3% | 8.33% | Yes |
| With GA and WI: counties / states | 250 / 30 | 250 / 30 | Yes |
| With GA and WI: people / Medicaid | 6,583,968 / 2,137,645 | 6,583,968 / 2,137,645 | Yes |

## State rows (today / added / total / people 20-64 / Medicaid 19-64)

| State | Recomputed | Match |
|---|---|---|
| KY | 10 / 23 / 33 / 313,018 / 127,596 | Yes |
| MI | 28 / 0 / 28 / 491,680 / 139,151 | Yes |
| CA | 21 / 1 / 22 / 3,089,740 / 966,759 | Yes |
| WV | 5 / 13 / 18 / 143,168 / 48,644 | Yes |
| LA | 5 / 11 / 16 / 155,138 / 54,440 | Yes |
| VA | 2 / 13 / 15 / 149,743 / 36,521 | Yes |
| AR | 2 / 12 / 14 / 91,642 / 27,668 | Yes |
| AK | 13 / 0 / 13 / 41,646 / 15,525 | Yes |
| SD | 0 / 8 / 8 / 19,996 / 4,562 | Yes |
| MO | 1 / 7 / 8 / 59,110 / 11,521 | Yes |

These 10 are also the top 10 states by qualifying counties (SD and MO tie at 8; NM is next at 7).

## Differences

None. Every checked number matches exactly.

## Notes

- Close calls at full precision: Lincoln County, MT (6.4818%, passes unemployment), Monroe County, OH and Tehama County, CA (6.4636%, fail). On the no-job test: Whitley County, KY (38.6230%, fails), Alexander County, IL (38.608%, fails on this test but passes unemployment), Dillingham Census Area, AK (38.642%, passes). Rounding either cut-off would change these.
- The ±10,177 margin on people 20-64 depends on treating B23001 cells with MOE code -555555555 (865 county cells) as 0. Including the code as a number gives a nonsense margin.
- The `DATASETS.md` bullet on the share without a job ends with a doubled period ("38.6235%..").
