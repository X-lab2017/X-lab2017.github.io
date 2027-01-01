"""A public aggregate feed. No per-visitor inputs or authentication data."""
from datetime import datetime, timedelta, timezone
import json
from pathlib import Path
import re
from urllib.request import Request, urlopen

HOST = 'https://www.x-lab.info'
SERVICE = 'https://xlab-web-counts.token4all.chatgpt.site'
FEED = SERVICE + '/v1/summary.json'
CACHE = Path(__file__).resolve().parents[1] / '.cache' / 'website-counts.json'
SECTIONS = set('home research news projects publications impact agents other people education numbers'.split())


def require(ok):
    if not ok:
        raise ValueError('Invalid website measurement')


def checked(data):
    """Fail closed on new fields, disallowed dimensions, small cells and bad time ranges."""
    require(type(data) is dict and set(data)=={'schema','site','as_of','threshold','unit','timezone','windows'})
    require(data['schema']=='xlab-web-v1' and data['site']==HOST and data['threshold']==10
            and data['unit']=='pageviews' and data['timezone']=='UTC')
    moment = datetime.strptime(data['as_of'], '%Y-%m-%dT%H:%M:%SZ').replace(tzinfo=timezone.utc)
    require(moment.strftime('%Y-%m-%dT%H:%M:%SZ')==data['as_of'] and moment <= datetime.now(timezone.utc)+timedelta(minutes=2))
    require(set(data['windows']) == {'7','28'})
    for days, w in data['windows'].items():
        end = moment.date()
        start = end-timedelta(days=int(days)-1)
        axes = {
            'daily': lambda k: k in {(start+timedelta(days=i)).isoformat() for i in range(int(days))},
            'heat': lambda k: k.isascii() and k.isdigit() and str(int(k)) == k and 0 <= int(k) < 168,
            'section': lambda k: k in SECTIONS,
            'country': lambda k: re.fullmatch('[A-Z]{2}',k),
            'language': lambda k: k in ('en','zh'),
            'automation': lambda k: k in ('agent','bot'),
        }
        require(set(w)==set(axes)|{'from','to','total'} and w['from']==start.isoformat() and w['to']==end.isoformat())
        def count(n):
            return type(n) is int and 10 <= n < 2**53
        require(w['total'] is None or count(w['total']))
        for key, valid in axes.items():
            cells=w[key]
            require(type(cells) is dict and all(valid(k) and count(n) for k,n in cells.items()))
            if key != 'automation':
                require(sum(cells.values()) <= (w['total'] or 0))
    require((data['windows']['7']['total'] or 0) <= (data['windows']['28']['total'] or 0))
    return data


def snapshot():
    return checked(json.loads(CACHE.read_text())) if CACHE.is_file() else None


def read(url, test=False):
    # Require the exact HTTPS resource and a JSON response.
    req = Request(url, data=b'en|numbers' if test else None, headers={
        'User-Agent':'X-lab-Pages/1', 'Origin':HOST, 'Content-Type':'text/plain'})
    with urlopen(req, timeout=12) as r:
        require(r.status==200 and r.geturl()==url and r.headers.get_content_type()=='application/json')
        if url.startswith(SERVICE+'/'):
            require(r.headers.get('Access-Control-Allow-Origin')==HOST)
        return json.loads(r.read(150000))


def refresh():
    # CI uses a separate diagnostic bucket. It never adds to traffic.
    try:
        report=read(SERVICE+'/v1/check', True)
        require(report.get('ok') is True and report.get('included') is False and report.get('mode')=='check')
        print('Website write path OK (diagnostic only). Region signal:', report.get('region_available', 'unknown'))
    except Exception as exc:
        print('::warning::Website counter check failed ('+type(exc).__name__+')')
    try:
        result=checked(read(FEED))
        print('Website aggregate as of', result['as_of'])
    except Exception as exc:
        print('::warning::Website aggregate unavailable ('+type(exc).__name__+'), trying previous snapshot')
        try:
            result=checked(read(HOST+'/data/en/numbers.json')['web_views'])
            print('Previous website aggregate as of',result['as_of'])
        except Exception:
            print('::warning::No verified snapshot. Leaving the web view snapshot empty.')
            CACHE.unlink(missing_ok=True)
            return
    CACHE.parent.mkdir(parents=True, exist_ok=True)
    CACHE.write_text(json.dumps(result,allow_nan=False)+'\n')


if __name__ == '__main__':
    refresh()
