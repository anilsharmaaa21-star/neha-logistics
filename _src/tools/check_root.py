"""Check the root pages (services, hubs, company pages, policies) before publishing.

  python _src/tools/check_root.py home-shifting-services      (one or more slugs)
  python _src/tools/check_root.py all
  python _src/tools/check_root.py pune           (a route page: the slug after "mumbai-to-")
  python _src/tools/check_root.py routes         (every route page that exists)
  python _src/tools/check_root.py faq --sections     (also prints the words in each section)

Renders the whole site in memory (nothing is written, so it is safe to run while
someone else edits another page) and reports ERRORS (must fix) and WARNINGS
(look at each one) for each page, then a word count.

Word count = every visible word inside <main> except the quote form: headings,
paragraphs, lists, cards, FAQs, tables, chart labels, captions and credits.
Target: 1,400 to 1,600 words. Read _src/pages/_ROOT_SPEC.md first.
"""
import html
import re
import sys
from collections import defaultdict
from pathlib import Path

SRC = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SRC))
sys.path.insert(0, str(SRC / 'tools'))
sys.stdout.reconfigure(encoding='utf-8')
import build  # noqa: E402
import kit  # noqa: E402
from check_city import BANNED, WARN_WORDS, OLD_POSITION  # noqa: E402

# path: (primary keyword or None, kind)
PAGES = {
    '/services/': ('packers and movers services', 'hub'),
    '/home-shifting-services/': ('home shifting services', 'service'),
    '/office-relocation-services/': ('office relocation services', 'service'),
    '/packing-and-unpacking-services/': ('packing and unpacking services', 'service'),
    '/car-transport-services/': ('car transport services', 'service'),
    '/bike-transport-services/': ('bike transport', 'service'),
    '/warehouse-and-storage/': ('household storage', 'service'),
    '/tempo-service-in-mumbai/': ('tempo service in mumbai', 'service'),
    '/part-load-transport/': ('part load transport', 'service'),
    '/full-truck-load-transport/': ('full truck load', 'service'),
    '/areas-we-serve/': ('packers and movers', 'hub'),
    '/intercity-transport/': ('house shifting from mumbai', 'hub'),
    '/about-us/': ('neha logistics', 'company'),
    '/contact-us/': ('neha logistics', 'company'),
    '/faq/': ('packers and movers', 'company'),
    '/privacy-policy/': (None, 'policy'),
    '/terms-and-conditions/': (None, 'policy'),
    '/cancellation-refund-policy/': (None, 'policy'),
    '/disclaimer/': (None, 'policy'),
    '/blog/no-entry-timing-heavy-vehicles-mumbai/': ('no entry timing for heavy vehicles', 'blog'),
}
for _city, _slug, *_ in kit.PLACES['routes']:   # route pages: /packers-and-movers-mumbai-to-{slug}/
    PAGES[kit.route_path(_slug)] = (f'mumbai to {_city.lower()}', 'route')
MIN_W, MAX_W = 1400, 1600
KIND_WORDS = {'blog': (1600, 1800)}   # blog posts: words of the article itself (headings, prose, lists, FAQs, captions), tables and charts not counted
SECTIONS = False
GENERIC_ANCHORS = {'click here', 'here', 'read more', 'learn more', 'this page', 'this link', 'more', 'link', 'page', 'see more', 'know more'}


def main_of(page):
    m = re.search(r'<main id="main">(.*)</main>', page, re.S)
    return m.group(1) if m else ''


def strip(markup, prose_only=False):
    markup = re.sub(r'<form\b.*?</form>', ' ', markup, flags=re.S)
    markup = re.sub(r'<(script|style|svg|noscript)\b.*?</\1>', ' ', markup, flags=re.S)
    if prose_only:
        for pat in (r'<figure class="viz.*?</figure>', r'<table.*?</table>', r'<p class="table-note">.*?</p>',
                    r'<small class="fig-credit">.*?</small>', r'<div class="credits.*?</div>\s*</div>', r'<nav class="crumbs.*?</nav>'):
            markup = re.sub(pat, ' ', markup, flags=re.S)
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', markup))).strip()


def words(s):
    return [w for w in s.split() if re.search(r'[A-Za-z0-9]', w)]


def sentences(text):
    parts = re.split(r'(?<=[.!?])\s+|\s*‖\s*', text)
    return [s.strip() for s in parts if len(words(s)) >= 10]


def blocks_text(markup, prose_only=True):
    """Like strip(), but block ends become a separator so a heading never joins the next paragraph."""
    markup = re.sub(r'</(h[1-6]|p|li|summary|dt|dd|th|td|figcaption|span|strong|small)>', lambda m: m.group(0) + ' ‖ ', markup)
    return strip(markup, prose_only)


