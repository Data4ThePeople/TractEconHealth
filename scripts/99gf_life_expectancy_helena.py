"""Phillips County, AR (Helena and Elaine, R030): life expectancy, ranked among U.S. and Arkansas counties.

County Health Rankings & Roadmaps 2026 supplement (analytic_supplement_20260325.csv), measure v147 (life expectancy,
2021-2023, from NCHS death records), county rows with a value; state rows (FIPS ending 000) are left out.
Also the Black and white figures for Phillips County with their confidence intervals.
Tract estimate: USALEEP 2010-2015 (already in history_final.csv, 70.6 years).
Trend: IHME county profile, 2015 (data/raw/ihme/County_Report_Phillips_County_Arkansas.pdf, from
https://www.healthdata.org/sites/default/files/files/county_profiles/US/2015/County_Report_Phillips_County_Arkansas.pdf),
page 1 "Findings: life expectancy" and page 4 diabetes mortality table, read from the PDF text layer below.
Output: analysis/spotlight/life_expectancy_helena.csv (measure, value, note)
"""
import re, sys
from pypdf import PdfReader
from pathlib import Path
import pandas as pd
sys.path.insert(0, str(Path(__file__).parent))
from common import ROOT, RAW

d = pd.read_csv(RAW / "chr/analytic_supplement_20260325.csv", dtype={"fipscode": str}, low_memory=False)
d = d[~d.fipscode.str.endswith("000")].copy()
for c in [c for c in d.columns if c.startswith("v147")]: d[c] = pd.to_numeric(d[c], errors="coerce")
d = d.dropna(subset=["v147_rawvalue"]); F = "05107"; v = d.set_index("fipscode").loc[F]
rows = []
def add(m, x, note=""): rows.append(dict(measure=m, value=x, note=note)); print(f"{m}: {x}  {note}")
add("phillips_le", round(v.v147_rawvalue, 1), f"CI {v.v147_cilow:.1f}-{v.v147_cihigh:.1f}")
lower = (d.v147_rawvalue < v.v147_rawvalue).sum()
add("counties_lower", int(lower), f"of {len(d)} counties with a value")
add("pct_at_or_below", round(100 * (lower + 1) / len(d), 2))
ar = d[d.state == "AR"].sort_values("v147_rawvalue")
add("rank_in_arkansas_lowest_first", int((ar.v147_rawvalue < v.v147_rawvalue).sum() + 1), f"of {len(ar)} Arkansas counties")
add("arkansas_lowest_five", "; ".join(f"{r.county} {r.v147_rawvalue:.1f}" for r in ar.head(5).itertuples()))
add("phillips_le_black", round(v.v147_race_black, 1), f"CI {v.v147_race_black_cilow:.1f}-{v.v147_race_black_cihigh:.1f}")
add("phillips_le_white", round(v.v147_race_white, 1), f"CI {v.v147_race_white_cilow:.1f}-{v.v147_race_white_cihigh:.1f}")
t = "\n".join(pg.extract_text() for pg in PdfReader(RAW / "ihme/County_Report_Phillips_County_Arkansas.pdf").pages)
def block(head):
    b = t.split(head, 1)[1].split("% change 1980-2014", 1)[1].split()
    return dict(female=b[1:6], male=b[7:12])
for sex, (loc, st, nat, rank, chg) in block("FINDINGS: LIFE EXPECTANCY").items():
    add(f"ihme_le_2014_{sex}", float(loc), f"Arkansas {st}, U.S. {nat}; national rank {rank} of 3,142 (1 = highest); change 1980-2014 {chg}%")
for sex, (loc, st, nat, rank, chg) in block("FINDINGS: DIABETES, UROGENITAL").items():
    add(f"ihme_diabetes_mort_2014_{sex}", float(loc), f"per 100,000, age-standardized; Arkansas {st}, U.S. {nat}; rank {rank} of 3,142; change 1980-2014 {chg}%")
pd.DataFrame(rows).to_csv(ROOT / "analysis/spotlight/life_expectancy_helena.csv", index=False)
