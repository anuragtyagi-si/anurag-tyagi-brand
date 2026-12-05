#!/usr/bin/env python3
"""Renders every draft SVG at 16, 32 and 256 px (longest side) and builds contact sheets.
Usage: python3 draft/tools/qc.py   (needs cairosvg + pillow)"""
import glob, io, os
import cairosvg
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
SVG, QC = os.path.join(HERE, "..", "svg"), os.path.join(HERE, "..", "qc")
GROUND = {"light": "#F0EEE9", "dark": "#0B3D2E", "black": "#FFFFFF", "white": "#000000"}
SIZES = (16, 32, 256)


def ground(name):
    if name.startswith("at-favicon") and name.count("-") == 2:
        return "#F0EEE9"
    return GROUND[name.rsplit("-", 1)[1]]


def render(path, size):
    png = cairosvg.svg2png(url=path, output_width=size * 8)
    im = Image.open(io.BytesIO(png)).convert("RGBA")
    scale = size / max(im.size)
    w, h = max(1, round(im.width * scale)), max(1, round(im.height * scale))
    im = Image.open(io.BytesIO(cairosvg.svg2png(url=path, output_width=w, output_height=h))).convert("RGBA")
    bg = Image.new("RGBA", im.size, ground(os.path.basename(path)[:-4]))
    return Image.alpha_composite(bg, im).convert("RGB")


def sheet(asset, files):
    """One row per variant: 16px (actual + 8x), 32px (actual + 4x), 256px."""
    pad, cell = 24, 256
    W = pad + (16 + pad + cell + pad) + (32 + pad + cell + pad) + cell + pad
    out = Image.new("RGB", (W, pad + len(files) * (cell + pad + 14)), "#8A8A8A")
    d = ImageDraw.Draw(out)
    y = pad
    for f in files:
        name = os.path.basename(f)[:-4]
        d.text((pad, y - 14), name + "   16px / 16px x8 / 32px / 32px x4 / 256px", fill="#FFFFFF")
        x = pad
        for size, zoom in ((16, 8), (32, 4), (256, 1)):
            im = render(f, size)
            im.save(os.path.join(QC, f"{name}-{size}.png"))
            if zoom > 1:
                out.paste(im, (x, y)); x += size + pad
                im = im.resize((im.width * zoom, im.height * zoom), Image.NEAREST)
            out.paste(im, (x, y)); x += cell + pad
        y += cell + pad + 14
    out.save(os.path.join(QC, f"sheet-{asset}.png"))


def main():
    os.makedirs(QC, exist_ok=True)
    for asset in ("primary-horizontal", "stacked", "monogram", "monogram-small", "avatar", "wordmark", "favicon-32", "favicon-16"):
        files = [f for f in sorted(glob.glob(os.path.join(SVG, f"at-{asset}*.svg")))
                 if asset != "monogram" or "small" not in f]
        sheet(asset, files)


if __name__ == "__main__":
    main()
