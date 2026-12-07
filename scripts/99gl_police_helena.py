"""Police officers in Helena, West Helena and Helena-West Helena (R030), 1985-2024.

Source: FBI Uniform Crime Reporting, Police Employee (LEOKA) data, via the Crime Data Explorer API
(https://api.usa.gov/crime/fbi/cde/pe/agency/{ORI}?from=1985&to=2024). Counts are full-time sworn officers and
civilian employees each agency reported as of October 31 of each year. Agencies:
  AR0540100  Helena PD through 2005; Helena-West Helena PD from 2007 (the cities merged January 1, 2006)
  AR0540200  West Helena PD through 2005; in 2006 the merged department reported under this code
  AR0540300  Marvell PD (for reference)
Agency names are not in the API response. Each code is matched to its city by the population the FBI lists with
it: 2000 populations of 6,323 (AR0540100) and 8,689 (AR0540200) equal the 2000 census counts for Helena and West
Helena; 2010 populations of 12,282 (AR0540100) and 1,186 (AR0540300) equal the 2010 census counts for
Helena-West Helena and Marvell. Elaine's police department and the Phillips County Sheriff (AR0540000) are not yet
pulled: the API's free demo key allows only a few requests an hour.
A missing year (agency did not report) is left blank. Before 2006, Helena and West Helena are added together.
Raw responses: data/raw/fbi_pe/{ORI}.json.  Output: analysis/spotlight/police_helena.csv
"""
import json, sys
from pathlib import Path
import pandas as pd, requests
sys.path.insert(0, str(Path(__file__).parent))
from common import ROOT, RAW

D = RAW / "fbi_pe"; D.mkdir(parents=True, exist_ok=True)
ORIS = {"AR0540100": "helena", "AR0540200": "west_helena", "AR0540300": "marvell"}
rows = []
for ori, nm in ORIS.items():
    f = D / f"{ori}.json"
    if not f.exists():
        r = requests.get(f"https://api.usa.gov/crime/fbi/cde/pe/agency/{ori}",
                         params={"from": 1985, "to": 2024, "API_KEY": "DEMO_KEY"}, timeout=120)
        r.raise_for_status(); f.write_text(r.text)
    d = json.loads(f.read_text()); a = d["actuals"]; p = d["populations"]["Participated Population"]
    for y in range(1985, 2025):
        k = str(y)
        if a["Male Officers"].get(k) is None: continue
        rows.append(dict(year=y, agency=nm, ori=ori, population=p.get(k),
                         officers=(a["Male Officers"].get(k) or 0) + (a["Female Officers"].get(k) or 0),
                         civilians=(a["Male Civilians"].get(k) or 0) + (a["Female Civilians"].get(k) or 0)))
P = pd.DataFrame(rows)
hw = P[P.agency != "marvell"].groupby("year")[["officers", "civilians", "population"]].sum()
hw["officers_per_1000"] = (1000 * hw.officers / hw.population).round(2)
hw["agencies"] = P[P.agency != "marvell"].groupby("year").agency.apply(lambda s: "+".join(sorted(s)))
hw.reset_index().assign(area="helena_and_west_helena").to_csv(ROOT / "analysis/spotlight/police_helena.csv", index=False)
P.to_csv(ROOT / "analysis/spotlight/police_helena_agencies.csv", index=False)
pd.set_option("display.width", 200)
print(hw.to_string())
