import sys, pypdf
for f in sys.argv[1:]:
    r = pypdf.PdfReader(f); open(f[:-4]+'.txt','w').write('\n'.join((p.extract_text() or '') for p in r.pages)); print(f, len(r.pages))
