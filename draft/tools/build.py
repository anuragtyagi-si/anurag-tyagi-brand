#!/usr/bin/env python3
"""Builds the Concept A (Apex AT) draft SVGs from the grid spec in PLAN.md.

Every shape is placed on the unit grid (1u = 20 SVG units). Text is set from
Newsreader / Plus Jakarta Sans (both SIL OFL) and written as outlines so the
SVGs have no font dependency. Usage: python3 draft/tools/build.py
"""
import os, urllib.request
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "svg")
FONTS = os.path.join(HERE, ".fonts")
SRC = {
    "Newsreader.ttf": "https://raw.githubusercontent.com/google/fonts/main/ofl/newsreader/Newsreader%5Bopsz%2Cwght%5D.ttf",
    "Jakarta.ttf": "https://raw.githubusercontent.com/google/fonts/main/ofl/plusjakartasans/PlusJakartaSans%5Bwght%5D.ttf",
}

U = 20
EMERALD, GOLD, CLOUD = "#0B3D2E", "#C9A96E", "#F0EEE9"
# variant -> (mark, rule, wordmark, tagline)
VARIANTS = {
    "light": (EMERALD, GOLD, EMERALD, EMERALD),
    "dark": (CLOUD, GOLD, CLOUD, GOLD),
    "black": ("#000000",) * 4,
    "white": ("#FFFFFF",) * 4,
}

# Mark geometry in grid units. A: 9 wide x 9 high, legs at 2:1 slope.
A_W, A_H, RULE_Y, STEM_END = 9, 9, 5.5, 11
OPTICAL = {"display": (1.0, 0.5), "small": (1.4, 0.8)}  # leg/stem weight, rule thickness


def n(v):
    return f"{round(v, 2):g}"


def font(name, **axes):
    path = os.path.join(FONTS, name)
    if not os.path.exists(path):
        os.makedirs(FONTS, exist_ok=True)
        urllib.request.urlretrieve(SRC[name], path)
    return instantiateVariableFont(TTFont(path), axes)


SERIF = font("Newsreader.ttf", wght=500, opsz=72)
SANS = font("Jakarta.ttf", wght=500)


def text(f, s, cap, tracking, x, baseline, fill):
    """Outlined text. cap = cap height in SVG units, tracking in em. Returns (svg, width)."""
    scale = cap / f["OS/2"].sCapHeight
    gs, cmap, hmtx = f.getGlyphSet(), f.getBestCmap(), f["hmtx"]
    track = tracking * f["head"].unitsPerEm
    pen, cx = SVGPathPen(gs, ntos=n), 0
    first_lsb = None
    for i, ch in enumerate(s):
        g = cmap[ord(ch)]
        if ch != " ":
            if first_lsb is None:
                bp = __import__("fontTools.pens.boundsPen", fromlist=["BoundsPen"]).BoundsPen(gs)
                gs[g].draw(bp)
                first_lsb = bp.bounds[0]
                cx = -first_lsb
            gs[g].draw(TransformPen(pen, (scale, 0, 0, -scale, x + cx * scale, baseline)))
            last_right = cx + _xmax(gs, g)
        cx += hmtx[g][0] + track
    return f'<path fill="{fill}" d="{pen.getCommands()}"/>', last_right * scale


def _xmax(gs, g):
    from fontTools.pens.boundsPen import BoundsPen
    bp = BoundsPen(gs)
    gs[g].draw(bp)
    return bp.bounds[2]


def mark(ox, oy, colors, optical="display", u=U):
    w, rt = OPTICAL[optical]
    c_mark, c_rule = colors[0], colors[1]
    P = lambda x, y: f"{n(ox + x * u)},{n(oy + y * u)}"
    a = (f"M{P(0, A_H)} L{P(A_W / 2, 0)} L{P(A_W, A_H)} L{P(A_W - w, A_H)} "
         f"L{P(A_W / 2, 2 * w)} L{P(w, A_H)} Z")
    stem = (f"M{P(A_W / 2 - w / 2, RULE_Y)} H{n(ox + (A_W / 2 + w / 2) * u)} "
            f"V{n(oy + STEM_END * u)} H{n(ox + (A_W / 2 - w / 2) * u)} Z")
    rule = (f"M{P(0, RULE_Y)} H{n(ox + A_W * u)} V{n(oy + (RULE_Y + rt) * u)} H{n(ox)} Z")
    return (f'<path fill="{c_mark}" d="{a} {stem}"/>'
            f'<path fill="{c_rule}" d="{rule}"/>')


def svg(name, w, h, body, title):
    doc = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {n(w)} {n(h)}" '
           f'width="{n(w)}" height="{n(h)}" role="img" aria-label="{title}">'
           f"<title>{title}</title>{body}</svg>\n")
    with open(os.path.join(OUT, name), "w") as fh:
        fh.write(doc)


def monogram(v, c):
    svg(f"at-monogram-{v}.svg", A_W * U, STEM_END * U, mark(0, 0, c), "AT monogram")


