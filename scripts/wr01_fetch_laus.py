"""Work-rule exception check, step 1: fetch BLS LAUS county data and the U.S. unemployment rate.

Sources
  BLS LAUS flat files, https://download.bls.gov/pub/time.series/la/
    la.data.64.County  every county series, all months (about 340 MB; streamed and filtered here)
    la.area            area codes and names
  BLS API v2, series LNU04000000 (U.S. unemployment rate, 16+, not seasonally adjusted, CPS)

Saved (data/raw/workrule/)
  laus_county_2024_2026.tsv   county rows for measures 03 (rate), 04 (unemployed), 06 (labor force), years 2024-2026
  la.area.txt                 BLS area file
  lnu04000000_2024_2026.json  raw API response for the U.S. rate
"""
import json, sys
from pathlib import Path
import requests

sys.path.insert(0, str(Path.home() / ".claude/d4tp-process"))
from d4tp_env import read_env_file  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw/workrule"
RAW.mkdir(parents=True, exist_ok=True)
ENV = read_env_file(Path.home() / ".claude/d4tp-process/.env")
UA = {"User-Agent": "D4TP research " + ENV.get("D4TP_CONTACT_EMAIL", "")}
BASE = "https://download.bls.gov/pub/time.series/la/"

r = requests.get(BASE + "la.area", headers=UA, timeout=120)
r.raise_for_status()
(RAW / "la.area.txt").write_bytes(r.content)

out = RAW / "laus_county_2024_2026.tsv"
n = 0
with requests.get(BASE + "la.data.64.County", headers=UA, timeout=600, stream=True) as r, open(out, "w") as f:
    r.raise_for_status()
    r.encoding = "utf-8"
    first = True
    for line in r.iter_lines(decode_unicode=True):
        if first:
            f.write(line.strip() + "\n"); first = False; continue
        parts = line.split("\t")
        if len(parts) < 4: continue
        sid, year = parts[0].strip(), parts[1].strip()
        # series id LAUCN + 15-digit area + 3-digit measure (e.g. LAUCN211890000000003)
        if year in ("2024", "2025", "2026") and sid[-2:] in ("03", "04", "06"):
            f.write("\t".join(p.strip() for p in parts) + "\n"); n += 1
print("county rows kept:", n)

key = ENV["BLS_API_KEY"]
resp = requests.post("https://api.bls.gov/publicAPI/v2/timeseries/data/", timeout=120,
                     json={"seriesid": ["LNU04000000"], "startyear": "2024", "endyear": "2026",
                           "registrationkey": key}).json()
assert resp["status"] == "REQUEST_SUCCEEDED", resp.get("message")
(RAW / "lnu04000000_2024_2026.json").write_text(json.dumps(resp, indent=1))
print("U.S. months:", len(resp["Results"]["series"][0]["data"]))
