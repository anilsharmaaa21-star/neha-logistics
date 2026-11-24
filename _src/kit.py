"""Neha Logistics page kit: shared building blocks for every page.

Used by build.py. Two ways to use it:

1. Tokens inside any page in _src/pages (hand-written pages):
     {{service_cards}}     photo cards for the six services (links to the service pages)
     {{steps}}             the four "how it works" cards
     {{quote_section}}     dark quote panel with the quote form (Web3Forms email) (id="quote")
     {{quote_options}}     just the <option> list for a hand-written form
     {{sidebar_quote}}     compact sticky quote form for the blog post sidebar (id="quote")
     {{cta_band}}          photo call-to-action band
     {{area_groups}}       the three area blocks with locality chips (hub page)
     {{chips_mumbai}} {{chips_navi}} {{chips_thane}}   locality chips for one group
     {{route_table}}       table of all intercity routes (hub page)
     {{home_routes}}       the route list used on the home page
     {{price_table}}       the full indicative price table
   Partials (header/footer) also get {{nav_services}} and {{footer_services}}.

2. Data-driven pages: every entry in _src/data/services.json becomes a full
   service page through service_page(). City pages are built by city.py from
   one JSON file per locality in _src/data/cities/ (see _SPEC.md there).
   Route pages can be added the same way later.

Locality and route names link themselves as soon as a page with the matching
path exists, so nothing has to be re-linked by hand when new pages are added.
"""
import html
import json
from datetime import date
from pathlib import Path

SRC = Path(__file__).resolve().parent
TODAY = date.today().isoformat()
TEL = '+919203209423'
TEL_TEXT = '92032 09423'
WA = 'https://wa.me/919203209423?text=Hi%20Neha%20Logistics%2C%20I%20need%20a%20moving%20quote.'
QUOTE_OPTIONS = ['Local household', 'Domestic household', 'Office / shop shifting', 'Car', 'Bike',
                 'Goods transport (tempo / truck)', 'Part load (a few items)', 'Full truck load']
MAIN_SERVICES = 6   # the first six entries in services.json are the packers-and-movers services; the rest are goods transport
DOT = '<span class="btn-dot"><svg class="ic"><use href="#i-arrow"/></svg></span>'
STEPS = [
    ('Item List &amp; Written Quote', 'Share your item list, photos or a video call, and both addresses. You get a clear, written quotation before you book.'),
    ('Packing at Your Door', 'The crew arrives with cartons, bubble wrap, stretch film and blankets, and packs room by room with a label on every carton.'),
    ('Loading &amp; Transport', 'Heavy items go in first and everything is tied down. The vehicle is sized for your lane and travels with a lorry receipt.'),
    ('Unloading &amp; Placing', 'Goods are unloaded, checked against the item list and placed in the rooms you choose. Unpacking is done on request.'),
]


def esc(s):
    return html.escape(s, quote=True)


def load(name):
    return json.loads((SRC / 'data' / name).read_text(encoding='utf-8'))


SERVICES = [load(f'services/{slug}.json') for slug in load('services.json')['order']]
PLACES = load('places.json')


def city_path(slug):
    return f'/packers-and-movers-in-{slug}/'


def route_path(slug):
    return f'/packers-and-movers-mumbai-to-{slug}/'


# ---------------------------------------------------------------- blocks

def page_hero(h1, lead, img, btns='', facts=None):
    lines = ' '.join(f'<span class="hl">{x}</span>' for x in h1)
    facts_html = ''
    if facts:
        facts_html = '<ul class="hero-facts">' + ''.join(
            f'<li><svg class="ic"><use href="#i-check"/></svg> {esc(f)}</li>' for f in facts) + '</ul>'
    return f'''<section class="page-hero" aria-labelledby="page-title" style="--hero-img:url(assets/img/{img})">
  <div class="container">
    <div class="page-hero-copy">
      ''' + '{{breadcrumb}}' + f'''
      <h1 id="page-title" class="split">{lines}</h1>
      <p class="lead">{lead}</p>
      <div class="hero-btns">{btns}</div>
      {facts_html}
    </div>
  </div>
</section>'''


def hero_btns(quote_href='#quote'):
    return (f'<a class="btn btn-white btn-arrow" href="{quote_href}">Get a free quote {DOT}</a>'
            f'<a class="btn btn-ghost" href="tel:{TEL}"><svg class="ic"><use href="#i-phone"/></svg> Call {TEL_TEXT}</a>')


def quote_options(selected='Local household'):
    return ''.join(f'<option{" selected" if o == selected else ""}>{esc(o)}</option>' for o in QUOTE_OPTIONS)


