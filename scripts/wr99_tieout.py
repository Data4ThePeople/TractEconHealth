"""Work-rule exception check: tie-out. Recomputes the headline numbers from the saved raw files with separate code
(plain csv/json, no pandas) and compares them with analysis/workrule/headline.json. Prints PASS/FAIL per check.
"""
import csv, json, math
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw/workrule"
H = json.loads((ROOT / "analysis/workrule/headline.json").read_text())
NONEXP = {"01", "12", "13", "20", "28", "45", "47", "48", "55", "56"}  # AL FL GA KS MS SC TN TX WI WY
PRIMARY = {(2025, m) for m in (2, 3, 4, 5, 6, 7, 8, 9, 11, 12)} | {(2026, 1)}
LATEST = {(2025, 11), (2025, 12)} | {(2026, m) for m in range(1, 11)}  # headline window (Eric, Dec. 14, 2026)
fails = 0


def check(name, mine, theirs, tol=1e-6):
    global fails
    ok = abs(mine - theirs) <= tol * max(1, abs(theirs))
    fails += not ok
    print(f"{'PASS' if ok else 'FAIL'}  {name}: recomputed {mine:,.4f} vs built {theirs:,.4f}")


# U.S. rate
us = json.loads((RAW / "lnu04000000_2024_2026.json").read_text())["Results"]["series"][0]["data"]
usv = [float(d["value"]) for d in us if (int(d["year"]), int(d["period"][1:])) in PRIMARY and d["period"] != "M13"]
assert len(usv) == 11
nat = sum(usv) / 11
check("U.S. unemployment rate, Feb 2025-Jan 2026", nat, H["national_unemp"]["primary"])
ucut = min(8.0, 1.5 * nat)
check("unemployment cut-off", ucut, H["cuts"]["primary"]["unemp_cut"])
usl = [float(d["value"]) for d in us if (int(d["year"]), int(d["period"][1:])) in LATEST and d["period"] != "M13"]
assert len(usl) == 12
natl = sum(usl) / 12
check("U.S. unemployment rate, Nov 2025-Oct 2026", natl, H["national_unemp"]["latest"])
ucutl = min(8.0, 1.5 * natl)
check("unemployment cut-off, latest window", ucutl, H["cuts"]["latest"]["unemp_cut"])

# county rates
acc = defaultdict(list); accl = defaultdict(list)
with open(RAW / "laus_county_2024_2026.tsv") as f:
    rd = csv.reader(f, delimiter="\t"); next(rd)
    for sid, yr, per, val, *_ in rd:
        if sid.endswith("03") and per.startswith("M") and per != "M13" and (int(yr), int(per[1:])) in PRIMARY:
            if val not in ("-", ""):
                acc[sid[5:10]].append(float(val))
        if sid.endswith("03") and per.startswith("M") and per != "M13" and (int(yr), int(per[1:])) in LATEST:
            if val not in ("-", "") and not val.endswith(")"):
                accl[sid[5:10]].append(float(val.rstrip("(p) ")))
rate = {k: sum(v) / len(v) for k, v in acc.items()}
ratel = {k: sum(v) / len(v) for k, v in accl.items()}
check("Owsley County unemployment average, latest window", ratel["21189"], H["owsley"]["unemp_latest"])
check("Owsley County unemployment average", rate["21189"], H["owsley"]["unemp_primary"])


# ACS
def rows(path):
    out = {}
    raw = json.loads(path.read_text())
    for chunk in (raw.values() if isinstance(raw, dict) else [raw]):
        hdr = chunk[0]
        for r in chunk[1:]:
            d = dict(zip(hdr, r))
            k = d.get("state", "") + d.get("county", "") if "county" in d else "US"
            out.setdefault(k, {}).update(d)
    return out


def num(x):
    v = float(x)
    return 0.0 if v == -555555555 else v


acs = rows(RAW / "acs_b23001_c27007_county.json")
acsus = rows(RAW / "acs_b23001_c27007_us.json")["US"]
c18 = rows(RAW / "acs_c18120_county.json")
c18us = rows(RAW / "acs_c18120_us.json")["US"]
groups = list(range(10, 67, 7)) + list(range(96, 153, 7))


def nojob(d):
    pop = sum(num(d[f"B23001_{t:03d}E"]) for t in groups)
    emp = sum(num(d[f"B23001_{t + 2:03d}E"]) + num(d[f"B23001_{t + 4:03d}E"]) for t in groups)
    return pop, 100 * (pop - emp) / pop


