#!/usr/bin/env python3
"""Generate /youtube/<slug>/index.html for every channel (board #35).

Run from the repo root: python3 _tools/build-youtube-pages.py [--refresh]
--refresh re-reads the public RSS feed (youtube.com/feeds/videos.xml?channel_id=...)
and rewrites _tools/youtube-channels.json (3 latest videos per channel); without
it the saved snapshot is used. Idempotent. Also repoints the channel cards on
/youtube/ and the category pages to the new pages and adds them to sitemap.xml.
"""
import html, json, pathlib, re, sys, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
E = html.escape
CH = [  # slug, handle(url), name, category, tagline, blurb, accent, tags
 ("otto-lotti", "ottolotti", "Otto &amp; Lotti", "fun", "Two otters, short and sweet.", "Otto &amp; Lotti are two little otters, and this channel follows their playful days in short episodes and illustrated stories.", None),
 ("honeystorm-quiz", "HoneyStormQuiz/shorts", "HoneyStorm Quiz", "fun", "Quick quizzes, one Short at a time.", "Bite-sized trivia made to be answered before the clip ends. Play along.", None),
 ("honeystorm-history", "HoneyStormHistory", "HoneyStorm History", "learn", "True stories of everyday inventions.", "True stories of everyday inventions and the builders behind them. Short, plain histories of the things we use without a second thought.", None),
 ("dish-dig", "dish-dig", "Dish Dig", "learn", "Every meal has a backstory.", "The history and cultural roots behind some of the world&rsquo;s best-known dishes, from Edo-period Tokyo to the early American hearth. Pull up a chair and find out where dinner came from.", None),
 ("the-trip-now", "thetripnow", "The Trip Now", "learn", "Destination guides in motion.", "The places we write about, shown rather than described. Coming soon.", None),
 ("our-stories-in-melody", "OurStoriesInMelody", "Our Stories In Melody", "music", "Stories told as songs.", "Original songs, each built around a small story about love, family, memory or hope. The channel sings mostly in Chinese.", None),
 ("lantern-light-music", "LanternLightMusic", "Lantern Light Music", "music", "Quiet music for long evenings.", "Calm music to read, work or wind down to.", None),
]
KEY = {"honeystorm-quiz": "HoneyStormQuiz", "honeystorm-history": "HoneyStormHistory", "dish-dig": "dish-dig", "the-trip-now": "thetripnow",
       "otto-lotti": "ottolotti", "our-stories-in-melody": "OurStoriesInMelody", "lantern-light-music": "LanternLightMusic"}
CATN = {"fun": "Fun", "learn": "Learn", "music": "Music"}
DATA = ROOT / "_tools/youtube-channels.json"

if "--refresh" in sys.argv:
    d = json.loads(DATA.read_text())
    for k, v in d.items():
        x = urllib.request.urlopen(urllib.request.Request(f"https://www.youtube.com/feeds/videos.xml?channel_id={v['cid']}", headers={"User-Agent": "Mozilla/5.0"})).read().decode()
        v["vids"] = [[a, html.unescape(b), c] for a, b, c in re.findall(r"<yt:videoId>([^<]+)</yt:videoId>.*?<title>([^<]*)</title>.*?<published>([^<]+)</published>", x, re.S)][:3]
    DATA.write_text(json.dumps(d, indent=1, ensure_ascii=False))
data = json.loads(DATA.read_text())

tpl = (ROOT / "books/love-coupons-for-two/index.html").read_text()
top = tpl[tpl.index('<link rel="stylesheet" href="/assets/sub.css">'):tpl.index('<div class="page">')]
foot = tpl[tpl.index("  <footer>"):]
CSS = """<style>
  .yt-hero p { line-height: 1.55; }
  .subscribe { display: inline-flex; align-items: center; gap: 0.6rem; padding: 0.6rem 1.2rem 0.6rem 0.9rem; border-radius: 0.5rem; background: #fff; color: #111; border: 1px solid #d0d0d0; font-weight: 600; text-decoration: none; }
  .subscribe img { width: 2rem; height: 2rem; display: block; }
  .subscribe:hover { border-color: #FF0000; }
  .vids { list-style: none; padding: 0; margin: 0 0 2rem; display: grid; grid-template-columns: repeat(auto-fill, minmax(13rem, 1fr)); gap: 1rem; }
  .vids a { display: block; text-decoration: none; color: inherit; }
  .vids img { width: 100%; height: auto; aspect-ratio: 16 / 9; object-fit: cover; border-radius: 0.3rem; border: 1px solid var(--line); }
  .vids .t { display: block; margin-top: 0.35rem; line-height: 1.35; }
  .vids .d { display: block; font-size: 0.85em; opacity: 0.7; }
  .related { list-style: none; padding: 0; margin: 0 0 2rem; display: grid; gap: 0.5rem; }
</style>
"""