def quote_section(selected='Local household', title='Get a Free Moving Quote in 2 Minutes',
                  text='Tell us what you are moving and where, and we will call you back with a clear price.'):
    return f'''<section class="quote" id="quote" aria-labelledby="quote-title">
  <div class="container quote-grid">
    <div class="quote-copy">
      <p class="side-label"><span>Free quote · No obligation</span></p>
      <h2 id="quote-title" class="split">{title}</h2>
      <p class="rv">{text} Prefer to talk? Call <a href="tel:{TEL}">92032 09423</a> or <a href="tel:+918828785358">88287 85358</a>.</p>
      <ul class="quote-contacts">
        <li class="rv"><a href="tel:{TEL}"><svg class="ic"><use href="#i-phone"/></svg><span><small>Call us</small>+91 92032 09423</span></a></li>
        <li class="rv"><a href="{WA}" target="_blank" rel="noopener"><svg class="ic"><use href="#i-whatsapp"/></svg><span><small>WhatsApp</small>Chat with our team</span></a></li>
      </ul>
    </div>
    <form class="quote-form rv" id="quoteForm" data-quote-form novalidate>
      <input type="checkbox" name="botcheck" class="hp-field" tabindex="-1" autocomplete="off" aria-hidden="true">
      <div class="field"><label for="qName">Your name</label><input id="qName" name="name" type="text" autocomplete="name" placeholder="e.g. Rahul Patil" required></div>
      <div class="field"><label for="qPhone">Mobile number</label><input id="qPhone" name="phone" type="tel" autocomplete="tel" inputmode="numeric" placeholder="10-digit mobile" pattern="[0-9]{{10}}" maxlength="10" required></div>
      <div class="field"><label for="qFrom">Pickup from</label><input id="qFrom" name="from" type="text" placeholder="e.g. Andheri East" required></div>
      <div class="field"><label for="qTo">Deliver to</label><input id="qTo" name="to" type="text" placeholder="e.g. Pune" required></div>
      <div class="field"><label for="qSize">What are you moving?</label><select id="qSize" name="size">{quote_options(selected)}</select></div>
      <div class="field"><label for="qDate">Pickup date</label><input id="qDate" name="date" type="date"></div>
      <div class="field field--full"><label for="qMsg">Anything else? <span class="opt">(optional)</span></label><textarea id="qMsg" name="msg" rows="2" placeholder="Home size, floor, lift, big items, or the goods and their weight…"></textarea></div>
      <button class="btn btn-black btn-block field--full" type="submit">Get my free quote <svg class="ic"><use href="#i-arrow"/></svg></button>
      <p class="form-msg field--full" id="formMsg" role="status" aria-live="polite"></p>
    </form>
  </div>
</section>'''


def sidebar_quote(selected='Local household'):
    """Compact quote form for the sticky sidebar on blog posts ({{sidebar_quote}}). Same handler as the big form."""
    return f'''<aside class="post-aside" aria-labelledby="sq-title">
  <div class="side-quote" id="quote">
    <p class="side-quote-label"><span></span>Free moving quote</p>
    <h2 id="sq-title" class="side-quote-title">Planning a move? Get a written price.</h2>
    <p class="side-quote-text">Share both addresses. We call back with a price and a vehicle that suits your lanes and the truck hours.</p>
    <form class="side-quote-form" data-quote-form data-form-name="Blog sidebar form" novalidate>
      <input type="checkbox" name="botcheck" class="hp-field" tabindex="-1" autocomplete="off" aria-hidden="true">
      <div class="field"><label for="sqName">Your name</label><input id="sqName" name="name" type="text" autocomplete="name" placeholder="e.g. Rahul Patil" required></div>
      <div class="field"><label for="sqPhone">Mobile number</label><input id="sqPhone" name="phone" type="tel" autocomplete="tel" inputmode="numeric" placeholder="10-digit mobile" pattern="[0-9]{{10}}" maxlength="10" required></div>
      <div class="side-quote-pair">
        <div class="field"><label for="sqFrom">Moving from</label><input id="sqFrom" name="from" type="text" placeholder="e.g. Kalyan" required></div>
        <div class="field"><label for="sqTo">Moving to</label><input id="sqTo" name="to" type="text" placeholder="e.g. Andheri" required></div>
      </div>
      <div class="field"><label for="sqSize">What are you moving?</label><select id="sqSize" name="size">{quote_options(selected)}</select></div>
      <button class="btn btn-black btn-block" type="submit">Get my free quote <svg class="ic"><use href="#i-arrow"/></svg></button>
      <p class="form-msg" role="status" aria-live="polite"></p>
    </form>
    <p class="side-quote-alt"><a href="tel:{TEL}"><svg class="ic"><use href="#i-phone"/></svg> Call us</a><a href="{WA}" target="_blank" rel="noopener"><svg class="ic"><use href="#i-whatsapp"/></svg> WhatsApp</a></p>
  </div>
</aside>'''

def cta_band(title="Planning a Move? Let's Make It Easy.",
             text='Tell us what you are moving and where. We will share a clear, written quote before anything is booked.'):
    return f'''<section class="cta-band" aria-labelledby="cta-title">
  <div class="container">
    <h2 id="cta-title" class="split">{title}</h2>
    <p class="rv">{text}</p>
    <div class="hero-btns rv">
      <a class="btn btn-white btn-arrow" href="/contact-us/#quote">Get a free quote {DOT}</a>
      <a class="btn btn-ghost" href="tel:{TEL}"><svg class="ic"><use href="#i-phone"/></svg> Call {TEL_TEXT}</a>
    </div>
  </div>
</section>'''


def service_cards(items=None, three=False):
    items = SERVICES[:MAIN_SERVICES] if items is None else items
    out = [f'<div class="svc-grid{" svc-grid--3" if three else ""}">']
    for s in items:
        n = SERVICES.index(s) + 1
        sizes = '(max-width: 760px) 92vw, 34vw' if three else '(max-width: 760px) 92vw, 56vw'
        out.append(f'''  <article class="svc-card rv">
    <img class="svc-photo" src="assets/img/{s["img"]}-800.webp" srcset="assets/img/{s["img"]}-800.webp 800w, assets/img/{s["img"]}-1400.webp 1400w" sizes="{sizes}" width="1400" height="933" alt="{esc(s["img_alt"])}" loading="lazy">
    <span class="svc-num">{n:02d}</span>
    <span class="svc-go" aria-hidden="true"><svg class="ic"><use href="#i-arrow-ur"/></svg></span>
    <div class="svc-copy">
      <h3><a href="/{s["slug"]}/">{esc(s["name"])}</a></h3>
      <p>{esc(s["short"])}</p>
    </div>
  </article>''')
    out.append('</div>')
    return '\n'.join(out)


def steps():
    return '<div class="step-grid">' + ''.join(
        f'<article class="step-card rv"><h3>{t}</h3><p>{p}</p></article>' for t, p in STEPS) + '</div>'


