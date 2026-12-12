#!/usr/bin/env python3
"""Generate /books/<slug>/index.html for books that have no hand-made page (board #35).

Run from the repo root: python3 _tools/build-book-pages.py
Idempotent. For each book below it writes the page, repoints the category card
(and its cover) from Amazon to the page, and adds the page to sitemap.xml.
Covers must already be at books/<slug>/cover.jpg (our own KDP covers).
Hand-made pages (love-coupons-for-two, word-wiz-...) are not touched.
"""
import html, json, re, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
E = html.escape

# slug, title, subtitle, category, asin, description paragraphs, facts line
BOOKS = [
 dict(slug="plan-it-keep-it-52-dates-for-two", title="Plan It, Keep It: 52 Dates for Two",
  sub="A date-night idea book and keepsake journal", cat="relationship", asin="B0HSSTV7NN",
  paras=["Stuck on &ldquo;what should we do tonight?&rdquo; Here are 52 answers, and most of them cost little or nothing. Pick one, plan it on the left page, then keep the memory on the right: the best moment, a line from each of you, a photo or a ticket stub.",
         "Go one a week for a year, or at your own pace, in any order. By the end, the book is a record of your year together."],
  bullets=["52 date ideas, at home and around town, through every season","A plan-it page and a keep-it page for each date","Pages for your own ideas and favorites"],
  facts="Paperback, 6&times;9 in, 112 pages, $11.99.", meta="52 low-cost date ideas for couples: plan each one on the left page, keep the memory on the right. 6x9 paperback, 112 pages."),
 dict(slug="our-year-in-two-voices", title="Our Year in Two Voices",
  sub="A fill-in journal for couples: 52 weekly questions to answer side by side", cat="relationship", asin="B0HST2KV5M",
  paras=["One question a week. Two answers. A year of getting to know each other again. A question every day is hard to keep up; this one asks for one a week, so it fits real life.",
         "You each write on your own page of the spread, then trade. The questions start light (&ldquo;What did you notice first about me?&rdquo;) and grow deeper through the year. They are written to start conversations, not to quiz you."],
  bullets=["52 weekly questions, undated, so a missed week is never a missed page","Side-by-side pages for both of you","How we met, our firsts and our song","Date nights, a bucket list, letters to open later and an anniversary page"],
  facts="For dating, engaged or married couples. Paperback, 6&times;9 in, 120 pages, $11.99.", meta="A fill-in couples journal: one question a week, two answers side by side. 6x9 paperback, 120 pages."),
 dict(slug="cute-minimalist-wedding-notebook", title="Cute Minimalist Wedding Notebook",
  sub="A 120-page notebook for newlyweds", cat="relationship", asin="B0C2SCMTZT",
  paras=["A present for newlyweds who want to keep their happy moments in one place. Adorable wedding illustrations on the cover make it a keepsake the couple can hold on to.",
         "Inside are 120 lined pages for writing, drawing and recording memories: the honeymoon, the milestones, or simply notes and thoughts from the first year."],
  bullets=[], facts="Paperback notebook, 120 pages.", meta="A 120-page wedding notebook with cute minimalist cover illustrations, a keepsake for newlyweds."),
 dict(slug="moms-best-word-search", title="Mom&rsquo;s Best Word Search",
  sub="Over 150 word search puzzles made for moms", cat="fun", asin="B0C2SMM6ML",
  paras=["A gift for Mother&rsquo;s Day, a birthday or any day: over 150 word search boards and 1,800 words, designed with mothers in mind.",
         "A wide range of themes and difficulty levels, clear and easy-to-read formatting, and a variety of grid shapes and sizes keep every puzzle fresh, whether she is a seasoned puzzler or just starting out."],
  bullets=["Over 150 puzzles","1,800 words to find","Themes and difficulty levels for every mood"],
  facts="Paperback, 188 pages.", meta="Over 150 word search puzzles and 1,800 words, made for moms. A Mother's Day or birthday gift."),
 dict(slug="mum-life-is-the-best-life", title="Mum Life Is the Best Life",
  sub="A coloring book for mums", cat="fun", asin="B0C2SVRQNY",
  paras=["Take a break from the stresses of motherhood and settle into the calm of coloring. A collection of intricate designs and patterns made for a relaxed, meditative break.",
         "From mandalas to florals and animals, each page is designed to give you a little peace and quiet and a chance to be creative."],
  bullets=["Mandalas, florals and animal designs","One design per page"],
  facts="Paperback coloring book, 52 pages.", meta="A coloring book for mums: mandalas, florals and animals for a calm break."),
 dict(slug="sweet-candy-journal", title="Sweet Candy Journal",
  sub="A candy-themed 120-page journal", cat="notebooks", asin="B0C2TBB7GZ",
  paras=["A sweet and colorful notebook to add a touch of fun to any writer&rsquo;s day. The cover is covered in candy: lollipops, candy canes, gumdrops and jelly beans.",
         "Inside are 120 lined pages for notes, lists, doodles or a daily diary, in a size small enough to carry in a bag."],
  bullets=[], facts="Paperback notebook, 120 pages.", meta="A candy-themed 120-page lined journal with a colorful cover."),
 dict(slug="mothers-notebook", title="Mother&rsquo;s Notebook",
  sub="A 120-page notebook with quotes for mothers", cat="notebooks", asin="B0C2SCMV44",
  paras=["A notebook of quotes dedicated to mothers and the joy of motherhood: a gift for Mother&rsquo;s Day, a birthday, or simply a token of appreciation.",
         "Loving messages remind every mother how cherished she is, with 120 pages to write in."],
  bullets=[], facts="Paperback notebook, 120 pages.", meta="A 120-page notebook with loving quotes for mothers, a gift for Mother's Day or a birthday."),
 dict(slug="cute-summer-notebook", title="Cute Summer Notebook",
  sub="A 120-page notebook with summer illustrations", cat="notebooks", asin="B0C2ST6149",
  paras=["A companion for summer adventures, with colorful illustrations of beach umbrellas, palm trees, sunglasses and other summer essentials.",
         "The 120 lined pages leave room to write, sketch, doodle or plan your next vacation."],
  bullets=[], facts="Paperback notebook, 120 pages.", meta="A 120-page lined notebook with cute summer illustrations."),
 dict(slug="simple-camping-notebook", title="Simple Camping Notebook",
  sub="A 120-page notebook for logging camping trips", cat="notebooks", asin="B0C2SG6BHY",
  paras=["A companion for anyone who loves the outdoors and wants to log their camping trips. Charming camping illustrations on the cover make it a cute keepsake to take along.",
         "Inside are 120 lined pages of acid-free paper for notes, observations and adventures."],
  bullets=[], facts="Paperback notebook, 120 pages.", meta="A 120-page camping notebook with simple illustrations, for logging trips and notes."),
 dict(slug="cute-minimalist-nurse-notebook", title="Cute Minimalist Nurse Notebook",
  sub="A 6&times;9 notebook for nurses and medical workers", cat="notebooks", asin="B0C2SQ234Z",
  paras=["A notebook designed for nurses, with charming minimalist graphics of medical-related objects on each page, a small reminder of your work.",
         "The 6&times;9 size is easy to carry for patient notes or the day&rsquo;s to-do list."],
  bullets=[], facts="Paperback notebook, 6&times;9 in, 120 pages.", meta="A 120-page 6x9 notebook for nurses and medical workers with cute minimalist graphics."),
]
CATS = {"relationship": "Relationship", "fun": "Fun", "notebooks": "Notebooks"}
# existing hand-made pages that also belong to a category (for related links)
EXISTING = {"relationship": [("love-coupons-for-two", "Love Coupons for Two")],
            "fun": [("word-wiz-jumbo-large-print-word-search", "Word Wiz Jumbo Large-Print Word Search")],
            "notebooks": []}

