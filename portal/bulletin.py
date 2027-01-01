"""One editorial source for News, the homepage, the feed and Numbers."""
from collections import Counter
if __package__ == 'portal':
    from . import traffic
else:
    import traffic
from datetime import date
import json
from pathlib import Path
import re
from urllib.parse import urlsplit
from xml.etree import ElementTree as ET

DATA = Path(__file__).with_name('data')
TYPES = {
    'lab': '实验室~Lab news', 'research': '学术研究~Research',
    'community': '开源社区~Community', 'release': '项目发布~Releases',
    'education': '人才培养~Education', 'event': '会议与交流~Events',
    'outreach': '出版与传播~Publications & media'
}


def entries(rows, t, url, projects, host):
    """Event dates drive the timeline. Publication dates drive subscriptions."""
    result, ids = [], set()
    for when, title, ref, category, topics, where, published, origin, key in rows:
        if not re.fullmatch(r'[a-z0-9-]+', key) or key in ids:
            raise ValueError(f'Invalid or repeated news ID {key}')
        ids.add(key)
        for stamp in (published, when):
            if date.fromisoformat(stamp).isoformat() != stamp:
                raise ValueError(f'Use an ISO date for {key}')
        if origin not in {'site', 'annual'} or not ref and origin != 'annual':
            raise ValueError(f'Check origin and source for {key}')
        for field in [title] + ([where] if where else []):
            if field.count('~') != 1 or not all(x.strip() for x in field.split('~')):
                raise ValueError(f'Both languages are required for {key}')
        item = dict(id=key, title=t(title), date=when, published=published, origin=origin,
                    type=category, type_label=t(TYPES[category]), where=t(where),
                    themes=topics.split(), cite_url=host+url('news#news-'+key))
        if ref:
            address = (url(ref[1:]) if ref.startswith('@') else
                       ref if ref.startswith('https://') else projects[ref]['link'])
            address = host+address if address.startswith('/') else address
            parts = urlsplit(address)
            if parts.scheme != 'https' or not parts.hostname or parts.username or parts.password:
                raise ValueError(f'Bad source link for {key}')
            item['source_url'] = address
        result.append(item)
    return sorted(result, key=lambda x: x['date'], reverse=True)


def news_feed(dest, ctx, put):
    lang, host = ctx['lang'], ctx['home']
    page = host + ctx['url']('news')
    feed = ET.Element('feed', xmlns='http://www.w3.org/2005/Atom')
    def tag(el, name, value):
        ET.SubElement(el, name).text = value
    tag(feed, 'id', page)
    tag(feed, 'title', 'X-lab · '+ctx['T']['news'])
    tag(ET.SubElement(feed, 'author'), 'name', 'X-lab Open Laboratory')
    path = f'data/{lang}/news.atom'
    ET.SubElement(feed, 'link', href=host+'/'+path, rel='self')
    ET.SubElement(feed, 'link', href=page, rel='alternate')
    items = sorted(ctx['news'], key=lambda x: x['published'], reverse=True)
    tag(feed, 'updated', items[0]['published']+'T00:00:00+08:00')
    for item in items:
        node = ET.SubElement(feed, 'entry')
        tag(node, 'id', item['cite_url'])
        tag(node, 'title', item['title'])
        tag(node, 'updated', item['published']+'T00:00:00+08:00')
        tag(node, 'summary', ' · '.join(filter(None, [item['date'], item['type_label'],
                                                     item['where'], item['title']])))
        ET.SubElement(node, 'link', href=item['cite_url'], rel='alternate')
        if 'source_url' in item:
            ET.SubElement(node, 'link', href=item['source_url'], rel='related')
        for theme in item['themes']:
            ET.SubElement(node, 'category', term=theme)
    put(dest/path, ET.tostring(feed, encoding='unicode'))


def annual_records(dest, ctx, records, calendar, put):
    """Summarise public entries only. Do not add public selections to the full calendar."""
    t, lang, host = ctx['t'], ctx['lang'], ctx['home']
    years = {item['date'][:4] for item in records['news']}
    links = {}
    for year in sorted(years, reverse=True):
        rows = [item for item in records['news'] if item['date'].startswith(year)]
        works = [p for p in records['publications'] if str(p['year']) == year]
        path = f'data/{lang}/year-{year}.md'
        links[year] = host+'/'+path
        title = t('年度记录~Year in review')
        out = [f'# X-lab · {title} · {year}', '',
               t('按官网已收录的材料自动汇编。活动取发生日，论文、著作与报告按目录年份列出，含评审与研究版本。~Compiled from the website. Events use their occurrence dates. Publications follow catalogue years and include review and working editions.'), '']
        if str(calendar['year'])==year:
            out += [t('## 年度活动档案~## Activity archive'), '',
                    t('逐项归档记录~Itemised records')+' · '+str(calendar['total']),
                    t('按月计数，时间线中的选摘不重复加总。~Monthly counts already include the events selected for the timeline.'), '']
            out += [f"- {year}-{i:02d} · {n}" for i,n in enumerate(calendar['months'],1)]
        out += ['', t('## 新闻与活动选录~## Selected news and events'), '']
        out += [f"- {r['date']} · [{r['title']}]({r['cite_url']})" for r in rows]
        if works:
            out += ['', t('## 论文、著作与报告~## Publications'), '']
            out += [f"- [{p['title']}]({p['cite_url']}) · {p['venue_or_edition']}" for p in works]
        out += ['', '['+ctx['T']['impact']+']('+host+ctx['url']('impact')+')']
        put(dest/path, '\n'.join(out))
    return links



