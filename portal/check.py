"""Check the generated site and its local routes using the Python standard library."""
import json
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
        self.path=path
        self.feed(path.read_text(encoding='utf-8'))
        self.close()
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:
            assert a['id'] not in self.ids,(self.path,a['id'])
            self.ids.add(a['id'])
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
        home=SITE/('en' if lang=='en' else '')/'index.html'
        # Public bookmarks for resources moved out of these former card collections.
        assert 'item-library' in pages[home].ids
        assert 'item-standards' in pages[home.parent/'archive'/'index.html'].ids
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
    for family in ['people','will','learn','impact','about','research','publications','stories','decade']:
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
    print(f'{len(locs)} canonical pages, {len(pages)} HTML files, {total} internal references OK')

if __name__=='__main__':
    validate()
