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

def validate():
    assert (SITE/'.nojekyll').is_file()
    assert (SITE/'CNAME').read_text().strip()=='www.x-lab.info'
    pages={p:Page(p) for p in SITE.rglob('*.html')}
    indexes={}
    for lang in ['zh','en']:
        text=(SITE/'assets'/('index-'+lang+'.js')).read_text(encoding='utf-8')
        data=json.loads(text.removeprefix('window.LAB=').strip().removesuffix(';'))
        indexes[lang]=data['nodes']
        home=SITE/('en' if lang=='en' else '')/'index.html'
        pages[home].urls.extend(item[2] for item in data['index'])
        for key,node in data['nodes'].items():
            peers=[target for target,label in node['edges']]
            assert peers and key not in peers and len(peers)==len(set(peers)),key
    assert indexes['zh'].keys()==indexes['en'].keys()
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
