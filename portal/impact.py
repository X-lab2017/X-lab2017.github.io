"""Render the public, editorially reviewed Impact register. No network calls."""
import json
import re
from datetime import date
from pathlib import Path
from urllib.parse import urlencode, urlsplit
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parent
CATEGORIES = {
    'infrastructure': '基础设施~Infrastructure',
    'research': '学术研究~Research',
    'practice': '产业与政策~Industry & policy',
    'people': '教育与社区~People & education',
}
TEXT = ('subject', 'evidence', 'period', 'work', 'observation', 'context', 'limit')
STATES = {'documented', 'changed', 'ended', 'corrected'}


def read_cases():
    """A missed check must stop the build before a public record is written."""
    cases = json.loads((ROOT / 'data/impact.json').read_text(encoding='utf-8'))
    ids = set()
    for item in cases:
        key = item['id']
        if not re.fullmatch(r'[a-z][a-z0-9-]*', key) or key in ids:
            raise ValueError(f'Invalid or duplicate Impact ID {key}')
        ids.add(key)
        if item['category'] not in CATEGORIES or item.get('status', 'documented') not in STATES:
            raise ValueError(f'Unknown category or status for {key}')
        if date.fromisoformat(item['reviewed']) < date.fromisoformat(item['updated']):
            raise ValueError(f'Unreviewed change to {key}')
        if not item['sources'] or len({s['url'] for s in item['sources']}) != len(item['sources']):
            raise ValueError(f'Missing or repeated evidence for {key}')
        for src in item['sources']:
            u = urlsplit(src['url'])
            if u.scheme != 'https' or not u.hostname or u.username or u.password:
                raise ValueError(f'Invalid public source for {key}')
        for value in [item[k] for k in TEXT]+[s['label'] for s in item['sources']]+[item.get('feature','-')]:
            if not all(v.strip() for v in value.split('~')) or value.count('~')>1:
                raise ValueError(f'Empty or malformed text in {key}')
        for field in ('observation','context','limit','evidence'):
            if '~' not in item[field]:
                raise ValueError(f'Missing translation of {key} / {field}')
        if item.get('status','documented')!='documented' and '~' not in item.get('revision',''):
            raise ValueError(f'Include a bilingual update for {key}')
    if sum(bool(r.get('feature')) for r in cases)!=3:
        raise ValueError('Select three cases for the three paths on the Impact cover')
    return cases


def edition(cases, lang, t, url, host):
    groups = {k:t(v) for k,v in CATEGORIES.items()}
    records = []
    for case in cases:
        record = {f:t(case[f]) for f in TEXT}
        record.update(id=case['id'], category=case['category'], category_label=groups[case['category']],
                      status=case.get('status','documented'), reviewed=case['reviewed'],
                      updated=case['updated'], cite_url=host+url('impact#'+case['id']),
                      related_url=host+url(case['related']), source_url=case['sources'][0]['url'],
                      sources=[dict(label=t(s['label']), url=s['url']) for s in case['sources']])
        for optional in ('feature','revision'):
            if optional in case:
                record[optional] = t(case[optional])
        records.append(record)
    featured = [r for r in records if r.get('feature')]
    mail = 'mailto:wwang@dase.ecnu.edu.cn?'+urlencode({
        'subject':t('X-lab 影响力案例投稿或更正~X-lab Impact submission or correction'),
        'body':t('涉及的工作或案例链接\n\n谁在何时做了什么\n\n公开来源与版本\n\n希望怎样署名、哪些内容可公开\n~Work or case URL\n\nWho did what and when?\n\nPublic source and version\n\nCredit and permission to publish\n')
    }).replace('+','%20')
    return dict(impact_cases=records, impact_groups=groups, featured_cases=featured,
                impact_mail=mail,
                impact_feed='/data/'+lang+'/impact.atom')


def feed(dest, host, lang, cases, put):
    """A stable ID survives changes, removals of a dependency and corrections."""
    page = host+('/en/' if lang=='en' else '/')+'impact/'
    path = 'data/'+lang+'/impact.atom'
    def add(parent, tag, value=None, **attrs):
        child = ET.SubElement(parent, tag, **attrs)
        child.text = value
        return child
    def stamp(day):
        return day+'T00:00:00+08:00'
    root = ET.Element('feed', xmlns='http://www.w3.org/2005/Atom', **{'xml:lang':lang})
    add(root,'title','X-lab · Who builds on our work?' if lang=='en' else 'X-lab · 谁在我们的工作上继续创新？')
    add(root,'id',host+'/'+path)
    add(root,'updated',stamp(max(c['updated'] for c in cases)))
    add(add(root,'author'),'name','X-lab Open Laboratory')
    add(root,'link',rel='self',href=host+'/'+path)
    add(root,'link',rel='alternate',href=page)
    for case in sorted(cases,key=lambda c:c['updated'],reverse=True):
        node = add(root,'entry')
        add(node,'id',case['cite_url'])
        add(node,'title',case['subject']+' · '+case['evidence'])
        add(node,'updated',stamp(case['updated']))
        add(node,'summary',' '.join(filter(None,[case['observation'],case.get('revision'),case['limit']])))
        add(node,'link',rel='alternate',href=case['cite_url'])
        add(node,'link',rel='related',href=case['source_url'])
    put(dest/path, ET.tostring(root,encoding='unicode'))

