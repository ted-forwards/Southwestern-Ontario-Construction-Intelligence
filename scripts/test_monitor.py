import unittest,tempfile,json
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
if __name__=='__main__': unittest.main()
