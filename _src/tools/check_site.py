"""Check the built site: every internal link and asset resolves, one H1 per page,
no leftover {{tokens}}, and no photo is reused across city pages.

  python _src/tools/check_site.py        (run after python _src/build.py)
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.stdout.reconfigure(encoding='utf-8')
pages = [p for p in ROOT.glob('**/index.html') if not any(part.startswith(('_', '.')) for part in p.relative_to(ROOT).parts)]
pages.append(ROOT / '404.html')
problems = 0


def exists(href):
    href = href.split('#')[0].split('?')[0]
    if not href or href == '/':
        return True
    target = ROOT / href.lstrip('/')
    return target.is_file() or (target / 'index.html').is_file()


for page in sorted(pages):
    s = page.read_text(encoding='utf-8')
    rel = '/' + str(page.relative_to(ROOT).parent).replace('\\', '/').strip('.') if page.name == 'index.html' else '/404.html'
    out = []
    refs = set(re.findall(r'(?:href|src)="(/[^"]*)"', s))
    for srcset in re.findall(r'srcset="([^"]*)"', s):
        refs |= {part.strip().split(' ')[0] for part in srcset.split(',')}
    refs |= set(re.findall(r'url\((/assets/[^)]+)\)', s))
    for r in sorted(refs):
        if r.startswith('/') and not exists(r):
            out.append(f'broken: {r}')
    h1 = len(re.findall(r'<h1\b', s))
    if h1 != 1:
        out.append(f'{h1} <h1> tags')
    left = re.findall(r'\{\{[a-z_]+\}\}', s)
    if left:
        out.append(f'leftover tokens {set(left)}')
    for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
        try:
            json.loads(m.group(1))
        except Exception as e:
            out.append(f'invalid JSON-LD: {e}')
    if out:
        problems += len(out)
        print(rel)
        for o in out:
            print('   ', o)

# the same photo on two city pages
seen = Counter()
where = {}
for f in sorted((ROOT / '_src' / 'data' / 'cities').glob('*.json')):
    c = json.loads(f.read_text(encoding='utf-8'))
    for src in {im['credit']['source_url'] for im in (c.get('images') or {}).values()}:
        seen[src] += 1
        where.setdefault(src, []).append(f.stem)
for src, n in seen.items():
    if n > 1:
        problems += 1
        print(f'photo used on {n} city pages {where[src]}: {src}')

print(f'{len(pages)} pages checked, {problems} problems')
sys.exit(1 if problems else 0)
