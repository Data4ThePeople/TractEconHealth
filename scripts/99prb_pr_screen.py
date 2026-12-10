"""Puerto Rico spotlight, income screen (Eric, 2026-12-10).

Same income rule as the series screen (72_screen.py): a tract qualifies when its median household income is in the
bottom 20% of the 50-state + DC tract distribution (data/processed/tracts.parquet), placed with the same place()
formula. Same tract filters as 10_build.py (population 500+, group quarters under 50%). Rural = RUCA 2020 codes 7-10,
micropolitan 4-6 kept and flagged. Neighborhoods = adjacent qualifying tracts (more than 50 m of shared edge), at most
8 tracts, split from the deepest tract, at least 1,500 people.

The health half is not tract level: PLACES does not cover Puerto Rico. Health is added by municipio in 99prc. Depth
here is the income percentile only. The other economic measures are placed nationally as context, not used to qualify.
Labor force change is left out (needs 2010-2020 tract families for Puerto Rico).

Output: analysis/spotlight/pr/tracts_pr.csv, clusters_pr.csv, screen_log_pr.txt
"""
import sys
from pathlib import Path
import numpy as np, pandas as pd, geopandas as gpd
sys.path.insert(0, str(Path(__file__).parent))
from common import RAW, PROC, ROOT
import importlib
b = importlib.import_module("10_build")
b.ACS = RAW / "pr" / "acs"  # Puerto Rico tables from 99pra

OUT = ROOT / "analysis" / "spotlight" / "pr"; OUT.mkdir(parents=True, exist_ok=True)
Q, MAXN, MINPOP = 0.20, 8, 1500
log = []
def say(*x):
    s = " ".join(str(v) for v in x); print(s); log.append(s)

def place(vals, ref):  # copied from 72_screen.py:47-51
    ref = np.sort(ref[np.isfinite(ref)])
    lo = np.searchsorted(ref, vals, "left"); hi = np.searchsorted(ref, vals, "right")
    return np.where(np.isfinite(vals), (lo + hi + 1) / 2 / len(ref), np.nan)

nat = pd.read_parquet(PROC / "tracts.parquet")
nat = nat[nat.med_hh_income.notna() & nat.health_index.notna()]  # the reference set 72_screen.py uses
pr = b.build_acs()
assert (pr.index.str[:2] == "72").all()
say(f"Puerto Rico tracts in ACS 2020-2024: {len(pr):,}")
pr = pr[(pr["pop"] >= 500) & ((pr.gq_pop / pr["pop"]) < 0.5) & pr.med_hh_income.notna()].copy()
say(f"after population 500+, group quarters under 50%, income published: {len(pr):,}")

pr["inc_pct"] = place(pr.med_hh_income.to_numpy(float), nat.med_hh_income.to_numpy(float))
ECON = {"med_hh_income": 1, "pct_above_200fpl": 1, "prime_lfpr": 1, "prime_epop": 1, "unemp_rate": -1,
        "pct_cost_burdened": -1, "med_rent_pct_income": -1, "pct_snap": -1, "pct_medicaid": -1,
        "pct_uninsured": -1, "pct_public_assist": -1}
r = pd.DataFrame({c: (place(pr[c].to_numpy(float), nat[c].to_numpy(float)) if s > 0 else
                      1 - place(pr[c].to_numpy(float), nat[c].to_numpy(float))) for c, s in ECON.items()}, index=pr.index)
pr["econ_context_pct"] = r.mean(axis=1)  # context only, 0-1, low = worse off
pr["qual"] = pr.inc_pct <= Q
say(f"bottom {Q:.0%} nationally on median household income: {int(pr.qual.sum()):,} of {len(pr):,} ({pr.qual.mean():.0%})")

ru = pd.read_csv(RAW / "ruca" / "RUCA-codes-2020-tract.csv", dtype={"TractFIPS20": str}, encoding="latin-1")
ru = ru.set_index(ru.TractFIPS20.str.zfill(11))
pr = pr.join(ru[["PrimaryRUCA", "UrbanAreaName20", "PrimaryDestinationName", "CountyName20"]], how="left")
pr["kind"] = np.select([pr.PrimaryRUCA.between(1, 3), pr.PrimaryRUCA.between(4, 6), pr.PrimaryRUCA.between(7, 10)],
                       ["urban", "micro", "rural"], "unknown")
