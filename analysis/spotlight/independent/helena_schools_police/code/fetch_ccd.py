import json, os, sys, time, urllib.request
out = sys.argv[1]
os.makedirs(out, exist_ok=True)
for y in range(1986, 2024):
    fn = f"{out}/ar_{y}.json"
    if os.path.exists(fn): continue
    url = f"https://educationdata.urban.org/api/v1/schools/ccd/directory/{y}/?fips=5"
    rows = []
    while url:
        for t in range(5):
            try:
                d = json.load(urllib.request.urlopen(url, timeout=120)); break
            except Exception as e:
                print(y, e); time.sleep(5)
        rows += d["results"]; url = d.get("next")
    json.dump(rows, open(fn, "w"))
    print(y, len(rows), flush=True)
