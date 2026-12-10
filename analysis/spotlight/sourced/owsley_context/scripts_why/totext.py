import sys, re, html, os
from html.parser import HTMLParser
class P(HTMLParser):
    def __init__(s): super().__init__(); s.out=[]; s.skip=0
    def handle_starttag(s,t,a):
        if t in('script','style','noscript','svg'): s.skip+=1
        if t in('p','br','div','li','h1','h2','h3','h4','tr','section','article'): s.out.append('\n')
    def handle_endtag(s,t):
        if t in('script','style','noscript','svg') and s.skip: s.skip-=1
    def handle_data(s,d):
        if not s.skip: s.out.append(d)
for src in sys.argv[2:]:
    out=os.path.join(sys.argv[1], os.path.splitext(os.path.basename(src))[0]+'.txt')
    if src.endswith('.pdf'):
        import pypdf
        r=pypdf.PdfReader(src); txt='\n'.join(f'--- page {i+1} ---\n'+(pg.extract_text() or '') for i,pg in enumerate(r.pages))
    else:
        p=P(); p.feed(open(src,encoding='utf-8',errors='replace').read()); txt=''.join(p.out)
        txt=re.sub(r'[ \t\r\f\v]+',' ',txt); txt=re.sub(r'\n\s*\n+','\n\n',txt)
    open(out,'w').write(txt); print(out, len(txt))