def shared_text():
    """Text from the shared kit blocks, which may repeat across pages."""
    parts = [kit.steps(), kit.quote_section(), kit.cta_band(), kit.service_cards(kit.SERVICES, True), kit.shift_table(),
             kit.price_table(), kit.table_vehicles([]), kit.route_table([])]
    return {s for p in parts for s in sentences(blocks_text(p, False))}


def check(path, pages, shared, sent_index):
    kw, kind = PAGES[path]
    page = pages[path]
    main = main_of(page)
    err, warn = [], []

    total = len(words(strip(main)))
    prose = strip(main, prose_only=True)
    lo, hi = KIND_WORDS.get(kind, (MIN_W, MAX_W))
    if kind == 'blog':
        art = re.search(r'<article\b.*?</article>', main, re.S)
        total = len(words(strip(art.group(0) if art else main, prose_only=True)))
    if not lo <= total <= hi:
        err.append(f'{total} words in <main> (target {lo} to {hi})')

    title = html.unescape(re.search(r'<title>(.*?)</title>', page).group(1))
    desc = html.unescape(re.search(r'<meta name="description" content="(.*?)">', page).group(1))
    if len(title) > 60:
        err.append(f'title is {len(title)} characters (max 60): {title}')
    if not 110 <= len(desc) <= 160:
        warn.append(f'meta description is {len(desc)} characters (aim 120 to 160)')
    h1s = re.findall(r'<h1\b[^>]*>(.*?)</h1>', page, re.S)
    if len(h1s) != 1:
        err.append(f'{len(h1s)} <h1> tags')
    h1 = strip(h1s[0]) if h1s else ''

    # heading order inside main
    levels = [int(x) for x in re.findall(r'<h([1-6])\b', main)]
    for a, b in zip(levels, levels[1:]):
        if b > a + 1:
            err.append(f'heading jumps from h{a} to h{b}')
            break
    h2s = [strip(x) for x in re.findall(r'<h2\b[^>]*>(.*?)</h2>', main, re.S)]
    for h in {h for h in h2s if h2s.count(h) > 1}:
        warn.append(f'H2 used twice: {h}')

    if kw:
        low = prose.lower()
        n = low.count(kw)
        first = ' '.join(words(strip(main.split('</h1>', 1)[-1])))[:900].lower()
        if kw not in title.lower():
            warn.append(f'keyword "{kw}" not in the title')
        if kw not in h1.lower() and kind != 'company':
            warn.append(f'keyword "{kw}" not in the H1')
        if kw not in desc.lower():
            warn.append(f'keyword "{kw}" not in the meta description')
        if kw not in first:
            warn.append(f'keyword "{kw}" not in the first 120 words')
        if not any(kw in h.lower() for h in h2s) and kind != 'company':
            warn.append(f'keyword "{kw}" not in any H2')
        if n > 12:
            warn.append(f'keyword "{kw}" used {n} times in the prose (looks stuffed, aim 4 to 10)')

    # tables, charts, photos
    n_table = main.count('<table')
    n_viz = main.count('class="viz ')
    n_fig = main.count('class="fig-credit"')
    if n_table < 1:
        err.append('no table')
    if n_viz < 1 and kind not in ('policy',):
        err.append('no chart')
    if n_fig < (1 if kind == 'policy' else 2):
        err.append(f'{n_fig} credited photo(s) in the content (need {1 if kind == "policy" else 2})')
    for tag in re.findall(r'<img\b[^>]*>', main):
        alt = re.search(r'alt="([^"]*)"', tag)
        if not alt or not alt.group(1).strip():
            err.append(f'image without alt text: {tag[:90]}')
        elif not 5 <= len(alt.group(1).split()) <= 30:
            warn.append(f'alt text {len(alt.group(1).split())} words: {alt.group(1)[:70]}')
    for key in set(re.findall(r'assets/img/([a-z0-9-]+?)-(?:800|1400|1600|2400)\.webp', main)):
        if key not in kit.IMAGES:
            warn.append(f'photo without credit data in images.json: {key}')
    if '{{fig' in page or '<!--block' in page:
        err.append('unrendered {{fig}} or <!--block--> left in the page')

    # links
    links = re.findall(r'<a\b[^>]*href="(/[^"#]*)[^"]*"[^>]*>(.*?)</a>', main, re.S)
    internal = {h for h, _ in links if h != path}
    if len(internal) < (6 if kind == 'policy' else 10):
        warn.append(f'only {len(internal)} different internal pages linked from the content')
    seen = defaultdict(int)
    for h, a in links:
        text = strip(a).lower()
        if text in GENERIC_ANCHORS:
            err.append(f'generic anchor text "{text}" -> {h}')
        seen[(text, h)] += 1
    for (text, h), c in seen.items():
        if c > 2 and len(text.split()) > 1 and h != path:
            warn.append(f'same anchor "{text}" -> {h} used {c} times')
    if f'href="{path}"' in main.split('</nav>', 1)[-1]:
        warn.append('the page links to itself in its content')

    # wording
    low = ' ' + prose.lower() + ' '
    for w in BANNED:
        if w in low:
            err.append(f'banned wording: "{w}"')
    for w in WARN_WORDS:
        if re.search(r'(?<![a-z])' + re.escape(w.strip()) + r'(?![a-z])', low):
            warn.append(f'check wording: "{w.strip()}"')
    for pat in OLD_POSITION:
        if re.search(pat, low):
            err.append(f'left over from the transport-only site: /{pat}/')
    if re.search(r'[—–]', prose):
        err.append('em or en dash in the prose (write "to" or use a comma)')
    if re.search(r'[“”‘’]', prose):
        warn.append('curly quotes in the prose (use straight quotes)')

    # duplicates against every other page on the site
    for s in sentences(blocks_text(main)):
        if s in shared:
            continue
        others = [p for p in sent_index.get(s, []) if p != path]
        if others:
            err.append(f'sentence also on {others[0]}: "{s[:90]}"')
    return total, title, desc, err, warn