def monogram_small(v, c):
    svg(f"at-monogram-small-{v}.svg", A_W * U, STEM_END * U, mark(0, 0, c, "small"), "AT monogram")


def wordmark_block(x, top, c, cap_w, cap_t, gap, centre=None, tagline=True):
    """Wordmark with tagline under it. Returns (svg, width, height)."""
    _, ww = text(SERIF, "ANURAG TYAGI", cap_w, 0.14, 0, 0, c[2])
    _, tw = text(SANS, "WEB DEVELOPMENT", cap_t, 0.42, 0, 0, c[3])
    width = max(ww, tw)
    wx = x if centre is None else centre - ww / 2
    tx = x if centre is None else centre - tw / 2
    body, _ = text(SERIF, "ANURAG TYAGI", cap_w, 0.14, wx, top + cap_w, c[2])
    h = cap_w
    if tagline:
        t, _ = text(SANS, "WEB DEVELOPMENT", cap_t, 0.42, tx, top + cap_w + gap + cap_t, c[3])
        body += t
        h += gap + cap_t
    return body, width if tagline else ww, h


def horizontal(v, c):
    # wordmark caps span 4u..6u (baseline sits on the rule's lower edge); tagline caps 8.2u..9u
    body = mark(0, 0, c)
    x = (A_W + 2.5) * U
    t, w, _ = wordmark_block(x, 4 * U, c, 2 * U, 0.8 * U, 2.2 * U)
    svg(f"at-primary-horizontal-{v}.svg", x + w, STEM_END * U, body + t, "Anurag Tyagi Web Development")


def stacked(v, c):
    cap_w, cap_t, gap = 1.2 * U, 0.5 * U, 1 * U
    _, w, h = wordmark_block(0, 0, c, cap_w, cap_t, gap)
    cx = w / 2
    top = (STEM_END + 2) * U
    t, _, _ = wordmark_block(0, top, c, cap_w, cap_t, gap, centre=cx)
    svg(f"at-stacked-{v}.svg", w, top + h, mark(cx - A_W * U / 2, 0, c) + t, "Anurag Tyagi Web Development")


def wordmark(v, c):
    t, w, h = wordmark_block(0, 0, c, 2 * U, 0, 0, tagline=False)
    svg(f"at-wordmark-{v}.svg", w, h, t, "Anurag Tyagi")


def avatar(v, ground, c):
    # 16u square tile; mark (9u x 11u) centred: 3.5u side margin, 2.5u top/bottom
    s = 16 * U
    body = f'<rect width="{s}" height="{s}" fill="{ground}"/>' + mark(3.5 * U, 2.5 * U, c, "small")
    svg(f"at-avatar-{v}.svg", s, s, body, "AT avatar")


def favicon(size, v, tile, c_mark, c_rule):
    """Pixel-grid favicon. 1 unit = 1 device pixel; every edge of stem, rule and feet is on a pixel line."""
    # (corner radius, apex y, baseline y, half width, weight, rule y, rule thickness, stem end)
    grid = {
        (32, True): (6, 4, 24, 10, 4, 16, 3, 28),
        (16, True): (3, 2, 12, 5, 2, 8, 2, 14),
        (32, False): (0, 2, 26, 12, 4, 16, 3, 32),   # no tile: mark uses the full square
        (16, False): (0, 1, 13, 6, 2, 8, 2, 16),
    }
    r, apex, base, half, w, ry, rt, end = grid[(size, bool(tile))]
    c = size / 2
    a = (f"M{c - half},{base} L{c},{apex} L{c + half},{base} L{c + half - w},{base} "
         f"L{c},{apex + 2 * w} L{c - half + w},{base} Z")
    sw = w / 2
    stem = f"M{c - sw},{ry} H{c + sw} V{end} H{c - sw} Z"
    rule = f"M{c - half},{ry} H{c + half} V{ry + rt} H{c - half} Z"
    body = f'<rect width="{size}" height="{size}" rx="{r}" fill="{tile}"/>' if tile else ""
    body += f'<path fill="{c_mark}" d="{a} {stem}"/><path fill="{c_rule}" d="{rule}"/>'
    svg(f"at-favicon-{size}{'' if v == 'colour' else '-' + v}.svg", size, size, body, "AT favicon")


def main():
    os.makedirs(OUT, exist_ok=True)
    for v, c in VARIANTS.items():
        horizontal(v, c); stacked(v, c); monogram(v, c); monogram_small(v, c); wordmark(v, c)
    avatar("dark", EMERALD, VARIANTS["dark"])
    avatar("light", CLOUD, VARIANTS["light"])
    for s in (32, 16):
        favicon(s, "colour", EMERALD, CLOUD, GOLD)
        favicon(s, "black", None, "#000000", "#000000")
        favicon(s, "white", None, "#FFFFFF", "#FFFFFF")


if __name__ == "__main__":
    main()
