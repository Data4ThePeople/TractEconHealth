import sys, os, json, urllib.request, urllib.parse
OUT = sys.argv[1]
def dl(u, name):
    p = os.path.join(OUT, name)
    if os.path.exists(p): return
    rq = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (research client)"})
    open(p, "wb").write(urllib.request.urlopen(rq, timeout=600).read()); print("got", name, flush=True)
for u in ["https://data.nber.org/census/population/cencounts/cencounts.csv","https://www.nber.org/sites/default/files/2022-09/cencounts.csv"]:
    try: dl(u, "cencounts.csv"); break
    except Exception as e: print("nber fail", u, e)
dl("https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Datasets/NVSS/USALEEP/CSV/US_A.CSV", "US_A.CSV")
dl("https://apps.bea.gov/regional/zip/CAEMP25S.zip", "CAEMP25S.zip")
dl("https://apps.bea.gov/regional/zip/CAEMP25N.zip", "CAEMP25N.zip")
q = {"where": "STATE='30' AND COUNTY='093'", "outFields": "*", "f": "json"}
dl("https://services.arcgis.com/VTyQ9soqVukalItT/arcgis/rest/services/Housing_Choice_Vouchers_by_Tract/FeatureServer/0/query?" + urllib.parse.urlencode(q), "hud_hcv_30093.json")
# PLACES 2025 tract, selected measures
ms = ["CSMOKING","COPD","GHLTH","DIABETES","BPHIGH","MHLTH"]
off = 0; rows = []
while True:
    q = {"$select": "locationname,stateabbr,measureid,data_value,totalpop18plus,totalpopulation,year,data_value_type",
         "$where": "measureid in(%s) AND datavaluetypeid='CrdPrv'" % ",".join("'%s'" % m for m in ms),
         "$limit": 200000, "$offset": off, "$order": ":id"}
    u = "https://data.cdc.gov/resource/cwsq-ngmh.json?" + urllib.parse.urlencode(q)
    d = json.load(urllib.request.urlopen(u, timeout=600))
    rows += d; print("places", off, len(d), flush=True)
    if len(d) < 200000: break
    off += 200000
json.dump(rows, open(os.path.join(OUT, "places2025_tract.json"), "w"))
print("ok")
