#!/usr/bin/env python3
"""Anurag Tyagi — Apex AT logo production pack builder.
Geometry: grid-built AT monogram (A apex + T pillar + solid gold rule).
Outputs SVG masters + PNG exports + avatar/favicon set + QC contact sheet.
"""
from PIL import Image, ImageDraw, ImageFont
import os

BASE = os.path.dirname(os.path.abspath(__file__))
SVG_DIR = os.path.join(BASE, "svg")
PNG_DIR = os.path.join(BASE, "png")
os.makedirs(SVG_DIR, exist_ok=True)
os.makedirs(PNG_DIR, exist_ok=True)

EMERALD = "#0B3D2E"
GOLD = "#C9A96E"
GOLD_DARK = "#8A6414"   # tagline on light (4.63:1 on Cloud)
CLOUD = "#F0EEE9"
INK = "#111111"
WHITE = "#FFFFFF"

WORDMARK = "ANURAG TYAGI"
TAGLINE = "SOLUTION ARCHITECT & FDE"

SERIF = os.path.join(BASE, "fonts", "CormorantGaramond-SemiBold.ttf")
SANS = os.path.join(BASE, "fonts", "Manrope.ttf")

def font(path, size, variation=None):
    f = ImageFont.truetype(path, size)
    if variation:
        try:
            f.set_variation_by_name(variation)
        except Exception:
            pass
    return f

# ---------- Monogram geometry (1000x1000 local space) ----------
def monogram_points(bold=False):
    if not bold:
        a_poly = [(500,180),(720,710),(628,710),(500,385),(372,710),(280,710)]
        rule = (255,450,745,476)
        pillar = (461,476,539,800)
    else:  # favicon-bold: thicker rule + bolder legs for 16px survival
        a_poly = [(500,120),(780,780),(655,780),(500,505),(345,780),(220,780)]
        rule = (200,470,800,550)
        pillar = (440,550,560,880)
    return a_poly, rule, pillar

def draw_monogram(draw, ox, oy, scale, mark_color, rule_color, bold=False):
    a_poly, rule, pillar = monogram_points(bold)
    pts = [(ox + x*scale, oy + y*scale) for x, y in a_poly]
    draw.polygon(pts, fill=mark_color)
    r = [ox + rule[0]*scale, oy + rule[1]*scale, ox + rule[2]*scale, oy + rule[3]*scale]
    draw.rectangle(r, fill=rule_color)
    p = [ox + pillar[0]*scale, oy + pillar[1]*scale, ox + pillar[2]*scale, oy + pillar[3]*scale]
    draw.rectangle(p, fill=mark_color)

def text_width(draw, text, fnt, tracking):
    w = 0
    for ch in text:
        w += draw.textlength(ch, font=fnt) + tracking
    return w - tracking

def draw_tracked(draw, cx, y, text, fnt, fill, target_width=None, tracking=None, align_center=True, x_left=None):
    if tracking is None:
        base_w = sum(draw.textlength(ch, font=fnt) for ch in text)
        tracking = max(0, (target_width - base_w) / max(1, len(text)-1)) if target_width else 0
    w = text_width(draw, text, fnt, tracking)
    x = (cx - w/2) if align_center else x_left
    for ch in text:
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += draw.textlength(ch, font=fnt) + tracking
    return w

# ---------- PNG builders ----------
def stacked(bg, mark, rule, word_color, tag_color, fname, transparent=False, size=2000):
    img = Image.new("RGBA", (size, size), (0,0,0,0) if transparent else bg)
    d = ImageDraw.Draw(img)
    s = size/2000
    # monogram: width 880 (in 2000 space), top y=250
    ms = 1.7*s
    draw_monogram(d, size/2 - 500*ms, -90*s, ms, mark, rule)
    wf = font(SERIF, int(148*s), "SemiBold")
    ww = draw_tracked(d, size/2, int(1390*s), WORDMARK, wf, word_color, tracking=int(14*s))
    tf = font(SANS, int(60*s), "SemiBold")
    draw_tracked(d, size/2, int(1585*s), TAGLINE, tf, tag_color, target_width=ww)
    img.save(os.path.join(PNG_DIR, fname))
    return img

def horizontal(bg, mark, rule, word_color, tag_color, fname, transparent=False):
    W, H = 2400, 900
    img = Image.new("RGBA", (W, H), (0,0,0,0) if transparent else bg)
    d = ImageDraw.Draw(img)
    ms = 1.05
    draw_monogram(d, -170, -65, ms, mark, rule)
    x = 720
    wf = font(SERIF, 150, "SemiBold")
    ww = draw_tracked(d, 0, 300, WORDMARK, wf, word_color, tracking=12, align_center=False, x_left=x)
    tf = font(SANS, 58, "SemiBold")
    # tagline tracked to wordmark width, left aligned
    base_w = sum(d.textlength(ch, font=tf) for ch in TAGLINE)
    tr = max(0, (ww - base_w) / (len(TAGLINE)-1))
    xx = x
    for ch in TAGLINE:
        d.text((xx, 500), ch, font=tf, fill=tag_color)
        xx += d.textlength(ch, font=tf) + tr
    img.save(os.path.join(PNG_DIR, fname))
    return img

