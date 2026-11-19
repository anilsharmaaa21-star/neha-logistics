"""Neha Logistics static site builder.

Usage:  python _src/build.py

Each file in _src/pages/*.html is one page:
  <!--meta { JSON } -->           page settings (path, title, description, ...)
  <!--head--> ... <!--/head-->    optional extra <head> tags (preloads)
  ...rest...                       the page's <main> content

Tokens you can use inside page content:
  {{breadcrumb}}     breadcrumb trail built from meta.breadcrumb
  {{sitemap_list}}   grouped list of every published page (for /sitemap/)
  {{updated}}        human date from meta.updated

The builder writes <path>/index.html for every page, plus sitemap.xml.
Shared parts live in _src/partials (sprite, header, footer).
"""
import hashlib
import html
import json
import re
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / '_src'
SITE = 'https://nehalogistics.com'
TODAY = date.today().isoformat()

BUSINESS = {
    "@type": "LocalBusiness",
    "@id": SITE + "/#business",
    "name": "Neha Logistics",
    "url": SITE + "/",
    "logo": SITE + "/assets/img/icon-512.png",
    "image": [SITE + "/assets/img/og-image.jpg", SITE + "/assets/img/neha-logistics-truck-mumbai-1400.webp"],
    "description": "Neha Logistics is a Kalyan-based goods transport and logistics company offering full truck load and part load transport, tempo and truck hire, car and bike transport and warehousing across Mumbai, Navi Mumbai and Thane, and from Mumbai to cities across India.",
    "knowsAbout": ["Goods transport", "Logistics", "Full truck load transport", "Part load transport", "Tempo service", "Car transport", "Bike transport", "Warehousing"],
    "telephone": "+91-9203209423",
    "email": "nehalogisticpackersandmovers@gmail.com",
    "priceRange": "₹₹",
    "currenciesAccepted": "INR",
    "paymentAccepted": "Cash, UPI, Bank Transfer",
    "address": {
        "@type": "PostalAddress",
        "streetAddress": "Shop No. 2, Jai Malhar Darshan, Malangad Road, Dwarli Gaon",
        "addressLocality": "Kalyan",
        "addressRegion": "Maharashtra",
        "postalCode": "421306",
        "addressCountry": "IN"
    },
    "contactPoint": [
        {"@type": "ContactPoint", "telephone": "+91-9203209423", "contactType": "customer service", "areaServed": "IN", "availableLanguage": ["English", "Hindi", "Marathi"]},
        {"@type": "ContactPoint", "telephone": "+91-8828785358", "contactType": "sales", "areaServed": "IN", "availableLanguage": ["English", "Hindi", "Marathi"]}
    ],
    "areaServed": [{"@type": "City", "name": n} for n in ["Mumbai", "Navi Mumbai", "Thane", "Kalyan", "Dombivli", "Badlapur", "Panvel"]] + [{"@type": "Country", "name": "India"}],
    "hasOfferCatalog": {
        "@type": "OfferCatalog",
        "name": "Transport and Logistics Services",
        "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": n}} for n in [
            "Goods Transport and Logistics Services in Mumbai", "Transport Services in Navi Mumbai",
            "Full Truck Load Transport", "Part Load Transport", "Tempo and Truck on Hire",
            "Car Transport Services", "Bike Transport Services", "Warehouse and Storage",
            "Intercity Goods Transport from Mumbai"]]
    }
}

BASE = """<!doctype html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{{title}}</title>
<meta name="description" content="{{description}}">
<link rel="canonical" href="{{canonical}}">
<meta name="robots" content="{{robots}}">
<meta name="theme-color" content="#0B0D0C">
<meta name="geo.region" content="IN-MH">
<meta name="geo.placename" content="Kalyan, Maharashtra">

<!-- Open Graph / social -->
<meta property="og:type" content="website">
<meta property="og:locale" content="en_IN">
<meta property="og:site_name" content="Neha Logistics">
<meta property="og:title" content="{{og_title}}">
<meta property="og:description" content="{{description}}">
<meta property="og:url" content="{{canonical}}">
<meta property="og:image" content="{{site}}/assets/img/og-image.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Neha Logistics truck for goods transport and logistics in Mumbai">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{{og_title}}">
<meta name="twitter:description" content="{{description}}">
<meta name="twitter:image" content="{{site}}/assets/img/og-image.jpg">

<!-- Icons -->
<link rel="icon" type="image/png" sizes="32x32" href="/assets/img/favicon-32.png">
<link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">

<!-- Performance -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
{{head_extra}}
<link rel="preload" as="font" type="font/woff2" href="/assets/fonts/clash-display-variable.woff2" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400..600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/css/style.css?v={{css_v}}">
<script>document.documentElement.classList.add('js');</script>

<!-- Structured data -->
<script type="application/ld+json">
{{schema}}
</script>
</head>
<body class="{{body_class}}">
{{sprite}}
{{intro}}{{header}}
<main id="main">
{{content}}
</main>

{{footer}}
<script src="/assets/js/main.js?v={{js_v}}" defer></script>
</body>
</html>
"""


