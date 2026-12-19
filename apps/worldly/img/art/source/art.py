"""Worldly page art, Mosaic look. All drawn here (flags are simplified redraws of
public national flag designs, no third-party files). Fonts: system sans/mono stack only.
Run: python3 art.py <outdir>"""
import sys, os
out = sys.argv[1] if len(sys.argv) > 1 else '.'
CORAL, VIOLET, BLUE, GREEN, AMBER, INDIGO = '#FF6B4A', '#A78BFA', '#3B82F6', '#34D399', '#FBBF24', '#4B3FE0'
INK = '#16123A'
SANS = "ui-sans-serif,-apple-system,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,monospace"

def flag(name):  # 90 x 60 box
    if name == 'canada':
        return ('<rect width="90" height="60" fill="#fff"/><rect width="22.5" height="60" fill="#D52B1E"/>'
                '<rect x="67.5" width="22.5" height="60" fill="#D52B1E"/>'
                '<path d="M45 10 L49 20 L56 17 L53 31 L58 28 L59 33 L47 39 L47.6 47 L45 46 L42.4 47 L43 39 L31 33 L32 28 L37 31 L34 17 L41 20 Z" fill="#D52B1E"/>')
    if name == 'denmark':
        return ('<rect width="90" height="60" fill="#C8102E"/><rect x="26" width="9" height="60" fill="#fff"/>'
                '<rect y="25.5" width="90" height="9" fill="#fff"/>')
    if name == 'argentina':
        return ('<rect width="90" height="60" fill="#74ACDF"/><rect y="20" width="90" height="20" fill="#fff"/>'
                '<circle cx="45" cy="30" r="5.5" fill="#F6B40E"/>')
    if name == 'japan':
        return '<rect width="90" height="60" fill="#fff"/><circle cx="45" cy="30" r="17" fill="#BC002D"/>'
    if name == 'france':
        return ('<rect width="30" height="60" fill="#0055A4"/><rect x="30" width="30" height="60" fill="#fff"/>'
                '<rect x="60" width="30" height="60" fill="#EF4135"/>')
    if name == 'italy':
        return ('<rect width="30" height="60" fill="#009246"/><rect x="30" width="30" height="60" fill="#fff"/>'
                '<rect x="60" width="30" height="60" fill="#CE2B37"/>')

def tile(x, y, w, h, color, name, cap, num, fl, dark_text=True):
    s = h / 60 * 0.0 + min(w * 0.62, h * 0.55) / 90   # flag scale
    fw, fh = 90 * s, 60 * s
    return (f'<g transform="translate({x} {y})"><rect width="{w}" height="{h}" rx="22" fill="{color}"/>'
            f'<text x="20" y="38" font-family="{SANS}" font-weight="800" font-size="24" fill="{INK}">{name}</text>'
            f'<text x="20" y="58" font-family="{MONO}" font-size="13" fill="{INK}" opacity=".75">{cap}</text>'
            f'<text x="20" y="{h-18}" font-family="{MONO}" font-weight="700" font-size="14" fill="{INK}">{num}</text>'
            f'<g transform="translate({w-fw-12} {h-fh-12}) scale({s}) rotate(-6 45 30)" '
            f'><g style="filter:drop-shadow(0 3px 0 rgba(0,0,0,.18))">{flag(fl)}</g></g></g>')

def svg(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" '
            f'aria-label="{title}"><title>{title}</title>{body}</svg>')

# --- hero collage 720 x 640, transparent ground ---
b = ''
b += tile(0, 40, 340, 250, CORAL, 'Canada', 'Ottawa', '41.5M', 'canada')
b += tile(360, 0, 360, 200, VIOLET, 'Denmark', 'Copenhagen', '6.0M', 'denmark')
b += tile(360, 220, 360, 250, BLUE, 'Japan', 'Tokyo', '', 'japan')
b += tile(0, 310, 340, 200, CORAL, 'Argentina', 'Buenos Aires', '46.3M', 'argentina')
b += f'<g transform="translate(0 530)"><rect width="340" height="110" rx="22" fill="{GREEN}"/><text x="24" y="72" font-family="{MONO}" font-weight="800" font-size="58" fill="{INK}">197</text><text x="170" y="48" font-family="{SANS}" font-weight="800" font-size="22" fill="{INK}">countries</text><text x="170" y="74" font-family="{MONO}" font-size="14" fill="{INK}" opacity=".75">no signal needed</text></g>'
b = b.replace('<text x="20" y="92" font-family="%s" font-weight="700" font-size="14" fill="%s"></text>' % (MONO, INK), '')
b += tile(360, 490, 360, 150, VIOLET, 'France', 'Paris', '', 'france')
open(os.path.join(out, 'hero-collage.svg'), 'w').write(svg(720, 640, b, 'Mosaic country tiles for Canada, Denmark, Japan, Argentina and France'))

# --- 4 benefit tiles 480 x 300 ---
def card(color, inner, title):
    return svg(480, 300, f'<rect width="480" height="300" rx="28" fill="{color}"/>' + inner, title)

