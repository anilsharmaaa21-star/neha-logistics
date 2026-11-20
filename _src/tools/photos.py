"""Find and fetch freely licensed photos for city pages, with the credit data.

  python _src/tools/photos.py search "Kalyan Junction railway station"
  python _src/tools/photos.py cat "Kalyan"                      (files in Commons Category:Kalyan)
  python _src/tools/photos.py fetch "File:Some title.jpg" kalyan-junction-station [--crop 3:2] [--focus 0.5,0.4]
  python _src/tools/photos.py pexels-search "tempo loading goods india"
  python _src/tools/photos.py pexels-fetch 1234567 kalyan-goods-tempo [--crop 3:2] [--focus 0.5,0.4]

search / cat / pexels-search print a numbered list and save a contact sheet image
you can open to look at the candidates. fetch / pexels-fetch write
assets/img/{name}-1400.webp and {name}-800.webp and print the JSON block to
paste into the city file (fill in "alt" and "caption" after looking at the photo).

Only CC BY, CC BY-SA, CC0 and public-domain files are accepted from Commons.
--crop W:H crops to that ratio; --focus x,y (0 to 1) picks the centre of the crop.
--box l,t,r,b (fractions of the original) cuts a region first, for example to
leave out a watermark or an advertising hoarding: --box 0,0.2,0.65,1
"""
import io
import json
import re
import sys
import tempfile
import time
import urllib.parse
import urllib.request
from html import unescape
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent.parent
IMG = ROOT / 'assets' / 'img'
UA = {'User-Agent': 'static-site-builder/1.0 (image credit tool)'}
API = 'https://commons.wikimedia.org/w/api.php'
OK_LICENSE = re.compile(r'^(cc[ -]by|cc0|public domain|pd\b|no restrictions)', re.I)
SHEETS = Path(tempfile.gettempdir()) / 'city-photo-sheets'


def get(url, headers=None, tries=8):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={**UA, **(headers or {})})
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read()
        except Exception as e:  # 429 and network blips: wait and retry
            if i == tries - 1:
                raise
            time.sleep(6 * (i + 1))


def clean(s):
    s = re.sub(r'<[^>]+>', ' ', s or '')
    return re.sub(r'\s+', ' ', unescape(s)).strip()


def commons(params):
    params = {'action': 'query', 'format': 'json', 'prop': 'imageinfo', 'iiprop': 'url|size|mime|extmetadata', **params}
    data = json.loads(get(API + '?' + urllib.parse.urlencode(params)))
    pages = list((data.get('query') or {}).get('pages', {}).values())
    pages.sort(key=lambda p: p.get('index', 0))
    out = []
    for p in pages:
        ii = (p.get('imageinfo') or [{}])[0]
        md = ii.get('extmetadata') or {}
        lic = clean(md.get('LicenseShortName', {}).get('value', ''))
        if ii.get('mime') not in ('image/jpeg', 'image/png') or not OK_LICENSE.match(lic):
            continue
        out.append({
            'title': p['title'], 'w': ii.get('width', 0), 'h': ii.get('height', 0), 'license': lic,
            'license_url': md.get('LicenseUrl', {}).get('value', ''),
            'author': clean(md.get('Artist', {}).get('value', '')) or 'Unknown author',
            'desc': clean(md.get('ImageDescription', {}).get('value', ''))[:150],
            'date': clean(md.get('DateTimeOriginal', {}).get('value', ''))[:10],
            'thumb': ii.get('thumburl') or ii.get('url'), 'url': ii.get('url'), 'page': ii.get('descriptionurl'),
        })
    return out


