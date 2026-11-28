"""Generate a reproducible executive snapshot; no invented historical changes."""
import json,csv
from pathlib import Path
from datetime import datetime,timezone
from collections import Counter
root=Path(__file__).resolve().parents[1]
data=root/'data'
rows=json.loads((data/'companies.json').read_text(encoding='utf-8'))
def present(v): return bool(str(v or '').strip()) and str(v).strip().lower() not in {'unknown','not verified','not available','n/a'}
def route(x): return present(x.get('phone')) or str(x.get('website') or '').lower().startswith(('https://','http://'))
def read(name): 
 p=data/name
 return json.loads(p.read_text(encoding='utf-8')) if p.exists() else None
monitor=read('monitoring.json')
awards=read('tender_awards.json') or []
metrics={'Companies':len(rows),'Recorded contact routes':sum(map(route,rows)),'Recorded addresses':sum(present(x.get('address')) for x in rows),'Recorded research dates':sum(present(x.get('lastResearchDate')) for x in rows),'Linked procurement records':len(awards),'Marked verified procurement records':sum(x.get('verified') is True for x in awards)}
report={'generated':datetime.now(timezone.utc).isoformat(),'metrics':metrics,'cities':Counter(x.get('city') or 'Unknown' for x in rows).most_common(),'industries':Counter(x.get('sector') or 'Unknown' for x in rows).most_common(),'weeklyChanges':monitor.get('weekly') if monitor else None,'monitorUpdated':monitor.get('updated') if monitor else None,'note':'Recorded evidence only. Missing monitoring history is not zero activity.'}
(data/'weekly-report.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
with (data/'weekly-report.csv').open('w',encoding='utf-8',newline='') as f:
 w=csv.writer(f);w.writerow(['Category','Metric','Value'])
 for k,v in metrics.items():w.writerow(['Summary',k,v])
 for key in ('cities','industries'):
  for k,v in report[key]:w.writerow([key,("'"+k if k.startswith(('=','+','-','@','\t','\r')) else k),v])
print('Executive snapshot generated')
