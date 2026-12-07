#!/usr/bin/env python3
"""Apply the direction C subpage chrome (D77): sub.css link, shared top nav, and a
shared footer on pages that have none. Idempotent; page content and URLs untouched.
Skips the home page, redirect stubs and non-site files. Run from the repo root."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP_DIRS = {".git", "_tools", "mochi-agent", "node_modules", "assets"}
CSS = '<link rel="stylesheet" href="/assets/sub.css">'
TOP = '''<!-- CTOP:START (D77, _tools/apply-c-style.py) -->
<div class="cx-top">
  <a class="cx-brand" href="/"><img class="cx-gear cx-gear-light" src="/assets/home/gear-plum.svg" alt="" width="24" height="24"><img class="cx-gear cx-gear-dark" src="/assets/home/gear-light.svg" alt="" width="24" height="24"><span>Mochi Factory</span></a>
  <button class="cx-menu" type="button" aria-expanded="false" aria-controls="cx-nav" id="cx-menu">Menu &#9776;</button>
  <nav class="cx-nav" id="cx-nav" aria-label="Primary"><a href="/apps/">Apps</a><a href="/books/">Books</a><a href="/youtube/">YouTube</a><a href="/content/">Content</a></nav>
</div>
<script src="/assets/sub.js" defer></script>
<!-- CTOP:END -->
'''
FOOT = '''<!-- CFOOT:START -->
<footer class="cx-footer"><p>Everything we publish is made for entertainment. Nothing on our properties is professional advice &mdash; travel, financial, or otherwise.</p><p><a href="mailto:hello@mochi-factory.com">hello@mochi-factory.com</a> &middot; &copy; 2026 Mochi Factory &middot; <a href="/privacy/">Privacy</a></p></footer>
<!-- CFOOT:END -->
'''
def apply(html):
    if "http-equiv=\"refresh\"" in html or "<body" not in html: return None
    h = re.sub(r"<!-- CTOP:START.*?<!-- CTOP:END -->\n?", "", html, flags=re.S)
    h = re.sub(r"<!-- CFOOT:START.*?<!-- CFOOT:END -->\n?", "", h, flags=re.S)
    h = h.replace(CSS + "\n", "")
    h = h.replace("</head>", CSS + "\n</head>", 1)
    h = re.sub(r"(<body[^>]*>\n?)", lambda m: m.group(1) + TOP, h, count=1)
    if "<footer" not in h:
        h = h.replace("</body>", FOOT + "</body>", 1)
    return h
def main():
    n = 0
    for d, ds, fs in os.walk(ROOT):
        ds[:] = [x for x in ds if x not in SKIP_DIRS]
        for f in fs:
            if not f.endswith(".html"): continue
            p = os.path.join(d, f); rel = os.path.relpath(p, ROOT)
            if rel in ("index.html", "google50db16c40b1c63ec.html"): continue
            s = open(p, encoding="utf-8").read(); o = apply(s)
            if o is None or o == s: continue
            open(p, "w", encoding="utf-8").write(o); n += 1
    print(f"{n} pages updated")
if __name__ == "__main__": main()