def faq_list(faqs, open_first=True):
    out = ['<div class="faq-list">']
    for i, (q, a) in enumerate(faqs):
        out.append(f'<details class="faq-item rv"{" open" if open_first and i == 0 else ""}>\n<summary>{q}</summary>\n<div class="faq-a"><p>{a}</p></div>\n</details>')
    out.append('</div>')
    return '\n'.join(out)


def chips(key, paths):
    area = next(a for a in PLACES['areas'] if a['key'] == key)
    items = []
    for name, slug in area['localities']:
        p = city_path(slug)
        items.append(f'<li><a href="{p}">{esc(name)}</a></li>' if p in paths else f'<li>{esc(name)}</li>')
    return '<ul class="chips">' + ''.join(items) + '</ul>'


def area_groups(paths):
    out = []
    for a in PLACES['areas']:
        out.append(f'''<article class="loc-row rv" id="{a["key"]}">
  <div>
    <span class="loc-count">{len(a["localities"])} localities</span>
    <h3>{a["h3"]}</h3>
  </div>
  <div>
    <p>{a["long"]}</p>
    {chips(a["key"], paths)}
  </div>
</article>''')
    return '<div class="loc-list">' + '\n'.join(out) + '</div>'


def route_table(paths):
    rows = []
    for city, slug, km, transit, via in PLACES['routes']:
        p = route_path(slug)
        label = f'Mumbai to {esc(city)}'
        name = f'<a href="{p}">{label}</a>' if p in paths else label
        rows.append(f'<tr><th scope="row">{name}</th><td>{km}</td><td>{transit}</td><td class="wrap">{via}</td></tr>')
    return ('<div class="price-wrap price-wrap--white rv"><table class="price-table"><caption>Road distance and usual transit time from Mumbai (dedicated truck)</caption>'
            '<thead><tr><th scope="col">Route</th><th scope="col">Distance</th><th scope="col">Transit time</th><th scope="col">Usual route</th></tr></thead><tbody>'
            + ''.join(rows) + '</tbody></table>'
            '<p class="table-note">Distances are approximate road distances from Mumbai. Transit times are for a dedicated truck in normal conditions. Shared loads usually take a day or two longer.</p></div>')


def home_routes(paths):
    out = []
    arrow = '<i class="dot-arrow"><svg class="ic"><use href="#i-arrow"/></svg></i>'
    for city, slug, km, transit, _ in PLACES['routes']:
        p = route_path(slug)
        href = p if p in paths else '#quote'
        out.append(f'<li><a href="{href}"><strong>Mumbai to {esc(city)}</strong><span>{km} · {transit}</span>{arrow}</a></li>')
    out.append(f'<li><a href="#quote" class="route-more"><strong>Your city not listed?</strong><span>Call {TEL_TEXT}</span>{arrow}</a></li>')
    return '<ul class="route-grid">\n' + '\n'.join(out) + '\n</ul>'


def shift_table(white=False):
    """Home shifting charges by home size."""
    pr = PLACES['shift_prices']
    head = ''.join(f'<th scope="col">{c}</th>' for c in pr['cols'])
    body = ''.join('<tr><th scope="row">' + r[0] + '</th>' + ''.join(f'<td>{c}</td>' for c in r[1:]) + '</tr>' for r in pr['rows'])
    return (f'<div class="price-wrap{" price-wrap--white" if white else ""} rv"><table class="price-table"><caption>{pr["caption"]}</caption>'
            f'<thead><tr>{head}</tr></thead><tbody>{body}</tbody></table><p class="table-note">{pr["note"]}</p></div>')


def price_table(rows=None, white=False):
    pr = PLACES['prices']
    picked = pr['rows'] if rows is None else [pr['rows'][i] for i in rows]
    head = ''.join(f'<th scope="col">{c}</th>' for c in pr['cols'])
    body = ''.join('<tr><th scope="row">' + r[0] + '</th>' + ''.join(f'<td>{c}</td>' for c in r[1:]) + '</tr>' for r in picked)
    return (f'<div class="price-wrap{" price-wrap--white" if white else ""} rv"><table class="price-table"><caption>{pr["caption"]}</caption>'
            f'<thead><tr>{head}</tr></thead><tbody>{body}</tbody></table><p class="table-note">{pr["note"]}</p></div>')


# ---------------------------------------------------------------- credited photos, charts and tables
# Used by the root pages (hand-written pages and the generated service pages).
#   {{fig:key}} / {{fig:key|wide}} / {{fig:key|tall}}   credited photo from data/images.json
#   {{chart:name}}   chart drawn from the data files (see NAMED_CHARTS)
#   {{table:name}}   table drawn from the data files (see NAMED_TABLES)
#   <!--block {JSON}-->   an authored chart, table or photo (see block())
#   {{credits}}      photo credits + sources for this page (filled in by build.py)

import re  # noqa: E402

IMAGES = load('images.json')
for _f in sorted((SRC / 'data' / 'images').glob('*.json')):   # one extra file per page: data/images/{page}.json
    for _k, _v in json.loads(_f.read_text(encoding='utf-8')).items():
        if not _k.startswith('_'):
            if _k in IMAGES:
                raise SystemExit(f'{_f.name}: image "{_k}" is already registered elsewhere')
            IMAGES[_k] = _v
LINK_RE = re.compile(r'\[([^\]]+)\]\(([^)\s]+)\)')
VEHICLES = [
    ('Mini tempo (Tata Ace)', 'about 750 kg, 7 ft body'),
    ('Pickup (Bolero / Dost)', 'about 1.2 to 1.5 t, 8 to 9 ft body'),
    ('14 ft truck', 'about 3.5 to 4 t'),
    ('19 to 20 ft truck', 'about 7 to 9 t'),
    ('32 ft container', 'about 7 to 15 t by axle type'),
]