def plain(s): return html.unescape(re.sub(r"<[^>]+>", "", s))

def page(c):
    slug, h, name, cat, tag, blurb, _ = c
    soon = slug == "the-trip-now"
    v = data[KEY[slug]]["vids"]; url = f"https://mochi-factory.com/youtube/{slug}/"
    desc = E(f"{plain(name)}: {plain(tag)} {plain(blurb)}", quote=True)
    ch = f"https://www.youtube.com/@{h}"
    vids = "\n".join(
        f'    <li><a href="https://www.youtube.com/watch?v={i}" target="_blank" rel="noopener noreferrer"><img src="https://i.ytimg.com/vi/{i}/mqdefault.jpg" width="320" height="180" alt="" loading="lazy"><span class="t">{E(t)}</span><span class="d">{d[:10]}</span></a></li>'
        for i, t, d in v)
    sib = [x for x in CH if x[3] == cat and x[0] != slug]
    rel = "\n".join(f'    <li><a href="/youtube/{x[0]}/">{x[2]}</a> &mdash; {x[4]}</li>' for x in sib)
    hero_extra = '' if soon else f'    <p><a class="subscribe" href="{ch}" target="_blank" rel="noopener noreferrer" aria-label="Watch {plain(name)} on YouTube"><img src="/assets/youtube.svg" width="32" height="32" alt=""><span>Watch on YouTube</span></a></p>\n'
    vids_block = '' if soon else f'\n  <p class="section-label">Recent videos</p>\n  <ul class="vids">\n{vids}\n  </ul>\n'
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{plain(name)} &middot; YouTube &middot; Mochi Factory</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{E(plain(name), quote=True)} on YouTube">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
{"" if soon else "<meta property=\"og:image\" content=\"https://i.ytimg.com/vi/" + v[0][0] + "/hqdefault.jpg\">"}
<link rel="stylesheet" href="/assets/site.css">
{CSS}{top}<div class="page">

  <header>
    <p class="eyebrow"><a href="/youtube/">YouTube Channels</a> &middot; <a href="/youtube/category/{cat}/">{CATN[cat]}</a></p>
    <h1 class="page-title">{name}</h1>
    <p class="page-lede">{tag}</p>
  </header>

  <div class="yt-hero">
    <p>{blurb}</p>
{hero_extra}  </div>
{vids_block}
  <p class="section-label">Related</p>
  <ul class="related">
{rel + chr(10) if rel else ''}    <li><a href="/youtube/category/{cat}/">All {CATN[cat]} channels</a> &middot; <a href="/youtube/">All channels</a> &middot; <a href="/books/">Books</a></li>
  </ul>

{foot}"""

for c in CH:
    d = ROOT / "youtube" / c[0]; d.mkdir(exist_ok=True); (d / "index.html").write_text(page(c))

pages = [ROOT / "youtube/index.html"] + [ROOT / f"youtube/category/{k}/index.html" for k in CATN]
for p in pages:
    s = p.read_text()
    for c in CH:
        pat = re.compile(r'<a class="card"([^>]*?) href="https://www\.youtube\.com/@%s" target="_blank" rel="noopener noreferrer">(.*?)</a>' % re.escape(c[1]), re.S)
        def sub(m):
            inner = re.sub(r'(<span class="domain">@[^<]*?) &#8599;</span>', r'\1</span>', m.group(2))
            return f'<a class="card"{m.group(1)} href="/youtube/{c[0]}/">{inner}</a>'
        s = pat.sub(sub, s)
    p.write_text(s)

sm = ROOT / "sitemap.xml"; s = sm.read_text()
anchor = "  <url><loc>https://mochi-factory.com/youtube/category/fun/</loc></url>\n"
for c in CH:
    line = f"  <url><loc>https://mochi-factory.com/youtube/{c[0]}/</loc></url>\n"
    if line not in s:
        s = s.replace(anchor, anchor + line) if False else s.rstrip("\n").rsplit("\n", 1)[0] + "\n" + line + s.rstrip("\n").rsplit("\n", 1)[1] + "\n"
sm.write_text(s)
