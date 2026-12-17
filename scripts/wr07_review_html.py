"""Build a self-contained review copy of the work-rule post: dist/workrule-review/index.html (served by GitHub Pages).
Images are embedded, so the file can be sent as one attachment. The interactive map loads from its live URL."""
import base64, html, os, re

POST = "posts/medicaid-work-rule-counties"
src = open(f"{POST}/POST.md").read()
fm, body = re.match(r"---\n(.*?)\n---\n(.*)", src, re.S).groups()
meta = dict(re.findall(r'^(\w+): "?(.*?)"?$', fm, re.M))


def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r'<a href="\2" target="_blank" rel="noopener">\1</a>', t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", t)
    return t


out, lines, i = [], body.strip().split("\n"), 0
while i < len(lines):
    ln = lines[i]
    if not ln.strip() or ln.startswith("::: spacer") or ln.strip() == "::: divider":
        i += 1; continue
    if ln.strip() == "::: dropcap":
        i += 1; continue
    if ln.startswith("::: blurb"):  # boxed note
        i += 1; block = []
        while lines[i].strip() != ":::":
            block.append(inline(lines[i])); i += 1
        out.append('<div class="blurb">' + " ".join(block) + "</div>"); i += 1; continue
    if ln.startswith("::: html"):  # raw HTML block, as the importer embeds it
        i += 1; block = []
        while lines[i].strip() != ":::":
            block.append(lines[i]); i += 1
        out.append("\n".join(block)); i += 1; continue
    if ln.startswith("# "):
        out.append(f"<h1>{inline(ln[2:])}</h1>")
        if meta.get("subtitle"): out.append(f'<p class="sub">{inline(meta["subtitle"])}</p>')
    elif ln.startswith("## "):
        out.append(f"<h2>{inline(ln[3:])}</h2>")
    elif ln.startswith("### "):
        out.append(f"<h3>{inline(ln[4:])}</h3>")
    elif ln.startswith("#### "):
        out.append(f'<p class="ctitle">{inline(ln[5:])}</p>')
    elif ln.startswith("<iframe"):
        out.append(ln.replace('width="100%"', 'width="100%" class="viz"'))
    elif ln.startswith("!["):
        alt, path = re.match(r"!\[(.*?)\]\((.*?)\)", ln).groups()
        b64 = base64.b64encode(open(f"{POST}/{path}", "rb").read()).decode()
        fig = [f'<figure><img alt="{html.escape(alt)}" src="data:image/png;base64,{b64}">']
        if i + 1 < len(lines) and lines[i + 1].startswith("*"):
            i += 1; fig.append(f"<figcaption>{inline(lines[i])}")
            if i + 1 < len(lines) and lines[i + 1].strip() and not lines[i + 1].startswith(("#", "!", "<", "|")):
                i += 1; fig.append(f'<br><span class="src">Source: {inline(lines[i])}</span>')
            fig.append("</figcaption>")
        out.append("".join(fig) + "</figure>")
    elif ln.startswith("|"):
        rows = []
        while i < len(lines) and lines[i].startswith("|"):
            rows.append([c.strip() for c in lines[i].strip("|").split("|")]); i += 1
        head, data = rows[0], [r for r in rows[1:] if not set("".join(r)) <= set("-: ")]
        t = ["<table><thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead><tbody>"]
        t += ["<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in data]
        out.append("".join(t) + "</tbody></table>"); continue
    elif ln.startswith("- "):
        items = []
        while i < len(lines) and lines[i].startswith("- "):
            items.append(f"<li>{inline(lines[i][2:])}</li>"); i += 1
        out.append("<ul>" + "".join(items) + "</ul>"); continue
    else:
        out.append(f"<p>{inline(ln)}</p>")
    i += 1

page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(meta.get('title', 'Draft'))} (review draft)</title>
<style>
body{{margin:0;background:#f5f6f7;color:#15181c;font:17px/1.6 Inter,-apple-system,"Segoe UI",Helvetica,Arial,sans-serif}}
main{{max-width:760px;margin:0 auto;background:#fff;padding:32px 40px 60px}}
.banner{{background:#fff4e5;border:1px solid #f0c28a;padding:10px 14px;font-size:14px;color:#555d67;margin-bottom:24px}}
h1{{font-size:34px;line-height:1.2;margin:8px 0 8px}} .sub{{font-size:19px;color:#555d67;margin:0 0 28px}}
h2{{font-size:23px;margin:40px 0 10px}} h3{{font-size:18px;margin:24px 0 6px}} a{{color:#0b5cab}}
.ctitle{{font-weight:700;margin:28px 0 6px}} figure{{margin:0 0 24px}} img{{width:100%;height:auto;display:block}}
figcaption{{font-size:14px;color:#555d67;margin-top:6px}} .src{{font-style:normal}}
table{{border-collapse:collapse;width:100%;font-size:15px;margin:0 0 24px;font-variant-numeric:tabular-nums}}
th,td{{border-bottom:1px solid #dde1e5;padding:8px 6px;text-align:right;vertical-align:top}} th:first-child,td:first-child{{text-align:left}}
th{{font-weight:600;color:#555d67}} iframe.viz{{border:0;width:100%;height:920px;margin-bottom:24px}}
ul{{padding-left:22px}} .blurb{{background:#f5f6f7;padding:14px 18px;margin:0 0 24px;font-size:16px}} li{{margin-bottom:8px}}
@media (max-width:600px){{main{{padding:20px 16px}} h1{{font-size:27px}}}}
</style></head><body><main>
<div class="banner">Review draft from Data 4 The People. Not yet published; please do not share. The interactive map needs an internet connection.</div>
{chr(10).join(out)}
</main></body></html>
"""
os.makedirs("dist/workrule-review", exist_ok=True)
open("dist/workrule-review/index.html", "w").write(page)
print(f"wrote dist/workrule-review/index.html ({len(page) // 1024} KB)")
