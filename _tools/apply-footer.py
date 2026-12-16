#!/usr/bin/env python3
"""Write the one shared footer block (FOOTER:START..END, see footer_lib.py) into every page. Idempotent.
Replaces the page's old <footer>, or <p class="footer">, or inserts before </body> when it has none.
Skips the home page (hand-made footer with the BLOGLINK marker) and blog/ (footers written by build-blog.py); check-footer.py still checks their links,
redirect stubs and the Google verification file. Run from anywhere: python3 _tools/apply-footer.py"""
import os, re, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from footer_lib import *
def apply(rel, h):
    if is_stub(h) or "</body>" not in h: return h
    b = block(rel, h)
    if BLOCK_RE.search(h): return BLOCK_RE.sub(lambda m: b.rstrip("\n"), h, count=1)
    n = len(re.findall(r"<footer.*?</footer>", h, re.S))
    if n: return re.sub(r"[ \t]*<footer.*?</footer>\n?", lambda m: b, h, flags=re.S, count=1)
    h = re.sub(r'[ \t]*<p class="footer">.*?</p>\n?', "", h, flags=re.S)
    return h.replace("</body>", b + "</body>", 1)
def main():
    n = 0
    for rel in pages():
        if own_footer(rel): continue
        p = os.path.join(ROOT, rel); s = open(p, encoding="utf-8").read(); o = apply(rel, s)
        if o != s: open(p, "w", encoding="utf-8").write(o); n += 1
    print(f"footer block written to {n} pages")
main()
