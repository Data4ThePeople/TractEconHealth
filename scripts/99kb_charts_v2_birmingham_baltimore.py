"""North Birmingham and West Baltimore charts redrawn in the new site design (2026-12-14), per
~/.claude/d4tp-process/CHARTS.md, "Rebuilding an older chart in the new design". Usage: python scripts/99kb_charts_v2_birmingham_baltimore.py

Same data, numbers, date ranges, axis scales and chart types as the old charts drawn by 99c (West Baltimore 02c-work)
and 99k, 99q, 99r, 99l, 99s (North Birmingham 02c-work, 02-people-income, 02b-schools, 02d-jobs-here, 05-home-values,
06-food-insecurity). Each reads the same saved CSVs in analysis/spotlight/ that the old script read. Only the look
changes: white background, Inter, site colors, no title, subtitle or source drawn in the picture. Each chart writes the
PNG, a CSV (date, value, series) and a .meta.json (title, caption, source, alt) to posts/<slug>/images/v2/. The old
pictures stay in images/ until Eric approves the swap.
"""
import os, sys
from pathlib import Path
import numpy as np, pandas as pd, matplotlib.pyplot as plt
import matplotlib.patheffects as pe
sys.path.insert(0, str(Path(__file__).parent)); sys.path.insert(0, os.path.expanduser("~/.claude/d4tp-process"))
from common import ROOT
import d4tp_chart_style as d4

A = ROOT / "analysis/spotlight"
d4.use()
B, O, T = d4.SERIES[0], d4.SERIES[1], d4.SERIES[2]
BT, OT, TT = d4.SERIES_TEXT[0], d4.SERIES_TEXT[1], d4.SERIES_TEXT[2]
pct = plt.FuncFormatter(lambda v, _: f"{v:.0f}%"); com = plt.FuncFormatter(lambda v, _: f"{v:,.0f}")
NOTES = []  # alt-text color words changed, to tell Eric
POSTS = {}


def post(slug):
    if slug not in POSTS: POSTS[slug] = (ROOT / "posts" / slug / "POST.md").read_text().replace("(images/v2/", "(images/")
    return POSTS[slug]


def alt_of(slug, png):
    for line in post(slug).splitlines():
        if line.startswith("![") and f"images/{png})" in line:
            return line[2:line.index("](")]
    raise KeyError(png)


def out(fig, slug, stem, rows, alt_fix=(), **meta):
    if f"images/{stem}.png)" not in post(slug):
        plt.close(fig); print("skipped", slug, stem, "(not in POST.md)"); return
    OUT = ROOT / "posts" / slug / "images" / "v2"; OUT.mkdir(parents=True, exist_ok=True)
    d4.save(fig, OUT / f"{stem}.png"); plt.close(fig)
    pd.DataFrame(rows, columns=["date", "value", "series"]).to_csv(OUT / f"{stem}.csv", index=False)
    alt = alt_of(slug, f"{stem}.png")
    for a, b in alt_fix:
        if a not in alt: continue  # already fixed in POST.md
        alt = alt.replace(a, b); NOTES.append((slug, stem, a, b))
    d4.write_meta(OUT / stem, alt=alt, **meta)
    print("wrote", slug, stem)


def lab(ax, s, xy, color, dy=0, **kw):
    kw.setdefault("fontsize", d4.NOTE_PT); kw.setdefault("fontweight", "semibold")
    if kw.pop("halo", False): kw["path_effects"] = [pe.withStroke(linewidth=5, foreground=d4.BG)]
    ax.annotate(s, xy, xytext=(0, dy), textcoords="offset points", ha="center", color=color, **kw)


X = {"1940": 1940, "1950": 1950, "1960": 1960, "1970": 1970, "1980": 1980, "1990": 1990, "2000": 2000,
     "2008-2012": 2010, "2010": 2010, "2020-2024": 2022}
NB, WB = "spotlight-north-birmingham", "spotlight-west-baltimore"


