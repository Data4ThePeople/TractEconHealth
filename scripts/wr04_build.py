"""Work-rule exception check, step 4: build the county table, cut-offs, headline counts and state table.

Inputs: data/raw/workrule/ (from wr01_fetch_laus.py, wr02_fetch_acs.py, wr03_fetch_c18120.py)
Outputs (analysis/workrule/):
  county_table.csv     every county in the 50 states + DC (Puerto Rico dropped), both measures and test flags
  state_table.csv      expansion states: counts and people by group
  top25_nojob_only.csv top 25 counties (expansion states) by no-job share that pass the no-job test only
  headline.json        cut-offs and headline numbers (read by findings.md and wr99_tieout.py)

Method
  Unemployment test: 12-month average of monthly county unemployment rates (BLS LAUS, not seasonally adjusted,
  measure 03, as published to one decimal). Primary window Feb 2025-Jan 2026 (Oct 2025 never published: 11 months).
  Latest window Nov 2025-Oct 2026 (Oct 2026 preliminary). National rate = mean of LNU04000000 for the same months.
  A county qualifies if its average >= min(8, 1.5 x national), compared at full precision.
  No-job share: 1 - (armed forces + civilian employed) / population, ages 20-64, ACS 2020-2024, B23001.
  MOEs: Census approximation for sums (root sum of squares) and for proportions.
  No-job test (main): share >= min(N x 8/U, 1.5 x N), N = U.S. no-job share, U = national unemployment rate.
"""
import json
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw/workrule"
OUT = ROOT / "analysis/workrule"
OUT.mkdir(parents=True, exist_ok=True)

ABBR = {"01": "AL", "02": "AK", "04": "AZ", "05": "AR", "06": "CA", "08": "CO", "09": "CT", "10": "DE", "11": "DC",
        "12": "FL", "13": "GA", "15": "HI", "16": "ID", "17": "IL", "18": "IN", "19": "IA", "20": "KS", "21": "KY",
        "22": "LA", "23": "ME", "24": "MD", "25": "MA", "26": "MI", "27": "MN", "28": "MS", "29": "MO", "30": "MT",
        "31": "NE", "32": "NV", "33": "NH", "34": "NJ", "35": "NM", "36": "NY", "37": "NC", "38": "ND", "39": "OH",
        "40": "OK", "41": "OR", "42": "PA", "44": "RI", "45": "SC", "46": "SD", "47": "TN", "48": "TX", "49": "UT",
        "50": "VT", "51": "VA", "53": "WA", "54": "WV", "55": "WI", "56": "WY"}
# KFF Status of State Medicaid Expansion Decisions: 10 states have not adopted expansion (2026).
NON_EXPANSION = {"AL", "FL", "GA", "KS", "MS", "SC", "TN", "TX", "WI", "WY"}

PRIMARY = [(2025, m) for m in range(2, 13) if m != 10] + [(2026, 1)]           # 11 months
LATEST = [(2025, 11), (2025, 12)] + [(2026, m) for m in range(1, 11)]           # 12 months


def window_label(w):
    return f"{w[0][0]}-{w[0][1]:02d} to {w[-1][0]}-{w[-1][1]:02d} ({len(w)} months)"


# ---------- BLS ----------
L = pd.read_csv(RAW / "laus_county_2024_2026.tsv", sep="\t", dtype=str)
L.columns = [c.strip() for c in L.columns]
L["fips"] = L.series_id.str[5:10]
L["measure"] = L.series_id.str[-2:]
L = L[L.period.str.match(r"M(0[1-9]|1[0-2])$")]
L["ym"] = list(zip(L.year.astype(int), L.period.str[1:].astype(int)))
L["v"] = pd.to_numeric(L.value, errors="coerce")
LC = L.pivot_table(index=["fips", "ym"], columns="measure", values="v").reset_index()  # 04 unemployed, 06 labor force
L = L[L.measure == "03"].rename(columns={"v": "rate"})

