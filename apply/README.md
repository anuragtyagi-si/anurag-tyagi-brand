# apply/: ready-to-place assets (not deployed)

Built by `tools/build_apply.py` from `svg/outlined/`. All SVGs here are outlined, so no fonts are needed. Each file is cropped to the logo plus its clear space (4 × gold-rule height), so it can sit flush in its slot with no extra padding.

## portfolio/ (anuragtyagi.tech)

| File | Goes to | Notes |
|---|---|---|
| `favicon.ico` | Site root `/favicon.ico` (in a Vite/Next project: `public/favicon.ico`) | 16, 32, 48, 64px; bold geometry on emerald tile. |
| `favicon.svg` | `public/favicon.svg` | Optional vector favicon for modern browsers. |
| `apple-touch-icon.png` | `public/apple-touch-icon.png` | 180 × 180. |
| `logo-header-light.svg` | Header logo slot on light pages, e.g. `public/brand/logo-header-light.svg` | Transparent ground; emerald mark, gold rule, bronze tagline. For Cloud Dancer or white headers. |
| `logo-header-dark.svg` | Header logo slot in the dark header of the Signal Lime rebuild, e.g. `public/brand/logo-header-dark.svg` | Transparent ground; Cloud Dancer mark, gold rule, gold tagline. |
| `logo-header-{light,dark}@1x.png`, `@2x.png` | Fallback only (email, OG tooling) | 154 × 64 and 308 × 129. |

Header slot: aspect ratio 2087:871 (about 2.4:1). Set the height and let the width follow: **64px high = 154px wide** on desktop. Do not go below 50px high (120px wide); on narrow mobile headers switch to `favicon.svg` at 32px instead of shrinking the lockup.

```html
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">

<a href="/" aria-label="Anurag Tyagi, Solution Architect & FDE">
  <img src="/brand/logo-header-dark.svg" alt="Anurag Tyagi" height="64" width="154">
</a>
```

The 64px header height is an assumption: the Signal Lime rebuild's header spec was not available when this was built. If the header is a different height, only the `height`/`width` attributes change; the SVGs scale.

## invoice/

| File | Goes to | Print size |
|---|---|---|
| `invoice-header-stacked-light.svg` / `-40mm-300dpi.png` | Invoice or proposal header, top-left or centred, on a Cloud Dancer block | 40 × 44.5mm (472 × 525px at 300dpi) |
| `invoice-header-stacked-transparent.svg` / `-40mm-300dpi.png` | Same position on white paper | 40 × 44.5mm |
| `invoice-header-wordmark-light.svg` / `-80mm-300dpi.png` | Compact header where the monogram is not wanted, or page 2+ running header, on a Cloud Dancer block | 80 × 18.7mm (945 × 221px at 300dpi) |
| `invoice-header-wordmark-transparent.svg` / `-80mm-300dpi.png` | Same on white paper | 80 × 18.7mm |

Use the SVG where the template accepts vector (PDF generators, Canva, Figma, Word). Use the PNG at 100% of its stated mm size; do not enlarge it. On A4 with 20mm margins, place the top-left of the block at x = 20mm, y = 20mm; no extra padding is needed because clear space is inside the file.
