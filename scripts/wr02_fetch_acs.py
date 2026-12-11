"""Work-rule exception check, step 2: fetch ACS 2020-2024 5-year tables B23001 and C27007 for every county and the U.S.

B23001 (sex by age by employment status, population 16+). For ages 20-64 we use 9 age groups per sex:
  male group totals B23001_010, 017, ..., 066; female 096, 103, ..., 152 (steps of 7).
  Armed forces = total + 2; civilian employed = total + 4. Labels are checked against the API below.
C27007 (Medicaid/means-tested public coverage by sex by age):
  006/016 male/female 19 to 64 total; 007/017 with Medicaid/means-tested public coverage.

Saved (data/raw/workrule/): acs_b23001_c27007_county.json, acs_b23001_c27007_us.json, acs_labels.json
Each file is a dict of {chunk_index: raw API rows}.
"""
import json, sys
from pathlib import Path
import requests

sys.path.insert(0, str(Path.home() / ".claude/d4tp-process"))
from d4tp_env import read_env_file  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw/workrule"
KEY = read_env_file(Path.home() / ".claude/d4tp-process/.env")["CENSUS_API_KEY"]
API = "https://api.census.gov/data/2024/acs/acs5"

AGES = ["20 and 21 years", "22 to 24 years", "25 to 29 years", "30 to 34 years", "35 to 44 years",
        "45 to 54 years", "55 to 59 years", "60 and 61 years", "62 to 64 years"]


def b(n):
    return f"B23001_{n:03d}"


labels = {}
for g in ("B23001", "C27007"):
    v = requests.get(f"{API}/groups/{g}.json", timeout=60).json()["variables"]
    labels.update({k[:-1]: v[k]["label"] for k in v if k.endswith("E") and k.startswith(g)})
(RAW / "acs_labels.json").write_text(json.dumps(labels, indent=1))

cells = []
for sex, start in (("Male", 10), ("Female", 96)):
    for i, age in enumerate(AGES):
        t = start + 7 * i
        assert labels[b(t)] == f"Estimate!!Total:!!{sex}:!!{age}:", (b(t), labels[b(t)])
        assert labels[b(t + 2)].endswith(f"{sex}:!!{age}:!!In labor force:!!In Armed Forces"), labels[b(t + 2)]
        assert labels[b(t + 4)].endswith(f"{sex}:!!{age}:!!In labor force:!!Civilian:!!Employed"), labels[b(t + 4)]
        cells += [b(t), b(t + 2), b(t + 4)]
c27 = ["C27007_006", "C27007_007", "C27007_016", "C27007_017"]
assert labels["C27007_006"].endswith("Male:!!19 to 64 years:")
assert labels["C27007_007"].endswith("Male:!!19 to 64 years:!!With Medicaid/means-tested public coverage")
assert labels["C27007_016"].endswith("Female:!!19 to 64 years:")
assert labels["C27007_017"].endswith("Female:!!19 to 64 years:!!With Medicaid/means-tested public coverage")
cells += c27
print("cells:", len(cells), "label checks passed")

chunks = [cells[i:i + 20] for i in range(0, len(cells), 20)]
for geo, name in (("county:*", "county"), ("us:1", "us")):
    out = {}
    for j, ch in enumerate(chunks):
        get = ",".join(["NAME"] + [c + s for c in ch for s in ("E", "M")])
        r = requests.get(API, params={"get": get, "for": geo, "key": KEY}, timeout=120)
        r.raise_for_status()
        out[j] = r.json()
    (RAW / f"acs_b23001_c27007_{name}.json").write_text(json.dumps(out))
    print(name, "rows:", len(out[0]) - 1)
