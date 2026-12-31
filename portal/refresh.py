"""Refresh a dated, aggregate-only window into collaboration on selected public repositories."""
import argparse, json, pathlib, urllib.request, os, time, collections as co
from itertools import combinations
ROOT=pathlib.Path(__file__).resolve().parent
REPOS=["open-digger","open-wonderland","open-research","open-perf","open-galaxy","open-dipper","open-digger-website","oss101","AIOS101","ai-for-all","open-source-evaluatology","openrank-neo4j-gds"]

def get_rows(repo):
    headers={'Accept':'application/vnd.github+json','User-Agent':'X-lab-archive/1'}
    if os.getenv('GITHUB_TOKEN'):
        headers['Authorization']='Bearer '+os.environ['GITHUB_TOKEN']
    for page in range(1,500):
        url=f'https://api.github.com/repos/X-lab2017/{repo}/issues?state=all&sort=created&direction=desc&per_page=100&page={page}'
        req=urllib.request.Request(url,headers=headers)
        with urllib.request.urlopen(req,timeout=60) as response:
            batch=json.load(response)
        for row in batch:
            who=row.get('user') or {}
            yield row['number'],row['created_at'],who.get('id'),who.get('type'),'pull_request' in row
        if len(batch)<100: return
        time.sleep(.5)
    raise RuntimeError(repo+' exceeds pagination limit')

def snapshot(until,offline):
    entries=[]; issues_seen=set()
    for name in REPOS:
        rows=json.loads((offline/(name+'.json')).read_text()) if offline else get_rows(name)
        for number,date,user,kind,pr in rows:
            if date>until or not user or kind!='User' or (name,number) in issues_seen: continue
            issues_seen.add((name,number))
            entries.append((date,name,user,int(pr)))
    entries.sort()
    assert entries and len(entries)>2000, 'Incomplete snapshot'
    def stats(rows):
        accounts={x[2] for x in rows}
        return dict(issues=sum(1-x[3] for x in rows), prs=sum(x[3] for x in rows), accounts=len(accounts))
    seen=set(); years=[]; repos=[]; users=co.defaultdict(set)
    for y in range(int(entries[0][0][:4]),int(until[:4])+1):
        group=[x for x in entries if int(x[0][:4])==y]
        new={x[2] for x in group}-seen
        years.append(dict(year=y,first=len(new),**stats(group)))
        seen.update(new)
    for name in REPOS:
        group=[x for x in entries if x[1]==name]
        repos.append(dict(name=name,**stats(group)))
        for row in group: users[row[2]].add(name)
    pairs=co.Counter(pair for names in users.values() for pair in combinations(sorted(names),2))
    links=[dict(a=a,b=b,shared=c) for (a,b),c in sorted(pairs.items(),key=lambda e:(-e[1],e[0]))]
    snapshot=dict(until=until,**stats(entries),multi=sum(len(x)>1 for x in users.values()),years=years,repos=repos,links=links)
    assert sum(x['first'] for x in years)==snapshot['accounts']
    (ROOT/'activity.json').write_text(json.dumps(snapshot,indent=2)+'\n')
if __name__=='__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('--until',required=True,help='UTC cutoff e.g. 2026-12-31T14:30:00Z')
    cli.add_argument('--offline',type=pathlib.Path)
    args=cli.parse_args()
    time.strptime(args.until,'%Y-%m-%dT%H:%M:%SZ')
    snapshot(args.until,args.offline)
