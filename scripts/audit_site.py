"""Run from any directory: python scripts/audit_site.py."""
import json
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit
from collections import Counter
root = Path(__file__).resolve().parents[1]
errors = []
class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.nav = False
        self.links = []
        self.targets = []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'nav': self.nav = True
        if tag == 'a' and self.nav: self.links.append(a.get('href'))
        if tag in ('a','script','link'):
            v = a.get('href') or a.get('src')
            if v: self.targets.append(v)
    def handle_endtag(self, tag):
        if tag == 'nav': self.nav = False
pages = sorted(root.glob('*.html'))
expected = None
for path in pages:
    p = Page()
    p.feed(path.read_text(encoding='utf-8'))
    if expected is None: expected = p.links
    if p.links != expected: errors.append(f'{path.name}: inconsistent navigation')
    for target in p.targets:
        u = urlsplit(target)
        if not u.scheme and not u.netloc and u.path and not (path.parent / u.path).exists():
            errors.append(f'{path.name}: missing {target}')
rows = json.loads((root/'data/companies.json').read_text(encoding='utf-8'))
ids = Counter(x.get('id') for x in rows)
if any(not k or n != 1 for k,n in ids.items()): errors.append('Missing or duplicate company IDs')
for x in rows:
    if not x.get('name'): errors.append(f"Missing name: {x.get('id')}")
    if x.get('score') != sum(x.get('scoreBreakdown', {}).values()): errors.append(f"Score mismatch: {x.get('id')}")
    if not 0 <= x.get('score', -1) <= 100: errors.append(f"Invalid score: {x.get('id')}")
for path in (root/'data').glob('*.json'):
    json.loads(path.read_text(encoding='utf-8'))
print(f'Checked {len(pages)} pages and {len(rows)} companies')
for error in errors: print(error)
raise SystemExit(bool(errors))