us = json.loads((RAW / "lnu04000000_2024_2026.json").read_text())["Results"]["series"][0]["data"]
USR = {(int(d["year"]), int(d["period"][1:])): float(d["value"]) for d in us
       if d["period"] != "M13" and d["value"] not in ("-", "")}


def county_avg(w):
    sub = L[L.ym.isin(w)]
    g = sub.groupby("fips").rate.agg(["mean", "count"])
    return g


nat = {}
for nm, w in (("primary", PRIMARY), ("latest", LATEST)):
    assert all(k in USR for k in w), [k for k in w if k not in USR]
    nat[nm] = float(np.mean([USR[k] for k in w]))

ua = county_avg(PRIMARY).rename(columns={"mean": "unemp_primary", "count": "months_primary"})
ub = county_avg(LATEST).rename(columns={"mean": "unemp_latest", "count": "months_latest"})
U = ua.join(ub, how="outer")
# robustness: pooled rate = total unemployed / total labor force over the primary window's months
pc = LC[LC.ym.isin(PRIMARY)].groupby("fips")[["04", "06"]].sum()
U = U.join((100 * pc["04"] / pc["06"]).rename("unemp_primary_pooled"))

# ---------- ACS ----------
def load_acs(name):
    raw = json.loads((RAW / f"acs_b23001_c27007_{name}.json").read_text())
    frames = []
    for j, rows in raw.items():
        d = pd.DataFrame(rows[1:], columns=rows[0])
        key = ["state", "county"] if "county" in d.columns else ["us"]
        d = d.set_index(key + ["NAME"])
        d = d.apply(pd.to_numeric)
        # Census annotation -555555555 on an MOE means the estimate is controlled: MOE is zero.
        assert not ((d < 0) & (d != -555555555)).any().any(), "unexpected negative annotation"
        frames.append(d.mask(d == -555555555, 0))
    return pd.concat(frames, axis=1).reset_index()


def acs_measures(d):
    totals = [10 + 7 * i for i in range(9)] + [96 + 7 * i for i in range(9)]
    E = lambda n, s="E": d[f"B23001_{n:03d}{s}"]
    out = pd.DataFrame(index=d.index)
    out["pop2064"] = sum(E(t) for t in totals)
    out["pop2064_moe"] = np.sqrt(sum(E(t, "M") ** 2 for t in totals))
    out["emp2064"] = sum(E(t + 2) + E(t + 4) for t in totals)
    out["emp2064_moe"] = np.sqrt(sum(E(t + 2, "M") ** 2 + E(t + 4, "M") ** 2 for t in totals))
    p = out.emp2064 / out.pop2064
    rad = out.emp2064_moe ** 2 - p ** 2 * out.pop2064_moe ** 2
    rad = np.where(rad < 0, out.emp2064_moe ** 2 + p ** 2 * out.pop2064_moe ** 2, rad)  # Census fallback
    out["nojob_share"] = 100 * (1 - p)
    out["nojob_moe"] = 100 * np.sqrt(rad) / out.pop2064
    out["nojob_people"] = out.pop2064 - out.emp2064
    out["nojob_people_moe"] = np.sqrt(out.pop2064_moe ** 2 + out.emp2064_moe ** 2)  # approximation
    out["age2024_pct"] = 100 * (E(10) + E(17) + E(96) + E(103)) / out.pop2064  # college-town flag
    out["pop1964"] = d.C27007_006E + d.C27007_016E
    out["medicaid1964"] = d.C27007_007E + d.C27007_017E
    out["medicaid1964_moe"] = np.sqrt(d.C27007_007M ** 2 + d.C27007_017M ** 2)
    return out


A = load_acs("county")
A["fips"] = A.state + A.county
A = pd.concat([A[["fips", "state", "NAME"]], acs_measures(A)], axis=1)
n_pr = int((A.state == "72").sum())
A = A[A.state != "72"].copy()
AU = load_acs("us")
NUS = acs_measures(AU).iloc[0]
N = float(NUS.nojob_share)

