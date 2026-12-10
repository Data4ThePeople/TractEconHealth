"""Puerto Rico spotlight, health by municipio (Eric, 2026-12-10).

Measure: age-adjusted death rate, all causes, 2020-2024 pooled, for every U.S. county and Puerto Rico municipio, and
the same rate for deaths under age 75 (premature deaths). CDC WONDER does not age-adjust at the county level, so we
apply CDC's own method (direct standardization to the 2000 U.S. standard population, ten-year age groups).

Deaths: CDC WONDER Provisional Mortality Statistics (final data for 2020-2024), grouped by Residence States and Puerto
Rico County and Ten-Year Age Groups, suppressed cells shown (Eric's query, data/raw/pr/Provisional Mortality
Statistics, 2018 through Last Week.csv). WONDER returned no population with this grouping.
Population: Census Bureau Vintage 2024 county and municipio estimates by single year of age (cc-est2024-syasex-*),
July 1 of 2020-2024 summed into person-years.
Suppressed cells (1-9 deaths) are filled with the deaths expected at the national rate for that age group, kept
between 1 and 9; the same rule for every county. Age "Not Stated" deaths are dropped (counted in the log).
Connecticut drops out: WONDER uses the old counties, the 2024 estimates use planning regions.
Rank: each place's rate is placed in the U.S. county distribution (50 states + DC); a high percentile means more
deaths than most U.S. counties after adjusting for age.
Output: analysis/spotlight/pr/aadr_county_2020_2024.csv, health_clusters_pr.csv
"""
import sys
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).parent))
from common import RAW, ROOT
OUT = ROOT / "analysis" / "spotlight" / "pr"
STD = {"1": 13818, "1-4": 55317, "5-14": 145565, "15-24": 138646, "25-34": 135573, "35-44": 162613, "45-54": 134834,
       "55-64": 87247, "65-74": 66037, "75-84": 44842, "85+": 15508}  # 2000 U.S. standard, per million (NCHS)
assert sum(STD.values()) == 1_000_000
U75 = [k for k in STD if k not in ("75-84", "85+")]
BINS = {"1": (0, 0), "1-4": (1, 4), "5-14": (5, 14), "15-24": (15, 24), "25-34": (25, 34), "35-44": (35, 44),
        "45-54": (45, 54), "55-64": (55, 64), "65-74": (65, 74), "75-84": (75, 84), "85+": (85, 85)}

w = pd.read_csv(RAW / "pr" / "Provisional Mortality Statistics, 2018 through Last Week.csv", dtype=str, encoding="latin-1", on_bad_lines="skip")
w = w[w["Residence States and Puerto Rico County Code"].notna() & w.Notes.isna()]
w = w.rename(columns={"Residence States and Puerto Rico County Code": "fips", "Ten-Year Age Groups Code": "age"})
log = [f"WONDER rows: {len(w):,}; counties: {w.fips.nunique():,}; Puerto Rico: {w.fips.str[:2].eq('72').groupby(w.fips).first().sum()}"]
ns = w[w.age == "NS"]; log.append(f"age not stated rows: {len(ns)}, deaths {pd.to_numeric(ns.Deaths, errors='coerce').sum():.0f}")
w = w[w.age.isin(STD)]
w["sup"] = w.Deaths.eq("Suppressed")
w["deaths"] = pd.to_numeric(w.Deaths, errors="coerce")

p = pd.concat(pd.read_csv(f, dtype={"STATE": str, "COUNTY": str}, encoding="latin-1", usecols=["STATE", "COUNTY", "YEAR", "AGE", "TOT_POP"])
              for f in sorted((RAW / "pr" / "syasex").glob("cc-est2024-syasex-*.csv")))
p = p[p.YEAR.between(2, 6)]
p["fips"] = p.STATE + p.COUNTY
p["age"] = pd.cut(p.AGE, [-1, 0, 4, 14, 24, 34, 44, 54, 64, 74, 84, 200], labels=list(STD)).astype(str)
pop = p.groupby(["fips", "age"]).TOT_POP.sum().rename("pop").reset_index()

