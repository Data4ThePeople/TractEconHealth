"""Interactive map for the Medicaid work-rule post: dist/workrule/index.html.

U.S. county map. In the 40 states and D.C. that expanded Medicaid, counties that qualify for the
high-unemployment exception today are blue; counties that would be added if a county could also
qualify on its share of adults without a job are orange. Click a state (or pick it from the menu)
to zoom in. Tooltips give each county's two measures, cut-offs and people.

Inputs: analysis/workrule/county_table.csv, headline.json (wr04_build.py); cb_2020_us_county_500k
and cb_2020_us_state_500k (Connecticut drawn with its 2020 counties; no Connecticut planning region
meets either test). All totals are computed in the browser from the county rows.
"""
import json
from pathlib import Path

import geopandas as gpd
import numpy as np
import pandas as pd
from shapely.affinity import scale, translate

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "dist" / "workrule"
OUT.mkdir(parents=True, exist_ok=True)
C = pd.read_csv(ROOT / "analysis/workrule/county_table.csv", dtype={"fips": str})
H = json.loads((ROOT / "analysis/workrule/headline.json").read_text())
HW = H["headline_window"]  # "latest": Nov. 2025 to Oct. 2026 (Eric, Dec. 14, 2026)
CUTS = {"unemp": H["cuts"][HW]["unemp_cut"], "nojob": H["cuts"][HW]["cni_nojob_cut"], "us_unemp": H["national_unemp"][HW]}
CSS = (Path.home() / ".claude/d4tp-process/d4tp_chart.css").read_text()
POST = "https://www.data4thepeople.com/p/medicaid-work-rule-counties"

# ---------- geometry: Albers (EPSG:5070) with Alaska and Hawaii insets ----------
g = gpd.read_file(f"zip://{ROOT / 'data/raw/tiger/cb_2020_us_county_500k.zip'}")
g = g[~g.STATEFP.isin(["60", "66", "69", "72", "78"])].copy()
st = gpd.read_file(f"zip://{ROOT / 'data/raw/tiger/cb_2020_us_state_500k.zip'}")
st = st[~st.STATEFP.isin(["60", "66", "69", "72", "78"])].copy()


def place(sub, crs, sx, anchor_x, anchor_y, ref=None):
    sub = sub.to_crs(crs).set_crs(5070, allow_override=True)
    sub["geometry"] = sub.geometry.apply(lambda q: scale(q, sx, sx, origin=(0, 0)))
    b = (ref if ref is not None else sub).total_bounds if ref is None else ref
    sub["geometry"] = sub.geometry.apply(lambda q: translate(q, anchor_x - b[0], anchor_y - b[1]))
    return sub


def layout(df):
    lower = df[~df.STATEFP.isin(["02", "15"])].to_crs(5070)
    return lower


lower_c = g[~g.STATEFP.isin(["02", "15"])].to_crs(5070)
minx, miny, maxx, maxy = lower_c.total_bounds


def inset(df, fp, crs, sx, ax_, ay_):
    sub = df[df.STATEFP == fp].to_crs(crs).set_crs(5070, allow_override=True)
    sub["geometry"] = sub.geometry.apply(lambda q: scale(q, sx, sx, origin=(0, 0)))
    return sub


# Alaska and Hawaii: same transform for counties and state outline (anchor on the state outline).
parts_c, parts_s = [lower_c], [st[~st.STATEFP.isin(["02", "15"])].to_crs(5070)]
for fp, crs, sx, ax_, ay_ in (("02", 3338, 0.35, minx, miny - 0.15e6), ("15", "ESRI:102007", 1.0, minx + 0.95e6, miny - 0.05e6)):
    s_ = inset(st, fp, crs, sx, ax_, ay_)
    c_ = inset(g, fp, crs, sx, ax_, ay_)
    b = s_.total_bounds
    dx, dy = ax_ - b[0], ay_ - b[1]
    s_["geometry"] = s_.geometry.apply(lambda q: translate(q, dx, dy))
    c_["geometry"] = c_.geometry.apply(lambda q: translate(q, dx, dy))
    parts_c.append(c_)
    parts_s.append(s_)
