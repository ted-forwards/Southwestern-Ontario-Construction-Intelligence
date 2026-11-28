import json
from pathlib import Path
p=Path(__file__).resolve().parents[1]/'data'/'companies.json'
d=json.loads(p.read_text(encoding='utf-8'))
assert len({x['id'] for x in d})==len(d)
for x in d:
    assert x['score']==sum(x['scoreBreakdown'].values())
    assert 0<=x['score']<=100
    assert bool(x['name'])
print(f'Validated {len(d)} records')