# core1-pm1 copy (corrected) with cmo1 edits, board #35; replaces the first-draft text above
COPY = {'cute-minimalist-wedding-notebook': ('A lined notebook for a couple&rsquo;s first memories.', 'A 120-page lined notebook with wedding illustrations on the cover. It suits newlyweds who want a place for notes and memories of the big day and after. Paperback, 6&times;9 inches.'), 'moms-best-word-search': ('Word search puzzles made for moms.', 'More than 150 word search puzzles in themes and difficulty levels. A gift for Mother&rsquo;s Day, a birthday, or any quiet hour. Large paperback, 8.5&times;11 inches, 188 pages.'), 'mum-life-is-the-best-life': ('A coloring book for a quiet break.', 'A 52-page coloring book of mandalas, flowers and animals, made for mothers who want a quiet break. Large paperback, 8.5&times;11 inches.'), 'sweet-candy-journal': ('A lined journal with a candy cover.', 'A 120-page lined journal with a bright candy cover: lollipops, candy canes, gumdrops and jelly beans. Use it for notes, lists, doodles or a daily diary. Pocket-friendly 6&times;9 paperback.'), 'mothers-notebook': ('A notebook with loving words for moms.', 'A 120-page notebook with a collection of quotes about mothers and motherhood. A gift for Mother&rsquo;s Day, a birthday, or just to say thank you. Paperback, 6&times;9 inches.'), 'cute-summer-notebook': ('A summer notebook for plans and memories.', 'A 120-page lined notebook with a summer cover: beach umbrellas, palm trees and sunglasses. Write, sketch or plan the next trip. Paperback, 6&times;9 inches.'), 'simple-camping-notebook': ('A notebook to log your camping trips.', 'A 120-page lined notebook with camping illustrations on the cover. Keep your trip notes and campsite memories in one small book. Paperback, 6&times;9 inches.'), 'cute-minimalist-nurse-notebook': ('A simple notebook for nurses and medical workers.', 'A 120-page notebook with minimalist medical illustrations. Paperback, 6&times;9 inches.')}
for _b in BOOKS:
    if _b["slug"] in COPY:
        _b["sub"], _t = COPY[_b["slug"]]
        _b["paras"] = [_t]; _b["bullets"] = []; _b["facts"] = ""
        _b["meta"] = html.unescape(re.sub(r"<[^>]+>", "", _b["sub"] + " " + _t))

