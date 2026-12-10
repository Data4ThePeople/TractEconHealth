# Health measures for Puerto Rico's 78 municipios: source scan

Research date: December 10, 2026. Web research only. "Verified" means the page or file was fetched
and the claim checked against it today. "UNCONFIRMED" means it came from a search snippet or could
not be opened.

## Ranked table (best usable first)

| # | Source | Measures | Geography | Years | Method | U.S. county match? | Format / access |
|---|---|---|---|---|---|---|---|
| 1 | CDC WONDER, Provisional Mortality Statistics (Multiple Cause of Death), NCHS | All-cause and cause-specific deaths, crude and age-adjusted death rates, any age band (so deaths under 75 can be built) | Municipio of residence ("States and Puerto Rico Residence County") | PR residents 2020 onward; 2018-2024 final, 2025+ provisional | Counts and rates from death certificates; age-adjusted to 2000 U.S. standard | Yes, same database, same method | Web query form, click-through data-use terms, no login. Exports tab-delimited text |
| 2 | Census ACS 5-year (Puerto Rico Community Survey), tables S2701 and S1810 | Percent uninsured; percent with a disability | Municipio (county equivalent, FIPS 72xxx) | 5-year, latest 2019-2023 checked | Survey estimates with margins of error, crude | Yes, same tables for every U.S. county | Census API (key) or data.census.gov, CSV/JSON |
| 3 | PR Departamento de Salud, "Perfil Epidemiológico de la Mortalidad en Puerto Rico, Años 2015-2022" (Feb. 22, 2023) | Deaths, crude and age-standardized death rate (per 1,000), SMR vs San Juan | Municipio and health region | 2022 for municipio table; 2015-2022 for island/region | Age-standardized, direct method, 2000 U.S. standard but only 6 age groups | No, not comparable to NCHS rates (different age groups and population base) | PDF, no login |
| 4 | HRSA Health Professional Shortage Areas (primary care, mental health, dental) | HPSA designation, score, type, FTE, designation population | Geographic, population or facility HPSAs, tagged to municipio FIPS | Current, updated daily | Administrative designations | Yes, same file covers all states | CSV, about 49 MB (primary care), no login |
| 5 | CDC/ATSDR Social Vulnerability Index 2022, Puerto Rico database | Uninsured, disability, poverty, no vehicle, etc. plus PR-only percentile ranks | Tract and municipio | 2022 (ACS 2018-2022) | ACS estimates; ranks are within PR only | Raw percents (EP_ fields) yes; ranks no | CSV, no login |
| 6 | CMS Hospital General Information | Hospital list, type, ownership, emergency services, star rating | Facility with county (municipio) field | File modified Oct. 26, 2026 | Administrative list of Medicare-certified hospitals | Yes | CSV, 1.4 MB, no login |
| 7 | Puerto Rico BRFSS (Departamento de Salud) | Diabetes, obesity, hypertension, etc. | Island; some health-region tables; nothing by municipio found | 2011-2021 trends report; 2023 region tables (UNCONFIRMED) | Weighted survey prevalence, crude | Island figure only vs. state BRFSS | PDF |
| 8 | Census Bureau Community Resilience Estimates for Puerto Rico | Share of people with 0, 1-2, 3+ risk factors (some health-related) | Commonwealth, municipio, tract | 2022 | Modeled from ACS and other inputs | Separate U.S. product exists; PR built separately (UNCONFIRMED whether comparable) | Download from census.gov (file not checked) |
| 9 | Life expectancy by municipio | None published | n/a | n/a | n/a | USALEEP and IHME county files exclude PR | Would have to be built from source 1 |

Sources checked that do NOT cover Puerto Rico: CDC PLACES, County Health Rankings, USALEEP (per brief);
CDC WONDER Underlying Cause of Death (excludes PR residents); CDC/ATSDR Environmental Justice Index
(no ranks for territories); USDA Food Access Research Atlas (50 states and DC only); IHME county life
expectancy files (states and DC).

