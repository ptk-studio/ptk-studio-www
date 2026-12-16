#!/usr/bin/env python3
"""Fail if a blog tag page lacks noindex or the 3 icon links, or sitemap.xml lists a /blog/tag/ URL (build-blog.py once undid this)."""
import glob, os, sys
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
bad = []
for f in sorted(glob.glob(os.path.join(ROOT, "blog", "tag", "*", "index.html"))):
    h = open(f, encoding="utf-8").read(); rel = os.path.relpath(f, ROOT)
    for need in ('<meta name="robots" content="noindex,follow">', 'href="/assets/favicon.svg"', 'href="/favicon.ico"', 'href="/assets/apple-touch-icon.png"'):
        if need not in h: bad.append(f"{rel}: missing {need}")
if "/blog/tag/" in open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read(): bad.append("sitemap.xml lists /blog/tag/ pages")
print("\n".join(bad) if bad else "blog tags OK"); sys.exit(1 if bad else 0)