# ---------- 02c work (both posts; old scripts 99c and 99k) ----------
def work(slug, csv, area, cmp_area, cmp_lab, x0, title, cap, src, wb):
    d = pd.read_csv(A / csv, dtype={"year": str}); d["x"] = d.year.map(X); d = d[d.x >= x0]
    get = lambda a, m: d[(d.area == a) & (d.measure == m)].sort_values("x")
    lfp, ep, cep = get(area, "lfp"), get(area, "epop"), get(cmp_area, "epop")
    fig, ax = d4.figure(1600, 1000)
    if wb: ax.axvspan(1964, 1966, color=d4.GRID, alpha=0.6, lw=0)
    ax.plot(cep.x, cep.value, color=d4.CONTEXT, lw=2.5, ls="--")
    cv = cep.set_index("x").value
    for s, col, tc, nm in ((lfp, O, OT, "lfp"), (ep, B, BT, "ep")):
        ax.plot(s.x, s.value, color=col, marker="o", ms=8, mec=d4.BG, mew=2)
        evx = ep.set_index("x").value
        for x, v in zip(s.x, s.value):
            dx, ha = 0, "center"
            if nm == "ep": o = -24
            elif wb:  # West Baltimore: the city line runs just above the labor-force line from 1970 on
                gap_up, gap_dn = cv.get(x, -99) - v, v - evx.get(x, -99)
                if not (0 < gap_up < 10): o = 12
                elif gap_dn > 7: o = -24
                else: o, dx, ha = 0, 12, "left"  # no room above or below: label to the right of the point
            else: o = 12 if cv.get(x, 99) - v > 6 else -24  # same rule as 99k: below when the county line is close above
            ax.annotate(f"{v:.0f}%", (x, v), xytext=(dx, o), textcoords="offset points", ha=ha, color=tc, fontsize=d4.NOTE_PT,
                        fontweight="semibold", va="bottom" if o > 0 else ("center" if o == 0 else "baseline"),
                        path_effects=[pe.withStroke(linewidth=5, foreground=d4.BG)], zorder=5)
    if wb: ends = [(lfp, "In the\nlabor force", OT, 0), (ep, "With\na job", BT, -3), (cep, cmp_lab, d4.TEXT_MUTED, 5)]
    else: ends = [(lfp, "In the\nlabor force", OT, 4.5), (ep, "With\na job", BT, -4.5), (cep, cmp_lab, d4.TEXT_MUTED, 5)]
    for s, l, c, dy in ends:
        ax.annotate(l, (2022, s.value.iloc[-1]), xytext=(2026.3 if wb else 2025.0, s.value.iloc[-1] + dy), textcoords="data", va="center",
                    color=c, fontsize=d4.LABEL_PT, fontweight="semibold", annotation_clip=False)
    ax.set_ylim(0, 75); ax.set_xlim(1936 if wb else 1976, 2026 if wb else 2025)
    xt = ([1940, 1950, 1960, 1970] if wb else []) + [1980, 1990, 2000, 2010, 2022]
    ax.set_xticks(xt); ax.set_xticklabels([str(x) for x in xt[:-1]] + ["2020-24"]); ax.yaxis.set_major_formatter(pct)
    ax.set_yticks([0, 20, 40, 60])
    rows = [(r.year, round(r.value, 1), f"{area}, {lbl}") for s, lbl in ((lfp, "in the labor force"), (ep, "with a job")) for r in s.itertuples()]
    rows += [(r.year, round(r.value, 1), f"{cmp_area}, with a job") for r in cep.itertuples()]
    out(fig, slug, "02c-work", rows, title=title, caption=cap, source=src, width="column", data_through="2024")


work(WB, "labor_westbaltimore.csv", "West Baltimore", "Baltimore city", "Baltimore\ncity, with\na job", 1940,
     "By 1980, only about a third of adults here had a job",
     "Share of adults in the labor force (working or looking for work) and with a job, nine tracts, with Baltimore city "
     "dashed. Adults are 14 and over through 1960, 16 and over from 1970 (shaded break); 2010 is the 2008-2012 survey.",
     "NHGIS (IPUMS) decennial census tract counts, 1940-2000, fitted to today's tracts; ACS 2008-2012 and 2020-2024 five-year estimates",
     True)