---

## 1. CDC WONDER, Provisional Mortality Statistics (Multiple Cause of Death)

- Publisher: National Center for Health Statistics (NCHS), CDC.
- Query form: https://wonder.cdc.gov/mcd-icd10-provisional.html
- Documentation: https://wonder.cdc.gov/wonder/help/mcd-provisional.html
- What the help page says (verified): "deaths of Puerto Rico residents from year 2020 through last
  week"; "to break out data by municipio for deaths of Puerto Rico residents, pick 'States and Puerto
  Rico Residence County'"; "County-level data are available for the United States, the District of
  Columbia, and Puerto Rico"; "Puerto Rico deaths and population estimates are available 2020 and later
  years." Rates are available by sex and age for PR, but not by race or Hispanic origin.
- Final vs provisional: final data are listed for 2018-2024 (2024 final released Feb. 2026);
  provisional for 2025 onward.
- Rates: crude and age-adjusted, 2000 U.S. standard population by default, with 95% confidence
  intervals. This is the same method used for every U.S. county, so a municipio rate can sit next to a
  U.S. county rate.
- Suppression: counts of 1-9 deaths are suppressed. Rates are flagged unreliable when the 95%
  confidence interval width exceeds 160% of the rate.
- Population denominators: Census Vintage 2023 PR municipio estimates, also queryable at
  https://wonder.cdc.gov/puerto-rico-population.html (help: https://wonder.cdc.gov/wonder/help/puerto-rico.html).
- Practical notes: pool 2020-2024 to keep small municipios (Culebra, about 1,700 people; Vieques)
  above suppression. 2020-2022 include COVID-19 and the 2022 excess (Hurricane Fiona period), so
  a five-year pool is safer than one year. Premature death can be built as an age-adjusted rate for
  ages under 75, the same way for U.S. counties. The WONDER API is known to return national data only
  (UNCONFIRMED on the help page, which does not mention the API); plan on the web form.
- An older help URL, https://wonder.cdc.gov/wonder/help/mcd-puerto-rico.html ("DRAFT", 2020 only),
  returned 404 today.
- NCHS also published a PR leading-causes dashboard (island level, 2020-2023):
  https://www.cdc.gov/nchs/data-visualization/leading-causes-of-death/puerto-rico-2020-2023.htm

## 2. Census ACS 5-year (Puerto Rico Community Survey)

- Publisher: U.S. Census Bureau.
- Verified today: `https://api.census.gov/data/2023/acs/acs5/subject?get=NAME,S2701_C05_001E,S1810_C03_001E&for=county:*&in=state:72&key=...`
  returns 78 rows, one per municipio. S2701_C05_001E = percent uninsured (civilian noninstitutionalized);
  S1810_C03_001E = percent with a disability.
- Same variables exist for every U.S. county, so these are a clean national comparison. Disability is
  the closest thing to a health-outcome measure in the ACS. Survey estimates have margins of error
  (the M/MOE fields); small municipios have wide ones.
- Caveat for uninsured: PR's Medicaid-funded Plan Vital covers many residents, so uninsured rates are
  low; this measures coverage, not access.

## 3. PR Departamento de Salud, Perfil Epidemiológico de la Mortalidad, 2015-2022

