# AT monogram system — vector construction plan (DRAFT)

Status: **draft, 5 Dec 2026.** Anurag's concept pick is pending. Nothing here is for client use and nothing goes to `main` until he approves.
Scope: Concept A "Apex AT" as primary. Inputs: `brand-sheet-2026-12-05.md`, `trend-research-2026-12-05.md`, the four concept PNGs.
All SVGs are generated from this spec by `draft/tools/build.py` (hand-placed grid coordinates, no autotrace of the PNGs). QC renders come from `draft/tools/qc.py`.

## 1. Tokens (locked by the brand sheet)

| Token | Hex | Use | Contrast (computed) |
|---|---|---|---|
| Emerald | `#0B3D2E` | mark, wordmark, dark ground | 10.52:1 on Cloud |
| Gold | `#C9A96E` | crossbar rule; tagline on dark only | 5.45:1 on emerald, 1.93:1 on Cloud |
| Cloud Dancer | `#F0EEE9` | light ground, mark on dark | 10.52:1 on emerald |

Type: wordmark Newsreader Medium (opsz 72), caps, tracking 0.14 em. Tagline Plus Jakarta Sans Medium, caps, tracking 0.42 em. Both are SIL OFL and are written into the SVGs as outlines, so the files have no font dependency.

## 2. Geometry spec — the mark

Grid: **1u = the stem weight**. The mark sits in a **9u × 11u** box (1u = 20 SVG units, so 180 × 220). Origin top-left, y down.

| Element | Spec |
|---|---|
| A outer | triangle legs from apex `(4.5, 0)` to feet `(0, 9)` and `(9, 9)`. Width 9u, height 9u |
| Leg slope | 2:1 (rise:run). Leg angle 63.43° to the baseline |
| Apex angle | **53.13°** (2·atan ½). Sharp apex, no rounding |
| Leg weight | 1u measured horizontally (0.894u perpendicular; diagonals are drawn slightly lighter than the vertical so they look equal) |
| A inner apex | `(4.5, 2)` — the counter is a triangle parallel to the outer edges |
| A crossbar | none of its own; the T's crossbar does both jobs |
| T pillar (stem) | 1u wide, centred on x = 4.5, from y = 5.5 to y = 11. It drops **2u below the A baseline** |
| T crossbar (gold rule) | solid rectangle, x 0 → 9 (exactly the foot width), y 5.5 → 6.0. **0.5u thick**, top edge at 61% of the A height. Drawn on top of the legs |
| Overhang | at y = 5.5 the A is 5.5u wide, so the rule overhangs each leg by 1.75u. That overhang is what makes it read as a T in one colour |

Optical sizes (same skeleton, different weights):

| Cut | Leg/stem | Rule | Use |
|---|---|---|---|
| Display | 1u | 0.5u | lockups and monogram at 64px and up |
| Small | 1.4u | 0.8u | monogram 24–63px, avatar tile |
| Favicon | pixel grid, see below | | 32px and 16px |

Favicon grids (1 unit = 1 device pixel, every horizontal and vertical edge on a pixel line, same 2:1 slope):

| | Tile | Apex y | Baseline y | Half width | Weight | Rule | Stem end |
|---|---|---|---|---|---|---|---|
| 32 colour | emerald, radius 6 | 4 | 24 | 10 | 4 | y 16–19 | 28 |
| 16 colour | emerald, radius 3 | 2 | 12 | 5 | 2 | y 8–10 | 14 |
| 32 one-colour | none | 2 | 26 | 12 | 4 | y 16–19 | 32 |
| 16 one-colour | none | 1 | 13 | 6 | 2 | y 8–10 | 16 |

## 3. Lockups

