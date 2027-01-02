"""Validate the isolated, noindex review fixture and historical-entry template."""
from pathlib import Path
import json
import re
root=Path(__file__).resolve().parents[1]
p=root/'web/impact-observatory'
d=json.loads((p/'demo.json').read_text())
assert d['dataset_type']=='synthetic' and d['schema_version']==1 and len(d['series'])==6 and len(d['topics'])==10
ids={s['id'] for s in d['series']}
assert ids=={'north','creation','reach','recognition','adoption','cocreation'}
topics={x['id'] for x in d['topics']}
assert len(topics)==10
for s in d['series']+d['talent']:
    assert len(s['values'])==12 and all(type(x)==int and x>=0 for x in s['values'])
    assert s['values']==sorted(s['values'])
for t in d['topics']:
    assert len(t['done'])==12 and t['done']==sorted(t['done']) and all(0<=v<=t['target'] for v in t['done'])
assert len({e['id'] for e in d['evidence']})==len(d['evidence'])
for e in d['evidence']:
    assert e['id'].startswith('DEMO-') and e['status']=='synthetic' and e['source_url'] is None and e['topic'] in topics and e['layer'] in ids
h=json.loads((p/'historical-template.json').read_text())
assert h['dataset_type']=='historical_draft' and not h['evidence']
assert len({(x['metric_id'],x['period']) for x in h['observations']})==72
assert all(x['metric_id'] in ids and x['status']=='missing' and x['value'] is None and x['source_url'] is None for x in h['observations'])
html=(p/'index.html').read_text()
assert 'noindex,nofollow,noarchive' in html and 'count.js' not in html
site=root/'site'
if (site/'sitemap.xml').exists():
    assert 'impact-observatory' not in (site/'sitemap.xml').read_text()
    for lang in ['en','zh']:
        assert 'impact-observatory' not in (site/f'data/{lang}/numbers.json').read_text()
print('Observatory: synthetic fixture, historical template and publication isolation OK')
