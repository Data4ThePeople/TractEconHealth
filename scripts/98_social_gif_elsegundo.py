"""Animated GIF of El Segundo Barrio chart 02 (people, homes and people per occupied home) for social posts.

The three lines draw in from 1960 to 2020 over about 8 seconds, then the finished chart holds for about 5.
Same data, colors, labels, shading and title as 02-people-homes.png in scripts/99y_charts_elsegundo.py.
A value label appears only when a line reaches a real census year, so no in-between values are shown.
Output: posts/spotlight-el-segundo-barrio/social/people-homes-since-1960.gif
"""
import io, sys
from pathlib import Path
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent))
from common import ROOT
from plot_style import use_house_style, titleblock, credit, INK, INK_DIM, GRID, BLUE, MAGENTA, YELLOW, SURFACE

use_house_style()
OUT = ROOT / "posts/spotlight-el-segundo-barrio/social"; OUT.mkdir(parents=True, exist_ok=True)
A = ROOT / "analysis/spotlight"
H = pd.read_csv(A / "housing_nativity_elsegundo.csv", dtype={"year": str}); R = pd.read_csv(A / "recent_elsegundo.csv", dtype={"period": str})
ES = "El Segundo Barrio"
hist = pd.read_csv(A / "history_final.csv", dtype={"year": str}); hist = hist[(hist.cand_id == "U028") & (hist.measure == "population")].set_index("year").value
pop = {1960: float(pd.read_csv(A / "population_early_U028.csv").set_index("year").loc[1960, "pop"])} | {y: float(hist[str(y)]) for y in (1970, 1980, 1990, 2000, 2010, 2020)}
h = H[H.area == ES].set_index("year"); r = R[R.area == ES]
rv = lambda per, m: float(r[(r.period == per) & (r.measure == m)].num.iloc[0])
homes = {int(y): float(h.loc[y, "housing_units"]) for y in h.index} | {2010: rv("2010", "housing_units"), 2020: rv("2020", "housing_units")}
pph = {int(y): float(h.loc[y, "people_per_occupied_home"]) for y in h.index} | {y: rv(str(y), "household_pop") / rv(str(y), "occupied_units") for y in (2010, 2020)}
PANELS = ((pop, BLUE, "People living in the six tracts", lambda v: f"{v:,.0f}", 62000),
          (homes, MAGENTA, "Homes (housing units)", lambda v: f"{v:,.0f}", 16500),
          (pph, YELLOW, "People per occupied home", lambda v: f"{v:.1f}", 5.6))
SECONDS, HOLD, FRAME_MS = 8.0, 5.0, 80
ch_h = 100 * (1 - homes[2020] / homes[1960])


def clip(data, xc):
    """Points up to xc, plus an interpolated end point so the line grows smoothly (no label on it)."""
    x = np.array(sorted(data), float); y = np.array([data[int(k)] for k in x], float)
    keep = x <= xc + 1e-9
    if keep.all() or not keep.any(): return x[keep], y[keep], x[keep], y[keep]
    i = keep.sum()
    return np.append(x[:i], xc), np.append(y[:i], np.interp(xc, x[i - 1:i + 1], y[i - 1:i + 1])), x[:i], y[:i]


def frame(xc):
    fig, axs = plt.subplots(3, 1, figsize=(10, 9.6), sharex=True, gridspec_kw=dict(hspace=0.42))
    fig.subplots_adjust(left=0.1, right=0.95, top=0.83, bottom=0.08)
    for a, (data, col, ttl, fmt, top) in zip(axs, PANELS):
        for x0, x1 in ((1964, 1967), (1973, 1974)): a.axvspan(x0, x1 + 0.6, color=GRID, alpha=0.9, lw=0)
        lx, ly, px, py = clip(data, xc)
        if len(lx) > 1: a.plot(lx, ly, color=col, lw=2)
        a.plot(px, py, "o", color=col, ms=8, mec=SURFACE, mew=2)
        for x, v in zip(px, py): a.annotate(fmt(v), (x, v), xytext=(0, 10), textcoords="offset points", ha="center", color=INK, fontsize=10)
        a.set_ylim(0, top); a.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _, f=fmt: f(v))); a.set_title(ttl, loc="left", color=INK, fontsize=11)
        a.grid(axis="y", color=GRID, linewidth=0.6); a.tick_params(length=0)
        for sp in ("left", "bottom"): a.spines[sp].set_color(GRID)
    axs[0].annotate("Chamizal\nclearance", (1965.8, 62000 * 0.97), ha="center", va="top", color=INK_DIM, fontsize=8.5)
    axs[0].annotate("Tenement\ndrive", (1974.6, 62000 * 0.97), ha="left", va="top", color=INK_DIM, fontsize=8.5)
    axs[2].set_xlim(1955, 2025); axs[2].set_xticks([1960, 1970, 1980, 1990, 2000, 2010, 2020])
    titleblock(fig, f"{ch_h:.0f}% fewer homes than in 1960, and fewer people in each",
               "People, homes and people per occupied home in the census tracts covering this area, 1960 to 2020. The 1960 counts may\n"
               "include homes on land that went to Mexico in 1967. Shaded: the Chamizal clearance (1964-1967) and the tenement drive (1973-1974).")
    credit(fig, "Source: NHGIS (IPUMS) decennial census tract counts, 1960-2000, fitted to today's tracts; Census Bureau 2010 and 2020 censuses.")
    buf = io.BytesIO(); fig.savefig(buf, format="png", dpi=110); plt.close(fig); buf.seek(0)
    return Image.open(buf).convert("RGB")


n = int(SECONDS * 1000 / FRAME_MS)
frames = [frame(1960 + (2020 - 1960) * k / (n - 1)) for k in range(n)]
frames[-1] = frame(2020)
pal = frames[-1].quantize(colors=128)
q = [f.quantize(palette=pal) for f in frames]
durs = [FRAME_MS] * (len(q) - 1) + [int(HOLD * 1000)]
q[0].save(OUT / "people-homes-since-1960.gif", save_all=True, append_images=q[1:], duration=durs, loop=0, optimize=True)
frames[-1].save(OUT / "people-homes-since-1960-last.png")
print("frames", len(q), "size", frames[-1].size, "homes change", round(ch_h, 1))
print({k: round(v) for k, v in pop.items()}, {k: round(v) for k, v in homes.items()}, {k: round(v, 1) for k, v in pph.items()})
