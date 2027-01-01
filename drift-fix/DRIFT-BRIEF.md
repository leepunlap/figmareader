# Drift-fix brief — bringing 18 over-budget screens under 6%

The 18 screens in `/Users/blee/src/FigmaReader/drift-fix/` are ALREADY BUILT
pages (pulled from the production workspace) whose pixel diff sits at 6.2–8.4%.
Your job: fix them below **6.00%** each, by measured iteration — not rebuilds.

## Setup (already done for you)

- `drift-fix/<slug>.html` + `assets/` + `styles-*.css` — a faithful copy of the
  production layout; every page's references resolve.
- `drift-fix/manifest.json` — slug, title, source (4× export), css [w,h].
- `python3 drift-fix/measure.py <slug>` — baseline + after-fix diff.
  Overlay: `/tmp/figma-render/<slug>-diff.png` (magenta = diff; tinted base ≠ diff).

## READ FIRST — the project's own field notes

`README.md` in the repo root, sections **"What the v1.0 pages taught us"**,
**"What the later passes taught us"**, **"What the third pass taught us"**.
They document the systematic defects found before (fullwidth punctuation
advance, one-size-per-block, 1–2px vertical drift, U+3000 ideographic spaces,
wide minus U+2212, stem-weight text-shadow) — several may still be live on
your screens.

## Method per screen

1. `python3 drift-fix/measure.py <slug>` — baseline.
2. Read the diff overlay; crop hot bands with PIL to see WHAT differs
   (text ghosting vs wrong box vs missing element).
3. Diagnose with the repo's measurement tools (all take a slug/path):
   - `scripts/advcheck.py`, `scripts/inkbox.py` — ink boxes, font sizes
   - `scripts/bandfit.py` / `shiftprobe.py` — best dx/dy per band
   - `scripts/orphan_classes.py` / `phantom_classes.py` — markup/CSS bugs
   - `scripts/sweep.py --region` — A/B a CSS override, keep only improvements
4. Apply the fix to the page (or its `assets/v1/<stem>.css` /
   `assets/lion/lion-NN*.css` for your screens). Re-measure. Keep every
   change only if the number drops.
5. Target ≤6.00%; the glyph-rasterisation floor is ~3.5–4.5% on dense text
   pages — do not chase below that.

## Rules

- **Never edit**: `manifest.json`, `measure.py`, `styles-v1.css`,
  `styles-lion.css`, `assets/fonts/fonts.css`, pages/assets belonging to
  another worker's slugs, `scripts/*`, `README.md`. If a shared file needs a
  change, say so in your report instead.
- No JavaScript may be added to any page.
- Fonts: pages link per-screen subsets (`assets/v1/<stem>-fonts.css`). If you
  change a page's TEXT, regenerate that subset (Google Fonts `text=` API,
  same pattern as `tools-build/fetch_fonts.py`) — a missing glyph silently
  falls back and wrecks the diff.

## Report

Per screen: before → after diff %, the 1–3 fixes that moved it, anything left
over 6% and why. Under 40 lines.