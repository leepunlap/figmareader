# Building the v1new-20261231 batch — worker brief (family strategy)

You are rebuilding Figma screens as **plain static HTML + CSS** in
`/Users/blee/src/FigmaReader/v1new-build/`. These are NEW v1.0 screens
(姐姐日程 / 改善意見 / Tasks Day-1) — no existing twin page to copy.

## Read first

1. `tools-build/TOOLS-BRIEF.md` — the validated recipe (OCR → measure →
   build → fonts → diff loop). Everything there applies.
2. `tools-build/reward-exchange-gift-redeemed.html` + `styles-tools.css` —
   a reference implementation of the same artboard style.
3. `styles-v1.css` (in this directory) — the v1.0 design system measured
   earlier; reuse its tokens where they fit, override inline where they don't.

## Inputs

- `v1new-build/manifest.json` — every screen: `slug`, `file`, `title`
  (the Figma frame name = page `<title>`), `css` = [width, height] css px,
  **`scale`** (export factor — NOT always 4!), `dir` (source folder).
- Sources: `source/v1new-20261231/screens/` (姐姐日程 scale 4; 改善意見
  **scale 3**) and `source/tasks-20261231/screens/` (scale 4).

### Scale-3 frames (改善意見)

`run_ocr()` in `scripts/ocr_screen.py` assumes 4× sources. For the
feedback-* screens, first make a 4×-equivalent for OCR/preview only:

```python
from PIL import Image
im = Image.open(src); im.resize((im.width*4//3, im.height*4//3), Image.LANCZOS).save('/tmp/eq4.png')
```

Use `/tmp/eq4.png` for OCR and 1× previews. `measure.py` uses the ORIGINAL
file (its compare is scale-agnostic). css px = source px ÷ scale from the
manifest — never assume ÷4.

## THE FAMILY STRATEGY (this is the point of this batch)

Each family is one function rendered with different data:

- **sis-\*** (姐姐日程, 8 screens): one week-navigation screen with states
  (已加入 / 放假 / 小朋友紀錄) and week direction (上一週 / 下一週).
- **feedback-\*** (改善意見, 4 screens): one list screen (大家的意見) in 3
  states + one submit-form screen (提意見).
- **task-\*** (2 screens): independent Day-1 screens; build separately.

Method per family:

1. **Prove the variant relationship**: downscale every family export to 1×
   and compare each against the master (PIL, mean abs diff). Report which
   pairs are near-identical (data variants) vs genuinely different layouts.
2. **Build the master screen first** to ≤6% (full recipe).
3. **Clone the master page** for each variant and swap only the data
   (text, dates, state classes/colors) per the variant's own export and OCR.
4. **Measure every variant** against its OWN export — a variant that differs
   structurally from the master gets fixed like a fresh screen.

## Files you own

- `<slug>.html`, `assets/fonts/<slug>-fonts.css`,
  `assets/fonts/<slug>-*.png` (crops), `analysis/**` for YOUR slugs.
- **Never edit**: `manifest.json`, `measure.py`, `fetch_fonts.py`,
  `styles-v1.css`, another worker's slugs, `tools-build/**`, `scripts/**`.

## Commands

```bash
cd /Users/blee/src/FigmaReader
python3 -c "import sys; sys.path.insert(0,'scripts'); ..."   # OCR (see TOOLS-BRIEF)
python3 v1new-build/fetch_fonts.py --page <slug>             # after every text edit
python3 v1new-build/measure.py <slug>                        # diff %; overlay at
                                                             # /tmp/figma-render/<slug>-diff.png
```

Pages link: `styles-v1.css` then `assets/fonts/<slug>-fonts.css` LAST.
Decorative gradient/glow backgrounds: crop from the export at the RENDER
scale (2×) and place as the first child `<img>`, like the tools batch.

Special case: `task-03-day1-face` is 390×**2951.61** css — use
`height:2952px` with `overflow:hidden` on the artboard.

## Acceptance

`python3 v1new-build/measure.py <slug>` ≤ **6.00%** for every screen you
own. Static HTML+CSS only (no JS, no CDN, no build step). Only your files.

## Report

Per screen: final diff %, which master it was cloned from (or "fresh"),
fonts/weights used, anything not reproduced and why. Under 40 lines.