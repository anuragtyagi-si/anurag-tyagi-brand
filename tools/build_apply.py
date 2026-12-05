#!/usr/bin/env python3
"""Build apply/ (portfolio header + invoice header assets) from the outlined masters.
Nothing here deploys anything; see apply/README.md for placement."""
import os, re, shutil, subprocess, tempfile
from PIL import Image
import outline_svgs as o

BASE = o.BASE
CHROME = os.environ.get("CHROME", "google-chrome")
EMERALD, GOLD, BRONZE, CLOUD = "#0B3D2E", "#C9A96E", "#8A6414", "#F0EEE9"
A = os.path.join(BASE, "apply")
MM = 300 / 25.4  # px per mm at 300 dpi

def outlined(svg_text):
    return re.sub(r"<text ([^>]*)>([^<]*)</text>", o.outline, svg_text)

def crop(svg, box, bg=None):
    """Re-frame an SVG to box=(x,y,w,h); drop its background rect, optionally add a new one."""
    x, y, w, h = box
    svg = re.sub(r'<rect width="\d+" height="\d+" fill="[^"]*"/>\n?', "", svg, count=1)
    head = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} {y} {w} {h}" width="{w}" height="{h}">\n'
    if bg:
        head += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{bg}"/>\n'
    return re.sub(r"<svg [^>]*>\n?", head, svg, count=1)

def png(svg_path, out, width_px, dpi=None):
    vb = re.search(r'viewBox="([^"]*)"', open(svg_path).read()).group(1).split()
    h = round(width_px * float(vb[3]) / float(vb[2]))
    html = tempfile.mktemp(suffix=".html")
    open(html, "w").write(f'<html><body style="margin:0;background:transparent"><img src="file://{svg_path}" '
                          f'width="{width_px}" height="{h}" style="display:block"></body></html>')
    subprocess.run([CHROME, "--headless=new", "--no-sandbox", "--hide-scrollbars", "--force-device-scale-factor=1",
                    "--default-background-color=00000000", f"--window-size={width_px},{h}",
                    f"--screenshot={out}", "file://" + html], check=True, capture_output=True)
    if dpi:
        Image.open(out).save(out, dpi=(dpi, dpi))

def write(path, s):
    os.makedirs(os.path.dirname(path), exist_ok=True); open(path, "w").write(s)

def main():
    shutil.rmtree(A, ignore_errors=True)
    P, I = os.path.join(A, "portfolio"), os.path.join(A, "invoice")
    os.makedirs(P); os.makedirs(I)
    src = lambda n: open(os.path.join(BASE, "svg", "outlined", n)).read()

    # ---- portfolio: horizontal lockup, ink box 97..1964 x 124..775, clear space 4 x rule (27.3) = 110
    hbox = (-13, 14, 2087, 871)
    hl = crop(src("logo-horizontal-light.svg"), hbox)
    write(os.path.join(P, "logo-header-light.svg"), hl)
    hd = hl.replace(EMERALD, CLOUD).replace(BRONZE, GOLD)
    write(os.path.join(P, "logo-header-dark.svg"), hd)
    for v in ("light", "dark"):
        for scale in (1, 2):
            png(os.path.join(P, f"logo-header-{v}.svg"), os.path.join(P, f"logo-header-{v}@{scale}x.png"), 154 * scale)
    shutil.copy(os.path.join(BASE, "png", "favicon.ico"), P)
    shutil.copy(os.path.join(BASE, "svg", "favicon-bold-emerald.svg"), os.path.join(P, "favicon.svg"))
    shutil.copy(os.path.join(BASE, "png", "favicon-256.png"), os.path.join(P, "apple-touch-icon-source-256.png"))
    Image.open(os.path.join(BASE, "png", "favicon-master-512.png")).resize((180, 180), Image.LANCZOS).save(
        os.path.join(P, "apple-touch-icon.png"))
    os.remove(os.path.join(P, "apple-touch-icon-source-256.png"))

    # ---- invoice: stacked light, ink box 363..1616 x 216..1651, clear space 4 x 44.2 = 177
    sbox = (186, 39, 1607, 1789)
    for name, bg in (("stacked-light", CLOUD), ("stacked-transparent", None)):
        write(os.path.join(I, f"invoice-header-{name}.svg"), crop(src("logo-primary-stacked-transparent.svg"), sbox, bg))
        png(os.path.join(I, f"invoice-header-{name}.svg"), os.path.join(I, f"invoice-header-{name}-40mm-300dpi.png"),
            round(40 * MM), 300)

    # ---- invoice: wordmark-only (layout of png/wordmark-only-light.png: 190px serif, tracking 16, tagline tracked to width)
    def advance(family, text, size):
        tt, hbf, _, upm = o.load(family)
        buf = o.hb.Buffer(); buf.add_str(text); buf.guess_segment_properties()
        o.hb.shape(hbf, buf, {"kern": True, "liga": False, "clig": False})
        return sum(p.x_advance for p in buf.glyph_positions) * size / upm
    ww = advance("Cormorant Garamond", "ANURAG TYAGI", 190) + 16 * 11
    tls = (ww - advance("Manrope", "SOLUTION ARCHITECT & FDE", 72)) / 23
    wm = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 2400 700" width="2400" height="700">
<rect width="2400" height="700" fill="{CLOUD}"/>
<text x="{1200 + 8}" y="330" text-anchor="middle" font-family="'Cormorant Garamond', Georgia, serif" font-weight="600" font-size="190" letter-spacing="16" fill="{EMERALD}">ANURAG TYAGI</text>
<text x="{1200 + tls / 2:.2f}" y="485" text-anchor="middle" font-family="'Manrope', Arial, sans-serif" font-weight="600" font-size="72" letter-spacing="{tls:.2f}" fill="{BRONZE}">SOLUTION ARCHITECT &amp; FDE</text>
</svg>'''
    wm = outlined(wm)
    x0 = 1200 - ww / 2
    wbox = (round(x0 - 60), 150, round(ww + 120), 400)
    for name, bg in (("wordmark-light", CLOUD), ("wordmark-transparent", None)):
        write(os.path.join(I, f"invoice-header-{name}.svg"), crop(wm, wbox, bg))
        png(os.path.join(I, f"invoice-header-{name}.svg"), os.path.join(I, f"invoice-header-{name}-80mm-300dpi.png"),
            round(80 * MM), 300)

if __name__ == "__main__":
    main()
