"""Build _src/data/route_km/{slug}.json: real road distances for the route pages (one file per route,
so several people can run it at once).

For every route file in _src/data/routes/{slug}.json that has a "dest" point:
  origins  driving km and free-flow minutes from six starting points in the
           Mumbai region (ORIGINS below) to the destination
  legs     km and minutes between the waypoints listed in "waypoints"
           (first leg starts at our Kalyan East office), cumulative along the drive

Source: OSRM routing engine (router.project-osrm.org) on OpenStreetMap road data.

  python _src/tools/route_km.py            (all route files)
  python _src/tools/route_km.py pune goa   (only these; others are kept)
"""
import json
import sys
import time
import urllib.request
from datetime import date
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / 'data'
POINTS = json.loads((DATA / 'points.json').read_text(encoding='utf-8'))
OUT = DATA / 'route_km'
UA = {'User-Agent': 'static-site-builder/1.0 (route distances)'}
# (key, label, lat, lon): the places moves usually start from
ORIGINS = [('csmt', 'South Mumbai (CSMT)'), ('andheri', 'Andheri'), ('thane', 'Thane'),
           ('office', 'Our office, Kalyan East'), ('nerul', 'Nerul, Navi Mumbai'), ('panvel', 'Panvel')]


def origin_point(key):
    if key == 'office':
        _, lat, lon, *_ = POINTS['hubs']['office']
    else:
        _, lat, lon, *_ = POINTS['localities'][key]
    return lat, lon


def get(url):
    for i in range(6):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90) as r:
                res = json.load(r)
            if res.get('code') == 'Ok':
                return res
            raise RuntimeError(res)
        except Exception:
            if i == 5:
                raise
            time.sleep(5 * (i + 1))


def build(slug, r):
    dlat, dlon = r['dest'][1], r['dest'][2]
    pts = [origin_point(k) for k, _ in ORIGINS] + [(dlat, dlon)]
    url = ('https://router.project-osrm.org/table/v1/driving/' + ';'.join(f'{lon},{lat}' for lat, lon in pts)
           + f'?sources={";".join(str(i) for i in range(len(ORIGINS)))}&destinations={len(ORIGINS)}&annotations=distance,duration')
    res = get(url)
    origins = {k: [label, round(res['distances'][i][0] / 1000, 1), round(res['durations'][i][0] / 60)]
               for i, (k, label) in enumerate(ORIGINS)}
    wps = [('Our office, Kalyan East', *origin_point('office'))] + [tuple(w) for w in r.get('waypoints', [])] + [(r['dest'][0], dlat, dlon)]
    res = get('https://router.project-osrm.org/route/v1/driving/' + ';'.join(f'{lon},{lat}' for _, lat, lon in wps) + '?overview=false')
    legs, total_km, total_min = [], 0, 0
    for (a, *_), (b, *_), leg in zip(wps, wps[1:], res['routes'][0]['legs']):
        km, mins = leg['distance'] / 1000, leg['duration'] / 60
        total_km += km
        total_min += mins
        legs.append([a, b, round(km, 1), round(mins), round(total_km, 1)])
    return {'dest': r['dest'][0], 'origins': origins, 'legs': legs, 'total_km': round(total_km, 1), 'total_min': round(total_min)}


def main(only):
    OUT.mkdir(exist_ok=True)
    note = ('OSRM (router.project-osrm.org) on OpenStreetMap road data. origins: [label, km, free-flow minutes]; '
            'legs: [from, to, km, free-flow minutes, cumulative km].')
    for f in sorted((DATA / 'routes').glob('*.json')):
        if only and f.stem not in only:
            continue
        r = json.loads(f.read_text(encoding='utf-8'))
        if not r.get('dest'):
            print(f'{f.stem}: no "dest" yet, skipped')
            continue
        o = build(f.stem, r)
        o['_built'] = date.today().isoformat()
        o['_source'] = note
        (OUT / f'{f.stem}.json').write_text(json.dumps(o, ensure_ascii=False, indent=1), encoding='utf-8')
        print(f'{f.stem}: from office {o["origins"]["office"][1]} km; legs ' + ', '.join(f'{b} {c}' for _, b, _, _, c in o['legs']))
        time.sleep(1)


if __name__ == '__main__':
    main(set(sys.argv[1:]))
