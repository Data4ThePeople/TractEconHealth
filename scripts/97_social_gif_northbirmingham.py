"""Animated GIF of North Birmingham chart 05 (typical owner home value, 2024 dollars) for social posts.

The two lines draw in from 1980 to 2020-2024 over about 8 seconds, then the finished chart holds for about 5.
Same data, colors, labels and title as 05-home-values.png in scripts/99s_value_food_charts_northbirmingham.py.
A value label appears only when a line reaches a real data point, so no in-between values are shown.
Output: posts/spotlight-north-birmingham/social/home-values-since-1980.gif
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
from plot_style import use_house_style, titleblock, credit, INK, INK_DIM, GRID, BLUE, SURFACE

use_house_style()
OUT = ROOT / "posts/spotlight-north-birmingham/social"; OUT.mkdir(parents=True, exist_ok=True)
X = {"1980": 1980, "1990": 1990, "2000": 2000, "2008-2012": 2010, "2020-2024": 2022}
v = pd.read_csv(ROOT / "analysis/spotlight/value_northbirmingham.csv", dtype={"year": str}); v["x"] = v.year.map(X)
nb, co = v[v.area == "North Birmingham"].sort_values("x"), v[v.area == "Jefferson County"].sort_values("x")
SER = [(co, dict(color=INK_DIM, ls="--"), 7), (nb, dict(color=BLUE, ls="-"), 8)]
SECONDS, HOLD, FRAME_MS = 8.0, 5.0, 80


def clip(d, xc):
    """Points up to xc, plus an interpolated end point so the line grows smoothly (no label on it)."""
    x, y = d.x.to_numpy(float), d.median_2024usd.to_numpy(float)
    keep = x <= xc
    if keep.all() or not keep.any(): return x[keep], y[keep], x[keep], y[keep]
    i = keep.sum()
    return np.append(x[:i], xc), np.append(y[:i], np.interp(xc, x[i - 1:i + 1], y[i - 1:i + 1])), x[:i], y[:i]


def frame(xc):
    fig, ax = plt.subplots(figsize=(10, 6)); fig.subplots_adjust(left=0.1, right=0.84, top=0.76, bottom=0.14)
    for d, sty, ms in SER:
        lx, ly, px, py = clip(d, xc)
        if len(lx) > 1: ax.plot(lx, ly, color=sty["color"], ls=sty["ls"], lw=2)
        ax.plot(px, py, "o", color=sty["color"], ms=ms, mec=SURFACE, mew=2)
        for x, val in zip(px, py):
            ax.annotate(f"${val/1000:,.0f}K", (x, val), xytext=(0, 11), textcoords="offset points", ha="center", color=INK, fontsize=10)
    if xc >= 2022:  # end labels only on the finished chart, as in the published version
        for s, lab in ((nb, "North Birmingham"), (co, "Jefferson County")):
            ax.annotate(lab, (2022, s.median_2024usd.iloc[-1]), xytext=(2025, s.median_2024usd.iloc[-1]), textcoords="data", va="center", color=INK, fontsize=10.5, annotation_clip=False)
    ax.set_ylim(0, 280000); ax.set_xlim(1976, 2025); xt = [1980, 1990, 2000, 2010, 2022]; ax.set_xticks(xt); ax.set_xticklabels(["1980", "1990", "2000", "2010", "2020-24"])
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda val, _: f"${val/1000:,.0f}K")); ax.grid(axis="y", color=GRID, linewidth=0.6); ax.tick_params(length=0)
    for sp in ("left", "bottom"): ax.spines[sp].set_color(GRID)
    titleblock(fig, "Home values here have not grown since 1980",
               "Typical value of an owner's home, in 2024 dollars, North Birmingham's four census tracts and Jefferson County.\nValues are owners' own estimates. The 2010 point is from the 2008-2012 survey.")
    credit(fig, "Source: NHGIS (IPUMS) decennial census, 1980-2000, fitted to today's tracts; ACS 2008-2012 and 2020-2024; CPI-U.")
    buf = io.BytesIO(); fig.savefig(buf, format="png", dpi=120); plt.close(fig); buf.seek(0)
    return Image.open(buf).convert("RGB")


n = int(SECONDS * 1000 / FRAME_MS)
frames = [frame(1980 + (2022 - 1980) * k / (n - 1)) for k in range(n)]
frames[-1] = frame(2022)
pal = frames[-1].quantize(colors=128)
q = [f.quantize(palette=pal) for f in frames]
durs = [FRAME_MS] * (len(q) - 1) + [int(HOLD * 1000)]
q[0].save(OUT / "home-values-since-1980.gif", save_all=True, append_images=q[1:], duration=durs, loop=0, optimize=True)
frames[-1].save(OUT / "home-values-since-1980-last.png")
print("frames", len(q), "size", frames[-1].size)
print(v[["area", "year", "median_2024usd"]].to_string())
