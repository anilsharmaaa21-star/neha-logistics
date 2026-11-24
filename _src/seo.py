"""Search and AI-discovery files, used by build.py.

  lastmod     a page's date changes only when its own content changes. The hash
              of each page's title, description and main content is kept in
              data/lastmod.json; an unchanged page keeps its old date in the
              sitemap, the schema (dateModified) and the "updated" text.
  sitemap     sitemap.xml with <lastmod> per page and the page's photos
              (Google image sitemap extension). Written only when it changes.
  og images   a 1200 x 630 JPEG per hero photo in assets/og/, made once and
              remade only when the photo changes.
  llms.txt    the llmstxt.org index: what the business is, key facts, and a
              link list of every page with its description.
  llms-full   the text of every indexable page as plain Markdown, for AI tools.
"""
import hashlib
import html
import json
import re
from html.parser import HTMLParser
from pathlib import Path

import kit

SRC = Path(__file__).resolve().parent
ROOT = SRC.parent
SITE = 'https://nehalogistics.com'
LASTMOD = SRC / 'data' / 'lastmod.json'
OG_DIR = ROOT / 'assets' / 'og'
GROUP_ORDER = ['Main pages', 'Company', 'Services', 'Areas we serve', 'Intercity routes', 'Blog', 'Policies', 'Other pages']


def write_if_changed(path, text):
    """Write a file only when its text changed, so untouched files keep their date."""
    path = Path(path)
    if path.exists() and path.read_text(encoding='utf-8') == text:
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding='utf-8')
    return True


# ---------------------------------------------------------------- lastmod

def load_lastmod():
    return json.loads(LASTMOD.read_text(encoding='utf-8')) if LASTMOD.exists() else {}


def page_hash(p, content):
    """Hash of what the reader and a search engine see: title, description, robots and the main content."""
    text = '\n'.join([p['title'], p['description'], p.get('og_title', ''), p['robots'], re.sub(r'\s+', ' ', content)])
    return hashlib.sha1(text.encode('utf-8')).hexdigest()[:16]


def resolve_date(p, content, store, today):
    """Set p['updated'] from the stored date when the content is unchanged; record a new date when it changed."""
    h = page_hash(p, content)
    rec = store.get(p['path'])
    if rec and rec['hash'] == h:
        p['updated'] = rec['date']
    else:
        # first time a page is seen: keep a date the page itself states (city files), else today
        p['updated'] = p['updated'] if (not rec and p.get('_updated_set')) else today
        store[p['path']] = {'hash': h, 'date': p['updated']}
    return p['updated']


def save_lastmod(store, live_paths):
    data = {k: store[k] for k in sorted(store) if k in live_paths}
    write_if_changed(LASTMOD, json.dumps(data, indent=1) + '\n')


# ---------------------------------------------------------------- photos on a page

IMG_ANY = re.compile(r'assets/img/([a-z0-9-]+?)-(\d{3,4})\.webp')


def best_file(stem):
    for size in ('1400', '1600', '1200', '2400', '800'):
        f = ROOT / 'assets' / 'img' / f'{stem}-{size}.webp'
        if f.exists():
            return f
    return None


def page_photos(content):
    """Every content photo on a page (one file per photo, the 1400 px version where there is one)."""
    out, seen = [], set()
    for stem, _ in IMG_ANY.findall(content):
        if stem in seen:
            continue
        seen.add(stem)
        f = best_file(stem)
        if f:
            out.append(f)
    return out


def hero_stem(content):
    m = re.search(r'--hero-img:url\(assets/img/([a-z0-9-]+?)-\d{3,4}\.webp', content)
    return m.group(1) if m else None


def og_image(p, content, write):
    """Social preview image for a page: a 1200 x 630 JPEG of its hero photo, or the site default."""
    stem = hero_stem(content)
    src = best_file(stem) if stem else None
    if not src:
        return SITE + '/assets/img/og-image.jpg', 'Neha Logistics packers and movers truck in Mumbai'
    dest = OG_DIR / f'{stem}.jpg'
    if write and (not dest.exists() or dest.stat().st_mtime < src.stat().st_mtime):
        from PIL import Image
        im = Image.open(src).convert('RGB')
        w, h = im.size
        tw, th = 1200, 630
        scale = max(tw / w, th / h)
        im = im.resize((round(w * scale), round(h * scale)), Image.LANCZOS)
        left, top = (im.width - tw) // 2, (im.height - th) // 2
        OG_DIR.mkdir(parents=True, exist_ok=True)
        im.crop((left, top, left + tw, top + th)).save(dest, 'JPEG', quality=82, optimize=True, progressive=True)
    page_imgs = {im['file'].rsplit('-', 1)[0]: im.get('alt') for im in p.get('images') or []}   # city pages
    alt = kit.IMAGES[stem]['alt'] if stem in kit.IMAGES else page_imgs.get(stem) or p['title'].split('|')[0].strip()
    return f'{SITE}/assets/og/{stem}.jpg', alt