# C18120: civilian noninstitutionalized 18-64 (check measure; leaves out prisons, nursing homes, armed forces)
def load_c18(name):
    rows = json.loads((RAW / f"acs_c18120_{name}.json").read_text())
    d = pd.DataFrame(rows[1:], columns=rows[0])
    for c in d.columns:
        if c.startswith("C18120"):
            d[c] = pd.to_numeric(d[c])
            d[c] = d[c].mask(d[c] == -555555555, 0)
            assert (d[c] >= 0).all(), c
    o = pd.DataFrame(index=d.index)
    p = d.C18120_003E / d.C18120_001E
    rad = d.C18120_003M ** 2 - p ** 2 * d.C18120_001M ** 2
    rad = np.where(rad < 0, d.C18120_003M ** 2 + p ** 2 * d.C18120_001M ** 2, rad)
    o["cni_pop1864"] = d.C18120_001E
    o["cni_nojob_share"] = 100 * (1 - p)
    o["cni_nojob_moe"] = 100 * np.sqrt(rad) / d.C18120_001E
    o["cni_nojob_disab_pct"] = 100 * (d.C18120_007E + d.C18120_010E) / (d.C18120_006E + d.C18120_009E)
    if "county" in d.columns:
        o["fips"] = d.state + d.county
    return o


K = load_c18("county")
KU = load_c18("us").iloc[0]
N2 = float(KU.cni_nojob_share)
A = A.merge(K, on="fips", how="left")

# ---------- join ----------
C = A.merge(U.reset_index(), on="fips", how="outer", indicator=True)
C = C[C.fips.str[:2] != "72"]
unmatched = C[C._merge != "both"][["fips", "NAME", "_merge"]]
C = C[C._merge == "both"].drop(columns="_merge")
C["st"] = C.fips.str[:2].map(ABBR)
C["expansion"] = ~C.st.isin(NON_EXPANSION)

# ---------- cut-offs ----------
res = {"windows": {"primary": window_label(PRIMARY), "latest": window_label(LATEST)},
       "national_unemp": nat, "national_nojob_share": N, "national_nojob_moe": float(NUS.nojob_moe),
       "n_counties_50dc": int(len(C)), "n_pr_dropped": n_pr,
       "unmatched": unmatched.to_dict("records")}
cuts = {}
for nm in ("primary", "latest"):
    u = nat[nm]
    t_u = min(8.0, 1.5 * u)
    a, b_ = N * 8 / u, 1.5 * N
    cuts[nm] = dict(unemp_cut=t_u, nojob_cut_a=a, nojob_cut_b=b_, nojob_cut_main=min(a, b_),
                    unemp_cut_pp_above_nat=t_u - u, nojob_cut_pp_above_nat=min(a, b_) - N)
    C[f"q_unemp_{nm}"] = C[f"unemp_{nm}"] >= t_u
    C[f"q_nojob_{nm}"] = C.nojob_share >= cuts[nm]["nojob_cut_main"]

# sensitivities (primary window; distribution over all 50+DC counties, unweighted)
mu_u, sd_u = C.unemp_primary.mean(), C.unemp_primary.std()
mu_n, sd_n = C.nojob_share.mean(), C.nojob_share.std()
z = (cuts["primary"]["unemp_cut"] - mu_u) / sd_u
cut_sd = mu_n + z * sd_n
share_pass = C.q_unemp_primary.mean()
cut_pct = float(C.nojob_share.quantile(1 - share_pass))
cuts["primary"].update(sd_z=z, sd_unemp_mean=mu_u, sd_unemp_sd=sd_u, sd_nojob_mean=mu_n, sd_nojob_sd=sd_n,
                       nojob_cut_sd=cut_sd, share_counties_pass_unemp=share_pass, nojob_cut_pct=cut_pct)
C["q_nojob_sd"] = C.nojob_share >= cut_sd
C["q_nojob_pct"] = C.nojob_share >= cut_pct
res["cuts"] = cuts

