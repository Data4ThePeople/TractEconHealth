"""McDowell County (R007): did any other industry grow to replace mining jobs? (2026-12-06)

BEA CAEMP25S (1969-2000, SIC) and CAEMP25N (2001-2022, NAICS), West Virginia files, county 54047.
Jobs located in the county (place of work), wage and salary jobs plus the self-employed.
Total employment (line 10) is defined the same way in both files. Mining is line 200 in both
(SIC "Mining"; NAICS "Mining, quarrying, and oil and gas extraction"). "All other jobs" = total minus mining,
blank when mining is withheld as (D). The two industry systems are not spliced; the chart breaks at 2001.

Outputs: analysis/spotlight/industry_jobs_mcdowell.csv; posts/spotlight-mcdowell-county/images/02c-jobs-other.png
"""
import csv, io, sys, zipfile
from pathlib import Path
import pandas as pd, matplotlib.pyplot as plt
sys.path.insert(0, str(Path(__file__).parent))
from common import ROOT, RAW
from plot_style import use_house_style, titleblock, credit, INK, INK_DIM, GRID, BLUE, MAGENTA, SURFACE

A = ROOT / "analysis/spotlight"; OUT = ROOT / "posts/spotlight-mcdowell-county/images"; FIPS = "54047"


def bea(zipname, member, system):
    rows = list(csv.reader(io.StringIO(zipfile.ZipFile(RAW / "bea" / zipname).read(member).decode("latin1"))))
    h = [c.strip() for c in rows[0]]; yrs = [c for c in h if c.isdigit()]; out = []
    for r in rows[1:]:
        if len(r) < len(h) or r[0].strip().strip('"') != FIPS: continue
        d = dict(zip(h, r))
        for y in yrs:
            v = d[y].strip()
            out.append(dict(system=system, line=int(d["LineCode"]), industry=d["Description"].strip(), year=int(y),
                            jobs=float(v) if v.lstrip("-").isdigit() else None, flag=None if v.lstrip("-").isdigit() else v))
    return pd.DataFrame(out)


E = pd.concat([bea("CAEMP25S.zip", "CAEMP25S_WV_1969_2000.csv", "SIC"),
               bea("CAEMP25N.zip", "CAEMP25N_WV_2001_2022.csv", "NAICS")])
E.to_csv(A / "industry_jobs_mcdowell.csv", index=False)

tot = E[E.line == 10].set_index("year").jobs
mine = E[E.line == 200].set_index("year").jobs
gov = E[E.line.isin([900]) & (E.system == "SIC") | (E.line == 2000) & (E.system == "NAICS")].set_index("year").jobs
S = pd.DataFrame({"total": tot, "mining": mine, "other": tot - mine, "government": gov})
S["system"] = ["SIC" if y <= 2000 else "NAICS" for y in S.index]
S.to_csv(A / "jobs_mining_other_mcdowell.csv")
for y in (1969, 1976, 1980, 1990, 2000, 2001, 2022):
    print(y, S.loc[y].to_dict())

# chart: mining jobs and all other jobs in the county
use_house_style()
fig, ax = plt.subplots(figsize=(10, 6.2)); fig.subplots_adjust(left=0.09, right=0.84, top=0.73, bottom=0.12)
for col, c, nm, yrs in (("mining", BLUE, "Mining jobs", ((1969, -30), (1976, 9), (1990, 9), (2022, 9))),
                        ("other", MAGENTA, "All other jobs", ((1969, 9), (1980, 9), (1990, 9), (2022, 9)))):
    for sysname in ("SIC", "NAICS"):
        s = S[S.system == sysname][col]  # keep NaN so withheld years show as gaps
        ax.plot(s.index, s.values, color=c, lw=2)
        ax.plot(s.index, s.values, "o", ms=2.5, color=c)  # single years between withheld years
    s = S[col]
    for y, dy in yrs:
        ax.plot([y], [s[y]], "o", ms=6, color=c, mec=SURFACE, mew=1.5)
        ax.annotate(f"{s[y]:,.0f}\n{y}", (y, s[y]), xytext=(0, dy), textcoords="offset points", ha="center", color=INK, fontsize=9.5)
    ax.annotate(nm, (2022, s[2022]), xytext=(12, 0), textcoords="offset points", va="center", color=c, fontsize=10, annotation_clip=False)
ax.set_xlim(1966, 2025); ax.set_ylim(0, 11500)
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:,.0f}"))
ax.grid(axis="y", color=GRID, linewidth=0.6); ax.tick_params(length=0)
for sp in ("left", "bottom"): ax.spines[sp].set_color(GRID)
titleblock(fig, "As mining jobs fell, other jobs in McDowell did not grow",
           "Jobs located in McDowell County, 1969 to 2022, counting the self-employed. All other jobs = all jobs minus\n"
           "mining. Industry codes changed in 2001, so the lines break there. Gaps are years the data is withheld; dots are single years.")
credit(fig, "Source: U.S. Bureau of Economic Analysis, tables CAEMP25S (1969-2000) and CAEMP25N (2001-2022).")
fig.savefig(OUT / "02c-jobs-other.png"); plt.close(fig)
print("ok")