- Publisher: Departamento de Salud, Oficina de Epidemiología e Investigación. Dated Feb. 22, 2023.
- File: https://www.salud.pr.gov/CMS/DOWNLOAD/7323 (PDF, 67 pages, opened and read). Mirror on the
  Instituto de Estadísticas page:
  https://www.estadisticas.pr.gov/en-us/productos/perfil-epidemiologico-de-la-mortalidad-en-puerto-rico
  (links https://cdn.prod.website-files.com/68f911f0119e84487100c03a/6b0edd4316af82ef104b220d_7323.pdf).
- Table 7: for each of the 78 municipios in 2022: deaths, population, crude rate per 1,000,
  age-standardized rate (ASM) per 1,000, and SMR with 95% CI vs San Juan. Example rows: San Juan 7.6,
  Culebra 11.0 (flagged imprecise), Florida 9.9.
- Method: direct age standardization to the 2000 U.S. standard population, but with only six age
  groups (<20, 20-49, 50-64, 65-74, 75-84, 85+), and a modeled 2022 population (GAM projection from
  Census vintages). Excludes 330 deaths with unknown municipio of residence. Because the age grouping and
  population base differ from NCHS, do not compare these numbers to U.S. county rates. Useful as a
  cross-check on source 1 within PR.
- A 2023 edition (2015-2023, dated Dec. 27, 2024) appears in search results at
  https://www.salud.pr.gov/CMS/DOWNLOAD/9547 but the link returned an empty response today:
  UNCONFIRMED.
- Single year (2022) only at municipio level, and 2022 was an excess-death year.

## 4. HRSA Health Professional Shortage Areas

- Publisher: Health Resources and Services Administration.
- Files (verified, HTTP 200): primary care
  https://data.hrsa.gov/DataDownload/DD_Files/BCD_HPSA_FCT_DET_PC.csv (about 49 MB); mental health
  https://data.hrsa.gov/DataDownload/DD_Files/BCD_HPSA_FCT_DET_MH.csv; dental
  https://data.hrsa.gov/DataDownload/DD_Files/BCD_HPSA_FCT_DET_DH.csv.
- Header checked: includes HPSA Score, HPSA Status, Designation Type, Rural Status, Metropolitan
  Indicator, and "State and County Federal Information Processing Standard Code". The first data row
  is a PR record (Añasco, FIPS 72011), so PR is in the file.
- Filter to HPSA Status = Designated. Measures access, not health. Same file covers U.S. counties.

## 5. CDC/ATSDR Social Vulnerability Index 2022, Puerto Rico

- Publisher: CDC/ATSDR Geospatial Research, Analysis, and Services Program.
- Files (verified, HTTP 200): municipio
  https://svi.cdc.gov/Documents/Data/2022/csv/states_counties/PuertoRico_county.csv (78 municipios,
  header checked); tracts https://svi.cdc.gov/Documents/Data/2022/csv/states/PuertoRico.csv. Also an
  ArcGIS service: https://onemap.cdc.gov/onemapservices/rest/services/SVI/CDC_ATSDR_Social_Vulnerability_Index_2022_Puerto_Rico/FeatureServer
- PR is ranked separately from the U.S.: RPL_ percentiles compare PR places only to each other. The
  EP_ fields (for example EP_UNINSUR, EP_DISABL, EP_POV150) are ACS percents and do match U.S. files.
- This is the main tract-level national product that does include PR (as a separate file).

## 6. CMS Hospital General Information

