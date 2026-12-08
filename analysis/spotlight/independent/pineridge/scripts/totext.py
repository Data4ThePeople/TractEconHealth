import sys, re, html
from pathlib import Path
from html.parser import HTMLParser
import pypdf
src=Path(sys.argv[1]); out=src/"txt"; out.mkdir(exist_ok=True)
class P(HTMLParser):
    def __init__(s): super().__init__(); s.parts=[]; s.skip=0
    def handle_starttag(s,t,a):
        if t in("script","style"): s.skip+=1
        if t in("p","br","div","li","h1","h2","h3","h4","tr","section"): s.parts.append("\n")
    def handle_endtag(s,t):
        if t in("script","style"): s.skip=max(0,s.skip-1)
    def handle_data(s,d):
        if not s.skip: s.parts.append(d)
for f in src.iterdir():
    if f.is_dir(): continue
    if f.suffix==".pdf":
        r=pypdf.PdfReader(str(f)); t="\n".join(f"=====PDFPAGE {i+1}\n"+(p.extract_text() or "") for i,p in enumerate(r.pages))
    else:
        p=P(); p.feed(f.read_text(encoding="utf-8",errors="replace")); t="".join(p.parts)
    t=re.sub(r"[ \t\xa0]+"," ",t); t=re.sub(r"\n\s*\n+","\n",t)
    (out/(f.stem+".txt")).write_text(t)
    print(f.name, len(t))