def monogram_only(bg, mark, rule, fname, transparent=False, size=1600, bold=False, rounded=False):
    img = Image.new("RGBA", (size, size), (0,0,0,0) if transparent else bg)
    d = ImageDraw.Draw(img)
    if rounded and not transparent:
        # rounded-square avatar tile
        tile = Image.new("RGBA", (size, size), (0,0,0,0))
        td = ImageDraw.Draw(tile)
        td.rounded_rectangle([0,0,size-1,size-1], radius=int(size*0.22), fill=bg)
        img = tile
        d = ImageDraw.Draw(img)
    ms = (size*1.12)/1000
    draw_monogram(d, size/2 - 500*ms, size/2 - 490*ms, ms, mark, rule, bold=bold)
    img.save(os.path.join(PNG_DIR, fname))
    return img

# Light / dark / transparent / 1-colour
stacked(CLOUD, EMERALD, GOLD, EMERALD, GOLD_DARK, "logo-primary-stacked-light.png")
stacked(EMERALD, CLOUD, GOLD, CLOUD, GOLD, "logo-primary-stacked-dark.png")
stacked(None, EMERALD, GOLD, EMERALD, GOLD_DARK, "logo-primary-stacked-transparent.png", transparent=True)
stacked(WHITE, INK, INK, INK, INK, "logo-primary-stacked-black.png")
stacked(INK, WHITE, WHITE, WHITE, WHITE, "logo-primary-stacked-white-on-black.png")

horizontal(CLOUD, EMERALD, GOLD, EMERALD, GOLD_DARK, "logo-horizontal-light.png")
horizontal(EMERALD, CLOUD, GOLD, CLOUD, GOLD, "logo-horizontal-dark.png")
horizontal(None, EMERALD, GOLD, EMERALD, GOLD_DARK, "logo-horizontal-transparent.png", transparent=True)

monogram_only(EMERALD, CLOUD, GOLD, "avatar-emerald-1024.png", size=1024, rounded=True)
monogram_only(CLOUD, EMERALD, GOLD, "avatar-light-1024.png", size=1024, rounded=True)
monogram_only(None, EMERALD, GOLD, "monogram-transparent-1600.png", transparent=True)
monogram_only(WHITE, INK, INK, "monogram-black-1600.png")
monogram_only(INK, WHITE, WHITE, "monogram-white-1600.png")

# Wordmark only
img = Image.new("RGBA", (2400, 700), CLOUD)
d = ImageDraw.Draw(img)
wf = font(SERIF, 190, "SemiBold")
ww = draw_tracked(d, 1200, 180, WORDMARK, wf, EMERALD, tracking=16)
tf = font(SANS, 72, "SemiBold")
draw_tracked(d, 1200, 430, TAGLINE, tf, GOLD_DARK, target_width=ww)
img.save(os.path.join(PNG_DIR, "wordmark-only-light.png"))

# Favicon set (bold geometry on emerald tile + transparent)
fav = monogram_only(EMERALD, CLOUD, GOLD, "favicon-master-512.png", size=512, bold=True, rounded=False)
for sz in (256, 128, 64, 48, 32, 16):
    fav.resize((sz, sz), Image.LANCZOS).save(os.path.join(PNG_DIR, f"favicon-{sz}.png"))
fav.save(os.path.join(PNG_DIR, "favicon.ico"), sizes=[(16,16),(32,32),(48,48),(64,64)])
fav_t = monogram_only(None, EMERALD, GOLD, "favicon-transparent-master-512.png", size=512, bold=True, transparent=True)
for sz in (64, 32, 16):
    fav_t.resize((sz, sz), Image.LANCZOS).save(os.path.join(PNG_DIR, f"favicon-transparent-{sz}.png"))

# Avatar sizes from emerald avatar
av = Image.open(os.path.join(PNG_DIR, "avatar-emerald-1024.png"))
for sz in (512, 256, 128):
    av.resize((sz, sz), Image.LANCZOS).save(os.path.join(PNG_DIR, f"avatar-emerald-{sz}.png"))

# ---------- SVG masters ----------
def svg_monogram_group(mark, rule, bold=False):
    a_poly, r, p = monogram_points(bold)
    pts = " ".join(f"{x},{y}" for x, y in a_poly)
    return (f'<polygon points="{pts}" fill="{mark}"/>'
            f'<rect x="{r[0]}" y="{r[1]}" width="{r[2]-r[0]}" height="{r[3]-r[1]}" fill="{rule}"/>'
            f'<rect x="{p[0]}" y="{p[1]}" width="{p[2]-p[0]}" height="{p[3]-p[1]}" fill="{mark}"/>')

