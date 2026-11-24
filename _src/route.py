"""Route pages: /packers-and-movers-mumbai-to-{slug}/

One JSON file per route in _src/data/routes/{slug}.json becomes one page
(read _SPEC.md there first). The slug must be one of the routes in
places.json. Road distances come from data/route_km/{slug}.json, built by
python _src/tools/route_km.py from the "dest" and "waypoints" in the file.

The page is: hero, a direct answer with quick facts, the authored "sections"
(same format as service pages; blocks may also be {"route": "origins" | "legs" |
"modes" | "prices"}), the quote form, FAQs, related routes and photo credits.
"""
import html
import json
import sys
from pathlib import Path

import kit

SRC = Path(__file__).resolve().parent
ROUTE_DIR = SRC / 'data' / 'routes'
# transit ranges read "2 to 3 days" on the page (the data file writes "2–3 days")
ROUTES = {slug: (city, km, transit.replace('–', ' to '), via) for city, slug, km, transit, via in kit.PLACES['routes']}
SHIFT_COL = {'pune': 3, 'nashik': 3}   # routes with an owner price band column in shift_prices


def km_data():
    d = SRC / 'data' / 'route_km'
    return {f.stem: json.loads(f.read_text(encoding='utf-8')) for f in d.glob('*.json')} if d.exists() else {}


def load_routes():
    out = []
    if not ROUTE_DIR.exists():
        return out
    for f in sorted(ROUTE_DIR.glob('*.json')):
        r = json.loads(f.read_text(encoding='utf-8'))
        if r.get('slug') != f.stem:
            raise SystemExit(f'{f.name}: "slug" must be "{f.stem}"')
        if f.stem not in ROUTES:
            raise SystemExit(f'{f.name}: "{f.stem}" is not a route in places.json')
        out.append(r)
    order = list(ROUTES)
    return sorted(out, key=lambda r: order.index(r['slug']))


def hm(mins):
    h, m = divmod(int(mins), 60)
    return f'{h} h {m:02d} min' if h else f'{m} min'


# ---------------------------------------------------------------- route blocks (turned into kit block specs)

def route_block(kind, r, kd):
    name = r['name']
    src_osm = ('Source: Neha Logistics calculation on OpenStreetMap road data (OSRM routing), {{updated}}. '
               'Free-flow drive time, without traffic or stops; a loaded truck is slower. Map data © '
               '<a href="https://www.openstreetmap.org/copyright" rel="noopener" target="_blank">OpenStreetMap contributors</a>.')
    if kind == 'origins':
        rows = sorted(kd['origins'].items(), key=lambda kv: kv[1][1])
        return {'type': 'bars', 'unit': 'km', 'highlight': ['Our office, Kalyan East'],
                'title': f'Road distance to {html.escape(kd["dest"])} from six starting points',
                'sub': 'One-way driving kilometres by the shortest route, with the free-flow drive time.',
                'rows': [[label, km, f'about {hm(mins)} of driving', kit.city_path(k) if k != 'office' else ''] for k, (label, km, mins) in rows],
                'source': src_osm}
    if kind == 'legs':
        return {'type': 'bars', 'unit': 'km',
                'title': f'Kilometres along the drive from our office to {html.escape(name)}',
                'sub': 'Running total at each point on the usual highway, with the stretch since the previous point.',
                'rows': [[b, cum, f'+{km:g} km from {a.replace("Our office", "our office")}'] for a, b, km, mins, cum in kd['legs']],
                'source': src_osm}
    if kind == 'modes':
        city, km, transit, via = ROUTES[r['slug']]
        return {'type': 'table', 'caption': f'Dedicated truck or shared load, Mumbai to {html.escape(name)}',
                'cols': ['', 'Dedicated truck', 'Shared load (part load)'],
                'rows': [['Usual transit time', transit, 'usually 1 to 2 days more'],
                         ['Loading date', 'the day you choose', 'when the truck for that route fills'],
                         ['Who else is on the truck', 'nobody, only your goods', 'other customers\' goods, separately listed'],
                         ['Price basis', 'the whole vehicle', 'the space and weight you use'],
                         ['Usual highway', via, via]],
                'wrap': [1, 2],
                'note': 'Transit times are for normal road and weather conditions and start when loading is complete.'}
    if kind == 'prices':
        col = SHIFT_COL.get(r['slug'])
        if not col:
            raise SystemExit(f'{r["slug"]}: no owner price band for this route; leave out the "prices" block')
        pr = kit.PLACES['shift_prices']
        return {'type': 'table', 'caption': f'Indicative home shifting charges, Mumbai to {html.escape(name)} (2026)',
                'cols': ['Home size', 'Indicative charge'], 'rows': [[row[0], row[col]] for row in pr['rows']],
                'note': pr['note']}
    raise SystemExit(f'{r["slug"]}: unknown route block "{kind}"')


def related(r, paths):
    if r.get('related'):
        slugs = r['related']
    else:
        mine = kit._km(ROUTES[r['slug']][1])
        slugs = sorted((s for s in ROUTES if s != r['slug']), key=lambda s: abs(kit._km(ROUTES[s][1]) - mine))[:4]
    out = []
    for s in slugs:
        city, km, transit, via = ROUTES[s]
        p = kit.route_path(s)
        label = f'<a href="{p}">Mumbai to {html.escape(city)}</a>' if p in paths else f'Mumbai to {html.escape(city)}'
        out.append(f'<li class="rv"><strong>{label}</strong><span>{km} · {transit}</span><small>{html.escape(via)}</small></li>')
    return '<ul class="city-routes">' + ''.join(out) + '</ul>'


