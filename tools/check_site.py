"""Check generated local links, fragments, duplicate IDs, and image descriptions."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote

ROOT = Path(__file__).resolve().parents[1] / 'docs'
class Parser(HTMLParser):
    def __init__(self):
        super().__init__(); self.ids=[];self.refs=[];self.errors=[]
    def handle_starttag(self, tag, attrs):
        attrs=dict(attrs)
        if 'id' in attrs:self.ids.append(attrs['id'])
        for key in ['href','src']:
            if key in attrs:self.refs.append(attrs[key])
        if tag=='img' and not attrs.get('alt'):self.errors.append('Image missing alt text')

pages={}
for path in ROOT.rglob('*.html'):
    p=Parser();p.feed(path.read_text());pages[path]=p
errors=[]
for path,p in pages.items():
    errors += [f'{path.name}: {e}' for e in p.errors]
    if len(p.ids)!=len(set(p.ids)):errors.append(f'{path.name}: duplicate IDs')
    for ref in p.refs:
        u=urlsplit(ref)
        if u.scheme or u.netloc or ref.startswith('data:'):continue
        target=(path.parent/unquote(u.path)).resolve() if u.path else path
        if not target.exists():errors.append(f'{path.name}: missing {ref}')
        elif u.fragment and target in pages and unquote(u.fragment) not in pages[target].ids:
            errors.append(f'{path.name}: missing anchor {ref}')
assert not errors, '\n'.join(errors)
print(f'Passed: {len(pages)} HTML pages; local links, anchors, IDs, and image descriptions.')