def run(targets):
    pages = build.build(write=False)
    shared = shared_text()
    index = defaultdict(list)
    for p, page in pages.items():
        for s in set(sentences(blocks_text(main_of(page)))):
            index[s].append(p)
    # fixed sentences of the service-page template count as shared text
    svc = {f'/{x["slug"]}/' for x in kit.SERVICES}
    shared |= {s for s, ps in index.items() if len(svc & set(ps)) >= len(svc) - 1}
    def norm(t):   # tags out, spaces collapsed, no space before punctuation
        t = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', html.unescape(t)))
        return re.sub(r' ([,.;:!?])', r'\1', t).strip()
    kit_src = norm(''.join((SRC / f).read_text(encoding='utf-8') for f in ('kit.py', 'route.py', 'city.py')))
    shared |= {s for s in index if norm(s) in kit_src}   # sentences written into the templates themselves
    fig_pages = defaultdict(set)   # a photo shown as a captioned figure on two root pages
    for p in PAGES:
        if p in pages:
            for k in re.findall(r'<figure class="city-fig[^"]*">\s*<img src="/assets/img/([a-z0-9-]+?)-800\.webp', main_of(pages[p])):
                fig_pages[k].add(p)
    bad = 0
    rows = []
    for path in targets:
        if path not in pages:
            print(f'{path}: not built (missing source?)')
            bad += 1
            continue
        total, title, desc, err, warn = check(path, pages, shared, index)
        for k, ps in fig_pages.items():
            if path in ps and len(ps) > 1:
                warn.append(f'photo {k} is also a figure on {sorted(ps - {path})}')
        bad += len(err)
        rows.append((path, total, len(err), len(warn)))
        print(f'\n=== {path}  ({total} words)')
        print(f'    title ({len(title)}): {title}')
        print(f'    description ({len(desc)}): {desc}')
        if SECTIONS:
            for sec in re.findall(r'<section\b.*?</section>', main_of(pages[path]), re.S):
                head = re.search(r'<h[12]\b[^>]*>(.*?)</h[12]>', sec, re.S)
                print(f'      {len(words(strip(sec))):5}  {strip(head.group(1))[:60] if head else strip(sec)[:60]}')
        for e in err:
            print('  ERROR  ', e)
        for w in warn:
            print('  warning', w)
    if len(rows) > 1:
        print('\nsummary')
        for path, total, e, w in rows:
            print(f'  {total:5}  {e:2} errors  {w:2} warnings  {path}')
    return bad


if __name__ == '__main__':
    SECTIONS = '--sections' in sys.argv
    args = [a for a in sys.argv[1:] if a != '--sections'] or ['all']
    # accept "faq", "/faq/" and the "C:/Program Files/Git/faq/" that Git Bash makes of "/faq/"
    norm = lambda a: '/' + re.sub(r'^.*?/Git/', '', a.replace('\\', '/')).strip('/') + '/'
    def norm2(a):
        p = norm(a)
        return p if p in PAGES or p.startswith('/packers-and-movers-') else kit.route_path(p.strip('/'))
    built = set(build.build(write=False)) if args in (['all'], ['routes']) else set()
    if args == ['routes']:
        targets = [p for p in PAGES if PAGES[p][1] == 'route' and p in built]
    else:
        targets = [p for p in PAGES if p in built or PAGES[p][1] != 'route'] if args == ['all'] else [norm2(a) for a in args]
    sys.exit(1 if run(targets) else 0)
