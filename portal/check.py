"""Check the generated site and its local routes using the Python standard library."""
import json
import hashlib
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
import xml.etree.ElementTree as ET

SITE=Path(__file__).resolve().parents[1]/'site'

class Page(HTMLParser):
    def __init__(self,path):
        super().__init__()
        self.ids=set()
        self.urls=[]
        self.points={}
        self.edges=[]
        self.path=path
        self.feed(path.read_text(encoding='utf-8'))
        self.close()
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:
            assert a['id'] not in self.ids,(self.path,a['id'])
            self.ids.add(a['id'])
        if tag=='a' and 'point' in a.get('class','').split():
            assert a['data-key'] not in self.points
            self.points[a['data-key']]=a['href']
        if tag=='path' and 'data-from' in a:
            self.edges.append(tuple(sorted((a['data-from'],a['data-to']))))
        for k in ['src','href']:
            if k in a: self.urls.append(a[k])

def check_figure():
    source=(SITE/'assets/lineage-data.js').read_text(encoding='utf-8')
    fig=json.loads(source.removeprefix('window.XLAB_FIGURE=').strip().removesuffix(';'))
    assert len(fig['nodes'])==5777*6 and len(fig['edges'])==5111*8
    out=[set() for _ in range(5777)]
    for i in range(0,len(fig['edges']),8):
        chunk=fig['edges'][i:i+8]
        a,b=int(chunk[:4],16),int(chunk[4:],16)
        assert 0<=a<len(out) and 0<=b<len(out) and a!=b and b not in out[a]
        out[a].add(b)
    for i,name,n,total,component,radius in fig['hubs']:
        seen={i}
        pending=[i]
        for x in pending:
            for y in out[x]-seen:
                pending.append(y)
                seen.add(y)
        assert n==len(out[i]) and total==len(seen)-1 and total<component,name

def directory_names():
    """Personal names on the public site belong to the People directory."""
    data=Path(__file__).parent/'data'
    def rows(source):
        for row in (data/source).read_text(encoding='utf-8').splitlines():
            if row and not row.startswith('#'):
                yield row.split('|')
    names={'王伟','Wei Wang','Wang Wei'}
    for r in rows('paths.psv'):
        names.update(r[3].split('~'))
    for r in rows('activities.psv'):
        names.update(r[0].split(' · '))
    for r in rows('publications.psv'):
        if r[1]=='paper':
            names.update(re.split(' · |~',r[5]))
    return {n.strip() for n in names if len(n.strip())>1}

