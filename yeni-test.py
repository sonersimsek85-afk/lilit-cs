#!/usr/bin/env python3
"""Aday yeni eklentilerin domainlerini ölçer (site-test.py mantığı, tek seferlik)."""
import concurrent.futures
import json
import sys
import urllib.request

sys.path.insert(0, '/home/soner/Belgeler/lilit-cs')
import importlib.util
spec = importlib.util.spec_from_file_location('st', '/home/soner/Belgeler/lilit-cs/site-test.py')
st = importlib.util.module_from_spec(spec)
spec.loader.exec_module(st)

SRC = {
    'WioSpor': 'https://raw.githubusercontent.com/Wiojelt/WioSpor/main/repo.json',
    'WioSinema': 'https://raw.githubusercontent.com/Wiojelt/WioSinema/main/repo.json',
    'BTVault': 'https://raw.githubusercontent.com/baristomruk-max/BTVault/main/repo.json',
}
CAND = ['AnimeciX', 'DiziGom', 'DiziMag', 'Dizipod', 'HDFilmCehennemi2', 'HDFilmIzle',
        'IzleAI', 'RareFilmm', 'XPrime', 'YouTube', 'powerDizi', 'RecTV']

UA = {'User-Agent': 'Mozilla/5.0'}


def fetch(u):
    return json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40))


items = {}
for label, u in SRC.items():
    r = fetch(u)
    for lst in r.get('pluginLists', []):
        for it in fetch(lst):
            n = it.get('name')
            if n in CAND and n not in items:
                items[n] = it

print('bulunan aday:', sorted(items))

rows = []
for name, it in items.items():
    ds, err = st.domains_for_plugin(it)
    tests = [st.test_domain(d) for d in ds]
    ok = [t['domain'] for t in tests if t['code'] == 200 and t['html']]
    rows.append({'name': name, 'url': it.get('url'), 'domains': ds, 'ok': ok,
                 'tests': tests, 'err': err})
    print(f"{name:<18} site {len(ok)}/{len(ds)} {'AÇIK' if ok else 'KAPALI'} {ok[:4]}")

json.dump(rows, open('/home/soner/Belgeler/lilit-cs/yeni-adaylar.json', 'w'),
          ensure_ascii=False, indent=2)
print('yazıldı: yeni-adaylar.json')