def md(s):
    """Authored data text: HTML is kept as written, [label](/path/) becomes a link."""
    return LINK_RE.sub(lambda m: f'<a class="text-link" href="{m.group(2)}">{m.group(1)}</a>', str(s))


def image(key):
    if key not in IMAGES or key.startswith('_'):
        raise SystemExit(f'image "{key}" is not in _src/data/images.json')
    return IMAGES[key]


def credit_line(im):
    cr = im['credit']
    if cr.get('ai'):
        return 'AI-made illustration'
    lic = f'<a href="{cr["license_url"]}" rel="license noopener" target="_blank">{esc(cr["license"])}</a>' if cr.get('license_url') else esc(cr['license'])
    changes = f' ({esc(cr["changes"])})' if cr.get('changes') else ''
    return (f'Photo: <a href="{cr["source_url"]}" rel="noopener" target="_blank">{esc(cr["author"])}</a>'
            f' / {esc(cr["source"])}, {lic}{changes}')


def figure(key, cls='', alt=None, caption=None):
    """A photo with its caption and a visible credit line."""
    im = image(key)
    w, h = im.get('width', 1400), im.get('height', 933)
    cap = md(caption if caption is not None else im.get('caption', ''))
    mod = f' city-fig--{cls}' if cls else ''
    sizes = '(max-width: 1080px) 92vw, 80vw' if cls == 'wide' else '(max-width: 1080px) 92vw, 44vw'
    return f'''<figure class="city-fig root-fig{mod} rv">
  <img src="assets/img/{key}-800.webp" srcset="assets/img/{key}-800.webp 800w, assets/img/{key}-1400.webp 1400w" sizes="{sizes}" width="{w}" height="{h}" alt="{esc(alt or im["alt"])}" loading="lazy">
  <figcaption><span>{cap}</span> <small class="fig-credit">{credit_line(im)}</small></figcaption>
</figure>'''


def viz(title, sub, body, source, cls=''):
    return f'''<figure class="viz {cls} rv">
  <figcaption class="viz-head"><strong class="viz-title">{title}</strong><span class="viz-sub">{sub}</span></figcaption>
  {body}
  <p class="viz-source">{source}</p>
</figure>'''


def nice_scale(top):
    for p in range(0, 8):
        for base in (1, 1.5, 2, 2.5, 3, 4, 5, 6, 8):
            v = base * 10 ** p
            if v >= top:
                return v
    return top


def money(v):
    return f'₹{v / 1000:g}k' if v >= 1000 else f'₹{v:g}'


def num(v):
    return f'{v:,.0f}' if v >= 100 else f'{v:g}'


def bars(spec):
    """Horizontal bar chart. spec: title, sub, source, unit, groups [{name, rows [[label, value, note?, href?]]}] or rows,
    highlight: [labels drawn dark]."""
    groups = spec.get('groups') or [{'name': '', 'rows': spec['rows']}]
    unit = spec.get('unit', '')
    top = max(r[1] for g in groups for r in g['rows'])
    scale = spec.get('max') or nice_scale(top)
    hi = set(spec.get('highlight') or [])
    out = []
    for g in groups:
        if g.get('name'):
            out.append(f'<p class="bars-group">{md(g["name"])}</p>')
        out.append('<ul class="bars">')
        for r in g['rows']:
            label, val = r[0], r[1]
            note = r[2] if len(r) > 2 and r[2] else ''
            href = r[3] if len(r) > 3 and r[3] else ''
            name = f'<a href="{href}">{md(label)}</a>' if href else md(label)
            small = f' <small>{md(note)}</small>' if note else ''
            out.append(f'<li class="bar-row"><span class="bar-label">{name}{small}</span>'
                       f'<span class="bar-track"><i class="bar-fill{" bar-fill--base" if label in hi else ""}" style="width:{val / scale * 100:.1f}%"></i></span>'
                       f'<span class="bar-val">{num(val)}{(" " + unit) if unit else ""}</span></li>')
        out.append('</ul>')
    out.append(f'<p class="bars-axis" aria-hidden="true"><span>0</span><span>{num(scale / 2)}{(" " + unit) if unit else ""}</span><span>{num(scale)}{(" " + unit) if unit else ""}</span></p>')
    return viz(md(spec['title']), md(spec.get('sub', '')), '\n'.join(out), md(spec['source']), 'viz--bars')


def range_chart(spec):
    """Low-to-high ranges (price bands). spec: title, sub, source, money: true, groups [{name, rows [[label, lo, hi]]}]."""
    groups = spec.get('groups') or [{'name': '', 'rows': spec['rows']}]
    fmt = money if spec.get('money', True) else num
    top = max(r[2] for g in groups for r in g['rows'])
    scale = spec.get('max') or nice_scale(top)
    out = []
    for g in groups:
        if g.get('name'):
            out.append(f'<p class="bars-group">{md(g["name"])}</p>')
        out.append('<ul class="bars">')
        for label, lo, hi in g['rows']:
            out.append(f'<li class="bar-row"><span class="bar-label">{md(label)}</span>'
                       f'<span class="bar-track"><i class="bar-fill bar-fill--range" style="left:{lo / scale * 100:.1f}%;width:{(hi - lo) / scale * 100:.1f}%"></i></span>'
                       f'<span class="bar-val">{fmt(lo)} to {fmt(hi)}</span></li>')
        out.append('</ul>')
    out.append(f'<p class="bars-axis" aria-hidden="true"><span>0</span><span>{fmt(scale / 2)}</span><span>{fmt(scale)}</span></p>')
    return viz(md(spec['title']), md(spec.get('sub', '')), '\n'.join(out), md(spec['source']), 'viz--bars viz--range')


