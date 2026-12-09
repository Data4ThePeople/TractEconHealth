"""People ages 25-54 and 65+ in Martinsville city and Henry County together, 1969-2024 (Eric's request, 2026-12-09).

Source: NCI SEER U.S. county population estimates, single ages (Census Bureau estimates; 1969-2024 file,
va.1969_2024.singleages.through89.90plus.txt.gz). Layout per the SEER data dictionary: year 1-4, state FIPS 7-8,
county 9-11, age 17-18 (00-90, 90 = 90+), population 19-26. SEER combines Henry County (089) and Martinsville city (690)
as county 913 for 1969-1979 (SEER "Modifications to the County Population Data"); from 1980 they are separate and summed.
Outputs: analysis/spotlight/age_martinsville.csv; charts 05b-prime-age and 05c-older in the new site design.
"""
import gzip, os, sys
from pathlib import Path
import pandas as pd, matplotlib.pyplot as plt
sys.path.insert(0, str(Path(__file__).parent)); sys.path.insert(0, os.path.expanduser("~/.claude/d4tp-process"))
from common import ROOT, RAW
import d4tp_chart_style as d4

rows = []
with gzip.open(RAW / "age_martinsville" / "va.txt.gz", "rt") as f:
    for line in f:
        fips = line[6:11]
        if fips in ("51913", "51089", "51690"):
            rows.append((int(line[:4]), fips, int(line[16:18]), int(line[18:26])))
D = pd.DataFrame(rows, columns=["year", "fips", "age", "pop"])
assert set(D[D.fips == "51913"].year) == set(range(1969, 1980)) and set(D[D.fips != "51913"].year) == set(range(1980, 2025))
g = lambda q: q.groupby("year")["pop"].sum()
A = pd.DataFrame({"total": g(D), "age_25_54": g(D[D.age.between(25, 54)]), "age_65_plus": g(D[D.age >= 65])})
A["share_65_plus"] = 100 * A.age_65_plus / A.total
A.to_csv(ROOT / "analysis/spotlight/age_martinsville.csv")

d4.use(); OUT = ROOT / "posts/spotlight-martinsville-henry/images"
com = plt.FuncFormatter(lambda v, _: f"{v:,.0f}")
pk = int(A.age_25_54.idxmax()); last = int(A.index.max())
ch = 100 * (A.age_25_54[last] / A.age_25_54[pk] - 1)
fig, ax = d4.figure(); ax.plot(A.index, A.age_25_54, color=d4.ACCENT)
for yy in (1969, pk, last):
    ax.plot([yy], [A.age_25_54[yy]], marker="o", color=d4.ACCENT, mec=d4.BG, mew=1.5)
    ax.annotate(f"{A.age_25_54[yy]:,.0f}" + (f" in {yy}" if yy == pk else ""), (yy, A.age_25_54[yy]), xytext=(0, 12), textcoords="offset points",
                ha="left" if yy == 1969 else ("right" if yy == last else "center"), fontsize=d4.LABEL_PT, fontweight="semibold", color=d4.SERIES_TEXT[0])
ax.set_ylim(0, 40000); ax.set_xlim(1969, last); ax.yaxis.set_major_formatter(com)
d4.save(fig, OUT / "05b-prime-age.png"); plt.close(fig)
pd.DataFrame([(str(k), int(v), "People ages 25 to 54") for k, v in A.age_25_54.items()], columns=["date", "value", "series"]).to_csv(OUT / "05b-prime-age.csv", index=False)
t1 = f"People ages 25 to 54 fell {abs(ch):.0f}% from {pk} to {last}"
d4.write_meta(OUT / "05b-prime-age", title=t1,
              caption=f"People ages 25 to 54 living in Martinsville city and Henry County together, July of each year, {A.index.min()}-{last}.",
              source="NCI SEER U.S. county population estimates by single year of age (Census Bureau estimates), 1969-2024",
              alt=f"Line chart titled \"{t1}.\" People ages 25 to 54 in Martinsville and Henry County together: {A.age_25_54[1969]:,.0f} in 1969, "
                  f"a peak of {A.age_25_54[pk]:,.0f} in {pk}, {A.age_25_54[2000]:,.0f} in 2000, {A.age_25_54[2010]:,.0f} in 2010 and {A.age_25_54[last]:,.0f} in {last}.",
              width="column", data_through=str(last), cadence="yearly")

lo = int(A.age_65_plus.idxmin())
ch2 = 100 * (A.age_65_plus[last] / A.age_65_plus[1969] - 1)
fig, ax = d4.figure(); ax.plot(A.index, A.age_65_plus, color=d4.SERIES[1])
for yy in (1969, 1990, last):
    ax.plot([yy], [A.age_65_plus[yy]], marker="o", color=d4.SERIES[1], mec=d4.BG, mew=1.5)
    ax.annotate(f"{A.age_65_plus[yy]:,.0f}", (yy, A.age_65_plus[yy]), xytext=(0, 12), textcoords="offset points",
                ha="left" if yy == 1969 else ("right" if yy == last else "center"), fontsize=d4.LABEL_PT, fontweight="semibold", color=d4.SERIES_TEXT[1])
ax.set_ylim(0, 20000); ax.set_xlim(1969, last); ax.yaxis.set_major_formatter(com)
d4.save(fig, OUT / "05c-older.png"); plt.close(fig)
pd.DataFrame([(str(k), int(v), "People 65 and older") for k, v in A.age_65_plus.items()], columns=["date", "value", "series"]).to_csv(OUT / "05c-older.csv", index=False)
t2 = f"People 65 and older rose {ch2:.0f}% from 1969 to {last}"
d4.write_meta(OUT / "05c-older", title=t2,
              caption=f"People 65 and older living in Martinsville city and Henry County together, July of each year, {A.index.min()}-{last}. "
                      f"They were {A.share_65_plus[1969]:.0f}% of all residents in 1969 and {A.share_65_plus[last]:.0f}% in {last}.",
              source="NCI SEER U.S. county population estimates by single year of age (Census Bureau estimates), 1969-2024",
              alt=f"Line chart titled \"{t2}.\" People 65 and older in Martinsville and Henry County together: {A.age_65_plus[1969]:,.0f} in 1969, "
                  f"{A.age_65_plus[1990]:,.0f} in 1990, {A.age_65_plus[2010]:,.0f} in 2010 and {A.age_65_plus[last]:,.0f} in {last}, "
                  f"or {A.share_65_plus[1969]:.0f}% of residents in 1969 and {A.share_65_plus[last]:.0f}% in {last}.",
              width="column", data_through=str(last), cadence="yearly")
print(A.loc[[1969, 1980, 1990, pk, 2000, 2009, 2010, 2020, last]].round(1)); print(t1, "|", t2)