d = pop[pop.fips.isin(set(w.fips))].merge(w[["fips", "age", "deaths", "sup"]], on=["fips", "age"], how="left")
d["sup"] = d.sup.fillna(False).astype(bool)  # age groups WONDER did not list had zero deaths
miss = sorted(set(w.fips) - set(pop.fips)); log.append(f"WONDER counties with no 2024 estimate (dropped): {len(miss)} {miss[:10]}")
nat = d[~d.sup & ~d.fips.str.startswith("72")].groupby("age").agg(deaths=("deaths", "sum"), pop=("pop", "sum"))
nrate = nat.deaths / nat["pop"]
fill = (d["pop"] * d.age.map(nrate)).clip(1, 9)
d.loc[d.sup, "deaths"] = fill[d.sup]
d["deaths"] = d.deaths.fillna(0)  # zero cells are not listed by WONDER
log.append(f"suppressed cells filled: {int(d.sup.sum()):,} of {len(d):,}")

def adj(g, ages):
    g = g[g.age.isin(ages)]
    wt = g.age.map(STD) / sum(STD[a] for a in ages)
    return (g.deaths / g["pop"] * wt).sum() * 1e5

rows = []
for f, g in d.groupby("fips"):
    rows.append({"fips": f, "deaths": g.deaths.sum(), "deaths_suppressed_cells": int(g.sup.sum()),
                 "deaths_filled": g.loc[g.sup, "deaths"].sum(), "person_years": g["pop"].sum(),
                 "aadr": adj(g, list(STD)), "aadr_u75": adj(g, U75)})
r = pd.DataFrame(rows).set_index("fips")
names = w.drop_duplicates("fips").set_index("fips")["Residence States and Puerto Rico County"]
r["name"] = names.reindex(r.index)
us = r[~r.index.str.startswith("72")]
for c in ("aadr", "aadr_u75"):
    ref = np.sort(us[c].to_numpy())
    r[c + "_us_pct"] = (np.searchsorted(ref, r[c], "left") + np.searchsorted(ref, r[c], "right")) / 2 / len(ref) * 100
r["filled_share"] = r.deaths_filled / r.deaths
r.round(3).to_csv(OUT / "aadr_county_2020_2024.csv")
u = us.deaths.sum() / 1  # national check
tot = d[~d.fips.str.startswith("72")].groupby("age")[["deaths", "pop"]].sum().reset_index()
log.append(f"U.S. counties: {len(us):,}; U.S. age-adjusted rate from these counties, 2020-2024 pooled: {adj(tot, list(STD)):.1f}")
pr = r[r.index.str.startswith("72")]
log.append(f"Puerto Rico municipios: {len(pr)}; median rate {pr.aadr.median():.1f} vs U.S. county median {us.aadr.median():.1f}")

# neighborhoods: population-weighted across the municipios their tracts are in
t = pd.read_csv(OUT / "tracts_pr.csv", dtype={"geoid": str}).set_index("geoid")
t["fips"] = t.index.str[:5]
c = pd.read_csv(OUT / "clusters_pr.csv")
out = []
for _, row in c.iterrows():
    tt = t.loc[row.tracts.split()]
    wts = tt.groupby("fips")["pop"].sum()
    m = r.reindex(wts.index)
    out.append({**row.to_dict(),
                **{k: float((m[k] * wts).sum() / wts.sum()) for k in ("aadr", "aadr_us_pct", "aadr_u75", "aadr_u75_us_pct")},
                "max_filled_share": float(m.filled_share.max())})
h = pd.DataFrame(out)
h["depth"] = (h.inc_pct_mean * 100 + (100 - h.aadr_us_pct)) / 2  # low = deeper, like the series' depth
h.sort_values(["kind", "aadr_us_pct"], ascending=[False, False]).round(3).to_csv(OUT / "health_clusters_pr.csv", index=False)
(OUT / "health_log_pr.txt").write_text("\n".join(log) + "\n"); print("\n".join(log))
