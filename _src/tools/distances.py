"""Build _src/data/distances.json: driving distance (km) and free-flow drive time (min)
from every locality to every hub/gateway, every other locality and the outstation points.

Source: OSRM routing engine (router.project-osrm.org) on OpenStreetMap road data.
Usage:  python _src/tools/distances.py
"""
import json
import urllib.request
from datetime import date
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / 'data'
pts = json.loads((DATA / 'points.json').read_text(encoding='utf-8'))
GROUP = {'loc': 'localities', 'hub': 'hubs', 'far': 'far'}
ids = [('loc', k) for k in pts['localities']] + [('hub', k) for k in pts['hubs']] + [('far', k) for k in pts['far']]
coords = [pts[GROUP[t]][k][1:3] for t, k in ids]
url = ('https://router.project-osrm.org/table/v1/driving/' + ';'.join(f'{lon},{lat}' for lat, lon in coords)
       + '?annotations=distance,duration')
req = urllib.request.Request(url, headers={'User-Agent': 'static-site-builder/1.0'})
with urllib.request.urlopen(req, timeout=120) as r:
    res = json.load(r)
assert res['code'] == 'Ok', res
out = {'_source': 'OSRM (router.project-osrm.org) on OpenStreetMap road data. Values are [one-way driving km, free-flow minutes without traffic].',
       '_built': date.today().isoformat(), 'localities': {}}
n_loc = len(pts['localities'])
for i, (_, slug) in enumerate(ids[:n_loc]):
    row = {'hubs': {}, 'localities': {}, 'far': {}}
    for j, (t, key) in enumerate(ids):
        if i == j:
            continue
        row[GROUP[t]][key] = [round(res['distances'][i][j] / 1000, 1), round(res['durations'][i][j] / 60)]
    out['localities'][slug] = row
(DATA / 'distances.json').write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')
for slug in ('kalyan', 'csmt', 'panvel', 'goregaon'):
    print(slug, out['localities'][slug]['far'], 'office', out['localities'][slug]['hubs']['office'])
