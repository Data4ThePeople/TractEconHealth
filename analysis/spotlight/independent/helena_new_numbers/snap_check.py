import pandas as pd, re, glob, os, sys
from pathlib import Path
D = Path(__file__).resolve().parent / 'raw'
x = pd.read_excel(D/'fns388a'/'JUL 2025.xlsx', header=None)
print(x.iloc[3:6].T.to_string())
rows = []
mon = {'JAN':1,'JUL':7}
for f in sorted(glob.glob(str(D/'fns388a'/'*'))):
    name = os.path.basename(f)
    m = re.match(r'(\w{3}) (\d{4})', name); mm = mon[m.group(1).upper()]; yr = int(m.group(2))
    t = pd.read_excel(f, header=None)
    c0 = t[0].astype(str)
    hit = t[c0.str.contains('PHILLIPS', case=False) & c0.str.contains(r'\bAR\b')]
    if hit.empty:
        hit = t[c0.str.startswith('0510701')]
    nums = [v for v in hit.iloc[0].tolist()[1:] if pd.notna(v)] if not hit.empty else []
    rows.append(dict(year=yr, month=mm, file=name, label=hit.iloc[0,0] if not hit.empty else None,
                     pa_people=nums[0] if nums else None, npa_people=nums[1] if len(nums)>1 else None,
                     total_people=nums[2] if len(nums)>2 else None))
s = pd.DataFrame(rows).sort_values(['year','month'])
s.to_csv(Path(__file__).resolve().parent/'snap_phillips_series.csv', index=False)
print(s.to_string())
