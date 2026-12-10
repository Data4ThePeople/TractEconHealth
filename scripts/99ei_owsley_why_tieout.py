"""Tie out the new BEA numbers added to the Owsley post by why-check edits 59, 60, 61 and 70.

Reads the raw BEA zips directly (CAINC30 2025 release, CAINC35 and CAINC45 Oct. 2023
release), recomputes each figure, and writes analysis/spotlight/tieout_owsley_why.csv.
"""
import io
import zipfile

import pandas as pd

RAW = "data/raw/bea"
OUT = "analysis/spotlight/tieout_owsley_why.csv"


def load(table, fname):
    z = zipfile.ZipFile(f"{RAW}/{table}.zip")
    df = pd.read_csv(io.TextIOWrapper(z.open(fname), encoding="latin-1"), dtype=str)
    df["fips"] = df["GeoFIPS"].str.strip().str.strip('"').str.strip()
    df["line"] = df["LineCode"].str.strip()
    return df


def val(df, fips, line, year):
    r = df[(df.fips == fips) & (df.line == str(line))]
    assert len(r) == 1, (fips, line, len(r))
    return float(r[str(year)].iloc[0])


c30 = load("CAINC30", "CAINC30_KY_1969_2025.csv")
c35 = load("CAINC35", "CAINC35_KY_1969_2022.csv")
c45 = load("CAINC45", "CAINC45_KY_1969_2022.csv")
OW, KY = "21189", "21000"
rows = []


def check(label, post, mine, tol):
    rows.append({"check": label, "post": post, "recomputed": round(mine, 3), "pass": abs(post - mine) <= tol})


# Edit 59: per-person comparisons
def pc(fips, df, line, year):
    return val(df, fips, line, year) * 1000 / val(c30, fips, 100, year)

for lab, line, post_ow, post_ky in (("Social Security", 2110, 3849, 3969), ("SSI", 2310, 1379, 262), ("Medicaid", 2220, 14334, 3378)):
    check(f"59 {lab} per person 2022, Owsley", post_ow, pc(OW, c35, line, 2022), 1)
    check(f"59 {lab} per person 2022, Kentucky", post_ky, pc(KY, c35, line, 2022), 1)

tr = lambda f: val(c35, f, 1000, 1969) * 1000 / val(c30, f, 100, 1969)
pi = lambda f: val(c30, f, 10, 1969) * 1000 / val(c30, f, 100, 1969)
ratio_tr = tr(OW) / tr(KY)
ratio_other = (pi(OW) - tr(OW)) / (pi(KY) - tr(KY))
check("59 1969 payments per person, Owsley vs KY (ratio, 'about 50% higher')", 1.50, ratio_tr, 0.05)
check("59 1969 other income per person, Owsley as % of KY", 31, 100 * ratio_other, 0.5)

# Edit 60: Medicaid vs residents' net earnings (CAINC30 line 45)
first = min(y for y in range(1969, 2023) if val(c35, OW, 2220, y) > val(c30, OW, 45, y))
check("60 first year Medicaid > residents' net earnings", 2021, first, 0)
check("60 Medicaid 2021 ($M)", 55.3, val(c35, OW, 2220, 2021) / 1000, 0.05)
check("60 Residents' net earnings 2021 ($M)", 51.1, val(c30, OW, 45, 2021) / 1000, 0.05)

# Edit 61: 2020 changes (CAINC35)
for lab, line, post in (("All payments to people", 1000, 21.2), ("Medicaid", 2220, 8.2), ("Other transfers incl. stimulus", 2700, 3.2),
                        ("Unemployment", 2400, 3.0), ("SNAP", 2330, 2.1)):
    check(f"61 2019-2020 change, {lab} ($M)", post, (val(c35, OW, line, 2020) - val(c35, OW, line, 2019)) / 1000, 0.05)

# Edit 70: farm government payments (CAINC45 line 130), thousands
for y, post in ((2004, 65), (2015, 45)):
    check(f"70 farm government payments {y} ($K)", post, val(c45, OW, 130, y), 0)
mid = [val(c45, OW, 130, y) for y in range(2005, 2015)]
check("70 farm government payments 2005-2014 min ($K)", 271, min(mid), 0)
check("70 farm government payments 2005-2014 max ($K)", 540, max(mid), 0)

out = pd.DataFrame(rows)
out.to_csv(OUT, index=False)
print(out.to_string(index=False))
print(f"{out['pass'].sum()}/{len(out)} pass")
