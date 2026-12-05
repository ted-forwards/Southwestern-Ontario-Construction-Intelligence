import json
from pathlib import Path
from datetime import date
from urllib.parse import urlsplit

def validate_research(record):
    """Validate provenance structure, not the truth of an observation."""
    def check(condition, message):
        if not condition:
            raise ValueError(f"{record.get('id')}: {message}")

    def iso_day(value):
        if not isinstance(value, str):
            return False
        try:
            return date.fromisoformat(value).isoformat() == value
        except ValueError:
            return False

    def public_url(value):
        if not isinstance(value, str) or any(c.isspace() for c in value):
            return False
        try:
            url = urlsplit(value)
            return (url.scheme in ('http', 'https') and bool(url.hostname)
                    and url.username is None and url.password is None)
        except ValueError:
            return False

    statuses = {
        'unverified', 'source observed', 'corroborated', 'conflicting',
        'Official company source observed',
        'Secondary source observed; official website not verified',
    }
    reviewed = record.get('lastResearchDate')
    if reviewed not in (None, ''):
        check(iso_day(reviewed), 'invalid lastResearchDate')
    evidence = record.get('fieldResearchEvidence', [])
    check(isinstance(evidence, list), 'fieldResearchEvidence must be a list')
    for item in evidence:
        check(isinstance(item, dict), 'evidence must be an object')
        field = item.get('field')
        check(isinstance(field, str) and bool(field.strip()), 'missing evidence field')
        value = item.get('value')
        check((isinstance(value, str) and bool(value.strip())) or
              type(value) in (int, float, bool), 'missing or invalid evidence value')
        check(public_url(item.get('source')), 'invalid evidence source URL')
        check(iso_day(item.get('date')), 'invalid evidence observation date')
        check(item.get('status') in statuses if isinstance(item.get('status'), str)
              else False, 'unknown evidence status')
        if reviewed not in (None, ''):
            check(item['date'] <= reviewed, 'observation newer than lastResearchDate')

p=Path(__file__).resolve().parents[1]/'data'/'companies.json'
d=json.loads(p.read_text(encoding='utf-8'))
assert isinstance(d,list) and d, 'Empty or invalid master'
assert len({x['id'] for x in d})==len(d), 'Duplicate IDs'
required=["id","name","city","sector","contact","owner","features","website","source","tier","revenue","value","why","phone","researchStatus","confidence","potentialExposure","procurementStatus","employeeEvidence"]
for x in d:
    validate_research(x)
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
