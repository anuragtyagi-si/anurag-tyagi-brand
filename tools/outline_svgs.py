#!/usr/bin/env python3
"""Convert <text> in svg/*.svg to outlined <path> in svg/outlined/ (same file names).

Shapes each text run with HarfBuzz the way a browser does for SVG text with
letter-spacing (kerning on, ligatures off, spacing added after every glyph,
text-anchor resolved on the full advance), then writes glyph outlines as paths.
Fails if any character has no glyph in the font.
"""
import os, re, sys, glob
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from xml.sax.saxutils import unescape

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS = {
    "Cormorant Garamond": os.path.join(BASE, "fonts", "CormorantGaramond-SemiBold.ttf"),
    "Manrope": os.path.join(BASE, "fonts", "Manrope-SemiBold.ttf"),
}
_cache = {}

def load(family):
    if family not in _cache:
        path = FONTS[family]
        tt = TTFont(path)
        face = hb.Face(open(path, "rb").read())
        _cache[family] = (tt, hb.Font(face), tt.getGlyphSet(), tt["head"].unitsPerEm)
    return _cache[family]

def fmt(v):
    return ("%.2f" % v).rstrip("0").rstrip(".")

def outline(m):
    attrs = dict(re.findall(r'([\w-]+)="([^"]*)"', m.group(1)))
    text = unescape(m.group(2))
    family = re.match(r"\s*'?([^',]+)'?", attrs["font-family"]).group(1).strip()
    tt, hbfont, glyphset, upm = load(family)
    cmap = tt.getBestCmap()
    missing = [c for c in text if ord(c) not in cmap]
    if missing:
        sys.exit(f"missing glyphs in {family}: {missing}")
    size = float(attrs["font-size"]); ls = float(attrs.get("letter-spacing", 0))
    k = size / upm
    buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties()
    hb.shape(hbfont, buf, {"kern": True, "liga": False, "clig": False})
    order = tt.getGlyphOrder()
    pen_x, glyphs = 0.0, []
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        glyphs.append((order[info.codepoint], pen_x + pos.x_offset * k, pos.y_offset * k))
        pen_x += pos.x_advance * k + ls
    x0 = float(attrs["x"]); y0 = float(attrs["y"])
    if attrs.get("text-anchor") == "middle":
        x0 -= pen_x / 2
    elif attrs.get("text-anchor") == "end":
        x0 -= pen_x
    d = []
    for name, gx, gy in glyphs:
        pen = SVGPathPen(glyphset, ntos=fmt)
        glyphset[name].draw(TransformPen(pen, (k, 0, 0, -k, x0 + gx, y0 - gy)))
        cmds = pen.getCommands()
        if cmds:
            d.append(cmds)
    label = text.replace("&", "&amp;")
    return (f'<path aria-label="{label}" data-font="{family} SemiBold" '
            f'data-advance="{fmt(pen_x)}" fill="{attrs["fill"]}" d="{"".join(d)}"/>')

def main():
    out = os.path.join(BASE, "svg", "outlined"); os.makedirs(out, exist_ok=True)
    for src in sorted(glob.glob(os.path.join(BASE, "svg", "*.svg"))):
        s = open(src).read()
        new, n = re.subn(r"<text ([^>]*)>([^<]*)</text>", outline, s)
        assert "<text" not in new and "font-family" not in new
        open(os.path.join(out, os.path.basename(src)), "w").write(new)
        print(f"{os.path.basename(src)}: {n} text run(s) outlined")

if __name__ == "__main__":
    main()