say("all screened tracts by kind:", pr.kind.value_counts().to_dict())
say("qualifying by kind:", pr[pr.qual].kind.value_counts().to_dict())
pr["municipio"] = pr.name.str.split(";").str[1].str.strip().str.replace(" Municipio", "", regex=False)
pr.to_csv(OUT / "tracts_pr.csv")

# neighborhoods among qualifying rural and micro tracts, built separately so a rural group never takes a town tract
g = gpd.read_file(RAW / "tiger" / "cb_2020_us_tract_500k.shp", columns=["GEOID"]).set_index("GEOID")
rows = []
for kind in ("rural", "micro"):
    ids = pr.index[pr.qual & (pr.kind == kind)]
    q = g.loc[g.index.intersection(ids)].to_crs(32161)  # NAD83 / Puerto Rico & Virgin Is.
    miss = set(ids) - set(q.index)
    if miss: say(f"{kind}: {len(miss)} qualifying tracts missing from TIGER: {sorted(miss)[:5]}")
    q["geoid"] = q.index
    pairs = gpd.sjoin(q[["geoid", "geometry"]], q[["geoid", "geometry"]], predicate="intersects", lsuffix="l", rsuffix="r")
    pairs = pairs[pairs.geoid_l < pairs.geoid_r]
    gl = q.geometry.reindex(pairs.geoid_l).to_numpy(); gr = q.geometry.reindex(pairs.geoid_r).to_numpy()
    shared = np.array([x.boundary.intersection(y.boundary).length for x, y in zip(gl, gr)])
    nb = {i: set() for i in q.index}
    for x, y in pairs[shared > 50][["geoid_l", "geoid_r"]].to_numpy(): nb[x].add(y); nb[y].add(x)
    depth = pr.inc_pct
    seen, comps = set(), []
    for s in q.index:  # connected components (72_screen.py logic)
        if s in seen: continue
        stack, comp = [s], []; seen.add(s)
        while stack:
            u = stack.pop(); comp.append(u)
            for v in nb[u]:
                if v not in seen: seen.add(v); stack.append(v)
        comps.append(comp)
    for comp in comps:
        left = set(comp)
        while left:
            if len(left) <= MAXN and len(left) == len(comp):
                grp = set(left)
            else:
                seed = min(left, key=lambda i: depth[i]); grp = {seed}
                while len(grp) < MAXN:
                    front = {v for u in grp for v in nb[u] if v in left and v not in grp}
                    if not front: break
                    grp.add(min(front, key=lambda i: depth[i]))
            left -= grp
            t = pr.loc[sorted(grp)]
            rows.append({"kind": kind, "n_tracts": len(t), "pop": int(t["pop"].sum()),
                         "inc_pct_mean": t.inc_pct.mean(), "inc_pct_max": t.inc_pct.max(),
                         "med_hh_income_mean": t.med_hh_income.mean(), "econ_context_pct": t.econ_context_pct.mean(),
                         "municipios": "; ".join(sorted(t.municipio.unique())),
                         "main_municipio": t.groupby("municipio")["pop"].sum().idxmax(),
                         "tracts": " ".join(sorted(grp))})
c = pd.DataFrame(rows)
say(f"neighborhoods: {len(c):,}; with {MINPOP:,}+ people: {int((c['pop'] >= MINPOP).sum()):,}")
c = c[c["pop"] >= MINPOP].sort_values(["kind", "inc_pct_mean"]).reset_index(drop=True)
c.index.name = "cid_pr"
assert c.n_tracts.max() <= MAXN
c.to_csv(OUT / "clusters_pr.csv")
say(c.groupby("kind").agg(n=("pop", "size"), people=("pop", "sum")).to_string())
(OUT / "screen_log_pr.txt").write_text("\n".join(log) + "\n")
