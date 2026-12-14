"""Older spotlight charts redrawn in the new site design (2026-12-14), per ~/.claude/d4tp-process/CHARTS.md,
"Rebuilding an older chart in the new design". Usage: python scripts/99ka_charts_v2_cities.py U047

Same data, numbers, date ranges, axis scales and chart types as the old charts (81, 82, 89, 91, 93). Only the look
changes: white background, Inter, site colors, and no title, subtitle or source drawn in the picture. Each chart
writes the PNG, a CSV (date, value, series) and a .meta.json (title, caption, source, alt) to
posts/<slug>/images/v2/. The old pictures stay in images/ until Eric approves the swap.

HOLC maps keep the grade colors of the 1937 maps (A green, B blue, C yellow, D red): the posts say D areas were
"shaded red", and the word redlining comes from that color. This is the one place the series colors are not used.
"""
import json, os, sys
from pathlib import Path
import numpy as np, pandas as pd, geopandas as gpd, matplotlib.pyplot as plt
from matplotlib.patches import Patch
from matplotlib.lines import Line2D
sys.path.insert(0, str(Path(__file__).parent)); sys.path.insert(0, os.path.expanduser("~/.claude/d4tp-process"))
from common import ROOT, RAW
import d4tp_chart_style as d4

src81 = (Path(__file__).parent / "81_spotlight_charts.py").read_text()
CFG = eval(src81[src81.index("CFG = {") + 6: src81.index("\n}\n") + 2])
CID = sys.argv[1]; C = CFG[CID]; NAME = C["name"]
A = ROOT / "analysis/spotlight"; POSTD = ROOT / "posts" / C["slug"]; OUT = POSTD / "images" / "v2"; OUT.mkdir(parents=True, exist_ok=True)
POST = (POSTD / "POST.md").read_text().replace("(images/v2/", "(images/")  # posts now point at v2
d4.use()
B, O, T = d4.SERIES[0], d4.SERIES[1], d4.SERIES[2]
BT, OT, TT = d4.SERIES_TEXT[0], d4.SERIES_TEXT[1], d4.SERIES_TEXT[2]
pct = plt.FuncFormatter(lambda v, _: f"{v:.0f}%"); com = plt.FuncFormatter(lambda v, _: f"{v:,.0f}")
HOLC = {"A": "#5a9e6f", "B": "#4f8fc0", "C": "#d9b52c", "D": "#c4554d"}  # 1937 map colors
NOTES = []  # alt-text color words changed, to tell Eric


def alt_of(png):
    for line in POST.splitlines():
        if line.startswith("![") and f"images/{png})" in line:
            return line[2:line.index("](")]
    raise KeyError(png)


def out(fig, stem, rows, alt_fix=(), **meta):
    if f"images/{stem}.png)" not in POST:
        plt.close(fig); print("skipped", stem, "(not in POST.md)"); return
    d4.save(fig, OUT / f"{stem}.png"); plt.close(fig)
    pd.DataFrame(rows, columns=["date", "value", "series"]).to_csv(OUT / f"{stem}.csv", index=False)
    alt = alt_of(f"{stem}.png")
    for a, b in alt_fix:
        assert a in alt, (stem, a); alt = alt.replace(a, b); NOTES.append((stem, a, b))
    d4.write_meta(OUT / stem, alt=alt, **meta)
    print("wrote", stem)


def note(ax, x, y, s, color=None, **kw):
    kw.setdefault("fontsize", d4.NOTE_PT)
    ax.annotate(s, (x, y), color=color or d4.TEXT, **kw)