def asset_version(rel):
    """Short content hash, so browsers re-download CSS/JS whenever the file changes."""
    return hashlib.md5((ROOT / rel).read_bytes()).hexdigest()[:8]


def read(p):
    return Path(p).read_text(encoding='utf-8')


def esc(s):
    return html.escape(s, quote=True)


def strip_tags(s):
    s = re.sub(r'<[^>]+>', ' ', s)
    s = html.unescape(s)
    return re.sub(r'\s+', ' ', s).strip()


def parse_page(path):
    raw = read(path)
    m = re.match(r'\s*<!--meta\s*(\{.*?\})\s*-->\s*', raw, re.S)
    if not m:
        raise SystemExit(f'{path.name}: missing <!--meta {{...}} --> block')
    meta = json.loads(m.group(1))
    rest = raw[m.end():]
    head_extra = ''
    hm = re.match(r'\s*<!--head-->(.*?)<!--/head-->\s*', rest, re.S)
    if hm:
        head_extra = hm.group(1).strip()
        rest = rest[hm.end():]
    meta.setdefault('robots', 'index, follow, max-image-preview:large')
    meta.setdefault('og_title', meta['title'])
    meta.setdefault('page_type', 'WebPage')
    meta.setdefault('body_class', '')
    meta.setdefault('priority', '0.5')
    meta.setdefault('changefreq', 'monthly')
    meta.setdefault('updated', TODAY)
    meta['_content'] = rest.strip('\n')
    meta['_head'] = head_extra
    meta['_file'] = path.name
    return meta


def root_relative(s):
    """Make asset paths absolute from the site root so pages work in sub-folders."""
    return re.sub(r'(?<=["\s,(])assets/', '/assets/', s)


def breadcrumb_html(meta):
    trail = meta.get('breadcrumb') or []
    if not trail:
        return ''
    items = []
    for i, (label, href) in enumerate(trail):
        if i == len(trail) - 1:
            items.append(f'<li aria-current="page">{esc(label)}</li>')
        else:
            items.append(f'<li><a href="{href}">{esc(label)}</a></li>')
    return '<nav class="crumbs" aria-label="Breadcrumb"><ol>' + ''.join(items) + '</ol></nav>'


def faq_items(content):
    out = []
    for m in re.finditer(r'<details class="faq-item[^"]*"[^>]*>\s*<summary>(.*?)</summary>\s*<div class="faq-a">(.*?)</div>\s*</details>', content, re.S):
        q, a = strip_tags(m.group(1)), strip_tags(m.group(2))
        out.append({"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}})
    return out


def schema_for(meta):
    url = SITE + meta['path']
    graph = [BUSINESS, {
        "@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/",
        "name": "Neha Logistics", "inLanguage": "en-IN",
        "publisher": {"@id": SITE + "/#business"}
    }]
    page = {
        "@type": meta['page_type'], "@id": url + "#webpage", "url": url, "name": meta['title'],
        "description": meta['description'], "isPartOf": {"@id": SITE + "/#website"},
        "about": {"@id": SITE + "/#business"}, "inLanguage": "en-IN",
        "primaryImageOfPage": {"@type": "ImageObject", "url": SITE + "/assets/img/og-image.jpg"},
        "dateModified": meta['updated']
    }
    trail = meta.get('breadcrumb') or []
    if trail:
        page["breadcrumb"] = {"@id": url + "#breadcrumb"}
        graph.append({
            "@type": "BreadcrumbList", "@id": url + "#breadcrumb",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": label, "item": SITE + href}
                                for i, (label, href) in enumerate(trail)]
        })
    graph.insert(2, page)
    faqs = faq_items(meta['_content'])
    if faqs:
        graph.append({"@type": "FAQPage", "@id": url + "#faq", "mainEntity": faqs})
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=2)


