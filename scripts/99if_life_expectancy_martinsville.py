"""Life expectancy for Martinsville city and Henry County, VA, ranked among U.S. counties and within Virginia.

County Health Rankings & Roadmaps 2026 supplement (analytic_supplement_20260325.csv), measure v147 (life expectancy,
2021-2023, from NCHS death records), county rows with a value (Virginia's independent cities count as counties);
state rows (FIPS ending 000) are left out. Ranks: 1 = lowest.
IHME county profiles, 2015 (data/raw/ihme/County_Report_Henry_County_Virginia.pdf and
County_Report_Martinsville_City_Virginia.pdf, from https://www.healthdata.org/sites/default/files/files/county_profiles/US/2015/),
page 1 "Findings: life expectancy" table, read from the PDF text layer: 2014 values, national rank of 3,142
(1 = highest), and percent change 1980-2014.
Output: analysis/spotlight/life_expectancy_martinsville.csv (measure, value, note)
"""
import sys
from pathlib import Path
import pandas as pd
from pypdf import PdfReader
sys.path.insert(0, str(Path(__file__).parent))
from common import ROOT, RAW

d = pd.read_csv(RAW / "chr/analytic_supplement_20260325.csv", dtype={"fipscode": str}, low_memory=False)
d = d[~d.fipscode.str.endswith("000")].copy()
for c in [c for c in d.columns if c.startswith("v147")]: d[c] = pd.to_numeric(d[c], errors="coerce")
d = d.dropna(subset=["v147_rawvalue"]).set_index("fipscode")
st = pd.read_csv(RAW / "chr/analytic_supplement_20260325.csv", dtype={"fipscode": str}, low_memory=False).set_index("fipscode")
rows = []
def add(m, x, note=""): rows.append(dict(measure=m, value=x, note=note)); print(f"{m}: {x}  {note}")
va = d[d.state == "VA"]
for f, nm in (("51089", "henry"), ("51690", "martinsville")):
    v = d.loc[f]
    add(f"{nm}_le", round(v.v147_rawvalue, 1), f"CI {v.v147_cilow:.1f}-{v.v147_cihigh:.1f}")
    lower = int((d.v147_rawvalue < v.v147_rawvalue).sum())
    add(f"{nm}_pct_at_or_below", round(100 * (lower + 1) / len(d), 1), f"{lower} of {len(d)} counties lower")
    add(f"{nm}_rank_in_va_lowest_first", int((va.v147_rawvalue < v.v147_rawvalue).sum() + 1), f"of {len(va)} Virginia counties and cities")
    for r in ("black", "white"):
        add(f"{nm}_le_{r}", round(v[f"v147_race_{r}"], 1), f"CI {v[f'v147_race_{r}_cilow']:.1f}-{v[f'v147_race_{r}_cihigh']:.1f}")
add("virginia_le", round(float(pd.to_numeric(st.loc["51000", "v147_rawvalue"])), 1))
add("us_le", round(float(pd.to_numeric(st.loc["00000", "v147_rawvalue"])), 1))
add("va_lowest_five", "; ".join(f"{r.county} {r.v147_rawvalue:.1f}" for r in va.sort_values("v147_rawvalue").head(5).itertuples()))

for nm, fn in (("henry", "County_Report_Henry_County_Virginia.pdf"), ("martinsville", "County_Report_Martinsville_City_Virginia.pdf")):
    t = PdfReader(RAW / "ihme" / fn).pages[0].extract_text()
    b = t.split("FINDINGS: LIFE EXPECTANCY", 1)[1].split("% change 1980-2014", 1)[1].split()
    for sex, (loc, s, nat, rank, chg) in (("female", b[1:6]), ("male", b[7:12])):
        add(f"ihme_{nm}_le_2014_{sex}", float(loc), f"Virginia {s}, U.S. {nat}; national rank {rank} of 3,142 (1 = highest); change 1980-2014 {chg}%")
pd.DataFrame(rows).to_csv(ROOT / "analysis/spotlight/life_expectancy_martinsville.csv", index=False)