# offline: airplane-mode style, big plane + crossed signal bars
off = (f'<g fill="{INK}" opacity=".9"><rect x="40" y="200" width="22" height="30" rx="5"/><rect x="72" y="170" width="22" height="60" rx="5"/>'
       f'<rect x="104" y="140" width="22" height="90" rx="5"/><rect x="136" y="110" width="22" height="120" rx="5"/></g>'
       f'<path d="M26 250 L176 90" stroke="#fff" stroke-width="12" stroke-linecap="round"/>'
       f'<path d="M26 250 L176 90" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
       f'<g transform="translate(300 150) rotate(-35)" fill="#fff" stroke="{INK}" stroke-width="5" stroke-linejoin="round">'
       f'<path d="M0 -70 C10 -70 14 -60 14 -50 L14 -22 L78 18 L78 36 L14 18 L14 50 L34 66 L34 80 L0 70 L-34 80 L-34 66 L-14 50 L-14 18 L-78 36 L-78 18 L-14 -22 L-14 -50 C-14 -60 -10 -70 0 -70 Z"/></g>')
open(os.path.join(out, 'tile-offline.svg'), 'w').write(card(CORAL, off, 'A plane and a crossed-out signal: works without signal'))

# search: search field with typed turkiye -> Turkiye
sr = (f'<rect x="36" y="40" width="408" height="64" rx="32" fill="#fff"/>'
      f'<circle cx="76" cy="72" r="13" fill="none" stroke="{INK}" stroke-width="5"/><path d="M86 82 L98 94" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
      f'<text x="118" y="82" font-family="{MONO}" font-size="26" fill="{INK}">turkiye</text>'
      f'<rect x="36" y="124" width="408" height="64" rx="18" fill="#fff" opacity=".92"/>'
      f'<text x="60" y="166" font-family="{SANS}" font-weight="800" font-size="26" fill="{INK}">Türkiye</text>'
      f'<text x="424" y="166" text-anchor="end" font-family="{MONO}" font-size="18" fill="{INK}" opacity=".7">Ankara</text>'
      f'<rect x="36" y="204" width="408" height="64" rx="18" fill="#fff" opacity=".6"/>'
      f'<text x="60" y="246" font-family="{SANS}" font-weight="800" font-size="26" fill="{INK}">Kenya</text>'
      f'<text x="424" y="246" text-anchor="end" font-family="{MONO}" font-size="18" fill="{INK}" opacity=".7">Nairobi</text>')
open(os.path.join(out, 'tile-search.svg'), 'w').write(card(BLUE, sr, 'Search that finds a country by name or capital'))

# five sections: 01..05 mono tabs
fv = ''
labels = ['01 Overview', '02 Government', '03 Holidays', '04 History', '05 Facts']
for i, l in enumerate(labels):
    y = 34 + i * 49
    on = i == 0
    fv += (f'<rect x="36" y="{y}" width="{300 if on else 250 + i*8}" height="40" rx="20" fill="{INK if on else "#fff"}" opacity="{1 if on else .85}"/>'
           f'<text x="58" y="{y+27}" font-family="{MONO}" font-size="19" font-weight="700" fill="{"#fff" if on else INK}">{l}</text>')
open(os.path.join(out, 'tile-five.svg'), 'w').write(card(AMBER, fv, 'Five sections for each country: overview, government, holidays, history, facts'))

# compare + bookmark: two flags side by side with swap arrows
cm = (f'<g transform="translate(40 60) scale(1.9)"><rect width="90" height="60" rx="4" fill="#fff"/>{flag("canada")}</g>'
      f'<g transform="translate(270 60) scale(1.9)">{flag("denmark")}</g>'
      f'<circle cx="240" cy="116" r="24" fill="{INK}"/><path d="M228 110 H252 M246 104 L252 110 L246 116 M252 124 H228 M234 118 L228 124 L234 130" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
      f'<text x="40" y="236" font-family="{MONO}" font-size="20" font-weight="700" fill="{INK}">41.5M</text>'
      f'<text x="440" y="236" text-anchor="end" font-family="{MONO}" font-size="20" font-weight="700" fill="{INK}">6.0M</text>'
      f'<rect x="40" y="252" width="400" height="10" rx="5" fill="#fff" opacity=".6"/><rect x="40" y="252" width="350" height="10" rx="5" fill="{INK}"/>')
open(os.path.join(out, 'tile-compare.svg'), 'w').write(card(VIOLET, cm, 'Two countries side by side to compare'))

# bookmarks: a saved-countries list with a bookmark ribbon
bk = (f'<rect x="36" y="40" width="408" height="64" rx="18" fill="#fff"/>'
      f'<g transform="translate(52 48) scale(.5)">{flag("canada")}</g>'
      f'<text x="130" y="82" font-family="{SANS}" font-weight="800" font-size="26" fill="{INK}">Canada</text>'
      f'<path d="M398 40 H430 V84 L414 72 L398 84 Z" fill="{INK}"/>'
      f'<rect x="36" y="124" width="408" height="64" rx="18" fill="#fff"/>'
      f'<g transform="translate(52 132) scale(.5)">{flag("denmark")}</g>'
      f'<text x="130" y="166" font-family="{SANS}" font-weight="800" font-size="26" fill="{INK}">Denmark</text>'
      f'<path d="M398 124 H430 V168 L414 156 L398 168 Z" fill="{INK}"/>'
      f'<rect x="36" y="204" width="408" height="64" rx="18" fill="#fff" opacity=".6"/>'
      f'<text x="130" y="246" font-family="{SANS}" font-weight="800" font-size="26" fill="{INK}" opacity=".6">Kenya</text>'
      f'<path d="M398 204 H430 V248 L414 236 L398 248 Z" fill="none" stroke="{INK}" stroke-width="4" opacity=".6"/>')
open(os.path.join(out, 'tile-bookmarks.svg'), 'w').write(card(VIOLET, bk, 'A list of bookmarked countries'))
