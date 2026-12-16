#!/usr/bin/env python3
"""Build /for/ (persona hub) and /for/<persona>/ pages, and add them to sitemap.xml. Idempotent.

Copy is mf1-marketing-cmo1's (board item PVTI_lADOD779R84BullKzhSLgDI, 2026-12-16), used as written.
Only products live today are linked: an App Store link on the app page, or a Buy on Amazon button on the book page.
Products that are not live are plain text with no link. When one goes live, edit PERSONAS below and re-run.
Links to app/book/tool pages are plain internal links (no UTM on internal links: it would overwrite the visitor's
source in GA4). Hub and button clicks are counted by assets/ptk-analytics.js from the data-* attributes below.
"""
import html
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://mochi-factory.com"

# slug -> (name, accent, icon src)
PRODUCTS = {
    "college": ("Mochi College", "#3c6bcc", "/assets/app-icons/college.png"),
    "list": ("Mochi List", "#7b6bd6", "/assets/app-icons/list.png"),
    "worldly": ("Worldly", "#2f6d99", "/assets/app-icons/worldly.png"),
    "heartline": ("Mochi Heartline", "#d4486f", "/assets/app-icons/heartline.png"),
    "hidden-america": ("Hidden America", "#8a5a2b", "/assets/app-icons/hidden-america.png"),
    "framepop": ("Mochi FramePop", "#e0542f", "/assets/app-icons/framepop.png"),
    "52-dates": ("52 Dates for Two", "#d4486f", "/books/plan-it-keep-it-52-dates-for-two/cover.jpg"),
    "two-voices": ("Our Year in Two Voices", "#d4486f", "/books/our-year-in-two-voices/cover.jpg"),
    "love-coupons-book": ("Love Coupons for Two", "#d4486f", "/books/love-coupons-for-two/cover.webp"),
}

DATA = ('<p class="for-data"><strong>How we handle your data.</strong> No ads, no accounts. '
        'The apps send only usage counts and crash reports.{more}</p>')

DETAILS = ("No ads, no accounts. The apps send only usage counts and crash reports. "
           "Details are on each app&rsquo;s privacy page.")
TRAVEL_DATA = ("No ads, no accounts. Worldly and FramePop send only usage counts and crash reports. "
               "Hidden America sends those too, and also sends the area of the map you are viewing to the National Park Service "
               "and the name and town of a place you open to the Library of Congress; its optional guide sends data to Anthropic "
               "only if you add your own key. Details are on each app&rsquo;s privacy page: "
               '<a href="/apps/worldly/privacy/">Worldly</a>, <a href="/apps/hidden-america/privacy/">Hidden America</a>, '
               '<a href="/apps/framepop/privacy/">FramePop</a>.')

# persona slug -> photo (files in img/for/, see img/CREDITS.md). alt text describes the picture only.
PHOTOS = {
    "college-students": {
        "key": "college", "alt": "An empty college lawn in autumn, with orange and red leaves in front of a brick building with arched doorways.",
        "credit": ('Photo: <a href="https://commons.wikimedia.org/wiki/File:Autumn_at_Hendricks_Hall_on_the_University_of_Oregon_campus.jpg">Rick Obst</a>, '
                   '<a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>, cropped.'),
    },
    "couples": {
        "key": "couples", "alt": "A quiet restaurant in the evening, with warm paper lanterns over tables set for two.",
        "credit": ('Photo: <a href="https://commons.wikimedia.org/wiki/File:Restaurant_in_Place_D%27Youville,_Quebec_City.jpg">Wilfredo Rodr&iacute;guez</a>, '
                   '<a href="https://creativecommons.org/publicdomain/zero/1.0/">CC0</a>, cropped.'),
    },
    "travellers": {
        "key": "travel", "alt": "A turquoise mountain lake in the Rockies, with snow-capped peaks reflected in the water.",
        "credit": ('Photo: <a href="https://commons.wikimedia.org/wiki/File:Moraine_Lake_17092005.jpg">Gorgo</a>, '
                   'public domain, cropped.'),
    },
}


