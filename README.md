# Anurag Tyagi brand: Apex AT logo system

Master brand: **Concept A, Apex AT**. Wordmark **ANURAG TYAGI**, tagline **SOLUTION ARCHITECT & FDE** (FDE = Forward Deployed Engineer). Full decision record: [FINAL-BRAND-SHEET.md](FINAL-BRAND-SHEET.md).

![Approved design art](design-art-final.png)

## What is in this repo

| Path | Contents |
|---|---|
| `svg/` | 9 vector masters with live text (Cormorant Garamond + Manrope). Need the fonts installed to render correctly. |
| `svg/outlined/` | The same 9 files with text converted to paths. **Use these for print and anywhere the fonts are not installed.** |
| `png/` | 29 raster exports: lockups, monograms, avatars, favicon set and `favicon.ico`. |
| `apply/` | Ready-to-place portfolio header and invoice header assets, with placement notes. Not deployed. |
| `fonts/` | Cormorant Garamond SemiBold and Manrope (SIL OFL), used by the build and outline scripts. |
| `docs/render-proof.png` | Headless Chrome contact sheet: every original and outlined SVG at 256px and 32px. |
| `docs/outline-verification.json` | Pixel comparison of originals vs outlined at native size. |
| `build_logo_pack.py` | Regenerates `png/` and `svg/`. |
| `tools/` | `outline_svgs.py`, `verify_outlines.py`, `render_proof.py`, `build_apply.py`. |

## Colours

| Token | Hex | Use | Contrast |
|---|---|---|---|
| Deep Emerald | `#0B3D2E` | Primary mark, wordmark, dark ground | 10.52:1 on Cloud Dancer |
| Gold | `#C9A96E` | Rule; tagline on dark grounds | 5.45:1 on Deep Emerald; 1.93:1 on Cloud Dancer |
| Bronze | `#8A6414` | Tagline and small text on light grounds | 4.63:1 on Cloud Dancer |
| Cloud Dancer | `#F0EEE9` | Warm light ground; mark on dark grounds | |
| Charcoal | `#1A1814` | Core body text | |

The 1-colour black master (`logo-primary-stacked-black.svg`) uses `#111111` on white.

## Light and dark

- **Light grounds:** emerald mark, gold rule, bronze tagline.
- **Dark grounds:** Cloud Dancer mark, gold rule, gold tagline.
- Gold is never used for text on ivory or other light grounds (1.93:1).

## Clear space

Clear space on every side = **4 × the height of the gold rule** as drawn in that lockup. In the stacked master (2000 units) the rule is 44 units high, so clear space is 177 units; in the horizontal master (2400 × 900) the rule is 27 units, so 109 units. Nothing else enters that area.

## Minimum sizes

- Stacked lockup: 120px wide.
- Monogram: 24px.
- Below 48px use the bold favicon geometry (`favicon-bold-*.svg`, `png/favicon-*.png`), not the standard monogram.
- At 32px and below the lockups are not legible (see `docs/render-proof.png`); use the favicon.

## Which file where

| Surface | File |
|---|---|
| Website header | Horizontal lockup, light or dark (`apply/portfolio/`) |
| Invoice, proposal | Stacked light, or wordmark-only (`apply/invoice/`) |
| Fiverr, Upwork, Freelancer, GitHub, WhatsApp avatar | `png/avatar-emerald-*.png` |
| Browser tab | `png/favicon.ico` |
| Print handover | `svg/outlined/` |

## Do not

- Stretch, squash or rotate the logo.
- Recolour it outside the palette above.
- Add shadows, outlines, glows or gradients.
- Move, resize or reword the tagline, or use the old "WEB DEVELOPMENT" tagline.
- Set gold text on a light ground.
- Use the standard monogram below 48px, or a lockup below its minimum size.
- Crowd the clear space.
- Send the live-text `svg/` files to a printer; send `svg/outlined/`.

## Rebuilding

```
pip install pillow fonttools uharfbuzz numpy
python3 build_logo_pack.py        # png/ and svg/
python3 tools/outline_svgs.py     # svg/outlined/
python3 tools/verify_outlines.py  # docs/outline-verification.json (needs Chrome and the fonts installed)
python3 tools/render_proof.py     # docs/render-proof.png
(cd tools && python3 build_apply.py)  # apply/
```

## Verification results

- **Outlines:** text was shaped with HarfBuzz (kerning on, ligatures off) from Cormorant Garamond SemiBold and Manrope SemiBold; the script fails on any missing glyph and none were missing. Rendered at native size in headless Chrome against the live-text originals, the ink bounding boxes are identical in all 9 files and at most 0.0083% of pixels differ by more than 32/255, all on glyph edges (text hinting vs path anti-aliasing). The 4 monogram and favicon files have no text and are pixel-identical.
- **Render proof:** all 18 SVGs render in headless Chrome at 256px and 32px with no visible difference between original and outlined.
- **Fix made to the supplied pack:** the 5 lockup SVGs contained a raw `&` in the tagline, which is invalid XML and stops them rendering in browsers. It is now `&amp;` in the SVGs and in `build_logo_pack.py`. Nothing else in the pack was changed.
- **Known difference inside the pack:** in the PNG lockups the tagline is tracked to exactly the wordmark width; in the SVG masters it uses fixed letter-spacing and is about 2.5% narrower (stacked) and 8% narrower (horizontal) than the wordmark. The outlined SVGs reproduce the SVG masters.

Fonts are licensed under the SIL Open Font License (`fonts/OFL-*.txt`).
