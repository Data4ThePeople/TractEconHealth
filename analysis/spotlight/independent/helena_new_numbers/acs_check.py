import sys, json, subprocess, math
from pathlib import Path
sys.path.insert(0, str(Path.home()/'.claude/d4tp-process'))
from d4tp_env import read_env_file
key = read_env_file(Path.home()/'.claude/d4tp-process/.env')['CENSUS_API_KEY']
D = Path(__file__).resolve().parent / 'raw'
v = 'NAME,B25044_001E,B25044_001M,B25044_003E,B25044_003M,B25044_010E,B25044_010M,B25044_002E,B25044_009E'
base = 'https://api.census.gov/data/2024/acs/acs5'
geos = {'tract': 'for=tract:480600&in=state:05%20county:107', 'us': 'for=us:1',
        'elaine_city': 'for=place:20950&in=state:05', 'all_phillips_tracts': 'for=tract:*&in=state:05%20county:107'}
for g, q in geos.items():
    out = subprocess.run(['curl', '-sS', f'{base}?get={v}&{q}&key={key}'], capture_output=True, text=True).stdout
    (D/f'acs_b25044_{g}.json').write_text(out)
    rows = json.loads(out); h = rows[0]
    for r in rows[1:]:
        d = dict(zip(h, r)); tot = int(d['B25044_001E']); nv = int(d['B25044_003E']) + int(d['B25044_010E'])
        moe_nv = math.sqrt(int(d['B25044_003M'])**2 + int(d['B25044_010M'])**2); moe_t = int(d['B25044_001M'])
        p = nv/tot
        # Census proportion MOE formula; fall back to ratio formula if radicand negative
        rad = moe_nv**2 - p**2*moe_t**2
        moe_p = math.sqrt(rad if rad > 0 else moe_nv**2 + p**2*moe_t**2)/tot
        print(g, d['NAME'], 'occupied', tot, '+/-', moe_t, 'no vehicle', nv, '+/-', round(moe_nv), f'pct {p*100:.1f} +/- {moe_p*100:.1f}')