def clock(spec):
    """Timeline of the day. spec: title, sub, source, rows [{label, bands [[from, to, kind, text]], empty}],
    optional "hours": [first, last] to zoom in (default [0, 24]). kinds: ban, watch, slow, ok, best."""
    import city  # shares the clock helpers with the city pages
    h0, h1 = spec.get('hours', [0, 24])
    span = h1 - h0
    pos = lambda h: (h - h0) / span * 100
    used, out = [], []
    for r in spec['rows']:
        bands = []
        for b in r.get('bands', []):
            a, z, kind = b[0], b[1], b[2]
            text = b[3] if len(b) > 3 else ''
            if kind not in used:
                used.append(kind)
            tip = f'{city.hour_label(a)} to {city.hour_label(z)}: {text or city.KINDS[kind]}'
            inner = f'<span>{esc(text)}</span>' if text and (z - a) / span >= .12 else ''
            bands.append(f'<i class="cband cband--{kind}" style="left:{pos(a):.2f}%;width:{(z - a) / span * 100:.2f}%" title="{esc(tip)}" role="img" aria-label="{esc(tip)}">{inner}</i>')
        empty = f'<em class="clock-empty">{esc(r["empty"])}</em>' if not bands and r.get('empty') else ''
        out.append(f'<div class="clock-row"><p class="clock-label">{md(r["label"])}</p><div class="clock-track">{"".join(bands)}{empty}</div></div>')
    step = 3 if span > 12 else 2 if span > 6 else 1
    ticks = ''.join(f'<span style="left:{pos(h):.2f}%">{city.hour_label(h)}</span>' for h in range(int(h0), int(h1) + 1, step))
    legend = ''.join(f'<li><i class="cband cband--{k}"></i>{city.KINDS[k]}</li>' for k in ('ban', 'watch', 'slow', 'ok', 'best') if k in used)
    body = (f'<div class="clock" style="--tick:{step / span * 100:.4f}%">{"".join(out)}<div class="clock-axis" aria-hidden="true">{ticks}</div></div>'
            f'<ul class="viz-legend">{legend}</ul>')
    return viz(md(spec['title']), md(spec.get('sub', '')), body, md(spec['source']), 'viz--clock')


def table(spec):
    """Data table. spec: caption, cols, rows (first cell is the row heading), note, white (bool), wrap (column numbers that wrap)."""
    wrap = set(spec.get('wrap') or [])
    head = ''.join(f'<th scope="col">{md(c)}</th>' for c in spec['cols'])
    body = ''.join('<tr><th scope="row">' + md(r[0]) + '</th>' + ''.join(
        f'<td{" class=\"wrap\"" if i in wrap else ""}>{md(c)}</td>' for i, c in enumerate(r[1:], 1)) + '</tr>' for r in spec['rows'])
    note = f'<p class="table-note">{md(spec["note"])}</p>' if spec.get('note') else ''
    return (f'<div class="price-wrap{" price-wrap--white" if spec.get("white", True) else ""} rv"><table class="price-table">'
            f'<caption>{md(spec["caption"])}</caption><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>{note}</div>')


def _band(s):
    """'₹4,000 – ₹7,000' -> (4000, 7000)"""
    n = [int(x.replace(',', '')) for x in re.findall(r'[\d,]+', s)]
    return n[0], n[-1]


def _km(s):
    return int(re.findall(r'[\d,]+', s)[-1].replace(',', ''))


def chart_routes_km(paths):
    rows = sorted(PLACES['routes'], key=lambda r: _km(r[2]))
    rs = [[('Ahmedabad (Gujarat)' if slug == 'gujarat' else city), _km(km), transit,
           route_path(slug) if route_path(slug) in paths else ''] for city, slug, km, transit, _ in rows]
    return bars({'title': 'Road distance from Mumbai to the 23 cities we move households to',
                 'sub': 'Approximate one-way road kilometres, with the usual transit time for a dedicated truck.',
                 'unit': 'km', 'rows': rs,
                 'source': 'Source: Neha Logistics route planning list (distances rounded, usual highway routes), {{updated}}. Shared loads usually take one or two days longer.'})


def chart_areas_km(paths):
    import city
    groups = []
    for a in PLACES['areas']:
        rows = []
        for name, slug in a['localities']:
            km, mins = city.DIST['localities'][slug]['hubs']['office']
            p = city_path(slug)
            rows.append([name, round(km, 1), f'about {mins} min', p if p in paths else ''])
        groups.append({'name': a['name'], 'rows': sorted(rows, key=lambda r: r[1])})
    return bars({'title': 'How far each area is from our Kalyan East office',
                 'sub': 'One-way road kilometres from Malangad Road, with the clear-road drive time. Crews and vehicles start from here.',
                 'unit': 'km', 'groups': groups,
                 'source': 'Source: Neha Logistics calculation on OpenStreetMap road data (OSRM routing), {{updated}}. Map data © <a href="https://www.openstreetmap.org/copyright" rel="noopener" target="_blank">OpenStreetMap contributors</a>.'})


def chart_shift_prices(paths):
    pr = PLACES['shift_prices']
    groups = [{'name': col, 'rows': [[r[0], *_band(r[i])] for r in pr['rows']]} for i, col in enumerate(pr['cols'][1:], 1)]
    return range_chart({'title': 'Indicative home shifting charges by home size',
                        'sub': 'Each bar runs from the low to the high end of the usual price band. Packing material, labour and transport included.',
                        'groups': groups,
                        'source': 'Source: Neha Logistics indicative price bands, 2026. GST, society charges, tolls and optional insurance are extra. Your written quote is the final price.'})


def chart_vehicle_prices(paths):
    pr = PLACES['prices']
    rows = [r for r in pr['rows'] if not r[0].startswith('Bike')]
    groups = [{'name': col, 'rows': [[r[0], *_band(r[i])] for r in rows]} for i, col in enumerate(pr['cols'][1:], 1)]
    return range_chart({'title': 'Indicative vehicle hire charges per trip',
                        'sub': 'Vehicle, driver and fuel. Each bar runs from the low to the high end of the usual band.',
                        'groups': groups,
                        'source': 'Source: Neha Logistics indicative price bands, 2026. Tolls, loading labour, GST and optional insurance are extra.'})