sets = pd.read_csv(A / "final_sets.csv", dtype={"tracts": str}).set_index("cand_id")
TR = sets.loc[CID, "tracts"].split(";"); N = len(TR)
NW = {6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten", 11: "11", 12: "12"}.get(N, str(N))
H = pd.read_csv(A / "history_final.csv", dtype={"year": str}); H = H[H.fit.isna() | (H.fit >= 0.8)]; h = H[H.cand_id == CID]
G20 = gpd.read_file(RAW / "tiger" / "cb_2020_us_tract_500k.shp").set_index("GEOID")

# ---------- 00 key measures (same layout as Martinsville and Owsley) ----------
K = pd.read_csv(A / "key_measures.csv"); K = K[K.cand_id == CID]
PANEL_NAME = {"R007": "McDowell's coal camps"}; PN = PANEL_NAME.get(CID, NAME)
LABEL = {"Median household income": "Median household income", "Poverty rate (%)": "People in poverty",
         "Unemployment rate (%)": "Unemployment rate", "Households on SNAP (%)": "Households on SNAP",
         "Homes vacant (%)": "Homes vacant", "Life expectancy (years)": "Life expectancy at birth",
         "Fair or poor health (%)": "Adults in fair or poor health", "Diabetes (%)": "Adults with diabetes",
         "High blood pressure (%)": "Adults with high blood pressure", "Frequent mental distress (%)": "Adults with frequent mental distress"}
fmt = lambda m, v: f"${round(v, -2):,.0f}" if m.startswith("Median") else (f"{v:.1f} yrs" if m.startswith("Life") else f"{v:.0f}%")
le_src = K[K.measure == "Life expectancy (years)"].source.iloc[0]
le_dt, le_name = (("2010-2015", "USALEEP (life expectancy 2010-2015)") if le_src.startswith("USALEEP") else
                  ("2021-2023", "County Health Rankings (life expectancy 2021-2023, county-wide)"))
pl_rel = "CDC PLACES 2024" if "2024" in K[K.side == "health"].source.iloc[-1] else "CDC PLACES 2025"
pl_yr = "2022" if pl_rel.endswith("2024") else "2023"
fig = plt.figure(figsize=(1600 / d4.DPI, 2000 / d4.DPI), dpi=d4.DPI)
x0, x1, xv, xu = 0.05, 0.95, 0.78, 0.95; y = 0.95; rows = []
for side, head in (("economic", "Economy"), ("health", "Health")):
    fig.text(x0, y, head, fontsize=d4.LABEL_PT + 2, fontweight="bold", color=d4.TEXT, va="bottom")
    fig.text(xv, y, PN if len(PN) < 22 else "Here", fontsize=d4.TICK_PT, fontweight="semibold", color=BT, ha="right", va="bottom")
    fig.text(xu, y, "U.S.", fontsize=d4.TICK_PT, fontweight="semibold", color=d4.TEXT_MUTED, ha="right", va="bottom")
    y -= 0.012
    for r in K[K.side == side].itertuples():
        fig.add_artist(plt.Line2D([x0, x1], [y, y], color=d4.GRID, lw=1, transform=fig.transFigure))
        yc = y - 0.035
        fig.text(x0, yc, LABEL[r.measure], fontsize=d4.LABEL_PT, color=d4.TEXT, va="center")
        fig.text(xv, yc, fmt(r.measure, r.value), fontsize=d4.LABEL_PT + 4, fontweight="bold", color=d4.TEXT, ha="right", va="center")
        fig.text(xu, yc, fmt(r.measure, r.us_value), fontsize=d4.LABEL_PT, color=d4.TEXT_MUTED, ha="right", va="center")
        mx = max(r.value, r.us_value)
        for j, (v, c) in enumerate(((r.value, d4.ACCENT), (r.us_value, d4.CONTEXT))):
            fig.add_artist(plt.Rectangle((x0, yc - 0.028 - j * 0.011), 0.52 * v / mx, 0.007, color=c, lw=0, transform=fig.transFigure))
        dt = le_dt if r.measure.startswith("Life") else (pl_yr if side == "health" else "2020-2024")
        rows += [(dt, r.value, f"{PN}: {r.measure}"), (dt, r.us_value, f"United States: {r.measure}")]
        y -= 0.082
    y -= 0.05
out(fig, "00-key-measures", rows, title=f"{PN} by the numbers",
    caption=f"The {NW} census tracts compared with the United States. Blue bar: {PN}. Gray bar: U.S.",
    source=f"Census Bureau, American Community Survey 2020-2024; {pl_rel} (model estimates for adults); {le_name}",
    width="column", data_through="2024")

# ---------- 01 HOLC map (urban picks) ----------
outline = G20.loc[TR].to_crs(4326).dissolve(); minx, miny, maxx, maxy = outline.total_bounds
if "city" in C:
    roads = gpd.read_file(RAW / "tiger" / "roads" / f"tl_2024_{C['county']}_roads.shp").to_crs(4326)
    holc = gpd.read_file(RAW / "holc" / "mappinginequality.json", bbox=(minx - 0.1, miny - 0.08, maxx + 0.1, maxy + 0.08)).to_crs(4326)
    holc = holc[(holc.city == C["city"]) & (holc.state == C["state"])]
    lx = [lo for _, la, lo in C["labels"]] + [minx, maxx]; ly = [la for _, la, lo in C["labels"]] + [miny, maxy]
    p = 0.012; x0_, x1_, y0_, y1_ = min(lx) - p - 0.02, max(lx) + p + 0.02, min(ly) - p, max(ly) + p
    k = np.cos(np.radians((y0_ + y1_) / 2)); asp = (y1_ - y0_) / ((x1_ - x0_) * k)
    if asp < 0.62: d = (0.62 * (x1_ - x0_) * k - (y1_ - y0_)) / 2; y0_, y1_ = y0_ - d, y1_ + d
    if asp > 1.0: d = ((y1_ - y0_) / k - (x1_ - x0_)) / 2; x0_, x1_ = x0_ - d, x1_ + d
    mh = 8 * (y1_ - y0_) / ((x1_ - x0_) * k)
    fig = plt.figure(figsize=(8, mh + 1.3), dpi=d4.DPI); ax = fig.add_axes([0, 1.3 / (mh + 1.3), 1, mh / (mh + 1.3)])
    for gr, col in HOLC.items():
        sub = holc[holc.grade == gr]
        if len(sub): sub.plot(ax=ax, color=col, alpha=0.55, edgecolor=d4.BG, linewidth=0.6)
    other = holc[~holc.grade.isin(list(HOLC))]
    if len(other): other.plot(ax=ax, color=d4.CONTEXT, alpha=0.25, edgecolor=d4.BG, linewidth=0.6)
    roads[(roads.MTFCC == "S1100") | roads.FULLNAME.isin(C.get("extra_roads", []))].plot(ax=ax, color=d4.TEXT_MUTED, linewidth=1.6)
    outline.boundary.plot(ax=ax, color=d4.TEXT, linewidth=2.6)
    for lab, la, lo in C["labels"]:
        ax.annotate(lab, (lo, la), ha="center", va="center", color=d4.TEXT, fontsize=d4.LABEL_PT, fontweight="semibold",
                    bbox=dict(boxstyle="round,pad=0.25", fc=d4.BG, ec="none", alpha=0.85))
    ax.set_xlim(x0_, x1_); ax.set_ylim(y0_, y1_); ax.set_aspect(1 / k); ax.set_axis_off()
    leg = [Patch(fc=HOLC[g], alpha=0.55, label=l) for g, l in
           [("A", "A, \"best\""), ("B", "B, \"still desirable\""), ("C", "C, \"declining\""), ("D", "D, \"hazardous\"")]]
    leg += [Line2D([], [], color=d4.TEXT, lw=2.6, label=f"{NAME} (this story)"), Line2D([], [], color=d4.TEXT_MUTED, lw=1.6, label="Freeways today")]
    fig.legend(handles=leg, loc="lower center", ncol=2, bbox_to_anchor=(0.5, 0.01), frameon=False, fontsize=d4.NOTE_PT,
               labelcolor=d4.TEXT, handlelength=1.6, columnspacing=1.6)
    rows = [(C["holc_year"], round(float((holc.grade == g).sum())), f"HOLC areas graded {g}, {C['city']}") for g in HOLC]
    out(fig, "01-map", rows, alt_fix=(("outlined in white", "outlined in black"),) if "outlined in white" in alt_of("01-map.png") else (),
        title=f"{NAME} on the {C['holc_year']} federal mortgage map",
        caption=f"Home Owners' Loan Corporation grades for {C['city']}, with the {NW} census tracts in this story outlined and today's freeways in gray.",
        source="Mapping Inequality, University of Richmond Digital Scholarship Lab; Census Bureau TIGER/Line 2024 roads and 2020 tracts",
        width="wide", data_through=C["holc_year"])

# ---------- 02 population ----------
YX = {"1970": 1970, "1980": 1980, "1990": 1990, "2000": 2000, "2010": 2010, "2020-2024": 2022}
pop = h[h.measure == "population"].assign(x=lambda d: d.year.map(YX)).dropna(subset=["x"]).sort_values("x")
if C.get("pop_early"):
    e = pd.read_csv(A / f"population_early_{CID}.csv")
    e = e[e.fit >= 0.8].rename(columns={"pop": "value"}).assign(x=lambda d: d.year.astype(float), year=lambda d: d.year.astype(str))[["year", "x", "value"]]
    pop = pd.concat([e, pop[["year", "x", "value"]]]).sort_values("x")
fig, ax = d4.figure()
ax.plot(pop.x, pop.value, color=B, marker="o", ms=8, mec=d4.BG, mew=2)
for i_, (x, v) in enumerate(zip(pop.x, pop.value)):
    first = i_ == 0 or v >= pop.value.iloc[i_ - 1]  # first point or rising into it: label above; falling into it: below and left, clear of the line
    ax.annotate(f"{v:,.0f}", (x, v), xytext=(0, 12) if first else (-6, -8), textcoords="offset points", ha="center" if first else "right",
                va="bottom" if first else "top", color=d4.TEXT, fontsize=d4.NOTE_PT, fontweight="semibold")
ax.set_ylim(0, pop.value.max() * 1.18); ax.set_xlim(pop.x.min() - 4, 2027)
ax.set_xticks(list(pop.x)); ax.set_xticklabels([("2020-24" if x == 2022 else str(int(x))) for x in pop.x]); ax.yaxis.set_major_formatter(com)
first, last, y0 = pop.value.iloc[0], pop.value.iloc[-1], int(pop.x.iloc[0]); ch = 100 * (last / first - 1)
t = (f"{NAME} has {abs(ch):.0f}% fewer people than in {y0}" if ch <= -5 else
     f"{NAME} has {ch:.0f}% more people than in {y0}" if ch >= 5 else f"{NAME}'s population, {y0} to today")
out(fig, "02-population", [(r.year, round(r.value), f"People in the {NW} tracts") for r in pop.itertuples()],
    title=C.get("pop_title", t), caption=f"People living in the {NW} census tracts, counted on today's tract lines.",
    source=f"NHGIS (IPUMS) decennial census tract counts, {y0}-2010, matched to today's tracts; ACS 2020-2024 five-year estimates",
    width="column", data_through="2024", cadence="every 10 years")

# ---------- 03 low income and vacancy ----------
LX = {"1970": 1970, "1980": 1980, "1990": 1990, "2000": 2000, "2008-2012": 2010, "2010": 2010, "2020-2024": 2022}
B200 = pd.read_csv(A / "below200.csv", dtype={"area": str}); PL = C.get("pov_line")
lw = B200[B200.area == CID].assign(x=lambda d: d.year.map(LX)).sort_values("x")
us = B200[B200.area == "US"].assign(x=lambda d: d.year.map(LX)).sort_values("x")
vc = h[(h.measure == "vacancy_rate") & (h.year != "2008-2012")].assign(x=lambda d: d.year.map(LX)).dropna(subset=["x"]).sort_values("x")
pv = h[h.measure == "poverty_rate"].assign(x=lambda d: d.year.map(LX)).dropna(subset=["x"]).sort_values("x") if PL else None
fig, ax = d4.figure()
series = ([(pv, "Poverty", 0, "People below the poverty line")] if PL else []) + \
         [(lw, "Low income", 1, "People below 200% of the poverty line"), (vc, "Homes vacant", 2, "Homes vacant")]
for d_, lab, slot, _ in series:
    ax.plot(d_.x, d_.value, color=d4.SERIES[slot], marker="o", ms=7, mec=d4.BG, mew=1.5)
if not PL: ax.plot(us.x, us.value, color=d4.CONTEXT, ls="--", lw=2)
usv = us.set_index("x").value if not PL else pd.Series(dtype=float)
for d_, lab, slot, _ in series:
    for x, v in zip(d_.x, d_.value):
        dn = lab == "Homes vacant" and (PL or (x in usv.index and 0 <= usv[x] - v < 7))
        ax.annotate(f"{v:.0f}%", (x, v), xytext=(0, -20 if dn else 10), textcoords="offset points", ha="center",
                    color=d4.SERIES_TEXT[slot], fontsize=d4.NOTE_PT - 1, fontweight="semibold")
top = 100 if lw.value.max() > 80 else max(lw.value.max(), 60) + 10
ax.set_ylim(0, min(100, np.ceil(top / 10) * 10)); ax.set_xlim(1966 if PL else 1986, 2025)
xt = ([1970, 1980] if PL else []) + [1990, 2000, 2010, 2022]
ax.set_xticks(xt); ax.set_xticklabels([str(x) for x in xt[:-1]] + ["2020-24"]); ax.yaxis.set_major_formatter(pct)
ends = [(d_.value.iloc[-1], lab, d4.SERIES_TEXT[slot]) for d_, lab, slot, _ in series] + ([] if PL else [(us.value.iloc[-1], "U.S., low income", d4.TEXT_MUTED)])
gapu = ax.get_ylim()[1] * 0.07; pos = []
for v, l, c in sorted(ends):
    yy = v if not pos or v - pos[-1] >= gapu else pos[-1] + gapu; pos.append(yy)
    ax.annotate(l, (2022, v), xytext=(2025.5, yy), textcoords="data", va="center", color=c, fontsize=d4.LABEL_PT, fontweight="semibold", annotation_clip=False)
l0, l1 = lw.value.iloc[0], lw.value.iloc[-1]; v0, v1 = vc.value.iloc[0], vc.value.iloc[-1]
t = ("More people with low incomes, more homes empty" if l1 - l0 >= 5 and v1 - v0 >= 3 else
     "Fewer people with low incomes than in 1990, but more homes empty" if l0 - l1 >= 5 and v1 - v0 >= 3 else
     "Most people here have low incomes, and more homes are empty" if v1 - v0 >= 3 else "Most people here have low incomes")
if PL: t = C.get("pov_title", "Poverty here more than doubled since 1970, and more homes are empty")
rows = [(r.year, round(r.value, 1), full) for d_, lab, slot, full in series for r in d_.itertuples()]
if not PL: rows += [(r.year, round(r.value, 1), "U.S., below 200% of the poverty line") for r in us.itertuples()]
out(fig, "03-low-income-vacancy", rows, title=t,
    caption=("Share of people below the poverty line (1970 on) and below 200% of it (1990 on), and share of homes vacant." if PL else
             "Share of people below 200% of the poverty line and share of homes vacant, with the U.S. share below 200% (dashed)."),
    source=("NHGIS (IPUMS) decennial census, 1970-2010, fitted to today's tracts; ACS 2008-2012 and 2020-2024 five-year estimates" if PL else
            "NHGIS (IPUMS) decennial census, 1990-2010; ACS 2008-2012 and 2020-2024 five-year estimates"),
    width="column", data_through="2024")

# ---------- 04 health trend (four small multiples) ----------
if C.get("health4") == "TREND":
    TM = [("DIABETES", "Diabetes"), ("COPD", "COPD"), ("BPHIGH", "High blood pressure"), ("MHLTH", "Frequent mental distress")]
    d = pd.read_csv(A / f"health_trend_{CID}.csv")
    d = d.sort_values("release", key=lambda r: r.str[-4:]).drop_duplicates(["measure", "area", "year"], keep="last")
    fig, axs = plt.subplots(2, 2, figsize=(1600 / d4.DPI, 1300 / d4.DPI), dpi=d4.DPI, sharex=True, layout="constrained")
    fig.get_layout_engine().set(h_pad=0.15, w_pad=0.15)
    rows = []
    for ax, (m, lab) in zip(axs.flat, TM):
        here = d[(d.measure == m) & (d.area == CID)].sort_values("year"); usd = d[(d.measure == m) & (d.area == "US")].sort_values("year")
        ax.plot(here.year, here.value, color=B, marker="o", ms=5, mec=d4.BG, mew=1.2)
        ax.plot(usd.year, usd.value, color=d4.CONTEXT, lw=2, ls="--")
        for dd, c, w in ((here, BT, "bold"), (usd, d4.TEXT_MUTED, "semibold")):
            ax.annotate(f"{dd.value.iloc[-1]:.0f}%", (dd.year.iloc[-1], dd.value.iloc[-1]), xytext=(6, 0), textcoords="offset points", va="center",
                        color=c, fontsize=d4.NOTE_PT, fontweight=w, annotation_clip=False)
            ax.annotate(f"{dd.value.iloc[0]:.0f}%", (dd.year.iloc[0], dd.value.iloc[0]), xytext=(-6, 0), textcoords="offset points", va="center",
                        ha="right", color=c, fontsize=d4.NOTE_PT - 1, annotation_clip=False)
        ax.axvline(2017.5, color=d4.GRID, lw=1.2)
        ax.set_title(lab, loc="left", fontsize=d4.LABEL_PT, fontweight="semibold", color=d4.TEXT)
        ax.set_ylim(0, max(here.value.max(), usd.value.max()) * 1.45); ax.set_xlim(2011.0, 2024.6)
        ax.set_xticks([2014, 2017, 2020, 2023]); ax.yaxis.set_major_formatter(pct); ax.locator_params(axis="y", nbins=4)
        rows += [(int(r.year), round(r.value, 1), f"{NAME}: {lab}") for r in here.itertuples()]
        rows += [(int(r.year), round(r.value, 1), f"United States: {lab}") for r in usd.itertuples()]
    axs[0, 0].annotate(NAME, (0.03, 0.97), xycoords="axes fraction", color=BT, fontsize=d4.NOTE_PT, fontweight="bold", va="top")
    axs[0, 0].annotate("U.S. (dashed)", (0.97, 0.97), xycoords="axes fraction", color=d4.TEXT_MUTED, fontsize=d4.NOTE_PT, fontweight="semibold", va="top", ha="right")
    out(fig, "04-health-trend", rows,
        title=f"{NAME} has been far less healthy than the U.S.",
        caption="Share of adults, CDC model estimates by survey year. The thin line marks CDC's switch from 500 Cities to PLACES.",
        source="CDC 500 Cities (2016-2019 releases) and PLACES (2020-2025 releases), tract estimates weighted by population; "
               "U.S.: 500 Cities national figure (BRFSS) through 2017, average of all tracts from 2018",
        width="wide", data_through="2023", cadence="yearly")

# ---------- 01b county population (rural picks) ----------
if "city" not in C and not C.get("no_01b"):
    cc = pd.read_csv(RAW / "county_pop" / "cencounts.csv", dtype={"fips": str}, na_values=".")
    cfips = C.get("od_fips", C["county"]); old = cc[cc.fips == cfips].iloc[0]
    sp = {int(k_[3:]): old[k_] for k_ in cc.columns if k_.startswith("pop") and pd.notna(old[k_])}
    new = pd.read_csv(RAW / "county_pop" / "county_pop_2000_2020.csv", dtype={"fips": str})
    for yy in (2000, 2010, 2020):
        v = new[(new.fips.isin([C["county"], cfips])) & (new.year == yy)]["pop"]
        if len(v): sp[yy] = int(v.iloc[0])
    sp = pd.Series(sp).sort_index().astype(float)
    fig, ax = d4.figure()
    ax.plot(sp.index, sp.values, color=B, marker="o", ms=7, mec=d4.BG, mew=1.5)
    pk = sp.idxmax()
    ix = list(sp.index)
    for x in sorted({sp.index[0], pk, sp.index[-1]}):
        i_ = ix.index(x); nb = sp.iloc[i_ + 1] if i_ == 0 else sp.iloc[i_ - 1]
        below = x != pk and nb > sp[x]  # neighbor higher: label under the point, clear of the line
        ax.annotate(f"{sp[x]:,.0f}", (x, sp[x]), xytext=(0, -26 if below else 12), textcoords="offset points", ha="center", color=d4.TEXT,
                    fontsize=d4.LABEL_PT, fontweight="semibold")
    ax.set_ylim(0, sp.max() * 1.18); ax.set_xlim(sp.index[0] - 6, 2026)
    ax.set_xticks([yy for yy in range(1900, 2021, 20) if yy >= sp.index[0]]); ax.yaxis.set_major_formatter(com)
    t = f"{C['county_name']} peaked at {sp[pk]:,.0f} people in {pk}" if pk != sp.index[-1] else f"{C['county_name']} has grown since {sp.index[0]}"
    out(fig, "01b-county-population", [(str(k_), int(v), f"{C['county_name']} population") for k_, v in sp.items()], title=t,
        caption=f"People counted in each census, {sp.index[0]}-2020, for the whole county.",
        source="Census Bureau decennial census county counts (1900-1990 file via NBER; 2000-2020 Census API)",
        width="column", data_through="2020", cadence="every 10 years")

# ---------- 04 overdose (county vs. middle U.S. county) ----------
if not C.get("health4"):
    OD = pd.read_parquet(RAW / "cdc" / "overdose_county_model.parquet")
    OD["fips"] = OD.fips.astype(str).str.zfill(5); OD["year"] = OD.year.astype(int); OD["r"] = pd.to_numeric(OD.model_based_death_rate, errors="coerce")
    MID = OD.groupby("year").r.median()
    here = OD[OD.fips == C.get("od_fips", C["county"])].sort_values("year").set_index("year").r
    lab_here = C["county_name"] if not C["county_name"].endswith("Baltimore") else "Baltimore city"
    fig, ax = d4.figure()
    ax.plot(here.index, here.values, color=B, marker="o", ms=6, mec=d4.BG, mew=1.5)
    ax.plot(MID.index, MID.values, color=d4.CONTEXT, lw=2.5, ls="--")
    gap = abs(here.iloc[-1] - MID.iloc[-1]) / max(here.max(), MID.max())
    for i_, (dd, lab, c) in enumerate(((here, lab_here, BT), (MID, "Middle U.S. county", d4.TEXT_MUTED))):
        other = (MID if i_ == 0 else here).iloc[-1]
        off = 0 if gap > 0.12 else (16 if dd.iloc[-1] >= other else -16)
        ax.annotate(f"{lab}\n{dd.iloc[-1]:.0f} per 100,000", (dd.index[-1], dd.iloc[-1]), xytext=(10, off), textcoords="offset points",
                    va="center", color=c, fontsize=d4.LABEL_PT, fontweight="semibold", annotation_clip=False)
    ax.annotate(f"{here.iloc[0]:.0f}", (here.index[0], here.iloc[0]), xytext=(0, 10 if here.iloc[0] >= MID.iloc[0] else -18),
                textcoords="offset points", ha="center", color=BT, fontsize=d4.NOTE_PT, fontweight="semibold")
    ax.set_ylim(0, max(here.max(), MID.max()) * 1.15); ax.set_xticks(range(2003, 2022, 6)); ax.set_xlim(2002, 2021.5)
    r_ = here.iloc[-1] / MID.iloc[-1]
    verb = ("rose far above the typical county" if r_ >= 1.5 else "rose above the typical county" if r_ >= 1.15 else
            "stayed below the typical county" if r_ <= 0.85 else "tracked the typical county")
    rows = [(int(k_), round(v, 1), lab_here) for k_, v in here.items()] + [(int(k_), round(v, 1), "Middle U.S. county") for k_, v in MID.items()]
    out(fig, "04-overdose", rows, title=f"Overdose deaths in {lab_here} {verb}",
        caption=f"Drug overdose deaths per 100,000 people, CDC model estimates, {lab_here} and the middle U.S. county, 2003-2021."
                + (f" {'Citywide' if 'city' in lab_here.lower() else 'County-wide'}, not {NAME} alone." if NAME != C["county_name"] else ""),
        source="CDC National Center for Health Statistics, Drug Poisoning Mortality by County (model-based rates), data.cdc.gov",
        width="column", data_through="2021", cadence="yearly")

# ---------- 04 health bars (life expectancy or one PLACES measure) ----------
if C.get("health4") and C["health4"] != "TREND":
    STATE = {"01": "Alabama", "48": "Texas", "28": "Mississippi", "46": "South Dakota", "54": "West Virginia", "21": "Kentucky", "05": "Arkansas", "51": "Virginia"}
    PNAME = {"COPD": ("COPD", "Adults who have ever been told they have COPD (chronic obstructive pulmonary disease)"),
             "DIABETES": ("diabetes", "Adults who have ever been told they have diabetes")}
    st = C["county"][:2]
    if C["health4"] == "LE":
        chr_ = pd.read_csv(RAW / "chr" / "analytic_supplement_20260325.csv", dtype={"fipscode": str}, low_memory=False).set_index("fipscode")
        le = pd.to_numeric(chr_["v147_rawvalue"], errors="coerce")
        hrows = [(C["county_name"], le[C["county"]]), (STATE[st], le[st + "000"]), ("United States", le["00000"])]
        hf = lambda v: f"{v:.1f} years"; stem = "04-life-expectancy"; dt = "2021-2023"
        title = f"Life expectancy in {C['county_name']} is {round(le['00000'], 1) - round(le[C['county']], 1):.1f} years below the U.S."
        cap = f"Life expectancy at birth, 2021-2023, {C['county_name']}, {STATE[st]} and the United States."
        srcx = "County Health Rankings & Roadmaps, 2026 supplemental release (life expectancy, 2021-2023, from National Vital Statistics deaths)"
    else:
        m = C["health4"]
        plc = pd.read_parquet(RAW / "places" / "places_tract_2025.parquet", columns=["locationname", "measureid", "data_value", "totalpop18plus"])
        plc = plc[plc.measureid == m].copy(); plc["v"] = pd.to_numeric(plc.data_value, errors="coerce"); plc["w"] = pd.to_numeric(plc.totalpop18plus, errors="coerce")
        def wa(dd): dd = dd.dropna(subset=["v", "w"]); return float((dd.v * dd.w).sum() / dd.w.sum())
        hrows = [(C.get("bar_name", NAME), wa(plc[plc.locationname.isin(TR)])), (C["county_name"], wa(plc[plc.locationname.str[:5] == C["county"]])),
                 (STATE[st], wa(plc[plc.locationname.str[:2] == st])), ("United States", wa(plc))]
        hf = lambda v: f"{v:.0f}%"; stem = f"04-{PNAME[m][0].lower()}"; dt = "2023"
        title = f"{PNAME[m][0][0].upper() + PNAME[m][0][1:]} is far more common in {NAME}"
        cap = f"{PNAME[m][1]}, CDC model estimates for 2023. Each area is the average of its census tracts, weighted by adult population."
        srcx = "CDC PLACES 2025 census tract estimates (adult crude prevalence), weighted by adult population"
    fig, ax = d4.figure(1600, 300 + 150 * len(hrows))
    ys = list(range(len(hrows)))[::-1]
    for yy, (lab, v) in zip(ys, hrows):
        first = yy == ys[0]
        ax.barh(yy, v, height=0.6, color=B if first else d4.CONTEXT)
        ax.annotate(hf(v), (v, yy), xytext=(8, 0), textcoords="offset points", va="center", color=BT if first else d4.TEXT,
                    fontsize=d4.LABEL_PT, fontweight="bold" if first else "semibold")
    ax.set_yticks(ys); ax.set_yticklabels([r_[0] for r_ in hrows], fontsize=d4.LABEL_PT); ax.set_xticks([]); ax.grid(False)
    ax.spines["left"].set_visible(False); ax.spines["bottom"].set_visible(False); ax.tick_params(length=0)
    ax.set_xlim(0, max(v for _, v in hrows) * 1.2)
    out(fig, stem, [(dt, round(v, 1), lab) for lab, v in hrows], title=title, caption=cap, source=srcx, width="column", data_through=dt[-4:])

# ---------- West Dayton specials ----------
if CID == "U047":
    # 01c then and now, from scripts/89 (analysis/spotlight/holc_zones_then_now.csv)
    z = pd.read_csv(A / "holc_zones_then_now.csv", dtype={"year": str}); zz = z.set_index(["zone", "year"])
    G = ["West side D areas", "Other D areas", "A, B and C areas"]
    LBL = {"West side D areas": "West side\nD areas\n(48% Black\nin 1940)", "Other D areas": "Other\nD areas\n(4% Black\nin 1940)",
           "A, B and C areas": "A, B and C\nareas\n(under 1%\nBlack)"}
    fig, axs = plt.subplots(1, 2, figsize=(1600 / d4.DPI, 1100 / d4.DPI), dpi=d4.DPI, layout="constrained")
    fig.get_layout_engine().set(w_pad=0.25)
    xs = np.arange(len(G)); bw = 0.38; rows = []
    for ax, col, ttl, f_ in ((axs[0], "own", "Homes owned by the\npeople living in them", lambda v: f"{v:.0f}%"),
                             (axs[1], "people", "People living there", lambda v: f"{round(v, -2):,.0f}")):
        for kk, (yr, colr, tc) in enumerate((("1940", d4.CONTEXT, d4.TEXT_MUTED), ("2020-2024", B, BT))):
            vals = [zz.loc[(g, yr), col] for g in G]
            ax.bar(xs + (kk - 0.5) * bw, vals, width=bw - 0.04, color=colr)
            for xb, v in zip(xs + (kk - 0.5) * bw, vals):
                ax.annotate(f_(v), (xb, v), xytext=(0, 4), textcoords="offset points", ha="center", color=tc, fontsize=d4.NOTE_PT - (3 if col == "people" else 1), fontweight="semibold")
            rows += [(yr, round(v, 1), f"{g}: {'homes owner-occupied (%)' if col == 'own' else 'people'}") for g, v in zip(G, vals)]
        ax.set_xticks(xs); ax.set_xticklabels([LBL[g] for g in G], fontsize=d4.NOTE_PT - 2)
        ax.set_yticks([]); ax.spines["left"].set_visible(False); ax.grid(False)
        ax.set_title(ttl, loc="left", fontsize=d4.LABEL_PT, fontweight="semibold", color=d4.TEXT)
        ax.set_ylim(0, max(zz[col]) * 1.2)
    axs[0].annotate("1940", (0.02, 0.93), xycoords="axes fraction", color=d4.TEXT_MUTED, fontsize=d4.LABEL_PT, fontweight="bold")
    axs[0].annotate("2020-2024", (0.25, 0.93), xycoords="axes fraction", color=BT, fontsize=d4.LABEL_PT, fontweight="bold")
    out(fig, "01c-then-now", rows,
        title="Homeownership rose far more in Dayton's other D areas than on the west side",
        caption="Dayton's 1937 HOLC areas, same land in 1940 and 2020-2024. People in thousands.",
        source="1940 census tracts (NHGIS, IPUMS); Census Bureau, American Community Survey 2020-2024; HOLC map, Mapping Inequality",
        width="wide", data_through="2024")

    # 05 food map: data steps of scripts/91 rerun from its saved inputs, so the counts match the old map
    s91 = (Path(__file__).parent / "91_food_map.py").read_text()
    s91 = s91[:s91.index("# ---- map ----")].replace("from plot_style import", "import plot_style as _ps  #").replace("use_house_style()", "")
    ns = {"__file__": str(Path(__file__).parent / "91_food_map.py")}
    exec(compile(s91, "91_food_map.py (data part)", "exec"), ns)
    L, F, closed, wd, tab = ns["L"], ns["F"], ns["closed"], ns["wd"], ns["tab"]
    d4.use()
    G4 = 4326; ol = wd.to_crs(G4); mnx, mny, mxx, mxy = ol.total_bounds
    p = 0.018; a0, a1, b0, b1 = mnx - p, mxx + p, mny - p, mxy + p; k = np.cos(np.radians((b0 + b1) / 2))
    mh = 8 * (b1 - b0) / ((a1 - a0) * k)
    fig = plt.figure(figsize=(8, mh + 2.0), dpi=d4.DPI); ax = fig.add_axes([0, 2.0 / (mh + 2.0), 1, mh / (mh + 2.0)])
    roads = gpd.read_file(RAW / "tiger" / "roads" / "tl_2024_39113_roads.shp", bbox=(a0, b0, a1, b1)).to_crs(G4)
    roads[roads.MTFCC.isin(["S1100", "S1200"])].plot(ax=ax, color=d4.GRID, linewidth=1.4)
    ol.plot(ax=ax, color=B, alpha=0.07, edgecolor="none"); ol.boundary.plot(ax=ax, color=d4.TEXT, linewidth=2.4)
    Lm = L.to_crs(G4)
    Lm[Lm.kind == "Convenience or dollar store"].plot(ax=ax, color=d4.CONTEXT, markersize=14, zorder=3)
    F[F.kind == "fast_food"].to_crs(G4).plot(ax=ax, color=O, markersize=26, edgecolor=d4.BG, linewidth=0.5, zorder=4)
    closed.to_crs(G4).plot(ax=ax, marker="x", color=d4.TEXT, markersize=70, linewidth=2, zorder=5)
    Lm[Lm.kind == "Smaller grocery store"].plot(ax=ax, marker="s", color=B, alpha=0.45, markersize=30, edgecolor=d4.BG, linewidth=0.5, zorder=5)
    Lm[Lm.kind == "Full grocery store"].plot(ax=ax, marker="s", color=B, markersize=120, edgecolor=d4.BG, linewidth=1.2, zorder=6)
    gc = Lm[Lm.kind == "Gem City Market"]; gc.plot(ax=ax, marker="*", color=T, markersize=480, edgecolor=d4.BG, linewidth=0.8, zorder=7)
    for r in gc.itertuples():
        ax.annotate("Gem City Market", (r.geometry.x, r.geometry.y), xytext=(-14, 8), ha="right", textcoords="offset points", color=TT,
                    fontsize=d4.LABEL_PT, fontweight="bold", bbox=dict(boxstyle="round,pad=0.2", fc=d4.BG, ec="none", alpha=0.85), zorder=8)
    for r in Lm[Lm.kind == "Full grocery store"].itertuples():
        if a0 <= r.geometry.x <= a1 and b0 <= r.geometry.y <= b1:
            nm = r.Store_Name.split(" 30")[0].split(" 8")[0].split("  ")[0].title().replace("Kroger 836", "Kroger").strip()
            left = "Gettysburg Grocery" in r.Store_Name
            ax.annotate(nm.replace("Homefull Gettysburg Grocery", "GG's (Homefull, 2025)"), (r.geometry.x, r.geometry.y),
                        xytext=(-9, -13) if left else (9, -13), ha="right" if left else "left", textcoords="offset points", color=BT,
                        fontsize=d4.NOTE_PT - 1, fontweight="semibold", bbox=dict(boxstyle="round,pad=0.15", fc=d4.BG, ec="none", alpha=0.85), zorder=8)
    ax.set_xlim(a0, a1); ax.set_ylim(b0, b1); ax.set_aspect(1 / k); ax.set_axis_off()
    leg = [Line2D([], [], marker="*", color="none", markerfacecolor=T, markersize=17, label="Gem City Market (co-op grocery, 2021)"),
           Line2D([], [], marker="s", color="none", markerfacecolor=B, markersize=11, label="Full grocery store"),
           Line2D([], [], marker="s", color="none", markerfacecolor=B, alpha=0.45, markersize=7, label="Smaller grocery store"),
           Line2D([], [], marker="x", color=d4.TEXT, markersize=9, lw=0, mew=2, label="Full grocery store closed since 2005"),
           Line2D([], [], marker="o", color="none", markerfacecolor=O, markersize=8, label="Fast food"),
           Line2D([], [], marker="o", color="none", markerfacecolor=d4.CONTEXT, markersize=6, label="Convenience or dollar store"),
           Line2D([], [], color=d4.TEXT, lw=2.4, label=f"{NAME} ({NW} tracts)")]
    fig.legend(handles=leg, loc="lower center", ncol=2, bbox_to_anchor=(0.5, 0.01), frameon=False, fontsize=d4.NOTE_PT - 1,
               labelcolor=d4.TEXT, handletextpad=0.4, columnspacing=1.2)
    cv_in = int(tab.query("kind == 'Convenience or dollar store' and where == 'inside'").n.iloc[0])
    out(fig, "05-food-map", [("2026", int(r.n), f"{r.kind}, {r.where}") for r in tab.itertuples()],
        title=f"Inside West Dayton: no full grocery store, {cv_in} convenience and dollar stores",
        caption="Stores in and around West Dayton that accept SNAP today. X marks full grocery stores that closed since 2005.",
        source="USDA SNAP retailer locator (stores today; closed stores from the 2005-2025 historical file); OpenStreetMap (fast food, may miss places); "
               "Census Bureau TIGER/Line 2024 roads and 2020 tracts",
        width="wide", data_through="2026")

if CID in ("U047", "U039"):
    outn = {"U047": "westdayton", "U039": "westbaltimore"}[CID]
    d = pd.read_csv(A / f"transport_{outn}.csv"); g = lambda a, m: float(d[(d.area == a) & (d.measure == m)].value.iloc[0])
    M = [("Households with\nno vehicle", g(NAME, "households_no_vehicle_pct"), g("United States", "households_no_vehicle_pct")),
         ("Adults without\nreliable transportation\nin the past year", g(NAME, "LACKTRPT"), g("PLACES tracts (40 states)", "LACKTRPT")),
         ("Adults who were\nfood insecure in\nthe past year", g(NAME, "FOODINSECU"), g("PLACES tracts (40 states)", "FOODINSECU"))]
    fig, ax = d4.figure(1600, 1050); x = np.arange(len(M)); w = 0.36
    for i, (lab, here, cmp_) in enumerate(M):
        for dx, v, col, tc in ((-w / 2 - 0.01, here, B, BT), (w / 2 + 0.01, cmp_, d4.CONTEXT, d4.TEXT_MUTED)):
            ax.bar(i + dx, v, w, color=col)
            ax.annotate(f"{v:.0f}%", (i + dx, v), xytext=(0, 6), textcoords="offset points", ha="center", color=tc, fontsize=d4.LABEL_PT, fontweight="semibold")
    ax.set_xticks(x); ax.set_xticklabels([m[0] for m in M], fontsize=d4.NOTE_PT)
    ax.set_ylim(0, max(60, 10 * np.ceil((max(max(m[1], m[2]) for m in M) + 8) / 10))); ax.yaxis.set_major_formatter(pct); ax.set_yticks([0, 20, 40])
    lg = ax.annotate(f"{NAME} ({NW} tracts)", (0.0, 1.06), xycoords="axes fraction", color=BT, fontsize=d4.LABEL_PT, fontweight="bold", va="bottom")
    ax.annotate("   Nationwide", (1.0, 0.5), xycoords=lg, color=d4.TEXT_MUTED, fontsize=d4.LABEL_PT, fontweight="bold", va="center")  # legend above the plot, clear of the bars
    rows = [(("2020-2024" if i == 0 else "2023"), round(v, 1), f"{who}: {lab.replace(chr(10), ' ')}") for i, (lab, here, cmp_) in enumerate(M)
            for who, v in ((NAME, here), ("Nationwide", cmp_))]
    out(fig, "05a-transport", rows,
        title="Fewer cars, less reliable transportation, more food insecurity",
        caption="Share of households with no vehicle (2020-2024) and share of adults without reliable transportation or food in the past year (2023).",
        source="Census Bureau, American Community Survey 2020-2024 (vehicles); CDC PLACES 2025 release, model estimates "
               "(transportation and food; nationwide means tracts in the 40 states with these measures, weighted by population)",
        width="column", data_through="2024")

print("alt changes:", NOTES)
