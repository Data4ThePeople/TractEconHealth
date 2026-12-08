import pandas as pd, re, glob, os
from pathlib import Path
D = Path(__file__).resolve().parent / 'raw'
# AR sum across county rows, recent files
for name in ['Jan 2021.xls','Jul 2021.xlsx','Jan 2022.xlsx','Jul 2022.xlsx','JAN 2023.xlsx','JUL 2025.xlsx']:
    t = pd.read_excel(D/'fns388a'/name, header=None)
    c0 = t[0].astype(str)
    ar = t[c0.str.match(r'^05\d{5} AR')]
    tot = pd.to_numeric(ar[5], errors='coerce').sum()
    print(name, len(ar), 'AR county rows; AR persons sum', int(tot))
# state monthly FY25, FY26
for fy in ['FY22','FY25','FY26']:
    x = pd.read_excel(D/'fy69'/f'{fy}.xlsx', sheet_name=None, header=None)
    print(fy, list(x.keys()))
    s = x['SWRO'] if 'SWRO' in x else list(x.values())[-1]
    c0 = s[0].astype(str)
    i = s.index[c0.str.strip().str.lower()=='arkansas']
    if len(i)==0: i = s.index[c0.str.contains('Arkansas', case=False)]
    print(s.iloc[i[0]:i[0]+16, :6].to_string())
