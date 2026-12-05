#!/usr/bin/env python3
"""Headless-Chrome contact sheet: every svg/ and svg/outlined/ file at 256px and 32px -> docs/render-proof.png"""
import os, glob, subprocess, tempfile
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHROME = os.environ.get("CHROME", "google-chrome")
names = sorted(os.path.basename(p) for p in glob.glob(os.path.join(BASE, "svg", "*.svg")))
cell = lambda p, s: (f'<td><div class="t" style="width:256px;height:256px"><img src="file://{p}" '
                     f'style="max-width:{s}px;max-height:{s}px;width:{s}px"></div></td>')
rows = "".join(
    f'<tr><th>{n}</th>{cell(os.path.join(BASE,"svg",n),256)}{cell(os.path.join(BASE,"svg",n),32)}'
    f'{cell(os.path.join(BASE,"svg","outlined",n),256)}{cell(os.path.join(BASE,"svg","outlined",n),32)}</tr>' for n in names)
html = f'''<html><body style="margin:24px;font:14px Arial;background:#fff;color:#111">
<h2 style="margin:0 0 4px">Render proof: headless Chrome, originals vs outlined, 256px and 32px</h2>
<p style="margin:0 0 16px;color:#555">Originals rendered with Cormorant Garamond SemiBold and Manrope SemiBold installed. Checkerboard = transparent.</p>
<style>td,th{{padding:8px;border:1px solid #ddd;text-align:left}} table{{border-collapse:collapse}}
.t{{display:flex;align-items:center;justify-content:center;background:repeating-conic-gradient(#e6e6e6 0 25%,#fff 0 50%) 0 0/16px 16px}}</style>
<table><tr><th>file</th><th>original 256</th><th>original 32</th><th>outlined 256</th><th>outlined 32</th></tr>{rows}</table></body></html>'''
p = tempfile.mktemp(suffix=".html"); open(p, "w").write(html)
subprocess.run([CHROME, "--headless=new", "--no-sandbox", "--hide-scrollbars", "--force-device-scale-factor=1",
                "--window-size=1420,2700", f"--screenshot={os.path.join(BASE,'docs','render-proof.png')}", "file://" + p],
               check=True, capture_output=True)