def pic(key, kind, widths, sizes, alt, eager=False):
    ar = {"hero": (16, 7), "card": (16, 10)}[kind]
    big = widths[0]
    srcset = ", ".join(f"/img/for/{key}-{kind}-{w}.webp {w}w" for w in widths)
    h = round(big * ar[1] / ar[0])
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    cls = ' class="for-card-img"' if kind == "card" else ""
    return (f'<img{cls} src="/img/for/{key}-{kind}-{big}.webp" srcset="{srcset}" sizes="{sizes}" '
            f'width="{big}" height="{h}" alt="{esc(alt)}" {load} decoding="async">')


PERSONAS = [
    {
        "slug": "college-students", "name": "College students", "accent": "#3c6bcc",
        "title": "Apps and tools for college students | Mochi Factory",
        "desc": "Browse U.S. colleges offline, turn any list into flash cards or a spin wheel, and look up every country. Apps and a tool for student life, from Mochi Factory.",
        "h1": "For college students",
        "intro": "Whether you are still choosing a school or already in the middle of finals, these are the Mochi Factory apps and tools that fit student life. They run on your iPhone, none needs an account, and none shows ads.",
        "hub": "Pick a school, make a list, plan a spin. Apps and a tool for student life.",
        "icons": ["college", "list", "worldly"],
        "sections": [
            ("Choosing where to go: Mochi College",
             ["Mochi College lets you browse U.S. colleges on your iPhone using the federal College Scorecard, the public dataset colleges report into. You can filter by state, tuition, acceptance rate or campus setting, and sort by tuition, graduation rate or graduate earnings. Save the schools you like to a shortlist and add notes, such as a deadline or a campus visit date. The data is stored inside the app, so searching it works without signal, say on a campus tour with poor coverage. One honest note: the figures come from the April 2025 Scorecard release, so treat them as the shape of a school rather than a quote. Costs in particular are what was last reported, not what you will be billed."],
             [("Mochi College", "/apps/college/", "college")]),
            ("Studying and deciding: Mochi List",
             ["Mochi List turns one list into three things. Use it as a checklist for a reading list or a packing list, flip it into flash cards where each item reveals the note you wrote for it, or spin the wheel when a group cannot agree where to eat or who presents first. You write the list once."],
             [("Mochi List", "/apps/list/", "list")]),
            ("Try it in your browser: Spin the Wheel",
             ["Spin the Wheel is the quick version, in your browser, with your own options: study group order, dinner, who does the dishes. Make and save wheels in Mochi List on iPhone."],
             [("Spin the Wheel", "/tools/spin-the-wheel/", "spin-the-wheel")]),
            ("Looking up the world: Worldly",
             ["Taking geography, political science, history or planning a semester abroad? Worldly is an offline reference to 197 countries and territories: capitals, populations, heads of state, public holidays and a dated history for each. Search by country, capital or country code, bookmark the ones you need, and read it on a plane or train with no signal."],
             [("Worldly", "/apps/worldly/", "worldly")]),
        ],
        "data": DETAILS,
        "more": ('<a href="/apps/">Browse all Mochi Factory apps</a>, or see the other pages under <a href="/for/">/for/</a>.'),
    },
    {
        "slug": "couples", "name": "Couples", "accent": "#d4486f",
        "title": "Apps and books for couples | Mochi Factory",
        "desc": "One kind message at a time, plus journals and date books made for two. Apps and books for couples from Mochi Factory.",
        "h1": "For couples",
        "intro": "Small things are what keep two people close: a kind word on an ordinary day, a date that was planned, a question answered side by side. Here are the Mochi Factory apps and books made for that.",
        "hub": "Little kindnesses and a year to fill in together. An app and three books for two.",
        "icons": ["heartline", "52-dates", "two-voices"],
        "sections": [
            ("A kind message each day: Mochi Heartline",
             ["Open Mochi Heartline and a single message is waiting: something warm, something proud of you, something you needed to hear. Swipe for another, tap the heart to keep the ones that land, and find them again in Saved. Add the widget and the latest message sits on your home screen. Four looks (Cozy Heart, French Kiss, Sakura Pop, Lantern Glow) each change the colours, the type and the background music. There are no ads, no account, no streaks and nothing nagging you to come back. Read one yourself, or show one to your partner."],
             [("Mochi Heartline", "/apps/heartline/", "heartline")]),
            ("Books to do together", "BOOKS", None),
            ("A way to start",
             ["Pick one date from the 52 Dates book this week, write down what you did, and read a Heartline message to each other that evening. It takes less than an hour and costs about what you were going to spend on dinner anyway."],
             []),
            ("Coming soon",
             ["Love Coupons for Two is on its way to the App Store as an iPhone app: write a promise, send it as a coupon, your partner redeems it. We will add it here when it is live."],
             []),
        ],
        "books": [
            ("Plan It, Keep It: 52 Dates for Two", "/books/plan-it-keep-it-52-dates-for-two/", "52-dates",
             "52 low-cost date ideas for couples. Plan each date on the left page, keep the memory on the right. 6x9 paperback, 112 pages."),
            ("Our Year in Two Voices", "/books/our-year-in-two-voices/", "two-voices",
             "A fill-in couples journal: one question a week, two answers side by side. 6x9 paperback, 120 pages."),
            ("Love Coupons for Two", "/books/love-coupons-for-two/", "love-coupons-book",
             "50 little ways to spoil each other, plus blank coupons to make your own. 6x9 paperback, 112 pages."),
        ],
        "books_after": 'Not sure which? See our <a href="/books/gifts-for-couples/">Gifts for couples</a> page: three books for two, from HoneyStorm.',
        "data": DETAILS,
        "more": "",
    },
    {
        "slug": "travellers", "name": "Travellers", "accent": "#2f6d99",
        "title": "Offline apps for travellers | Mochi Factory",
        "desc": "Every country, every historic place on the U.S. National Register, and travel photos turned into short videos. Offline iPhone apps for travellers from Mochi Factory.",
        "h1": "For travellers",
        "intro": "Coverage drops out on trains, in canyons and at 38,000 feet. These Mochi Factory apps keep their data on your iPhone, so they work when your signal does not. No account, no ads.",
        "hub": "Know the place before you land, even with no signal. Offline apps for people on the move.",
        "icons": ["worldly", "hidden-america", "framepop"],
        "sections": [
            ("Know the country: Worldly",
             ["Worldly is an offline reference to 197 countries and territories. For each one: an overview of geography and people, the government and who currently leads it, the public holidays and what they mark, a dated history, and a few odd facts worth knowing. Search by country, capital or code (typing &ldquo;turkiye&rdquo; finds T&uuml;rkiye, &ldquo;Nairobi&rdquo; finds Kenya). Bookmark the countries on your route and they sit in their own tab."],
             [("Worldly", "/apps/worldly/", "worldly")]),
            ("Know the place: Hidden America",
             ["Hidden America holds every place on the National Register of Historic Places: 90,180 listings, including 2,429 National Historic Landmarks, on your phone. The map, search and browsing all work in airplane mode. Most of the country is a long way from the nearest listed place, so it opens on a list (state, city, place) instead of an empty map; New York alone has 6,099. Open a place for the federal record and why it matters. A guide can go further, reading the federal record and the Library of Congress. It covers the U.S. only."],
             [("Hidden America", "/apps/hidden-america/", "hidden-america")]),
            ("Bring the trip home: Mochi FramePop",
             ["FramePop turns your photos into a short video in about a minute, with no editing. Pick a template, drop your photos in, and the template has already chosen the timing, motion, transitions and look. Templates build your photos into one picture, such as a photo-booth strip or a pile of Polaroids, and some lift the subject out of the photo. Add your own words and emoji."],
             [("Mochi FramePop", "/apps/framepop/", "framepop")]),
            ("Coming soon",
             ["Mochi Trip, a five-question day-by-day itinerary planner, and Photo Tidy-Up, which clears your iPhone photos month by month before you leave, are not on the App Store yet. We will add them when they are."],
             []),
        ],
        "data": TRAVEL_DATA,
        "more": "",
    },
]