def chart_truck_hours(paths):
    import city
    rows, srcs = [], []
    for key in ('south-mumbai', 'mumbai', 'thane', 'navi'):
        z = city.REGION['zones'][key]
        rows.append({'label': z['row_label'], 'bands': z['bands'], 'empty': z.get('empty', '')})
        srcs += [s for s in z['sources'] if s not in srcs]
    links = ', '.join(f'<a href="{u}" rel="noopener nofollow" target="_blank">{esc(t)}</a>' for t, u in srcs)
    return clock({'title': 'When heavy trucks may run in the Mumbai region',
                  'sub': 'Police limits on heavy and multi-axle trucks by area, midnight to midnight. Mini tempos and pickups are light vehicles.',
                  'rows': rows,
                  'source': f'Sources: {links}. Checked {city.REGION["checked"]}. Orders change, so confirm before you fix a time.'})


def table_vehicles(paths):
    use = ['A 1 RK, a single room, a few items or a bike', 'A 1 RK or a light 1 BHK', 'Most 1 BHK and 2 BHK homes',
           '2 BHK with heavy furniture, 3 BHK, a small office', '3 BHK and bigger, intercity moves, full truck loads']
    return table({'caption': 'Vehicles we use and what each one usually carries',
                  'cols': ['Vehicle', 'Typical payload and body', 'Usually right for'],
                  'rows': [[v, spec, u] for (v, spec), u in zip(VEHICLES, use)], 'wrap': [2],
                  'note': 'Payloads are typical figures for each vehicle class. The right vehicle also depends on your lane, gate and the time of day, so we confirm it after seeing your item list.'})


NAMED_CHARTS = {'routes_km': chart_routes_km, 'areas_km': chart_areas_km, 'shift_prices': chart_shift_prices,
                'vehicle_prices': chart_vehicle_prices, 'truck_hours': chart_truck_hours}
NAMED_TABLES = {'vehicles': table_vehicles,
                'shift_prices': lambda paths: shift_table(white=True), 'vehicle_prices': lambda paths: price_table(white=True),
                'routes': route_table}


def block(obj, paths=()):
    """Render one authored block: {"fig": key, "cls", "alt", "caption"}, {"chart": name}, {"table": name},
    or a full spec with "type": bars | range | clock | table."""
    if 'fig' in obj:
        return figure(obj['fig'], obj.get('cls', ''), obj.get('alt'), obj.get('caption'))
    if 'chart' in obj:
        return NAMED_CHARTS[obj['chart']](paths)
    if obj.get('type') == 'table' or 'cols' in obj:
        return table(obj)
    if 'table' in obj:
        return NAMED_TABLES[obj['table']](paths)
    kind = obj.get('type')
    if kind == 'bars':
        return bars(obj)
    if kind == 'range':
        return range_chart(obj)
    if kind == 'clock':
        return clock(obj)
    raise SystemExit(f'unknown block: {json.dumps(obj)[:120]}')


def expand_blocks(text, paths):
    def fig(m):
        key, _, cls = m.group(1).partition('|')
        return figure(key.strip(), cls.strip())
    text = re.sub(r'\{\{fig:([a-z0-9|-]+)\}\}', fig, text)
    text = re.sub(r'\{\{chart:([a-z_]+)\}\}', lambda m: NAMED_CHARTS[m.group(1)](paths), text)
    text = re.sub(r'\{\{table:([a-z_]+)\}\}', lambda m: NAMED_TABLES[m.group(1)](paths), text)

    def blk(m):
        try:
            obj = json.loads(m.group(1))
        except json.JSONDecodeError as e:
            raise SystemExit(f'bad <!--block--> JSON ({e}): {m.group(1)[:160]}')
        return block(obj, paths)
    return re.sub(r'<!--block\s*(\{.*?\})\s*-->', blk, text, flags=re.S)


IMG_REF = re.compile(r'(?:src="|url\()assets/img/([a-z0-9-]+?)-(?:800|1400|1600|2400)\.webp')


def used_images(content):
    """Registry keys of every photo in the page content, in order of appearance."""
    seen = []
    for k in IMG_REF.findall(content):
        if k in IMAGES and k not in seen:
            seen.append(k)
    return seen


def credits_html(content, sources=()):
    keys = used_images(content)
    hero = re.search(r'--hero-img:url\(assets/img/([a-z0-9-]+?)-(?:800|1400|1600|2400)\.webp', content)
    items = []
    for k in keys:
        im = IMAGES[k]
        what = 'Top photo' if hero and hero.group(1) == k else esc(im.get('credit_label') or im['alt'][:60])
        items.append(f'<li>{what}: {credit_line(im)[len("Photo: "):] if not im["credit"].get("ai") else credit_line(im)}.</li>')
    srcs = ''.join(f'<li><a href="{u}" rel="noopener nofollow" target="_blank">{md(t)}</a></li>' for t, u in sources)
    cols = f'<div><h3>Photo credits</h3><ul>{"".join(items)}</ul></div>' if items else ''
    if srcs:
        cols += f'<div><h3>Sources we checked</h3><ul>{srcs}</ul></div>'
    if not cols:
        return ''
    return f'''<section class="sec sec--tight" aria-label="Photo credits and sources">
  <div class="container"><div class="credits rv">
  {cols}
  </div></div>
</section>'''