- Publisher: Centers for Medicare & Medicaid Services, Provider Data Catalog (dataset xubh-q36u).
- File (verified): https://data.cms.gov/provider-data/sites/default/files/resources/d3bf87c5505155f549d603688414f3c6_1793059553/Hospital_General_Information_2.csv
  (this hashed URL changes with each refresh; the stable entry is
  https://data.cms.gov/provider-data/api/1/metastore/schemas/dataset/items/xubh-q36u).
- Checked today: 59 PR facilities (53 acute care, 4 psychiatric, 1 VA, 1 children's) in 24 distinct
  municipios; 20 of the 59 are in San Juan. Has County/Parish and Emergency Services fields.
- Covers Medicare-certified hospitals only. Gives a "has a hospital / distance to hospital" measure.

## 7. Puerto Rico BRFSS

- Publisher: Departamento de Salud (with CDC).
- Trends report 2011-2021: https://www.salud.pr.gov/CMS/DOWNLOAD/8166 (PDF, 32 pages, read). All 13
  tables (uninsured, cost barrier, fair/poor health, cardiovascular, hypertension, cholesterol, asthma,
  depression, arthritis, diabetes, smoking, obesity, flu shot) are island-wide. No region or municipio
  breakdown in this report.
- Health-region tables for 2023 (diabetes and obesity, crude, adults 18+) appear in a Departamento de
  Salud memorial to the PR Senate. Search snippets gave obesity by region (for example Arecibo 39.7%,
  Aguadilla-Mayagüez 31.9%, island 36.0%) and diabetes by region (Arecibo 22.8%). The PDF at
  senado.pr.gov returned 404 today: UNCONFIRMED.
- CDC's public BRFSS file has no sub-state geography for PR. Nothing by municipio was found.
- Bottom line: chronic disease prevalence cannot be ranked by municipio.

## 8. Census Community Resilience Estimates for Puerto Rico

- Publisher: U.S. Census Bureau. Page: https://www.census.gov/programs-surveys/community-resilience-estimates/data/cre-pr.2022.html
- Search results say it covers commonwealth, municipio and tract. Columns and comparability with the
  U.S. CRE were not checked: UNCONFIRMED. Social risk factors, not health outcomes.

## 9. Life expectancy by municipio

- No published source found. USALEEP excludes PR (per brief). IHME's U.S. county life expectancy
  files describe coverage of states and DC; IHME reports PR only as a whole
  (https://healthdata.org/sites/default/files/2024-12/IHME_One-pager_Puerto_Rico_12042024.pdf).
- Departamento de Salud abridged life tables exist for PR as a whole, 1999-2010
  (https://rcm1.rcm.upr.edu/wp-content/uploads/sites/30/2020/04/DS_TablasdeVida_1999-2010.pdf, not opened).
- A municipio figure could be built from source 1 (deaths by age group) and the WONDER PR population
  file, pooling 2020-2024, using an abridged life table. That would be our own estimate and would need
  the same method applied to U.S. counties for a fair comparison.

## Other checks

- Infant mortality by municipio: no current published table found. Island rate from NVSS is about
  7.0 per 1,000 (2020) per HRSA Title V narratives (UNCONFIRMED). WONDER (source 1) can return infant
  deaths by municipio, but counts will mostly be suppressed (1-9). The Departamento de Salud annual
  vital statistics report has not been published past 2016, per Primera Hora reporting
  (https://www.primerahora.com/noticias/gobierno-politica/notas/salud-no-actualiza-informe-anual-de-estadisticas-vitales-desde-2016/).
  A 2022 "Índice Integral de Salud Materna e Infantil por Municipio" is listed in a HRSA Title V
  report (https://mchb.tvisdata.hrsa.gov/Narratives/AnnualReport2/7e5393aa-8b5c-4b21-a894-10a703529c21);
  its contents were not checked: UNCONFIRMED.
- Instituto de Estadísticas annual vital statistics page
  (https://www.estadisticas.pr.gov/en-us/productos/informe-anual-estadisticas-vitales): first page
  lists a 2009-2010 mortality bulletin and annual reports back to 1958; nothing recent seen.
- CDC WONDER Underlying Cause of Death (https://wonder.cdc.gov/wonder/help/ucd-expanded.html):
  excludes residents of PR.
- CDC/ATSDR EJI FAQ (https://atsdr.cdc.gov/place-health/php/eji/eji-frequently-asked-questions.html):
  "does not currently include ranks for U.S. territories."
- USDA Food Access Research Atlas documentation
  (https://www.ers.usda.gov/data-products/food-access-research-atlas/documentation): covers 50 states
  and DC; "U.S. territories are not included."
- County Health Rankings: technical documents describe coverage of counties in the 50 states; no PR
  files found. Not checked against a CHR statement naming PR: UNCONFIRMED.
- HRSA Area Health Resources Files: a 2024 paper used AHRF rows for PR municipios, but HRSA's
  documentation was not checked: UNCONFIRMED.
- Blocked sites: none hit Cloudflare or a login wall. Dead links: senado.pr.gov memorial PDF (404);
  wonder.cdc.gov/wonder/help/mcd-puerto-rico.html (404); salud.pr.gov/CMS/DOWNLOAD/9547 (empty).
