"""One-off helper: look up candidate coordinates on OpenStreetMap (Nominatim) to sanity-check points.py."""
import json, sys, time, urllib.parse, urllib.request
UA = {'User-Agent': 'static-site-builder/1.0'}
def geo(q):
    url = 'https://nominatim.openstreetmap.org/search?' + urllib.parse.urlencode({'q': q, 'format': 'json', 'limit': 1, 'countrycodes': 'in'})
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
        d = json.load(r)
    return (round(float(d[0]['lat']), 4), round(float(d[0]['lon']), 4), d[0]['display_name'][:70]) if d else None
for q in sys.argv[1:]:
    try: print(q, '->', geo(q))
    except Exception as e: print(q, 'ERR', e)
    time.sleep(1.1)