# ---------------------------------------------------------------- the page

def route_page(r, paths, kd):
    slug, name = r['slug'], r['name']
    if slug not in kd:
        raise SystemExit(f'{slug}: no road data, run  python _src/tools/route_km.py {slug}')
    path = kit.route_path(slug)
    city, km, transit, via = ROUTES[slug]
    k = kd[slug]
    DOT, WA = kit.DOT, kit.WA

    # authored sections, with route blocks expanded into chart / table specs
    secs = []
    for n, g in enumerate(r.get('sections', []), 1):
        g = dict(g)
        g['blocks'] = [route_block(b['route'], r, k) if 'route' in b else b for b in g.get('blocks', [])]
        secs.append(kit.guide_section(g, n))

    # measured road km (the same OSRM data as the charts), so the page never shows two different distances
    glance_rows = [('From South Mumbai (CSMT)', f'{round(k["origins"]["csmt"][1]):,} km by road'),
                   ('From our Kalyan East office', f'{round(k["origins"]["office"][1]):,} km by road'),
                   ('Transit, dedicated truck', transit),
                   ('Usual highway', via)] + [tuple(x) for x in r.get('glance', [])]
    glance = ''.join(f'<div><dt>{html.escape(a)}</dt><dd>{kit.md(b)}</dd></div>' for a, b in glance_rows)
    hero = r['hero'] + '-1400.webp'

    content = f'''{kit.page_hero(r["h1"], kit.md(r["lead"]), hero, kit.hero_btns(), r["facts"])}

<section class="sec" aria-labelledby="glance-title">
  <div class="container">
    <p class="side-label"><span>Mumbai to {html.escape(name)}</span></p>
    <div class="city-top">
      <div class="city-top-copy">
        <h2 id="glance-title" class="split">{r["intro_h2"]}</h2>
        <p class="city-answer rv">{kit.md(r["answer"])}</p>
        {kit.prose(r.get("intro", []))}
        <div class="btn-row rv"><a class="btn btn-black btn-arrow" href="#quote">Get a free quote {DOT}</a><a class="link-arrow" href="{WA}" target="_blank" rel="noopener">WhatsApp us <svg class="ic ic-sm"><use href="#i-arrow-ur"/></svg></a></div>
      </div>
      <aside class="glance rv" aria-label="Quick facts, Mumbai to {html.escape(name)}">
        <h3>Quick facts</h3>
        <dl>{glance}</dl>
        <p class="glance-note">Reviewed ''' + '{{updated}}' + f'''</p>
      </aside>
    </div>
  </div>
</section>
{"".join(secs)}

{kit.quote_section(r.get("quote_option", "Domestic household"), "Get a Quote, Mumbai to " + html.escape(name))}

<section class="sec faq" aria-labelledby="faq-title">
  <div class="container duo">
    <div class="duo-side">
      <p class="side-label"><span>FAQ</span></p>
      <h2 id="faq-title" class="split">{r["faq_h2"]}</h2>
      <p class="muted rv">More answers on our <a class="text-link" href="/faq/">moving questions page</a>, and every route on the <a class="text-link" href="/intercity-transport/">house shifting from Mumbai</a> page.</p>
    </div>
    {kit.faq_list([tuple(x) for x in r["faqs"]])}
  </div>
</section>

<section class="sec sec--tight" aria-labelledby="more-title">
  <div class="container duo">
    <div class="duo-side">
      <p class="side-label"><span>More Routes</span></p>
      <h2 id="more-title" class="split">Other Moves From Mumbai</h2>
      <p class="muted rv">{kit.md(r.get("related_text", "Routes of a similar length, with the usual transit time for a dedicated truck."))}</p>
    </div>
    {related(r, paths)}
  </div>
</section>
''' + '{{credits}}'

    meta = {
        'path': path, 'title': r['title'], 'description': r['description'],
        'og_title': r['title'].split('|')[0].strip() + ' | Neha Logistics',
        'body_class': 'page-route', 'nav': 'routes', 'updated': r.get('updated', kit.TODAY),
        'breadcrumb': [['Home', '/'], ['Intercity Transport', '/intercity-transport/'], [f'Mumbai to {name}', path]],
        'priority': '0.8', 'sitemap_group': 'Intercity routes', 'sitemap_order': list(ROUTES).index(slug),
        'sitemap_label': f'Packers and Movers Mumbai to {name}', 'service': f'Packers and Movers from Mumbai to {name}',
        'route_area': ['Mumbai', name], 'sources': r.get('sources', []),
    }
    return meta, content


def pages(paths):
    kd = km_data()
    need = ('name', 'title', 'description', 'h1', 'lead', 'facts', 'hero', 'intro_h2', 'answer', 'faq_h2', 'faqs')
    rs = [r for r in load_routes() if r['slug'] in kd and all(k in r for k in need)]
    all_paths = list(paths) + [kit.route_path(r['slug']) for r in rs]
    out = []
    for r in rs:
        # a half-written file (another writer at work) is skipped with its reason, not fatal for the build
        try:
            out.append(route_page(r, all_paths, kd))
        except (KeyError, SystemExit) as e:
            print(f'  !! route page {r["slug"]} skipped: {e!r}', file=sys.stderr)
    return out
