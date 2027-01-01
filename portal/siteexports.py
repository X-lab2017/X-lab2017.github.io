"""Read the declaration and export static, language-specific research records."""
import hashlib
import json
import re
from html.parser import HTMLParser
from urllib.parse import urljoin, urlsplit
from markdown import markdown
from markupsafe import Markup

TOPICS = {
    'themes': '研究主题与跨栏目索引~Research themes and related records',
    'publications': '论文、著作与报告~Papers, books and reports',
    'research': '研究问题与设想~Questions and proposed studies',
    'projects': '项目与历史档案~Projects and archives',
    'courses': '本科与研究生课程~University courses',
    'impact': '全球影响力案例~Impact case notes',
    'news': '新闻与活动~News & Events',
}
PAGES_FOR = dict(themes='home', publications='publications', research='research', projects='projects', courses='learn', impact='impact', news='news')


def declaration(source, host):
    """Keep GitHub articles readable and use same-origin links for local preview."""
    def html(text):
        return Markup(markdown(text).replace('href="'+host+'/','href="/').replace('href="/ai-for-all/"', 'href="'+host+'/ai-for-all/"'))
    lead, *parts = re.split(r'<!-- ([a-z-]+) -->\s*## ', source.strip())
    title, imprint, line, opening = lead.split('\n\n', 3)
    sections = []
    for slug, part in zip(parts[::2], parts[1::2]):
        heading, body = part.split('\n', 1)
        sections.append(dict(id=slug, title=heading.strip(), body=html(body)))
    assert [s['id'] for s in sections] == ['roots','frontier','questions','method','education','horizon']
    return dict(title=title.removeprefix('# '), imprint=imprint.strip('*'), line=line,
                lead=html(opening), sections=sections, source=source)


# The primary source URL stays intact even when the venue also assigns a DOI.
# These two identifiers are published at the source_url entries in publications.psv.
SOURCE_DOI = {'comrag': '10.18653/v1/2025.acl-industry.53', 'dynamics':'10.11896/jsjkx.250300005'}
PROCEEDINGS = {'opendigger','hypercrx','comrag','rbdq','leaderboard'}


def write_citations(dest, lang, records, put):
    """Export only the authored papers. Preserve author order and title casing."""
    entries={}
    for record in records:
        if record['kind']!='paper':
            continue
        key=record['id']
        proceedings=key in PROCEEDINGS
        kind='inproceedings' if proceedings else 'article'
        venue=record['venue_or_edition'].split(' · ')
        fields={'title':'{'+record['title']+'}', 'author':' and '.join(record['authors'])}
        if proceedings:
            fields['booktitle']=' — '.join(venue)
        else:
            fields['journal']=venue[0]
            if len(venue)==3:
                fields.update(number=venue[1],pages=venue[2].replace('–','--'))
            elif len(venue)>1:
                fields['note']=' · '.join(venue[1:])
        fields['year']=str(record['year'])
        if record.get('doi'):
            fields['doi']=record['doi']
        fields['url']=record['source_url']
        body=',\n'.join('  '+name+' = {'+value+'}' for name,value in fields.items())
        bib='@'+kind+'{xlab-'+key+'-'+fields['year']+',\n'+body+'\n}'
        entries[key]=bib
        put(dest/f'data/{lang}/citations/{key}.bib',bib)
    put(dest/f'data/{lang}/papers.bib','\n\n'.join(entries.values()))
    return entries


