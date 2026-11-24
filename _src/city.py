"""City (location) pages: /packers-and-movers-in-{slug}/

One JSON file per locality in _src/data/cities/{slug}.json becomes one page.
Read _src/data/cities/_SPEC.md for the field list and writing rules, and check a
file with:  python _src/tools/check_city.py {slug}

Shared data used here:
  data/distances.json   road km from every locality to freight hubs, highway
                        gateways and the other localities (built by tools/distances.py)
  data/region.json      heavy-vehicle hours and tolls per traffic zone, with sources
  data/places.json      indicative price bands and the intercity route list

Authored strings are plain text. The only markup allowed is a link written as
[label](/path/) and it is turned into an <a>. Everything else is escaped.
"""
import html
import json
import re
from pathlib import Path

import kit

SRC = Path(__file__).resolve().parent
CITY_DIR = SRC / 'data' / 'cities'
DIST = kit.load('distances.json')
POINTS = kit.load('points.json')
REGION = kit.load('region.json')
LINK_RE = re.compile(r'\[([^\]]+)\]\(([^)\s]+)\)')

VEHICLES = [
    ('Mini tempo (Tata Ace)', 'about 750 kg, 7 ft body'),
    ('Pickup (Bolero / Dost)', 'about 1.2 to 1.5 t, 8 to 9 ft body'),
    ('14 ft truck', 'about 3.5 to 4 t'),
    ('19 to 20 ft truck', 'about 7 to 9 t'),
    ('32 ft container', 'about 7 to 15 t by axle type'),
]
FIT = {'y': ('fit-y', 'i-check', 'Fits'), 't': ('fit-t', 'i-clock', 'Timed'), 'n': ('fit-n', 'i-x', 'No')}
KINDS = {
    'ban': 'Heavy trucks not allowed (police order)',
    'watch': 'Multi-axle trucks restricted in recent police orders',
    'slow': 'Peak traffic, slow roads',
    'ok': 'Workable',
    'best': 'Best loading window',
}
ZONE_GROUP = {'south-mumbai': 'city', 'mumbai': 'city', 'navi': 'city', 'thane': 'thane'}


def md(s):
    s = html.escape(s, quote=False)
    return LINK_RE.sub(lambda m: f'<a class="text-link" href="{m.group(2)}">{m.group(1)}</a>', s)


def paras(items, cls='rv'):
    return '\n'.join(f'<p class="{cls}">{md(p)}</p>' for p in items)


def load_cities():
    out = []
    if not CITY_DIR.exists():
        return out
    for f in sorted(CITY_DIR.glob('*.json')):
        c = json.loads(f.read_text(encoding='utf-8'))
        if c.get('slug') != f.stem:
            raise SystemExit(f'{f.name}: "slug" must be "{f.stem}"')
        out.append(c)
    order = [slug for a in kit.PLACES['areas'] for _, slug in a['localities']]
    out.sort(key=lambda c: order.index(c['slug']) if c['slug'] in order else 99)
    return out


def loc_name(slug):
    return POINTS['localities'][slug][0]


def km_text(km):
    return f'{km:.0f} km' if km >= 10 else f'{km:.1f} km'.replace('.0 km', ' km')


# ---------------------------------------------------------------- figures

def figure(c, key, cls='', sizes='(max-width: 1080px) 92vw, 60vw'):
    im = (c.get('images') or {}).get(key)
    if not im:
        return ''
    f, cr = im['file'], im['credit']
    w, h = im.get('width', 1400), im.get('height', 933)
    lic = f'<a href="{cr["license_url"]}" rel="license noopener" target="_blank">{html.escape(cr["license"])}</a>' if cr.get('license_url') else html.escape(cr['license'])
    changes = f' ({html.escape(cr["changes"])})' if cr.get('changes') else ''
    credit = (f'Photo: <a href="{cr["source_url"]}" rel="noopener" target="_blank">{html.escape(cr["author"])}</a>'
              f' / {html.escape(cr["source"])}, {lic}{changes}')
    return f'''<figure class="city-fig {cls} rv">
  <img src="assets/img/{f}-800.webp" srcset="assets/img/{f}-800.webp 800w, assets/img/{f}-1400.webp 1400w" sizes="{sizes}" width="{w}" height="{h}" alt="{html.escape(im["alt"], quote=True)}" loading="lazy">
  <figcaption><span>{md(im["caption"])}</span> <small class="fig-credit">{credit}</small></figcaption>
</figure>'''