| Lockup | Construction |
|---|---|
| **Primary horizontal** | mark at left; text starts 2.5u right of the feet. Wordmark cap height 2u, caps from y = 4u to 6u, so its baseline sits on the lower edge of the gold rule. Tagline cap height 0.8u, baseline on the A baseline (y = 9u). Height 11u |
| **Stacked** | mark centred over the wordmark. Wordmark cap height 1.2u, starts 2u below the stem end. Tagline cap height 0.5u, 1u below the wordmark, centred |
| **Monogram** | the 9u × 11u mark alone, transparent ground (Display and Small cuts) |
| **Avatar** | 16u square tile, Small cut centred: 3.5u side margins, 2.5u top and bottom. Dark (emerald tile) is the default; light (Cloud tile) is the alternate |
| **Favicon** | 32 and 16, emerald tile with Cloud mark and gold rule; one-colour versions without tile |
| **Wordmark-only** | ANURAG TYAGI, cap height 2u, no tagline (invoices, email signature) |

Variants of every lockup:

| Variant | Mark | Rule | Wordmark | Tagline | Ground |
|---|---|---|---|---|---|
| light | emerald | gold | emerald | emerald | Cloud |
| dark | Cloud | gold | Cloud | gold | emerald |
| pure black | `#000` | `#000` | `#000` | `#000` | any light |
| pure white | `#FFF` | `#FFF` | `#FFF` | `#FFF` | any dark |

## 4. Clear space and minimum sizes

- **Clear space:** X on all four sides, where X = the height of the T crossbar above the A baseline = **3.5u** (32% of the mark height). Nothing else enters that zone. The brand sheet says "height of the T crossbar"; I read that as its height above the baseline, because its thickness (0.5u) is too small to protect anything.
- **Minimum sizes:** lockups 120px wide (30 mm in print). Display monogram 64px. Small-cut monogram 24px (8 mm). Below 24px use the favicon files only. Never scale a lockup down to icon size.
- Do not recolour the rule, stretch, rotate, outline, or put the light variant on a ground darker than Cloud.

## 5. QC nits fixed in vector

| Nit from the brand sheet | Fix in this draft |
|---|---|
| A: gold brush crossbar too thin | solid gold rectangle, 0.5u (0.8u Small cut, 2–3px favicon) |
| A: gold tagline on ivory is 1.93:1 | tagline is emerald on light grounds, gold only on dark (5.45:1) |
| C: thin line-work, stars | spec'd below: no stars, ring and letter strokes ≥ 1u. Not drawn yet |
| B: brackets busy at small sizes | spec'd below: avatar drops brackets under 64px. Not drawn yet |
| D: arch reads as AT only on second look | spec'd below: full lockup only, no monogram-only file. Not drawn yet |

## 6. QC results (renders in `draft/qc/`, contact sheets `sheet-*.png`)

Each SVG was rendered at 16, 32 and 256px on its longest side, in colour and in pure black and pure white. Judged by eye from the contact sheets (16px shown ×8, 32px ×4).

| Asset | 16px | 32px | 256px | 1-colour (black / white) |
|---|---|---|---|---|
| Favicon 16 (tile) | Pass. A, stem and gold rule separate; counter is 2px | Pass | Pass | Pass. Counter stays open, T overhang clear |
| Favicon 32 (tile) | Pass, but use the 16 file at 16 | Pass | Pass | Pass |
| Monogram, Small cut | Usable on dark, black, white. Marginal on light: the gold rule is faint | Pass | Pass | Pass |
| Monogram, Display cut | Fail. 1px strokes blur | Marginal on light, pass on dark | Pass | Pass at 32 and up |
| Avatar (dark tile) | Marginal. Mark is only 9px wide; use the favicon | Pass | Pass | n/a |
| Avatar (light tile) | Fail. Rule too faint | Marginal | Pass | n/a |
| Primary horizontal | Fail. By design, minimum is 120px | Fail. Mark reads, text does not | Pass. Name legible, tagline just legible | Pass at 256 |
| Stacked | Fail. By design | Fail. Mark reads, text does not | Pass | Pass at 256 |
| Wordmark-only | Fail. By design | Fail | Pass | Pass at 256 |

