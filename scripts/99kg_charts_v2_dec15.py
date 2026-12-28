"""Pine Ridge, Owsley County and Martinsville charts in the December 15, 2026 site colors (December 28, 2026).

The three posts were drawn in the light design between December 9 and 15 with an older series palette. This runs
the same drawing code (99fh + 99fi, 99eh, 99ij + 99ik + 99io + 99in) against today's shared theme, so data, labels, date ranges,
scales and chart types cannot drift, and writes to posts/<slug>/images/v2/ instead of over the old pictures.
See ~/.claude/d4tp-process/CHARTS.md, "Rebuilding an older chart in the new design".

The old scripts are not changed. EDITS lists every line that differs: each must match the old script exactly once,
or this stops. They do three things: map features get a color that suits them (the old slot 3 was green, the new one
is black, which would hide the rivers among the roads), labels move off lines, borders and each other, and nothing
is downloaded again or written outside images/v2/.

SAME lists pictures that come out looking the same as the published ones. They are not kept in images/v2/.

    .venv/bin/python scripts/99kg_charts_v2_dec15.py [slug ...]
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SETS = {
    "spotlight-pine-ridge": ["99fh_charts_v2_pineridge.py", "99fi_poverty_pineridge.py"],
    "spotlight-owsley-county": ["99eh_charts_v2_owsley.py"],
    "spotlight-martinsville-henry": ["99ij_charts_v2_martinsville.py", "99ik_age_martinsville.py",
                                     "99io_apparel_prices.py", "99in_care_charts_martinsville.py"],
}
SAME = {
    "spotlight-pine-ridge": ["00-key-measures", "01b-county-population", "04-life-expectancy", "05-land-farms",
                             "06-coverage", "07-liver"],
    "spotlight-owsley-county": ["00-key-measures"],
    "spotlight-martinsville-henry": ["00-key-measures", "02-population", "04-diabetes", "09-medicaid", "10-aides",
                                     "10a-care-pay"],
}
RIVER = "ax=ax, color=d4.BG, lw=5.5); river{0}.plot(ax=ax, color=d4.SERIES[3], lw=3.2)"
EDITS = {  # script name: [(old text, new text)]
    "99fh_charts_v2_pineridge.py": [
        # 00b: the park in green, its name clear of the park; a white backing under the state name
        ("plot(ax=ax, color=T, alpha=0.30, lw=0)", "plot(ax=ax, color=d4.SERIES[4], alpha=0.30, lw=0)"),
        ("(bc.x - 20000, bc.y + 6000)", "(bc.x - 29000, bc.y + 7000)"),
        ("color=TT, fontweight=\"semibold\")\nax.annotate(\"Pine Ridge\\nReservation\"",
         "color=d4.SERIES_TEXT[4], fontweight=\"semibold\")\nax.annotate(\"Pine Ridge\\nReservation\""),
        ("(fx0 + 20000, fy1 - 15000), fontsize", "(fx0 + 20000, fy1 - 15000), bbox=dict(fc=d4.BG, ec=\"none\", pad=2), fontsize"),
        # 01c: the two names under the middle map on their own rows
        ("panel_fig(3, 1600, 720)", "panel_fig(3, 1600, 800)"),
        ("xytext=(0.0, -0.05)", "xytext=(0.0, -0.21)"), ("xytext=(1.0, -0.20)", "xytext=(1.0, -0.05)"),
        ("ha=\"left\", va=\"top\", fontsize=d4.NOTE_PT - 1, color=OT, fontweight=\"semibold\", arrowprops=dict(",
         "ha=\"left\", va=\"top\", fontsize=d4.NOTE_PT - 1, color=OT, fontweight=\"semibold\", arrowprops=dict(relpos=(0.18, 1), "),
    ],
    "99eh_charts_v2_owsley.py": [
        # 00b: light blue river over the roads
        ("river_poly.plot(ax=ax, color=C2, lw=0); river.plot(ax=ax, color=C2, lw=2.2)\nrd.plot(ax=ax, color=d4.TEXT_MUTED, lw=1.6);",
         "rd.plot(ax=ax, color=d4.TEXT_MUTED, lw=1.6); river.plot(" + RIVER.format("") + "; river_poly.plot(ax=ax, color=d4.SERIES[3], edgecolor=d4.SERIES[3], lw=2.4);"),
        ("(bx0 + 0.27 * (bx1 - bx0), by0 + 0.66 * (by1 - by0))", "(bx0 + 0.815 * (bx1 - bx0), by0 + 0.37 * (by1 - by0))"),
        ("South Fork of the\\nKentucky River", "South Fork of\\nthe Kentucky\\nRiver"),
        ("(c.x + 300, c.y + 1700), ha=\"center\", va=\"bottom\", color=d4.TEXT, fontsize=d4.LABEL_PT",
         "(c.x + 4100, c.y + 2300), ha=\"center\", va=\"bottom\", color=d4.TEXT, fontsize=d4.NOTE_PT"),
        ("xytext=(7, 4), textcoords=\"offset points\",",
         "xytext={\"KY 11\": (-11, -9), \"KY 30\": (-10, 6), \"KY 28\": (16, -17)}[lab], ha=\"right\" if lab != \"KY 28\" else \"left\", textcoords=\"offset points\","),
        ("xytext=(-30, -40), textcoords=\"offset points\", ha=\"right\", color=T2",
         "xytext=(-42, -40), textcoords=\"offset points\", ha=\"right\", fontweight=\"semibold\", color=d4.SERIES_TEXT[3]"),
        # 01b, 04, 05, 06: values off the lines
        ("xytext=(0, 11)", "xytext={pk: (0, 11), 1900: (24, -22)}.get(x, (0, -26))"),
        ("((16, 4) if yy == 1999 else (0, 9))", "{1999: (16, 4), 2005: (22, 16)}.get(yy, (0, 9))"),
        ("(yy, allf[yy]), xytext=(0, 9)", "(yy, allf[yy]), xytext=(0, -21 if yy == 2022 else 9)"),
        ("((14, -20) if yy == 2007 else (-20, -8))", "{2007: (-16, -9), 2012: (0, 9)}.get(yy, (-20, -8))"),
        ("xytext=(0, 9 if nm != \"U.S.\" else -20)",
         "xytext=(-20 if yy in (2004, 2014) else -8 if yy == 2025 else 0, (11 if yy == 2025 else 9) if nm != \"U.S.\" else -20)"),
        ("(False, 1990): (0, -20), (True, 2014): (16, -20)", "(False, 1990): (20, -18), (True, 2014): (32, -20)"),
        ("ha=\"center\", fontsize=d4.NOTE_PT)\n    ax.annotate(nm, (2022",
         "ha=\"center\", fontsize=d4.NOTE_PT, bbox=dict(fc=d4.BG, ec=\"none\", pad=1) if yy == 2022 and not earn else None)\n    ax.annotate(nm, (2022"),
        ("(True, 2022): (14, -36)", "(True, 2022): (24, -36)"),
        # 07: colored words, not swatches
        ("ax.legend(loc=\"upper center\", ncol=3, frameon=False, fontsize=d4.NOTE_PT)",
         "[ax.text(px, 94, a, ha=\"center\", va=\"center\", fontsize=d4.LABEL_PT, fontweight=\"semibold\", color=tc)"
         " for px, a, tc in ((0.45, \"Owsley County\", T0), (1.5, \"Kentucky\", T1), (2.5, \"United States\", d4.TEXT_MUTED))]"),
    ],
    "99ij_charts_v2_martinsville.py": [
        # 00b: light blue river, gray roads (the alt text already says gray), names off the county line
        ("river.clip(frame).plot(ax=ax, color=T, lw=2.2)\n", ""),
        ("rd.clip(frame).plot(ax=ax, color=d4.TEXT, lw=1.4)",
         "rd.clip(frame).plot(ax=ax, color=d4.TEXT_MUTED, lw=1.8); river.clip(frame).plot(" + RIVER.format(".clip(frame)")),
        ("(16000, 2500), \"Collinsville\": (7000, 9000), \"Fieldale\": (-9000, -6000)",
         "(12000, 2500), \"Collinsville\": (8500, 6300), \"Fieldale\": (-6200, -6000)"),
        ("color=TT, fontsize=d4.NOTE_PT, fontweight=\"semibold\")\nfor lab, frac",
         "color=d4.SERIES_TEXT[3], fontsize=d4.NOTE_PT, fontweight=\"semibold\")\nfor lab, frac"),
        ("xytext=(6, 6), textcoords=\"offset points\", color=d4.TEXT",
         "xytext=(-8, -4) if lab.endswith(\"220\") else (6, 6), ha=\"right\" if lab.endswith(\"220\") else \"left\", textcoords=\"offset points\", color=d4.TEXT_MUTED"),
        ("(\"A blue line shows the Smith River\", \"A green line shows the Smith River\")",
         "(\"A green line shows the Smith River\", \"A light blue line shows the Smith River\")"),
        ("Solid lines are U.S. 220 and U.S. 58.", "Gray lines are U.S. 220 and U.S. 58."),
        # 01b, 05, 06, 07, 08: values off the lines
        ("(yy, P.total[yy]), xytext=(0, 12)", "(yy, P.total[yy]), xytext={1900: (10, 12), 1950: (-28, 6), pk: (-10, 12), 2020: (-4, -26)}.get(yy, (0, 12))"),
        ("(2009, C.rate[2009]), xytext=(0, 10), textcoords=\"offset points\", ha=\"center\"",
         "(2009, C.rate[2009]), xytext=(-6, 3), textcoords=\"offset points\", ha=\"right\""),
        ("xytext=(0, 10 if col == \"labor_force\" else -20), textcoords=\"offset points\",\n                    ha=\"left\" if yy == 1990 else \"center\"",
         "xytext=(0 if yy == 1990 else -6, 10 if col == \"labor_force\" else -30 if yy == 1990 else -22), textcoords=\"offset points\",\n                    ha=\"left\" if yy == 1990 else \"right\""),
        ("(1990, U[col][1990]), xytext=(4, 10)", "(1990, U[col][1990]), xytext=(4, -24 if col == \"Textile mills\" else 10)"),
        ("(pk, J.manufacturing[pk]), xytext=(6, 10)", "(pk, J.manufacturing[pk]), xytext=(6, 15)"),
        ("(h.index[0], h[col].iloc[0]), xytext=(4, 10)", "(h.index[0], h[col].iloc[0]), xytext=(4, 10 if slot == 0 else 17)"),
    ],
    "99ik_age_martinsville.py": [("A.to_csv(ROOT / \"analysis/spotlight/age_martinsville.csv\")\n", "")],
}


def run(slug, name):
    src = (HERE / name).read_text()
    old = f'ROOT / "posts/{slug}/images"'
    assert src.count(old) == 1, (name, "output folder line not found once")
    src = src.replace(old, f'ROOT / "posts/{slug}/images/v2"')
    src = src.replace('/POST.md").read_text()', '/POST.md").read_text().replace("(images/v2/", "(images/")')
    if name.startswith("99io"):  # the saved BLS prices, not a new download
        i, j = src.index("ENV = read_env_file"), src.index("W = P.pivot(")
        src = src[:i] + 'SER = {"CUUR0000SAA": "Clothing", "CUUR0000SA0": "All items"}\n' \
            'P = pd.read_csv(ROOT / "analysis/spotlight/apparel_prices.csv")\n' + src[j:]
        assert "requests.post" not in src
    for a, b in EDITS.get(name, []):
        assert src.count(a) == 1, (name, src.count(a), a)
        src = src.replace(a, b)
    (ROOT / "posts" / slug / "images" / "v2").mkdir(parents=True, exist_ok=True)
    exec(compile(src, str(HERE / name), "exec"), {"__name__": "__main__", "__file__": str(HERE / name)})


for slug in sys.argv[1:] or SETS:
    for script in SETS[slug]:
        run(slug, script)
    for stem in SAME[slug]:
        for ext in ("png", "csv", "meta.json"):
            (ROOT / "posts" / slug / "images" / "v2" / f"{stem}.{ext}").unlink()