SOON = [
    ("For parents", "Notebooks and word searches for moms, with more on the way."),
    ("For people tidying their phone", "Clear space, make something from your photos, see what is on your Wi-Fi."),
    ("For language and world learners", "Offline references for learning about the world."),
]

STYLE = """<style>
  .for-hero { margin: 0 0 1.75rem; }
  .for-hero img { display: block; width: 100%; height: auto; aspect-ratio: 16 / 7; object-fit: cover; border-radius: 20px; background: rgba(128,128,128,0.15); }
  .for-credit { margin: 0.5rem 0 0; font-size: 0.78rem; color: var(--faint, #777); }
  .for-credit a { text-decoration: underline; }
  .for-card-img { display: block; width: 100%; height: auto; aspect-ratio: 16 / 10; object-fit: cover; border-radius: 14px; margin: 0 0 0.9rem; background: rgba(128,128,128,0.15); }
  .for-credits-hub { margin: 1.5rem 0 0; font-size: 0.78rem; color: var(--faint, #777); line-height: 1.5; }
  @media (max-width: 600px) { .for-hero img { aspect-ratio: 4 / 3; } }
  .for-icons { display: flex; gap: 0.5rem; margin: 0 0 0.75rem; }
  .for-icons img { width: 44px; height: 44px; border-radius: 10px; object-fit: cover; background: rgba(128,128,128,0.12); }
  .page > header { margin-bottom: 2rem; }
  .for-sec { margin: 0 0 2rem; }
  .for-sec h2 { margin: 0 0 0.6rem; }
  .for-sec p { line-height: 1.6; margin: 0 0 1rem; }
  .for-btns { display: flex; flex-wrap: wrap; gap: 0.6rem; margin: 0.25rem 0 0; }
  .for-books { list-style: none; padding: 0; margin: 0 0 1rem; display: grid; gap: 1rem; }
  .for-books li { display: flex; gap: 1rem; align-items: flex-start; }
  .for-books img { width: 64px; height: auto; border-radius: 6px; flex: none; border: 1px solid rgba(128,128,128,0.3); }
  .for-books h3 { margin: 0 0 0.25rem; font-size: 1.05rem; }
  .for-books p { margin: 0 0 0.25rem; }
  .for-data { margin: 0 0 2rem; line-height: 1.6; }
  .for-soon .card { opacity: 0.75; cursor: default; }
  .for-contact { margin: 2rem 0; }
</style>"""