def check_exports(pages, locs):
    """Validate the resources a non-JavaScript client can follow and cite."""
    host='https://www.x-lab.info'
    def resolve(address):
        assert address.startswith(host+'/'),address
        dest=SITE/urlsplit(address).path.lstrip('/')
        if dest.is_dir():
            dest/='index.html'
        assert dest.is_file(),address
        anchor=urlsplit(address).fragment
        if anchor:
            assert anchor in pages[dest].ids,address
        return dest

    def read(address):
        return resolve(address).read_text(encoding='utf-8')

    guide=read(host+'/llms.txt')
    index=json.loads(read(host+'/data/index.json'))
    assert index['version']==1 and index['url']==host+'/'
    assert set(index['editions'])=={'zh','en'}
    assert index['default_language']=='en'
    en=index['editions']['en']
    zh=index['editions']['zh']
    assert en['pages'].keys()==zh['pages'].keys()
    assert en['pages']['home']['url']==host+'/' and zh['pages']['home']['url']==host+'/zh/'
    assert read(host+'/en/')==read(host+'/')
    assert read(host+'/en/index.md')==read(host+'/index.md')
    both=read(host+'/llms-full.txt')
    assert both.startswith(read(en['full_text']).rstrip()) and both.rstrip().endswith(read(zh['full_text']).rstrip())
    assert host+'/data/index.json' in guide
    seen=set()
    names=directory_names()
    keys={}
    for lang,edition in index['editions'].items():
        full=read(edition['full_text'])
        assert edition['full_text'] in guide
        for key,entry in edition['pages'].items():
            uri=entry['url']
            seen.add(uri)
            content=read(uri)
            assert f'rel="canonical" href="{uri}"' in content
            language='zh-CN' if lang=='zh' else 'en'
            assert content.count('/assets/count.js?')==1
            assert f'<html lang="{language}">' in content
            cover=content.split('property="og:image" content="',1)[1].split('"',1)[0]
            stem='anniversary' if key=='neo-lab' else 'impact' if key=='impact' else 'xlab'
            assert resolve(cover).name==f'{stem}-{lang}.jpg'
            for code,version in [('x-default',en),('en',en),('zh-CN',zh)]:
                other=version['pages'][key]['url']
                assert f'hreflang="{code}" href="{other}"' in content,(code,uri)
            graph=json.loads(content.split('<script type="application/ld+json">',1)[1].split('</script>',1)[0])['@graph']
            assert graph[0]['@type']=='ResearchOrganization' and graph[1]['url']==uri
            assert graph[1]['description']==entry['description']
            md=read(entry['markdown'])
            assert entry['markdown'] in guide and entry['markdown'] in content
            assert md.startswith('# ') and uri in md and md.strip() in full
            assert hashlib.sha256(md.encode('utf-8')).hexdigest()==entry['sha256'],uri
            # Check rendered prose separately from scholarly bylines in JSON and BibTeX.
            portraits=('neo-campus.webp','campus-flowers.webp','campus-sun.webp')
            if key=='people':
                assert {'person','service','photo','will','credit-modelrank'}<=pages[resolve(uri)].ids
                assert all(asset in content for asset in portraits)
            else:
                assert not any(asset in content for asset in portraits),uri
                prose=re.sub(r'<[^>]+>', ' ', content.split('<body',1)[1])
                misplaced=sorted(n for n in names if n in prose)
                assert not misplaced,(uri,misplaced)
            if key in ('neo-lab','home'):
                assert 'neo-night.webp' in content
                assert ('开源点亮未来' if lang=='zh' else 'Open Source Lights the Future') in content
            if key=='home':
                assert ('立足中国，走向全球' if lang=='zh' else 'Rooted in China. Open to the world.') in content
            if key in ('home','neo-lab','about'):
                assert 'Shanghai' not in entry['description'] and '上海' not in entry['description']
            if key=='neo-lab':
                article=graph[1]['mainEntity']
                assert article['@type']=='Article' and len(article['hasPart'])==6
                for section in article['hasPart']:
                    assert resolve(section['url'])==resolve(uri) and section['url'] in md
            nav=content.split('<nav id="nav"',1)[1].split('</nav>',1)[0]
            assert nav.count('<a ')==4 and all('href="'+urlsplit(edition['pages'][k]['url']).path+'"' in nav for k in ('research','impact','about','join'))
            assert edition['strategy'] in content
            if key in ('home','research') or key.startswith('themes/'):
                assert '<canvas' not in content and not pages[resolve(uri)].points
            if key=='home':
                assert all('/assets/innovation-'+mode+'.svg' in content for mode in ('dark','light'))
                assert content.count('class="path-entry"')==6 and 'data-direction=' not in content
                assert {'plate','work','community','home-impact','threads','item-shui','item-library','item-digger','item-dipper'}<=pages[resolve(uri)].ids
            if key.startswith('themes/'):
                assert '/assets/x-dark.svg' in content and '/assets/x-light.svg' in content
            if key=='research' or key.startswith('themes/'):
                assert content.count('data-direction=')==4
                for theme in ('ai','open-source','data','public-knowledge'):
                    link=urlsplit(edition['pages']['themes/'+theme]['url']).path
                    assert f'href="{link}"' in content and f'data-direction="{theme}"' in content
            if key=='atlas':
                assert '<canvas' not in content
                assert '/assets/engraving.svg' in content
                plate=pages[resolve(uri)]
                projects=json.loads(read(edition['collections']['projects']['url']))['records']
                atlas=urlsplit(edition['pages']['atlas']['url']).path
                assert plate.points=={r['id']:atlas+'#'+r['id'] for r in projects},uri
                expected={tuple(sorted((r['id'],edge['id']))) for r in projects for edge in r['connections']}
                assert set(plate.edges)==expected and len(plate.edges)==len(expected),uri
        ids={}
        for name,info in edition['collections'].items():
            collection=json.loads(read(info['url']))
            assert collection['language']==lang and collection['collection']==name
            assert info['url'] in read(info['page'])
            entries={r['id']:r for r in collection['records']}
            assert len(entries)==len(collection['records'])==info['count']==collection['count']
            ids[name]=set(entries)
            for rec in entries.values():
                assert rec['cite_url'].startswith(host+'/') and '#' in rec['cite_url']
                resolve(rec['cite_url'])
                if 'source_url' in rec:
                    assert rec['source_url'].startswith('https://'),rec
                if 'doi' in rec:
                    assert rec['doi'].startswith('10.') and '/' in rec['doi']
                    if 'doi.org/' in rec['source_url']:
                        assert rec['source_url']=='https://doi.org/'+rec['doi']
                if name=='publications':
                    resolve(rec['credit_url'])
                    assert urlsplit(rec['credit_url']).fragment in pages[resolve(rec['credit_url'])].ids
                if rec.get('kind')=='paper':
                    bib=read(rec['bibtex_url'])
                    assert rec['title'] in bib and rec['source_url'] in bib
                    assert ' and '.join(rec['authors']) in bib
                    assert bib.strip() in read(host+'/data/'+lang+'/papers.bib')
                    if 'doi' in rec: assert rec['doi'] in bib
                else:
                    assert 'bibtex_url' not in rec
                if name=='impact':
                    html=read(info['page'])
                    assert rec['source_url']==rec['sources'][0]['url']
                    assert rec['limit'] and rec['observation'] and rec['reviewed']>=rec['updated']
                    assert all(s['url'] in read(info['page']+'index.md') for s in rec['sources'])
                    assert rec['cite_url'] in read(info['page']+'index.md')
                    assert rec['cite_url'] in html
                    resolve(rec['related_url'])
                if name=='research':
                    assert rec['status']=='research_agenda'
                if name=='projects':
                    assert rec['scope'] in ('archive','current')
            if name=='impact':
                feed=ET.fromstring(read(info['feed_url']))
                assert [e.text for e in feed.findall('{*}entry/{*}id')]==[
                    r['cite_url'] for r in sorted(entries.values(),key=lambda x:x['updated'],reverse=True)]
                assert info['url'] in guide and info['feed_url'] in read(info['page'])
                assert {'public','industry','standards','collaborations','programmes'}<=pages[resolve(info['page'])].ids
            if name=='publications':
                papers=[r for r in entries.values() if r.get('kind')=='paper']
                collection=read(host+'/data/'+lang+'/papers.bib')
                assert len({r['bibtex_url'] for r in papers})==len(papers)
                assert sum(s.startswith('@') for s in collection.splitlines())==len(papers)
                model=entries['modelrank']
                sample=model['illustration']
                assert model['study']['models']==721364 and model['study']['months']==20
                assert sample['part_of_study'] is False and sample['model_versions']==5777
                assert sample['direct_derivations']==5111 and sample['snapshot_date']=='2026-10-16'
                resolve(sample['source_url'])
                assert '721,364' in model['description']
                assert '5,777' in read(edition['pages']['lineage']['markdown'])
                assert entries['cosd26']['status']=='review_draft'
        assert set(ids)=={'publications','projects','news','courses','research','impact','themes'}
        assert ids['themes']=={'ai','open-source','data','public-knowledge'}
        table={name:json.loads(read(info['url']))['records'] for name,info in edition['collections'].items()}
        structure=json.loads(read(edition['strategy']))
        assert structure['language']==lang and edition['strategy'] in guide
        cover=read(edition['pages']['home']['markdown'])
        assert structure['mission'] in cover
        for hub in ('research','impact'):
            rows=structure[hub]
            assert len(rows)==3 and len({r['id'] for r in rows})==3
            cases={r['id']:r for r in table[hub]}
            counterpart='impact' if hub=='research' else 'research'
            for row in rows:
                resolve(row['cite_url'])
                assert row['cite_url'] in cover and row['name'] in cover
                doc=read(edition['pages'][hub]['markdown'])
                assert row['cite_url'] in doc
                for ref in row['links']: resolve(ref['url'])
                for key in row.get('agenda',row.get('cases')):
                    record=cases[key]
                    assert record['cite_url'] in doc
                    if hub=='research': assert record['programme']==row['id']
                    else: assert row['id'] in record['impact_areas']
                for key in row.get('connections',row.get('research_ids')):
                    target=next(x for x in structure[counterpart] if x['id']==key)
                    assert target['cite_url'] in doc
        for theme in table.pop('themes'):
            assert theme['roadmap']['status']=='proposal'
            for dest in (theme['roadmap']['url'],theme['profile_url'],theme['story_url'],theme['related_theme_url']):
                resolve(dest)
            assert set(theme['record_ids'])==set(table)
            for group,rows in table.items():
                assert all(set(r['themes']) and set(r['themes'])<=ids['themes'] for r in rows)
                assert theme['record_ids'][group]==[r['id'] for r in rows if theme['id'] in r['themes']]
        # Each headline is present without JS. Atom IDs must still resolve after edits.
        news=table['news']
        assert news==sorted(news,key=lambda r:r['date'],reverse=True)
        atom=ET.fromstring(read(edition['collections']['news']['feed_url']))
        assert [n.text for n in atom.findall('{*}entry/{*}id')]==[
            r['cite_url'] for r in sorted(news,key=lambda r:r['published'],reverse=True)]
        for r in news:
            assert r['cite_url'] in read(edition['pages']['news']['markdown'])
        board=json.loads(read(edition['numbers']))
        assert board['language']==lang and board['page']==edition['pages']['numbers']['url']
        for group in ('publications','projects','courses','news','impact'):
            selected=sum(1 for r in table[group] if group!='projects' or r['scope']=='current')
            assert board['counts'][group]==selected
        calendar=board['activity_calendar']
        assert sum(board['news_by_iso_week'].values())==sum(board['news_by_year_month'].values())==len(news)
        for year,address in board['annual_records'].items():
            summary=read(address)
            assert all(r['cite_url'] in summary for r in news if r['date'].startswith(year))
        assert calendar['total']==sum(calendar['months']) and len(calendar['months'])==12
        for metric in board['od']['series'].values():
            assert metric['last']==max(metric['values']) and all(v>=0 for v in metric['values'].values())
        assert 'simulated' not in board and 'drafts' not in board
        import traffic
        assert board['sources']['web_views']==traffic.FEED
        if board['web_views'] is not None:
            traffic.checked(board['web_views'])
        if board['traffic'] is not None:
            assert all(r['count']>=10 for r in board['traffic'])
        keys[lang]=ids
    assert keys['zh']==keys['en']
    for hub in ('research','impact'):
        routes = [[r['id'] for r in json.loads(read(e['strategy']))[hub]] for e in (zh,en)]
        assert routes[0]==routes[1]
    assert set(locs)==seen
    print(f"{len(seen)} Markdown and JSON-LD pages, {len(keys['zh'])} bilingual collections, "
          f"{sum(len(v) for v in keys['zh'].values())} aligned records per language OK")


