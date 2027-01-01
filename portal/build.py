"""Build two independent static editions. Both MkDocs and local preview use this module."""
import json, pathlib, shutil, hashlib
from datetime import datetime, timezone, timedelta
if __package__ == 'portal':
    from . import siteexports as exports, plates, impact, themes, bulletin, strategy
else:
    import siteexports as exports, plates, impact, themes, bulletin, strategy
from jinja2 import Environment, FileSystemLoader, StrictUndefined, select_autoescape
ROOT=pathlib.Path(__file__).resolve().parent
HOST="https://www.x-lab.info"
GH="https://github.com/X-lab2017"
PAGES={
 'home':'首页~Home','research':'研究方向~Research','publications':'学术成果~Publications','projects':'数据与项目~Projects','insights':'报告与洞察~Insights',
 'learn':'人才培养~Education','people':'师生与校友~People','impact':'社会影响~Impact','about':'实验室~Lab','join':'参与合作~Collaborate',
 'lineage':'开放模型派生网络~Model derivation network','archive':'研究档案~Research archive',
 'decade':'十年历程~Our first decade','news':'新闻与活动~News & Events','atlas':'研究图谱~Research atlas',
 'numbers':'数说 X-lab~X-lab in Numbers','stories':'实验室故事~Lab stories','neo-lab':'十周年宣言~Anniversary declaration','agents':'Agent 访问指南~Agent guide',
 **themes.TITLES, 'opendigger-2':'OpenDigger 2.0','404':'页面未找到~Page not found'}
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
    plates.write(dest,put)
    env=Environment(loader=FileSystemLoader(ROOT/'theme'),autoescape=select_autoescape(['html']),undefined=StrictUndefined)
    env.filters['comma']=lambda i:format(i,',')
    stats=json.loads((ROOT/'activity.json').read_text(encoding='utf-8'))
    cutoff=datetime.fromisoformat(stats['until'].replace('Z','+00:00'))
    stamp=cutoff.astimezone(timezone(timedelta(hours=8))).strftime('%Y 年 %m 月 %d 日 %H:%M（北京时间）~') + cutoff.strftime('%d %b %Y, %H:%M UTC')
    ver=hashlib.sha256(b''.join(x.read_bytes() for x in sorted((ROOT.parent/'web/assets').glob('*.*'))+sorted((ROOT/'data').glob('*'))+sorted((ROOT/'theme').glob('*.html'))+[ROOT/'activity.json',ROOT/'build.py',ROOT/'siteexports.py',ROOT/'plates.py',ROOT/'impact.py',ROOT/'themes.py',ROOT/'strategy.py',ROOT/'bulletin.py',ROOT/'traffic.py'])).hexdigest()[:10]
    people=[]
    for section in (ROOT/'data/roster.txt').read_text(encoding='utf-8').strip().split('## ')[1:]:
        key,*names=section.splitlines()
        people.append([key,[n.strip().split(' ')[0] for n in names if n.strip()] if key!='Alumni' else [name for n in names for name in n.split('：')[-1].split()]])
    snapshot=json.loads((ROOT/'data/repos.json').read_text(encoding='utf-8'))
    inventory=snapshot['repositories']
    independent=[o for o in inventory if not o.get('archived') and not o.get('fork')]
    by_name={o['repo']:o for o in inventory}
    assert len(inventory)==len(by_name) and all(not e.get('private',False) for e in inventory)
    cohorts={}
    for item in independent:
        cohorts.setdefault(item['created'][:4],[]).append(item)
    figure=json.loads((ROOT.parent/'web/assets/lineage-data.js').read_text().strip().split('=',1)[1].rstrip(';'))
    assert [a[2] for a in figure['hubs']]==[227,123,118,94,81,66]
    urls=[]
    editions={}
    cases = impact.read_cases()
    for lang in ['en','zh']:
        en=lang=='en'
        def t(s):
            a=s.split('~')
            return a[-1] if en else a[0]
        def url(key,other=False):
            k,sep,h=key.partition('#')
            assert k in PAGES,k
            # Serve English at / and keep both historical sets of deep links.
            if k=='home':
                return ('/' if en!=other else '/zh/')+sep+h
            return ('/en/' if en!=other else '/')+k+'/'+sep+h
        titles={k:t(v) for k,v in PAGES.items()}
        groups=list(map(t,GROUPS))
        def items(name):
            return [[t(f) for f in row] for row in rows(name)]
        data={}
        for i,g,name,status,desc,link,repo,scope in items('catalog'):
            assert i not in data and scope in ('current','archive')
            if link.startswith('@'): link=url(link[1:])
            path=('https://github.com/'+repo if '/' in repo else GH+'/'+repo) if repo else ''
            if scope=='archive':status=t('档案 · ~Archive · ')+status
            assert link.startswith(('https://','/'))
            data[i]=dict(id=i,g=int(g),name=name,status=status,desc=desc,link=link,repo=path,scope=scope,edges=[])
        for a,b,label in items('links'):
            data[a]['edges'].append([b,label]);data[b]['edges'].append([a,label])
        assert all(node['edges'] for node in data.values())
        history=items('history')
        news=bulletin.entries(rows('news'), t, url, data, HOST)
        summaries=dict(items('summaries'))
        summaries.update({('themes/'+d['id']):t(d['intro']) for d in themes.RAW})
        assert summaries.keys()==titles.keys()
        manifesto=exports.declaration((ROOT/'data'/f'neo-lab.{lang}.md').read_text(encoding='utf-8'),HOST)
        guided=items('answers'); stories=items('stories');activity=items('activities')
        agenda=[dict(id=i,topic=s,q=q,reason=why,how=how,plan=plan,ids=ch.split(),url=link,act=act) for i,s,q,why,how,plan,ch,link,act in items('agenda')]
        pubs={i:dict(id=i,kind=k,year=year,journal=j,title=title,authors=names,summary=ab,url=first,second=second,label=label) for i,k,year,j,title,names,ab,first,second,label in items('publications')}
        courses=items('courses')
        paths=items('paths')
        names_zh={row[0]:row[3].split('~')[0] for row in rows('paths')}
        readings=items('readings')
        projects=items('projects')
        service=items('service')
        levels={id:t(label) for id,label in [('ug','本科~Undergraduate'),('grad','研究生~Graduate'),('msc','硕士~Master’s'),('phd','博士~PhD'),('eng','工程博士~Engineering doctorate')]}
        assert len({c[0] for c in courses})==len(courses) and len({s[0] for s in paths})==len(paths)
        assert all(c[1] in levels for c in courses) and all(c[2] in levels for c in paths)
        for ids,reference,label in items('connections'):
            for node in ids.split():
                data[node].setdefault('related',[]).append([url(reference),label])
        for node in data.values():
            node.setdefault('related',[])
        labels={k:t(v) for k,v in [('book','著作~Books'),('report','报告~Reports'),('paper','论文~Papers')]}
        current=[node['id'] for node in data.values() if node['scope']=='current']
        archive=[i for i in data if i not in current]
        def target(key):
            return key if key.startswith(('https://','mailto:','/')) else url(key)
        def local(a):
            return '/assets/'+a+'?v='+ver
        args=dict(copyright_year=history[-1][0],courses=courses,paths=paths,levels=levels,readings=readings,projects=projects,service=service,url=url,t=t,lang=lang,en=en,T=titles,home=HOST,gh=GH,groups=groups,items=data,history=history,news=news,stats=stats,stamp=t(stamp),
                  hubs=figure['hubs'],pubs=pubs,agenda=agenda,labels=labels,current=current,archive=archive,repo_info=by_name,inventory=inventory,cohorts=cohorts,independent=independent,
                  roster=people,activity=activity,stories=stories,version=ver,asset=local,target=target,links=items('links'))
        args.update(topics=exports.TOPICS,declaration=manifesto,names_zh=names_zh)
        args.update(impact.edition(cases, lang, t, url, HOST))
        args.update(themes.edition(args, {r[-1]:r[2] for r in rows('news')}))
        records=exports.records(args)
        themes.connect(args, records)
        strategy_link=strategy.edition(args, records, dest, put)
        impact.feed(dest, HOST, lang, records['impact'], put)
        bulletin.news_feed(dest, args, put)
        bulletin.dashboard(dest, args, records, put)
        args['citations']=exports.write_citations(dest,lang,records['publications'],put)
        args.update(graph=plates.graph(data,args['links']),positions=plates.points())
        editions[lang]=dict(records=records,pages={},texts=[],strategy=strategy_link)
        index=[]
        def index_item(name,desc,to,kind,extra=''):
            index.append([name,desc,target(to),kind,extra])
        for title,answer,to,keywords in guided: index_item(title,answer,to,t('常见问题~Guide'),keywords)
        for hub, topics in [('research',args['programmes']), ('impact',args['outcomes'].values())]:
            for row in topics:
                index_item(row['name'],row['question'],hub+'#'+row['id'],titles[hub],row['scope']+' '+row['intro'])
        index_item(t('创始人与学术服务~Founder and academic service'),t('开源评价、数字教育与开放创新~Open source evaluation, education and open innovation'),'people#will',titles['people'],'王伟 Wei Wang Wang Wei Will 教授')
        for id,level,title,question,desc,href,cta in courses:
            index_item(title,question,'learn#'+id,levels[level]+' · '+titles['learn'],desc+' '+cta)
        for id,year,level,name,desc,ref in paths:
            index_item(t('学生与校友~Students and alumni'),desc,'people#'+id,year+' · '+levels[level],name+' '+id.replace('-',' ')+' '+names_zh[id]+' '+t('同学 成长 级~Student cohort'))
        for year,category,title,credit,publisher in readings:
            index_item(title,publisher,'learn#reading',year+' · '+t('教材与译著~Books'), credit)
        for area,period,org,topic in projects:
            index_item(org,topic,'impact#'+('industry' if area=='industry' else 'programmes'),period,t('合作 课题~Research projects'))
        for area,org,role,ref in service:
            index_item(org,role,'people#service',titles['people'],titles['impact']+' '+area)
        index_item(t('五项开源治理标准~Five open source governance standards'),'T/CESA 1270 · 2023','impact#standards',titles['impact'],'标准 贡献者 企业治理 社区 governance standards')
        index_item(t('毕业季合影~Graduation photos'),t('两张合影与同学的故事。~Two photographs and the stories of our students.'),'people#photo',titles['people'],'合照 校园 毕业照 group photo')
        index_item(t('跨国合作研究~International research collaboration'),t('在不同社区复现研究、对比地区差异、共同设计教学实验。~Replicate a finding, compare ecosystems or test learning across classrooms.'),'join#international',titles['join'],'international global collaborate research partner 国际合作 联合研究')
        index_item('BibTeX',t('下载论文引用，或在论文条目下复制单项引用。~Download citations for all papers or copy an individual entry.'),'publications',titles['publications'],'references bibliography cite 论文 引用 文献')
        for p in pubs.values(): index_item(p['title'],p['summary'],'publications#'+p['id'],p['year']+' · '+labels[p['kind']],p['authors']+' '+p['journal']+' '+p['url'])
        for item in agenda: index_item(item['topic'],item['q'],'research#'+item['id'],titles['research'],item['how'])
        for theme in args['themes'].values():
            index_item(theme['name'], theme['question'], theme['page'], t('研究主题~Research theme'),
                       theme['intro']+' '+theme['heading']+' '+themes.TITLES[theme['page']])
        index_item('OpenDigger 2.0', summaries['opendigger-2'], 'opendigger-2', t('研究规划~Research proposal'),
                   '全球开源科技态势感知 情报服务体系 开源北斗 智能体 OpenDipper observatory roadmap global open source technology intelligence')
        for key in list(titles)[1:-1]:
            if key.startswith('themes/') or key=='opendigger-2': continue
            index_item(titles[key],summaries[key],key,t('栏目~Section'),PAGES[key])
        for case in records['impact']:
            index_item(case['subject'], case['observation'], 'impact#'+case['id'], titles['impact'],
                       ' '.join([case['work'],case['evidence'],case['category_label'],case['period'],case['id']]))
        for chapter in manifesto['sections']:
            index_item(chapter['title'],manifesto['line'],'neo-lab#'+chapter['id'],titles['neo-lab'], '2037')

        for node in data.values():
            # Local topics have their own reading pages. External sources open in the atlas.
            address=node['link'] if node['link'].startswith('/') else url('atlas#'+node['id'])
            index.append([node['name'],node['desc'],address,groups[node['g']],node['status']+' '+node['id']+' '+node['repo']])
        for year,title,desc,link,key in history: index_item(title,desc,'decade#y'+year,year)
        for ident,title,question,body,chain,ref,refname in stories: index_item(title,question,'stories#'+ident,titles['stories'],body)
        for name,project,source in activity: index_item(project,t('组会与分享者~Seminars and speakers'),'people#speakers',titles['people'],name)
        index_item(t('2024 年师生与校友名录~2024 people and alumni directory'),titles['people'],'people#directory',titles['people'],' '.join(n for _,names in people for n in names))
        for part,caption in [('audience','网站访问与智能体请求~Website traffic and agent requests'),('digger','OpenDigger 数据与协作~OpenDigger data and collaboration'),('outputs','科研与教学统计~Research and teaching statistics'),('reuse','成果复用统计~Reuse of our work')]:
            index_item(t(caption),summaries['numbers'],'numbers#'+part,titles['numbers'])
        for story in records['news']:
            index_item(story['title'],story['date'],story['cite_url'].removeprefix(HOST),titles['news'])
        payload=json.dumps(dict(index=index,nodes=data,groups=groups,faq=len(guided)),ensure_ascii=False,separators=(',',':'))
        put(dest/'assets'/('index-'+lang+'.js'),'window.LAB='+payload+';')
        for key in PAGES:
            if key=='404' and not en: continue
            path='404.html' if key=='404' else url(key).strip('/')+'/index.html'
            file=dest/path.lstrip('/')
            collection=next((c for c,p in exports.PAGES_FOR.items() if p==key),None)
            if key.startswith('themes/'): collection='themes'
            schema=exports.metadata(key,args,summaries[key],records)
            body=env.get_template('page.html').render(**args,key=key,description=summaries[key],
                                                     collection=collection,schema=schema,focus=args['themes'].get(key.split('/')[-1]) if key.startswith('themes/') else None)
            put(file,body)
            if key!='404':
                uri=HOST+url(key)
                urls.append(uri)
                name=schema['@graph'][1]['name']
                if key=='neo-lab': name=manifesto['title']+' · '+name
                md=exports.export_page(body,uri,lang,manifesto['source'] if key=='neo-lab' else None)
                put(file.with_suffix('.md'),md)
                editions[lang]['texts'].append(md)
                editions[lang]['pages'][key]=dict(title=name, description=summaries[key],url=uri,
                    markdown=uri+'index.md',sha256=hashlib.sha256(md.encode('utf-8')).hexdigest())
                if en and key=='home':
                    # Accessible even without JavaScript, retaining older /en/#... links.
                    put(dest/'en/index.html',body)
                    put(dest/'en/index.md',md)
                elif not en and key!='home':
                    alias(dest/'zh'/path.lstrip('/'),url(key))
        # Old faculty profile permalinks now open the same section inside People.
        for old in (['en/will'] if en else ['will','zh/will']):
            target_page=url('people')
            target_anchor=target_page+'#will'
            put(dest/old/'index.html','<!doctype html><html lang="'+('en' if en else 'zh-CN')+'"><meta charset="utf-8">'
                '<title>'+titles['people']+' · X-lab</title><link rel="canonical" href="'+HOST+target_page+'">'
                '<script>location.replace("'+target_page+'"+location.search+(location.hash||"#will"))</script>'
                '<noscript><meta http-equiv="refresh" content="0;url='+target_anchor+'"></noscript>'
                '<a href="'+target_anchor+'">'+titles['people']+'</a></html>')
            put(dest/old/'index.md','['+titles['people']+']('+HOST+target_anchor+')')
        for old,key in LEGACY.items():
            alias(dest/('' if en else 'zh')/old/'index.html',url(key))
    exports.write_feeds(dest,HOST,editions,put)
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
