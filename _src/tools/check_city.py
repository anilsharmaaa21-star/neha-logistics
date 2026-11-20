"""Check one city page before it is built.

  python _src/tools/check_city.py kalyan          (or several slugs, or "all")

Renders the page in memory (nothing is written to the site) and reports:
ERRORS (must fix) and WARNINGS (look at each one), then the word count.
Target: 2,400 to 2,800 words of content, no errors. The count covers headings,
paragraphs, cards, lists and FAQs. Chart labels, tables, photo credits and the
source list are left out, so the full page runs about 700 words longer.
"""
import html
import json
import re
import sys
from pathlib import Path

SRC = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SRC))
import city  # noqa: E402
import kit  # noqa: E402

IMG = SRC.parent / 'assets' / 'img'
SERVICE_SLUGS = [s['slug'] for s in kit.SERVICES]
MAIN_SLUGS = SERVICE_SLUGS[:kit.MAIN_SERVICES]
ALL_CITY = list(city.POINTS['localities'])
KNOWN = {'/', '/services/', '/areas-we-serve/', '/intercity-transport/', '/faq/', '/contact-us/', '/about-us/'} \
    | {f'/{s}/' for s in SERVICE_SLUGS} | {kit.city_path(s) for s in ALL_CITY}
ROUTES = [r[1] for r in kit.PLACES['routes']]

BANNED = [
    'additionally', 'align with', 'bolster', 'crucial', 'deep dive', 'delve', 'emphasiz', 'enduring', 'enhanc', 'foster', 'garner',
    'highlight', 'interplay', 'intricate', 'intricacies', 'landscape', 'meticulous', 'pivotal', 'quietly', 'robust', 'showcas',
    'tapestry', 'testament', 'underscor', 'valuable', 'vibrant', 'boasts', 'nestled', 'in the heart of', 'renowned', 'stunning',
    'breathtaking', 'seamless', 'hassle', 'bustling', 'world-class', 'world class', 'cutting-edge', 'state-of-the-art', 'unparalleled',
    'look no further', 'one-stop', 'one stop', 'rest assured', 'peace of mind', 'top-notch', 'when it comes to', 'serves as', 'stands as',
    'not just', 'not only', 'more than just', "isn't just", 'moreover', 'furthermore', 'in conclusion', "in today's", 'leverage',
    'streamline', 'tailored', 'comprehensive', 'elevate', 'unlock', 'game-changer', 'game changer', 'trusted partner', 'reliable partner',
    'plays a', 'a wide range', 'wide array', 'diverse', 'ever-evolving', 'fast-paced', 'second to none', 'go-to', 'unmatched',
    'best-in-class', 'premier', 'effortless', 'realm', 'myriad', 'plethora', 'testimony', 'thriving', 'strategically located',
    'strategic location', 'stress-free', 'stress free', 'worry-free', 'like our own', 'trained professionals', 'verified staff',
]
WARN_WORDS = ['ensure', 'ensuring', 'whether you', 'key ', 'actually', 'simply', 'truly', 'very ', 'really', 'honestly', 'smooth',
              'guarantee', 'cheapest', 'lowest price', 'fastest', 'always on time', '24/7', '24x7', 'years of experience', 'expert team',
              'experienced team', 'fleet of', 'thousands of', 'hundreds of', 'customers trust', 'best transport', 'leading', 'number one', 'no. 1']
SKIP_KEYS = {'slug', 'zone', 'images', 'sources', 'updated', 'quote_option', 'hide', 'hubs'}
# leftovers from the transport-only version of the site (18 Nov 2026): we DO pack now
OLD_POSITION = [r'\b(do|does|did) not pack\b', r"\bdon't pack\b", r'\bnot packers\b', r'packing (is|stays) (yours|with you)', r'\byou pack\b',
                r'transport only', r'transport job\b', r'packed and ready (when|before)', r'(wrapped|packed) before the (tempo|vehicle|truck) (arrives|reaches)',
                r'transport services in', r'packing is done by you', r'keep (your )?goods packed']


def strings(node, path=''):
    """Yield (path, text) for every authored string."""
    if isinstance(node, str):
        yield path, node
    elif isinstance(node, list):
        for i, v in enumerate(node):
            yield from strings(v, f'{path}[{i}]')
    elif isinstance(node, dict):
        for k, v in node.items():
            if k in SKIP_KEYS or (k == 'rows' and path.endswith(('fit', 'trips'))) or (k in ('routes',) and path.endswith('outstation')) or (k == 'nearby'):
                continue
            yield from strings(v, f'{path}.{k}' if path else k)


def text_of(markup, prose_only=False):
    markup = re.sub(r'<form\b.*?</form>', ' ', markup, flags=re.S)
    if prose_only:  # leave out chart chrome, tables, photo credits and the source list
        for pat in (r'<figure class="viz.*?</figure>', r'<table.*?</table>', r'<p class="table-note">.*?</p>', r'<small class="fig-credit">.*?</small>',
                    r'<div class="credits.*?</div>\s*</div>', r'<nav class="crumbs.*?</nav>', r'<ul class="city-routes">.*?</ul>'):
            markup = re.sub(pat, ' ', markup, flags=re.S)
    markup = re.sub(r'<(script|style)\b.*?</\1>', ' ', markup, flags=re.S)
    markup = re.sub(r'\{\{[a-z_]+\}\}', ' ', markup)
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', markup))).strip()


