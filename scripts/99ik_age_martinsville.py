"""People ages 25-54 and 65+ in Martinsville city and Henry County together, 1969-2024 (Eric's request, 2026-12-09).

Source: NCI SEER U.S. county population estimates, single ages (Census Bureau estimates; 1969-2024 file,
va.1969_2024.singleages.through89.90plus.txt.gz). Layout per the SEER data dictionary: year 1-4, state FIPS 7-8,
county 9-11, age 17-18 (00-90, 90 = 90+), population 19-26. SEER combines Henry County (089) and Martinsville city (690)
as county 913 for 1969-1979 (SEER "Modifications to the County Population Data"); from 1980 they are separate and summed.
Outputs: analysis/spotlight/age_martinsville.csv; chart 05b-age (both age groups, Eric's pick 2026-12-09) in the new site design.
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
pk = int(A.age_25_54.idxmax()); last = int(A.index.max()); first = int(A.index.min())
ch = 100 * (A.age_25_54[last] / A.age_25_54[pk] - 1)
fig, ax = d4.figure(); rows = []
for col, slot, lab in (("age_25_54", 0, "Ages 25 to 54"), ("age_65_plus", 1, "Ages 65\nand older")):
    ax.plot(A.index, A[col], color=d4.SERIES[slot])
    d4.label_end(ax, last, A[col][last], f"{lab}\n{A[col][last]:,.0f}", slot, dx_pt=10)
    ax.annotate(f"{A[col][first]:,.0f}", (first, A[col][first]), xytext=(4, -24), textcoords="offset points",
                color=d4.SERIES_TEXT[slot], fontsize=d4.NOTE_PT, fontweight="semibold")
    rows += [(str(k), int(v), lab.replace("\n", " ")) for k, v in A[col].items()]
ax.annotate(f"{A.age_25_54[pk]:,.0f} in {pk}", (pk, A.age_25_54[pk]), xytext=(0, 12), textcoords="offset points", ha="center",
            color=d4.SERIES_TEXT[0], fontsize=d4.NOTE_PT, fontweight="semibold")
ax.set_ylim(0, 36000); ax.set_xlim(first, last); ax.yaxis.set_major_formatter(com)
d4.save(fig, OUT / "05b-age.png"); plt.close(fig)
pd.DataFrame(rows, columns=["date", "value", "series"]).to_csv(OUT / "05b-age.csv", index=False)
t = "Fewer people of working age, more people 65 and older"
d4.write_meta(OUT / "05b-age", title=t,
              caption=f"People living in Martinsville city and Henry County together, July of each year, {first}-{last}. "
                      f"People 65 and older were {A.share_65_plus[first]:.0f}% of residents in {first} and {A.share_65_plus[last]:.0f}% in {last}.",
              source="NCI SEER U.S. county population estimates by single year of age (Census Bureau estimates), 1969-2024",
              alt=f"Line chart titled \"{t}.\" Martinsville and Henry County together. People ages 25 to 54: {A.age_25_54[first]:,.0f} in {first}, "
                  f"a peak of {A.age_25_54[pk]:,.0f} in {pk} and {A.age_25_54[last]:,.0f} in {last}, {abs(ch):.0f}% below the peak. "
                  f"People 65 and older: {A.age_65_plus[first]:,.0f} in {first}, {A.age_65_plus[1990]:,.0f} in 1990 and {A.age_65_plus[last]:,.0f} in {last}.",
              width="column", data_through=str(last), cadence="yearly")
print(A.loc[[1969, 1990, pk, 2024]].round(1))
