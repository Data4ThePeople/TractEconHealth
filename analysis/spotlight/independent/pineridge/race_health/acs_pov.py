"""ACS 2020-2024 5-year B17001 poverty, five Pine Ridge tracts.
The Census API now requires a key (keyless calls redirect to missing_key.html), so this reads the
Census Bureau table-based summary file downloaded directly:
https://www2.census.gov/programs-surveys/acs/summary_file/2024/table-based-SF/data/5YRData/acsdt5y2024-b17001.dat
Usage: python3 -I acs_pov.py <path to acsdt5y2024-b17001.dat>"""
import sys, math
T = ["46102941000", "46102941100", "46102941200", "46071941200", "46007941200"]
tot = pov = m1 = m2 = 0
with open(sys.argv[1]) as f:
    hdr = f.readline().rstrip("\n").split("|")
    for line in f:
        if line[9:20] in T and line.startswith("1400000US"):
            r = dict(zip(hdr, line.rstrip("\n").split("|")))
            print(r["GEO_ID"], r["B17001_E001"], r["B17001_E002"])
            tot += int(r["B17001_E001"]); pov += int(r["B17001_E002"])
            m1 += int(r["B17001_M001"]) ** 2; m2 += int(r["B17001_M002"]) ** 2
p = pov / tot; mp = math.sqrt(m2 - p * p * m1) / tot if m2 > p * p * m1 else math.sqrt(m2 + p * p * m1) / tot
print(f"universe {tot} below {pov} rate {100*p:.2f}% (approx 90% MOE +/- {100*mp:.1f} pts)")
