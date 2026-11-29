import unittest,tempfile,json
from datetime import datetime,timezone,timedelta
from pathlib import Path
import monitor_market as m
class MonitorTest(unittest.TestCase):
    def test_baseline_and_changes(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)
            old=(m.data,m.out,m.state)
            try:
                m.data=p;m.out=p/'monitoring.json';m.state=p/'monitoring-state.json'
                def save(rows): (p/'companies.json').write_text(json.dumps(rows))
                a={'id':'A','name':'Alpha','phone':'5195550100'}
                save([a]);m.main()
                first=json.loads(m.out.read_text())
                self.assertEqual(first['events'],[])
                self.assertEqual(first['history'][0]['contactRoutes'],1)
                save([{**a,'phone':'5195550101'},{'id':'B','name':'Beta'}]);m.main()
                second=json.loads(m.out.read_text())
                self.assertEqual(len(second['history']),1)
                self.assertEqual({e['type'] for e in second['events']},{'added','updated'})
                self.assertEqual(second['weekly']['changedCompanies'],2)
                m.main()
                self.assertEqual(len(json.loads(m.out.read_text())['events']),2)
                save([a]);m.main()
                self.assertIn('removed',[e['type'] for e in json.loads(m.out.read_text())['events']])
            finally: m.data,m.out,m.state=old
    def test_retention_boundary(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)
            old=(m.data,m.out,m.state)
            try:
                m.data=p;m.out=p/'monitoring.json';m.state=p/'monitoring-state.json'
                today=datetime.now(timezone.utc).date()
                keep=(today-timedelta(days=89)).isoformat()
                drop=(today-timedelta(days=90)).isoformat()
                (p/'companies.json').write_text(json.dumps([{'id':'A','name':'Alpha'}]))
                m.out.write_text(json.dumps({'history':[{'date':drop},{'date':keep}],'events':[{'date':drop,'id':'A','type':'updated','fields':[]},{'date':keep,'id':'A','type':'updated','fields':[]}]}))
                m.main()
                report=json.loads(m.out.read_text())
                self.assertEqual([x['date'] for x in report['history']],[keep,today.isoformat()])
                self.assertEqual([x['date'] for x in report['events']],[keep])
            finally: m.data,m.out,m.state=old
if __name__=='__main__': unittest.main()