def image_schema(content):
    """ImageObject entries for the credited photos on a page (AI illustrations are marked as such)."""
    out = []
    for k in used_images(content):
        im, cr = IMAGES[k], IMAGES[k]['credit']
        o = {"@type": "ImageObject", "contentUrl": f"https://nehalogistics.com/assets/img/{k}-1400.webp",
             "caption": re.sub(r'<[^>]+>|\[|\]\([^)]*\)', '', im.get('caption') or im['alt'])}
        if cr.get('ai'):
            o["digitalSourceType"] = "http://cv.iptc.org/newscodes/digitalsourcetype/trainedAlgorithmicMedia"
            o["creditText"] = "Illustration made with AI for Neha Logistics"
        else:
            o.update({"creator": {"@type": "Person", "name": cr['author']}, "creditText": f"{cr['author']} / {cr['source']}",
                      "copyrightNotice": cr['author'], "license": cr['license_url'], "acquireLicensePage": cr['source_url']})
        out.append(o)
    return out


def nav_services():
    return ''.join(f'<a href="/{s["slug"]}/">{esc(s["name"])}</a>' for s in SERVICES)


def footer_services():
    return ''.join(f'<li><a href="/{s["slug"]}/">{esc(s["name"])}</a></li>' for s in SERVICES)


def expand(text, paths):
    """Replace kit tokens in page content or partials."""
    reps = {
        '{{service_cards}}': service_cards,
        '{{steps}}': steps,
        '{{quote_section}}': quote_section,
        '{{quote_options}}': quote_options,
        '{{cta_band}}': cta_band,
        '{{sidebar_quote}}': sidebar_quote,
        '{{area_groups}}': lambda: area_groups(paths),
        '{{chips_mumbai}}': lambda: chips('mumbai', paths),
        '{{chips_navi}}': lambda: chips('navi', paths),
        '{{chips_thane}}': lambda: chips('thane', paths),
        '{{route_table}}': lambda: route_table(paths),
        '{{home_routes}}': lambda: home_routes(paths),
        '{{price_table}}': price_table,
        '{{shift_table}}': shift_table,
        '{{service_cards_all}}': lambda: service_cards(SERVICES, three=True),
        '{{nav_services}}': nav_services,
        '{{footer_services}}': footer_services,
    }
    for token, fn in reps.items():
        if token in text:
            text = text.replace(token, fn())
    return expand_blocks(text, paths)


# ---------------------------------------------------------------- service pages

def prose(items):
    """Authored body: a string is a paragraph; {"h3": text}, {"ul": [..]} and {"ol": [..]} are also allowed."""
    out = []
    for it in items:
        if isinstance(it, str):
            out.append(f'<p class="rv">{md(it)}</p>')
        elif 'h3' in it:
            out.append(f'<h3 class="rv">{md(it["h3"])}</h3>')
        else:
            tag = 'ol' if 'ol' in it else 'ul'
            out.append(f'<{tag} class="cprose-list rv">' + ''.join(f'<li>{md(x)}</li>' for x in it[tag]) + f'</{tag}>')
    return '\n'.join(out)


def guide_section(g, n, paths=()):
    """One guide section on a service page: heading, prose and its charts, tables or photos."""
    style = {'white': ' sec--white', 'dark': ' sec--dark', 'paper': ''}[g.get('style', 'paper')]
    layout = g.get('layout', 'split')
    lead = f'<div class="sec-head-side rv"><p>{md(g["lead"])}</p></div>' if g.get('lead') else ''
    # rendered later by expand(), which knows every page path (charts link to pages that exist)
    blocks = '\n'.join('<!--block ' + json.dumps(b, ensure_ascii=False) + '-->' for b in g.get('blocks', []))
    media = f'<div class="guide-media">{blocks}</div>' if blocks else ''
    return f'''
<section class="sec{style}" aria-labelledby="g{n}-title">
  <div class="container sec-wrap">
    <p class="side-label"><span>{esc(html.unescape(g["label"]))}</span></p>
    <div class="sec-head">
      <h2 id="g{n}-title" class="split">{g["h2"]}</h2>
      {lead}
    </div>
    <div class="guide guide--{layout}{"" if media else " guide--text"}">
      <div class="cprose">{prose(g.get("paras", []))}</div>
      {media}
    </div>
  </div>
</section>'''


