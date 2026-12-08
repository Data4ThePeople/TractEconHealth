"""CHR 2026 supplement: v138 (drug overdose deaths) and v134 (alcohol-impaired driving deaths)."""
import pandas as pd
d = pd.read_csv("/Users/ericpachman/PycharmProjects/TractEconHealth/data/raw/chr/analytic_supplement_20260325.csv", dtype=str, low_memory=False)
cols = ["fipscode", "county", "v138_rawvalue", "v138_numerator", "v138_denominator", "v138_cilow", "v138_cihigh",
        "v138_race_aian", "v134_rawvalue", "v134_numerator", "v134_denominator", "v134_cilow", "v134_cihigh"]
s = d[d.fipscode.isin(["46102", "46000", "00000"])][cols]
print(s.T.to_string())