cut_cni = min(N2 * 8 / nat["primary"], 1.5 * N2)
cuts["primary"].update(cni_national_nojob=N2, cni_nojob_cut=cut_cni)
cuts["latest"].update(cni_national_nojob=N2, cni_nojob_cut=min(N2 * 8 / nat["latest"], 1.5 * N2))
assert abs(cuts["latest"]["cni_nojob_cut"] - cut_cni) < 1e-12  # 150% arm binds in both windows
# Headline window (Eric, Dec. 14, 2026): the latest 12 months of county data, Nov. 2025 to Oct. 2026.
# KFF's window (Feb. 2025 to Jan. 2026, "primary") stays as a check.
HW = "latest"
UH = f"q_unemp_{HW}"
C["q_nojob_cni"] = C.cni_nojob_share >= cut_cni
main = cuts["primary"]["nojob_cut_main"]
C["ci_lo"] = C.nojob_share - C.nojob_moe
C["ci_hi"] = C.nojob_share + C.nojob_moe
C["ci_crosses_cut"] = (C.ci_lo < main) & (C.ci_hi >= main)
C["q_nojob_lo"] = C.ci_lo >= main


def summarize(df, test_col, unemp_col):
    g = {}
    a = df[df[unemp_col]]
    b = df[df[test_col] & ~df[unemp_col]]
    r = df[df[unemp_col] & ~df[test_col]]
    both = df[df[unemp_col] & df[test_col]]
    either = df[df[unemp_col] | df[test_col]]  # Eric's rule (Dec. 11, 2026): exempt if either test is met
    for k, d in (("a_unemp", a), ("b_nojob_only", b), ("reverse_unemp_only", r), ("both", both), ("either", either)):
        g[k] = dict(counties=int(len(d)), pop2064=float(d.pop2064.sum()),
                    pop2064_moe=float(np.sqrt((d.pop2064_moe ** 2).sum())),
                    medicaid1964=float(d.medicaid1964.sum()),
                    medicaid1964_moe=float(np.sqrt((d.medicaid1964_moe ** 2).sum())),
                    nojob_people=float(d.nojob_people.sum()),
                    nojob_people_moe=float(np.sqrt((d.nojob_people_moe ** 2).sum())),
                    states=int(d.st.nunique()))
    g["nojob_test_total"] = int(df[test_col].sum())
    return g


X = C[C.expansion]
res["n_expansion_counties"] = int(len(X))
res["n_expansion_states_incl_dc"] = int(X.st.nunique())
res["headline"] = {}
for nm, tcol, ucol in (("main_primary", "q_nojob_primary", "q_unemp_primary"),
                       ("main_latest", "q_nojob_latest", "q_unemp_latest"),
                       ("sd_primary", "q_nojob_sd", "q_unemp_primary"),
                       ("pct_primary", "q_nojob_pct", "q_unemp_primary"),
                       ("main_primary_lowerbound", "q_nojob_lo", "q_unemp_primary"),
                       ("cni_primary", "q_nojob_cni", "q_unemp_primary"),
                       ("cni_latest", "q_nojob_cni", "q_unemp_latest")):
    res["headline"][nm] = summarize(X, tcol, ucol)
# Georgia (Pathways) and Wisconsin cover some adults under waivers; KFF's May 18, 2026 count includes them.
XW = C[C.expansion | C.st.isin(["GA", "WI"])]
res["with_ga_wi"] = {"main": summarize(XW, "q_nojob_primary", "q_unemp_primary"),
                     "cni": summarize(XW, "q_nojob_cni", "q_unemp_primary"),
                     "cni_latest": summarize(XW, "q_nojob_cni", "q_unemp_latest"), "counties": int(len(XW))}