gc = pd.concat(parts_c)
gs = pd.concat(parts_s)

TOL = 600  # meters, Douglas-Peucker
gc["geometry"] = gc.geometry.simplify(TOL, preserve_topology=True)
gs["geometry"] = gs.geometry.simplify(TOL, preserve_topology=True)
X0, Y0, X1, Y1 = gs.total_bounds
W = 10000
S = W / (X1 - X0)
H_ = int(round((Y1 - Y0) * S))


def path(geom):
    polys = [geom] if geom.geom_type == "Polygon" else list(geom.geoms)
    out = []
    for p in polys:
        for ring in [p.exterior] + list(p.interiors):
            xy = np.array(ring.coords)
            px = np.round((xy[:, 0] - X0) * S).astype(int)
            py = np.round((Y1 - xy[:, 1]) * S).astype(int)
            pts = [(px[0], py[0])]
            for a, b in zip(px[1:], py[1:]):
                if (a, b) != pts[-1]:
                    pts.append((a, b))
            if len(pts) < 3:
                continue
            seg = [f"M{pts[0][0]} {pts[0][1]}"]
            rel = []
            for (a0, b0), (a1, b1) in zip(pts, pts[1:]):
                rel.append(f"{a1 - a0} {b1 - b0}")
            seg.append("l" + " ".join(rel) + "z")
            out.append("".join(seg))
    return "".join(out)


def bbox(geom):
    a, b, c, d = geom.bounds
    return [int((a - X0) * S), int((Y1 - d) * S), int((c - X0) * S), int((Y1 - b) * S)]


# ---------- county rows ----------
cat = np.where(~C.expansion, "x", np.where(C.q_unemp_latest, "t", np.where(C.q_nojob_cni, "a", "n")))
C["cat"] = cat
rows = {}
for r in C.itertuples():
    rows[r.fips] = dict(n=r.NAME.split(",")[0], s=r.st, c=r.cat, u=round(r.unemp_latest, 1),
                        j=round(r.cni_nojob_share, 1), m=round(r.cni_nojob_moe, 1),
                        p=int(round(r.pop2064)), d=int(round(r.medicaid1964)))
counties = []
for r in gc.itertuples():
    counties.append(dict(f=r.GEOID, sf=r.STATEFP, d=path(r.geometry)))
STNAME = dict(zip(st.STATEFP, st.NAME))
STABBR = dict(zip(st.STATEFP, st.STUSPS))
states = [dict(sf=r.STATEFP, a=STABBR[r.STATEFP], n=STNAME[r.STATEFP], d=path(r.geometry), b=bbox(r.geometry))
          for r in gs.itertuples()]
exp_abbr = sorted(C[C.expansion].st.unique().tolist())
missing = [c["f"] for c in counties if c["f"] not in rows and c["sf"] != "09"]
assert missing == ["15005"], missing  # Kalawao, HI: no BLS rate

data = dict(W=W, H=H_, cuts=CUTS, rows=rows, counties=counties, states=states, exp=exp_abbr,
            n_exp_counties=int(C.expansion.sum()))
blob = json.dumps(data, separators=(",", ":"))

HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Medicaid work rule: counties exempt today, and those a no-job test would add | Data 4 The People</title>
<meta name="description" content="Interactive U.S. county map of the Medicaid work rule's high-unemployment exception: counties that qualify today, and counties that would qualify if a county's share of adults without a job also counted.">
<style>
__CSS__
html,body{margin:0;background:#fff}
.d4-viz{max-width:1100px;margin:0 auto;padding:12px 12px 8px;box-sizing:border-box}
.legend{display:grid;grid-template-columns:auto auto;justify-content:center;gap:2px 48px;font-size:15px;margin-top:2px}
.legend .t{color:var(--d4-s1-text);font-weight:600}
.legend .a{color:var(--d4-s2-text);font-weight:600}
.legend .m{color:var(--d4-text-muted)}
#back{position:absolute;left:8px;top:8px;font:inherit;font-size:14px;padding:5px 10px;border:1px solid var(--d4-grid);border-radius:4px;background:#fff;color:var(--d4-text);cursor:pointer}
#back[hidden]{display:none}
.summary{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px 16px;margin:10px 0 0;font-size:15px}
.summary[hidden]{display:none}
.summary .k{font-size:13px;color:var(--d4-text-muted)}
.summary .v{font-size:20px;font-weight:600}
.summary .v.t{color:var(--d4-s1-text)}
.summary .v.a{color:var(--d4-s2-text)}
.summary .sub{font-size:13px;color:var(--d4-text-muted)}
.pk select{font:inherit;font-size:16px;min-height:44px;padding:4px 8px;margin-left:4px;border:1px solid var(--d4-grid);border-radius:4px;background:#fff;color:var(--d4-text)}
.mapwrap{position:relative}
svg{display:block;width:100%;height:auto;touch-action:manipulation}
path.c{stroke:#fff;stroke-width:0.4;vector-effect:non-scaling-stroke;cursor:pointer}
path.c.x{fill:#f5f6f7}
path.c.n{fill:#d5dade}
path.c.t{fill:var(--d4-s1)}
path.c.a{fill:var(--d4-s2)}
path.c.dim{opacity:.35}
path.c:hover,path.c.on{stroke:#15181c;stroke-width:1.5}
path.s{fill:none;stroke:#8a939d;stroke-width:0.8;vector-effect:non-scaling-stroke;pointer-events:none}
path.s.sel{stroke:#15181c;stroke-width:1.6}
.d4-tooltip{position:absolute;pointer-events:none;max-width:290px;z-index:2;line-height:1.4}
.d4-tooltip b{font-weight:600}
.d4-tooltip .st{font-weight:600;margin:2px 0 4px}
.d4-tooltip .st.t{color:var(--d4-s1-text)}
.d4-tooltip .st.a{color:var(--d4-s2-text)}
.d4-tooltip .st.n,.d4-tooltip .st.x{color:var(--d4-text-muted)}
.d4-tooltip .flag{color:var(--d4-text-muted);font-size:13px;margin-top:4px}
.hint{font-size:13px;color:var(--d4-text-muted);margin-top:4px}
details{margin-top:10px;font-size:14px;color:var(--d4-text-muted)}
details summary{cursor:pointer;color:var(--d4-text)}
details p{margin:6px 0}
.foot{display:flex;justify-content:space-between;flex-wrap:wrap;gap:6px;margin-top:8px;font-size:13px;color:var(--d4-text-muted)}
@container (max-width: 640px){
  .summary{grid-template-columns:1fr 1fr}
  .summary .v{font-size:18px}
  .legend{grid-template-columns:auto;gap:0}
}
</style>
</head>
<body>
<div class="d4-viz" id="viz">
  <div class="mapwrap" id="wrap">
    <svg id="map" role="img" aria-label="Map of U.S. counties showing which qualify for the Medicaid work rule's high-unemployment exception today, and which would be added by a test on the share of adults without a job."></svg>
    <div class="d4-tooltip" id="tip" hidden></div>
    <button id="back" type="button" hidden>&larr; Back to the U.S.</button>
  </div>
  <div class="legend" aria-hidden="true">
    <span class="t">Meets the unemployment test</span><span class="a">Added by the no-job test</span>
    <span class="m">Gray: neither test</span><span class="m">White: no Medicaid expansion</span>
  </div>
  <div class="summary" id="sum" aria-live="polite" hidden></div>
  <div class="hint">Hover or tap a county for its numbers. Click an expansion state to zoom in.</div>
  <details>
    <summary>Show notes and disclaimers</summary>
    <p><b>Unemployment test.</b> Starting Jan. 1, 2027, adults 19 to 64 covered through the Medicaid expansion must show 80 hours a month of work or other approved activity. A state may exempt people in a county whose unemployment rate is at or above the lesser of 8% or 1.5 times the national rate. We averaged each county's monthly rate (Bureau of Labor Statistics, not seasonally adjusted) over the latest 12 months, November 2025 to October 2026; October 2026 is preliminary. The national rate was __US__%, so the cut-off is __UC__%. CMS has not set a time window, so states may use others. KFF used February 2025 to January 2026.</p>
    <p><b>No-job test.</b> Share of civilian adults 18 to 64 not living in an institution who do not have a job (Census Bureau, American Community Survey 2020-2024, table C18120). People in prisons, jails and nursing homes are left out. A county passes at 150% of the national share, the same ratio the law uses for unemployment: __NC__%. The two measures cover different years.</p>
    <p><b>People.</b> People ages 20 to 64 (table B23001). People ages 19 to 64 with Medicaid or other means-tested coverage (table C27007); this is not a count of people subject to the rule, and it covers 2020 to 2024. Small counties have wide margins of error; tooltips flag counties whose 90% margin crosses the no-job cut-off.</p>
    <p><b>Places.</b> The 40 states and D.C. that expanded Medicaid. States choose whether to use the exception, county by county. Connecticut is drawn with its 2020 counties; none of its planning regions meets either test. Kalawao County, Hawaii, has no unemployment rate.</p>
  </details>
  <div class="foot"><span>Built by Data 4 The People</span><label class="pk">Go to a state <select id="pick"><option value="">United States</option></select></label><a href="__POST__#how-we-built-this" target="_top">How we built this</a></div>
</div>
<script>
const D = __DATA__;
const NS = "http://www.w3.org/2000/svg";
const svg = document.getElementById("map"), tip = document.getElementById("tip"), wrap = document.getElementById("wrap");
const pick = document.getElementById("pick"), back = document.getElementById("back"), sum = document.getElementById("sum");
const fmt = n => n.toLocaleString("en-US");
const CUTU = D.cuts.unemp, CUTJ = D.cuts.nojob;
const LAB = {t:"Meets the unemployment test", a:"Added by the no-job test", n:"Meets neither test", x:"State did not expand Medicaid"};
svg.setAttribute("viewBox", `0 0 ${D.W} ${D.H}`);
const gC = document.createElementNS(NS,"g"), gS = document.createElementNS(NS,"g");
svg.append(gC, gS);
const byState = {}, stPath = {}, stInfo = {};
for (const s of D.states) { stInfo[s.a] = s; }
const fipsToAbbr = {}; for (const s of D.states) fipsToAbbr[s.sf] = s.a;
for (const c of D.counties) {
  const r = D.rows[c.f];
  const p = document.createElementNS(NS,"path");
  const ab = fipsToAbbr[c.sf];
  let cls = r ? r.c : (c.sf === "09" ? "n" : (D.exp.includes(ab) ? "n" : "x"));
  p.setAttribute("d", c.d); p.setAttribute("class", "c " + cls);
  p.dataset.f = c.f; p.dataset.s = ab;
  gC.append(p);
  (byState[ab] = byState[ab] || []).push(p);
}
for (const s of D.states) {
  const p = document.createElementNS(NS,"path");
  p.setAttribute("d", s.d); p.setAttribute("class","s"); gS.append(p); stPath[s.a] = p;
}
for (const s of [...D.states].sort((a,b)=>a.n.localeCompare(b.n))) {
  const o = document.createElement("option"); o.value = s.a;
  if (!D.exp.includes(s.a)) continue;
  o.textContent = s.n; pick.append(o);
}
function totals(abbr) {
  const t = {t:[0,0,0], a:[0,0,0]};
  for (const f in D.rows) {
    const r = D.rows[f];
    if (r.c !== "t" && r.c !== "a") continue;
    if (abbr && r.s !== abbr) continue;
    t[r.c][0]++; t[r.c][1] += r.p; t[r.c][2] += r.d;
  }
  return t;
}
function cell(k, v, cls, sub) { return `<div><div class="k">${k}</div><div class="v ${cls||""}">${v}</div>${sub?`<div class="sub">${sub}</div>`:""}</div>`; }
function showSummary(abbr) {
  sum.hidden = !abbr;
  if (!abbr) return;
  const name = stInfo[abbr].n;
  const t = totals(abbr);
  const n = t.t[0] + t.a[0];
  sum.innerHTML =
    cell(`${name}: meet the unemployment test`, `${fmt(t.t[0])} counties`, "t", `${fmt(t.t[2])} people 19 to 64 with Medicaid or similar`) +
    cell("Added by the no-job test", `${fmt(t.a[0])} counties`, "a", `${fmt(t.a[2])} people 19 to 64 with Medicaid or similar`) +
    cell("Either test", `${fmt(n)} counties`, "", `${fmt(t.t[2] + t.a[2])} people 19 to 64 with Medicaid or similar`);
}
let vb = [0,0,D.W,D.H], anim = null, cur = "";
function setVB(b){ vb = b; svg.setAttribute("viewBox", b.map(v=>v.toFixed(1)).join(" ")); }
function zoomTo(target, instant) {
  cancelAnimationFrame(anim);
  if (instant) { setVB(target); return; }
  const from = vb.slice(), t0 = performance.now(), dur = matchMedia("(prefers-reduced-motion: reduce)").matches ? 1 : 600;
  const step = now => {
    const k = Math.min(1, (now - t0) / dur), e = k < .5 ? 2*k*k : 1 - Math.pow(-2*k+2,2)/2;
    setVB(from.map((v,i)=>v + (target[i]-v)*e));
    if (k < 1) anim = requestAnimationFrame(step);
  };
  anim = requestAnimationFrame(step);
}
function fitBox(b) {
  const pad = 0.08, w = b[2]-b[0], h = b[3]-b[1];
  let x = b[0]-w*pad, y = b[1]-h*pad, ww = w*(1+2*pad), hh = h*(1+2*pad);
  const ar = D.W / D.H;
  if (ww/hh > ar) { const nh = ww/ar; y -= (nh-hh)/2; hh = nh; } else { const nw = hh*ar; x -= (nw-ww)/2; ww = nw; }
  return [x,y,ww,hh];
}
function select(abbr, instant) {
  cur = abbr || "";
  pick.value = cur; back.hidden = !cur;
  for (const a in stPath) stPath[a].classList.toggle("sel", a === cur);
  for (const p of gC.children) p.classList.toggle("dim", !!cur && p.dataset.s !== cur);
  if (cur) { gS.append(stPath[cur]); zoomTo(fitBox(stInfo[cur].b), instant); } else zoomTo([0,0,D.W,D.H], instant);
  showSummary(cur);
  hideTip();
}
function tipHTML(p) {
  const r = D.rows[p.dataset.f], ab = p.dataset.s;
  if (!r) {
    if (ab === "CT") return `<b>Connecticut</b><div class="st n">No planning region meets either test</div>`;
    return `<b>Kalawao County, Hawaii</b><div class="st n">No unemployment rate published</div>`;
  }
  const st = stInfo[r.s] ? stInfo[r.s].n : r.s;
  let h = `<b>${r.n}, ${st}</b><div class="st ${r.c}">${LAB[r.c]}</div>`;
  h += `Unemployment rate: <b>${r.u.toFixed(1)}%</b> <span class="m">(test: ${CUTU.toFixed(1)}%)</span><br>`;
  h += `Adults 18 to 64 without a job: <b>${r.j.toFixed(1)}%</b> &plusmn; ${r.m.toFixed(1)} <span class="m">(test: ${CUTJ.toFixed(1)}%)</span><br>`;
  h += `People ages 20 to 64: ${fmt(r.p)}<br>With Medicaid or similar, 19 to 64: ${fmt(r.d)}`;
  if (r.j - r.m < CUTJ && r.j + r.m >= CUTJ) h += `<div class="flag">The margin of error crosses the no-job test, so this county's result is uncertain.</div>`;
  return h;
}
let pinned = null;
function placeTip(ev) {
  const wr = wrap.getBoundingClientRect();
  let x = ev.clientX - wr.left + 14, y = ev.clientY - wr.top + 14;
  const tw = tip.offsetWidth, th = tip.offsetHeight;
  if (x + tw > wr.width) x = Math.max(0, ev.clientX - wr.left - tw - 14);
  if (y + th > wr.height) y = Math.max(0, ev.clientY - wr.top - th - 14);
  tip.style.left = x + "px"; tip.style.top = y + "px";
}
function setTip(on) { tip.hidden = !on; tip.classList.toggle("on", on); }  // shared CSS shows a tooltip only with class "on"
function showTip(p, ev) { tip.innerHTML = tipHTML(p); setTip(true); placeTip(ev); }
function hideTip() { setTip(false); if (pinned) pinned.classList.remove("on"); pinned = null; }
gC.addEventListener("pointermove", ev => {
  if (ev.pointerType !== "mouse" || pinned) return;
  const p = ev.target.closest("path.c"); if (!p) return;
  if (cur && p.dataset.s !== cur) { setTip(false); return; }
  showTip(p, ev);
});
gC.addEventListener("pointerleave", () => { if (!pinned) setTip(false); });
gC.addEventListener("click", ev => {
  const p = ev.target.closest("path.c"); if (!p) return;
  if (p.dataset.s !== cur) {
    if (D.exp.includes(p.dataset.s)) { select(p.dataset.s); return; }
    if (pinned) pinned.classList.remove("on"); pinned = p; p.classList.add("on"); showTip(p, ev); return;
  }
  if (pinned === p) { hideTip(); return; }
  if (pinned) pinned.classList.remove("on");
  pinned = p; p.classList.add("on"); showTip(p, ev);
});
const pick2 = pick; pick2.addEventListener("change", () => select(pick.value));
back.addEventListener("click", () => select(""));
document.addEventListener("keydown", e => { if (e.key === "Escape") { if (pinned) hideTip(); else if (cur) select(""); } });
if (window.self !== window.top) document.documentElement.classList.add("framed");
const q = new URLSearchParams(location.search).get("state");
select(q && D.exp.includes(q.toUpperCase()) ? q.toUpperCase() : "", true);
</script>
</body>
</html>
"""
html = (HTML.replace("__CSS__", CSS).replace("__DATA__", blob).replace("__POST__", POST)
        .replace("__US__", f"{CUTS['us_unemp']:.2f}").replace("__UC__", f"{CUTS['unemp']:.2f}")
        .replace("__NC__", f"{CUTS['nojob']:.1f}"))
(OUT / "index.html").write_text(html)
C[C.expansion][["fips", "NAME", "st", "cat", "unemp_latest", "cni_nojob_share", "cni_nojob_moe", "pop2064",
                "medicaid1964"]].to_csv(OUT / "workrule-counties.csv", index=False)
meta = {"title": "Counties that meet the work rule exception test, and those a no-job test adds",
        "caption": "Counties in the 40 states and D.C. that expanded Medicaid. Click a state to zoom in.",
        "source": "Bureau of Labor Statistics; Census Bureau, American Community Survey 2020-2024",
        "alt": (f"Interactive map of U.S. counties. {int((C.cat == 't').sum())} counties in expansion states meet the high-unemployment "
                f"exception's unemployment test; {int((C.cat == 'a').sum())} more would qualify if a county's share of adults without a job "
                "also counted, most of them in Kentucky, West Virginia, Virginia, Arkansas, Louisiana and South Dakota."),
        "width": "full", "data_through": "October 2026 (unemployment, preliminary); 2020-2024 (jobs)", "cadence": "Averages",
        "method_link": POST + "#how-we-built-this", "still": "posts/medicaid-work-rule-counties/images/01-map-either-test.png"}
(OUT / "workrule.meta.json").write_text(json.dumps(meta, indent=2) + "\n")
print("bytes", len(html.encode()), "counties", len(counties), "states", len(states), "viewBox", W, H_)
