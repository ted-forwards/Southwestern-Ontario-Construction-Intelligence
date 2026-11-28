import json
from pathlib import Path
p=Path(__file__).resolve().parents[1]/'data'/'companies.json'
d=json.loads(p.read_text(encoding='utf-8'))
assert isinstance(d,list) and d, 'Empty or invalid master'
assert len({x['id'] for x in d})==len(d), 'Duplicate IDs'
required=["id","name","city","sector","contact","owner","features","website","source","tier","revenue","value","why","phone","researchStatus","confidence","potentialExposure","procurementStatus","employeeEvidence"]
for x in d:
    for k in required:
        assert isinstance(x.get(k),str), (x.get('id'),k)
    assert x['id'].strip() and x['name'].strip()
    assert type(x['rank']) is int
    assert type(x['score']) is int and 0<=x['score']<=100
    assert set(x['scoreBreakdown'])=={'procurement','equipment','workforce','insurance','surety','growth','geography'}
    assert all(type(v) is int and v>=0 for v in x['scoreBreakdown'].values())
    assert x['score']==sum(x['scoreBreakdown'].values())
    lat,lon=x.get('latitude'),x.get('longitude')
    assert (lat is None)==(lon is None)
    if lat is not None:
        assert type(lat) in (int,float) and type(lon) in (int,float) and -90<=lat<=90 and -180<=lon<=180
    if x.get('fleetSize') is not None:
        assert type(x['fleetSize']) is int and x['fleetSize']>=0
print(f'Validated {len(d)} records')