def records(ctx):
    t, url, host = ctx['t'], ctx['url'], ctx['home']
    def address(key):
        return urljoin(host, key if key.startswith(('https://','/')) else url(key))
    out = {key: [] for key in TOPICS}
    status = dict(ose='review_draft', cosd26='review_draft',
                  cosp='review_and_working_editions', gosd26='research_materials')
    for key, p in ctx['pubs'].items():
        record = dict(id=key, title=p['title'], kind=p['kind'], year=int(p['year']),
                      venue_or_edition=p['journal'], credit=p['authors'], credit_url=address('people#credit-'+key), description=p['summary'],
                      status=status.get(key, 'published'), source_url=p['url'],
                      cite_url=address('publications#'+key))
        if p['kind']=='paper' or key=='ose':
            record['authors'] = p['authors'].split(' · ')
        if urlsplit(p['url']).netloc=='doi.org':
            record['doi'] = urlsplit(p['url']).path.lstrip('/')
        elif key in SOURCE_DOI:
            record['doi']=SOURCE_DOI[key]
        if p['kind']=='paper':
            record['bibtex_url']=host+'/data/'+ctx['lang']+'/citations/'+key+'.bib'
        if p['second']:
            record['related'] = dict(label=p['label'], url=p['second'])
        if key=='modelrank':
            record['study'] = dict(first_month='2024-07', last_month='2026-02', months=20,
                models=721364, derivation_edges=705948, source_url=record['source_url'])
            record['illustration'] = dict(snapshot_date='2026-10-16', model_versions=5777,
                direct_derivations=5111, sampling='non_random', source_url=address('lineage#scope'),
                source_edition='COSD 2026, review draft, Figure 5-8', part_of_study=False)
        out['publications'].append(record)
    for a in ctx['agenda']:
        out['research'].append(dict(id=a['id'], name=a['topic'], question=a['q'], status='research_agenda',
            context=a['reason'], approach=a['how'], open_question=a['plan'], project_ids=a['ids'],
            cite_url=address('research#'+a['id']), related_url=address(a['url'])))
    for key, item in ctx['items'].items():
        out['projects'].append(dict(id=key, name=item['name'], category=ctx['groups'][item['g']],
            scope=item['scope'], edition_or_role=item['status'], description=item['desc'],
            source_url=address(item['link']), repository_url=item['repo'] or None,
            cite_url=address(('archive' if item['scope']=='archive' else 'projects')+'#item-'+key),
            connections=[dict(id=peer, relation=why) for peer,why in item['edges']],
            readings=[dict(label=label, url=address(ref)) for ref,label in item['related']]))
    for key, level, title, question, summary, ref, label in ctx['courses']:
        out['courses'].append(dict(id=key, title=title, level=ctx['levels'][level], question=question,
            description=summary, status='selected_teaching_materials', source_url=address(ref),
            source_label=label, cite_url=address('learn#'+key)))
    out['news'] = ctx['news']
    out['impact'] = ctx['impact_cases']
    return out


