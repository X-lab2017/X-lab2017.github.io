"""Four reading paths across the same bilingual records. Keep evidence categories intact."""
import json
from pathlib import Path

RAW = json.loads(Path(__file__).with_name('data').joinpath('themes.json').read_text(encoding='utf-8'))
TITLES = {'themes/'+a['id']:a['name'] for a in RAW}
TEXT = ('name','question','intro','heading','detail','investigate')
SERIES = ('projects','publications','research','courses','impact','news')

def edition(ctx, news_refs):
    t, url = ctx['t'], ctx['url']
    themes = {}
    people = {p[0]: p for p in ctx['paths']}
    stories = {s[0]: s for s in ctx['stories']}
    cases = {r['id']: r for r in ctx['impact_cases']}
    by_id = {name:{} for name in (*SERIES, 'people', 'stories')}
    for row in RAW:
        key = row['id']
        item = {**row, **{k:t(row[k]) for k in TEXT}}
        item['page'] = 'themes/'+key
        item['readings'] = [(d,t(l)) for d,l in row['readings']]
        for collection, keys in item['members'].items():
            if len(set(keys))!=len(keys):
                raise ValueError(f"Repeated item in {key}/{collection}")
            for rid in keys:
                by_id[collection].setdefault(rid,[]).append(key)
        for field,series in [('case','impact'),('profile','people'),('story','stories'),('work','publications'),('project','projects')]:
            assert item[field] in row['members'][series], (field,key)
        themes[key] = item
    for series,items in {'people':people,'stories':stories}.items():
        assert by_id[series].keys()==items.keys(),(series,by_id[series].keys()^items.keys())
    for k,theme in themes.items():
        assert themes[theme['opposite']]['opposite']==k
    return dict(themes=themes, tags=by_id, profiles=people, story_index=stories, case_index=cases, news_refs=news_refs)

def connect(ctx, records):
    """Resolve and verify the curated crosswalk in both directions."""
    t, url, host, tags = ctx['t'],ctx['url'],ctx['home'],ctx['tags']
    items = {name:{r['id']:r for r in records[name]} for name in SERIES}
    for name in SERIES:
        if name=='news':
            for record in records[name]:
                ref=ctx['news_refs'][record['id']]
                record['themes']=record['themes'] or tags['news'].get(ref) or tags['projects'].get(ref,[])
                if not record['themes'] or not set(record['themes']) <= ctx['themes'].keys():
                    raise ValueError(f'Add a theme for news reference {ref}')
                tags['news'][record['id']]=record['themes']
            continue
        diff = items[name].keys() ^ tags[name].keys()
        if diff: raise ValueError(f'Check themes for {name}: {sorted(diff)}')
        for r in records[name]:
            r['themes']=tags[name][r['id']]
    for key,theme in ctx['themes'].items():
        row = {k:theme[k] for k in ('id','name','question','intro','opposite','heading','detail')}
        row.update(cite_url=host+url(theme['page']+'#question'),
                   proposed_study=theme['investigate'], featured_publication=theme['work'],
                   featured_case=theme['case'], related_theme_url=host+url('themes/'+theme['opposite']),
                   profile_url=host+url('people#'+theme['profile']), story_url=host+url('stories#'+theme['story']),
                   roadmap={'name':'OpenDigger 2.0','status':'proposal','url':host+url('opendigger-2')},
                   readings=[{'label':l,'url':host+url(d)} for d,l in theme['readings']],
                   record_ids={name:[r['id'] for r in records[name] if key in r['themes']] for name in SERIES})
        records['themes'].append(row)
    ctx['by_id']=items