res["all_counties_unemp_primary"] = int(C.q_unemp_primary.sum())
cu = cuts["primary"]["unemp_cut"]
res["robust_unemp_primary_expansion"] = {
    "mean_of_monthly_rates_full_precision": int(X.q_unemp_primary.sum()),
    "rounded_to_0.1_vs_cut_rounded": int((X.unemp_primary.round(1) >= round(cu, 1)).sum()),
    "pooled_counts": int((X.unemp_primary_pooled >= cu).sum()),
    "national_rate_rounded_cut": round(1.5 * round(nat["primary"], 1), 2),
    "vs_cut_from_rounded_national": int((X.unemp_primary >= 1.5 * round(nat["primary"], 1)).sum())}
res["all_counties_nojob_primary"] = int(C.q_nojob_primary.sum())
bmask = X.q_nojob_primary & ~X.q_unemp_primary
res["b_ci_crosses_cut"] = int((bmask & X.ci_crosses_cut).sum())
res["b_moe_flag_share_gt_5pp"] = int((bmask & (X.nojob_moe > 5)).sum())
res["b_also_pass_cni"] = int((bmask & X.q_nojob_cni).sum())
bx = X[bmask]
res["b_disab_share_of_nojob_cni"] = float(100 * (bx.cni_nojob_disab_pct / 100 * bx.cni_nojob_share / 100 * bx.cni_pop1864).sum()
                                          / (bx.cni_nojob_share / 100 * bx.cni_pop1864).sum())
res["us_disab_share_of_nojob_cni"] = float(KU.cni_nojob_disab_pct)
bmask2 = X.q_nojob_cni & ~X[UH]
cross2 = (X.cni_nojob_share - X.cni_nojob_moe < cut_cni) & (X.cni_nojob_share + X.cni_nojob_moe >= cut_cni)
res["b_cni_ci_crosses_cut"] = int((bmask2 & cross2).sum())
res["b_cni_lowerbound_pass"] = int((bmask2 & (X.cni_nojob_share - X.cni_nojob_moe >= cut_cni)).sum())
bx2 = X[bmask2]
res["b_cni_disab_share_of_nojob"] = float((bx2.cni_nojob_disab_pct * bx2.cni_nojob_share * bx2.cni_pop1864).sum()
                                          / (100 * bx2.cni_nojob_share * bx2.cni_pop1864).sum() * 100)
res["b_cni_college_flag_gt25pct_age2024"] = bx2[bx2.age2024_pct > 25].NAME.tolist()
res["us_age2024_pct"] = float(NUS.age2024_pct)
res["b_cni_nojob_people_1864"] = float((bx2.cni_nojob_share / 100 * bx2.cni_pop1864).sum())

ow = C[C.fips == "21189"].iloc[0]
res["headline_window"] = HW
res["owsley"] = {k: (float(ow[k]) if isinstance(ow[k], (int, float, np.floating, np.integer)) else
                     (bool(ow[k]) if isinstance(ow[k], (bool, np.bool_)) else ow[k]))
                 for k in ["NAME", "unemp_primary", "months_primary", "unemp_latest", "nojob_share", "nojob_moe",
                           "pop2064", "medicaid1964", "cni_nojob_share", "cni_nojob_moe", "q_unemp_primary",
                           "q_nojob_primary", "q_nojob_cni"]}

# robustness: pooled-count unemployment rate instead of mean of monthly rates is not computed (rates only kept).
(OUT / "headline.json").write_text(json.dumps(res, indent=1, default=float))

cols = ["fips", "NAME", "st", "expansion", "unemp_primary", "months_primary", "unemp_primary_pooled", "unemp_latest", "months_latest",
        "nojob_share", "nojob_moe", "ci_lo", "ci_hi", "ci_crosses_cut", "pop2064", "pop2064_moe", "nojob_people",
        "medicaid1964", "medicaid1964_moe", "cni_nojob_share", "cni_nojob_moe", "cni_nojob_disab_pct", "age2024_pct",
        "q_unemp_primary", "q_nojob_primary", "q_unemp_latest", "q_nojob_latest", "q_nojob_sd", "q_nojob_pct",
        "q_nojob_lo", "q_nojob_cni"]
