"""Public schools in Phillips County, AR (Helena-West Helena and Elaine, R030), 1986-2023: schools open and students
enrolled each year, by district.

Source: NCES Common Core of Data (CCD) school directory, via the Urban Institute Education Data Portal API
(https://educationdata.urban.org/api/v1/schools/ccd/directory/{year}/?fips=5). Year = fall of the school year
(2023 = 2023-24). A school counts in Phillips County if its county_code is 5107. CCD has no county_code before
2002; for 1986-2001 a school counts if its district is one of the five with schools in the county in 2002
(Barton-Lexa 0502730, Elaine 0505740, Helena-West Helena 0507680, Lake View 0507650, Marvell 0509510; all of their
schools listed in 1986-2001 are in Phillips County towns). KIPP Delta (0500062) opened in 2002. Enrollment is the CCD fall
membership count; schools with zero or missing enrollment (for example, alternative or career centers) are kept
in the school list but add nothing to enrollment. Raw responses are cached in data/raw/ccd/.
Output: analysis/spotlight/schools_helena.csv (year, district, schools, enrollment)
        analysis/spotlight/schools_helena_list.csv (every school-year row in the county)
"""
import json, sys, time
from pathlib import Path
import pandas as pd, requests
sys.path.insert(0, str(Path(__file__).parent))
from common import ROOT, RAW

D = RAW / "ccd"; D.mkdir(parents=True, exist_ok=True)
A = ROOT / "analysis/spotlight"
PRE2002 = {"0502730", "0505740", "0507680", "0507650", "0509510"}
rows = []
for y in range(1986, 2024):
    f = D / f"schools_ar_{y}.json"
    if not f.exists():
        out, url = [], f"https://educationdata.urban.org/api/v1/schools/ccd/directory/{y}/?fips=5"
        while url:
            r = requests.get(url, timeout=300); r.raise_for_status(); j = r.json()
            out += j["results"]; url = j.get("next"); time.sleep(0.5)
        f.write_text(json.dumps(out))
    for s in json.loads(f.read_text()):
        cc = s.get("county_code")
        if str(cc) == "5107" or (cc is None and y < 2002 and s["leaid"] in PRE2002):
            rows.append(dict(year=y, ncessch=s["ncessch"], school=s["school_name"], leaid=s["leaid"],
                             district=s.get("lea_name"), city=s.get("city_location"),
                             enrollment=s.get("enrollment"), status=s.get("school_status"),
                             charter=s.get("charter")))
L = pd.DataFrame(rows)
L["enroll"] = pd.to_numeric(L.enrollment, errors="coerce").clip(lower=0).fillna(0)
# one name per district (the latest name used)
L["district_now"] = L.leaid.map(L.sort_values("year").groupby("leaid").district.last())
L.to_csv(A / "schools_helena_list.csv", index=False)
S = (L[L.enroll > 0].groupby(["year", "district_now"])
     .agg(schools=("ncessch", "nunique"), enrollment=("enroll", "sum")).reset_index())
S.to_csv(A / "schools_helena.csv", index=False)

pd.set_option("display.width", 250); pd.set_option("display.max_rows", 500)
print(S.pivot(index="year", columns="district_now", values="enrollment").fillna(0).astype(int).to_string())
T = S.groupby("year")[["schools", "enrollment"]].sum()
print(T.to_string())

# schools that closed: last year listed with students, by school
last = L[L.enroll > 0].groupby(["ncessch", "school", "district_now"]).year.agg(["min", "max"]).reset_index()
print(last.sort_values(["max", "district_now"]).to_string(index=False))
