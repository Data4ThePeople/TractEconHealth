# Independent tie-out: Lake View schools, Barton distance, War Department

Code: `check.py` (CCD scan). Raw pulls in `raw/`. Values in `results.csv`.
Portal "year" is the fall of the school year (2004 = 2004-05). Status codes are from
https://educationdata.urban.org/api/v1/api-values/?format_name=school_status (1 Open, 2 Closed, 5 Changed agency).

## 1. Lake View schools, CCD 2003-2007: PASS
| School year | School | District | Enrollment | Status |
|---|---|---|---|---|
| 2003-04 | Lake View Elementary | Lake View (0507650) | 72 | 1 Open |
| 2003-04 | C.V. White High | Lake View | 92 | 1 Open |
| 2004-05 | Lake View Elementary | Barton-Lexa (0502730) | 34 | 5 Changed agency |
| 2004-05 | C.V. White High | Barton-Lexa | 68 | 5 Changed agency |
| 2005-06 | both | Barton-Lexa | -2 (not applicable) | 2 Closed |
| 2006-07, 2007-08 | both | not listed | | |

The claim holds: students reported under Barton-Lexa in 2004-05 (102 total), closed in 2005-06.

## 2. Current schools: PASS
The latest CCD year (2024-25) lists two schools for Barton School District (renamed from Barton-Lexa
in 2023): Barton Elementary and Barton High. Both are at 9546 Hwy 85 S (34.5521, -90.7660).
The 2022 and 2023 files give the city as Barton; 2024 gives Lexa (the mailing city).
The site is 0.3 mile from the Barton hamlet point in OpenStreetMap. Barton is unincorporated
and is not a Census place.

## 3. Road distance: PASS
OSRM driving routes:
- Lake View city Census centroid (2024 Gazetteer, 34.42116, -90.813314) to the schools: 10.72 miles.
- Old Lake View school site (14582 Hwy 44, 34.415211, -90.80224, from 2003 CCD) to the schools: 10.63 miles.
"About 11 miles by road" is right.

## 4. "U.S. War Department": PASS
The cabinet department was formally the Department of War and was commonly called the War
Department from 1789 to 1947, so both names are correct for 1919. The Encyclopedia of Arkansas page
returned a Cloudflare block, so its wording could not be read here; check it at
https://encyclopediaofarkansas.net/entries/elaine-massacre-of-1919-1102/ (search "War").
