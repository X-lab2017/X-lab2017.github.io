"""Recreate the research plate from the COSD 2026 v1.0 public tables.
Usage: python3 portal/lineage.py DIRECTORY_WITH_THE_TWO_CSV_FILES
Use the exact revision below. Coordinates and colours are for navigation.
"""
from collections import defaultdict
import csv, json, math, random, sys, hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = "https://github.com/X-lab2017/2026-COSD-Report/tree/3dde766fa1e74dec1fff56aef6a995b7e5f14b5a/data/editions/v1.0/chapters/05"
rng = random.Random(2017)

def rows(key):
    raw = (Path(sys.argv[1])/('network-'+key+'.csv')).read_bytes()
    print(key, hashlib.sha256(raw).hexdigest())
    return list(csv.DictReader(raw.decode('utf-8-sig').splitlines()))

def reachable(adjacency, start):
    path,seen=[start],{start}
    for x in path:
        for y in sorted(adjacency[x]-seen):
            seen.add(y)
            path.append(y)
    return path

def generate():
    data = rows('nodes')
    a,d = defaultdict(set),defaultdict(set)
    edges = []
    for row in rows('edges'):
        s,t=int(row['s']),int(row['t'])
        assert data[s]['id']==row['source'] and data[t]['id']==row['target']
        assert row['type']=='declared-base-model' and s!=t
        a[s].add(t)
        a[t].add(s)
        d[s].add(t)
        edges.append((s,t))
    assert len(data)==len(a)==5777 and len(edges)==len(set(edges))==5111
    assert all(len(d[i])==int(row['downstreamCount']) for i,row in enumerate(data))
    central=sorted(a,key=lambda x:(-len(d[x]),x))
    seen=set()
    components=[]
    for v in central:
        if v in seen: continue
        group=reachable(a,v)
        components.append(group)
        seen.update(group)
    major=components[:6]
    assert [group[0] for group in major]==central[:6]
    groups=major+sorted(components[6:], key=lambda g:-len(g))
    # The six most prolific bases are anchored. Arrange other components by size.
    anchors=[(406,266,129),(634,157,86),(604,386,78),(202,179,68),(198,355,76),(745,289,56)]
    radii=[]
    grid=defaultdict(list)
    def cells(x,y,r):
        for i in range(int((x-r)//50),int((x+r)//50)+1):
            for j in range(int((y-r)//50),int((y+r)//50)+1):
                yield (i,j)
    def available(x,y,r):
        return all((x-u)**2+(y-v)**2>(r+h+1.3)**2 for cell in cells(x,y,r) for u,v,h in grid[cell])
    def pack(k,N):
        if k<len(anchors): return anchors[k]
        r=3.85*math.sqrt(N)
        for attempt in range(15000):
            angle=rng.uniform(0,math.tau)
            rad=math.sqrt(rng.random())
            x=448+math.cos(angle)*(431-r)*rad
            y=269+math.sin(angle)*(257-r)*rad
            y-=.085*(x-448)
            if y<r+7 or y>532-r:continue
            if available(x,y,r): return x,y,r
            if attempt%350==349:r*=.94
        raise ValueError('Failed to place component')
    xy=[None]*len(data)
    for k,g in enumerate(groups):
        cx,cy,r=pack(k,len(g))
        for cell in cells(cx,cy,r):grid[cell].append((cx,cy,r))
        # A spanning tree only guides positions. All direct source edges are drawn.
        children=defaultdict(list)
        parent={g[0]:None}
        for v in g:
            for w in sorted(a[v]):
                if w not in parent:
                    parent[w]=v
                    children[v].append(w)
        size={}
        for x in reversed(g):size[x]=1+sum(size[y] for y in children[x])
        shift=rng.uniform(0,math.tau)
        if len(g)==2:
            for i,x in enumerate(g):
                xy[x]=(cx+math.cos(shift)*r*(i*1.56-.78),cy+math.sin(shift)*r*(i*1.56-.78))
            continue
        xy[g[0]]=(cx,cy)
        def draw(v,angle,span,layer):
            ch=children[v]
            if not ch:return
            rng.shuffle(ch)
            weights=[size[t]**.78 for t in ch]
            length=sum(weights)
            start=angle-span*.5
            for j,(t,wt) in enumerate(zip(ch,weights)):
                arc=span*wt/length
                b=start+arc*rng.uniform(.38,.62)
                start+=arc
                if layer==0:
                    radius=r* (rng.uniform(.38,.73) if children[t] else .31+.68*math.sqrt(rng.random()))
                    x=cx+radius*math.cos(b)
                    y=cy+radius*math.sin(b)
                else:
                    radius=r*min(.38, .59/(layer+1))*rng.uniform(.4,1.35)
                    x=xy[v][0]+radius*math.cos(b)
                    y=xy[v][1]+radius*math.sin(b)
                    dist=math.hypot(x-cx,y-cy)
                    if dist>r:
                        x=cx+(x-cx)*r/dist
                        y=cy+(y-cy)*r/dist
                xy[t]=(x,y)
                draw(t,b,min(math.tau,1.95+math.sqrt(len(children[t]))*.42),layer+1)
        draw(g[0],shift,math.tau,0)
        if k<6:
            v=g[0]
            radii.append([v,data[v]['id'],len(d[v]),len(reachable(d,v))-1,len(g),r])
    assert len(groups)==727
    packed=''.join(f'{round(x*4):03x}{round(y*4):03x}' for x,y in xy)
    links=''.join(f'{s:04x}{t:04x}' for s,t in edges)
    assert len(packed)==5777*6 and len(links)==5111*8
    result=dict(nodes=packed,edges=links,hubs=radii)
    (ROOT/'web/assets/lineage-data.js').write_text('window.XLAB_FIGURE='+json.dumps(result,separators=(',',':'))+';\n', encoding='utf-8')
    print('Components:',len(groups),'\nHighlights:',radii)
if __name__=='__main__':
    generate()
