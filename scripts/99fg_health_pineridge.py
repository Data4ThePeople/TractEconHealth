"""Pine Ridge health: alcohol and drugs (H1, H2, H3 fallback). Oglala Lakota County (Shannon County, 46113, until 2015;
46102 after).

H1  IHME county profile, 2015 (data for 2014 and 2012), Oglala Lakota County:
    https://www.healthdata.org/sites/default/files/files/county_profiles/US/2015/County_Report_Oglala_Lakota_County_South_Dakota.pdf
    Read from the PDF text: for each measure and sex, county, South Dakota, national, national rank (of 3,142), % change.
    Deaths are per 100,000 people, age-standardized. Heavy and binge drinking are age-standardized prevalence.
H2  County Health Rankings 2026 release (analytic_supplement_20260325.csv, the file the key table uses): drug overdose
    deaths per 100,000, age-adjusted (v138, 2021-2023), and the share of driving deaths with alcohol involvement (v134,
    2019-2023), for Oglala Lakota County (46102), South Dakota and the U.S. Both come from death records (NCHS mortality
    files; FARS for driving deaths), not models.
Outputs: analysis/spotlight/health_ihme_pineridge.csv, health_chr_pineridge.csv; posts/spotlight-pine-ridge/images/07-liver.png
"""
import re, sys
from pathlib import Path
import numpy as np, pandas as pd, pypdf, matplotlib.pyplot as plt
sys.path.insert(0, str(Path(__file__).parent))
from common import ROOT, RAW
from plot_style import use_house_style, titleblock, credit, INK, INK_DIM, GRID, BLUE, YELLOW, MAGENTA, SURFACE, MUTED

H = RAW / "pineridge/health"; A = ROOT / "analysis/spotlight"; OUT = ROOT / "posts/spotlight-pine-ridge/images/old-style"; OUT.mkdir(exist_ok=True)  # new-design charts: 99fh

# H1: IHME profile
txt = "\n".join(p.extract_text() for p in pypdf.PdfReader(H / "ihme_oglala_2015.pdf").pages)
num = r"\s*\n\s*([-+]?[\d.]+)"
rows = []
for head, key in (("MENTAL AND SUBSTANCE USE DISORDERS MORTALITY", "mental_substance_deaths"),
                  ("CIRRHOSIS AND OTHER CHRONIC LIVER DISEASES MORTALITY", "cirrhosis_deaths"),
                  ("HEAVY DRINKING", "heavy_drinking_pct"), ("BINGE DRINKING", "binge_drinking_pct"),
                  ("LIFE EXPECTANCY", "life_expectancy")):
    block = txt[txt.index("FINDINGS: " + head):]
    for sex in ("Female", "Male"):
        m = re.search(sex + num * 5, block)
        c, s, n, rk, ch = (float(v) for v in m.groups())
        rows.append(dict(measure=key, sex=sex, county=c, south_dakota=s, us=n, rank_of_3142=int(rk), pct_change=ch))
I = pd.DataFrame(rows); I.to_csv(A / "health_ihme_pineridge.csv", index=False); print(I.to_string(index=False))

# H2: County Health Rankings 2026 release
S = pd.read_csv(RAW / "chr/analytic_supplement_20260325.csv", dtype=str, low_memory=False).set_index("fipscode")
want = {"46102": "Oglala Lakota County", "46000": "South Dakota", "00000": "United States"}
C = []
for v, nm in (("v138", "drug_overdose_deaths_per_100k"), ("v134", "alcohol_impaired_driving_deaths_share")):
    for k, area in want.items():
        C.append(dict(measure=nm, area=area, value=float(S.loc[k, f"{v}_rawvalue"]), numerator=S.loc[k, f"{v}_numerator"],
                      denominator=S.loc[k, f"{v}_denominator"], ci_low=S.loc[k, f"{v}_cilow"], ci_high=S.loc[k, f"{v}_cihigh"]))
C = pd.DataFrame(C); C.to_csv(A / "health_chr_pineridge.csv", index=False); print(C.to_string(index=False))

# charts
use_house_style()
def style(a, axis="y"):
    a.grid(axis=axis, color=GRID, linewidth=0.6); a.tick_params(length=0); a.set_axisbelow(True)
    for sp in ("left", "bottom"): a.spines[sp].set_color(GRID)

# 07: liver disease deaths, 2014
L = I[I.measure == "cirrhosis_deaths"].set_index("sex")
fig, ax = plt.subplots(figsize=(10, 5.8)); fig.subplots_adjust(left=0.08, right=0.97, top=0.72, bottom=0.17)
areas = (("county", "Oglala Lakota County", MAGENTA), ("south_dakota", "South Dakota", MUTED), ("us", "United States", INK_DIM))
for i, sex in enumerate(("Female", "Male")):
    for j, (k, nm, c) in enumerate(areas):
        x = i + (j - 1) * 0.27; v = L.loc[sex, k]
        ax.bar(x, v, width=0.25, color=c, label=nm if i == 0 else None)
        ax.annotate(f"{v:.1f}", (x, v), xytext=(0, 5), textcoords="offset points", ha="center", color=INK, fontsize=11)
ax.set_xticks([0, 1]); ax.set_xticklabels(["Women", "Men"], color=INK, fontsize=12); ax.set_ylim(0, 260); style(ax)
ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.08), ncol=3, frameon=False, labelcolor=INK, fontsize=10.5)
titleblock(fig, "In 2014, the death rate from liver disease was the highest of any U.S. county",
           "Deaths from cirrhosis and other chronic liver disease per 100,000 people, age-standardized, 2014.\n"
           "Oglala Lakota County ranked last of 3,142 U.S. counties for both women and men.")
credit(fig, "Source: Institute for Health Metrics and Evaluation (IHME), US County Profile: Oglala Lakota County, 2015.")
fig.savefig(OUT / "07-liver.png"); plt.close(fig)