# ---------------------------------------------------------------- sitemap.xml

def sitemap_xml(pages):
    def key(p):
        g = p.get('sitemap_group', 'Other pages')
        return (0 if p['path'] == '/' else 1, GROUP_ORDER.index(g) if g in GROUP_ORDER else 99, p.get('sitemap_order', 50), p['path'])
    urls = []
    for p in sorted(pages, key=key):
        if 'noindex' in p['robots']:
            continue
        imgs = ''.join(f'\n    <image:image><image:loc>{SITE}/assets/img/{f.name}</image:loc></image:image>'
                       for f in page_photos(p['_final']))
        urls.append(f'  <url>\n    <loc>{SITE}{p["path"]}</loc>\n    <lastmod>{p["updated"]}</lastmod>{imgs}\n  </url>')
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'
            + '\n'.join(urls) + '\n</urlset>\n'), len(urls)


# ---------------------------------------------------------------- llms.txt

def _label(p):
    return p.get('sitemap_label', p['title'].split('|')[0].strip())


def llms_txt(pages):
    b = kit.TEL_TEXT
    groups = {}
    for p in pages:
        if 'noindex' in p['robots'] or p['path'] == '/sitemap/':
            continue
        groups.setdefault(p.get('sitemap_group', 'Other pages'), []).append(p)
    out = ['# Neha Logistics', '',
           '> Neha Logistics is a packers and movers company in Kalyan East, in the Mumbai region of Maharashtra, India. '
           'It packs and moves homes, offices and shops across Mumbai, Navi Mumbai, Thane and Kalyan, moves households from Mumbai '
           'to 23 cities in India, transports cars and bikes, stores household goods, and runs goods transport (tempo and truck hire, '
           'part load, full truck load).', '',
           'Key facts:', '',
           '- Office: Shop No. 2, Jai Malhar Darshan, Malangad Road, Dwarli Gaon, Kalyan East, Maharashtra 421306, India',
           f'- Phone and WhatsApp: +91 {b}; second number +91 88287 85358',
           '- Email: nehalogisticpackersandmovers@gmail.com',
           '- Quotes are written, from an item list, photos or a video call, before booking. Prices shown on the site are indicative bands, not fixed rates.',
           '- The crew brings packing material (cartons, bubble wrap, stretch film, blankets) and packs room by room. A lorry receipt and item list travel with the goods. Goods-in-transit insurance is optional.',
           '- Payment by cash, UPI or bank transfer. Bookings seven days a week.',
           '- Not to be confused with other businesses using the name "Neha Logistics" elsewhere in India.', '']
    labels = {'Main pages': 'Main pages', 'Company': 'About and contact', 'Services': 'Services',
              'Areas we serve': 'Areas served (Mumbai, Navi Mumbai, Thane, Kalyan)', 'Intercity routes': 'House shifting from Mumbai to other cities', 'Blog': 'Moving guides (blog)',
              'Policies': 'Policies', 'Other pages': 'Other pages'}
    for g in sorted(groups, key=lambda k: GROUP_ORDER.index(k) if k in GROUP_ORDER else 99):
        if g == 'Policies':
            continue
        out.append(f'## {labels.get(g, g)}')
        out.append('')
        for p in sorted(groups[g], key=lambda x: (x.get('sitemap_order', 50), x['path'])):
            out.append(f'- [{_label(p)}]({SITE}{p["path"]}): {p["description"]}')
        out.append('')
    out += ['## Optional', '', f'- [Full text of every page]({SITE}/llms-full.txt): the content of the site as plain Markdown']
    for p in sorted(groups.get('Policies', []), key=lambda x: x.get('sitemap_order', 50)):
        out.append(f'- [{_label(p)}]({SITE}{p["path"]}): {p["description"]}')
    return '\n'.join(out) + '\n'


# ---------------------------------------------------------------- llms-full.txt (HTML to Markdown)

