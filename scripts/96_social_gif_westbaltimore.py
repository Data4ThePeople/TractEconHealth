"""Animated GIF of West Baltimore chart 02c (share of adults in the labor force and with a job) for social posts.

The lines draw in from 1940 to 2020-2024 over about 8 seconds, then the finished chart holds for about 5.
Same data, colors, labels and title as scripts/99c_labor_chart.py (posts/spotlight-west-baltimore/images/02c-work.png).
A value label appears only when a line reaches a real data point, so no in-between values are shown.
Output: posts/spotlight-west-baltimore/social/work-since-1940.gif
"""
import io, sys
from pathlib import Path
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent))
from common import ROOT
from plot_style import use_house_style, titleblock, credit, INK, GRID, BLUE, MAGENTA, INK_DIM, SURFACE

use_house_style()
OUT = ROOT / "posts/spotlight-west-baltimore/social"; OUT.mkdir(parents=True, exist_ok=True)
X = {"1940": 1940, "1950": 1950, "1960": 1960, "1970": 1970, "1980": 1980, "1990": 1990, "2000": 2000, "2008-2012": 2010, "2020-2024": 2022}
d = pd.read_csv(ROOT / "analysis/spotlight/labor_westbaltimore.csv", dtype={"year": str}); d["x"] = d.year.map(X)
get = lambda a, m: d[(d.area == a) & (d.measure == m)].sort_values("x")
lfp, ep, cep = get("West Baltimore", "lfp"), get("West Baltimore", "epop"), get("Baltimore city", "epop")
SECONDS, HOLD, FRAME_MS, END = 8.0, 5.0, 80, 2022


def clip(s, xc):
    """Points up to xc, plus an interpolated end point so the line grows smoothly (no label on it)."""
    x, y = s.x.to_numpy(float), s.value.to_numpy(float)
    keep = x <= xc
    if keep.all() or not keep.any(): return x[keep], y[keep], x[keep], y[keep]
    i = keep.sum()
    return np.append(x[:i], xc), np.append(y[:i], np.interp(xc, x[i - 1:i + 1], y[i - 1:i + 1])), x[:i], y[:i]


def frame(xc):
    fig, ax = plt.subplots(figsize=(10, 6.4)); fig.subplots_adjust(left=0.08, right=0.83, top=0.72, bottom=0.15)
    ax.axvspan(1964, 1966, color=GRID, alpha=0.5, lw=0)
    lx, ly, _, _ = clip(cep, xc)
    if len(lx) > 1: ax.plot(lx, ly, color=INK_DIM, lw=2, ls="--")
    for s, col, off in ((lfp, MAGENTA, 10), (ep, BLUE, -17)):
        lx, ly, px, py = clip(s, xc)
        if len(lx) > 1: ax.plot(lx, ly, color=col, lw=2)
        ax.plot(px, py, "o", color=col, ms=8, mec=SURFACE, mew=2)
        for x, v in zip(px, py):
            ax.annotate(f"{v:.0f}%", (x, v), xytext=(0, off), textcoords="offset points", ha="center", color=INK, fontsize=9.5)
    if xc >= END:  # end labels only on the finished chart, as in the published version
        for s, lab in ((lfp, "In the labor force"), (ep, "With a job"), (cep, "Baltimore city,\nwith a job")):
            ax.annotate(lab, (END, s.value.iloc[-1]), xytext=(2026.5, s.value.iloc[-1] + (3 if "city" in lab else 0)), textcoords="data",
                        va="center", color=INK, fontsize=10, annotation_clip=False)
    ax.set_ylim(0, 75); ax.set_xlim(1936, 2026)
    xt = [1940, 1950, 1960, 1970, 1980, 1990, 2000, 2010, 2022]; ax.set_xticks(xt); ax.set_xticklabels([str(x) for x in xt[:-1]] + ["2020-24"])
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:.0f}%"))
    ax.grid(axis="y", color=GRID, linewidth=0.6); ax.tick_params(length=0)
    for sp in ("left", "bottom"): ax.spines[sp].set_color(GRID)
    ax.legend(handles=[Line2D([], [], color=MAGENTA, lw=2, marker="o", label="West Baltimore, in the labor force"),
                       Line2D([], [], color=BLUE, lw=2, marker="o", label="West Baltimore, with a job"),
                       Line2D([], [], color=INK_DIM, lw=2, ls="--", label="Baltimore city, with a job")],
              loc="upper left", frameon=False, labelcolor=INK, fontsize=9.5, ncol=3, bbox_to_anchor=(0, 1.11))
    titleblock(fig, "By 1980, only about a third of adults here had a job",
               "Share of adults working or looking for work, and share with a job, West Baltimore's nine tracts. Adults are 14 and over\n"
               "through 1960 and 16 and over from 1970 (shaded break). The 2010 point is from the 2008-2012 survey.")
    credit(fig, "Source: NHGIS (IPUMS) decennial census tract counts, 1940-2000, fitted to today's tracts; ACS 2008-2012 and 2020-2024 five-year estimates.")
    buf = io.BytesIO(); fig.savefig(buf, format="png", dpi=120); plt.close(fig); buf.seek(0)
    return Image.open(buf).convert("RGB")


n = int(SECONDS * 1000 / FRAME_MS)
frames = [frame(1940 + (END - 1940) * k / (n - 1)) for k in range(n)]
frames[-1] = frame(END)
pal = frames[-1].quantize(colors=128)
q = [f.quantize(palette=pal) for f in frames]
durs = [FRAME_MS] * (len(q) - 1) + [int(HOLD * 1000)]
q[0].save(OUT / "work-since-1940.gif", save_all=True, append_images=q[1:], duration=durs, loop=0, optimize=True)
frames[-1].save(OUT / "work-since-1940-last.png")
print("frames", len(q), "size", frames[-1].size)
