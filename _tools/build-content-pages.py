#!/usr/bin/env python3
"""Build /content/<slug>/ pages (one per site on /content/), update the /content/ card links and sitemap.xml.

Facts come only from the sites themselves (read 2026-12-16). Re-run is idempotent.
Screenshots (img/desktop-1.webp, desktop-2.webp, phone-1.webp under content/<slug>/) are made by the designer seat.
"""
import html
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent

ITEMS = [
    {
        "slug": "all-printable", "name": "All Printable", "url": "https://all-printable.com/", "domain": "all-printable.com",
        "accent": "#b4472e",
        "lede": "Printable calendars, planners and paper that come out the right size.",
        "what": "All Printable makes printable calendars, planners and paper. Each one is generated in the browser and printed at true paper dimensions.",
        "who": "For people who print calendars, graph paper, budgets and flashcards and want them to come out at the size on the page.",
        "facts": ["30 printables across calendars, paper, home, learning, games and cards",
                  "Public holidays for 42 countries, for any year",
                  "18 paper sizes",
                  "Month and day names in 25 languages"],
        "alt": "The All Printable home page",
        "related": [("youtube/", "YouTube channels")],
    },
    {
        "slug": "honeystorm", "name": "HoneyStorm", "url": "https://honeystorm.com", "domain": "honeystorm.com",
        "accent": "#d9a520",
        "lede": "Original designs, prints, and merch.",
        "what": "HoneyStorm is original designs, large-print puzzle books and planners, sold across Redbubble, Creative Fabrica and Amazon.",
        "who": "For anyone shopping for designs, prints and merch, or for a big-print puzzle book.",
        "facts": ["Shop on Redbubble, Creative Fabrica and Amazon",
                  "Large-print puzzle books, including Word Wiz: Large-Print Word Search, and planners",
                  "HoneyStorm History and HoneyStormQuiz on YouTube"],
        "alt": "The HoneyStorm home page",
        "related": [("books/", "Our books"), ("youtube/honeystorm-history/", "HoneyStorm History on YouTube"),
                    ("youtube/honeystorm-quiz/", "HoneyStormQuiz on YouTube")],
    },
    {
        "slug": "otto-lotti", "name": "Otto &amp; Lotti", "url": "https://otto-lotti.com/", "domain": "otto-lotti.com",
        "accent": "#c2683f",
        "lede": "Two little otters, and a daily dose of joy.",
        "what": "Otto and Lotti are two little otters living their best life: snack breaks, splashy dives and belly flops, and cute adventures, shared on YouTube.",
        "who": "For anyone who wants a daily dose of otter joy in their feed.",
        "facts": ["Two otters: Otto and Lotti",
                  "Snack breaks, splashy dives and belly flops",
                  "New moments on YouTube"],
        "alt": "The Otto and Lotti home page",
        "related": [("youtube/otto-lotti/", "Otto &amp; Lotti on YouTube")],
    },
    {
        "slug": "the-trip-now", "name": "The Trip Now", "url": "https://thetripnow.com/", "domain": "thetripnow.com",
        "accent": "#2f7d6b",
        "lede": "Travel art and pocket guides for trips worth taking.",
        "what": "The Trip Now is a community for travellers, for everyone with a place worth the trip. It has travel art to bring home and pocket guides to take along.",
        "who": "For travellers, and for anyone who wants a keepsake or a short guide for a place they love.",
        "facts": ["Bring It Home: mugs, a tee and a journal with travel art",
                  "Pocket Guides, such as Napa &amp; Sonoma Wine Country in 3 Days and Big Sur &amp; the Monterey Coast in 3 Days",
                  "Book Passage: a poster store"],
        "alt": "The Trip Now home page",
        "related": [("youtube/the-trip-now/", "The Trip Now on YouTube")],
    },
]


def plain(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s))


_SRC = (ROOT / "content/index.html").read_text()
CTOP = re.search(r"<!-- CTOP:START.*?<!-- CTOP:END -->", _SRC, re.S).group(0)
FOOTER = re.search(r"<!-- FOOTER:START.*?<!-- FOOTER:END -->", _SRC, re.S).group(0)