def esc(s):
    return html.escape(s, quote=True)


_SRC = (ROOT / "content/index.html").read_text()
CTOP = re.search(r"<!-- CTOP:START.*?<!-- CTOP:END -->", _SRC, re.S).group(0)
FOOTER = re.search(r"<!-- FOOTER:START.*?<!-- FOOTER:END -->", _SRC, re.S).group(0)


def head(title, desc, canon):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Mochi Factory">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{SITE}/assets/og/mochi-factory.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Mochi Factory">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{canon}">
<link rel="stylesheet" href="/assets/site.css">
<link rel="stylesheet" href="/assets/sub.css">
{STYLE}
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
</head>

<body>
{CTOP}
<div class="page">
'''


def tail():
    return f'''
{FOOTER}

</div>
<script src="/assets/ptk-analytics.js" defer></script>
<script src="https://api.88eggs.com/feedback/widget.js?v=2" data-key="fk_AQATHVVwLl3BAOYwccx_nO1h" async></script>
</body>
</html>
'''


def icons(p):
    out = []
    for k in p["icons"]:
        name, _, src = PRODUCTS[k]
        out.append(f'<img src="{src}" width="44" height="44" alt="{esc(name)}" loading="lazy">')
    return '<div class="for-icons">' + "".join(out) + "</div>"


def hub():
    canon = f"{SITE}/for/"
    title = "Mochi Factory for you: apps, books and tools by who you are"
    desc = ("Pick the description that sounds like you. Apps, books and tools from Mochi Factory "
            "for college students, couples and travellers.")
    cards = []
    for p in PERSONAS:
        cards.append(f'''
    <li>
      <a class="card" style="--accent: {p["accent"]}" href="/for/{p["slug"]}/" data-persona="{p["slug"]}" data-placement="hub">
        {pic(PHOTOS[p["slug"]]["key"], "card", (720, 480), "(min-width: 760px) 340px, 92vw", PHOTOS[p["slug"]]["alt"])}
        <div class="card-head">
          <h3>For {p["name"].lower()}</h3>
          <span class="domain">/for/{p["slug"]}/</span>
        </div>
        {icons(p)}
        <p class="tagline">{esc(p["hub"])}</p>
      </a>
    </li>''')
    soon = []
    for name, line in SOON:
        soon.append(f'''
    <li>
      <div class="card soon" style="--accent: #8a8a99">
        <div class="card-head">
          <h3>{esc(name)}</h3>
        </div>
        <p class="tagline">{esc(line)}</p>
      </div>
    </li>''')
    hubcredits = " ".join(PHOTOS[p["slug"]]["credit"].replace("Photo: ", "For " + p["name"].lower() + ": ") for p in PERSONAS)
    return (head(title, desc, canon) + f'''
  <header>
    <h1 class="page-title">Find what fits you</h1>
    <p class="page-lede">Pick the description that sounds like you. Each page gathers the Mochi Factory apps, books and tools that suit that part of life, and nothing else.</p>
  </header>

  <ul class="properties">
{"".join(cards)}
  </ul>

  <p class="section-label">On the way</p>
  <ul class="properties for-soon">
{"".join(soon)}
  </ul>

  <p class="for-credits-hub">Photos: {hubcredits}</p>

  <p class="for-contact">Missing yours? Tell us at <a href="mailto:hello@mochi-factory.com">hello@mochi-factory.com</a>.</p>