def viz(title, sub, body, source, cls=''):
    return f'''<figure class="viz {cls} rv">
  <figcaption class="viz-head"><strong class="viz-title">{title}</strong><span class="viz-sub">{sub}</span></figcaption>
  {body}
  <p class="viz-source">{source}</p>
</figure>'''


# ---------------------------------------------------------------- chart 1: road distances

def distance_chart(c):
    slug, name = c['slug'], c['name']
    d = DIST['localities'][slug]
    hubs = (c.get('distance') or {}).get('hubs') or ['bhiwandi', 'apmc', 'jnpa', 'cargo', 'nmia']
    rows = lambda keys: [(POINTS['hubs'][k][0], d['hubs'][k][0], d['hubs'][k][1], k == 'office') for k in keys]
    near = [(loc_name(k), d['localities'][k][0], d['localities'][k][1], False) for k in c['nearby']]
    groups = [('Our base and nearby areas', rows(['office']) + near),
              ('Highways out of the region', rows([k for k, v in POINTS['hubs'].items() if v[3] == 'gateway'])),
              ('Freight points, for goods transport', rows(hubs))]
    top = max(km for _, items in groups for _, km, _, _ in items)
    scale = next(x for x in (20, 30, 40, 50, 60, 80, 100, 120, 150) if x >= top)
    out = []
    for gname, items in groups:
        out.append(f'<p class="bars-group">{gname}</p><ul class="bars">')
        for label, km, mins, base in sorted(items, key=lambda x: x[1]):
            tip = f'{label}: {km_text(km)} by road from {name}, about {mins} min with clear roads'
            out.append(f'<li class="bar-row" title="{html.escape(tip, quote=True)}"><span class="bar-label">{html.escape(label)}</span>'
                       f'<span class="bar-track"><i class="bar-fill{" bar-fill--base" if base else ""}" style="width:{km / scale * 100:.1f}%"></i></span>'
                       f'<span class="bar-val">{km_text(km)}</span></li>')
        out.append('</ul>')
    out.append(f'<p class="bars-axis" aria-hidden="true"><span>0</span><span>{scale // 2} km</span><span>{scale} km</span></p>')
    src = ('Source: Neha Logistics calculation on OpenStreetMap road data (OSRM routing), ' + '{{updated}}'
           + '. One-way driving distance from the ' + html.escape(POINTS['localities'][slug][3])
           + '. Map data © <a href="https://www.openstreetmap.org/copyright" rel="noopener" target="_blank">OpenStreetMap contributors</a>.')
    return viz(f'Road distance from {html.escape(name)} to nearby areas, highways and freight points',
               'Kilometres by the shortest drivable route. Hover or tap a bar for the clear-road drive time.',
               '\n'.join(out), src, 'viz--bars')


# ---------------------------------------------------------------- chart 2: 24-hour loading clock

def hour_label(h):
    h = h % 24
    if h == 0:
        return '12 am'
    if h == 12:
        return '12 pm'
    whole, half = int(h), ':30' if h % 1 else ''
    return f'{whole if whole <= 12 else whole - 12}{half} {"am" if h < 12 else "pm"}'


