"""Independent rebuild: Oglala Lakota (Shannon) County, SD, AI vs everyone else, 1920-2020."""
import pandas as pd
D = "/Users/ericpachman/PycharmProjects/TractEconHealth/data/raw/nhgis/extract_clarksdale/nhgis0022_csv/"
def row(f, gis):
    df = pd.read_csv(D + f, skiprows=[1], dtype=str, encoding="latin-1")
    r = df[df.GISJOIN == gis]
    assert len(r) == 1, (f, gis, len(r))
    return r.iloc[0]
def n(r, c): return int(float(r[c]))
out = []
r = row("nhgis0022_ds43_1920_county.csv", "G4601130")
t = n(r, "A7L001"); w = sum(n(r, f"A8L00{i}") for i in range(1, 5)); b = n(r, "A8L005") + n(r, "A8L006")
out.append((1920, t, t - w - b, w, b))
r = row("nhgis0022_ds54_1930_county.csv", "G4601130")
t = n(r, "BDP001"); w = sum(n(r, f"BEP00{i}") for i in range(1, 5)); b = n(r, "BEP005") + n(r, "BEP006")
out.append((1930, t, t - w - b, w, b))
r = row("nhgis0022_ds78_1940_county.csv", "G4601130")
t = n(r, "BV7001"); w = n(r, "BYA001") + n(r, "BYA002"); b = n(r, "BYA003"); o = n(r, "BYA004")
print("1940 check total-w-b vs other", t - w - b, o)
out.append((1940, t, o, w, b))
r = row("nhgis0022_ds84_1950_county.csv", "G4601130")
v = {i: n(r, f"B3P00{i}") for i in range(1, 9)}
t = sum(v.values()); o = v[4] + v[8]
out.append((1950, t, o, v[1] + v[2] + v[5] + v[6], v[3] + v[7]))
r = row("nhgis0022_ds91_1960_county.csv", "G4601130")
t = n(r, "B5O001"); v = {i: n(r, f"B5S{i:03d}") for i in range(1, 15)}
print("1960 detail", v, "sum", sum(v.values()), "total", t)
out.append((1960, t, v[3] + v[10], v[1] + v[8], v[2] + v[9]))
ts = pd.read_csv(D + "nhgis0022_ts_nominal_county.csv", skiprows=[1], dtype=str, encoding="latin-1")
for y in [1970, 1980, 1990, 2000, 2010, 2020]:
    for g in ["G4601130", "G4601020"]:
        r = ts[ts.GISJOIN == g].iloc[0]
        if pd.notna(r.get(f"A00AA{y}")) and r.get(f"A00AA{y}") not in ("", "0"):
            t = n(r, f"A00AA{y}"); ai = n(r, f"B18AC{y}"); w = n(r, f"B18AA{y}"); b = n(r, f"B18AB{y}")
            out.append((y, t, ai, w, b)); break
df = pd.DataFrame(out, columns=["year", "total", "am_indian", "white", "black"])
df["everyone_else"] = df.total - df.am_indian
df["ai_share_pct"] = (100 * df.am_indian / df.total).round(2)
print(df.to_string(index=False))
df.to_csv("/Users/ericpachman/PycharmProjects/TractEconHealth/analysis/spotlight/independent/pineridge/race_health/race_rebuilt.csv", index=False)
