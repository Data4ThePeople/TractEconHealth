import sys, json, subprocess, urllib.parse
from pathlib import Path
sys.path.insert(0, str(Path.home()/".claude/d4tp-process"))
from d4tp_env import read_env_file
key = read_env_file(Path.home()/".claude/d4tp-process/.env").get("CENSUS_API_KEY","")
tot={}
for co,tr in (("102","*"),("071","941200"),("007","941200")):
    u="https://api.census.gov/data/2020/dec/pl?"+urllib.parse.urlencode({"get":"P1_001N","for":f"tract:{tr}","in":f"state:46 county:{co}","key":key},safe=":,*")
    d=json.loads(subprocess.run(["curl","-sS",u],capture_output=True,text=True).stdout)
    for r in d[1:]: tot[(r[2],r[3])]=int(r[0])
print(tot); s=sum(tot.values()); print("total",s, "jackson+bennett share", (tot[("071","941200")]+tot[("007","941200")])/s)
