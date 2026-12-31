"""Build two independent static editions. Both MkDocs and local preview use this module."""
import json, pathlib, shutil, hashlib
from datetime import datetime, timezone, timedelta
from jinja2 import Environment, FileSystemLoader, StrictUndefined, select_autoescape
ROOT=pathlib.Path(__file__).resolve().parent
HOST="https://www.x-lab.info"
GH="https://github.com/X-lab2017"
PAGES={
 'home':'首页~Home','research':'科学研究~Research','projects':'开源项目~Projects','insights':'报告与洞察~Insights',
 'learn':'教育与知识~Education','people':'成员与校友~People','about':'关于我们~About','join':'参与共建~Join us',
 'decade':'十年历程~Our first decade','news':'实验室动态~News','atlas':'创新星图~Innovation atlas',
 'numbers':'数说 X-lab~X-lab in numbers','stories':'从想法到影响~From idea to impact','404':'页面未找到~Page not found'}
GROUPS=['开放数据~Open data','科学研究~Research','工具与平台~Tools','报告与标准~Reports & standards','教育与知识~Education','社会与未来~Society']
LEGACY={'Home':'home','Home/about':'about','Home/news/news':'news','Home/events/events':'news','Achievements/achievements':'stories','Achievements/industrial_impact/industrial_impact':'stories','Achievements/publications/publications':'research','Members/members':'people','Project&Governance/projects/projects':'projects','Project&Governance/governance/standards':'insights#standards','Project&Governance/projects/opendigger README':'atlas#digger','Project&Governance/projects/hypercrx README':'atlas#crx'}
def rows(name):
    return [line.split('|') for line in (ROOT/'data'/(name+'.psv')).read_text(encoding='utf-8').splitlines() if line and not line.startswith('#')]
def put(file,body):
    file.parent.mkdir(parents=True,exist_ok=True)
    file.write_text(body.strip()+'\n',encoding='utf8')
def alias(path,target):
    put(path,'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>X-lab AI</title><link rel="canonical" href="'+HOST+target+'"><meta http-equiv="refresh" content="0;url='+target+'"><a href="'+target+'">前往 X-lab AI · Continue</a></html>')
def build(dest):
    env=Environment(loader=FileSystemLoader(ROOT/'theme'),autoescape=select_autoescape(['html']),undefined=StrictUndefined)
    env.filters['comma']=lambda i:format(i,',')
    stats=json.loads((ROOT/'activity.json').read_text(encoding='utf-8'))
    cutoff=datetime.fromisoformat(stats['until'].replace('Z','+00:00'))
    stamp=cutoff.astimezone(timezone(timedelta(hours=8))).strftime('%Y 年 %m 月 %d 日 %H:%M（北京时间）~') + cutoff.strftime('%d %b %Y, %H:%M UTC')
    ver=hashlib.sha256(b''.join(x.read_bytes() for x in sorted((ROOT.parent/'web/assets').glob('*.*'))+sorted((ROOT/'data').glob('*'))+sorted((ROOT/'theme').glob('*.html'))+[ROOT/'activity.json',ROOT/'build.py'])).hexdigest()[:10]
    people=[]
    for section in (ROOT/'data/roster.txt').read_text(encoding='utf-8').strip().split('## ')[1:]:
        key,*names=section.splitlines()
        people.append([key,[n.strip().split(' ')[0] for n in names if n.strip()] if key!='Alumni' else [name for n in names for name in n.split('：')[-1].split()]])
    urls=[]
    for lang in ['zh','en']:
        en=lang=='en'
        def t(s):
            a=s.split('~')
            return a[-1] if en else a[0]
        def url(key,other=False):
            k,sep,h=key.partition('#')
            assert k in PAGES,k
            return ('/en/' if en!=other else '/')+('' if k=='home' else k+'/')+sep+h
        titles={k:t(v) for k,v in PAGES.items()}
        groups=list(map(t,GROUPS))
        def items(name):
            return [[t(f) for f in row] for row in rows(name)]
        data={}
        for i,g,name,status,desc,link,repo in items('catalog'):
            assert i not in data and link.startswith('https://')
            data[i]=dict(id=i,g=int(g),name=name,status=status,desc=desc,link=link,repo=(GH+'/'+repo if repo else ''),edges=[])
        for a,b,label in items('links'):
            data[a]['edges'].append([b,label]);data[b]['edges'].append([a,label])
        assert all(node['edges'] for node in data.values())
        history=items('history');news=items('news')
        guided=items('answers'); stories=items('stories');activity=items('activities')
        def target(key):
            return key if key.startswith(('https://','mailto:')) else url(key)
        def local(a):
            return '/assets/'+a+'?v='+ver
        args=dict(url=url,t=t,lang=lang,en=en,T=titles,home=HOST,gh=GH,groups=groups,items=data,history=history,news=news,stats=stats,stamp=t(stamp),
                  roster=people,activity=activity,stories=stories,version=ver,asset=local,target=target,links=items('links'))
        index=[]
        def index_item(name,desc,to,kind,extra=''):
            index.append([name,desc,target(to),kind,extra])
        for title,answer,to,keywords in guided: index_item(title,answer,to,t('常见问题~Guide'),keywords)
        for key in list(titles)[1:-1]: index_item(titles[key],t('进入实验室栏目~Browse this section'),key,t('栏目~Section'),PAGES[key])
        for node in data.values(): index_item(node['name'],node['desc'],'atlas#'+node['id'],groups[node['g']],node['status']+' '+node['id']+' '+node['repo'])
        for year,title,desc,link,key in history: index_item(title,desc,'decade#y'+year,year)
        for ident,title,question,body,chain,ref,refname in stories: index_item(title,question,'stories#'+ident,titles['stories'],body)
        for name,project,source in activity: index_item(name,project,source,t('交流档案~Seminar archive'))
        for kind,names in people:
            for name in names: index_item(name,t('2024 年官网名录~2024 directory'),'people#directory',titles['people'],kind)
        for date,name,node in news: index_item(name,date,data[node]['link'],titles['news'])
        payload=json.dumps(dict(index=index,nodes=data,groups=groups),ensure_ascii=False,separators=(',',':'))
        put(dest/'assets'/('index-'+lang+'.js'),'window.LAB='+payload+';')
        for key in PAGES:
            if key=='404' and en: continue
            path='404.html' if key=='404' else url(key).strip('/')+'/index.html'
            file=dest/path.lstrip('/')
            body=env.get_template('page.html').render(**args,key=key)
            put(file,body)
            if key!='404':
                urls.append(HOST+url(key))
                if not en: alias(dest/'zh'/path.lstrip('/'),url(key))
        for old,key in LEGACY.items():
            alias(dest/('' if en else 'zh')/old/'index.html',url(key))
    old_blog='Using knowledge units of programming languages to_recommend reviewers for pull requests_ an empirical study'
    for prefix in ['','zh']:
        alias(dest/prefix/'Members/blog'/old_blog/'index.html','/research/#archive' if prefix else '/en/research/#archive')
    put(dest/'sitemap.xml','<?xml version="1.0" encoding="utf-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join('<url><loc>'+u+'</loc></url>\n' for u in urls)+'</urlset>')
    (dest/'sitemap.xml.gz').unlink(missing_ok=True)
    (dest/'.nojekyll').touch()
    assert (dest/'CNAME').read_text(encoding='utf-8').strip()=='www.x-lab.info'
def on_post_build(config,**kwargs):
    build(pathlib.Path(config['site_dir']))
if __name__=='__main__':
    out=ROOT.parent/'site'
    shutil.copytree(ROOT.parent/'web',out,dirs_exist_ok=True)
    build(out)
