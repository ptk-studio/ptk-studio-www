"""Gym hero for variant C: one real capture in a phone frame on a round plate. Run: python hero_c.py <img dir>
Light: shot 01 on blush/cream. Dark: shot 05 on navy. Studio palette (brand README A2); shot is the unedited app capture."""
import sys
from PIL import Image, ImageDraw, ImageFilter
D = sys.argv[1]
S = 2  # supersample
W, H = 1200, 900
def build(shot, bg, disc, rim, shadow, out):
    im = Image.new('RGB', (W*S, H*S), bg); d = ImageDraw.Draw(im)
    cx, cy, r = 600*S, 450*S, 360*S
    d.ellipse((cx-r, cy-r, cx+r, cy+r), fill=disc)
    sh = Image.open(f'{D}/{shot}').convert('RGB')
    pw = 336*S; ph = int(pw*1304/600)                      # phone screen size
    sh = sh.resize((pw, ph), Image.LANCZOS)
    keep = ph
    sh = sh.crop((0, 0, pw, keep))
    x0, y0 = cx-pw//2, 80*S
    pad = 12*S; rad = 54*S
    # shadow
    layer = Image.new('RGBA', im.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(layer)
    ld.rounded_rectangle((x0-pad, y0-pad+22*S, x0+pw+pad, y0+keep+pad+22*S), rad, fill=shadow)
    layer = layer.filter(ImageFilter.GaussianBlur(26*S)); im.paste(layer, (0, 0), layer)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((x0-pad, y0-pad, x0+pw+pad, y0+keep+pad), rad, fill=rim)
    mask = Image.new('L', (pw, keep), 0); md = ImageDraw.Draw(mask)
    md.rounded_rectangle((0, 0, pw, keep), rad-8*S, fill=255)
    im.paste(sh, (x0, y0), mask)
    im = im.resize((W, H), Image.LANCZOS)
    im.save(f'{D}/{out}', 'WEBP', quality=86, method=6)
build('01.webp', '#FFF6E0', '#FBE1E1', '#1F2A44', (31, 42, 68, 90), 'hero-c.webp')
build('05.webp', '#1F2A44', '#2B3858', '#0B0F1A', (0, 0, 0, 150), 'hero-c-dark.webp')
