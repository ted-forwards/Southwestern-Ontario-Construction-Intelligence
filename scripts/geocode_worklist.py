"""Export address candidates and import explicitly reviewed coordinates. No network requests."""
import argparse,csv,json,math
from pathlib import Path
root=Path(__file__).resolve().parents[1]
rows=json.loads((root/'data/companies.json').read_text(encoding='utf-8'))
byid={x['id']:x for x in rows}
p=argparse.ArgumentParser()
p.add_argument('mode',choices=['export','import'])
p.add_argument('csvfile',type=Path)
p.add_argument('--output',type=Path,default=root/'data'/'locations.geojson')
a=p.parse_args()
fields=['id','name','address','city','province','country','addressSource','latitude','longitude','matchAccuracy','geocodeSource','verifiedDate','reviewStatus']
if a.mode=='export':
    with a.csvfile.open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields);w.writeheader()
        for x in rows:
            if not str(x.get('address') or '').strip():continue
            w.writerow({**{k:x.get(k,'') for k in fields},'address':' '.join(x['address'].split()),'province':'Ontario','country':'Canada','reviewStatus':'pending'})
else:
    from datetime import date
    features=[];seen=set()
    with a.csvfile.open(encoding='utf-8-sig',newline='') as f:
        for x in csv.DictReader(f):
            if x['reviewStatus']!='verified':continue
            i=x['id'];assert i in byid and i not in seen,i
            assert ' '.join(x['address'].split())==' '.join(byid[i]['address'].split()) and x['city']==byid[i]['city'],i
            lat,lon=float(x['latitude']),float(x['longitude'])
            assert math.isfinite(lat) and math.isfinite(lon) and 41<=lat<=57 and -96<=lon<=-74,i
            assert x['geocodeSource'].strip() and x['matchAccuracy'] in {'rooftop','parcel','street address'},i
            assert date.fromisoformat(x['verifiedDate'])<=date.today(),i
            seen.add(i)
            features.append({'type':'Feature','geometry':{'type':'Point','coordinates':[lon,lat]},'properties':{'id':i,'name':byid[i]['name'],'city':x['city'],'source':x['geocodeSource'],'accuracy':x['matchAccuracy'],'verifiedDate':x['verifiedDate']}})
    assert features,'No verified features; refusing to overwrite'
    existing=json.loads(a.output.read_text(encoding='utf-8')) if a.output.exists() else {'type':'FeatureCollection','features':[]}
    assert existing['type']=='FeatureCollection'
    merged={}
    for feature in existing['features']:
        i=feature['properties']['id']
        assert i in byid and i not in merged, f'Invalid existing feature {i}; review before import'
        merged[i]=feature
    for feature in features: merged[feature['properties']['id']]=feature
    tmp=a.output.with_suffix(a.output.suffix+'.tmp')
    tmp.write_text(json.dumps({'type':'FeatureCollection','features':list(merged.values())},indent=2)+'\n',encoding='utf-8')
    tmp.replace(a.output)
    print(f'Exported {len(features)} reviewed points; master coordinates unchanged')