def clock_chart(c):
    name = c['name']
    zone = REGION['zones'][c['zone']]
    rows = [{'label': zone['row_label'], 'bands': zone['bands'], 'empty': zone.get('empty', '')}]
    rows += c['clock']['rows']
    used, out = [], []
    for r in rows:
        bands = []
        for b in r['bands']:
            a, z, kind = b[0], b[1], b[2]
            text = b[3] if len(b) > 3 else ''
            if kind not in used:
                used.append(kind)
            tip = f'{hour_label(a)} to {hour_label(z)}: {text or KINDS[kind]}'
            inner = f'<span>{html.escape(text)}</span>' if text and z - a >= 3 else ''
            bands.append(f'<i class="cband cband--{kind}" style="left:{a / 24 * 100:.2f}%;width:{(z - a) / 24 * 100:.2f}%" title="{html.escape(tip, quote=True)}" role="img" aria-label="{html.escape(tip, quote=True)}">{inner}</i>')
        empty = f'<em class="clock-empty">{html.escape(r["empty"])}</em>' if not bands and r.get('empty') else ''
        out.append(f'<div class="clock-row"><p class="clock-label">{html.escape(r["label"])}</p><div class="clock-track">{"".join(bands)}{empty}</div></div>')
    ticks = ''.join(f'<span style="left:{h / 24 * 100:.2f}%">{hour_label(h)}</span>' for h in (0, 3, 6, 9, 12, 15, 18, 21, 24))
    legend = ''.join(f'<li><i class="cband cband--{k}"></i>{KINDS[k]}</li>' for k in ('ban', 'watch', 'slow', 'ok', 'best') if k in used)
    body = (f'<div class="clock">{"".join(out)}<div class="clock-axis" aria-hidden="true">{ticks}</div></div>'
            f'<ul class="viz-legend">{legend}</ul>')
    srcs = ', '.join(f'<a href="{u}" rel="noopener nofollow" target="_blank">{html.escape(t)}</a>' for t, u in zone['sources'])
    src = (f'Police hours: {srcs}. Traffic and loading windows are Neha Logistics planning notes for {html.escape(name)}. '
           'Checked {{updated}}. Orders change, so confirm before you fix a time.')
    return viz(f'A 24-hour loading clock for {html.escape(name)}',
               'When trucks can move, when roads crawl, and when we prefer to load. Midnight to midnight.',
               body, src, 'viz--clock')


# ---------------------------------------------------------------- chart 3: vehicle fit grid

def fit_grid(c):
    f = c['fit']
    head = ''.join(f'<th scope="col">{html.escape(col)}</th>' for col in f['cols'])
    body = []
    for (veh, spec), codes in zip(VEHICLES, f['rows']):
        cells = []
        for code in codes:
            k, _, note = code.partition(':')
            cls, ic, word = FIT[k]
            cells.append(f'<td><span class="fit {cls}"><svg class="ic"><use href="#{ic}"/></svg>{html.escape(note or word)}</span></td>')
        body.append(f'<tr><th scope="row">{veh}<small>{spec}</small></th>{"".join(cells)}</tr>')
    table = (f'<div class="fit-wrap"><table class="fit-table"><thead><tr><th scope="col">Vehicle</th>{head}</tr></thead>'
             f'<tbody>{"".join(body)}</tbody></table></div>'
             '<ul class="viz-legend"><li><span class="fit fit-y"><svg class="ic"><use href="#i-check"/></svg>Fits</span> any time of day</li>'
             '<li><span class="fit fit-t"><svg class="ic"><use href="#i-clock"/></svg>Timed</span> only in the hours or on the approach noted</li>'
             '<li><span class="fit fit-n"><svg class="ic"><use href="#i-x"/></svg>No</span> use a smaller vehicle</li></ul>')
    return viz(f'Which vehicle fits where in {html.escape(c["name"])}',
               'Payloads are typical figures for each vehicle class.',
               table, 'Source: Neha Logistics move-planning notes for ' + html.escape(c['name']) + ', checked {{updated}}. Tell us your exact lane and gate and we will confirm the vehicle.', 'viz--fit')


# ---------------------------------------------------------------- trips and prices

def trip_band(c, key):
    if key in ('pune', 'nashik'):
        return 3
    if key in POINTS['localities']:
        other = ZONE_GROUP[ZONES[key]]
    else:
        other = POINTS['hubs'][key][4]
    return 1 if ZONE_GROUP[c['zone']] == other else 2


