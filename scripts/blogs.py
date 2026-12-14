#!/usr/bin/env python3
"""列出 blogs.txt 里各个来源从某天起发的内容。只用标准库。
List what every source in blogs.txt has published since a date. Standard library only.
用法 / usage：python3 -I scripts/blogs.py 2026-12-07 [direction]
只有标题、日期、网址和开头一句，要不要收、写什么，读原文再定。"""
import sys, re, html, os, gzip, urllib.request, xml.etree.ElementTree as ET
from datetime import datetime, date
from email.utils import parsedate_to_datetime
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urljoin

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
since = date.fromisoformat(sys.argv[1]); want = sys.argv[2] if len(sys.argv) > 2 else None
A = '{http://www.w3.org/2005/Atom}'
MON = {m: i + 1 for i, m in enumerate('jan feb mar apr may jun jul aug sep oct nov dec'.split())}
M = r'(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?'
PATS = [(re.compile(M + r' (\d{1,2})(?:st|nd|rd|th)?,? (20\d\d)'), lambda g: (int(g[2]), MON[g[0].lower()], int(g[1]))),
        (re.compile(r'\b(\d{1,2}) ' + M + r',? (20\d\d)'), lambda g: (int(g[2]), MON[g[1].lower()], int(g[0]))),
        (re.compile(r'\b(20\d\d)[-./](\d{1,2})[-./](\d{1,2})\b'), lambda g: (int(g[0]), int(g[1]), int(g[2]))),
        (re.compile(r'\b(\d{1,2})/(\d{1,2})/(20)?(\d\d)\b'), lambda g: (2000 + int(g[3]), int(g[0]), int(g[1]))),
        (re.compile(M + r' (20\d\d)'), lambda g: (int(g[1]), MON[g[0].lower()], 0))]

def find_date(s):
    for p, f in PATS:
        m = p.search(s)
        if m:
            y, mo, d = f(m.groups())
            try: date(y, mo, d or 1); return y, mo, d
            except ValueError: pass

def fresh(t):
    y, mo, d = t
    return date(y, mo, d) >= since if d else (y, mo) >= (since.year, since.month)

def clean(s, n=160): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s or ''))).strip()[:n]

def rss(raw):
    r = ET.fromstring(raw); out = []
    for i in r.iter():
        if i.tag not in ('item', A + 'entry'): continue
        da = i.findtext('pubDate') or i.findtext(A + 'published') or i.findtext(A + 'updated') or ''
        try: d = parsedate_to_datetime(da).date()
        except Exception:
            try: d = datetime.fromisoformat(da.strip().replace('Z', '+00:00')).date()
            except Exception: continue
        if d < since: continue
        l = i.find(A + 'link')
        out.append((d.isoformat(), clean(i.findtext('title') or i.findtext(A + 'title')), (i.findtext('link') or (l.get('href') if l is not None else '')).strip(), clean(i.findtext('description') or i.findtext(A + 'summary'), 120)))
    return out

def page(raw, url):
    s = re.sub(r'(?s)<!--.*?-->|<(script|style|svg|noscript)[^>]*>.*?</\1>', ' ', raw.decode('utf-8', 'replace'))
    s = re.sub(r'<a\s[^>]*?href="([^"]+)"[^>]*>', lambda m: '\n@@' + urljoin(url, html.unescape(m.group(1))) + '\n', s)
    L = [x.strip() for x in html.unescape(re.sub(r'<[^>]+>', '\n', s)).split('\n') if x.strip()]
    out, seen = [], set()
    for k, x in enumerate(L):
        if x.startswith('@@') or len(x) > 60: continue
        t = find_date(x)
        if not t or not fresh(t): continue
        near = [y for y in L[max(0, k - 5):k + 6] if y != x]
        key = tuple(y for y in near if y.startswith('@@'))[:3]
        if (t, key) in seen: continue
        seen.add((t, key))
        out.append(('%d-%02d' % t[:2] + ('-%02d' % t[2] if t[2] else ' (month only)'), ' / '.join(y[:110].replace('@@', '') for y in near), '', ''))
    return out

def run(src):
    name, kind, url, dirs = src
    try:
        q = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (feed reader)'})
        raw = urllib.request.urlopen(q, timeout=30).read()
        if raw[:2] == b'\x1f\x8b': raw = gzip.decompress(raw)
        return src, (rss(raw) if kind == 'rss' else page(raw, url)), None
    except Exception as e: return src, [], str(e)[:100]

S = []
for line in open(os.path.join(HERE, 'blogs.txt'), encoding='utf-8'):
    if line.strip() and not line.startswith('#'):
        p = [x.strip() for x in line.split('|')]
        if not want or want in p[3].split(',') or p[3] == 'all': S.append(p)
with ThreadPoolExecutor(6) as ex:
    for (name, kind, url, dirs), items, err in ex.map(run, S):
        print(f'\n## {name} ({dirs})' + (f' FAILED: {err}. Open in a browser: {url}' if err else '' if items else ' nothing new'))
        for d, t, l, x in items: print(f'- {d} {t}' + (f' | {l}' if l else '') + (f' | {x}' if x else ''))