def svg_stacked(bg, mark, rule, word_color, tag_color, fname):
    bgrect = f'<rect width="2000" height="2000" fill="{bg}"/>' if bg else ""
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 2000 2000" width="2000" height="2000">
{bgrect}
<g transform="translate(150,-90) scale(1.7)">{svg_monogram_group(mark, rule)}</g>
<text x="1000" y="1540" text-anchor="middle" font-family="'Cormorant Garamond', Georgia, serif" font-weight="600" font-size="148" letter-spacing="14" fill="{word_color}">{WORDMARK}</text>
<text x="1000" y="1650" text-anchor="middle" font-family="'Manrope', Arial, sans-serif" font-weight="600" font-size="60" letter-spacing="18" fill="{tag_color}">{TAGLINE.replace("&", "&amp;")}</text>
</svg>'''
    open(os.path.join(SVG_DIR, fname), "w").write(svg)

def svg_monogram(bg, mark, rule, fname, bold=False):
    bgrect = f'<rect width="1000" height="1000" fill="{bg}"/>' if bg else ""
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000" width="1000" height="1000">
{bgrect}
{svg_monogram_group(mark, rule, bold)}
</svg>'''
    open(os.path.join(SVG_DIR, fname), "w").write(svg)

svg_stacked(CLOUD, EMERALD, GOLD, EMERALD, GOLD_DARK, "logo-primary-stacked-light.svg")
svg_stacked(EMERALD, CLOUD, GOLD, CLOUD, GOLD, "logo-primary-stacked-dark.svg")
svg_stacked(None, EMERALD, GOLD, EMERALD, GOLD_DARK, "logo-primary-stacked-transparent.svg")
svg_stacked(WHITE, INK, INK, INK, INK, "logo-primary-stacked-black.svg")
svg_monogram(None, EMERALD, GOLD, "monogram-transparent.svg")
svg_monogram(EMERALD, CLOUD, GOLD, "monogram-emerald-tile.svg")
svg_monogram(None, EMERALD, GOLD, "favicon-bold-transparent.svg", bold=True)
svg_monogram(EMERALD, CLOUD, GOLD, "favicon-bold-emerald.svg", bold=True)

# Horizontal SVG
svg_h = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 2400 900" width="2400" height="900">
<rect width="2400" height="900" fill="{CLOUD}"/>
<g transform="translate(-170,-65) scale(1.05)">{svg_monogram_group(EMERALD, GOLD)}</g>
<text x="720" y="450" font-family="'Cormorant Garamond', Georgia, serif" font-weight="600" font-size="150" letter-spacing="12" fill="{EMERALD}">{WORDMARK}</text>
<text x="720" y="560" font-family="'Manrope', Arial, sans-serif" font-weight="600" font-size="58" letter-spacing="16" fill="{GOLD_DARK}">{TAGLINE.replace("&", "&amp;")}</text>
</svg>'''
open(os.path.join(SVG_DIR, "logo-horizontal-light.svg"), "w").write(svg_h)

# ---------- QC contact sheet ----------
sheet = Image.new("RGB", (2400, 1800), "#FFFFFF")
sd = ImageDraw.Draw(sheet)
def paste(fname, x, y, w):
    im = Image.open(os.path.join(PNG_DIR, fname)).convert("RGBA")
    h = int(im.height * w / im.width)
    im = im.resize((w, h), Image.LANCZOS)
    sheet.paste(im, (x, y), im)
    return h
paste("logo-primary-stacked-light.png", 40, 40, 560)
paste("logo-primary-stacked-dark.png", 640, 40, 560)
paste("logo-primary-stacked-black.png", 1240, 40, 560)
paste("avatar-emerald-1024.png", 1840, 40, 500)
paste("logo-horizontal-light.png", 40, 700, 1120)
paste("logo-horizontal-dark.png", 1240, 700, 1120)
paste("monogram-transparent-1600.png", 40, 1180, 400)
paste("wordmark-only-light.png", 480, 1180, 900)
# favicon 16px enlarged x16 nearest-neighbour to judge pixel survival
f16 = Image.open(os.path.join(PNG_DIR, "favicon-16.png")).convert("RGBA")
f16big = f16.resize((256, 256), Image.NEAREST)
sheet.paste(f16big, (1460, 1180), f16big)
f32 = Image.open(os.path.join(PNG_DIR, "favicon-32.png")).convert("RGBA")
sheet.paste(f32.resize((256,256), Image.NEAREST), (1760, 1180))
sd.text((1460, 1450), "favicon 16px (x16)", fill="#111111", font=font(SANS, 34, "SemiBold"))
sd.text((1760, 1450), "favicon 32px (x8)", fill="#111111", font=font(SANS, 34, "SemiBold"))
sheet.save(os.path.join(BASE, "qc-contact-sheet.png"))
print("pack built:", sorted(os.listdir(PNG_DIR)))
print("svg:", sorted(os.listdir(SVG_DIR)))