def trips_table(c, paths):
    pr = kit.PLACES['shift_prices']
    d = DIST['localities'][c['slug']]
    rows = []
    for key in c['trips']['rows']:
        if key in POINTS['localities']:
            km, label, p = d['localities'][key][0], loc_name(key), kit.city_path(key)
            label = f'<a href="{p}">{label}</a>' if p in paths else label
        elif key in POINTS.get('far', {}):
            km, label = d['far'][key][0], POINTS['far'][key][0]
            p = kit.route_path(key)
            label = f'<a href="{p}">{label}</a>' if p in paths else label
        else:
            km, label = d['hubs'][key][0], html.escape(POINTS['hubs'][key][0])
        band = trip_band(c, key)
        cells = ''.join(f'<td>{r[band]}</td>' for r in pr['rows'])
        rows.append(f'<tr><th scope="row">{label}</th><td>{km_text(km)}</td>{cells}</tr>')
    name = html.escape(c['name'])
    head = ''.join(f'<th scope="col">{r[0]}</th>' for r in pr['rows'])
    return (f'<div class="price-wrap price-wrap--white rv"><table class="price-table price-table--trips"><caption>Common moves from {name}: road distance and indicative shifting charges (2026)</caption>'
            '<thead><tr><th scope="col">' + f'{name} to' + f'</th><th scope="col">By road</th>{head}</tr></thead>'
            f'<tbody>{"".join(rows)}</tbody></table>'
            f'<p class="table-note">{pr["note"]} Distances are one-way road distances calculated on OpenStreetMap data. Charges are the price band for that kind of move, so treat them as a guide and ask for a written quote. '
            'Only need a vehicle and driver? See <a class="text-link" href="/tempo-service-in-mumbai/">tempo and truck hire</a>.</p></div>')


def route_list(c, paths):
    by = {slug: (city, km, transit, via) for city, slug, km, transit, via in kit.PLACES['routes']}
    out = []
    for slug in c['outstation']['routes']:
        city, km, transit, via = by[slug]
        p = kit.route_path(slug)
        name = f'<a href="{p}">Mumbai to {html.escape(city)}</a>' if p in paths else f'Mumbai to {html.escape(city)}'
        out.append(f'<li class="rv"><strong>{name}</strong><span>{km} · {transit}</span><small>{html.escape(via)}</small></li>')
    return '<ul class="city-routes">' + ''.join(out) + '</ul>'


def nearby(c, paths):
    d = DIST['localities'][c['slug']]['localities']
    items = []
    for slug in c['nearby']:
        p = kit.city_path(slug)
        label = f'{html.escape(loc_name(slug))} <small>{km_text(d[slug][0])}</small>'
        items.append(f'<li><a href="{p}">{label}</a></li>' if p in paths else f'<li>{label}</li>')
    return '<ul class="chips chips--km">' + ''.join(items) + '</ul>'


def credits(c):
    seen, items = set(), []
    for key in ('hero', 'intro', 'access', 'check'):
        im = (c.get('images') or {}).get(key)
        if not im or im['file'] in seen:
            continue
        seen.add(im['file'])
        cr = im['credit']
        lic = f'<a href="{cr["license_url"]}" rel="license noopener" target="_blank">{html.escape(cr["license"])}</a>' if cr.get('license_url') else html.escape(cr['license'])
        what = 'Top photo' if key == 'hero' else html.escape(im.get('credit_label') or im['alt'])
        items.append(f'<li>{what}: <a href="{cr["source_url"]}" rel="noopener" target="_blank">{html.escape(cr["author"])}</a>, {html.escape(cr["source"])}, {lic}'
                     + (f'. {html.escape(cr["changes"]).capitalize()}.' if cr.get('changes') else '.') + '</li>')
    srcs = ''.join(f'<li><a href="{u}" rel="noopener nofollow" target="_blank">{html.escape(t)}</a></li>'
                   for t, u in REGION['zones'][c['zone']]['sources'] + REGION['tolls']['sources'] + (c.get('sources') or []))
    return f'''<div class="credits rv">
  <div><h3>Photo credits</h3><ul>{"".join(items)}</ul></div>
  <div><h3>Sources we checked</h3><ul>{srcs}<li>Road distances: Neha Logistics calculation on <a href="https://www.openstreetmap.org/copyright" rel="noopener" target="_blank">OpenStreetMap</a> data</li></ul></div>
</div>'''


