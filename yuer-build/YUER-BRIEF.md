# 育兒模組 build brief — P01–P15 + 3 top-level screens

Rebuild 18 Figma screens as **plain static HTML + CSS** in
`/Users/blee/src/FigmaReader/yuer-build/`. These are the 育兒模組 (parenting
module) screens from the 「04｜生BB之後 · BB＋媽媽」 section — new builds,
cropped at 4× from a 4× section export (css px = source px ÷ 4).

## Read first

1. `tools-build/TOOLS-BRIEF.md` — the validated recipe (OCR → measure →
   build → fonts → diff loop). Everything there applies.
2. `styles-yuer.css` (this directory) — the design system measured from the
   工具/batch screens of the SAME product (orange theme). Reuse its tokens;
   override inline where the P screens differ. **Do not edit it** (two
   workers share it) — put screen-specific values inline.
3. A finished reference of the same style:
   `../tools-build/reward-add-gift.html`.

## Inputs

- `yuer-build/manifest.json` — 18 rows: slug, file, title, css, scale 4, dir.
  P01–P15 are 390×900; 孕吐/育嬰首頁 390×900; 里程碑 390×1210.
- Sources: `yuer-build/source/yuermod-20261230/screens/*.png` (4×).
  Titles: P01 出生資料, P02 BB首頁, P03 飲奶記錄, P04 泵奶記錄, P05 媽媽產後記錄,
  P06 惡露記錄, P07 母乳庫存, P08 BB日曆, P09 預約與疫苗, P10 成長地圖,
  P11 第一次記錄, P12 每週一相, P13 身體成長, P14 健康記錄, P15 加固記錄.

## FAMILY STRATEGY

P01–P15 are one feature flow (baby-care records) — likely a master + data
variants. Prove it first: downscale all to 1×, compare pairwise; group the
near-identical ones; build ONE master to ≤6%, then clone-and-swap data for
its variants (each variant still measured against its OWN export). The 3
top-level screens (孕吐記錄, 育嬰首頁, 里程碑) are probably distinct — build
fresh, reusing the family's chrome.

## Commands

```bash
cd /Users/blee/src/FigmaReader
python3 -c "import sys; sys.path.insert(0,'scripts'); from pathlib import Path; from ocr_screen import run_ocr; ..."  # per TOOLS-BRIEF
python3 yuer-build/fetch_fonts.py --page <slug>    # AFTER every final text edit
python3 yuer-build/measure.py <slug>               # diff %; overlay in /tmp/figma-render/
```

Pages link: `styles-yuer.css` then `assets/fonts/<slug>-fonts.css` LAST.
Decorative gradient/glow backgrounds: crop from the export at 2× as the first
child `<img>` (see `reward-add-gift.html`).

## Rules

- You own ONLY your assigned slugs' files: `<slug>.html`,
  `assets/fonts/<slug>-*.{css,png}`, `analysis/**` for your slugs.
- Never edit: `manifest.json`, `measure.py`, `fetch_fonts.py`,
  `styles-yuer.css`, `source/**`, other workers' slugs, `tools-build/**`,
  `scripts/**`.
- Static HTML+CSS only — no JS, no CDN, no build step.

## Report

Per screen: final diff %, master/variant relationship, fonts used, anything
not reproduced. Under 40 lines.