''' + tail())


def button(label, href, persona, target):
    return (f'<a class="btn" href="{href}" data-persona="{persona}" data-target="{target}" '
            f'data-placement="page">{esc(label)}</a>')


def persona_page(p):
    canon = f"{SITE}/for/{p['slug']}/"
    secs = []
    for sec in p["sections"]:
        h, body, btns = sec
        if body == "BOOKS":
            items = []
            for t, href, key, line in p["books"]:
                src = PRODUCTS[key][2]
                items.append(f'''
      <li>
        <a href="{href}" data-persona="{p["slug"]}" data-target="{key}" data-placement="page"><img src="{src}" alt="{esc(t)} cover" loading="lazy"></a>
        <div>
          <h3><a href="{href}" data-persona="{p["slug"]}" data-target="{key}" data-placement="page">{esc(t)}</a></h3>
          <p>{esc(line)}</p>
        </div>
      </li>''')
            secs.append(f'''  <section class="for-sec">
    <h2>{esc(h)}</h2>
    <ul class="for-books">{"".join(items)}
    </ul>
    <p>{p["books_after"]}</p>
  </section>''')
            continue
        paras = "\n    ".join(f"<p>{b}</p>" for b in body)
        bt = ""
        if btns:
            bt = '\n    <div class="for-btns">' + "".join(button(l, href, p["slug"], t) for l, href, t in btns) + "</div>"
        secs.append(f'''  <section class="for-sec">
    <h2>{h}</h2>
    {paras}{bt}
  </section>''')
    more = (" " + p["more"]) if p["more"] else ""
    secs.append(f'''  <section class="for-sec">
    <h2>How we handle your data</h2>
    <p>{p["data"]}</p>
  </section>''')
    if p["more"]:
        secs.append(f'''  <section class="for-sec">
    <h2>More for students</h2>
    <p>{p["more"]}</p>
  </section>''')
    return (head(p["title"], p["desc"], canon) + f'''
  <figure class="for-hero">
    {pic(PHOTOS[p["slug"]]["key"], "hero", (1440, 960, 640), "(min-width: 1180px) 1072px, 92vw", PHOTOS[p["slug"]]["alt"], eager=True)}
    <figcaption class="for-credit">{PHOTOS[p["slug"]]["credit"]}</figcaption>
  </figure>

  <header>
    <p class="eyebrow"><a href="/for/">For you</a></p>
    <h1 class="page-title">{esc(p["h1"])}</h1>
    <p class="page-lede">{p["intro"]}</p>
  </header>

''' + "\n\n".join(secs) + "\n" + tail())


def main():
    d = ROOT / "for"
    d.mkdir(exist_ok=True)
    (d / "index.html").write_text(hub())
    for p in PERSONAS:
        (d / p["slug"]).mkdir(exist_ok=True)
        (d / p["slug"] / "index.html").write_text(persona_page(p))
    # sitemap: same entries build-blog.py would write (sorted, one <url> per indexable index.html)
    sm = ROOT / "sitemap.xml"
    s = sm.read_text()
    urls = [f"{SITE}/for/"] + [f"{SITE}/for/{p['slug']}/" for p in PERSONAS]
    for u in urls:
        line = f"\n  <url><loc>{u}</loc></url>"
        if line not in s:
            s = s.replace("\n</urlset>", line + "\n</urlset>")
    sm.write_text(s)


main()