# ---------------------------------------------------------------- the page

def city_page(c, paths):
    slug, name = c['slug'], html.escape(c['name'])
    path = kit.city_path(slug)
    d = DIST['localities'][slug]
    imgs = c.get('images') or {}
    hero = imgs['hero']['file'] + '-1400.webp' if imgs.get('hero') else 'mumbai-suburbs-aerial-view-1400.webp'
    DOT, TEL, TEL_TEXT, WA = kit.DOT, kit.TEL, kit.TEL_TEXT, kit.WA

    glance_rows = [('From our Kalyan East base', f'{km_text(d["hubs"]["office"][0])} by road')] + [tuple(r) for r in c['glance']]
    glance = ''.join(f'<div><dt>{html.escape(k)}</dt><dd>{md(v)}</dd></div>' for k, v in glance_rows)
    moves = ''.join(f'<article class="feat-card rv"><span class="feat-n">{n:02d}</span><h3>{html.escape(t)}</h3><p>{md(p)}</p></article>'
                    for n, (t, p) in enumerate(c['moves']['items'], 1))
    areas = ''.join(f'<li class="rv"><span class="why-n">{n:02d}</span><div><h3>{html.escape(t)}</h3><p>{md(p)}</p></div></li>'
                    for n, (t, p) in enumerate(c['access']['areas'], 1))
    drivers = ''.join(f'<article class="info-card rv"><h3>{html.escape(t)}</h3><p>{md(p)}</p></article>' for t, p in c['pricing']['drivers'])
    by_slug = {s['slug']: s for s in kit.SERVICES}
    svcs = ''.join(f'<article class="feat-card rv"><span class="feat-n">{n:02d}</span><h3><a href="/{s}/">{html.escape(html.unescape(by_slug[s]["name"]))}</a></h3><p>{md(p)}</p></article>'
                   for n, (s, p) in enumerate(c['services']['items'], 1))
    checks = ''.join(f'<li class="rv"><svg class="ic"><use href="#i-check"/></svg> <span>{md(p)}</span></li>' for p in c['checklist']['items'])
    check_fig = figure(c, 'check', 'city-fig--tall', '(max-width: 1080px) 92vw, 42vw')

    content = f'''{kit.page_hero(c["h1"], md(c["lead"]), hero, kit.hero_btns(), c["facts"])}

<section class="sec" aria-labelledby="glance-title">
  <div class="container">
    <p class="side-label"><span>{name} at a glance</span></p>
    <div class="city-top">
      <div class="city-top-copy">
        <h2 id="glance-title" class="split">{html.escape(c["intro_h2"])}</h2>
        <p class="city-answer rv">{md(c["answer"])}</p>
        {paras(c["intro"])}
        <div class="btn-row rv"><a class="btn btn-black btn-arrow" href="#quote">Get a free quote {DOT}</a><a class="link-arrow" href="{WA}" target="_blank" rel="noopener">WhatsApp us <svg class="ic ic-sm"><use href="#i-arrow-ur"/></svg></a></div>
      </div>
      <aside class="glance rv" aria-label="Quick facts for {name}">
        <h3>Quick facts</h3>
        <dl>{glance}</dl>
        <p class="glance-note">Reviewed ''' + '{{updated}}' + f'''</p>
      </aside>
    </div>
    {figure(c, "intro", "city-fig--wide", "(max-width: 1320px) 92vw, 1240px")}
  </div>
</section>

<section class="sec sec--dark" aria-labelledby="moves-title">
  <div class="container sec-wrap">
    <p class="side-label"><span>What we move</span></p>
    <div class="sec-head">
      <h2 id="moves-title" class="split">{html.escape(c["moves"]["h2"])}</h2>
      <div class="sec-head-side rv"><p>{md(c["moves"]["text"])}</p></div>
    </div>
    <div class="feat-grid">{moves}</div>
  </div>
</section>

<section class="sec" aria-labelledby="access-title">
  <div class="container duo">
    <div class="duo-side">
      <p class="side-label"><span>Local access</span></p>
      <h2 id="access-title" class="split">{html.escape(c["access"]["h2"])}</h2>
      <p class="muted rv">{md(c["access"]["lead"])}</p>
    </div>
    <div>
      <div class="cprose">{paras(c["access"]["paras"])}</div>
      <ol class="why-list">{areas}</ol>
      {figure(c, "access", "", "(max-width: 1080px) 92vw, 56vw")}
    </div>
  </div>
</section>

<section class="sec sec--white" aria-labelledby="clock-title">
  <div class="container sec-wrap">
    <p class="side-label"><span>Timing</span></p>
    <div class="sec-head">
      <h2 id="clock-title" class="split">{html.escape(c["clock"]["h2"])}</h2>
      <div class="sec-head-side rv"><p>{md(c["clock"]["lead"])}</p></div>
    </div>
    {clock_chart(c)}
    <div class="cprose cprose--cols">{paras(c["clock"]["paras"])}</div>
  </div>
</section>

<section class="sec" aria-labelledby="fit-title">
  <div class="container sec-wrap">
    <p class="side-label"><span>Vehicle size</span></p>
    <div class="sec-head">
      <h2 id="fit-title" class="split">{html.escape(c["fit"]["h2"])}</h2>
      <div class="sec-head-side rv">{paras(c["fit"]["paras"], "")}</div>
    </div>
    {fit_grid(c)}
  </div>
</section>

<section class="sec sec--white" aria-labelledby="dist-title">
  <div class="container sec-wrap">
    <p class="side-label"><span>Distances</span></p>
    <div class="sec-head">
      <h2 id="dist-title" class="split">{html.escape(c["distance"]["h2"])}</h2>
      <div class="sec-head-side rv"><p>{md(c["distance"]["lead"])}</p></div>
    </div>
    <div class="viz-split">
      {distance_chart(c)}
      <div class="cprose">{paras(c["distance"]["paras"])}</div>
    </div>
  </div>
</section>

<section class="sec" aria-labelledby="price-title">
  <div class="container sec-wrap">
    <p class="side-label"><span>Charges</span></p>
    <div class="sec-head">
      <h2 id="price-title" class="split">{html.escape(c["pricing"]["h2"])}</h2>
      <div class="sec-head-side rv"><p>{md(c["pricing"]["lead"])}</p></div>
    </div>
    {trips_table(c, paths)}
    <div class="cprose cprose--cols cprose--gap">{paras(c["pricing"]["paras"])}</div>
    <div class="info-grid info-grid--plain">{drivers}</div>
  </div>
</section>

<section class="sec sec--dark" aria-labelledby="svc-title">
  <div class="container sec-wrap">
    <p class="side-label"><span>Services in {name}</span></p>
    <div class="sec-head">
      <h2 id="svc-title" class="split">{html.escape(c["services"]["h2"])}</h2>
      <div class="sec-head-side rv"><p>{md(c["services"]["text"])}</p></div>
    </div>
    <div class="feat-grid">{svcs}</div>
    <p class="svc-also rv">Only need a vehicle and a driver? See <a class="text-link" href="/tempo-service-in-mumbai/">tempo and truck hire</a>, <a class="text-link" href="/part-load-transport/">part load transport</a> and <a class="text-link" href="/full-truck-load-transport/">full truck load transport</a>.</p>
  </div>
</section>

<section class="sec" aria-labelledby="out-title">
  <div class="container duo">
    <div class="duo-side">
      <p class="side-label"><span>Outstation</span></p>
      <h2 id="out-title" class="split">{html.escape(c["outstation"]["h2"])}</h2>
      {paras(c["outstation"]["paras"], "muted rv")}
      <div class="btn-row rv"><a class="link-arrow" href="/intercity-transport/">All intercity routes <svg class="ic ic-sm"><use href="#i-arrow-ur"/></svg></a></div>
    </div>
    {route_list(c, paths)}
  </div>
</section>

<section class="sec sec--white" aria-labelledby="check-title">
  <div class="container story-grid{"" if check_fig else " story-grid--solo"}">
    {check_fig}
    <div class="story-copy">
      <p class="side-label"><span>Before you book</span></p>
      <h2 id="check-title" class="split">{html.escape(c["checklist"]["h2"])}</h2>
      <p class="rv">{md(c["checklist"]["text"])}</p>
      <ul class="about-points about-points--long">{checks}</ul>
    </div>
  </div>
</section>

{kit.quote_section(c.get("quote_option", "Local household"), "Get a Moving Quote for " + name, "Tell us what you are moving from or to " + name + ", and we will call you back with a clear price.")}

<section class="sec faq" aria-labelledby="faq-title">
  <div class="container duo">
    <div class="duo-side">
      <p class="side-label"><span>FAQ</span></p>
      <h2 id="faq-title" class="split">{html.escape(c["faq_h2"])}</h2>
      <p class="muted rv">Still unsure? Call or WhatsApp us and talk to a real person. More answers are on our <a class="text-link" href="/faq/">FAQ page</a>.</p>
      <div class="btn-row rv">
        <a class="btn btn-black" href="tel:{TEL}"><svg class="ic"><use href="#i-phone"/></svg> {TEL_TEXT}</a>
        <a class="btn btn-wa" href="{WA}" target="_blank" rel="noopener"><svg class="ic"><use href="#i-whatsapp"/></svg> WhatsApp</a>
      </div>
    </div>
    {kit.faq_list([(html.escape(q), md(a)) for q, a in c["faqs"]])}
  </div>
</section>

<section class="sec sec--tight" aria-labelledby="near-title">
  <div class="container sec-wrap">
    <p class="side-label"><span>Nearby areas</span></p>
    <div class="sec-head">
      <h2 id="near-title" class="split">Packers and Movers Near {name}</h2>
      <div class="sec-head-side rv"><p>{md(c["nearby_text"])}</p><a class="link-arrow" href="/areas-we-serve/">All areas we serve <svg class="ic ic-sm"><use href="#i-arrow-ur"/></svg></a></div>
    </div>
    {nearby(c, paths)}
    {credits(c)}
  </div>
</section>'''

    area = next(a for a in kit.PLACES['areas'] if any(s == slug for _, s in a['localities']))
    order = [s for a in kit.PLACES['areas'] for _, s in a['localities']].index(slug)
    schema_imgs = []
    for key, im in imgs.items():
        cr = im['credit']
        schema_imgs.append({'file': im['file'] + '-1400.webp', 'caption': im.get('caption') or im['alt'], 'author': cr['author'],
                            'license': cr.get('license_url') or cr['source_url'], 'source_url': cr['source_url'],
                            'credit': f'{cr["author"]} / {cr["source"]}', 'alt': im['alt']})
    meta = {
        'path': path, 'title': c['title'], 'description': c['description'],
        'og_title': f'Packers and Movers in {c["name"]} | Neha Logistics',
        'body_class': 'page-city', 'nav': 'areas',
        'breadcrumb': [['Home', '/'], ['Areas We Serve', '/areas-we-serve/'], [c['name'], path]],
        'priority': '0.8', 'sitemap_group': 'Areas we serve', 'sitemap_order': order + 2,
        'sitemap_label': f'Packers and Movers in {c["name"]}',
        'service': f'Packers and Movers in {c["name"]}', 'area': [c['name'], area['name'].split(',')[0]],
        'images': schema_imgs, 'updated': c.get('updated', kit.TODAY),
    }
    if imgs.get('hero'):
        meta['primary_image'] = imgs['hero']['file'] + '-1400.webp'
    return meta, content


CITIES = load_cities()
ZONES = {slug: None for slug in POINTS['localities']}
ZONES.update(REGION['locality_zones'])


def pages(paths):
    paths = set(paths) | {kit.city_path(c['slug']) for c in CITIES}
    return [city_page(c, paths) for c in CITIES]
