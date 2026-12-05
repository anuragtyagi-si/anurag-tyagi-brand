#!/usr/bin/env python3
"""Render svg/*.svg and svg/outlined/*.svg in headless Chrome at native size and
compare them pixel by pixel. Requires fonts/*.ttf installed for the originals
(otherwise they fall back to Georgia/Arial and the comparison is meaningless)."""
import os, glob, subprocess, tempfile, json, sys
from PIL import Image, ImageChops
import numpy as np

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHROME = os.environ.get("CHROME", "google-chrome")

def shot(svg, w, h, out):
    html = out + ".html"
    open(html, "w").write(
        f'<html><body style="margin:0;background:#808080"><img src="file://{svg}" width="{w}" height="{h}" style="display:block"></body></html>')
    subprocess.run([CHROME, "--headless=new", "--no-sandbox", "--hide-scrollbars", "--force-device-scale-factor=1",
                    f"--window-size={w},{h}", f"--screenshot={out}", "file://" + html],
                   check=True, capture_output=True)
    return Image.open(out).convert("RGB")

def main():
    fam = subprocess.run(["fc-list", ":", "family"], capture_output=True, text=True).stdout
    if "Cormorant Garamond" not in fam or "Manrope" not in fam:
        sys.exit("install fonts/CormorantGaramond-SemiBold.ttf and fonts/Manrope-SemiBold.ttf first")
    tmp = tempfile.mkdtemp(); rows = []
    for src in sorted(glob.glob(os.path.join(BASE, "svg", "*.svg"))):
        name = os.path.basename(src)
        w, h = (2400, 900) if "horizontal" in name else (2000, 2000) if "stacked" in name else (1000, 1000)
        a = shot(src, w, h, os.path.join(tmp, "o-" + name + ".png"))
        b = shot(os.path.join(BASE, "svg", "outlined", name), w, h, os.path.join(tmp, "p-" + name + ".png"))
        d = np.asarray(ImageChops.difference(a, b)).max(axis=2)
        bbox = lambda im: Image.fromarray((np.abs(np.asarray(im).astype(int) - np.asarray(im)[0, 0]).max(axis=2) > 8).astype("uint8") * 255).getbbox()
        rows.append({"file": name, "size": [w, h], "max_channel_diff": int(d.max()),
                     "pixels_diff_gt_32": int((d > 32).sum()), "pct_diff_gt_32": round(100 * float((d > 32).mean()), 4),
                     "ink_bbox_original": bbox(a), "ink_bbox_outlined": bbox(b)})
        print(json.dumps(rows[-1]))
    json.dump(rows, open(os.path.join(BASE, "docs", "outline-verification.json"), "w"), indent=1)

if __name__ == "__main__":
    main()