def validate():
    check_figure()
    assert (SITE/'.nojekyll').is_file()
    assert (SITE/'CNAME').read_text().strip()=='www.x-lab.info'
    pages={p:Page(p) for p in SITE.rglob('*.html')}
    indexes={}
    for lang in ['zh','en']:
        text=(SITE/'assets'/('index-'+lang+'.js')).read_text(encoding='utf-8')
        data=json.loads(text.removeprefix('window.LAB=').strip().removesuffix(';'))
        indexes[lang]=data['nodes']
        home=SITE/('' if lang=='en' else 'zh')/'index.html'
        deep_root=SITE/('en' if lang=='en' else '')
        # Public bookmarks for resources moved out of these former card collections.
        assert 'item-library' in pages[home].ids
        assert 'item-standards' in pages[deep_root/'archive'/'index.html'].ids
        pages[home].urls.extend(item[2] for item in data['index'])
        for key,node in data['nodes'].items():
            pages[home].urls.append(node['link'])
            references=[u for u,caption in node['related'] if caption]
            assert len(references)==len(set(references))==len(node['related']),key
            pages[home].urls.extend(references)
            peers=[target for target,label in node['edges']]
            assert peers and key not in peers and len(peers)==len(set(peers)),key
    assert indexes['zh'].keys()==indexes['en'].keys()
    for name in indexes['zh']:
        assert indexes['zh'][name]['scope']==indexes['en'][name]['scope']
        refs=[u for u,_ in indexes['zh'][name]['related']]
        assert ['/en'+u for u in refs]==[u for u,_ in indexes['en'][name]['related']]
    for family in ['people','learn','impact','about','research','publications','stories','decade']:
        assert pages[SITE/family/'index.html'].ids == pages[SITE/'en'/family/'index.html'].ids, family
    total=0
    for path,page in pages.items():
        for u in page.urls:
            url=urlsplit(u)
            if url.scheme or url.netloc:
                assert url.scheme in ('https','mailto'),(path,u)
                continue
            dest=path if not url.path else SITE/unquote(url.path).lstrip('/')
            if dest.is_dir(): dest/='index.html'
            assert dest.is_file(),(path,u)
            if url.fragment:
                options=pages[dest].ids.union(indexes['zh']) if dest.parent.name=='atlas' else pages[dest].ids
                assert unquote(url.fragment) in options,(path,u)
            total+=1
    locs=[node.text for node in ET.parse(SITE/'sitemap.xml').iterfind('.//{*}loc')]
    assert len(set(locs))==len(locs) and locs
    for u in locs:
        assert u.startswith('https://www.x-lab.info/') and SITE/urlsplit(u).path.lstrip('/')/'index.html' in pages,u
    check_exports(pages,locs)
    print(f'{len(locs)} canonical pages, {len(pages)} HTML files, {total} internal references OK')

if __name__=='__main__':
    validate()