tpl = (ROOT / "books/love-coupons-for-two/index.html").read_text()
head = tpl[:tpl.index("<title>")]
css = re.search(r"<style>.*?</style>", tpl, re.S).group(0)
css = css.replace("  .book-shots { display: grid; grid-template-columns: repeat(2, minmax(0, 18rem)); gap: 1rem; margin: 0 0 2rem; }\n", "") \
         .replace("  .book-shots img { width: 100%; height: auto; border: 1px solid var(--line); border-radius: 0.25rem; }\n", "") \
         .replace("  @media (max-width: 34rem) { .book-shots { grid-template-columns: 1fr 1fr; gap: 0.6rem; } .book-hero img { width: 9rem; } }", "  @media (max-width: 34rem) { .book-hero img { width: 9rem; } }")
top = tpl[tpl.index('<link rel="stylesheet" href="/assets/sub.css">'):tpl.index('<div class="page">')]
foot = tpl[tpl.index("  <footer>"):]


def plain(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s))


def page(b):
    t = plain(b["title"]); url = f"https://mochi-factory.com/books/{b['slug']}/"
    m = E(b["meta"], quote=True)
    sibs = [(x["slug"], plain(x["title"])) for x in BOOKS if x["cat"] == b["cat"] and x["slug"] != b["slug"]]
    sibs += EXISTING[b["cat"]]
    rel = "\n".join(f'    <li><a href="/books/{s}/">{E(n)}</a></li>' for s, n in sibs[:3])
    bl = ""
    if b["bullets"]:
        bl = "      <p class=\"section-label\">Inside</p>\n      <ul>\n" + "\n".join(f"        <li>{x}</li>" for x in b["bullets"]) + "\n      </ul>\n"
    facts = f"      <p>{b['facts']}</p>\n" if b["facts"] else ""
    ld = json.dumps({"@context": "https://schema.org", "@type": "Book", "name": t, "url": url, "image": url + "cover.jpg",
                     "description": b["meta"], "author": {"@type": "Organization", "name": "Honey Storm"},
                     "offers": {"@type": "Offer", "url": f"https://www.amazon.com/dp/{b['asin']}"}}, ensure_ascii=False)
    paras = "\n".join(f"      <p>{p}</p>" for p in b["paras"])
    return f"""{head}<title>{E(t)} &middot; Mochi Factory</title>
<meta name="description" content="{m}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{E(t, quote=True)}">
<meta property="og:description" content="{m}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{url}cover.jpg">
<link rel="stylesheet" href="/assets/site.css">
<script type="application/ld+json">{ld}</script>
{css}
{top}<div class="page">

  <header>
    <p class="eyebrow"><a href="/books/">Books</a> &middot; <a href="/books/category/{b['cat']}/">{CATS[b['cat']]}</a></p>
    <h1 class="page-title">{b['title']}</h1>
    <p class="page-lede">{b['sub']}</p>
  </header>

  <div class="book-hero">
    <img src="cover.jpg" width="333" height="500" alt="Cover of {E(t, quote=True)}">
    <div class="txt">
{paras}
{bl}{facts}
      <p><a class="buy" href="https://www.amazon.com/dp/{b['asin']}" target="_blank" rel="noopener">Buy on Amazon</a></p>
    </div>
  </div>

  <p class="section-label">Related</p>
  <ul class="related">
{rel}
    <li><a href="/books/category/{b['cat']}/">All {CATS[b['cat']]} books</a> &middot; <a href="/books/">All books</a></li>
  </ul>

{foot}"""