def metadata(key, ctx, description, data):
    host, lang, url = ctx['home'], ctx['lang'], ctx['url']
    orgid = host+'/#lab'
    org = {'@type':'ResearchOrganization','@id':orgid, 'name':'X-lab Open Laboratory',
           'alternateName':['X-lab AI','X-lab 开放实验室'], 'foundingDate':'2017',
           'address':{'@type':'PostalAddress','addressCountry':'CN'}, 'areaServed':'Worldwide',
           'url':host+'/', 'sameAs':[ctx['gh']], 'logo':host+'/assets/Horizontal_ColorLight.svg'}
    if key=='people':
        org['founder']={'@type':'Person','@id':host+'/people/#person','name':'Wei Wang',
                        'alternateName':'王伟','url':host+url('people#will')}
    uri = host+url(key)
    main = {'@type':'WebPage','@id':uri+'#page','url':uri,'name':ctx['T'][key],
            'description':description, 'inLanguage':'zh-CN' if lang=='zh' else 'en',
            'publisher':{'@id':orgid}}
    org['description'] = ctx['t']('立足中国、走向全球的跨学科开放创新研究实验室。~An interdisciplinary open innovation lab rooted in China and open to the world.')
    if key=='home':
        main['name'] = ctx['t']('X-lab 开放实验室~X-lab Open Laboratory')
        main['mainEntity'] = {'@id':orgid}
        main['hasPart'] = [{'@type':'WebPage','url':host+url(k),'name':ctx['primary'][k]} for k in ('research','impact')]
        org['knowsAbout']=[a['name'] for a in ctx['programmes']]
    elif key.startswith('themes/'):
        theme=ctx['themes'][key.split('/')[-1]]
        main.update({'@type':'CollectionPage','name':theme['name']+' · '+theme['question'],
                     'about':{'@type':'Thing','name':theme['name']},
                     'relatedLink':[host+url(r) for r,_ in theme['readings']]+[ctx['case_index'][theme['case']]['cite_url']]})
    elif key=='opendigger-2':
        main.update({'@type':'WebPage','mainEntity':{'@type':'CreativeWork','name':'OpenDigger 2.0',
                     'creativeWorkStatus':'Research proposal','url':uri,'inLanguage':main['inLanguage'],
                     'description':description}})
    elif key=='news':
        main.update({'@type':'CollectionPage','mainEntity':{'@type':'ItemList','itemListElement':[
            {'@type':'ListItem','position':i,'item':{'@type':'CreativeWork','name':item['title'],
             'url':item['cite_url'],'datePublished':item['published'],'inLanguage':main['inLanguage']}}
            for i,item in enumerate(data['news'],1)]}})
    elif key=='numbers':
        main.update({'@type':'CollectionPage','mainEntity':{'@type':'Dataset','name':main['name'],
                     'description':description, 'url':host+'/data/'+lang+'/numbers.json'}})
    elif key=='people':
        main.update({'@type':'CollectionPage','about':{'@id':orgid}})
    elif key=='neo-lab':
        main['mainEntity']={'@type':'Article', 'headline':ctx['declaration']['title']+' · '+ctx['T'][key],
            'datePublished':'2027-01-01', 'author':{'@id':orgid},'url':uri, 'inLanguage':main['inLanguage'],
            'abstract':description, 'hasPart':[{'@type':'WebPageElement','name':s['title'],'url':uri+'#'+s['id']}
                for s in ctx['declaration']['sections']]}
    elif key=='impact':
        entries=[]
        for case in data['impact']:
            article={'@type':'Article', '@id':case['cite_url'], 'url':case['cite_url'],
                     'headline':case['subject']+' · '+case['evidence'],
                     'description':case['observation']+' '+case['limit'],
                     'inLanguage':main['inLanguage'], 'dateModified':case['updated'],
                     'author':{'@id':orgid}, 'citation':[s['url'] for s in case['sources']]}
            entries.append({'@type':'ListItem','position':len(entries)+1,'item':article})
        main.update({'@type':'CollectionPage', 'name':ctx['t']('谁在我们的工作上继续创新？~Who builds on our work?'),
                     'mainEntity':{'@type':'ItemList','itemListElement':entries}})
    elif key in ('publications','learn'):
        entries=[]
        for record in data['publications' if key=='publications' else 'courses']:
            o={'@type':{'paper':'ScholarlyArticle','report':'Report','book':'Book'}.get(record.get('kind'),'Course'),
               'name':record['title'], 'description':record['description'], 'url':record['cite_url']}
            if key=='publications':
                o.update(url=record['source_url'], creativeWorkStatus=record['status'])
                if record['status']=='published': o['datePublished']=str(record['year'])
                o['relatedLink']=host+url('people#credit-'+record['id'])
                if record.get('doi'): o['identifier']='doi:'+record['doi']
            entries.append({'@type':'ListItem','position':len(entries)+1,'item':o})
        main.update({'@type':'CollectionPage','mainEntity':{'@type':'ItemList','itemListElement':entries}})
    if key in ('research','impact'):
        items=ctx['programmes'] if key=='research' else ctx['outcomes'].values()
        main['hasPart']=[{'@type':'WebPageElement','url':a['cite_url'],'name':a['name'],'description':a['intro']} for a in items]
    return {'@context':'https://schema.org','@graph':[org, main]}