work(NB, "labor_northbirmingham.csv", "North Birmingham", "Jefferson County", "Jefferson\nCounty,\nwith a job", 1980,
     "Since 1980, fewer than half of adults here have had a job",
     "Share of adults 16 and over in the labor force (working or looking for work) and with a job, four tracts, with "
     "Jefferson County dashed. 2010 is the 2008-2012 survey.",
     "NHGIS (IPUMS) decennial census tract counts, 1980-2000, fitted to today's tracts; ACS 2008-2012 and 2020-2024 five-year estimates",
     False)

# ---------- North Birmingham 02 people and income (old 99q) ----------
H = pd.read_csv(A / "history_final.csv", dtype={"year": str})
pop = H[(H.cand_id == "U034") & (H.measure == "population")].assign(x=lambda d: d.year.map(X)).dropna(subset=["x"]).sort_values("x")
pop = pop[pop.x >= 1980]  # 99q's year map starts at 1980
B200 = pd.read_csv(A / "below200.csv", dtype={"area": str, "year": str})
lw = B200[B200.area == "U034"].assign(x=lambda d: d.year.map(X)).sort_values("x")
us = B200[B200.area == "US"].assign(x=lambda d: d.year.map(X)).sort_values("x")
fig, (a1, a2) = plt.subplots(2, 1, figsize=(1600 / d4.DPI, 1300 / d4.DPI), dpi=d4.DPI, sharex=True, layout="constrained")
fig.get_layout_engine().set(h_pad=0.2, hspace=0.08)
a1.plot(pop.x, pop.value, color=B, marker="o", ms=8, mec=d4.BG, mew=2)
for x, v in zip(pop.x, pop.value): lab(a1, f"{v:,.0f}", (x, v), BT, dy=10, va="bottom", halo=True)
a1.set_ylim(0, pop.value.max() * 1.25); a1.yaxis.set_major_formatter(com); a1.locator_params(axis="y", nbins=4)
a1.set_title("People living in the four tracts", loc="left", fontsize=d4.LABEL_PT, fontweight="semibold", color=d4.TEXT, pad=10)
a2.plot(us.x, us.value, color=d4.CONTEXT, lw=2.5, ls="--")
a2.plot(lw.x, lw.value, color=O, marker="o", ms=8, mec=d4.BG, mew=2)
for x, v in zip(lw.x, lw.value): lab(a2, f"{v:.0f}%", (x, v), OT, dy=10, va="bottom", halo=True)
a2.annotate("North\nBirmingham", (2022, lw.value.iloc[-1]), xytext=(2024.6, lw.value.iloc[-1]), textcoords="data", va="center",
            color=OT, fontsize=d4.LABEL_PT, fontweight="semibold", annotation_clip=False)
a2.annotate("U.S.", (2022, us.value.iloc[-1]), xytext=(2024.6, us.value.iloc[-1]), textcoords="data", va="center",
            color=d4.TEXT_MUTED, fontsize=d4.LABEL_PT, fontweight="semibold", annotation_clip=False)
lab(a2, f"{us.value.iloc[-1]:.0f}%", (2022, us.value.iloc[-1]), d4.TEXT_MUTED, dy=-12, va="top")
a2.set_ylim(0, 100); a2.yaxis.set_major_formatter(pct); a2.set_yticks([0, 20, 40, 60, 80, 100])
a2.set_title("Share of people below 200% of the poverty line", loc="left", fontsize=d4.LABEL_PT, fontweight="semibold", color=d4.TEXT, pad=10)
a2.set_xlim(1976, 2026); xt = [1980, 1990, 2000, 2010, 2022]; a2.set_xticks(xt); a2.set_xticklabels(["1980", "1990", "2000", "2010", "2020-24"])
ch = 100 * (pop.value.iloc[-1] / pop.value.iloc[0] - 1)
rows = [(r.year, round(r.value), "People in the four tracts") for r in pop.itertuples()]
rows += [(r.year, round(r.value, 1), "North Birmingham, below 200% of the poverty line") for r in lw.itertuples()]
rows += [(r.year, round(r.value, 1), "U.S., below 200% of the poverty line") for r in us.itertuples()]
out(fig, NB, "02-people-income", rows, title=f"{abs(ch):.0f}% fewer people, and most still have low incomes",
    caption="People in the four census tracts, 1980 to 2020-2024, and share below 200% of the poverty line, 1990 to 2020-2024, "
            "with the U.S. dashed. Income for 2010 is from the 2008-2012 survey.",
    source="NHGIS (IPUMS) decennial census tract counts, 1980-2010, matched to today's tracts; ACS 2008-2012 and 2020-2024 five-year estimates",
    width="column", data_through="2024")
