"""Offline privacy and time-window checks for the website counter."""
from copy import deepcopy
from datetime import datetime, timezone, timedelta
from unittest import TestCase, main
from traffic import checked, HOST


def example():
    end=datetime.now(timezone.utc).date()
    windows={}
    for days in [7,28]:
        windows[str(days)]={'from':(end-timedelta(days=days-1)).isoformat(), 'to':end.isoformat(),
                            'total':20, 'daily':{end.isoformat():20}, 'heat':{'0':10},
                            'country':{'ZZ':10}, 'section':{'research':11},
                            'language':{'zh':12}, 'automation':{'agent':25}}
    return dict(schema='xlab-web-v1', site=HOST, as_of=end.isoformat()+'T00:00:00Z',
                threshold=10, unit='pageviews', timezone='UTC', windows=windows)


class TrafficTest(TestCase):
    def test_visibility(self):
        a=example()
        self.assertEqual(checked(a),a)
        b=deepcopy(a)
        w=b['windows']['7']
        w.update(total=None,daily={},heat={},country={},section={},language={})
        self.assertIsNone(checked(b)['windows']['7']['total'])

    def test_no_raw_or_inconsistent_data(self):
        for key,bad in [('visitor',1), ('daily',{'2000-01-01':13}), ('country',{'US':9}),
                        ('country',{'CN':12,'GB':11}), ('language',{'en':True}),
                        ('automation',{'bot':1}), ('section',{'/users':10}),
                        ('heat',{'168':11}), ('total',0), ('total',None), ('total',21)]:
            a=example()
            a['windows']['7'][key]=bad
            with self.subTest(field=key,bad=bad), self.assertRaises(ValueError):
                checked(a)
        for key,bad in [('threshold',1),('log',[]),('site','https://example.org')]:
            a=example()
            a[key]=bad
            with self.subTest(field=key), self.assertRaises(ValueError):
                checked(a)


if __name__ == '__main__':
    main()