def sheet(items, name):
    SHEETS.mkdir(parents=True, exist_ok=True)
    cell_w, cell_h, cols = 400, 290, 3
    rows = (len(items) + cols - 1) // cols
    im = Image.new('RGB', (cols * cell_w, max(rows, 1) * cell_h), 'white')
    draw = ImageDraw.Draw(im)
    for i, it in enumerate(items):
        try:
            t = Image.open(io.BytesIO(get(it['thumb']))).convert('RGB')
            t.thumbnail((cell_w - 10, cell_h - 30))
            x, y = (i % cols) * cell_w + 5, (i // cols) * cell_h + 24
            im.paste(t, (x, y))
        except Exception as e:
            print(f'  (thumbnail {i + 1} failed: {e})')
        draw.text(((i % cols) * cell_w + 8, (i // cols) * cell_h + 6), f'#{i + 1}  {it["w"]}x{it["h"]}', fill='black')
        time.sleep(0.4)
    path = SHEETS / (re.sub(r'[^a-z0-9]+', '-', name.lower()).strip('-')[:60] + '.jpg')
    im.save(path, quality=80)
    return path


def listing(items, name):
    if not items:
        print('No usable freely licensed photos found. Try other words.')
        return
    for i, it in enumerate(items, 1):
        print(f'#{i} {it["title"]}\n    {it["w"]}x{it["h"]} | {it["license"]} | {it["author"][:60]} | {it["date"]}\n    {it["desc"]}')
    print('\nContact sheet (open it to look at the photos):', sheet(items, name))


def save(img, name, args, credit):
    img = img.convert('RGB')
    changes = 'resized'
    if '--box' in args:  # left,top,right,bottom as fractions of the original, e.g. 0,0.2,0.65,1
        l, t, r, b = (float(x) for x in args[args.index('--box') + 1].split(','))
        img = img.crop((round(l * img.width), round(t * img.height), round(r * img.width), round(b * img.height)))
        changes = 'cropped and resized'
    if '--crop' in args:
        rw, rh = (float(x) for x in args[args.index('--crop') + 1].split(':'))
        fx, fy = (float(x) for x in args[args.index('--focus') + 1].split(',')) if '--focus' in args else (0.5, 0.5)
        w, h = img.size
        if w / h > rw / rh:
            nw, nh = round(h * rw / rh), h
        else:
            nw, nh = w, round(w * rh / rw)
        left = min(max(round(fx * w - nw / 2), 0), w - nw)
        top = min(max(round(fy * h - nh / 2), 0), h - nh)
        img = img.crop((left, top, left + nw, top + nh))
        changes = 'cropped and resized'
    if img.width < 1200:
        print(f'WARNING: source is only {img.width}px wide. Pick a larger photo if you can.')
    for width in (1400, 800):
        im = img if img.width <= width else img.resize((width, round(img.height * width / img.width)), Image.LANCZOS)
        im.save(IMG / f'{name}-{width}.webp', 'WEBP', quality=80, method=6)
        if width == 1400:
            big = im.size
    credit['changes'] = changes
    print(json.dumps({'file': name, 'width': big[0], 'height': big[1], 'alt': 'WRITE THIS after looking at the photo',
                      'caption': 'WRITE THIS', 'credit': credit}, ensure_ascii=False, indent=1))
    print(f'\nSaved assets/img/{name}-1400.webp and -800.webp. Open the 800 file to check the crop.')


def pexels_key():
    for line in (ROOT / '.env').read_text(encoding='utf-8').splitlines():
        if line.startswith('PEXELS_API_KEY='):
            return line.split('=', 1)[1].strip().strip('"')
    raise SystemExit('PEXELS_API_KEY missing in .env')


def main(a):
    if len(a) < 2:
        raise SystemExit(__doc__)
    cmd = a[0]
    if cmd == 'search':
        listing(commons({'generator': 'search', 'gsrnamespace': 6, 'gsrsearch': a[1] + ' filetype:bitmap', 'gsrlimit': 18, 'iiurlwidth': 500})[:12], a[1])
    elif cmd == 'cat':
        listing(commons({'generator': 'categorymembers', 'gcmtitle': 'Category:' + a[1], 'gcmtype': 'file', 'gcmlimit': 40, 'iiurlwidth': 500})[:15], 'cat-' + a[1])
    elif cmd == 'fetch':
        title = a[1] if a[1].startswith('File:') else 'File:' + a[1]
        # Wikimedia only serves standard thumbnail widths without rate limits, and never one wider than the original
        probe = commons({'titles': title})
        want = 3840 if '--box' in a or '--crop' in a else 1920
        fits = [w for w in (3840, 1920, 1280, 960) if w <= want and probe and w < probe[0]['w']]
        items = commons({'titles': title, 'iiurlwidth': fits[0]}) if fits else probe
        if not items:
            raise SystemExit('Not found, or the licence is not CC BY / CC BY-SA / CC0 / public domain.')
        it = items[0]
        save(Image.open(io.BytesIO(get(it['thumb']))), a[2], a,
             {'author': it['author'], 'license': it['license'], 'license_url': it['license_url'], 'source': 'Wikimedia Commons', 'source_url': it['page']})
    elif cmd == 'pexels-search':
        data = json.loads(get('https://api.pexels.com/v1/search?' + urllib.parse.urlencode({'query': a[1], 'per_page': 12, 'orientation': 'landscape'}),
                              {'Authorization': pexels_key()}))
        items = [{'title': f'pexels id {p["id"]}', 'w': p['width'], 'h': p['height'], 'license': 'Pexels licence', 'author': p['photographer'],
                  'date': '', 'desc': p.get('alt', ''), 'thumb': p['src']['medium']} for p in data.get('photos', [])]
        listing(items, 'pexels-' + a[1])
    elif cmd == 'pexels-fetch':
        p = json.loads(get(f'https://api.pexels.com/v1/photos/{a[1]}', {'Authorization': pexels_key()}))
        save(Image.open(io.BytesIO(get(p['src']['large2x']))), a[2], a,
             {'author': p['photographer'], 'license': 'Pexels licence', 'license_url': 'https://www.pexels.com/license/', 'source': 'Pexels', 'source_url': p['url']})
    else:
        raise SystemExit(__doc__)


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    main(sys.argv[1:])
