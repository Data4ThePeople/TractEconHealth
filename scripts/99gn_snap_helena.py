"""SNAP participation in Phillips County, AR (Helena-West Helena and Elaine, R030), January and July, 1989-2025.

Source: USDA Food and Nutrition Service, "Bi-Annual (January and July) State Project Area/County Level Participation
and Issuance Data" (form FNS-388A), one zip of all periods:
https://www.fns.usda.gov/sites/default/files/resource-files/snap-zip-fns388a-2.zip (from
https://www.fns.usda.gov/pd/supplemental-nutrition-assistance-program-snap). The "-2" in the file name changes with
each FNS release. Phillips County is the row whose code starts 0510701 ("AR EBT PHILLIPS COUNTY"); Arkansas is every
row whose code starts 05. Persons and households are the "Calc: SNAP Total PA and Non-PA" columns. FNS notes the data
are subject to revision. Cached in data/raw/snap/.
Arkansas monthly persons, fiscal years 2025-2026, from the FNS state-level national data zip
https://www.fns.usda.gov/sites/default/files/resource-files/snap-zip-fy69tocurrent-11.zip (files FY25.xlsx and
FY26.xlsx, sheet SWRO, the Arkansas block; the "-11" changes with each release). Recent months are preliminary.
Output: analysis/spotlight/snap_helena.csv (period, year, month, area, persons, households)
        analysis/spotlight/snap_arkansas_monthly.csv (month, persons, households)
"""
import io, re, sys, zipfile
from pathlib import Path
import pandas as pd, requests
sys.path.insert(0, str(Path(__file__).parent))
from common import ROOT, RAW

D = RAW / "snap"; D.mkdir(parents=True, exist_ok=True)
Z = D / "snap-zip-fns388a-2.zip"
if not Z.exists():
    r = requests.get("https://www.fns.usda.gov/sites/default/files/resource-files/snap-zip-fns388a-2.zip", timeout=300)
    r.raise_for_status(); Z.write_bytes(r.content)
rows = []
with zipfile.ZipFile(Z) as z:
    for name in z.namelist():
        m = re.match(r"(?i)(jan|jul)\w* (\d{4})\.xlsx?$", Path(name).name)
        if not m:
            continue
        x = pd.read_excel(io.BytesIO(z.read(name)), header=None)
        hdr = x.index[x[0].astype(str).str.startswith("Substate")][0]
        cols = {c: str(x.iat[hdr, c]) for c in x.columns}
        cp = [c for c, v in cols.items() if "Total PA and Non-PA People" in v][0]
        ch = [c for c, v in cols.items() if "Total PA and Non-PA Households" in v][0]
        b = x.iloc[hdr + 1:]; code = b[0].astype(str).str[:7]
        mon, yr = m.group(1).title(), int(m.group(2))
        for area, sel in (("Phillips County", code == "0510701"), ("Arkansas", code.str[:2] == "05")):
            q = b[sel]
            rows.append(dict(period=f"{mon} {yr}", year=yr, month=1 if mon == "Jan" else 7, area=area,
                             persons=int(pd.to_numeric(q[cp], errors="coerce").sum()),
                             households=int(pd.to_numeric(q[ch], errors="coerce").sum()), rows=len(q)))
S = pd.DataFrame(rows).sort_values(["area", "year", "month"])
S.to_csv(ROOT / "analysis/spotlight/snap_helena.csv", index=False)
print(S[S.year >= 2010].pivot_table(index=["year", "month"], columns="area", values="persons").to_string())

ZS = D / "snap-zip-fy69tocurrent-11.zip"
if not ZS.exists():
    r = requests.get("https://www.fns.usda.gov/sites/default/files/resource-files/snap-zip-fy69tocurrent-11.zip", timeout=300)
    r.raise_for_status(); ZS.write_bytes(r.content)
mrows = []
with zipfile.ZipFile(ZS) as z:
    for fy in ("FY25.xlsx", "FY26.xlsx"):
        name = [n for n in z.namelist() if Path(n).name.upper() == fy.upper()][0]
        x = pd.read_excel(io.BytesIO(z.read(name)), sheet_name="SWRO", header=None)
        i = x.index[x[0].astype(str).str.strip() == "Arkansas"][0] + 1
        while str(x.iat[i, 0]).strip() != "Total":
            if str(x.iat[i, 2]).strip() != "--":
                mrows.append(dict(month=str(x.iat[i, 0]).strip(), households=int(x.iat[i, 1]), persons=int(x.iat[i, 2])))
            i += 1
M = pd.DataFrame(mrows); M.to_csv(ROOT / "analysis/spotlight/snap_arkansas_monthly.csv", index=False)
print(M.to_string(index=False))
