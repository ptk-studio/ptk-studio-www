"""Shared by apply-footer.py and check-footer.py: the one footer block and which pages it covers."""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP_DIRS = {".git", "_tools", "mochi-agent", "node_modules", "assets", ".github"}
# Not site pages: Google verification file and "This page has moved" stubs (they redirect, no footer to show).
NOT_PAGES = {
    "google50db16c40b1c63ec.html",
    # The admin password setup page: a one-time tool, unlisted, with no footer, no analytics and
    # no outside scripts (its own CSP forbids sending anything). Removed after setup.
    "admin-setup/index.html",
}
START = "<!-- FOOTER:START (shared footer, _tools/apply-footer.py) -->"
END = "<!-- FOOTER:END -->"
BLOCK_RE = re.compile(r"<!-- FOOTER:START.*?<!-- FOOTER:END -->", re.S)
# every page must show these (href fragment, label)
REQUIRED = [
    ("https://x.com/MochiFactory88", "X (@MochiFactory88)"),
    ("https://www.reddit.com/user/Mochi-Factory/", "Reddit (u/Mochi-Factory)"),
    ('href="/blog/"', "Blog"),
    ('href="/privacy/"', "Privacy"),
    ("mailto:hello@mochi-factory.com", "hello@mochi-factory.com"),
]
def pages():
    for d, ds, fs in os.walk(ROOT):
        ds[:] = sorted(x for x in ds if x not in SKIP_DIRS)
        for f in sorted(fs):
            if not f.endswith(".html"): continue
            rel = os.path.relpath(os.path.join(d, f), ROOT)
            if rel in NOT_PAGES: continue
            yield rel
def is_stub(html):
    return 'http-equiv="refresh"' in html or "This page has moved" in html
PTK_APPS = {"hanzi-echo", "list", "love-coupons", "mochi-arcade", "mochi-dazi", "mochi-sports", "passport-photo", "photo-tidy-up"}  # apps published by PTK Ventures LLC (kept from their old footers)
def app_line(rel):
    """Per-app Support/Privacy policy links (App Store legal pages), only if that app has them."""
    parts = rel.split(os.sep)
    # Catalog Fixer's privacy page lives at /catalog-fixer/privacy/ (Shopify's listing form rejects "shopify" in the address; #45 B14)
    if parts[:2] == ["catalog-fixer", "privacy"]:
        return '  <p class="mf-footer-app"><a href="/shopify/catalog-fixer/">App page</a> &middot; <a href="/catalog-fixer/privacy/">Privacy policy</a></p>\n'
    if parts[:3] == ["shopify", "catalog-fixer", "index.html"]:
        return '  <p class="mf-footer-app"><a href="/catalog-fixer/privacy/">Privacy policy</a></p>\n'
    # Well Said's privacy page is at /well-said/privacy/ for the same reason (#52)
    if parts[:2] == ["well-said", "privacy"]:
        return '  <p class="mf-footer-app"><a href="/shopify/well-said/">App page</a> &middot; <a href="/well-said/privacy/">Privacy policy</a></p>\n'
    if parts[:3] == ["shopify", "well-said", "index.html"]:
        return '  <p class="mf-footer-app"><a href="/well-said/privacy/">Privacy policy</a></p>\n'
    if len(parts) >= 3 and parts[0] in ("apps", "shopify") and parts[1] != "category":
        sec = parts[0]; s = parts[1]; out = []
        if s in PTK_APPS: out.append("PTK Ventures LLC")
        if len(parts) > 3 or parts[2] != "index.html": out.append(f'<a href="/{sec}/{s}/">App page</a>')
        for k, label in (("support", "Support"), ("privacy", "Privacy policy")):
            if os.path.exists(os.path.join(ROOT, sec, s, k, "index.html")):
                out.append(f'<a href="/{sec}/{s}/{k}/">{label}</a>')
        if out: return '  <p class="mf-footer-app">' + " &middot; ".join(out) + "</p>\n"
    return ""
def own_footer(rel):
    """Pages whose footer is made elsewhere (home by hand, blog by build-blog.py): checked for the links only."""
    return rel == "index.html" or rel.startswith("blog" + os.sep)
def block(rel, html=""):
    consent = ' <span class="dot">&middot;</span>\n    <a href="#" id="ptk-consent">Usage stats</a>' if "ptk-analytics.js" in html else ""
    return (START + '\n<footer class="mf-footer">\n'
        '  <p>Everything we publish is made for entertainment. Nothing on our properties is professional advice &mdash; travel, financial, or otherwise.</p>\n'
        + app_line(rel) +
        '  <p class="footer-links">\n'
        '    <a href="mailto:hello@mochi-factory.com">hello@mochi-factory.com</a> <span class="dot">&middot;</span>\n'
        '    <span>&copy; 2026 Mochi Factory</span> <span class="dot">&middot;</span>\n'
        '    <a href="/blog/">Blog</a> <span class="dot">&middot;</span>\n'
        '    <a href="/for/">For you</a> <span class="dot">&middot;</span>\n'
        '    <a href="/privacy/">Privacy</a> <span class="dot">&middot;</span>\n'
        '    <a href="https://x.com/MochiFactory88" rel="me noopener" target="_blank" aria-label="Mochi Factory on X (@MochiFactory88)">X</a> <span class="dot">&middot;</span>\n'
        '    <a href="https://www.reddit.com/user/Mochi-Factory/" rel="me noopener" target="_blank" aria-label="Mochi Factory on Reddit (u/Mochi-Factory)">Reddit</a>' + consent + '\n'
        '  </p>\n</footer>\n' + END + "\n")
def missing(html):
    """Required links not inside the FOOTER block (or, for the home page, inside its own footer)."""
    m = BLOCK_RE.search(html)
    if m: scope = m.group(0)
    else:
        f = re.search(r"<footer.*?</footer>", html, re.S); scope = f.group(0) if f else ""
    return [lab for frag, lab in REQUIRED if frag not in scope]