print("people-income:", pop[["year", "value"]].values.tolist(), lw[["year", "value"]].values.tolist(), us[["year", "value"]].values.tolist(), round(ch, 1))

# ---------- North Birmingham 02b schools (old 99r) ----------
d = pd.read_csv(A / "schools_geocoded_northbirmingham.csv", dtype={"ncessch": str})
r = d[(d.kind == "regular") & (d.enrollment > 0)]
r = r[~((r.ncessch == "010039000118") & (r.year >= 2000))]  # Dupuy turns alternative
g = r.sort_values("year").groupby("ncessch").agg(first=("year", "min"), last=("year", "max"), e0=("enrollment", "first"), e1=("enrollment", "last"))
NAMES = {"010039000109": "Calloway Elementary", "010039000110": "Carver High (old building)", "010039000118": "Dupuy Elementary",
         "010039000120": "Eagan Elementary", "010039000139": "Hudson K-8", "010039000147": "Kingston K-8", "010039000150": "Lewis Elementary",
         "010039000158": "North Birmingham Elementary", "010039000177": "Riggins Elementary", "010039000183": "Shields Elementary",
         "010039001468": "Carver High (new building)", "010020402476": "i3 Academy (charter)"}
g["name"] = g.index.map(NAMES); last_year = int(d.year.max()); g["open"] = g["last"] == last_year
g = g.sort_values(["open", "last", "first"], ascending=[True, True, True])
fig, ax = d4.figure(1600, 1250)
sy = lambda y: f"{y}-{str(y + 1)[2:]}"
for i, (k, s) in enumerate(g.iterrows()):
    ax.barh(i, s["last"] + 1 - s["first"], left=s["first"], height=0.62, color=B if s.open else d4.CONTEXT)
    if not s.open:
        ax.annotate(f"last year {sy(int(s['last']))}", (s["last"] + 1, i), xytext=(6, 0), textcoords="offset points", va="center",
                    color=d4.TEXT_MUTED, fontsize=d4.NOTE_PT, annotation_clip=False)
    elif s["first"] > 2010:
        ax.annotate(f"open, {s.e1:,.0f} students", (s["first"], i), xytext=(-6, 0), textcoords="offset points", va="center", ha="right",
                    color=BT, fontsize=d4.NOTE_PT, fontweight="semibold")
    else:
        ax.annotate(f"open, {s.e1:,.0f} students", (s["last"] + 1, i), xytext=(-8, 0), textcoords="offset points", va="center", ha="right",
                    color=d4.BG, fontsize=d4.NOTE_PT, fontweight="semibold")
ax.set_yticks(range(len(g))); ax.set_yticklabels(g.name, color=d4.TEXT, fontsize=d4.NOTE_PT)
ax.set_xlim(1986, last_year + 1); xt = [1990, 2000, 2010, 2020]; ax.set_xticks(xt); ax.set_xticklabels([sy(x) for x in xt])
ax.grid(axis="y", visible=False); ax.grid(axis="x", visible=True, color=d4.GRID, lw=0.8)  # value axis is x on this timeline
ax.spines["bottom"].set_visible(False); ax.set_ylim(-0.6, len(g) - 0.4)
n86 = int((g["first"] == 1986).sum()); nnow = int(g.open.sum())
rows = [(f"{sy(int(s['first']))} to {sy(int(s['last']))}", int(s.e1),
         f"{s['name']}: students in its last year shown ({'open' if s.open else 'closed or changed'})") for _, s in g.iterrows()]
