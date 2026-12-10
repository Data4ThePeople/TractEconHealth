"""Age-adjusted death rate 2020-2024 from the analyst's CDC WONDER export (not re-pullable) and fresh V2024 pops.
Usage: python -I aadr.py <wonder_csv> <syasex_dir>"""
import sys, os, csv, glob
W, D = sys.argv[1], sys.argv[2]
grp = [("1",0,0),("1-4",1,4),("5-14",5,14),("15-24",15,24),("25-34",25,34),("35-44",35,44),("45-54",45,54),("55-64",55,64),("65-74",65,74),("75-84",75,84),("85+",85,85)]
std = dict(zip([g[0] for g in grp],[13818,55317,145565,138646,135573,162613,134834,87247,66037,44842,15508]))
pop = {}
for f in glob.glob(os.path.join(D, "*.csv")):
    for r in ({k.lstrip("\ufeff\xef\xbb\xbf").strip("\"\ufeff"): v for k, v in x.items()} for x in csv.DictReader(open(f, encoding="utf-8-sig"))):
        if r["SUMLEV"] != "050" or r["YEAR"] not in ("2","3","4","5","6"): continue
        fips = r["STATE"] + r["COUNTY"]; a = int(r["AGE"])
        g = next(g[0] for g in grp if g[1] <= a <= g[2])
        pop.setdefault(fips, {}).setdefault(g, 0); pop[fips][g] += int(r["TOT_POP"])
deaths = {}
for r in csv.reader(open(W, encoding="latin-1")):
    if len(r) < 6 or r[0] == "Notes" or not r[2].isdigit() or r[4] not in std: continue
    deaths.setdefault(r[2], {})[r[4]] = None if r[5] == "Suppressed" else int(r[5])
nd = {g: sum(d.get(g) or 0 for d in deaths.values()) for g in std}
npop = {g: sum(p.get(g, 0) for p in pop.values()) for g in std}
nrate = {g: nd[g] / npop[g] for g in std}
aadr = {}
for f, d in deaths.items():
    if f not in pop: continue
    tot = 0
    for g in std:
        p = pop[f].get(g, 0)
        x = d.get(g, 0) if g in d else 0
        if x is None: x = min(9, max(1, nrate[g] * p))
        tot += std[g] / 1e6 * (x / p * 1e5 if p else 0)
    aadr[f] = tot
print("counties with deaths and pop:", len(aadr), "| WONDER counties:", len(deaths), "| pop counties:", len(pop))
sb = aadr["30093"]
print("Silver Bow AADR:", round(sb, 1))
print("share of U.S. counties lower:", round(100 * sum(v < sb for v in aadr.values()) / len(aadr), 1))
mt = sorted([v for k, v in aadr.items() if k.startswith("30")], reverse=True)
print("Montana rank:", mt.index(sb) + 1, "of", len(mt))
print("Silver Bow deaths by group:", deaths["30093"])
us = {k: v for k, v in aadr.items() if not k.startswith("72")}
print("excluding PR: n =", len(us), "share lower:", round(100 * sum(v < sb for v in us.values()) / len(us), 1), "rank from top:", sorted(us.values(), reverse=True).index(sb) + 1)
for g in ["1", "1-4", "5-14"]:
    p = pop["30093"][g]; print(g, "pop", p, "nat rate/100k", round(nrate[g]*1e5, 1), "fill", round(min(9, max(1, nrate[g]*p)), 2))
# sensitivity: fill at upper bound 9 and lower bound 1
for fill in (1, 9):
    tot = 0
    for g in std:
        x = deaths["30093"][g]; x = fill if x is None else x
        tot += std[g] / 1e6 * x / pop["30093"][g] * 1e5
    print("Silver Bow AADR with suppressed =", fill, ":", round(tot, 1))