class Reader(HTMLParser):
    """Extract primary, static text only. Do not execute scripts or fetch links."""
    def __init__(self, page_url):
        super().__init__()
        self.url = page_url
        self.main = False
        self.ignored = []
        self.text = []
        self.link = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag=='main':
            self.main=True
            return
        if not self.main: return
        if self.ignored:
            if tag==self.ignored[-1]: self.ignored.append(tag)
            return
        if tag in ('script','style','canvas','svg','button','noscript','select') or a.get('data-skip-md') is not None:
            self.ignored.append(tag)
            return
        if tag=='a':
            if 'stack' in a.get('class','').split():
                self.text.append('\n- ')
            self.link=urljoin(self.url,a['href'])
            self.text.append('[')
        elif tag in ('h1','h2','h3','h4'): self.text.append('\n\n'+'#'*int(tag[-1])+' ')
        elif tag=='div' and 'id' in a and a['id'] in ('undergraduate','graduate','experience','courses'):
            self.text.append('\n\n<'+self.url+'#'+a['id']+'>\n\n')
        elif tag=='blockquote': self.text.append('\n\n> ')
        elif tag in ('section','article') or tag=='details' and 'inquiry' in a.get('class','').split():
            self.text.append('\n\n')
            if a.get('id'): self.text.append('<'+self.url+'#'+a['id']+'>\n\n')
        elif tag=='li': self.text.append('\n- ')
        elif tag=='tr': self.text.append('\n| ')
        elif tag=='thead': self.headers = 0
        elif tag=='th': self.headers += 1
        elif tag in ('br','div','dd','dt','figcaption','summary'): self.text.append('\n')
        elif tag=='strong' and 'impact-subject' in a.get('class','').split(): self.text.append('\n\n### ')
        elif tag=='span' and 'case-lead' in a.get('class','').split(): self.text.append('\n\n')
        elif tag in ('small','b','span','strong','time','code'): self.text.append(' ')
        elif tag=='img': self.text.append(a.get('alt',''))

    def handle_endtag(self, tag):
        if tag=='main':
            self.main=False
        if not self.main: return
        if self.ignored:
            if self.ignored[-1]==tag: self.ignored.pop()
            return
        if tag=='a':
            self.text.append(']('+self.link+') ')
            self.link=None
        elif tag in ('td','th'): self.text.append(' | ')
        elif tag=='thead': self.text.append('\n|'+' --- |'*self.headers)
        elif tag in ('p','li','div','dd','dt','figcaption','summary','br','table'): self.text.append('\n')
        elif tag in ('h1','h2','h3','h4','section','article','blockquote'): self.text.append('\n\n')
        elif tag in ('small','b','span','strong','time','code'): self.text.append(' ')

    def handle_data(self, data):
        if self.main and not self.ignored:
            self.text.append(re.sub(r'\s+', ' ',data))

    def render(self, html):
        self.feed(html)
        self.close()
        text=re.sub(r' *\n *','\n',''.join(self.text))
        text=re.sub(r'\n\n(?=\| )', '\n', text)
        text=re.sub(r'\n{3,}', '\n\n', text)
        return re.sub(' +',' ',text).strip().replace('[ ', '[').replace(' ](', '](')


def export_page(html, address, lang, declaration_source=None):
    if declaration_source:
        text = re.sub(r'<!-- ([a-z-]+) -->', lambda m:'<'+address+'#'+m[1]+'>\n', declaration_source)
        text += ('\nX-lab 开放实验室  \n二〇二七年元旦' if lang=='zh'
                 else '\nX-lab Open Laboratory  \n1 January 2027')
    else:
        text = Reader(address).render(html)
    offset = text.index('# ')
    heading, body = text[offset:].split('\n',1)
    body = text[:offset] + body
    assert heading.startswith('# '), address
    citation = '引用地址' if lang=='zh' else 'Canonical page'
    return f'{heading}\n\n{citation} · <{address}>\n\n{body.strip()}\n'