def cni(d):
    return 100 * (1 - num(d["C18120_003E"]) / num(d["C18120_001E"]))


N = nojob(acsus)[1]
check("U.S. no-job share, ages 20-64", N, H["national_nojob_share"])
cut = min(N * 8 / nat, 1.5 * N)
check("no-job cut-off", cut, H["cuts"]["primary"]["nojob_cut_main"])
N2 = cni(c18us)
cut2 = min(N2 * 8 / nat, 1.5 * N2)
check("no-job cut-off, civilian noninstitutional 18-64", cut2, H["cuts"]["primary"]["cni_nojob_cut"])
check("Owsley no-job share", nojob(acs["21189"])[1], H["owsley"]["nojob_share"])

tot = defaultdict(lambda: defaultdict(float))
n_exp = 0
for f, d in acs.items():
    if f[:2] == "72" or f[:2] in NONEXP or f not in rate:
        continue
    n_exp += 1
    pop, s = nojob(d)
    med = num(d["C27007_007E"]) + num(d["C27007_017E"])
    qu, qn, qc = rate[f] >= ucut, s >= cut, cni(c18[f]) >= cut2
    ql = ratel[f] >= ucutl
    for key, flag in (("aL", ql), ("bL", qc and not ql), ("revL", ql and not qc), ("eitherL", ql or qc)):
        if flag:
            tot[key]["n"] += 1; tot[key]["pop"] += pop; tot[key]["med"] += med
    for key, flag in (("a", qu), ("b", qn and not qu), ("rev", qu and not qn), ("b_cni", qc and not qu),
                      ("rev_cni", qu and not qc), ("either_cni", qu or qc)):
        if flag:
            tot[key]["n"] += 1; tot[key]["pop"] += pop; tot[key]["med"] += med

hp, hc = H["headline"]["main_primary"], H["headline"]["cni_primary"]
check("expansion counties", n_exp, H["n_expansion_counties"])
check("(a) counties, unemployment test", tot["a"]["n"], hp["a_unemp"]["counties"])
check("(b) counties, no-job only", tot["b"]["n"], hp["b_nojob_only"]["counties"])
check("(b) people 20-64", tot["b"]["pop"], hp["b_nojob_only"]["pop2064"])
check("(b) Medicaid 19-64", tot["b"]["med"], hp["b_nojob_only"]["medicaid1964"])
check("reverse counties", tot["rev"]["n"], hp["reverse_unemp_only"]["counties"])
check("(b) CNI counties", tot["b_cni"]["n"], hc["b_nojob_only"]["counties"])
check("(b) CNI people 20-64", tot["b_cni"]["pop"], hc["b_nojob_only"]["pop2064"])
check("(b) CNI Medicaid 19-64", tot["b_cni"]["med"], hc["b_nojob_only"]["medicaid1964"])
check("reverse CNI counties", tot["rev_cni"]["n"], hc["reverse_unemp_only"]["counties"])
check("either test (CNI) counties", tot["either_cni"]["n"], hc["either"]["counties"])
check("either test (CNI) people 20-64", tot["either_cni"]["pop"], hc["either"]["pop2064"])
check("either test (CNI) Medicaid 19-64", tot["either_cni"]["med"], hc["either"]["medicaid1964"])
hl = H["headline"]["cni_latest"]
check("no-job cut-off, latest window (150% arm still binds)", min(N2 * 8 / natl, 1.5 * N2), H["cuts"]["latest"]["cni_nojob_cut"])
check("latest: counties meeting unemployment test", tot["aL"]["n"], hl["a_unemp"]["counties"])
check("latest: Medicaid 19-64 in those", tot["aL"]["med"], hl["a_unemp"]["medicaid1964"])
check("latest: added by no-job test", tot["bL"]["n"], hl["b_nojob_only"]["counties"])
check("latest: added, people 20-64", tot["bL"]["pop"], hl["b_nojob_only"]["pop2064"])
check("latest: added, Medicaid 19-64", tot["bL"]["med"], hl["b_nojob_only"]["medicaid1964"])
check("latest: reverse", tot["revL"]["n"], hl["reverse_unemp_only"]["counties"])
check("latest: either test", tot["eitherL"]["n"], hl["either"]["counties"])
check("latest: either, people 20-64", tot["eitherL"]["pop"], hl["either"]["pop2064"])
check("latest: either, Medicaid 19-64", tot["eitherL"]["med"], hl["either"]["medicaid1964"])
print("ALL PASS" if not fails else f"{fails} FAILED")
