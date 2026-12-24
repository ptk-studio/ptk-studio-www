#!/usr/bin/env python3
"""Fail when neighbouring blocks on a section page touch or overlap.

Serves the repo on localhost, opens each page at desktop (1280px) and phone
(390px) width in headless Chromium (Playwright), and compares every pair of
vertically adjacent siblings in: .page, .page > header, ul.properties, .post-list.
A pair fails when they overlap horizontally and the visible gap between them is
under MIN_GAP px. Run in CI (.github/workflows/spacing.yml); needs
`pip install playwright && playwright install --with-deps chromium`.
"""
import functools, http.server, socketserver, sys, threading
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
PAGES = ["/apps/", "/books/", "/youtube/", "/content/", "/tools/", "/blog/", "/for/", "/for/couples/", "/for/college-students/", "/for/travellers/", "/shopify/", "/shopify/catalog-fixer/", "/shopify/catalog-fixer/privacy/", "/apps/story-pop/", "/apps/story-pop/support/", "/apps/story-pop/privacy/", "/apps/category/productivity/"]
WIDTHS = [1280, 390]
MIN_GAP = 8  # px

JS = """
(min) => {
  const out = [];
  const sels = [".page", ".page > header", "ul.properties", "ul.post-list"];
  const vis = e => { const r = e.getBoundingClientRect(); const c = getComputedStyle(e);
    if (e.tagName === "FOOTER") return false; // footer spaces itself with padding-top, no border
    return r.width > 0 && r.height > 0 && c.visibility !== "hidden" && c.position !== "fixed" && c.position !== "absolute"; };
  const name = e => e.tagName.toLowerCase() + (e.className && typeof e.className === "string" ? "." + e.className.trim().split(/\\s+/).join(".") : "");
  for (const sel of sels) for (const box of document.querySelectorAll(sel)) {
    const kids = [...box.children].filter(vis).map(e => [e, e.getBoundingClientRect()]);
    for (let i = 0; i < kids.length; i++) for (let j = i + 1; j < kids.length; j++) {
      const [a, ra] = kids[i], [b, rb] = kids[j];
      const [up, ru, dn, rd] = ra.top <= rb.top ? [a, ra, b, rb] : [b, rb, a, ra];
      if (Math.min(ru.right, rd.right) - Math.max(ru.left, rd.left) <= 1) continue; // side by side
      const gap = rd.top - ru.bottom;
      if (gap < 0 && rd.top < ru.bottom && ru.top === rd.top) continue; // same row
      if (gap < min) out.push(`${name(up)} -> ${name(dn)}: gap ${gap.toFixed(1)}px`);
    }
  }
  return out;
}
"""

def main():
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(ROOT))
    handler.log_message = lambda *a, **k: None
    srv = socketserver.TCPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{srv.server_address[1]}"
    bad = 0
    with sync_playwright() as p:
        b = p.chromium.launch()
        for w in WIDTHS:
            pg = b.new_page(viewport={"width": w, "height": 900})
            for path in PAGES:
                pg.goto(base + path)
                pg.wait_for_load_state("load")
                for msg in pg.evaluate(JS, MIN_GAP):
                    print(f"FAIL {path} @{w}px: {msg}")
                    bad += 1
        b.close()
    srv.shutdown()
    print("spacing OK" if not bad else f"{bad} touching block pair(s) (< {MIN_GAP}px)")
    return 1 if bad else 0

if __name__ == "__main__":
    sys.exit(main())