Open issues, stated plainly:
1. **Gold rule on Cloud is 1.93:1.** On light grounds the T's crossbar is the weakest part of the mark. It is fine at 64px and up, faint below. Small sizes should use the dark tile. If Anurag wants the light version to work small, the rule has to go emerald on light grounds (a token decision, his call).
2. **Silhouette.** At favicon size the mark can read as an arrow or a fir tree before it reads as AT. The concept PNG has the same property. A trademark-similarity check has not been done yet and is needed before finals.
3. Wordmark and tagline tracking and the horizontal lockup proportions are a first pass and want an optical review at final.

## 7. Files

- `draft/svg/at-primary-horizontal-{light,dark,black,white}.svg`
- `draft/svg/at-stacked-{light,dark,black,white}.svg`
- `draft/svg/at-monogram-{light,dark,black,white}.svg` (Display cut)
- `draft/svg/at-monogram-small-{light,dark,black,white}.svg` (Small cut)
- `draft/svg/at-avatar-{dark,light}.svg`
- `draft/svg/at-favicon-32.svg`, `at-favicon-16.svg`, plus `-black` and `-white` of each
- `draft/svg/at-wordmark-{light,dark,black,white}.svg`
- `draft/qc/<asset>-{16,32,256}.png` for every SVG, and `draft/qc/sheet-*.png` contact sheets
- `draft/tools/build.py`, `draft/tools/qc.py`

## 8. What changes if Anurag picks B, C or D

The file set, the variant matrix, the clear-space rule, the minimum sizes, the QC script and the wordmark pipeline stay. What changes:

| | B — Signal AT | C — Navy Seal AT | D — Cloud AT |
|---|---|---|---|
| Tokens | lime `#C6FF4A` on near-black `#0A0F0D`, white wordmark | navy `#0D2847`, seal gold `#D49B27`, ivory `#F7F3EC` | charcoal `#1A1814`, teal `#1C7E84`, Cloud `#F0EEE9` |
| Mark geometry | redrawn: heavy A with a chopped corner and stepped counter, slab T separated from the A by a diagonal channel of constant width, two corner brackets | redrawn: circular seal, double ring, A and T sharing the T's top bar | redrawn: round arch (A) of constant weight with a thin teal T inside it |
| Grid | square, about 12u, weight about 2u, channel 0.5u | circle, radius 12u; rings and letters at 1u minimum, drawn as filled shapes, not hairlines | 9u × 12u arch, weight 1.7u, T about 0.8u |
| QC fix carried into vector | **brackets dropped under 64px**: avatar and favicon use the AT alone, and the inner counter is simplified at 16 | **no stars; thicker line-work** so the seal holds at 32. At 16 the seal is replaced by the AT alone on a navy disc | **full lockup only**: no monogram, avatar or favicon file from the arch alone |
| Wordmark | bold grotesque, tagline FULL-STACK DEVELOPER in lime | serif caps, tagline WEB DEVELOPMENT STUDIO in gold on navy only | lowercase serif, tagline WEBSITES THAT SHIP in teal (4.15:1, so large sizes only) |
| Lockups | default ground is dark; light variant needs lime swapped for near-black (lime on white fails contrast) | stacked is primary; horizontal puts the seal left of the name | stacked and horizontal only |
| Favicon | AT alone, lime on near-black tile | AT alone on navy disc | needs a decision: a small-size mark would have to be borrowed from A or B |
| 1-colour | straightforward, the mark is already one colour | ring and letters knock out of a solid disc | arch and T merge into one colour; the T needs a gap from the arch to stay readable |
| Reuse from this draft | build and QC scripts, lockup layout code | same, plus the Newsreader wordmark | same, plus Newsreader (lowercase) |

In every case Concept A stays usable as the master if he keeps the brand sheet's "one system, four surfaces" plan; picking B, C or D as master only changes which mark gets the full set first.
