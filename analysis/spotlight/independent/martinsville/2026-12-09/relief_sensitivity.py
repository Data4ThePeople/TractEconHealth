import csv
from pathlib import Path
R = Path(__file__).resolve().parent / "raw" / "bea"
def get(path, line):
    for r in csv.reader(open(path, encoding="latin-1")):
        if len(r) > 8 and r[0].strip().strip('"').strip() == "51929" and r[4].strip() == str(line):
            return r
h = next(csv.reader(open(R / "CAINC4_VA_1969_2025.csv", encoding="latin-1")))
yi = {int(x): i for i, x in enumerate(h) if x.strip().isdigit()}
h35 = next(csv.reader(open(R / "CAINC35_VA_1969_2022.csv", encoding="latin-1")))
yi35 = {int(x): i for i, x in enumerate(h35) if x.strip().isdigit()}
v = lambda r, y, idx: float(r[idx[y]])
pi, tr, w = (get(R / "CAINC4_VA_1969_2025.csv", l) for l in (10, 47, 50))
ui, ot = (get(R / "CAINC35_VA_1969_2022.csv", l) for l in (2400, 2700))
for y in (2020, 2021):
    ex = (v(ui, y, yi35) - v(ui, 2019, yi35)) + (v(ot, y, yi35) - v(ot, 2019, yi35))
    p = v(pi, y, yi) - ex
    print(y, "removing only the rise over 2019: transfers %.2f%% wages %.2f%%" % ((v(tr, y, yi) - ex) / p * 100, v(w, y, yi) / p * 100))
