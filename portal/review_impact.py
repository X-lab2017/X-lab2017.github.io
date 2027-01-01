"""Prepare a private review sheet on stdout. Never publish or edit case data."""
import argparse
import json
import re
from collections import defaultdict
from datetime import date, timedelta
from pathlib import Path
from urllib.parse import urlencode, urlsplit
from urllib.request import Request, urlopen

if __package__ == 'portal':
    from .impact import read_cases
else:
    from impact import read_cases

TERMS = ('OpenDigger', 'OpenRank', 'HyperCRX', 'ModelRank')
DOMAINS = ('oss.open-digger.cn', 'gharchive.open-digger.cn', 'gharchive.open-digger.net')


def from_github(query):
    # Public results only. Signal possible truncation so a reviewer can narrow the window.
    uri = 'https://api.github.com/search/commits?'+urlencode({
        'q':query, 'per_page':100, 'sort':'committer-date', 'order':'desc'})
    request = Request(uri, headers={'Accept':'application/vnd.github+json',
                                    'User-Agent':'X-lab-impact-review'})
    with urlopen(request, timeout=20) as response:
        return json.load(response)


def collect(payload, rows, start, end):
    """Retain only public repository names and commit IDs from GitHub Search."""
    for item in payload['items']:
        repo = item['repository']
        name, sha = repo['full_name'], item['sha']
        if repo.get('private') is not False or name.lower().startswith('x-lab2017/'):
            continue
        if not re.fullmatch(r'[\w.-]+/[\w.-]+',name) or not re.fullmatch('[a-f0-9]{40}(?:[a-f0-9]{24})?',sha):
            raise ValueError('Unexpected public repository or SHA')
        stamp = item.get('commit',{}).get('committer',{}).get('date')
        if stamp and not start<=date.fromisoformat(stamp[:10])<=end:
            continue
        rows[sha].add(name)
    return bool(payload.get('incomplete_results') or payload.get('total_count',0)>len(payload['items']))


def sheet(start, end, items, fetch=None, imports=()):
    """Only exact source URLs are labelled as previously cited. Reversals matter."""
    win = f'{start}..{end}'
    rows = defaultdict(set)
    skipped = False
    print(f'# X-lab Impact review · {start} – {end}\n')
    print('Working notes only. Check dates, roles, actual use, overlaps and withdrawals before publication.\n')
    print('## Discovery\n')
    for term in TERMS:
        query = f'{term} is:public committer-date:{win}'
        def search(q,kind):
            return 'https://github.com/search?'+urlencode({'q':q,'type':kind})
        scholar = 'https://scholar.google.com/scholar?'+urlencode({
            'q':f'"{term}"', 'as_ylo':start.year, 'as_yhi':end.year})
        discussion = search(f'"{term}" is:public updated:{win}', 'issues')
        print(f"- {term} · [Commits]({search(query,'commits')}) · [Issues]({discussion}) · [Papers by year]({scholar})")
        if fetch:
            try:
                if collect(fetch(query),rows,start,end):
                    skipped = True
                    print('  - Partial results. Repeat with a shorter date interval.')
            except (OSError,ValueError,KeyError,TypeError) as exc:
                skipped = True
                print(f'  - Search incomplete ({type(exc).__name__}). Check the linked search manually.')
    for file in imports:
        if collect(json.loads(file.read_text(encoding='utf-8')),rows,start,end):
            skipped = True
            print('- Partial imported search. Check the original result count.')
    print('\n## Current code, reports and community sources\n')
    print('Check dates on the original pages. These searches are not restricted to the review window.\n')
    for domain in DOMAINS:
        target = search(f'"{domain}"','code')
        print(f"- [{domain}]({target})")
    for title,phrase in [('Course materials','"OpenDigger" syllabus OR assignment'),
                         ('Community roles','"X-lab" "CHAOSS" mentor OR maintainer'),
                         ('Industry and policy','"OpenRank" filetype:pdf report OR governance'),
                         ('Chinese sources','"OpenRank" 政策 OR 课程 OR 基金会'),
                         ('Global report','"Global Open Source Development Report" "OpenRank"')]:
        print(f"- [{title}](https://www.google.com/search?{urlencode({'q':phrase})})")
    cited, known = set(), set()
    for case in items:
        for source in case['sources']:
            loc = urlsplit(source['url'])
            parts = loc.path.strip('/').split('/')
            if loc.hostname=='github.com' and len(parts)>=2:
                known.add('/'.join(parts[:2]).lower())
                if len(parts)>=4 and parts[2] in ('commit','blob'):
                    cited.add(parts[3])
    if fetch or imports:
        print('\n## Commit leads\n')
        print(f'{len(rows)} distinct public commits outside X-lab2017 in the returned sample. Shared history is grouped by SHA.\n')
        for sha,names in sorted(rows.items(), key=lambda x:(x[0] in cited, sorted(x[1])[0].lower(), x[0])):
            links=', '.join(f'[{n}](https://github.com/{n}/commit/{sha})' for n in sorted(names))
            label = ('cited version' if sha in cited else
                     'known repository, check for change' if any(n.lower() in known for n in names)
                     else 'check attribution')
            print(f'- [ ] {links} · {sha[:8]} · {label}')
    print('\n## Recheck existing records\n')
    print('Review running integrations quarterly and other evidence annually. Also check corrections as received.\n')
    for r in sorted(items, key=lambda x:x['reviewed']):
        interval = 90 if r['category']=='infrastructure' else 365
        due = date.fromisoformat(r['reviewed'])+timedelta(days=interval)
        if due<=end:
            title=r['subject'].split('~')[-1]
            print(f"- [ ] [{title}](https://www.x-lab.info/en/impact/#{r['id']}) · last checked {r['reviewed']} · [source]({r['sources'][0]['url']})")
    print('\nFor each lead, record the actor, action, date, version, source, caveat and decision. Keep personal correspondence private.')
    return 2 if skipped else 0


if __name__=='__main__':
    last = date.today().replace(day=1)-timedelta(days=1)
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--since',type=date.fromisoformat,help='First day, YYYY-MM-DD. Default is the previous calendar month.')
    cli.add_argument('--until',type=date.fromisoformat,default=last)
    mode=cli.add_mutually_exclusive_group()
    mode.add_argument('--github',action='store_true',help='Also read four public GitHub commit searches. No credentials needed.')
    mode.add_argument('--input',nargs='+',type=Path,help='Read saved public GitHub Search commits response JSON instead.')
    args=cli.parse_args()
    since=args.since or args.until.replace(day=1)
    if since>args.until:
        cli.error('End date precedes start date')
    raise SystemExit(sheet(since,args.until,read_cases(),from_github if args.github else None,args.input or []))