out(fig, NB, "02b-schools", rows, title=f"{n86} public schools here in 1986, {nnow} today",
    caption=f"Regular public schools in the four census tracts, from the first to the last school year each reported students. "
            f"Blue: open in {sy(last_year)}.",
    source="NCES Common Core of Data school directory, 1986-87 to 2023-24, via the Urban Institute; addresses placed with the Census geocoder",
    width="column", data_through=sy(last_year), cadence="school year")
print("schools:", g[["name", "first", "last", "e1", "open"]].values.tolist())

# ---------- North Birmingham 02d jobs here (old 99l) ----------
d = pd.read_csv(A / "lodes_od_northbirmingham.csv")
fig, ax = d4.figure(1600, 1000); x = np.arange(len(d)); w = 0.38
ax.bar(x - w / 2 - 0.01, d.jobs_in_tracts, w, color=d4.CONTEXT)
ax.bar(x + w / 2 + 0.01, d.held_by_residents, w, color=B)
for i, rr in d.iterrows():
    lab(ax, f"{int(rr.jobs_in_tracts):,}", (i - w / 2 - 0.01, rr.jobs_in_tracts), d4.TEXT, dy=6, va="bottom", fontsize=d4.LABEL_PT)
    ax.annotate(f"{int(rr.held_by_residents):,}\n({rr.pct_held_by_residents:.1f}%)", (i + 0.01, rr.held_by_residents), xytext=(2, 6),
                textcoords="offset points", ha="left", va="bottom", color=BT, fontsize=d4.LABEL_PT, fontweight="semibold", linespacing=1.15)  # starts at the blue bar's left edge, clear of the gray bar
ax.set_xticks(x); ax.set_xticklabels(d.year.astype(str)); ax.set_ylim(0, 12000); ax.yaxis.set_major_formatter(com)
ax.set_yticks([0, 4000, 8000, 12000])
ax.annotate("Jobs located in the four tracts", (0.0, 1.17), xycoords="axes fraction", ha="left", va="bottom", color=d4.TEXT_MUTED, fontsize=d4.LABEL_PT, fontweight="bold")
ax.annotate("Of those, held by people who live there", (0.0, 1.05), xycoords="axes fraction", ha="left", va="bottom", color=BT, fontsize=d4.LABEL_PT, fontweight="bold")
rows = [(str(rr.year), int(rr.jobs_in_tracts), "Jobs located in the four tracts") for rr in d.itertuples()]
rows += [(str(rr.year), int(rr.held_by_residents), "Jobs held by people who live in the four tracts") for rr in d.itertuples()]
rows += [(str(rr.year), float(rr.pct_held_by_residents), "Share of jobs held by people who live in the four tracts (%)") for rr in d.itertuples()]
out(fig, NB, "02d-jobs-here", rows, title="Few of the jobs here went to people who live here",
    caption="Jobs located in the four census tracts, and how many were held by people living in them. Counts are jobs, not people, "
            "and include only workers who live in Alabama.",
    source="Census Bureau, LEHD Origin-Destination Employment Statistics (LODES 8), all jobs",
    width="column", data_through=str(int(d.year.max())))

