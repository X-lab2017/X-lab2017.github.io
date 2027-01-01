"""Two public entry points. Reference existing records rather than copying them."""
import json
from pathlib import Path

SOURCE = json.loads((Path(__file__).parent/'data'/'strategy.json').read_text(encoding='utf-8'))
SECTIONS = {
    'research': ('research', 'publications', 'projects', 'atlas', 'lineage', 'archive', 'opendigger-2'),
    'impact': ('impact', 'insights', 'learn'),
    'about': ('about', 'people', 'news', 'numbers', 'neo-lab', 'stories', 'decade', 'agents'),
    'join': ('join',)
}
NAV = {'research':'研究方向~Research', 'impact':'社会影响~Impact',
       'about':'实验室~Lab', 'join':'参与合作~Collaborate'}


def edition(ctx, records, dest, put):
    t, url, host, language = (ctx[k] for k in ('t','url','home','lang'))
    primary = {key:t(title) for key,title in NAV.items()}
    parents = {k:h for h,keys in SECTIONS.items() for k in keys}
    parents.update({d['page']:'research' for d in ctx['themes'].values()})
    assert set(parents) == set(ctx['T']) - {'404','home'}
    groups, seen = {}, set()
    for hub in ('research','impact'):
        groups[hub] = []
        for source in SOURCE[hub]:
            key = source['id']
            assert key not in seen
            seen.add(key)
            row = {k:t(v) if isinstance(v,str) else v for k,v in source.items()}
            row['cite_url'] = host+url(hub+'#'+key)
            row['links'] = [{'name':t(name), 'url':host+url(target)} for target,name in source['links']]
            groups[hub].append(row)

    studies = {q['id']:q for q in records['research']}
    outcomes = {a['id']:a for a in groups['impact']}
    cases = ctx['case_index']
    assert {k for r in groups['research'] for k in r['agenda']} == studies.keys()
    assert {a['cases'][0] for a in outcomes.values()} == {r['id'] for r in ctx['featured_cases']}
    for area in outcomes.values():
        area['research_ids'] = []
        for key in area['cases']:
            cases[key].setdefault('impact_areas',[]).append(area['id'])
        assert cases[area['cases'][0]]['feature']==area['name']
    for program in groups['research']:
        for key in program['agenda']:
            studies[key]['programme'] = program['id']
        for key in program['connections']:
            outcomes[key]['research_ids'].append(program['id'])
    document = dict(language=language, mission=t(SOURCE['mission']), **groups)
    path = '/data/'+language+'/strategy.json'
    put(dest/path[1:], json.dumps(document,ensure_ascii=False,indent=2))
    ctx.update(mission=document['mission'], primary=primary, parents=parents,
               programmes=groups['research'], outcomes=outcomes,
               studies={r['id']:r for r in ctx['agenda']},
               programme_index={p['id']:p for p in groups['research']},
               strategy_url=path)
    return host+path