def service_page(s):
    i = SERVICES.index(s)
    sections = {k: '' for k in ('intro', 'features', 'options', 'prices', 'how', 'faq')}
    for n, g in enumerate(s.get('sections', []), 1):
        sections[g.get('after', 'options')] += guide_section(g, n)
    path = f'/{s["slug"]}/'
    others = [SERVICES[(i + k) % len(SERVICES)] for k in (1, 2, 3)]
    sm, lg, alt2 = s['img2']
    has_prices = bool(s.get('prices')) or bool(s.get('shift_prices'))

    intro = ''.join(f'<p class="rv">{p}</p>' for p in s['intro'])
    points = ''.join(f'<li class="rv"><svg class="ic"><use href="#i-check"/></svg> {esc(p)}</li>' for p in s['points'])
    feats = ''.join(f'<article class="feat-card rv"><span class="feat-n">{n:02d}</span><h3>{esc(t)}</h3><p>{esc(d)}</p></article>'
                    for n, (t, d) in enumerate(s['features'], 1))
    opts = ''.join(f'<li class="rv"><span class="why-n">{n:02d}</span><div><h3>{esc(t)}</h3><p>{esc(d)}</p></div></li>'
                   for n, (t, d) in enumerate(s['options'], 1))
    good = ''.join(f'<li>{esc(g)}</li>' for g in s['good_for'])

    prices = ''
    if has_prices:
        prices = f'''
<section class="sec sec--white" aria-labelledby="price-title">
  <div class="container sec-wrap">
    <p class="side-label"><span>Pricing</span></p>
    <div class="sec-head">
      <h2 id="price-title" class="split">{s["price_h2"]}</h2>
      <div class="sec-head-side rv"><p>Typical price ranges. Your exact price depends on how much you are moving, the distance and the access at both ends, so we always confirm it in a written quote first.</p>
      <a class="link-arrow" href="/#pricing">See the full price table <svg class="ic ic-sm"><use href="#i-arrow-ur"/></svg></a></div>
    </div>
    {shift_table() if s.get("shift_prices") else price_table(s["prices"])}
  </div>
</section>'''

    # the "How it works" section loses its top padding only when it follows a plain paper section
    def last_style(where):
        gs = [g for g in s.get('sections', []) if g.get('after', 'options') == where]
        return gs[-1].get('style', 'paper') if gs else None
    before_how = last_style('prices') or ('white' if has_prices else None) or last_style('options') or 'paper'
    how_tight = ' sec--tight' if before_how == 'paper' else ''

    content = f'''{page_hero(s["h1"], s["lead"], s["img"] + "-1400.webp", hero_btns(), s["facts"])}

<section class="sec" aria-labelledby="intro-title">
  <div class="container story-grid">
    <div class="story-media rv rv-left">
      <img class="main-img" src="assets/img/{sm}" srcset="assets/img/{sm} 800w, assets/img/{lg} 1400w" sizes="(max-width: 1080px) 92vw, 42vw" width="1400" height="933" alt="{esc(alt2)}" loading="lazy">
    </div>
    <div class="story-copy">
      <p class="side-label"><span>{esc(s["label"])}</span></p>
      <h2 id="intro-title" class="split">{s["intro_h2"]}</h2>
      {intro}
      <ul class="about-points">{points}</ul>
      <div class="btn-row rv"><a class="btn btn-black btn-arrow" href="#quote">Get a free quote {DOT}</a><a class="link-arrow" href="{WA}" target="_blank" rel="noopener">WhatsApp us <svg class="ic ic-sm"><use href="#i-arrow-ur"/></svg></a></div>
    </div>
  </div>
</section>
{sections["intro"]}

<section class="sec sec--dark" aria-labelledby="feat-title">
  <div class="container sec-wrap">
    <p class="side-label"><span>What's Included</span></p>
    <div class="sec-head">
      <h2 id="feat-title" class="split">{s["feat_h2"]}</h2>
      <div class="sec-head-side rv"><p>{s["feat_text"]}</p></div>
    </div>
    <div class="feat-grid">{feats}</div>
  </div>
</section>
{sections["features"]}

<section class="sec" aria-labelledby="opt-title">
  <div class="container duo">
    <div class="duo-side">
      <p class="side-label"><span>Your Options</span></p>
      <h2 id="opt-title" class="split">{s["opt_h2"]}</h2>
      <p class="muted rv">{s["opt_text"]}</p>
      <p class="chips-title rv">Good for</p>
      <ul class="chips rv">{good}</ul>
    </div>
    <ol class="why-list">{opts}</ol>
  </div>
</section>
{sections["options"]}{prices}{sections["prices"]}
<section class="sec{how_tight}" aria-labelledby="how-title">
  <div class="container sec-wrap">
    <p class="side-label"><span>How It Works</span></p>
    <div class="sec-head">
      <h2 id="how-title" class="split">How a Move With Us Works</h2>
      <div class="sec-head-side rv"><p>A clear, planned process means no last-minute confusion on the day of pickup and no surprises on the bill.</p></div>
    </div>
    {steps()}
  </div>
</section>
{sections["how"]}
{quote_section(s["quote_option"], "Get a Quote for " + s["name"])}

<section class="sec faq" aria-labelledby="faq-title">
  <div class="container duo">
    <div class="duo-side">
      <p class="side-label"><span>FAQ</span></p>
      <h2 id="faq-title" class="split">{s["faq_h2"]}</h2>
      <p class="muted rv">Still unsure? Call or WhatsApp us and talk to a real person. More answers are on our <a class="text-link" href="/faq/">FAQ page</a>.</p>
      <div class="btn-row rv">
        <a class="btn btn-black" href="tel:{TEL}"><svg class="ic"><use href="#i-phone"/></svg> {TEL_TEXT}</a>
        <a class="btn btn-wa" href="{WA}" target="_blank" rel="noopener"><svg class="ic"><use href="#i-whatsapp"/></svg> WhatsApp</a>
      </div>
    </div>
    {faq_list(s["faqs"])}
  </div>
</section>
{sections["faq"]}

<section class="sec sec--tight" aria-labelledby="more-title">
  <div class="container sec-wrap">
    <p class="side-label"><span>More Services</span></p>
    <div class="sec-head">
      <h2 id="more-title" class="split">Other Services</h2>
      <div class="sec-head-side rv"><p>One team for house and office moves, vehicles, storage and goods transport.</p><a class="btn btn-black btn-arrow" href="/services/">All services {DOT}</a></div>
    </div>
    {service_cards(others, three=True)}
  </div>
</section>
{{{{credits}}}}'''

    meta = {
        'path': path, 'title': s['title'], 'description': s['description'],
        'og_title': s['title'].split('|')[0].strip() + ' | Neha Logistics',
        'body_class': 'page-service', 'nav': 'services',
        'breadcrumb': [['Home', '/'], ['Services', '/services/'], [html.unescape(s['name']), path]],
        'priority': '0.9', 'sitemap_group': 'Services', 'sitemap_order': i + 2,
        'sitemap_label': html.unescape(s['name']), 'service': html.unescape(s['name']),
        'sources': s.get('sources', []),
    }
    return meta, content


def generated_pages():
    import city  # city pages live in city.py (one JSON per locality in data/cities)
    import route  # route pages live in route.py (one JSON per route in data/routes)
    out = [service_page(s) for s in SERVICES]
    svc_paths = [m['path'] for m, _ in out]
    routes = route.pages(svc_paths)
    out += city.pages(svc_paths + [m['path'] for m, _ in routes])   # city pages link the route pages that exist
    return out + routes
