#!/usr/bin/env python3
"""Fail if a book card links out instead of to our own /books/<slug>/ page.

Checks every *.html in the repo:
  1. every <a class="card book"> points to /books/<slug>/ and that page exists;
  2. no link anywhere goes to amazon.com/dp/<ASIN> of one of our books, except
     the "Buy on Amazon" button (class="buy") on the book's own page;
  3. every book page is in sitemap.xml.
Run from the repo root: python3 _tools/check-book-links.py  (exit 1 on failure).
"""
import os, re, sys
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(root)
slugs = sorted(d for d in os.listdir('books')
               if os.path.isfile(f'books/{d}/index.html')
               and 'class="buy"' in open(f'books/{d}/index.html').read())  # book pages only (not category/gift pages)
asins = {}
for s in slugs:
    m = re.search(r'class="buy" href="https://www\.amazon\.com/dp/([A-Z0-9]+)', open(f'books/{s}/index.html').read())
    if m: asins[m.group(1)] = s
sitemap = open('sitemap.xml').read()
bad = []
for s in slugs:
    if f'/books/{s}/' not in sitemap: bad.append(f'books/{s}: missing from sitemap.xml')
for dp, dn, fn in os.walk('.'):
    dn[:] = [d for d in dn if not d.startswith('.')]
    for f in fn:
        if not f.endswith('.html'): continue
        path = os.path.join(dp, f)[2:]
        t = open(path).read()
        for m in re.finditer(r'<a\b[^>]*>', t):
            tag = m.group(0)
            href = re.search(r'href="([^"]*)"', tag)
            href = href.group(1) if href else ''
            if 'class="card book"' in tag:
                mm = re.fullmatch(r'/books/([a-z0-9-]+)/', href)
                if not mm or mm.group(1) not in slugs:
                    bad.append(f'{path}: book card links to {href[:80]} (needs its own /books/<slug>/ page)')
            am = re.search(r'amazon\.com/dp/([A-Z0-9]+)', href)
            if am and am.group(1) in asins:
                own = path == f'books/{asins[am.group(1)]}/index.html' and 'class="buy"' in tag
                if not own:
                    bad.append(f'{path}: links to Amazon for {asins[am.group(1)]}; link /books/{asins[am.group(1)]}/ instead')
print('\n'.join(bad) or f'OK: {len(slugs)} book pages, all book cards link to their own page')
sys.exit(1 if bad else 0)
