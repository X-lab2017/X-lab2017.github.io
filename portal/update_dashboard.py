"""Refresh only public aggregates in the disposable Pages build directory.

A regular offline build is deterministic. Updates never edit the editorial branch.
Use only explicit keys from upstream. Never serve upstream strings as content.
"""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen
from math import isfinite
import json
import re

ROOT = Path(__file__).resolve().parent
CACHE = ROOT / 'data/opendigger.json'
OSS = 'https://oss.open-digger.cn/'
PREVIOUS = 'https://www.x-lab.info/data/en/numbers.json'
CHANNELS = ('GitHub', 'Gitee', 'GitLab', 'AtomGit')
SUPPLY = ('packages_count', 'versions_count', 'dependencies_count')


def fetch(url):
    request = Request(url, headers={'User-Agent': 'X-lab-Pages/1 (www.x-lab.info)'})
    with urlopen(request, timeout=12) as response:
        if response.geturl().split('/')[:3] != url.split('/')[:3]:
            raise ValueError('Unexpected origin')
        return json.loads(response.read(1_000_000))


def iso(value):
    if not isinstance(value, str) or not value.endswith('Z'):
        raise ValueError('Invalid UTC cutoff')
    parsed = datetime.fromisoformat(value[:-1]+'+00:00')
    if parsed > datetime.now(timezone.utc):
        raise ValueError('Future cutoff')
    return parsed.isoformat(timespec='seconds').replace('+00:00', 'Z')


def figures(out, key, at, values):
    at = iso(at)
    if (len(values) != len(out[key]) or
            not all(type(n) is int and 0 <= n < 2**53 for n in values) or not sum(values)):
        raise ValueError('Invalid counts')
    if at >= out[key+'_at']:
        out[key], out[key+'_at'] = values, at


def monthly(metric, data, checked):
    checked = iso(checked)
    values = {}
    for month, value in data.items():
        if not re.fullmatch(r'20\d\d-(0[1-9]|1[0-2])', month) or month >= checked[:7]:
            continue
        if value is None:
            continue
        if type(value) not in (float, int) or not isfinite(value) or not 0 <= value < 2**53:
            raise ValueError('Unexpected monthly observation')
        values[month] = value
    keys = sorted(values)[-24:]
    if len(keys) < 2 or keys[-1] < metric['last']:
        raise ValueError('Missing or stale series')
    if keys[-1] == metric['last'] and len(keys)<len(metric['values'])-2:
        raise ValueError('Incomplete time series')
    metric.update(at=checked, last=keys[-1], values={k:values[k] for k in keys})


def refresh(out, fetcher=fetch):
    urls = {'previous':PREVIOUS, 'events':OSS+'status/events.json',
            'packages':OSS+'status/packages.json'}
    for name in out['series']:
        urls[name] = OSS+'github/X-lab2017/open-digger/'+name+'.json'
    moment = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    def attempt(label, fn, *args):
        try:
            fn(*args)
        except (TypeError, ValueError, KeyError, OverflowError, AttributeError, IndexError, StopIteration) as error:
            print(f'Keeping prior {label} ({type(error).__name__})')
    with ThreadPoolExecutor(max_workers=4) as pool:
        futures = {name:pool.submit(fetcher, address) for name,address in urls.items()}
        for name, future in futures.items():
            try:
                data = future.result()
            except Exception as error:
                print(f'Unavailable {name} ({type(error).__name__})')
                continue
            try:
                if name == 'previous':
                    old = data['od']
                    for key in ('code','reg','hf'):
                        attempt(key, figures, out, key, old[key+'_at'], old[key])
                    for k, source in out['series'].items():
                        prior = old['series'][k]
                        attempt(k, monthly, source, prior['values'], prior.get('at',old['at']))
                elif name == 'events':
                    figures(out, 'code', data['updated_at_utc'],
                            [data['events_by_platform'][k] for k in CHANNELS])
                    print('Platform events as of',out['code_at'])
                elif name == 'packages':
                    totals = data.get('totals') or {}
                    # The registry count is a dated reference, not the number of featured rows.
                    attempt('supply', figures, out, 'reg', totals.get('counts_as_of_utc'),
                            [out['reg'][0]]+[totals.get(k) for k in SUPPLY])
                    hf = next(r for r in data['registries'] if r['ecosystem']=='huggingface')
                    figures(out, 'hf', hf['counts_as_of_utc'], [hf[k] for k in SUPPLY])
                    print('Registry and model cutoffs',out['reg_at'],out['hf_at'])
                else:
                    monthly(out['series'][name], data, moment)
                    print(name, out['series'][name]['last'])
            except (TypeError, ValueError, KeyError, OverflowError, AttributeError, IndexError, StopIteration) as error:
                print(f'Keeping prior {name} ({type(error).__name__})')
    return out


if __name__ == '__main__':
    fresh = refresh(json.loads(CACHE.read_text(encoding='utf8')))
    CACHE.write_text(json.dumps(fresh,indent=2,allow_nan=False)+'\n', encoding='utf8')