C.sort_values("fips")[cols].round(3).to_csv(OUT / "county_table.csv", index=False)

top = X[bmask].sort_values("nojob_share", ascending=False).head(25)
top[["fips", "NAME", "st", "nojob_share", "nojob_moe", "unemp_primary", "pop2064", "medicaid1964",
     "ci_crosses_cut", "cni_nojob_share", "q_nojob_cni"]].round(2).to_csv(OUT / "top25_nojob_only.csv", index=False)

top2 = X[bmask2].sort_values("cni_nojob_share", ascending=False).head(25)
top2[["fips", "NAME", "st", "cni_nojob_share", "cni_nojob_moe", "nojob_share", "unemp_latest", "unemp_primary", "pop2064",
      "medicaid1964", "medicaid1964_moe", "age2024_pct"]].round(2).to_csv(OUT / "top25_nojob_only_cni.csv", index=False)

rows = []
for st, d in X.groupby("st"):
    b = d[d.q_nojob_primary & ~d.q_unemp_primary]
    rows.append(dict(state=st, counties=len(d), unemp_test=int(d.q_unemp_primary.sum()),
                     nojob_test=int(d.q_nojob_primary.sum()), nojob_only=len(b),
                     unemp_only=int((d.q_unemp_primary & ~d.q_nojob_primary).sum()),
                     nojob_only_pop2064=round(b.pop2064.sum()), nojob_only_medicaid1964=round(b.medicaid1964.sum()),
                     nojob_only_medicaid1964_moe=round(float(np.sqrt((b.medicaid1964_moe ** 2).sum()))),
                     cni_nojob_test=int(d.q_nojob_cni.sum()),
                     cni_unemp_test=int(d[UH].sum()),
                     cni_nojob_only=int((d.q_nojob_cni & ~d[UH]).sum()),
                     cni_unemp_only=int((d[UH] & ~d.q_nojob_cni).sum()),
                     cni_nojob_only_pop2064=round(d[d.q_nojob_cni & ~d[UH]].pop2064.sum()),
                     cni_nojob_only_medicaid1964=round(d[d.q_nojob_cni & ~d[UH]].medicaid1964.sum()),
                     cni_either=int((d.q_nojob_cni | d[UH]).sum()),
                     cni_either_pop2064=round(d[d.q_nojob_cni | d[UH]].pop2064.sum()),
                     cni_either_medicaid1964=round(d[d.q_nojob_cni | d[UH]].medicaid1964.sum()),
                     kff_window_unemp_test=int(d.q_unemp_primary.sum()),
                     kff_window_cni_either=int((d.q_nojob_cni | d.q_unemp_primary).sum())))
pd.DataFrame(rows).sort_values(["cni_nojob_only", "nojob_only"], ascending=False).to_csv(OUT / "state_table.csv", index=False)

print(json.dumps({k: res[k] for k in ("national_unemp", "national_nojob_share", "n_counties_50dc", "n_pr_dropped",
                                      "unmatched", "n_expansion_counties", "n_expansion_states_incl_dc",
                                      "all_counties_unemp_primary", "all_counties_nojob_primary", "robust_unemp_primary_expansion",
                                      "b_ci_crosses_cut", "b_moe_flag_share_gt_5pp", "b_also_pass_cni",
                                      "b_disab_share_of_nojob_cni", "us_disab_share_of_nojob_cni", "b_cni_ci_crosses_cut",
                                      "b_cni_lowerbound_pass", "b_cni_disab_share_of_nojob", "b_cni_nojob_people_1864",
                                      "b_cni_college_flag_gt25pct_age2024", "us_age2024_pct", "owsley")}, indent=1, default=float))
print(json.dumps(res["cuts"], indent=1))
for k, v in res["headline"].items():
    print(k, json.dumps({kk: (vv if not isinstance(vv, dict) else {a: round(b, 1) for a, b in vv.items()}) for kk, vv in v.items()}))