def dashboard(dest, ctx, records, put):
    lang, host, url = ctx['lang'], ctx['home'], ctx['url']
    read = lambda key: json.loads((DATA/(key+'.json')).read_text(encoding='utf8'))
    calendar = read('activity-calendar')
    assert len(calendar['months']) == 12 and all(type(v) is int and v >= 0 for v in calendar['months'])
    calendar['total'] = sum(calendar['months'])
    od = read('opendigger')
    counts = {name: len(rows) for name, rows in records.items()}
    counts['projects'] = sum(x['scope']=='current' for x in records['projects'])
    stats = ctx['stats']
    summary = dict(version=1, language=lang, page=host+url('numbers'), counts=counts,
                   publication_types=dict(Counter(x['kind'] for x in records['publications'])),
                   news_by_year_month=dict(Counter(x['date'][:7] for x in records['news'])),
                   news_by_iso_week=dict(Counter(date.fromisoformat(x['date']).strftime('%G-W%V') for x in records['news'])),
                   annual_records=annual_records(dest, ctx, records, calendar, put),
                   activity_calendar=calendar, od=od, git=stats,
                   sources=dict(infrastructure='https://open-digger.cn/data-status/',
                                events='https://oss.open-digger.cn/status/events.json',
                                packages='https://oss.open-digger.cn/status/packages.json',
                                project='https://github.com/X-lab2017/open-dipper/blob/main/public/data/snapshot.json',
                                collaboration=ctx['gh']+'/X-lab2017.github.io/blob/main/portal/activity.json'),
                   traffic=None, web_views=traffic.snapshot())
    summary['sources']['web_views'] = traffic.FEED
    ctx['counter_origin'] = traffic.SERVICE
    # Never publish draft records, a visitor log, or inferred web traffic here.
    if (DATA/'audience.json').is_file():
        from_data = json.loads((DATA/'audience.json').read_text(encoding='utf8'))
        summary['traffic'] = safe_audience(from_data)
    put(dest/f'data/{lang}/numbers.json', json.dumps(summary, ensure_ascii=False, indent=2))
    ctx.update(dashboard=summary, calendar=calendar, od=od, counts=counts, news_types=TYPES,
               headlines=[r for r in records['news'] if r['origin']=='site'])
    # Render only display fields. In particular keep bylines in the People directory.
    visible = {'title','year','id','date','category','category_label','themes','name','subject',
               'work','type','kind','level','period','venue_or_edition','status','source_url',
               'cite_url','observation','limit','edition_or_role','description','question',
               'origin','where','published','type_label'}
    data = {key: [{name:v for name,v in item.items() if name in visible}
                  for item in records[key] if key != 'projects' or item['scope']=='current']
            for key in ['news','projects','impact','publications','courses']}
    ctx['board'] = dict(summary=summary, records=data)


def safe_audience(source):
    """Optional editorial release of reviewed, pre-aggregated cells only."""
    if not isinstance(source, list) or not source or len(source)>50000:
        raise ValueError('Invalid traffic table')
    distinct = set()
    for row in source:
        if not isinstance(row, dict) or set(row) != {'date','hour','country','section','channel','count'}:
            raise ValueError('Unexpected traffic fields')
        if not (date.fromisoformat(row['date']).isoformat() == row['date']
                and type(row['hour']) is int and 0 <= row['hour'] <= 23
                and re.fullmatch('[A-Z]{2}', row['country'])
                and row['section'] in 'home research news projects publications impact agents other people education numbers'.split()
                and row['channel'] in {'browser','agent','bot','unknown'}
                and type(row['count']) is int and 10 <= row['count'] <= 999999999):
            raise ValueError('Suppress counts under ten and use only valid aggregate dimensions')
        key = tuple(row[k] for k in ('date','hour','country','section','channel'))
        if key in distinct:
            raise ValueError('Repeated traffic cell')
        distinct.add(key)
    return source