class _MD(HTMLParser):
    """HTML to plain Markdown. Hidden and interactive parts (forms, icons, chart axes) are left out."""
    SKIP_TAGS = {'script', 'style', 'svg', 'form', 'noscript', 'button', 'select', 'textarea'}
    SKIP_CLASS = ('crumbs', 'bars-axis', 'clock-axis', 'svc-go', 'svc-num', 'btn-dot', 'viz-legend')
    VOID = {'img', 'br', 'input', 'meta', 'link', 'source', 'hr', 'wbr', 'use', 'path', 'circle', 'rect', 'line', 'polyline'}
    BLOCK = ('h1', 'h2', 'h3', 'h4', 'p', 'li', 'summary', 'figcaption', 'caption', 'dt', 'dd', 'div', 'section', 'ul', 'ol', 'table')

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self.buf, self.stack = [], [], []
        self.skip_at = None          # stack depth where a skipped element started
        self.row, self.href, self.rows_in_table = None, None, 0

    def flush(self, prefix=''):
        t = re.sub(r'\s+', ' ', ''.join(self.buf)).strip()
        t = re.sub(r' ([,.;:!?)\]])', r'\1', t).replace('[ ', '[')   # spaces left by inline tags
        self.buf = []
        if t and t not in ('[]', '[') and not re.fullmatch(r'\[\]\([^)]*\)', t):
            self.out.append(prefix + t)

    def handle_starttag(self, tag, attrs):
        if tag in self.VOID:
            if tag == 'br' and self.skip_at is None:
                self.buf.append(' ')
            return
        self.stack.append(tag)
        if self.skip_at is not None:
            return
        a = dict(attrs)
        if tag in self.SKIP_TAGS or a.get('aria-hidden') == 'true' or (a.get('class') or '').split(' ')[0] in self.SKIP_CLASS:
            self.skip_at = len(self.stack)
            return
        if tag in self.BLOCK:
            self.flush()
        if tag == 'table':
            self.rows_in_table = 0
        if tag == 'tr':
            self.row = []
        if tag in ('td', 'th'):
            self.flush()
        if tag == 'a' and a.get('href', '').startswith(('/', 'http')):
            self.href = a['href'] if a['href'].startswith('http') else SITE + a['href']
            self.buf.append('[')

    def handle_endtag(self, tag):
        if tag in self.VOID or not self.stack:
            return
        # close up to the matching tag (tolerates unclosed children)
        while self.stack:
            top = self.stack.pop()
            if self.skip_at is not None and len(self.stack) < self.skip_at:
                self.skip_at = None
                if top == tag:
                    return
                continue
            if top == tag:
                break
        if self.skip_at is not None:
            return
        if tag in ('strong', 'span', 'small', 'em', 'b', 'i', 'dt', 'dd'):
            self.buf.append(' ')
        if tag == 'a' and self.href:
            text = ''.join(self.buf).rsplit('[', 1)
            if len(text) == 2 and not text[1].strip():   # a link with no text (icon only): drop it
                self.buf = [text[0]]
            else:
                self.buf.append(f']({self.href})')
            self.href = None
        elif tag in ('td', 'th') and self.row is not None:
            self.row.append(re.sub(r'\s+', ' ', ''.join(self.buf)).strip().replace('|', '/'))
            self.buf = []
        elif tag == 'tr' and self.row is not None:
            self.out.append('| ' + ' | '.join(self.row) + ' |')
            self.rows_in_table += 1
            if self.rows_in_table == 1:
                self.out.append('|' + ' --- |' * len(self.row))
            self.row = None
        elif tag in ('h1', 'h2', 'h3', 'h4'):
            self.flush('#' * int(tag[1]) + ' ')
        elif tag == 'li':
            self.flush('- ')
        elif tag == 'summary':
            self.flush('**Q:** ')
        elif tag == 'caption':
            self.flush('Table: ')
        elif tag in self.BLOCK:
            self.flush()

    def handle_data(self, data):
        if self.skip_at is None:
            self.buf.append(data)


def page_markdown(content):
    m = _MD()
    m.feed(content)
    m.flush()
    lines, prev = [], None
    for line in m.out:
        if line == prev:
            continue
        prev = line
        is_table = line.startswith('|')
        if lines and not (is_table and lines[-1].startswith('|')):
            lines.append('')
        lines.append(line)
    return '\n'.join(lines)


def llms_full(pages):
    head = ('# Neha Logistics: full site text\n\n'
            '> Packers and movers in Kalyan East, Mumbai region, India. Every indexable page of nehalogistics.com as plain Markdown, '
            'generated from the site at build time. Prices are indicative bands; a written quote is the final price. '
            f'Index: {SITE}/llms.txt\n')
    parts = [head]
    def key(p):
        g = p.get('sitemap_group', 'Other pages')
        return (0 if p['path'] == '/' else 1, GROUP_ORDER.index(g) if g in GROUP_ORDER else 99, p.get('sitemap_order', 50), p['path'])
    for p in sorted(pages, key=key):
        if 'noindex' in p['robots'] or p['path'] == '/sitemap/':
            continue
        body = page_markdown(p['_final'])
        parts.append(f'\n---\n\nURL: {SITE}{p["path"]}\nTitle: {p["title"]}\nUpdated: {p["updated"]}\nSummary: {p["description"]}\n\n{body}\n')
    return ''.join(parts)
