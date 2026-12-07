"""Animated GIF of North and East Flint chart 03 (people below 200% of the poverty line) for social posts.

The lines draw in from 1990 to 2020-2024 over about 8 seconds, then the finished chart holds for about 5.
Same data, colors, labels and title as scripts/99al_lowincome_chart_northflint.py (images/03-low-income.png).
A value label appears only when a line reaches a real data point, so no in-between values are shown.
Output: posts/spotlight-north-flint/social/low-income-since-1990.gif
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
from plot_style import use_house_style, titleblock, credit, INK, GRID, MAGENTA, SURFACE

use_house_style()
OUT = ROOT / "posts/spotlight-north-flint/social"; OUT.mkdir(parents=True, exist_ok=True)
LX = {"1990": 1990, "2000": 2000, "2008-2012": 2010, "2020-2024": 2022}
B = pd.read_csv(ROOT / "analysis/spotlight/below200.csv", dtype={"area": str})
SER = []
for a, col, ls, lab, mk in (("U013", MAGENTA, "-", "North and East Flint", "o"), ("US", INK, "--", "United States", None)):
    d = B[B.area == a].assign(x=lambda d: d.year.map(LX)).dropna(subset=["x"]).sort_values("x")
    SER.append((d, col, ls, lab, mk))
SECONDS, HOLD, FRAME_MS = 8.0, 5.0, 80


def clip(d, xc):
    """Points up to xc, plus an interpolated end point so the line grows smoothly (no label on it)."""
    x, y = d.x.to_numpy(float), d.value.to_numpy(float)
    keep = x <= xc
    if keep.all() or not keep.any(): return x[keep], y[keep], x[keep], y[keep]
    i = keep.sum()
    return np.append(x[:i], xc), np.append(y[:i], np.interp(xc, x[i - 1:i + 1], y[i - 1:i + 1])), x[:i], y[:i]


def frame(xc):
    fig, ax = plt.subplots(figsize=(10, 5.8)); fig.subplots_adjust(left=0.08, right=0.82, top=0.74, bottom=0.12)
    for d, col, ls, lab, mk in SER:
        lx, ly, px, py = clip(d, xc)
        if len(lx) > 1: ax.plot(lx, ly, color=col, lw=2, ls=ls)
        if mk: ax.plot(px, py, mk, color=col, ms=8, mec=SURFACE, mew=2)
        for x, v in zip(px, py):
            ax.annotate(f"{v:.0f}%", (x, v), xytext=(0, 10), textcoords="offset points", ha="center", color=INK, fontsize=10)
        if xc >= 2022:  # end labels only on the finished chart
            ax.annotate(lab, (2022, d.value.iloc[-1]), xytext=(2024.5, d.value.iloc[-1]), textcoords="data", va="center",
                        color=INK, fontsize=10.5, annotation_clip=False)
    ax.set_xlim(1986, 2024); ax.set_ylim(0, 100); ax.set_xticks([1990, 2000, 2010, 2022]); ax.set_xticklabels(["1990", "2000", "2008-12", "2020-24"])
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:.0f}%"))
    ax.grid(axis="y", color=GRID, linewidth=0.6); ax.set_axisbelow(True); ax.tick_params(length=0)
    for sp in ("left", "bottom"): ax.spines[sp].set_color(GRID)
    titleblock(fig, "Nearly three in four people here live below 200% of the poverty line",
               "Share of people below 200% of the federal poverty line, North and East Flint and the U.S.\nIncome for 2010 is from the 2008-2012 survey.")
    credit(fig, "Source: NHGIS (IPUMS) decennial census, 1990-2000; ACS 2008-2012 and 2020-2024 five-year estimates.")
    buf = io.BytesIO(); fig.savefig(buf, format="png", dpi=120); plt.close(fig); buf.seek(0)
    return Image.open(buf).convert("RGB")


n = int(SECONDS * 1000 / FRAME_MS)
frames = [frame(1990 + (2022 - 1990) * k / (n - 1)) for k in range(n)]
frames[-1] = frame(2022)
pal = frames[-1].quantize(colors=128)
q = [f.quantize(palette=pal) for f in frames]
durs = [FRAME_MS] * (len(q) - 1) + [int(HOLD * 1000)]
q[0].save(OUT / "low-income-since-1990.gif", save_all=True, append_images=q[1:], duration=durs, loop=0, optimize=True)
frames[-1].save(OUT / "low-income-since-1990-last.png")
print("frames", len(q), "size", frames[-1].size)
for d, *_ in SER: print(d[["year", "value"]].to_string(index=False))