def words(s):
    return [w for w in s.split() if re.search(r'[A-Za-z0-9]', w)]


def sentences(c):
    names = sorted({v[0] for v in city.POINTS['localities'].values()} | {'Belapur'}, key=len, reverse=True)
    out = set()
    for _, s in strings(c):
        s = city.LINK_RE.sub(r'\1', s)
        for sent in re.split(r'(?<=[.?!])\s+', s):
            for n in names:
                sent = sent.replace(n, 'X')
            norm = re.sub(r'[^a-z0-9 ]', '', sent.lower()).strip()
            if len(norm.split()) >= 9:
                out.add(norm)
    return out


def check(slug):
    f = city.CITY_DIR / f'{slug}.json'
    if not f.exists():
        return [f'{f.name} does not exist'], [], 0
    try:
        c = json.loads(f.read_text(encoding='utf-8'))
    except json.JSONDecodeError as e:
        return [f'invalid JSON: {e}'], [], 0
    E, W = [], []
    name = c.get('name', '')

    def need(cond, msg, warn=False):
        if not cond:
            (W if warn else E).append(msg)

    for k in ('slug', 'name', 'zone', 'title', 'description', 'h1', 'lead', 'facts', 'intro_h2', 'answer', 'intro', 'glance', 'moves', 'access',
              'clock', 'fit', 'distance', 'trips', 'pricing', 'services', 'outstation', 'checklist', 'faq_h2', 'faqs', 'nearby', 'nearby_text', 'images'):
        need(k in c, f'missing field "{k}"')
    if E:
        return E, W, 0
    need(c['slug'] == slug, 'slug does not match the file name')
    need(c['name'] == city.POINTS['localities'][slug][0], f'name must be "{city.POINTS["localities"][slug][0]}"')
    need(c['zone'] == city.REGION['locality_zones'][slug], f'zone must be "{city.REGION["locality_zones"][slug]}"')
    need(len(c['title']) <= 60, f'title is {len(c["title"])} characters (max 60)')
    need(120 <= len(c['description']) <= 160, f'description is {len(c["description"])} characters (120 to 160)')
    kw = f'packers and movers in {name}'.lower()
    for fld in ('title', 'answer'):
        need(kw in c[fld].lower(), f'"{kw}" should appear in {fld}', warn=True)
    need(kw in ' '.join(c['h1']).lower(), f'h1 should read "Packers and Movers in {name}"')
    need(c['title'].lower().startswith(kw), f'title should start "Packers and Movers in {name}"')
    blob_low = json.dumps(c, ensure_ascii=False).lower()
    for phrase in (f'home shifting in {name}', f'movers and packers in {name}'):
        need(phrase.lower() in blob_low, f'use the phrase "{phrase}" once, naturally', warn=True)
    need(blob_low.count(kw) <= 9, f'"{kw}" appears {blob_low.count(kw)} times. Keep it to 9 or fewer so the page does not read as stuffed')
    need(len(c['facts']) == 3, 'facts: exactly 3 hero pills')
    need(4 <= len(c['glance']) <= 5, 'glance: 4 or 5 rows')
    need(2 <= len(c['intro']) <= 4, 'intro: 2 to 4 paragraphs')
    need(5 <= len(c['moves']['items']) <= 6, 'moves.items: 5 or 6 cards')
    need(4 <= len(c['access']['areas']) <= 6, 'access.areas: 4 to 6 sub-areas')
    need(len(c['pricing']['drivers']) == 4, 'pricing.drivers: exactly 4 cards')
    need(len(c['services']['items']) == 6 and sorted(s for s, _ in c['services']['items']) == sorted(MAIN_SLUGS), f'services.items: one entry for each of {MAIN_SLUGS}')
    need(5 <= len(c['checklist']['items']) <= 6, 'checklist.items: 5 or 6')
    need(7 <= len(c['faqs']) <= 8, 'faqs: 7 or 8')
    need(5 <= len(c['nearby']) <= 7 and all(s in ALL_CITY and s != slug for s in c['nearby']), 'nearby: 5 to 7 valid locality slugs (not this one)')
    need(5 <= len(c['outstation']['routes']) <= 7 and all(r in ROUTES for r in c['outstation']['routes']), f'outstation.routes: 5 to 7 of {ROUTES}')
    trip_keys = set(ALL_CITY) | set(city.POINTS['hubs']) | set(city.POINTS['far'])
    need(6 <= len(c['trips']['rows']) <= 8 and all(k in trip_keys and k != slug for k in c['trips']['rows']), 'trips.rows: 6 to 8 valid keys (locality slugs, hub keys, pune, nashik)')
    fit = c['fit']
    need(3 <= len(fit['cols']) <= 4, 'fit.cols: 3 or 4 local situations')
    need(len(fit['rows']) == 5 and all(len(r) == len(fit['cols']) and all(x.split(':')[0] in 'ytn' and x for x in r) for r in fit['rows']),
         'fit.rows: 5 rows (one per vehicle, smallest first), one code per column: "y", "t", "n", or with a short note like "t:after 9 pm"')
    for r in fit['rows']:
        for x in r:
            need(len(x.partition(':')[2]) <= 16, f'fit note too long (max 16 characters): {x}')
    need(1 <= len(c['clock']['rows']) <= 3, 'clock.rows: 1 to 3 rows of your own (the police row is added automatically)')
    for r in c['clock']['rows']:
        last = 0
        for b in r['bands']:
            need(0 <= b[0] < b[1] <= 24 and b[2] in city.KINDS and b[0] >= last, f'clock band wrong or overlapping: {b}')
            last = b[1]
    imgs = c['images']
    need(sum(k in imgs for k in ('intro', 'access', 'check')) >= 2, 'images: at least two of intro / access / check (three is better)')
    need('hero' in imgs, 'images.hero missing (the page falls back to a generic photo)', warn=True)
    for k, im in imgs.items():
        need(k in ('hero', 'intro', 'access', 'check'), f'images: unknown slot "{k}"')
        for size in (800, 1400):
            need((IMG / f'{im["file"]}-{size}.webp').exists(), f'image file missing: {im["file"]}-{size}.webp')
        need(8 <= len(im.get('alt', '').split()) <= 28 and 'WRITE' not in im.get('alt', ''), f'images.{k}.alt: 8 to 28 words describing what is in the photo')
        need(im.get('caption') and 'WRITE' not in im['caption'], f'images.{k}.caption missing')
        cr = im.get('credit', {})
        need(all(cr.get(x) for x in ('author', 'license', 'source', 'source_url')), f'images.{k}.credit incomplete')
        need(im['file'].startswith(slug) or k == 'hero', f'images.{k}.file should start with "{slug}-"', warn=True)

    # prose lint
    for path, s in strings(c):
        low = s.lower()
        for ch, label in (('—', 'em dash'), ('–', 'en dash'), (' -- ', 'double hyphen'), ('’', 'curly apostrophe'), ('“', 'curly quote'), ('”', 'curly quote'), ('…', 'ellipsis character')):
            need(ch not in s, f'{path}: {label} found. Use plain punctuation ("7 am to 11 am", straight quotes)')
        need('<' not in s and '&amp;' not in s, f'{path}: no HTML in text. Links are written [label](/path/)')
        for pat in OLD_POSITION:
            if re.search(pat, low):
                E.append(f'{path}: left over from the transport-only version ("{pat}"): {s[:90]}')
        for b in BANNED:
            if re.search(r'\b' + re.escape(b), low):
                E.append(f'{path}: AI or sales wording "{b}" in: {s[:90]}')
        for b in WARN_WORDS:
            if re.search(r'\b' + re.escape(b.strip()) + r'\b', low):
                W.append(f'{path}: check "{b.strip()}" in: {s[:90]}')
        for m in city.LINK_RE.finditer(s):
            href = m.group(2)
            need(href in KNOWN or href.startswith(('tel:', 'https://wa.me/')), f'{path}: link target not on the site: {href}')
        need(not re.search(r'\bWhether\b', s), f'{path}: sentence built on "Whether ..."', warn=True)
        need(low.count(';') == 0, f'{path}: semicolon. Use two sentences', warn=True)
    blob = ' '.join(s for _, s in strings(c))
    need(blob.count('!') == 0, 'exclamation marks found')
    need(len(re.findall(r'\[[^\]]+\]\(/', blob)) >= 6, 'add at least 6 in-text links to service pages and nearby area pages', warn=True)

    # duplicate sentences against other city files
    mine = sentences(c)
    for other in sorted(city.CITY_DIR.glob('*.json')):
        if other.stem == slug:
            continue
        try:
            dup = mine & sentences(json.loads(other.read_text(encoding='utf-8')))
        except Exception:
            continue
        for d in sorted(dup)[:6]:
            E.append(f'same sentence as {other.stem}: "{d[:100]}"')

    # render and count
    try:
        meta, content = city.city_page(c, KNOWN)
    except Exception as e:
        E.append(f'page did not render: {type(e).__name__}: {e}')
        return E, W, 0
    n = len(words(text_of(content, prose_only=True)))
    total = len(words(text_of(content)))
    need(2400 <= n <= 2800, f'content is {n} words (target 2,400 to 2,800). Charts, tables and credits are not counted; with them the page is {total} words')
    return E, W, n


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    slugs = sys.argv[1:] or ['all']
    if slugs == ['all']:
        slugs = [f.stem for f in sorted(city.CITY_DIR.glob('*.json'))]
    bad = 0
    for slug in slugs:
        E, W, n = check(slug)
        print(f'\n== {slug}: {n} words, {len(E)} errors, {len(W)} warnings')
        for e in E:
            print('  ERROR  ', e)
        for w in W:
            print('  warning', w)
        bad += bool(E)
    sys.exit(1 if bad else 0)