def fix_card(cat_html, b):
    # repoint the Amazon card to our page + local cover
    pat = re.compile(r'(<a class="card book"[^>]*?)href="https://www\.amazon\.com/dp/%s"[^>]*>(\s*<img class="cover" )src="[^"]*"' % b["asin"])
    new, n = pat.subn(lambda m: f'{m.group(1)}href="/books/{b["slug"]}/">{m.group(2)}src="/books/{b["slug"]}/cover.jpg"', cat_html)
    if n:
        # the "See on Amazon" blurb inside that card
        i = new.index(f'href="/books/{b["slug"]}/"'); j = new.index("</a>", i)
        seg = new[i:j].replace("See on Amazon &#8594;", "See the book &#8594;")
        new = new[:i] + seg + new[j:]
    return new


def main():
    for b in BOOKS:
        d = ROOT / "books" / b["slug"]; d.mkdir(exist_ok=True)
        if not (d / "cover.jpg").exists():
            src = ROOT / "books/covers" / {"B0HSSTV7NN": "couples-dates.jpg", "B0HST2KV5M": "couples-journal.jpg"}.get(b["asin"], "")
            if src.is_file():
                (d / "cover.jpg").write_bytes(src.read_bytes())
            else:
                raise SystemExit(f"missing cover for {b['slug']}")
        (d / "index.html").write_text(page(b))
    for cat in CATS:
        p = ROOT / f"books/category/{cat}/index.html"; s = p.read_text()
        for b in BOOKS:
            if b["cat"] == cat:
                s = fix_card(s, b)
        p.write_text(s)
    sm = ROOT / "sitemap.xml"; s = sm.read_text()
    anchor = "  <url><loc>https://mochi-factory.com/books/love-coupons-for-two/</loc></url>\n"
    for b in BOOKS:
        line = f"  <url><loc>https://mochi-factory.com/books/{b['slug']}/</loc></url>\n"
        if line not in s:
            s = s.replace(anchor, line + anchor)
    sm.write_text(s)


main()
