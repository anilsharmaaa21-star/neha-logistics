"""Neha Logistics page kit: shared building blocks for every page.

Used by build.py. Two ways to use it:

1. Tokens inside any page in _src/pages (hand-written pages):
     {{service_cards}}     photo cards for the six services (links to the service pages)
     {{steps}}             the four "how it works" cards
     {{quote_section}}     dark quote panel with the WhatsApp form (id="quote")
     {{quote_options}}     just the <option> list for a hand-written form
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
WA = 'https://wa.me/919203209423?text=Hi%20Neha%20Logistics%2C%20I%20need%20a%20transport%20quote.'
QUOTE_OPTIONS = ['Shop / office goods', 'Commercial / factory load', 'Local household', 'Domestic household',
                 'Part load (a few items)', 'Full truck load', 'Car', 'Bike']
DOT = '<span class="btn-dot"><svg class="ic"><use href="#i-arrow"/></svg></span>'
STEPS = [
    ('Share Your Load &amp; Get a Quote', 'Tell us what you are sending, the approximate weight and both addresses by phone or WhatsApp. You get a clear, written quotation.'),
    ('Right Vehicle, On Time', 'We send the right tempo, truck or container for your load, at the time agreed for pickup.'),
    ('Safe Loading &amp; Transport', 'Goods are loaded into the vehicle, secured with ropes and covers, and driven by an experienced driver with a lorry receipt.'),
    ('Delivery &amp; Confirmation', 'Your goods are delivered to the receiver, checked against the item list, and we confirm the delivery with you.'),
]


def esc(s):
    return html.escape(s, quote=True)


def load(name):
    return json.loads((SRC / 'data' / name).read_text(encoding='utf-8'))


SERVICES = load('services.json')
PLACES = load('places.json')


def city_path(slug):
    return f'/transport-services-in-{slug}/'


def route_path(slug):
    return f'/mumbai-to-{slug}-transport/'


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


def quote_section(selected='Local household', title='Get a Free Transport Quote in 2 Minutes',
                  text='Tell us what you are sending and where, and we will call you back with a clear price.'):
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
      <div class="field"><label for="qName">Your name</label><input id="qName" name="name" type="text" autocomplete="name" placeholder="e.g. Rahul Patil" required></div>
      <div class="field"><label for="qPhone">Mobile number</label><input id="qPhone" name="phone" type="tel" autocomplete="tel" inputmode="numeric" placeholder="10-digit mobile" pattern="[0-9]{{10}}" maxlength="10" required></div>
      <div class="field"><label for="qFrom">Pickup from</label><input id="qFrom" name="from" type="text" placeholder="e.g. Andheri East" required></div>
      <div class="field"><label for="qTo">Deliver to</label><input id="qTo" name="to" type="text" placeholder="e.g. Pune" required></div>
      <div class="field"><label for="qSize">What are you sending?</label><select id="qSize" name="size">{quote_options(selected)}</select></div>
      <div class="field"><label for="qDate">Pickup date</label><input id="qDate" name="date" type="date"></div>
      <div class="field field--full"><label for="qMsg">Anything else? <span class="opt">(optional)</span></label><textarea id="qMsg" name="msg" rows="2" placeholder="Approx. weight, number of items, vehicle size if you know it…"></textarea></div>
      <button class="btn btn-black btn-block field--full" type="submit"><svg class="ic"><use href="#i-whatsapp"/></svg> Get free quote on WhatsApp</button>
      <p class="form-msg field--full" id="formMsg" role="status" aria-live="polite"></p>
    </form>
  </div>
</section>'''


def cta_band(title="Need a Truck? Let's Make It Easy.",
             text='Tell us what you are sending and where. We will share a clear, written quote before anything is booked.'):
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
    items = SERVICES if items is None else items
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
    return ('<div class="price-wrap price-wrap--white rv"><table class="price-table"><caption>Road distance and usual transit time from Mumbai (full truck load)</caption>'
            '<thead><tr><th scope="col">Route</th><th scope="col">Distance</th><th scope="col">Transit time</th><th scope="col">Usual route</th></tr></thead><tbody>'
            + ''.join(rows) + '</tbody></table>'
            '<p class="table-note">Distances are approximate road distances from Mumbai. Transit times are for a dedicated truck in normal conditions; part loads usually take a day or two longer.</p></div>')


def home_routes(paths):
    out = []
    arrow = '<i class="dot-arrow"><svg class="ic"><use href="#i-arrow"/></svg></i>'
    for city, slug, km, transit, _ in PLACES['routes']:
        p = route_path(slug)
        href = p if p in paths else '#quote'
        out.append(f'<li><a href="{href}"><strong>Mumbai to {esc(city)}</strong><span>{km} · {transit}</span>{arrow}</a></li>')
    out.append(f'<li><a href="#quote" class="route-more"><strong>Your city not listed?</strong><span>Call {TEL_TEXT}</span>{arrow}</a></li>')
    return '<ul class="route-grid">\n' + '\n'.join(out) + '\n</ul>'


def price_table(rows=None, white=False):
    pr = PLACES['prices']
    picked = pr['rows'] if rows is None else [pr['rows'][i] for i in rows]
    head = ''.join(f'<th scope="col">{c}</th>' for c in pr['cols'])
    body = ''.join('<tr><th scope="row">' + r[0] + '</th>' + ''.join(f'<td>{c}</td>' for c in r[1:]) + '</tr>' for r in picked)
    return (f'<div class="price-wrap{" price-wrap--white" if white else ""} rv"><table class="price-table"><caption>{pr["caption"]}</caption>'
            f'<thead><tr>{head}</tr></thead><tbody>{body}</tbody></table><p class="table-note">{pr["note"]}</p></div>')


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
        '{{area_groups}}': lambda: area_groups(paths),
        '{{chips_mumbai}}': lambda: chips('mumbai', paths),
        '{{chips_navi}}': lambda: chips('navi', paths),
        '{{chips_thane}}': lambda: chips('thane', paths),
        '{{route_table}}': lambda: route_table(paths),
        '{{home_routes}}': lambda: home_routes(paths),
        '{{price_table}}': price_table,
        '{{nav_services}}': nav_services,
        '{{footer_services}}': footer_services,
    }
    for token, fn in reps.items():
        if token in text:
            text = text.replace(token, fn())
    return text


# ---------------------------------------------------------------- service pages

def service_page(s):
    i = SERVICES.index(s)
    path = f'/{s["slug"]}/'
    others = [SERVICES[(i + k) % len(SERVICES)] for k in (1, 2, 3)]
    sm, lg, alt2 = s['img2']
    has_prices = bool(s.get('prices'))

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
      <div class="sec-head-side rv"><p>Typical price ranges for a single trip. Your exact price depends on the vehicle, the distance and the load, so we always confirm it in a written quote first.</p>
      <a class="link-arrow" href="/#pricing">See the full price table <svg class="ic ic-sm"><use href="#i-arrow-ur"/></svg></a></div>
    </div>
    {price_table(s["prices"])}
  </div>
</section>'''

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
{prices}
<section class="sec{"" if has_prices else " sec--tight"}" aria-labelledby="how-title">
  <div class="container sec-wrap">
    <p class="side-label"><span>How It Works</span></p>
    <div class="sec-head">
      <h2 id="how-title" class="split">Your Shipment in Four Simple Steps</h2>
      <div class="sec-head-side rv"><p>A clear, planned process means no last-minute confusion on the day of pickup and no surprises on the bill.</p></div>
    </div>
    {steps()}
  </div>
</section>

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

<section class="sec sec--tight" aria-labelledby="more-title">
  <div class="container sec-wrap">
    <p class="side-label"><span>More Services</span></p>
    <div class="sec-head">
      <h2 id="more-title" class="split">Other Transport Services</h2>
      <div class="sec-head-side rv"><p>One team for local trips, intercity loads, vehicles and storage.</p><a class="btn btn-black btn-arrow" href="/services/">All services {DOT}</a></div>
    </div>
    {service_cards(others, three=True)}
  </div>
</section>'''

    meta = {
        'path': path, 'title': s['title'], 'description': s['description'],
        'og_title': s['title'].split('|')[0].strip() + ' | Neha Logistics',
        'body_class': 'page-service', 'nav': 'services',
        'breadcrumb': [['Home', '/'], ['Services', '/services/'], [html.unescape(s['name']), path]],
        'priority': '0.9', 'sitemap_group': 'Services', 'sitemap_order': i + 2,
        'sitemap_label': html.unescape(s['name']), 'service': html.unescape(s['name']),
    }
    return meta, content


def generated_pages():
    import city  # city pages live in city.py (one JSON per locality in data/cities)
    out = [service_page(s) for s in SERVICES]
    return out + city.pages([m['path'] for m, _ in out])