def page(it, others):
    slug, name = it["slug"], it["name"]
    pn = plain(name)
    desc = html.escape(f"{pn}: {plain(it['lede'])} {plain(it['what'])}", quote=True)
    canon = f"https://mochi-factory.com/content/{slug}/"
    shot = ""
    img = ROOT / "content" / slug / "img"
    if (img / "desktop-1.webp").exists():
        a = html.escape(it["alt"], quote=True)
        shot = (f'\n  <p class="site-shot"><a href="{it["url"]}" target="_blank" rel="noopener">'
                f'<img src="/content/{slug}/img/desktop-1.webp" width="1200" height="750" alt="{a}"></a></p>\n'
                f'  <div class="site-more">\n'
                f'    <img src="/content/{slug}/img/desktop-2.webp" width="1200" height="750" alt="{a}, further down" loading="lazy">\n'
                f'    <img class="phone" src="/content/{slug}/img/phone-1.webp" width="600" height="1200" alt="{a} on a phone" loading="lazy">\n'
                f'  </div>\n')
    facts = "\n".join(f"    <li>{f}</li>" for f in it["facts"])
    rel = [f'    <li><a href="/{p.lstrip("/")}">{t}</a></li>' for p, t in it["related"]]
    rel += [f'    <li><a href="/content/{o["slug"]}/">{o["name"]}</a></li>' for o in others]
    rel.append('    <li><a href="/content/">All content</a></li>')
    rel = "\n".join(rel)
    ld = ('{"@context": "https://schema.org", "@type": "WebSite", "name": "%s", "url": "%s", "description": "%s", '
          '"publisher": {"@type": "Organization", "name": "Mochi Factory", "url": "https://mochi-factory.com/"}}'
          % (pn.replace('"', '\\"'), it["url"], plain(it["what"]).replace('"', '\\"')))
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{name} &middot; Mochi Factory</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canon}">
<meta property="og:title" content="{html.escape(pn, quote=True)}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="{canon}">
<link rel="stylesheet" href="/assets/site.css">
<script type="application/ld+json">{ld}</script>
<style>
  .content-hero {{ margin: 1.25rem 0 2rem; }}
  .content-hero p {{ line-height: 1.55; }}
  .visit {{ display: inline-block; padding: 0.7rem 1.3rem; border-radius: 0.5rem; background: {it["accent"]}; color: #fff; font-weight: 600; text-decoration: none; }}
  .visit:hover {{ filter: brightness(1.08); }}
  .site-shot {{ margin: 0 0 2rem; }}
  .site-shot img {{ display: block; width: 100%; height: auto; border-radius: 0.6rem; border: 1px solid rgba(128,128,128,0.3); }}
  .site-more {{ display: flex; gap: 1rem; align-items: flex-start; margin: 0 0 2rem; }}
  .site-more img {{ min-width: 0; flex: 1 1 auto; height: auto; border-radius: 0.6rem; border: 1px solid rgba(128,128,128,0.3); }}
  .site-more img.phone {{ flex: 0 0 28%; max-width: 14rem; }}
  @media (max-width: 34rem) {{ .site-more {{ flex-direction: column; }} .site-more img, .site-more img.phone {{ flex: none; width: 100%; max-width: none; }} }}
  .facts {{ margin: 0 0 2rem; padding-left: 1.2rem; line-height: 1.6; }}
  .related {{ list-style: none; padding: 0; margin: 0 0 2rem; display: grid; gap: 0.5rem; }}
</style>
<link rel="stylesheet" href="/assets/sub.css">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
</head>

<body>
{CTOP}
<div class="page">

  <header>
    <p class="eyebrow"><a href="/content/">Content</a></p>
    <h1 class="page-title">{name}</h1>
    <p class="page-lede">{it["lede"]}</p>
  </header>

  <div class="content-hero">
    <p>{it["what"]}</p>
    <p>{it["who"]}</p>
    <p><a class="visit" href="{it["url"]}" target="_blank" rel="noopener">Visit {name} &#8599;</a> <span class="domain">{it["domain"]}</span></p>
  </div>
{shot}
  <p class="section-label">What you will find</p>
  <ul class="facts">
{facts}
  </ul>

  <p class="section-label">Related</p>
  <ul class="related">
{rel}
  </ul>

{FOOTER}

</div>
<script src="/assets/ptk-analytics.js" defer></script>
<script src="https://api.88eggs.com/feedback/widget.js?v=2" data-key="fk_AQATHVVwLl3BAOYwccx_nO1h" async></script>
</body>
</html>
'''


def main():
    for it in ITEMS:
        d = ROOT / "content" / it["slug"]
        d.mkdir(exist_ok=True)
        others = [o for o in ITEMS if o is not it]
        (d / "index.html").write_text(page(it, others))
    # /content/ cards link to the new pages, not straight out.
    p = ROOT / "content/index.html"; s = p.read_text()
    for it in ITEMS:
        pat = re.compile(r'<a class="card" style="--accent: ' + re.escape(it["accent"]) + r'" href="[^"]*"[^>]*>')
        s, n = pat.subn(f'<a class="card" style="--accent: {it["accent"]}" href="/content/{it["slug"]}/">', s)
        assert n == 1, it["slug"]
    old = "Twenty-six generators that draw in the browser and print at true paper dimensions &mdash; a 5&nbsp;mm square really measures 5&nbsp;mm. No account, no watermark, nothing uploaded."
    new = "Thirty printables that draw in the browser and print at true paper dimensions &mdash; a 5&nbsp;mm square really measures 5&nbsp;mm."
    s = s.replace(old, new)
    s = s.replace(' &#8599;</span>', '</span>')  # cards open internal pages; the arrow stays on the Visit button
    p.write_text(s)
    sm = ROOT / "sitemap.xml"; s = sm.read_text()
    anchor = "  <url><loc>https://mochi-factory.com/content/</loc></url>\n"
    for it in ITEMS:
        line = f"  <url><loc>https://mochi-factory.com/content/{it['slug']}/</loc></url>\n"
        if line not in s:
            s = s.replace(anchor, anchor + line)
    sm.write_text(s)


main()