# ---------- North Birmingham 05 home values (old 99s) ----------
v = pd.read_csv(A / "value_northbirmingham.csv", dtype={"year": str}); v["x"] = v.year.map(X)
nb, co = v[v.area == "North Birmingham"].sort_values("x"), v[v.area == "Jefferson County"].sort_values("x")
fig, ax = d4.figure(1600, 1000)
ax.plot(co.x, co.median_2024usd, color=d4.CONTEXT, lw=2.5, ls="--", marker="o", ms=7, mec=d4.BG, mew=2)
ax.plot(nb.x, nb.median_2024usd, color=B, marker="o", ms=8, mec=d4.BG, mew=2)
for s, c in ((nb, BT), (co, d4.TEXT_MUTED)):
    for x, val in zip(s.x, s.median_2024usd):
        if x == s.x.iloc[-1]:  # last point: label to the left, clear of the series name at the line's end
            ax.annotate(f"${val / 1000:,.0f}K", (x, val), xytext=(-10, 10), textcoords="offset points", ha="right", va="bottom", color=c,
                        fontsize=d4.NOTE_PT, fontweight="semibold", path_effects=[pe.withStroke(linewidth=5, foreground=d4.BG)])
        else: lab(ax, f"${val / 1000:,.0f}K", (x, val), c, dy=11, va="bottom", halo=True)
for s, l, c in ((nb, "North\nBirmingham", BT), (co, "Jefferson\nCounty", d4.TEXT_MUTED)):
    ax.annotate(l, (2022, s.median_2024usd.iloc[-1]), xytext=(2025.0, s.median_2024usd.iloc[-1]), textcoords="data", va="center",
                color=c, fontsize=d4.LABEL_PT, fontweight="semibold", annotation_clip=False)
ax.set_ylim(0, 280000); ax.set_xlim(1976, 2025); xt = [1980, 1990, 2000, 2010, 2022]; ax.set_xticks(xt)
ax.set_xticklabels(["1980", "1990", "2000", "2010", "2020-24"])
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda val, _: f"${val / 1000:,.0f}K")); ax.set_yticks([0, 100000, 200000])
rows = [(r.year, float(r.median_2024usd), f"{r.area}, typical owner's home value (2024 dollars)") for s in (nb, co) for r in s.itertuples()]
out(fig, NB, "05-home-values", rows, title="Home values here have not grown since 1980",
    caption="Typical (median) value of an owner's home, in 2024 dollars, as estimated by owners. 2010 is the 2008-2012 survey.",
    source="NHGIS (IPUMS) decennial census, 1980-2000, fitted to today's tracts; ACS 2008-2012 and 2020-2024; CPI-U",
    width="column", data_through="2024")

# ---------- North Birmingham 06 food insecurity (old 99s) ----------
F = {}
for name, f in (("North Birmingham", "northbirmingham"), ("West Baltimore", "westbaltimore"), ("West Dayton", "westdayton")):
    t = pd.read_csv(A / f"transport_{f}.csv"); F[name] = float(t[(t.area == name) & (t.measure == "FOODINSECU")].value.iloc[0])
    usf = float(t[(t.area.str.startswith("PLACES")) & (t.measure == "FOODINSECU")].value.iloc[0])
F["U.S."] = usf
fig, ax = d4.figure(1600, 1000)
names = list(F); vals = [F[k] for k in names]
cols = [B, d4.CONTEXT, d4.CONTEXT, d4.CONTEXT]; tcs = [BT, d4.TEXT, d4.TEXT, d4.TEXT]
ax.bar(range(len(names)), vals, color=cols, width=0.6)
for i, val in enumerate(vals): lab(ax, f"{val:.0f}%", (i, val), tcs[i], dy=6, va="bottom", fontsize=d4.LABEL_PT + 2, fontweight="bold" if i == 0 else "semibold")
ax.set_xticks(range(len(names))); ax.set_xticklabels([n.replace(" ", "\n") if n != "U.S." else n for n in names], color=d4.TEXT, fontsize=d4.LABEL_PT)
ax.set_ylim(0, 70); ax.yaxis.set_major_formatter(pct); ax.set_yticks([0, 20, 40, 60])
out(fig, NB, "06-food-insecurity", [("2023", round(val, 1), n) for n, val in F.items()],
    title="About half of adults in all three places were food insecure",
    caption="Share of adults food insecure at some point in the past year, 2023. U.S. means census tracts in the 40 states "
            "with this measure, weighted by population.",
    source="CDC PLACES 2025 release, model estimates for 2023, weighted by tract population",
    width="column", data_through="2023")
print("food:", F)
print("alt changes:", NOTES)