def sitemap_list(pages):
    groups = {}
    for p in pages:
        if 'noindex' in p['robots'] or p.get('sitemap_hide'):
            continue
        groups.setdefault(p.get('sitemap_group', 'Other pages'), []).append(p)
    order = ['Main pages', 'Company', 'Policies', 'Services', 'Areas we serve', 'Intercity routes', 'Other pages']
    out = ['<div class="sitemap-grid">']
    for g in sorted(groups, key=lambda k: order.index(k) if k in order else 99):
        out.append(f'<div class="sitemap-group rv"><h2>{esc(g)}</h2><ul>')
        for p in sorted(groups[g], key=lambda x: x.get('sitemap_order', 50)):
            label = p.get('sitemap_label', p['title'].split('|')[0].strip())
            out.append(f'<li><a href="{p["path"]}">{esc(label)}</a></li>')
        out.append('</ul></div>')
    out.append('</div>')
    return '\n'.join(out)


def human_date(iso):
    y, m, d = iso.split('-')
    months = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
    return f'{int(d)} {months[int(m) - 1]} {y}'


def out_path(path):
    if path.endswith('.html'):
        return ROOT / path.lstrip('/')
    return ROOT / path.strip('/') / 'index.html' if path != '/' else ROOT / 'index.html'


def build():
    sprite = read(SRC / 'partials' / 'sprite.html').strip()
    header = read(SRC / 'partials' / 'header.html').strip()
    footer = read(SRC / 'partials' / 'footer.html').strip()
    pages = [parse_page(p) for p in sorted((SRC / 'pages').glob('*.html'))]
    paths = [p['path'] for p in pages]
    dupes = {x for x in paths if paths.count(x) > 1}
    if dupes:
        raise SystemExit(f'duplicate paths: {dupes}')

    for p in pages:
        content = p['_content']
        content = content.replace('{{breadcrumb}}', breadcrumb_html(p))
        content = content.replace('{{sitemap_list}}', sitemap_list(pages))
        content = content.replace('{{updated}}', human_date(p['updated']))
        content = root_relative(content)

        hdr = header
        if p.get('nav'):
            hdr = hdr.replace(f'data-nav="{p["nav"]}"', f'data-nav="{p["nav"]}" aria-current="page"')
        ftr = footer
        if p['path'] == '/':
            # keep quote CTAs on the home page itself
            hdr = hdr.replace('href="/contact-us/#quote"', 'href="#quote"')
            ftr = ftr.replace('href="/contact-us/#quote"', 'href="#quote"')

        page_html = BASE
        reps = {
            '{{title}}': esc(p['title']),
            '{{description}}': esc(p['description']),
            '{{og_title}}': esc(p['og_title']),
            '{{canonical}}': SITE + p['path'],
            '{{robots}}': p['robots'],
            '{{site}}': SITE,
            '{{head_extra}}': root_relative(p['_head']),
            '{{schema}}': schema_for(p),
            '{{body_class}}': p['body_class'],
            '{{sprite}}': sprite,
            '{{intro}}': '<div class="intro" aria-hidden="true"></div>\n' if p.get('intro') else '',
            '{{header}}': hdr,
            '{{footer}}': ftr,
            '{{content}}': content,
            '{{css_v}}': asset_version('assets/css/style.css'),
            '{{js_v}}': asset_version('assets/js/main.js'),
        }
        for k, v in reps.items():
            page_html = page_html.replace(k, v)
        dest = out_path(p['path'])
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(page_html, encoding='utf-8')
        leftover = re.findall(r'\{\{[a-z_]+\}\}', page_html)
        print(f'  {p["path"]:<34} -> {dest.relative_to(ROOT)}' + (f'  !! leftover tokens {leftover}' if leftover else ''))

    # sitemap.xml
    urls = []
    for p in sorted(pages, key=lambda x: (-float(x['priority']), x['path'])):
        if 'noindex' in p['robots']:
            continue
        urls.append(f'  <url>\n    <loc>{SITE}{p["path"]}</loc>\n    <lastmod>{p["updated"]}</lastmod>\n'
                    f'    <changefreq>{p["changefreq"]}</changefreq>\n    <priority>{p["priority"]}</priority>\n  </url>')
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + '\n'.join(urls) + '\n</urlset>\n'
    (ROOT / 'sitemap.xml').write_text(xml, encoding='utf-8')
    print(f'  sitemap.xml with {len(urls)} URLs')


if __name__ == '__main__':
    print('Building Neha Logistics site…')
    build()
    print('Done.')