def write_feeds(dest, host, editions, put):
    """Every relative folder under the homepage has an explicit, absolute permalink."""
    def dump(path, obj):
        put(dest/path,json.dumps(obj,ensure_ascii=False,indent=2))
    feed={'version':1, 'name':'X-lab Open Laboratory', 'url':host+'/', 'default_language':'en', 'editions':{}}
    for lang,edition in editions.items():
        zh = lang=='zh'
        root = 'zh/' if zh else 'en/'
        pages, records = edition['pages'], edition['records']
        links = {'strategy':edition['strategy'], 'pages':pages, 'collections':{},'full_text':host+'/'+root+'llms-full.txt'}
        links['numbers']=host+f'/data/{lang}/numbers.json'
        feed['editions'][lang]=links
        for name,entries in records.items():
            loc=f'data/{lang}/{name}.json'
            entry={'url':host+'/'+loc,'count':len(entries),'page':pages[PAGES_FOR[name]]['url']}
            if name in ('impact','news'): entry['feed_url']=host+f'/data/{lang}/{name}.atom'
            links['collections'][name]=entry
            dump(loc,dict(version=1,language=lang,collection=name,**entry,records=entries))
        put(dest/root/'llms-full.txt','\n---\n\n'.join(edition['texts']))
    put(dest/'llms-full.txt','\n---\n\n'.join(text for lang in ('en','zh') for text in editions[lang]['texts']))
    dump('data/index.json',feed)
    lines=['# X-lab Open Laboratory · X-lab 开放实验室','',
        '> X-lab studies open innovation. Research follows how ideas emerge, spread and accumulate. Impact documents how others apply the work. 研究方向与社会影响均提供中英文原始记录。','',
        'The 2027 declaration sets out ambitions and hypotheses, not a ranking or completed studies. Check status, edition and attribution before citing. Links to projects include work by collaborators. Historical directories are dated snapshots.','',
        '## Data and sources','',
        f'- [Index]({host}/data/index.json): Page URLs, alternate Markdown, SHA-256 digests and JSON collections by language.',
        f'- [Research]({host}/en/research/index.md) / [研究方向]({host}/research/index.md). [Impact]({host}/en/impact/index.md) / [社会影响]({host}/impact/index.md).',
        f'- [Research & impact map]({host}/data/en/strategy.json) / [研究与影响索引]({host}/data/zh/strategy.json). The mission is aspirational. Resolve research agenda IDs in research.json and selected case IDs in impact.json. Connections are editorial, not claims of causation.',
        f'- [Themes]({host}/data/en/themes.json) / [研究主题]({host}/data/zh/themes.json). Follow record_ids by collection. Each record may appear under several themes. Count distinct IDs within each collection. OpenDigger 2.0 describes proposed research.',
        f'- [Publications in English]({host}/data/en/publications.json) / [中文]({host}/data/zh/publications.json): Titles, contributors, status, DOI and source materials. ModelRank paper and illustration use distinct samples.',
        f'- [Impact in English]({host}/data/en/impact.json) / [中文]({host}/data/zh/impact.json). Cite each dated observation with its limit and original sources. Records are cases, not a count of adopters.',
        f'- [News]({host}/data/en/news.json) / [新闻与活动]({host}/data/zh/news.json) · [Atom EN]({host}/data/en/news.atom) / [Atom 中文]({host}/data/zh/news.atom). Keep event date and publication date distinct.',
        f'- [Numbers]({host}/data/en/numbers.json) / [数说 X-lab]({host}/data/zh/numbers.json). Each series has its own cutoff and scope. web_views holds website counts from visible main-site pages. Use sources.web_views for the latest summary. Read as_of and windows (7/28 UTC calendar days). Missing groups and null totals are unavailable or suppressed below 10. Never infer individuals or all agent requests. The separate traffic field is reserved for reviewed legacy imports.',
        f'- [Bibliography]({host}/data/en/papers.bib): BibTeX for papers only. Review drafts and research agendas are listed separately.',
        f'- [引用说明]({host}/agents/index.md): 论文、报告和数据样本的引用边界。',
        f'- [Citation guide]({host}/en/agents/index.md): Distinguish published research, drafts, proposed studies and archive samples.']
    for lang,edition in editions.items():
        lines.extend(['','## '+('中文' if lang=='zh' else 'English'),''])
        for key in edition['pages']:
            if key=='agents': continue
            p=edition['pages'][key]
            lines.append(f"- [{p['title']}]({p['markdown']}): {p['description']}")
    lines.extend(['','## Optional','', f'- [English pages]({host}/en/llms-full.txt)',f'- [中文正文合集]({host}/zh/llms-full.txt)',f'- [Both languages]({host}/llms-full.txt)'])
    put(dest/'llms.txt','\n'.join(lines))
    put(dest/'robots.txt',f'Sitemap: {host}/sitemap.xml')
