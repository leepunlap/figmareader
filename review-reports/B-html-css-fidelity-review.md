# Agent B — HTML/CSS Fidelity & Code-Architecture Review (Aimeee Figma → HTML/CSS)

**Scope.** Systematic code review of the HTML and CSS themselves across all **249 phone-screen pages** (`card_w.json` keys) and the shared stylesheets in the post-deploy snapshot `/Users/blee/src/FigmaReader/analysis/review-snapshot/site/`. Focus: tokens, layout/auto-layout architecture, semantics, components, fonts, real text, phantom/orphan CSS, bitmap text/icons, clipping/duplication, and cross-stylesheet ownership. Per-pixel OCR accuracy and content correctness are covered by Agent E and are cited only where needed to prove a code defect.

**Read-only compliance.** No site HTML/CSS/JS files were modified, no remote hosts touched. All scripts, parsed JSON, OCR binaries/cache, and rendered comparison PNGs were written only under `/tmp/review-B/`. This report is the only file written to the repository.

---

## 0. Methodology, evidence base, and what was *not* counted as a bug

Analyses were run over all 249 files, combining static parsing and runtime DOM measurements:

1. **Static HTML/CSS parsing (Python + `lxml.html`):** tags, classes, `<link>` order, `style=""` attributes, inline `<style>` blocks (separating `<style data-phone-frame="1">` from original page `<style>`), and linked CSS files (excluding base64 font CSS from layout counts).
2. **CSS rule ↔ DOM matching:** custom brace/comment-aware CSS parser preserving exact line numbers, expanding local `@import` rules and inline `<style>`, matched via `cssselect` XPath against the parsed DOM (cross-checked in headless Chrome via `CSSOM` and `querySelectorAll`).
3. **Headless Chrome runtime passes** (`--headless=new --allow-file-access-from-files --force-device-scale-factor=1`): loaded every one of the 249 pages in an iframe sized to its actual gallery iframe width × 844 px (matching `page-*.html`), awaited `document.fonts.ready`, and measured computed `position`/`display`/`color`/`font-family`, `Range` boxes on text nodes, `scrollWidth/Height` vs `clientWidth/Height`, `document.styleSheets` (including `CSSImportRule.styleSheet` and inline `<style>`), selector zero-match status, and `<img>` rendered rectangles.
4. **Font face inspection (`fontTools` + `brotli` installed only into `/tmp/review-B/pylib`):** decoded base64 WOFF2 subsets and inspected `cmap` glyph coverage and `unicode-range` descriptors.
5. **Bitmap OCR (macOS Vision via a compiled binary of `scripts/ocr.swift` in `/tmp`):** OCR'd all **183 distinct** PNGs used in large `<img>` elements (rendered `>200×50 px`). Where OCR missed low-contrast light-blue tab labels (e.g. `sis-botbar.png`), visual inspection of the PNG via `ReadMediaFile` was used to confirm baked text.
6. **Visual A/B verification:** rendered suspect pages inside exact-width 390/402 px iframes (and full-artboard captures) and placed them side-by-side with `figma_map_local.json` `local_png` Figma source images. This caught and rejected several false positives from naive detectors (listed below).

**Explicitly NOT flagged as bugs (per brief and verified context):**
- Gallery `pointer-events:none` on preview iframes in `site.css` (intentional wheel-bounce prevention).
- `<style data-phone-frame="1">`, inline `top: … !important`, and fixed bottom-bar rules from `scripts/apply_phone_frame.py` are treated as a **framing pattern with pros and cons**, not accidental syntax errors (Section 1.4).
- **Zero** pages have `<script>` tags (follows `WORKER-BRIEF.md` "no JavaScript" rule), and **all 249 pages contain real HTML text including CJK** (0 pages with `<5` text characters or with no CJK ideographs in HTML text). This is a genuine strength relative to pure image-tracing.
- Pure photographic crops and poster artwork inside large `<img>`s (e.g. pottery-class posters, `lion-01` event photos with graphic typography) are not treated as text-baking violations per se; Section 5 distinguishes poster/photo artwork from **UI chrome, navigation bars, filter chip rows, and data cards** baked into bitmaps.
- Raw phantom-class counts include large numbers of **benign variant/modal rules**: verified side-by-side that `sis-joined-next.html` (`.ev-bar` rules unused on a `0 項安排` empty day), `v1-competition-holiday.html` (`.comp__card` unused behind a holiday bottom-sheet modal, matching Figma), `v1-quota-exhausted-free.html` (45 unused cloned `.chat__*` rules behind a modal underlay), and `v1-svip-membership-monthly.html` (`.ms__bonus` optional card) are *not* missing visible elements. They are reported as CSS bloat/dead-rule debt, not missing content.
- Repeated `<a class="comp__tab">運動</a>` tabs on `v1-competition-1.html:37–43` (and siblings) and `✓✓✓` triple check SVGs in membership table cells were **verified in the Figma source PNGs** (Figma itself draws `全部 學術 運動 音樂 運動 運動` and `✓✓✓`) — faithful to source, not an HTML copy-paste duplication.
- `detail/` wrapper pages and font CSS availability were verified on disk and over HTTP: all 212 `href="detail/..."` links from gallery HTMLs resolve to the 200 files in `detail/` (0 missing), `detail/*.html` themselves have 0 broken local `link`/`img`/CSS `url()` references, `assets/tools/fonts.css` exists, and `assets/fonts/feedback-list-add-fonts.css` exists in snapshot and returns HTTP 200 on `https://aimeee.roadlogica.com/figma/`.

---

## Executive dashboard (all counts over the 249 screen set unless noted)

| Area | Metric | Result | Severity |
|---|---|---|---|
| Layout | HTML-namespace elements inside root with computed `position:absolute` / `fixed` | 10,957 (88.1%) / 231 (1.9%) = **11,188 / 12,443 (90.0%)** | High (architecture) |
| Layout | Pages where `>50%` / `>80%` of HTML elements are `absolute`/`fixed` | **242 / 220** of 249 | High |
| Layout | Pages applying universal `.v1 *` / `.yuer *` / `.tools * { position:absolute }` | **234 / 249** (177 `.v1 *`, 40 `.yuer *`, 17 `.tools *`) | High |
| Layout | Pages with any computed flex container / grid container | **96 / 249** (1,347 flex containers, 774 of them on 6 membership tables; median 0/page) and **6 / 249** (6 grid containers total) | High (auto-layout) |
| Inline CSS | `style=""` attributes: total, mean, median, p90, max | **4,094** total; mean **16.44**/page, median **3**, p90 **45**, max **121** (`task-03-day1-face.html`) | Medium |
| `!important` | Total `!important` across inline `style`, page `<style>`, shared & linked CSS | **4,048** — and **100% (4,048/4,048)** were injected by `apply_phone_frame.py`; **0** pre-existing `!important` anywhere | Medium |
| Text rigidity | `line-height:1` rules / `white-space:nowrap` / `scaleX` transforms | 841 rules on **153** pages; 1,024 occurrences on **162** pages; 33 scale-only declarations on **11** pages | High (reflow) |
| Colors | Distinct normalized hex values | **925** union (839 in page-owned sources, 140 in shared CSS); **128** distinct hex in `color`/`background-color` alone (non-shared) | High |
| Brand tokens | Official `tokens.css` (`--aim-*`) linked or referenced | **0** `--aim-*` references; **0** pages link `tokens.css`; `Figtree` **0** uses | High |
| Brand tokens | `#8A59B8` (grape) / `#241E2B` (ink) hex occurrences | **0** for grape (replaced by `#895AB7`/`#895AB6`); **0** for ink (replaced by `#000000` etc.) | Medium–High |
| Brand tokens | Root computed background = official cream `#FFF8F3` | **1 / 249** (`v1-notifications.html`); `#FFF8F4` on 127, `#FFF9F5` on 68 | Medium |
| CSS vars | Pages with **0** `var()` calls in page-owned CSS | **216 / 249** (86.7%); `styles-tools.css` has 0 custom properties | Medium |
| Typography | Fractional `font-size` px declarations (page-owned + inline) | **1,528 / 4,164 (36.7%)** on **141 / 249** pages; **497** distinct fractional values, **482 (97.0%) non-half-pixel** | High (pixel-fit) |
| Font loading | Pages with non-font stylesheet `<link>` after last `*-fonts.css` | **19 / 249** (11 Lion, 4 bank/tools, 4 component pages); **84 / 177** v1 pages have exact canonical 4-link sequence | Medium |
| Font loading | Duplicate identical subset `<link>` / ≥2 distinct `-fonts.css` links | **5** pages / **15** pages | Medium |
| Font loading | `unicode-range` present on loaded `@font-face` blocks | **0 of 4,246** directly linked `@font-face` instances → wholesale subset shadowing; **195** pages load ≥1 100%-shadowed font CSS file (~29.3 MiB redundant base64 CSS summed across pages) | Medium |
| Font loading | Elements whose first font stack family has **no `@font-face` on that page** | `Assistant` on **8** pages (226 text elements), `PingFang TC` (system-only, never bundled) on **14** pages (338 text elements), `Noto Sans TC Latin` on **1** page (7 elements) | Medium–High |
| Broken assets | Missing local `link`/`img`/`src`/`url()` targets in 249 pages | **2** CSS `url()` PNGs (404 on live too) referenced only by **unmatched** `.ms__bonus` rules (not fetched by browsers); 0 HTML `src`/`href` missing | Low (active) |
| Phantom/orphan | Original `phantom_classes.py` / `orphan_classes.py` adapted to 249 | **248** pages (2,107 class instances) / **98** pages (1,017 instances) — heavily inflated by tool blind spots (below) | Noisy raw signal |
| Missing elements | Verified missing `<img>` nav icons with unused PNGs still on disk | `v1-home-1.html` missing **4** icons (`.home1__nav1..4`) — visual A/B confirmed | High (1 screen, 4 elements) |
| Unpositioned abs | Absolute elements with no `left/top/right/bottom/inset` rule or inline style and non-trivial box | **205** elements across **52** pages (174 `<img>` on 41 pages, 31 text/inline elements) | High (subset of cases) |
| Bare `<img>` | `<img>` with **neither** `class` nor `style` (CSS expects wrapper classes) | **207** `<img>` on **60** pages (classless `<img>` overall: 358 on 101 pages) | Medium–High |
| Orphan classes | Markup classes never appearing in any selector rule (incl. `<style>` and `@import`) | **76** pages, **211** class instances (many are harmless secondary hooks paired with `v1__*`) | Low–Medium |
| Duplicate labels | Visible text nodes overlapping an identical visible string >50% | **1** page (`v73-activity-11.html`), **2** label pairs — visual A/B confirmed double-struck text | Medium |
| Clipping | All roots `overflow:hidden`; **text nodes ≥95% outside root artboard** (invisible) | **12** text nodes on **8** pages completely/near-completely clipped by root | High |
| Clipping | Non-root `overflow:hidden` text containers with scroll overflow >3px / text clipped >15% by non-root ancestor | 12 containers on **6** pages (scroll overflow); **4** text runs on **2** pages with >50% text width cut off (visually confirmed) | Medium–High |
| Heights | Root inline height ≠ manifest `figma_map_local` `css` height | **234 / 249** (all with `height: … !important` from framing); pre-existing vs framing delta separated in §6.3 | Medium |
| Bitmap UI | Large `<img>` rendered `>200×50 px` / pages with ≥1 | **204** instances (183 distinct PNGs) on **113 / 249** pages | Mixed (photos vs UI) |
| Bitmap UI | Pages with `<img>` large bitmaps containing baked OCR text and **no overlapping HTML text** | **38** instances on **23** pages (mix of posters/photos and pure UI bars/cards) | Medium–High |
| Pure bitmap nav | Bottom nav bar baked as one PNG with Chinese tab labels and **0** HTML labels | **6** `sis-*` pages (`sis-botbar.png`); plus pure-baked chip row, data cards & grids on `yuer-milestones` (4) and `yuer-babyhome` (3 incl. CTA banner) | High |
| Icons | Pages with inline `<svg>` / pages with small (≤64×64) bitmap `<img>` icons | **218 / 249** pages (1,369 `<svg>` total); **106 / 249** pages (350 small bitmap `<img>`s); 96 pages mix both; 10 pages use bitmap icons with 0 inline SVG | Medium |
| Semantics | `<button>` elements total vs `<div>` total; `<a>` without `href` | `<button>` **13** vs `<div>` **5,148**; 113 CTA/btn-classed elements are `<div>` vs 12 `<button>`; **71 / 91** `<a>` lack `href`, 19 `href="#"` | Medium (a11y) |
| Asset hygiene | PNG files in `site/` (excl. `detail/`) never referenced by any HTML/CSS / PNGs in `assets/fonts/` | **160 / 993 (16.1%)** orphan PNGs (36 icon-ish names incl. `home-1-nav1..4.png`); **107** non-font PNGs stored in `assets/fonts/` | Low–Medium |
| Shared CSS | Pages linking >1 shared screen stylesheet | **0 / 249** (clean partition) — cross-family `.card`/`.chip` collisions are **latent**, not active | Low (latent) |
| Dead CSS | `yuer-frame.css` (comment: *"Linked last in each yuer-*.html page"*) actually linked by | **0** pages — stale unlinked stylesheet shipped on site | Low |
| Local `@import` | Per-page CSS files chaining base CSS via local `@import` | **17** files (`school.css` ×7, `bank-01-balance.css` ×6, `calendar-all.css` ×4) | Low–Medium |

---

## 1. Layout architecture: absolute artboard coordinates vs Figma auto-layout

### 1.1 Quantified positioning architecture — Severity: High (architectural)

Across the **12,443 HTML-namespace elements** inside artboard roots (measured in Chrome at gallery iframe widths):

| Computed `position` | Element count | Share |
|---|---|---|
| `absolute` | 10,957 | **88.1%** |
| `fixed` (after phone-frame pinning) | 231 | **1.9%** |
| `relative` | 349 | **2.8%** |
| `static` | 906 | **7.3%** |

- **242 / 249 pages** position `>50%` of their HTML elements `absolute`/`fixed`; **220 / 249** position `>80%` that way. Only **7.3%** of elements participate in normal CSS flow (`static`).
- **234 / 249 pages** enforce this via a universal selector rule rather than per-component classes: `.v1 * { position: absolute; box-sizing: border-box; }` (`styles-v1.css:81`, 177 pages), `.yuer * { position: absolute; box-sizing: border-box; }` (`styles-yuer.css`, 40 pages), and `.tools * { position: absolute; }` (`styles-tools.css:18`, 17 pages). The remaining 15 pages (11 `lion-*`, 4 Tasks `home`/`list-*`) use named-class `position:absolute` rules (e.g. `.statusbar`, `.hero__back` in `styles-lion.css`/`styles.css`) — a cleaner pattern because wrappers don't turn every child tag into an out-of-flow box.
- **Flow layout is marginal:** computed flex containers exist on only **96 / 249 pages**, and 774 of the 1,347 total flex containers sit on just **6** membership comparison-table screens (129 each). Excluding those 6 screens, there are only 573 flex containers across the other 90 flex-using pages (median flex containers per screen across all 249 = **0**). Computed CSS grid exists on **6 / 249 pages with 6 grid containers total**. Inline `display:flex` or `display:grid` appears **0 times** across all 4,094 inline `style=""` attributes. Even repeated rows/columns/chips that Figma lays out with auto-layout (`layoutMode: HORIZONTAL/VERTICAL`, gap, padding) are reconstructed as absolutely positioned siblings with explicit `left`/`top`.

**What this means (design intent):** Figma frames with auto-layout express *relationships* (row gap, card padding, alignment, hug/fill sizing). Here relationships are flattened into screen-space (x, y) coordinates. In fairness, README and `WORKER-BRIEF.md:244–246` explicitly prescribed `.v1 * { position:absolute }` as "the same construction as the Figma frames, so it scales and prints predictably" — but Figma *artboards without auto-layout* are absolute frames, whereas Figma *components and rows with auto-layout* are not. Treating every frame as a non-auto-layout artboard reproduces pixels at one text length and one font metric, not component structure.

### 1.2 Inline `style` attributes, `!important` and the phone-frame script's footprint

- **Inline `style=""` attributes:** **4,094 total** across 249 pages (all 249 have at least 1): mean **16.44**/page, median **3**, p25 **2**, p75 **25**, p90 **45**, p95 **57**, max **121** (`task-03-day1-face.html`), then `v1-container-2.html` (109) and `v1-school-custom-filter.html` (102). Numeric inline `left: …px` appears on **96 pages** (2,892 declarations) and inline `top: …px` on **121 pages** (3,262 declarations — note many inline `top` values are the phone-frame override, while `left` is predominantly original generator output). Only **3** inline `position:absolute` declarations exist because universal `.x *` rules supply positioning.
- **`!important` attribution — exact decomposition:** Across inline `style` attributes (**2,554** `!important`), non-phone-frame page `<style>` (**0**), `<style data-phone-frame="1">` blocks (**1,494** = 6 × 249), all 7 shared CSS files (**0**), and all linked per-page/font CSS files (**0**), the total is **4,048 `!important` — and every single one originates from `scripts/apply_phone_frame.py`**. Breakdown of the 2,554 inline `!important`:
  - `top: … !important`: **1,411** = **1,210** numeric px shifts + **201** `top: auto !important` on pinned bottom-bar members.
  - `height: … !important`: **295** = **249** artboard root heights + **46** inner top-band heights extended by island-shift `delta`.
  - `background-color: rgb(…) !important` on `<body>`: **245** (the other 4 pages had no opaque root `backgroundColor` so `apply_phone_frame` skipped body bg).
  - `position: fixed !important`, `bottom: … !important`, `z-index: … !important`: **201 each** (all on the 31 pages with pinned bottom bars; `z-index !important` values are exclusively `54` (16 bg bars) and `55` (185 items)).
  - Plus **30** injected `aria-hidden="true"` fixed `<div>` plates across **15 pages** (white 82px bottom bar backing plate `z-index:54` and black 120×5px home-indicator pill `z-index:56`, `scripts/apply_phone_frame.py:508–513` / inline markup e.g. `sis-week-01.html:44`).

This means **`!important` bloat is 100% post-processor generated, not worker-authored** — important not to blame per-page workers for it — but baking it into inline styles on every page makes the shipped HTML hard to tune without re-running the script.

### 1.3 Concrete pixel-hardcoded layout examples (file + line)

1. **Weekday columns as 14 individually placed boxes (`sis-week-01.html`):**
   - `sis-week-01.html:71–77`: `<div class="dow" style="left: 35.5px; …">一</div>` through `left: 324.5px` — steps are **48, 48, 48, 50, 47, 48 px** (uneven pixel-nudged positions, not a `7 × 48px` or `space-between` row).
   - `sis-week-01.html:78–84`: the seven date numbers (`28`…`3`) repeat the exact same 7 `left` values with `top: 231px !important` instead of grouping day-cell + number into a column or CSS grid row. Same pattern in `sis-week-next.html`, `sis-week-prev.html`, `sis-joined-next.html`, `sis-joined-prev.html`, `sis-week-03-joined.html`.
   - `sis-week-01.html:14, 55–58`: `.tab { top:79px; width:90px; … }` combined with inline `left: 16px; 99px; 179px; 273px` → the 90px-wide boxes **overlap horizontally by 7px, 10px, and −6px/gap** (16+90=106 > next left 99). Glyphs don't collide only because `text-align:center` centers each label inside its oversized box. Also `.ev` card children use hardcoded inner offsets (`styles` at `sis-week-01.html:28–33`: `.ev-bar { left:11px; top:12px; width:4px; height:50px }`, `.ev-title { left:96px; top:19px }`) inside cards positioned at `top:330px` and `top:419px` (`sis-week-01.html:89, 96`).
2. **Filter tab row via `:nth-child` hardcoded `left` and Figma's repeated label text (`v1-competition-1.html`):**
   - `v1-competition-1.html:37–43` (`<nav class="comp__tabs">`): six `<a>` children with no per-index class except `comp__tab--on` on the 4th (`音樂`, `:41`) — labels `全部, 學術, 運動, 音樂, 運動, 運動` (repeated `運動` matches Figma's own source image, not a DOM bug).
   - Positioned by `assets/v1/competition.css:114–119` `.comp__tab:nth-child(1) { left:76.25px }` … `:nth-child(6) { left:376.5px }` — steps `60.75, 59.5, 60.25, 59.75, 60` px. The 6th tab starts at `left:376.5` on a 402px artboard and its text extends to **x=418.3** (Chrome `Range` box), i.e. **16px past the right artboard edge**, clipped by `.v1 { overflow:hidden }`.
3. **Page-level `left`/`top` written onto children of positioned cards (coordinate-space mix-up) — high-impact subclass:**
   - `v73-competition-03.html:39` `<p class="c-item c-item--1-1">小學組 – 普通話朗誦</p>` sits inside positioned `<div class="card card--1">` (card left ≈29px), but its rule `assets/v1/v73-competition-03.css:153` sets **`left: 106.90px`** (page-space x) and `font-size: 17.18px` (inflated from a ~13px-looking label). Rendered inside the card, its box starts at x=137.1 and ends at x=291.5, overlapping the `×3` quantity label `.c-qty--1-1` (`v73-competition-03.css:154`, rendered at x=259.25) by **32px**. Side-by-side render confirms `普通話朗誦` and `×3` visibly collide while Figma has clean separation (`小學組 – 普通話朗誦  ×3`). Root `.v1-my-competition-completed` (`v73-competition-03.html:18`) is reused across cloned pages.
   - 38 pages / 118 elements in Chrome exceed their nearest non-root positioned parent box by >12px on at least 30% of the child dimension (indicator metric — some badges intentionally protrude from cards, but the examples above show systematic page-vs-parent coordinate confusion).

### 1.4 Why absolute pixel positioning breaks dynamic text, localization, scaling and reflow

- **Dynamic text / localization:** Any label longer by even 10–20% (Cantonese ↔ Traditional Chinese full form, user name length, larger numbers) overlaps its absolute neighbor because nothing pushes siblings along. Verified collision (`v73-competition-03` `c-item` vs `c-qty`) happens **already with static strings**; adding localization or live data makes collisions routine. Fixed `line-height:1` (**841 rules on 153 pages**) plus `white-space:nowrap` (**1,024 occurrences on 162 pages**) and `white-space:pre` (**92 on 22 pages**) prevent wrapping and force overflow instead of growth.
- **Accessibility text scaling (pinch/OS font-size):** With `line-height:1`, fixed `px` heights, `overflow:hidden` on **249/249 roots**, and absolute siblings spaced 12–16px apart, a 120–150% text-size increase causes immediate overlap and silent clipping (examples in §6.2). `<p class="time">9:41</p>` and `<p class="cta-t">` show even static text gets clipped today.
- **Reflow / multi-device width:** Artboards are fixed to `width: 375/390/402px` with absolute children. Nothing adapts to wider phones (360px Android or 430px Pro Max); horizontal chip rows that visually bleed off the right edge in Figma (e.g. `.comp__tab` or `.paf__pill` at x=432 on a 390px artboard) cannot be scrolled because children are absolutely positioned inside a non-scrolling `overflow:hidden` root rather than inside an `overflow-x:auto` flex container.

### 1.5 Fair evaluation of the `apply_phone_frame.py` design pattern (pros & cons)

**Pros (real problems solved for gallery phone mockups):**
- Uniform `delta` translation preserves relative vertical gaps of shifted content rather than nudging elements independently.
- Top solid/gradient background bands keep `top:0` and extend height by `delta` so shifting headers down by ~25px leaves no cream gap under the Dynamic Island.
- Pinning bottom tab bars (`position:fixed; bottom:…`) keeps navigation visible inside an 844px gallery iframe on artboards whose Figma height is 900–2207px (e.g. `sis-joined-next.html` Figma artboard is 900px tall and its tab bar would otherwise fall partly below the fold; in the 844px gallery iframe the full bar renders cleanly at the bottom — verified side-by-side).
- Matching `<body>` background color to the artboard avoids dark `#101014` peeking at rounded corners on 245 pages.

**Cons / measurable side effects (trade-offs to acknowledge, not syntax bugs):**
- **Specificity lock-in:** inline `top: … !important` on 1,210 elements and `height: … !important` on 249 roots override per-page class rules (`styles-v1.css`, per-page `.css`). A future designer editing `.hd-title { top: 32px }` sees **no effect** because inline `style="top: 57px !important"` wins.
- **Height inflation and clamping:** formula `newH = (H + delta > 844 || footEls.size > 0) ? max(844, H + delta + reserve) : 844` (`reserve` = 100px with bottom bar, else 24px) forces root heights off manifest values (§6.3) and stretches pages taller than Figma. On 9 pages with `delta > 0` (6 pages at +25px, 2 at +31px, 1 at +29px — mostly `sis-*` and `yuer`), all page content is pushed down 25–31px relative to the Figma export to clear an island that is only a gallery mockup overlay (`page-*.html` renders `.phone__island`).
- **Fixed-bar vs tall artboard mismatch:** fixing bars to an 844px viewport moves them up relative to Figma coordinates on artboards >844px and can overlay bottom-anchored cards at scroll position 0 (e.g. `yuer-babyhome.html:28` `<img src="…yuer-babyhome-next.png">` at `top:784px` height 69px has fixed bottom-tab labels overlapping its box in the 844px viewport; `v1-home-1` bubble/mascot sits partially below the fixed bar band in tall viewports).
- **Viewport/width metadata mismatches:** `card_w.json` (input to `apply_phone_frame.py`) disagrees with actual gallery `.phone__screen`/iframe widths on **3 pages**: `v1-competition-empty-state.html` and `v1-play-empty-state.html` have `card_w=375` vs gallery 402 (artboard root width is 402), `v1-product-error-delisted.html` has `card_w=392` vs gallery 402. Separately, `lion-01.html` has a **390px-wide `.lion` root inside a 402px gallery iframe** (`page-lion.html` `.phone__screen` width 402, iframe width 402; `card_w` 402), leaving a 12px-wide cream strip on the right inside the phone bezel (computed `rootLeft=0, rootW=390` in a 402px iframe). Also 4 tiny Figma component-sized artboards (`figma_map_local` `css` heights **54, 161, 496, 499** px) and 6 screens of 801–837px height are forced up to a minimum of 844px by the phone-frame clamp (e.g. `v1-status-bar-iphone.html` 54→844, `v1-frame-1618870151.html` 161→844, `v1-img-1142-1.html` 496→844, `v1-container.html` 499→844, `v1-container-2.html` 837→844).
- **Non-idempotency risk:** re-running `apply_phone_frame.py` on already-framed HTML would compound shifts and heights (the inline edits are absolute snapshot writes from measured pre-edit rects). The build pipeline should always run framing from clean pre-frame sources and store `delta`/original root height in `data-*` attributes rather than destroying original inline `top` values.

---

## 2. Design tokens and color discipline

### 2.1 Color inventory and official brand token alignment

Extracting all 3/6-digit hex values (normalized to lowercase 6-digit, comments stripped):
- **925 distinct hex values** across the union of the 7 shared CSS files and page-owned sources (page `<style>`, inline `style`, linked non-font per-page CSS): **839 distinct** in page-owned sources alone and **140 distinct** in shared stylesheets alone.
- In non-shared CSS `color:` and `background-color:` property declarations alone (strict `;`-split parsing, 2,442 declarations of which 2,260 use hex), there are **128 distinct hex colors**.

Comparison against `/Users/blee/src/aimeee-prototype-source-20260907/brand/tokens.css` and `DESIGN-SYSTEM.md`:

| Official token | Official hex | Occurrences in built code | Near-neighbors actually used (non-shared refs / pages, plus shared refs) |
|---|---|---|---|
| `--aim-orange` | `#FE884A` | **46** non-shared refs (27 pages) + 7 shared | **`#FF884A` 253 non-shared (75 pages)** + 1 shared (`styles-lion.css:11 --orange`); `#FE884B` **12** non-shared (12 pages) + 1 shared (`styles-tools.css:26`); `#FF884B` 1; cluster of fitted stops `#FE874B` (19), `#FE824F` (14), `#FE7E53` (11), `#FE8051` (21) etc. |
| `--aim-pompelmo` | `#FF6666` | **73** non-shared (41 pages) + 2 shared | `#FE6666` 3 non-shared + **5 shared** (`styles-yuer.css:49 --head-b`, `--btn-b`); `#FF6865` **25 non-shared (17 pages)** + 1 shared; `#FF6D60` 17, `#FF6A63` 11, etc. |
| `--aim-grape` | `#8A59B8` | **0** non-shared, **0** shared (never used!) | **`#895AB7` 97 non-shared (28 pages) + 5 shared** (`styles-yuer.css:50 --head-c`, `styles.css` `--purple`, `yuer-frame.css` gradient); `#895AB6` 9 non-shared (9 pages); `#895AB6/#895AB7` are baked into multiple shared gradients |
| `--aim-bg` (cream) | `#FFF8F3` | Computed root background on **1 / 249** pages (`v1-notifications.html`); only 1 hex ref outside shared | **`#FFF8F4`** on **127** roots (`styles-v1.css:32 --bg` and `styles-lion.css` `--bg`); **`#FFF9F5`** on **68** roots (`styles-yuer.css:40`, `styles-tools.css:16`, `yuer-frame.css`); bluish near-white **`#FBFDFF`** on **16** roots; `#FFFFFF` on 14; `#FFF9F4` on 6 (`styles.css` `--bg`) |
| `--aim-surface` | `#FFFFFF` | 948 hex occurrences in page-owned sources (54+ pages) | Pure white dominates surfaces — aligned |
| `--aim-ink` (brand ink) | `#241E2B` | **0** non-shared, **0** shared | **`#000000`** **1,274** non-shared hex refs on **161 pages** (+10 shared hex; `styles-v1.css:38 --ink` and `styles-lion.css:14 --ink`); `#222222` (59 refs), `#271F22` (42 refs), `#29262D` (38 refs), `#1B1B1D` (15), `#262229` (8) |
| `--aim-font-sans` | `Figtree`, `Noto Sans TC` | `Figtree`: **0** element font-family stacks, **0** `@font-face` | See §3.1 |

**Important fairness nuance on `#FF884A` vs `#FE884A` and `#000` vs `#241E2B`:**
- `README.md:262–264` and `WORKER-BRIEF.md:209` explicitly chose **pure black `#000000`** because the v1/Lion 4x Figma exports sampled black text, and `styles-lion.css:11` documents `--orange: #ff884a` as a *measured token from the 4x export*. So `#FF884A` and `#000` are largely **faithful samples of what is in the Figma file**, while `#FE884A`, `#8A59B8`, `#241E2B` are **brand-guideline tokens from a later/external brand PDF**. That is a *design-source discrepancy* (Figma file tokens vs brand guideline tokens) as much as a coding bug. However:
  - Having **`styles-lion.css` (`--orange: #ff884a`), `styles-tools.css` (`#FE884B` in gradient at line 26) and page inline hexes (`#fe884a`)** disagree on the same brand gradient stops shows tokens were re-sampled per family and per screen instead of unified. Within `styles-yuer.css` itself, gradient stops use `#fe884a` while `--orange` is `#e6532f` (`styles-yuer.css:46`) — three different "oranges" with different semantics.
  - Official grape `#8A59B8` being **0%** adopted while `#895AB7` is hardcoded into **shared stylesheets** (`styles-yuer.css:50`, `styles.css` `--purple`, `yuer-frame.css` gradient) means off-brand purple is structurally embedded, not just per-screen drift.
  - **Near-1-bit variants** within 1 RGB unit (`#FE884A` vs `#FF884A` vs `#FE884B` vs `#FF884B`; `#FF6666` vs `#FE6666`; `#8A59B8` vs `#895AB7`/`#895AB6`) are invisible differences introduced by per-pixel sampling rather than referencing a palette token.
  - **Pixel-curve-fitted gradient stops** are a different matter from sampled flat fills: fitted 2D/linear gradients and shadows contain dozens of intermediate hexes within RGB distance 14 of `#FF884A` (67 orange-ish values in the greedy cluster; 49 coral-ish variants near `#FF6666`), explaining much of the **925** distinct hex count. Root cream backgrounds alone span 4 near-identical warm creams (`#fff8f4` 127, `#fff9f5` 68, `#fff9f4` 6, `#fff8f3` 1) plus bluish `#fbfdff` (16).

### 2.2 CSS custom property usage — tokens defined but bypassed

- **`--aim-*` official tokens:** **0** references to `--aim-*` in all shared CSS and all 249 HTML pages; **0** pages link `tokens.css`. The site does not implement the brand design-token layer at all.
- **Local per-family `:root` tokens exist but are underused even by their own stylesheets:**
  - `styles-v1.css:31–46` defines **14** custom properties and uses `var()` only **17** times in the whole 304-line file (`--ink:#000`, `--bg:#fff8f4` etc. are often bypassed by literal hex rules in the same file).
  - `styles-tools.css` defines **0** custom properties and calls `var()` **0** times — 23 distinct hardcoded hex colors across 89 lines (e.g. `.card` `#fff` at `styles-tools.css:52`, `.chip` `#FBF0E3` at line 65).
  - `styles-lion.css` has 16 custom properties / 17 `var()` refs; `styles-yuer.css` 22 / 34; `styles.css` 23 / 42.
- **Page-owned CSS:** **216 / 249 pages (86.7%) use zero `var()` calls** in their own `<style>` and linked per-page CSS (median 0, mean 1.13 per page, sum ~282 references including shared var names). Inline `style=""` attributes contain **0** `var()` references — all inline colors are raw hex or `rgb()` literals. Token-based brand re-theming would require rewriting thousands of hardcoded values across per-page CSS and inline styles.

### 2.3 Cross-family token-name collisions (semantic mismatch)

The four shared token-bearing stylesheets use identical custom-property names for different values:

| Custom property | `styles-v1.css` | `styles-lion.css` | `styles-yuer.css` | `styles.css` (Tasks) |
|---|---|---|---|---|
| `--bg` | `#fff8f4` (`:32`) | `#fff8f4` | `#fff9f5` (`:40`) | `#fff9f4` |
| `--ink` | `#000000` (`:38`) | `#000000` (`:14`) | `#222222` | `#29262d` |
| `--orange` | *(not defined — `--accent` is `#ff6666`)* | `#ff884a` (`:11`) | `#e6532f` (`:46`, burnt red-orange!) | `#ef8a64` |

Today **0 pages link more than one shared stylesheet**, so these don't collide in the browser right now — but the names pretend to be shared semantics while encoding per-artboard samples.

### 2.4 Border radii distribution

From non-shared CSS `border-radius` declarations (clean `;` splitting):
- Top values: `50%` (**122**, circles), `16px` (**97**), `12px` (**76**), `3px` (**74**), `24px` (**58**), `20px` (**55**), `30px 30px 0 0` (**30**), `14px` (**30**), `32px 32px 0 0` (**26**), `22px` (**25**), `4px` (**24**), `28px 28px 0 0` (**22**), `2.5px` (**22**).
- **Computed half-height pill radii to 3 decimals instead of pill tokens:** `.c-btn { border-radius: 19.375px }` on a 38.75px-tall button (`assets/v1/v73-competition-03.css:111–112`), `.capsule { border-radius: 15.5px }` on a 31px pill (`assets/v1/my-stars-1.css:52`), `styles-tools.css:73` `border-radius: 23px` on a 46px stepper (`:73`) — half-height values are fine visually but fractional ones (`19.375px`) reveal script-derived geometry, not `--aim-radius-pill: 9999px`.
- **Fractional single-value `px` radii:** **42 distinct** fractional px radius values (e.g. `19.375px` ×10 rules, `11.25px` ×10, `16.9px` ×7, `10.4px` ×7, `11.875px`, `18.625px`, `12.875px`) across **65 / 249 pages**. Official radius tokens are 8/12/16/24/32px; fractional values track sampled border boxes.

---

## 3. Typography and font-loading discipline

### 3.1 Font families — custom-fit families, system-font dependencies, unloaded stacks

**Computed first font-family in the stack** (`getComputedStyle(el).fontFamily` first name on direct-text elements, 6,892 elements measured inside gallery-width iframes; note this is the *specified* stack head, not proof the font binary loaded — unloaded faces are checked separately below):

| First font-family in stack | Text elements | Pages | Bundled via `@font-face` on those pages? |
|---|---|---|---|
| `Noto Sans TC` | 3,015 | 165 | Yes (subset WOFF2 base64) |
| `Arimo` | 941 | 95 | Yes on pages checked |
| `Noto Sans TC Latin` | 918 | 28 | Yes on 27 pages; **missing on `v1-frame-1618870151.html`** (7 elements fall back to next stack font) |
| `Poppins` | 891 | 117 | Yes (shared/subset Poppins faces) |
| `Assistant` | 556 | 30 | Loaded on 22 pages; **NOT loaded on 8 pages (226 text elements)** — see below |
| `PingFang TC` | 338 | 14 | **No — system-only font, 0 `@font-face` anywhere in site CSS** |
| `Lion CJK` | 144 | 4 | Yes (`*-cjklight.css` or `lion-06.css` faces) |
| `Helvetica Neue` | 74 | 4 | System-only (macOS), not bundled |
| `Caveat Brush` | 9 | 9 | Yes (`fonts-*.css` group subsets) |
| `Times New Roman` | 6 | 2 (`lion-01.html`, `lion-02.html`) | System-only serif — metric-squeeze outlier on a grotesque/Poppins design |

**Findings:**
1. **Official brand font `Figtree` is completely absent** (0 element stacks, 0 `@font-face`), even though `tokens.css:72` specifies `Figtree` first for `--aim-font-sans`. Built families are the raster-matched substitutes documented in README (`Noto Sans TC`, `Arimo`, `Poppins`, plus `Assistant`, `Noto Sans TC Latin`, `Lion CJK` — 6+ competing Latin stacks).
2. **`Assistant` missing on 8 pages despite shared CSS assuming it — Severity: Medium (font design intent broken):**
   - `styles-yuer.css:72–76` sets `body { font-family: "Assistant", "Noto Sans TC", ... }` with an explicit design comment (`:73–75`): *"Assistant carries the Latin/digits … Noto Sans TC carries the CJK. Assistant has no CJK glyphs, so the browser falls through per character."*
   - `yuer-p01.html` through `yuer-p08.html` link only `styles-yuer.css` and a per-page subset such as `assets/fonts/yuer-p01-fonts.css` (`yuer-p01.html:7–8`). Inspection of `yuer-p01-fonts.css` shows it contains **only 3 `@font-face` rules for `Noto Sans TC`** — no `Assistant` face. Consequently 226 text elements across `yuer-p01`–`yuer-p08` (e.g. 54 on `yuer-p08`, 31 on `yuer-p02`) fall through to Noto Sans TC for Latin letters and digits, rendering widths different from the design's Assistant Latin.
3. **System PingFang TC used directly on 338 text elements across 14 pages** (`v73-activity-02` 79 elements, `v73-activity-06` 75, `v73-mine-03` 43, plus `yuer-babyhome`, `yuer-milestones`, `yuer-p09` etc.). On macOS these render in PingFang while the rest of the page uses embedded Noto Sans TC — visible mixed CJK typeface — and on non-Apple OSes PingFang is absent so widths shift unpredictably.
4. **Font-family fallback typo in `styles-tools.css:7`:** `font-family: 'Noto Sans TC', 'PingF TC', sans-serif;` — **`'PingF TC'` is misspelled** (should be `'PingFang TC'`). Chrome confirms computed stacks on `.tools` elements like `.cta` carry `"PingF TC"`. Harmless only while Noto Sans TC covers the glyph; broken second-choice fallback (and same typo pattern also noted in inline stacks).

### 3.2 Font weights, fractional font sizes, and metric-squeezing

- **Font weights are mostly standard integers** (good): in non-shared CSS rules, weights are `400` (894), `700` (811), `500` (359), `600` (251), `300` (5), `800` (4), and **`350` (2)**. Inline weights are `700` (333), `600` (216), `500` (143), `400` (81), `300` (30). Pages using weight `300` do load `weight:300` `@font-face` rules (0 pages missing a 300 face). No `font-weight:590` exists anywhere in built CSS (checked — 0 occurrences).
- **Unsupported weight `350`:** `assets/lion/lion-06.css:511` `.od--09 .od__bullet { font-weight: 350; }`. Both pages linking `lion-06.css` (`lion-06` and `lion-09`) load only `Noto Sans` faces of weights **400, 600, 700** (`0` `@font-face` blocks at weight 350 exist anywhere on site). Browsers therefore substitute weight 400 — the 350 adjustment has no effect and just obscures intent.
- **Fractional `font-size` values — strong signature of pixel-fit over type scale (Severity: High for design-intent fidelity):**
  - Across page-owned `<style>`, inline `style` `font-size` and linked non-font per-page CSS, there are **4,164 px font-size declarations**, of which **1,528 (36.7%) are non-integer (fractional)** on **141 / 249 pages**.
  - These 1,528 declarations use **497 distinct fractional values**, and **482 of those 497 (97.0%) are NOT clean half-pixel steps** (1,268 of the 1,528 declarations are non-half-pixel).
  - Concrete examples:
    - `v73-mine-04.html:74`: inline `font-size:14.01px; letter-spacing:-0.068px` (14.01px to match measured ink width).
    - `v73-activity-02.html:69`: inline `font-size:13.97px` (13.97px body heading `活動內容`), `v73-mine-13.html:53` also `font-size:13.97px`.
    - `lion-08.html:182` (`<style>`): `font-size: 15.9px` — prompt-cited `15.9px` confirmed here; `12.5px` also appears (36 inline + 16 CSS-rule declarations).
    - `assets/lion/lion-06.css:260` and `assets/v1/v73-competition-03.css:155`: `font-size: 13.58px`; `14.05px` appears 14 times.
  - Compare official scale (`tokens.css:76–84`): 12, 14, 16, 18, 20, 26, 34, 44, 56px. The README itself documents `autotune.py` snapping sizes to block sizes, yet 1,528 fractional declarations survived on 141 pages — per-line ink-width fitting still overrides design type scale on many text blocks.
- **Geometric text scaling to force ink widths:** scale-only `transform: scaleX(…)` / `scale(…)` on 11 pages (33 declarations), e.g. `transform: scaleX(1.1806)` / `scaleX(1.1841)` on `.cert-sub` lines (`v1-my-competition-certificate.css`), and `transform: scaleX(1.19)` on `.ms__time` paired with `scaleX(0.92)` on `.ms__plan-price` across the 6 `vip/svip/ssvip-membership` screens. Horizontally stretching text by 18% to fit a measured box distorts typeface proportions instead of choosing the right face/weight.
- **Extreme fitter font sizes:** `assets/v1/my-stars-1.css:191` sets `.r-btn-t.r-btn-t--3` (the label `立即兌換` inside a reward button, `v1-my-stars-1.html:46`) to **`font-size: 35.22px` with `letter-spacing: -3.325px`** — a 35px CJK button label with heavy negative tracking placed inside a ~40px button. Its rendered text box extends below the artboard and is clipped (see §6.2).

### 3.3 Font subset `<link>` ordering vs `WORKER-BRIEF.md`

`WORKER-BRIEF.md:25–33` and `:257` mandate exact order `assets/fonts/fonts.css` → `styles-v1.css` → `assets/v1/<slug>.css` → `assets/v1/<slug>-fonts.css` (**subset last** so same family+weight `@font-face` wins). Measured results:

- **Exact canonical 4-link sequence (with exactly 4 CSS links):** **84 / 177** v1-family pages (`styles-v1.css` linkers; 47.5%), and 84 / 249 overall. 93 of the 177 v1 pages deviate (extra `noto-latin.css`, foreign `-fonts.css`, duplicate subset link, or reordered links).
- **Subset last among `<link>` stylesheets:**
  - Among the 177 `styles-v1.css` pages, **173 / 177** have a `*-fonts.css` as the last `<link>`; the 4 exceptions are `v1-container.html`, `v1-frame-1618870151.html`, `v1-img-1142-1.html`, `v1-status-bar-iphone.html`.
  - Across all 249 pages, **19 pages have a non-font CSS `<link>` after their last `*-fonts.css` link**: **11 Lion pages**, **4 bank/tools pages**, and **4 v1 component pages**.
  - Concrete `<head>` snippets (line-verified):
    - `lion-01.html:7–10` (all 11 Lion pages put subset before shared & screen CSS):
      ```html
      <link rel="stylesheet" href="assets/fonts/fonts.css">
      <link rel="stylesheet" href="assets/lion/lion-01-fonts.css">   <!-- subset at L8 -->
      <link rel="stylesheet" href="styles-lion.css">               <!-- after subset -->
      <link rel="stylesheet" href="assets/lion/lion-01.css">       <!-- after subset -->
      ```
    - `bank-allocate-savings-goal.html:7–8` (4 `bank-*` pages put subset **first**, before shared CSS):
      ```html
      <link rel="stylesheet" href="assets/tools/bank-allocate-savings-goal-fonts.css"> <!-- L7 -->
      <link rel="stylesheet" href="styles-tools.css">                                <!-- L8 -->
      ```
    - `v1-container.html:7–10` (4 component pages):
      ```html
      <link rel="stylesheet" href="assets/fonts/fonts.css">
      <link rel="stylesheet" href="assets/v1/v1-container-fonts.css"> <!-- L8: subset first -->
      <link rel="stylesheet" href="styles-v1.css">                    <!-- L9 -->
      <link rel="stylesheet" href="assets/v1/container.css">         <!-- L10 -->
      ```
  - **Fair impact assessment:** `styles-v1.css`, `styles-tools.css`, `styles-lion.css` themselves declare **0 `@font-face` rules**, so linking those shared sheets after a subset violates the letter of `WORKER-BRIEF.md` without overriding its font faces. In our CSSOM/pair check, **0 pages** had their last `*-fonts.css` family+weight pairs overridden by a later non-font stylesheet's `@font-face` (`lion-06.css:11` after subset declares extra `'Noto Sans SC'` faces not in `lion-06-fonts.css`, and `lion-09-cjklight.css` after subset declares `'Lion CJK'` — distinct families). So the **19-page subset-not-last issue is a convention violation and fragility hazard rather than the primary cause of current font substitution**. The real font-loading waste and cascade issues come from **multiple/duplicate subset `<link>`s and missing `unicode-range`**, below.
- **Duplicate identical `<link>` tags — 5 pages:**
  - `v1-competition-1.html` (`competition-1-fonts.css` linked at **L8 and L12**), `v1-competition-category-filter.html` (`competition-category-filter-fonts.css` at **L8 and L11**), `v1-competition-custom-filter.html`, `v1-competition-detail-ended.html`, `v1-competition-holiday.html`. On `v1-competition-1.html` the first copy (L8) also sits **before** `styles-v1.css` (L9), `competition.css` (L10), `competition-1.css` (L11), so the page loads one subset twice and links it out of canonical order.
- **Two different `-fonts.css` files linked on the same page — 15 pages:**
  - **3 quota pages** link a stale wrong-named `v1-<slug>-fonts.css` plus the correct `<slug>-fonts.css` — exactly the failure mode `WORKER-BRIEF.md:218–220` warned about ("without `--out` … leave a stale duplicate `<link>`"). Example `v1-quota-exhausted-ssvip.html:7–11`:
    ```html
    L7  <link rel="stylesheet" href="assets/fonts/fonts.css">
    L8  <link rel="stylesheet" href="assets/v1/v1-quota-exhausted-ssvip-fonts.css"> <!-- stale, 176 KB, 100% shadowed -->
    L9  <link rel="stylesheet" href="styles-v1.css">
    L10 <link rel="stylesheet" href="assets/v1/quota-ssvip.css">
    L11 <link rel="stylesheet" href="assets/v1/quota-ssvip-fonts.css"> <!-- real subset last -->
    ```
  - **12 `v73-*` pages** link a **foreign screen's subset** immediately before their own subset (e.g. `v73-activity-09.html:11` links `order-normal-fonts.css` then `:12` `v73-activity-09-fonts.css`; others link `play-empty-state-fonts.css`, `share-competition-fonts.css`, `competition-detail-open-fonts.css`, etc.). Here the page's own subset *is* last so it wins, but the foreign subset is dead weight and — because of missing `unicode-range` (below) — was actively competing for `@font-face` priority.

### 3.4 Missing `unicode-range` and massive redundant base64 font CSS

- **`unicode-range` is absent from every subset:** Across the **4,246 `@font-face` block instances** directly linked on the 249 pages, **0 (0%) declare `unicode-range`**. Without `unicode-range`, an `@font-face` for `Noto Sans TC` weight 400 matches **all Unicode code points**, and CSS font matching lets the **last** matching `@font-face` declaration win for **every character** — earlier subsets do not contribute missing glyphs. Any glyph missing from the winning subset falls back per-character to the next family in the CSS stack (often system PingFang), and every earlier subset's bytes for that family+weight are dead.
- **Measured shadowing / wasted font CSS:**
  - **196 pages** link more than one stylesheet containing `@font-face`.
  - **195 pages** link **at least one font CSS file whose *entire* set of `(font-family, font-weight)` faces is redefined by later sheets** (100% shadowed/dead declarations). Summed across those pages, the fully shadowed font CSS files total **30,017.7 KiB (~29.3 MiB) of base64-inlined font CSS** loaded and parsed — an average of **~154 KiB of dead font CSS per affected page** (up to 411.8 KiB dead on `v73-competition2-03.html`, which loads both `assets/fonts/fonts.css` 138.3 KB and foreign `competition-detail-open-fonts.css` 283.4 KB before its own subset). Browser font engines lazily decode unused WOFF2 data URIs, so this is primarily network/local file transfer and CSS string parsing bloat, plus glyph-coverage fragility.
  - **21 yuer group-subset pages** (`yuer-bank-*`, `yuer-pocket-*`, `yuer-rolecard-*`, `yuer-reward-stars`; e.g. `yuer-bank-01-balance.html:7–11`) link `assets/fonts/fonts.css` **and** `assets/yuer/fonts-ref.css` (170.8 KB) **and** a later group sheet (`fonts-bank.css`, `fonts-pocket-a.css`, etc.) that also redefines the same `'Noto Sans TC'`, `'Assistant'`, `'Caveat Brush'` weights. `fonts-ref.css` is **100% shadowed** on those pages. (Verified with `fontTools` `cmap` decoding: the winning group subsets cover all page text characters — 0 pages have CJK/alphanumeric characters missing from their winning face — so the main cost here is bloat, not tofu, except for unloaded stacks in §3.1.)
  - **27 pages have no `*-fonts.css` per-page subset link:** 4 Tasks pages (`home`, `list-020`, `list-023`, `list-027` — intentionally use shared `assets/fonts/fonts.css` per README), `reward-add-gift.html` (links shared `assets/tools/fonts.css` — covers its glyphs), and **22 `yuer-*` pages** (the 21 group-subset pages above plus `yuer-pocket-overview.html` linking `fonts.css` in `assets/yuer/`). Font glyph coverage is satisfied on those pages, but subset granularity is group-level rather than page-level.

### 3.5 Resource links (`<link>`, `<img src>`, CSS `url()`, `srcset`)

Checked every local `href`, `img src`, inline `style` `url()`, `<style>` `url()`, and `url()` inside every linked CSS file against the snapshot filesystem and spot-checked HTTP status on live `https://aimeee.roadlogica.com/figma/`:

- **Only 2 missing asset targets:**
  1. `assets/v1/svip-membership-monthly-bonus.png` — referenced by `background: url("svip-membership-monthly-bonus.png") …` in `.v1--svip-membership-monthly .ms__bonus` at `assets/v1/svip-membership-monthly.css:217` (`.ms__bonus` block starts L212). Returns **HTTP 404 on live**.
  2. `assets/v1/vip-membership-monthly-bonus.png` — referenced at `assets/v1/vip-membership-monthly.css:219` (`.ms__bonus` block starts L214). Returns **HTTP 404 on live**.
  - **Actual runtime impact: Low today.** `.ms__bonus` is one of the **unmatched phantom classes** — neither `.ms__bonus` nor `.ms__bonus-l1…l3` exists in those pages' markup (verified 0-match and side-by-side render matches Figma's visible cards without a bonus strip). Because the selector matches nothing, browsers **do not request** the missing PNG on render — so users see no broken-image icon today. However, they are hard 404 broken references shipped in production CSS and indicate an unfinished/orphaned bonus-banner component plus a missing asset pipeline step.
- **0 missing `<img src>` or `<link href>` targets**, 0 missing inline `url()` targets, 0 `srcset` missing targets.
- **Previously suspected items verified OK now:** `feedback-list-add.html:8` links `assets/fonts/feedback-list-add-fonts.css` — file exists locally and HTTP 200 on live. `assets/tools/fonts.css` exists (200 on live). `detail/` contains 200 wrapper HTML pages with 0 broken local refs; all 212 `href="detail/..."` links from root gallery HTMLs resolve.
- **Dead stylesheet shipped:** `yuer-frame.css` is linked by **0** pages (despite its header comment "Linked last in each yuer-*.html page").
- **Asset directory hygiene:** **107 PNG bitmaps** (heroes, cards, nav bars, steppers, header bands — e.g. `task-03-day1-face-hero.png`, `yuer-p05-head.png`, `sis-botbar.png`) are stored inside `assets/fonts/` and referenced from there (e.g. `yuer-babyhome.html:25,27`).

---

## 4. Phantom classes, orphan classes, and missing elements

### 4.1 Why the stock scripts give inflated numbers (cross-check against `scripts/phantom_classes.py` and `scripts/orphan_classes.py`)

Read both scripts first (`scripts/phantom_classes.py:34–41`, `scripts/orphan_classes.py:26–33`): both collect CSS **only from `<link>`ed `.css` files** and never read inline `<style>` blocks; `phantom_classes.py` also flags classes individually even when their selector is scoped to another page's root class. Adapted read-only in `/tmp` to run over all 249 `card_w.json` pages:

- **Original `phantom_classes.py`:** reports **248 / 249 pages** with phantom classes (**2,107** missing class instances). Many are false positives for *this* screen because (a) it scans multi-page CSS such as `lion-01.css` linked by both `lion-01` and `lion-02`, or `competition.css` rules for other `.v1--competition` states; (b) it checks class names individually, so a rule like `.card .pin.pin--1-6` flags `pin--1-6` even when modifiers differ.
- **Original `orphan_classes.py`:** reports **98 / 249 pages** with **1,017** undefined class instances — massively inflated by its `<style>` blind spot. Concrete false positives: `sis-week-01.html` is flagged for **26 classes** (`hd-back`, `tab`, `card`, `dow`, `ev`, `ev-title`…) that are **all defined in its own `<style>` at `sis-week-01.html:10–36`**; `lion-08.html` is flagged for **40+ classes** (`qchip`, `qchip--1`, `chead`, `ask`…) defined in its inline `<style>` (e.g. `.qchip` at `lion-08.html:190–205`); the four `feedback-list-*.html` pages are flagged for `fb-card`, `fb-chip`, `fb-t` defined in their inline `<style>`.
- **Lessons for tooling:** any CI check based on these scripts must parse inline `<style>` (and local `@import` chains — 17 per-page CSS files use local `@import`) and evaluate **full compound selectors** against the page DOM, not individual class names.

### 4.2 Corrected selector-level analysis (DOM-matched, `<style>` and `@import` included)

Using full-selector XPath matching over all linked rules (expanding `@import`) plus inline `<style>` (excluding `data-phone-frame`):

- **Active-scope unmatched page-owned rules:** **1,225 rule branches across 108 pages** match zero elements even though every ancestor/scope prefix selector *does* match on the page (excluding selectors scoped to an absent root class like `.lion-02 .dim` on `lion-01`, and skipping `:hover` state rules). Restricting further to rules from CSS linked only by that page with `left`/`top` declarations and at least one class absent from markup still yields **630 branches on 63 pages**.
- **Interpretation — mostly dead variant CSS, with a small core of real missing DOM:**
  - Verified via Figma side-by-side renders that most of those rules are unused variant/template rules: modal/sheet variants in shared-imported `calendar-all.css` (`calendar-all.css:344` `.cal__scrim`, `:355` `.cal__sheet` — imported by 4 calendar pages, only some of which show a sheet); empty-state `.ev` event card rules on `sis-joined-next.html` (`<style>` L28–33 `.ev-bar`, `.ev-time` etc. unused on a day with `0 項安排` — render matches Figma's `當日未有安排`); background list `.comp__card` rules behind modal sheets on `v73-competition2-09.html` and `v1-competition-holiday.html` (renders match Figma); cloned template rules like `.chat__grad` on `v1-quota-exhausted-free.html` (render matches Figma). Also `.c-btn--orange` unused modifiers and `:nth-child` variants. So **phantom CSS count is a code-hygiene/bloat metric, NOT a count of missing screen features**.

### 4.3 Verified missing elements (with unused assets and/or visual confirmation)

1. **`v1-home-1.html` — 4 bottom-nav icon `<img>` elements missing — Severity: High (visible on key home screen):**
   - `assets/v1/home-1.css:308–311` positions four icon boxes:
     - L308 `.home1__nav1 { left: 35px; top: 860px; width: 25px; height: 26px; z-index: 2; }`
     - L309–311 `.home1__nav2` (`left:102px, top:858px`), `.home1__nav3` (`left:262px`), `.home1__nav4` (`left:331px`).
   - **Markup:** `v1-home-1.html:78–81` contains only the four `<p class="home1__t">` text labels (`首頁`, `發現`, `任務`, `我嘅`) — **no `<img>` or `<div>` elements with `home1__nav1..4`** exist anywhere in the file.
   - **Unused PNG crops still on disk:** `assets/v1/home-1-nav1.png`, `home-1-nav2.png`, `home-1-nav3.png`, `home-1-nav4.png` all exist in the snapshot and are **referenced by nothing** — they were cropped and their CSS written, then the `<img>` tags were dropped from HTML.
   - **Twin comparison:** sibling screen `v1-home-2.html` has the corresponding `<img class="home2__nav1" src="assets/v1/home-2-nav1.png" …>` elements.
   - **Visual A/B confirmation:** side-by-side of Figma source vs live render shows the 4 nav icons (`⌂`, location pin, graduation cap, clock) present in Figma and **absent in HTML** (only labels floating at the bottom of the artboard). Also `home-1.css:313` defines `.home1__indicator` with no matching markup class (partly masked by the phone-frame's injected black home-indicator pill on fixed-bar pages).

2. **174 unpositioned `<img>` elements without any position rule — wrapper omission pattern:**
   - Across 249 pages, **207 `<img>` tags on 60 pages have *neither* `class` nor `style`** (and **358 `<img>` on 101 pages** lack a `class`). Example `v1-competition-detail-closed.html` emits bare `<img src="assets/v1/competition-detail-closed-hero.png" alt="比賽場地">` (and 9 more bare `<img>`s, `v1-competition-detail-closed.html` `<body>`).
   - Its CSS `assets/v1/competition-detail-closed.css:42` (`.cdc__hero { … }`) and `:50` (`.v1--cdc .cdc__hero img { display:block; width:402px; height:256px; }`) expect the `<img>` to sit **inside a positioned `<div class="cdc__hero">` wrapper** (or carry the class itself). Because the markup emits a bare `<img>` with no wrapper class, the `.cdc__hero` wrapper rule is also a phantom rule and the `<img>` gets `position:absolute` from `.v1 *` with **no `left`/`top` from any matching CSS rule or inline style**.
   - In Chrome we measured **174 such unpositioned `<img>` elements across 41 pages** (part of 205 total unpositioned visual absolute elements below). Many land near expected positions by luck of static-position fallback (top-of-stack images like the `competition-detail-closed` hero and poster happen to render roughly right — verified side-by-side), so this is a **latent structural fragility** (any preceding in-flow sibling or CSS change shifts all of them) rather than 174 guaranteed misplacements. Their CSS positioning contract (`.wrapper img`) is broken.

### 4.4 Orphan markup classes and elements with no position offset

- **Markup classes with no CSS rule at all (all linked CSS + `@import` + `<style>` included):** **76 pages, 211 class instances**.
  - Top recurring: `ord__status` (12 pages), `ord__back` (12), and `c-order`, `c-title`, `c-loc`, `c-item`, `c-qty`, `c-price`, `c-count`, `c-total` (~10 pages each — e.g. generic names on cloned order/card blocks), `comp__head`/`comp__back` (7).
  - **Important nuance — most of these do NOT break layout because they are paired with a positioning class:** e.g. `v1-order-normal.html:37` `<div class="v1__status ord__status">` — `ord__status` has no `.ord__status` selector anywhere in `order-normal.css`, but sibling class **`v1__status`** is styled in `styles-v1.css` and positions the status bar. Same for `v1-competition-1.html:33` `<div class="v1__back comp__back">` positioned by `.v1__back`. These are redundant/leftover hook classes from templating, not missing positions.
- **Elements that actually have `position:absolute` (computed) with NO `left`/`top`/`right`/`bottom`/`inset` from inline style OR any matching CSS rule** (measured in Chrome via CSSOM `el.matches` / `querySelectorAll` over every rule with offset properties, and non-trivial size with text/image/SVG/background):
  - **205 elements across 52 pages**: **174 `<img>`** (41 pages), **17 `<p>`**, **13 `<span>`**, **1 `<b>`** (31 non-`img` elements across the remaining pages).
  - **Worst verified case — 6 certificate pages place `9:41` and page title at exact `(0,0)`:** on `v1-my-competition-certificate.html`, `-claimed.html`, `-pending.html`, and `v73-competition-06.html`, `-07.html`, `-08.html`, markup is `<p class="time">9:41</p>` (`v1-my-competition-certificate-claimed.html:17`) and `<p class="page-title">參加證書</p>` (`:20`) with **no modifier classes and no inline style**. Their CSS rules (`.time` at `assets/v1/my-competition-certificate-claimed.css:18–25`, `.page-title` at `:42`) set `font-family`, `color`, `line-height:1`, `z-index` but **never `left`/`top`** (nor does any other matching rule). All 6 pages render both text nodes stacked at root coordinate **(0,0)** — visually confirmed: `9:41` and `參加證書` overprint each other as garbled `9:41證書` in the top-left corner, clipping off the status-bar area (see §6.2 for the empty CTA on these same pages).
  - Other unpositioned examples: `.pp__avl` avatar initial letters (`<span class="pp__avl">S</span>`) on `v73-competition2-17.html` and `-18.html` (5 per page landing at static-position offsets inside avatar circles) and `<b>15</b>` in `reward-add-gift.html` (§4.5).

### 4.5 Universal `* { position:absolute }` pulling inline runs out of text flow — `styles-tools.css` missing the reset

`styles-v1.css:83–91` and `styles-yuer.css:114` explicitly learned this lesson and added a reset so `<b>`/`<span>` inside `<p>`/`<h1>` stay `position:static`:
- `styles-v1.css:83` comment: *"Inline runs inside a text block must stay in the text flow … otherwise a mixed-weight phrase like `開通VIP尊享 <b>12</b> 項權益` would collapse"* (reset at `:91`).
- **`styles-tools.css:18` applies `.tools * { position: absolute; }` with NO equivalent reset rule.** On `reward-add-gift.html` (`<span class="stepper__val" style="left:132px;top:13px"><b>15</b> 粒</span>`, and `.stepper__val` at `styles-tools.css:80` with `.stepper__val b` only setting font size/weight), `<b>15</b>` computes to `position:absolute` with no `left`/`top` and overlaps the span's text node ` 粒` — measured **100% Range-box overlap** at x=164, and visually confirmed in render: `15` and `粒` overprint into a single garbled glyph cluster (whereas Figma cleanly renders `15 粒`). Chrome found **1,547 `<b>`/`<em>`/`<span>`-type phrasing elements across 139 pages** with computed `position:absolute` and text siblings — most are OCR-positioned spans given explicit `left`/`top`, but the `styles-tools.css` missing reset is a latent bug for any inline `<b>` inside flow text on tools pages.

---

## 5. Text as images and icon strategy

### 5.1 Large bitmap `<img>`s and where Chinese UI text is baked in

Measured rendered `<img>` boxes (not intrinsic file sizes, since some `<img>` are scaled by CSS):
- **113 / 249 pages** render at least one `<img>` larger than **200×50 px**; **204 distinct (page, image) instances** using **183 distinct PNG files**.
- **macOS Vision OCR of all 183 PNGs:** **77** contain recognizable text (65 containing Chinese/CJK text); 106 contain no OCR-detected text (photos, illustrations, gradient/decor plates). Note OCR misses some light blue-grey tab labels — visual check proved labels in cases OCR returned `[]` (e.g. `sis-botbar.png`).
- **Large `<img>`s with OCR-detected baked text:**
  - **50 instances** also have overlapping HTML text boxes over the image; **38 instances on 23 pages have NO overlapping HTML text** (the image supplies all text in that region).
  - Of those 38 "baked text, no HTML label" instances, many are **poster/photo artwork** where baked graphic typography is legitimate or matches Figma's rasterized content: e.g. pottery-class posters (`competition-detail-closed-poster.png`, `v73-activity-02` `activity-02-poster.png` with `POTTERY CLASSES FOR KIDS` + course text), `lion-07-poster.png` / `lion-10-collage.png` event posters, `lion-01-photo2.png` event photo (`預留學位`, `$110試堂優惠`), `favourites-expired-photo*.png` (status stamp `比賽已結束` / `內容已下架` baked into photo thumbnails — borderline UI badge baked in photo), and `quota-*-underlay.png` (390×549px dimmed background screenshot of an underlying chat screen behind a modal — 3 `quota-exhausted` pages — pragmatic modal backdrop, though all background chat text is a bitmap behind the modal).
  - **Clear UI chrome / controls / data cards baked into bitmaps (real design-intent defects):**
    1. **Bottom navigation bar with Chinese tab labels baked as one PNG on 6 pages — Severity: High (navigation labels not HTML, non-localizable, non-accessible):**
       - `assets/fonts/sis-botbar.png` (780×200 PNG displayed at 390×100, positioned `position:fixed; bottom:0` via framing) is used on **6 `sis-*` pages** (`sis-week-01.html`, `sis-week-03-joined.html`, `sis-week-prev.html`, `sis-week-next.html`, `sis-joined-prev.html`, `sis-joined-next.html`). Example `sis-week-01.html:46`: `<img src="assets/fonts/sis-botbar.png" … alt="">`.
       - Visual inspection of `sis-botbar.png` confirms **4 icons + baked Chinese labels `首頁` / `發現` / `任務` / `我嘅` plus mascot** inside the image. Chrome measured **0 overlapping HTML text nodes** and these pages contain no HTML bottom-nav labels — so the entire bottom navigation is an unclickable-by-control, non-focusable bitmap with empty `alt=""`. (Note on Tasks list screens `list-020` etc., README documented baked nav icons inside `hero-list.png` and kept HTML chrome with `visibility:hidden` — verified `list-020` HTML `.statusbar__time` computes `visibility:hidden` — at least those are not visibly double-rendered.)
    2. **Whole filter chip row baked as a PNG on `yuer-milestones.html` — Severity: High:**
       - `yuer-milestones.html:24`: `<img src="assets/fonts/yuer-milestones-chips.png" … width:358px;height:56px>` (rendered 358×56). Vision OCR on the PNG reads **`全部` / `孕早期` / `孕中期` / `孕晚期`** — all four filter chip labels are inside the bitmap with **0 HTML labels overlapping**. Filter chips that are pure `<img>` cannot be toggled, focused, or read as text by assistive tech.
    3. **Whole data cards / feature grids / category cards baked as `<img>`s — Severity: Medium–High:**
       - `yuer-babyhome.html:25`: `yuer-babyhome-info.png` (358×194) — OCR reads `本週胎寶寶`, `約一個牛油果咁大`, `預產期`, `2027/03/05`, `距離預產期`, `165天`; **0 overlapping HTML text**. This entire pregnancy-stats card (numbers that should be live data!) is a static bitmap.
       - `yuer-babyhome.html:27`: `yuer-babyhome-grid.png` (358×184) — OCR reads all **8** feature grid labels: `里程碑`, `孕期待辦`, `孕期日曆`, `產檢提示`, `胎動記錄`, `待產包`, `孕吐記錄`, `通知`; **0 HTML labels**. An 8-item navigation grid rendered as one `<img alt="">`.
       - `yuer-milestones.html:25` (`yuer-milestones-stage.png`, 358×188, OCR: `16週3天`, `9月4日進入孕中期`, `今日`, `14週`, `28週`, `40週`), `:26` (`yuer-milestones-cats.png`, 358×94, OCR: `身體與精神`, `心情`, `口味與飲食`), and `:34` (`yuer-milestones-sources.png`, 358×178, OCR: `資料來源`, `每人情況不同…醫護評估為準`) — all four on this page have **0 HTML text overlap**. The main body content of `yuer-milestones.html` is essentially a stack of four bitmap card screenshots between an HTML header and bitmap nav icons.
    4. **Header bands with baked back-button circles / icons and button crops:**
       - `assets/fonts/yuer-p02-head.png` through `yuer-p08-head.png` (7 pages, 390×120 rendered each, e.g. `assets/fonts/` path) are full gradient header bands with the **back chevron and white circle baked in** (visually inspected `yuer-p02-head.png`), with HTML title overlaid (`overlapTexts` present). Back button is a picture rather than an inline SVG control (`WORKER-BRIEF.md:196` asks for inline SVG icons); because the circle+gradient is one bitmap, shifting text via phone-frame does not shift the back circle relative to title independently.
       - `yuer-babyhome.html:28` `yuer-babyhome-next.png` (358×69, OCR `下次覆診`) is a card/CTA banner crop with its label baked in (and overlapped by fixed bottom-tab labels in the 844px viewport).

### 5.2 Double-label / baked-background overlays (HTML text on top of same text in PNG)

- OCR + overlap checks found **50 large `<img>` instances** whose box overlaps HTML text strings. Some are legitimate (e.g. text label over a background photo that OCR matched loosely, or `yuer-pXX-nav.png` which we inspected visually and confirmed has **icons only and NO baked labels**, with HTML tab labels properly overlaid — a good hybrid pattern). Others have identical text baked into the background PNG **and** overlaid as HTML:
  - `reward-add-gift.html` (CTA `.cta` `儲存禮物` visible at L of CTA) overlays `儲存禮物` on `reward-add-gift-bg.png` which Vision OCR also reads as `儲存禮物` at the button spot; similarly `reward-add-task.html` (`儲存任務` on `-bg.png`) and `reward-exchange-confirm.html` (`用星星換禮物`, `食雪糕` on `-deco.png`). Visually the button text renders without obvious ghosting because the HTML text lands almost on top of the baked text — meaning builders achieved pixel match by **overlaying real HTML text onto an uncleaned bitmap that still contains the original text** rather than cleaning the crop. If dynamic text or localization ever changes the HTML string, the old baked string remains visible underneath. (`list-020.html` avoids this for status bar via `visibility:hidden`, and its visible `banner__title` overlaps a hero PNG region.)

### 5.3 Icon strategy: inline SVG vs bitmap icons

- **Inline `<svg>`:** present on **218 / 249 pages** (total **1,369** `<svg>` elements, mean 5.5/page). Many icons are inline SVG — good adherence to `WORKER-BRIEF.md:196` (e.g. `sis-week-01.html:49,62,65` inline chevron `<svg>`s, though given inline `style="position:static;margin:11px 13px"` to fight `.v1 * { position:absolute }` — a minor smell of specificity warfare).
- **Bitmap icon `<img>`s (rendered ≤64×64 px):** **350 instances across 106 / 249 pages**; **96 pages mix inline SVG and bitmap icons** on the same screen. **31 pages have zero inline `<svg>`**, and **10 of those** rely on small bitmap icons without any SVG (e.g. `v73-activity-02.html`, `v73-activity-06.html`, `yuer-p02.html`, `yuer-p04.html`, `yuer-p05.html`, `yuer-p07.html`, `yuer-p08.html` — whose 28×28 nav icons are bitmap crops like `assets/fonts/yuer-pXX-ic-home.png` pinned fixed via phone-frame, e.g. `yuer-milestones.html:37–43`).
- **Consequence:** bitmap icons (28×28 displayed from 2x crops) are fine on retina visually, but mixing SVG icons and PNG crops across similar nav/filter rows creates inconsistent stroke weights (visible in `v73-competition2-09` vs Figma filter chevrons) and missed opportunities for token `color: currentColor` theming.

---

## 6. Duplicated markup, overflow clipping, and artboard height mismatches

### 6.1 Duplicate blocks — head+tail overlap artifact ruled out; three real patterns found

Programmatic DOM and raw-text checks over all 249 files:

1. **No head+tail overlap / whole-file duplication artifact:**
   - **0 files** contain more than one `<html` tag, more than one `<head` block, or more than one `<body` tag.
   - Raw first-half/last-half overlap checks found no concatenated copy of a document prefix at the tail. The "repeated blocks" impression comes from three specific, verifiable phenomena below rather than corrupted file assembly.
2. **Exact duplicate sibling serializations in raw DOM:**
   - **11 pages / 29 extra sibling instances** have byte-identical serialized sibling blocks (same tag, class, inline `style`, and inner HTML). After separating intentional ones:
     - **5 of those pages are duplicate `<link>` elements in `<head>`** (`v1-competition-1.html:8` & `:12` etc.) — genuine duplicate tags (§3.3).
     - **6 membership screens** account for the multi-`<svg class="ms__ck">` sibling matches — we inspected raw HTML and Figma PNGs: the cells with **3 check SVGs** in `.ms__c--5` (`v1-svip-membership-monthly.html:62` etc., 2 cells per page on 6 pages) render `✓✓✓` side-by-side (measured offsets `l=21,31,41` inside a 50px-tall cell) and **Figma source also shows `✓✓✓`** in those cells (`ms_sbs` visual A/B confirmed). So those are **intentional graphics, not accidental duplicates**.
   - **Leaf-span repetitions that are valid strings:** naive sibling-serialization checks flag `<span class="sh__num">4</span>` ×2 and `<span class="sh__sm">月</span>` ×2 under `<p class="sh__date">` (`v1-share-competition.html:38`) — that is literally `4月25日至4月30日` with two `4` and two `月` spans. Correct text, not a duplication bug.
   - Repeated `<a class="comp__tab">運動</a>` ×3 on competition tab bars match Figma's own repeated labels (§0).
3. **Actual duplicate label rendering — Severity: Medium (`v73-activity-11.html`):**
   - Only **1 page** in the entire 249 set produces visible text-node pairs of the **same string** overlapping each other by `>50%` (checked in Chrome with `display:none`, `visibility:hidden`, and ancestor `opacity:0` all filtered out): `v73-activity-11.html`, **2 overlapping pairs**.
   - Markup has hand-written wrapper labels `<div class="a11__seg a11__seg--on">家庭成員</div>` and `<div class="a11__seg a11__seg--off">非家庭成員</div>` (`v73-activity-11.html:35–36`, styled with typography and colors by `assets/v1/activity-11.css:56`), **and then ALSO emits OCR-fitted `<p class="a11__t">` labels for the exact same strings** at `v73-activity-11.html:70–71` with inline `left:83.95px; top:277.42px` and `left:249.4px; top:277.41px`.
   - Measured overlap is **97%** (`x≈84` and `x≈250`, `y≈274–275` for both). Visual render confirms **double-struck, blurry/bold-looking `家庭成員` and `非家庭成員`** (baked/component label + OCR label drawn twice). This is the classic double-markup failure mode: a hand-built component containing text plus appended OCR text runs that failed to exclude those strings.
4. **Duplicate CSS selector blocks within the same stylesheet (rule append instead of merge) — Severity: Medium code hygiene, High when coordinates change:**
   - **58 pages** load per-page CSS containing **312 distinct selectors defined 2+ times** (**381 extra rule blocks**).
   - Example: `assets/v1/my-competition-certificate-claimed.css` defines `.cta` at **L58–64** and again at **L74**, and `.cta-t` at **L65–72** and again at **L75**. The first rule emits wrapper-centering declarations (`width:100%; text-align:center`) and the appended bottom block overwrites `left`/`top` with page-space OCR coordinates — the exact mechanism behind the offscreen CTA below. Also `assets/lion/lion-type.css` defines `.filters` **3 times** and `.card__title` twice, and `assets/lion/lion-06.css` repeats `.od--09 .od__badge` twice.
   - Why it matters: reviewers editing the first `.cta` or `.card` rule near the top of the file see no effect because a second block 20–150 lines below silently overrides `left`/`top`/`font-size`/`color`.

### 6.2 Fixed-height / `overflow:hidden` clipping and invisible text

**Root clipping model:** All **249 / 249** artboard roots compute `overflow: hidden` (`.v1`, `.yuer`, `.tools`, `.lion`, `.phone` rules in shared CSS, with `yuer-frame.css` which would set `overflow:visible` being unlinked). Any child box or text extending outside the root rectangle is invisible in the browser — even though it exists in the DOM.

**A. Text nodes almost completely invisible because they render outside root bounds:**
In Chrome (using `Range.getBoundingClientRect()` on every text node on elements whose entire ancestor chain is `display` visible, `visibility` visible, and `opacity > 0`), **12 text nodes across 8 pages have ≤5% of their area inside the artboard root** (all measured ~0% — completely off the artboard and clipped by `overflow:hidden`). Side-by-side renders confirm missing labels:

| Page | Invisible text node(s) (measured position relative to root) | Root box | CSS root cause (file + line) |
|---|---|---|---|
| `v1-home.html` | `感統挑戰` at `x=390..430` (off right edge) | 390×944 | `.home__tc-head` positioned past right edge |
| `v1-my-competition-certificate.html` | `特等獎` at `x=487`, `二等獎` at `x=486` (both off right edge) | 390×872 | `.cert-badge-t.cert-badge-t--1` `left:308.25px; top:161.75px` inside `.cert` (which is already at `left:23.25px; top:133.75px`) — `assets/v1/my-competition-certificate.css:51,96,113` |
| `v1-my-competition-certificate-claimed.html` | `保存證書` (CTA label) at `y≈1530`, below root | 390×872 | `.cta` `top:755px` + `.cta-t` `left:160.5px; top:779px; width:100%` nested inside `.cta` — `assets/v1/my-competition-certificate-claimed.css:58–65,74–75`; markup `v1-my-competition-certificate-claimed.html:22`. Render shows an **empty orange CTA button** |
| `v1-my-competition-certificate-pending.html` | `領取並保存證書` (CTA label) at `y≈1530` | 390×872 | Same nested `.cta` + page-space `.cta-t` pattern |
| `v1-my-stars-1.html` | `米星明細` at `x=608`; two `立即兌換` button labels at `y≈895` (bottom ~946) | 390×872 | `.capsule` at `left:301px` (`my-stars-1.css:49–50`) + `.capsule-t` `left:304px; top:76px` (`:180`) inside it; `.r-btn-t--3` `top:182.5px; font-size:35.22px` (`:191`) inside `.r-btn` (`:139`) |
| `v73-competition-06.html` | `特等獎` and `二等獎` at `x≈486–487` | 390×872 | Same cloned certificate CSS coordinate-space mix-up |
| `v73-competition-07.html` | `領取並保存證書` at `y≈1530` | 390×872 | Same cloned CTA coordinate-space mix-up |
| `v73-competition-08.html` | `保存證書` at `y≈1530` | 390×872 | Same cloned CTA coordinate-space mix-up |

Plus the **6 certificate pages** (`v1-my-competition-certificate[-claimed|-pending]` and `v73-competition-06/07/08`) where `.time` and `.page-title` both render at `(0,0)` overlapping each other (§4.4) — visually confirmed. That means the **entire certificate screen family (6 pages)** has a broken header and/or missing badge/CTA text from CSS coordinate-space bugs despite text being real HTML.

**B. Non-root `overflow:hidden` boxes clipping text:**
- Chrome found **12 non-root `overflow:hidden` elements on 6 pages** whose content overflows by `>3px` (`scrollWidth > clientWidth + 3` or `scrollHeight > clientHeight + 3`) while containing text. On **4 pages**, **10 leaf text elements** clip their own text width horizontally:
  - `lion-08.html` and `lion-11.html` (3 chips each): `.qchip` in inline `<style>` (`lion-08.html:190–205`) sets `height:24px; padding:0 11px; font-size:12.1px; white-space:nowrap; overflow:hidden` with fixed widths `158px` / `175px` (`:206–208`), and markup at `lion-08.html:419` has `<span class="qchip qchip--1">BB 成日發脾氣，點安撫？</span>`. Measured `scrollWidth` exceeds `clientWidth` by **4–6px** (e.g. 162 vs 156px) — the last glyph is partially cut off. The CSS comment at `lion-08.html:199–200` explicitly says `12.1px (not 12px)` was chosen for stem pixel diff — a sub-pixel font-size tweak for a pixel metric directly caused label clipping. (`lion-11.html` `.qchip` uses 12px and still clips by 4–5px.)
  - `v1-favourites-1.html` and `v1-favourites-expired.html` (2 promo lines each): `.c-promo-n--2-8` and `--2-11` set `width:134px; overflow:hidden; white-space:nowrap` (`assets/v1/favourites-1.css:198` and `:201`), markup at `v1-favourites-1.html:59` (`Little Ballerina 優雅兒童芭蕾舞10節`). Rendered `scrollWidth` is **226px and 245px** vs `clientWidth` **134px and 137px** — **92–108px of text is hidden**, leaving only **41% and 38% of the string width visible** (hard cut mid-character without ellipsis). Figma shows a shortened ellipsis string (`Little Ballerina 優雅…`); CSS uses hard clipping and never uses the `text-overflow:ellipsis` utility `.v1__ell` that `styles-v1.css:298` provides. Two promo card titles on 2 pages also extend past root right edge (up to x=464 on a 390 artboard).
- **Text outside root bounds but partially visible:** 49 text runs on **27 pages** lose >15% of their Range-box area outside the root (`outTextRight` on 23 pages = 33 runs extending past right edge; 6 runs on 5 pages extend past bottom). Some of these are **intentional horizontal filter-chip rows bleeding off the right edge in Figma** (e.g. `.play__pill`, `.paf__pill`, `.comp__tab` starting at x=344–376 — present in Figma too). Others are genuine placement errors (listed above) — so horizontal overflow on filter bars should be judged case-by-case, not treated as 100% bug count.

### 6.3 Artboard root heights vs manifest `css` height — separating pre-existing mismatches from framing `!important` changes

`figma_map_local.json` gives each screen's Figma source `css: [w, h]`. Root width matches `css[0]` on **all 249 pages** (and gallery iframe width matches root width on **248 / 249**, the one exception being `lion-01` root 390 inside 402 iframe). Root **height**, however, differs from `figma_h` on **234 / 249 pages** (all 249 root inline styles now carry `height: …px !important` from `apply_phone_frame.py`).

Using the phone-frame script's own formula (`newH = (H + delta > 844 || footEls) ? max(844, H + delta + reserve) : 844`, `reserve` = 100 with foot bar, 24 without) and computing each page's uniform vertical `delta` from elements with a unique CSS class `top` vs inline `top !important` (mode of `top_inline − top_css`; **`delta = 0` on 240 pages**, positive on **9 pages**: 6 pages +25px, 2 pages +31px, 1 page +29px):

- **Pure phone-frame effect (pre-framing `H0` == manifest `figma_h`):** **170 pages** with `root_h > 844` have implied pre-framing height `H0 = root_h − delta − reserve` equal to `figma_h` (within 1px). Their extra height is explained by the framing reserve (`+24px` most common, or `+100px` with a pinned bottom bar) plus island `delta`. Another **15 pages** are at `root_h = 844` matching `figma_h = 844` exactly (the no-op case of the formula).
- **Pre-existing root-height mismatch before the final phone-frame pass:** **54 pages** with `root_h > 844` have implied `H0` **different from manifest `figma_h`** — mostly inflated by **+30 to +33px** already *before* the final framing pass added its reserve. Examples:
  - `bank-allocate-savings-goal.html` and the other 6 `bank-*` pages: `figma_h = 900`, current root height `957px` (`+24` reserve over implied pre-framing `H0 = 933px`, already +33px over manifest).
  - `yuer-babyhome.html` (`yuer-babyhome` and `yuer-pXX` family): `figma_h = 900`, implied pre-framing `H0 ≈ 929px` (`+29px` pre-existing), then `+100` bottom-bar reserve → current `1029px`.
  - `feedback-list-add.html` (`H0 = 930` vs `figma_h = 900`, then `+100` reserve → `1030px`); `feedback-submit-editable.html` (`figma_h = 1125`, `H0 ≈ 1156`); `v1-competition-detail-ended.html` and `v73-competition2-24.html` (`figma_h = 848`, `H0 = 880` vs `+24` reserve → `904`).
  - Interpretation: either a prior framing/island-shift pass ran before the final snapshot pass (stacking height increments on non-idempotent inputs) or pages were originally built with inline root heights that didn't match the Figma manifest. Rebuilding framing from clean unframed sources and asserting `root_h_before_framing == figma_h` would eliminate this ambiguity.
- **Minimum-height clamp to 844px:** **10 pages** with `figma_h < 844` are forced to exactly `844px !important`: 4 tiny component artboards (`v1-status-bar-iphone.html` **54px**, `v1-frame-1618870151.html` **161px**, `v1-img-1142-1.html` **496px**, `v1-container.html` **499px**) and 6 shorter screens (`v73-activity-10.html` 801px, `v1-competition-holiday.html` and `v73-competition2-04/-08/-09.html` 812px, `v1-container-2.html` 837px). Framing non-phone component snippets (`54px` status-bar strip!) as 844px phone screens is a categorization/selection issue as much as a CSS one.

---

## 7. Shared CSS ownership, link order, and conflicts

### 7.1 Link combinations — clean partition today (positive finding)

Across all 249 pages, each screen links **exactly one** shared screen stylesheet (excluding font CSS and gallery `site.css`):

| Shared stylesheet | Pages linking it | Screen families | Custom props / `var()` refs / `!important` |
|---|---|---|---|
| `styles-v1.css` | **177** | 98 `v1-*` + 65 `v73-*` + 8 `sis-*` + 4 `feedback-*` + 2 `task-*` = 177 | 14 props / 17 `var()` / 0 `!important` |
| `styles-yuer.css` | **40** | All 40 `yuer-*` pages | 22 props / 34 `var()` / 0 `!important` |
| `styles-tools.css` | **17** | 7 `bank-*` + 10 `reward-*` | 0 props / 0 `var()` / 0 `!important` |
| `styles-lion.css` | **11** | All 11 `lion-*` pages | 16 props / 17 `var()` / 0 `!important` |
| `styles.css` | **4** | `home.html` + 3 `list-*` Tasks pages | 23 props / 42 `var()` / 0 `!important` |

- **0 / 249 pages link two shared screen stylesheets.** `site.css` is linked only by the 7 gallery shell pages (`index.html`, `page-v1.html`, `page-v73.html`, `page-tasks.html`, `page-tools.html`, `page-lion.html`, `page-yuer-module.html`). Iframe isolation (plus separate `styles-*` ownership) successfully prevents gallery chrome CSS from leaking into screens.

### 7.2 Cross-family class-name collisions — latent namespace hazard (Severity: Low today, Medium if combined)

Standalone single-class rules with the **same class name defined in multiple shared stylesheets with conflicting position/layout models** (**10 names**):

| Class name | `styles-tools.css` | `styles-lion.css` | `styles-yuer.css` / `styles-v1.css` | `styles.css` | `site.css` (gallery) |
|---|---|---|---|---|---|
| `.card` | `:50` `left:16px; width:358px; border-radius:20px` (position via `.tools *` absolute) | `:219` `position:absolute; left:19.25px; width:351.5px` | *(scoped variants)* | `:284` `position:relative` (normal-flow card!) | `margin:0; width:max-content` |
| `.chip` | `:64` `height:36px; border-radius:18px; background:#FBF0E3` | `:205` `height:33px; padding:0 15px; border-radius:17px` | — | — | `display:inline-block; padding:1px 7px; border-radius:9px` |
| `.cta` | `left:16px; top:462px; width:358px; height:48px` | — | — | absolute `top:870.75px` | — |
| `.nav` | — | `position:absolute; top:44px; width:100%` | — | — | `display:flex; flex-wrap:wrap; gap:6px 14px` (gallery caption links) |
| `.phone` | — | — | — | artboard `position:relative; width:var(--phone-w); overflow:hidden` | gallery phone **bezel** (`--bezel:17px`, outer rounded frame) |
| Others | `sheet`, `statusbar`, `statusbar__icons`, `statusbar__time`, `home-indicator` | also defined in multiple sheets with different `left`/`top` values | — | — | — |

- Because no page links two of these sheets today and screens render inside iframes, **zero collisions are active on the 249 screens**. But these are generic global names without family prefixes (`styles-lion.css` uses unscoped `.card`, `.chip` at L205–219 while other rules in `styles-lion.css` are scoped `.lion-01 .filters`); mixing two families' stylesheets on a shared component page (a likely future step if teams consolidate v1/tools/yuer into one design system) would immediately break positioning (`.card` changing from `absolute` to `relative`, `.cta` jumping to `top:462px`).
- Per-page inline `<style>` blocks on `sis-*` and `feedback-*` pages define **unscoped generic class names** like `.card`, `.tab`, `.cta`, `.hd-back` (e.g. `sis-week-01.html:10–36` defines `.card`, `.tab`, `.cta` with `left`/`top` at root level of `<style>`). They are isolated by their `<link>` partition today, but violate component encapsulation and rely on cascade order against `styles-v1.css` if `styles-v1.css` later adds an unscoped `.card` or `.tab` rule.

### 7.3 Cross-screen CSS sharing and local `@import` coupling

- **Sibling screen CSS linked across pages:** Several `lion` pages link another screen's stylesheet: `lion-02.html` links `assets/lion/lion-01.css`, `lion-05.html` links `lion-04.css`, `lion-09.html` links `lion-06.css`, `lion-10.html` links `lion-07.css`. That directly produces cross-screen phantom rules (e.g. `lion-07.html` has 40+ `.b10-*` classes defined in `lion-07.css` that never match its DOM, while `lion-10.html` links `lion-07.css` and defines/uses `.b07-*` — selectors cross-mixed across two event-detail screens) and makes a CSS edit for one screen silently affect another (violating `WORKER-BRIEF.md:262–263` screen file ownership spirit for CSS).
- **Local CSS `@import` chains — 17 per-page CSS files:**
  - `assets/v1/school-ranking-filter.css`, `school-custom-filter.css`, `school-network-filter.css` (+ `-1`), `school-stage-filter.css`, `school-district-filter.css`, `school-1.css` (**7 files**) begin with `@import url("school.css");` (and `school-network-filter` pages also have `sc-*` classes in markup not defined in `school.css` — see `orphanClassesUndefined` below).
  - **6** `assets/yuer/bank-02…05-*.css` and `bank-ethan-balance` / `bank-mia-balance` files begin with `@import url("bank-01-balance.css");` (6 files importing `bank-01-balance.css`).
  - **4** calendar per-page CSS files (`calendar-day-schedule.css` etc.) begin with `@import url("calendar-all.css");` (file size as small as 95 bytes + a couple overrides — i.e. some per-page CSS files are almost pure `@import` pointers).
  - Consequences: static tools that read `<link>`ed CSS without following `@import` misdiagnose positions (our own first-pass CSSOM walker had to recurse `CSSImportRule.styleSheet` to see `cal__*` positions), edits to `bank-01-balance.css` ripple across 7 bank pages at once, and base+override maintenance is hidden from `<head>` link order (overrides at top-level per-page CSS beat imported rules, which works only because `@import` is placed first).

---

## 8. Overall judgment: Figma design intent understood, or blindly pixel-copied?

**Verdict: a pixel-diff optimization pipeline with real-text output and solid font subsetting infrastructure, but weak component/token/auto-layout reconstruction and post-hoc coordinate patching that breaks a measurable subset of screens.**

What **is** understood and done well (should not be dismissed):
- Real HTML text on **249/249** pages (including Chinese copy), explicit `<br>` line breaks, **0 JavaScript** (follows brief), **0 missing HTML `src` or `<link href>` resources**, font subsetting into base64 WOFF2 that covers page text characters on every page's winning face (verified with `fontTools` `cmap` — 0 pages missing CJK/alphanumeric glyphs in winning Noto Sans TC faces), and inline SVG icons on **218/249** pages.
- Clean one-shared-stylesheet-per-screen partition (0 cross-family link mixing), iframe isolation of gallery bezel CSS from screen CSS, and `styles-v1.css` details like `text-spacing-trim: space-all` (`styles-v1.css:67`) and inline-run `position:static` reset (`styles-v1.css:91`) show genuine typographic investigation. Many screens (`v1-svip-membership-monthly`, `v1-competition-empty-state`, `v73-competition2-09`, `v1-quota-exhausted-free`) render visually very close to their Figma exports in side-by-side A/B.

Where implementation is **blind pixel-copying rather than design-intent reconstruction**:
1. **Structure = screen-space coordinates, not Figma auto-layout/components:** 90.0% of HTML elements are out-of-flow `absolute`/`fixed`, 234 pages set `.x * { position:absolute }`, grid on 6 pages and non-table flex on ~90 pages. Buttons are `<div>` (5,148 `<div>` vs 13 `<button>`), `<a>` mostly lacks `href` (71/91). Even simple tab rows and week columns are hardcoded `left` px lists with uneven steps and overlapping boxes.
2. **Tokens are per-pixel samples and curve-fitted stops, not shared design tokens:** 925 distinct hexes; official `--aim-*` tokens and `Figtree` have 0 adoption; brand grape `#8A59B8` and ink `#241E2B` 0 occurrences; `#895AB7` and `#ff884a` baked into shared stylesheets; 216 pages use 0 `var()`. Some divergence traces to Figma's own pixels vs the brand PDF (documented in README/brief) — a design-source governance gap as much as a code one — but near-1-bit variants and fitted 20-stop gradients are unambiguous fitter output.
3. **Typography sized to glyph ink boxes, not type scale:** 36.7% of font-size declarations fractional across 141 pages, 97% of distinct fractional sizes off half-pixel grid (`13.97px`, `14.01px`, `13.58px`, `35.22px` button label), `scaleX` distortion on 11 pages, `line-height:1` and `nowrap` used to pin glyph boxes. This breaks under text changes and clips labels today.
4. **Post-hoc patches on top of generated CSS create second-pass bugs:** generator emits wrapper components and absolute children, then appends page-space OCR `left/top` overrides at the bottom of CSS files (312 duplicate selectors on 58 pages) — putting children at `card_top + page_top` (`y≈1530` inside an 872px artboard -> invisible `保存證書` CTA labels) or page-space `left` inside a card (overlapping `×3` on `v73-competition-03`). Separately, the phone-frame post-processor rewrites inline `top`/`height` with 4,048 `!important`s (all from script), mis-sizes `card_w` on 3 pages, and leaves stale duplicate font `<link>`s and dead font CSS on 195 pages.

---

## 9. Prioritized recommendations — systematic fixes vs per-screen repairs

### Priority 0 — Fix first: restore invisible/missing labels, buttons, and nav elements (targeted per-screen + small generator rule)

| Scope | Action | Specific targets (verified in this review) |
|---|---|---|
| **Per-screen (P0, high visual impact)** | Fix page-space `left`/`top` written on nested children of positioned cards: either convert child `left/top` to **parent-relative** coordinates (`child_page_x − card_x`) or hoist children out as siblings of the card with `position:relative` on card content only. Never put page-Y `top` inside an already-positioned card/button. | 8 pages with off-artboard text: `v1-my-competition-certificate.html` (+`-claimed`, `-pending`), `v73-competition-06/07/08.html`, `v1-my-stars-1.html`, plus `v1-home.html` `感統挑戰` (`home__tc-head` past x=390). After fix, assert via Chrome `Range` rect that every visible CTA/title text node lies inside root bounds. |
| **Per-screen (P0)** | Position `.time` and `.page-title` explicitly (`left`/`top` matching Figma status bar and header) instead of typography-only rules; add `.time` / `.page-title` offset declarations or shared classes (`v1__status-time` etc.). | Same 6 certificate pages (`v1-my-competition-certificate-claimed.html:17,20`; CSS `my-competition-certificate-claimed.css:18–25,42`). |
| **Per-screen (P0)** | Restore missing `.home1__nav1..4` `<img>` elements using existing PNGs `assets/v1/home-1-nav1..4.png` (mirroring `v1-home-2.html` structure), and reconcile phone-frame fixed-bar offsets with bubble/mascot. | `v1-home-1.html` (add 4 tags referenced by `assets/v1/home-1.css:308–311`; PNGs already on disk). |
| **Per-screen (P0)** | Remove duplicate OCR `<p class="a11__t">` labels at L70–71 (keep styled `.a11__seg` component labels at L35–36, or vice versa — one text element per label). | `v73-activity-11.html` (eliminates 97%-overlap double text). |
| **Per-screen (P0)** | Fix orange-on-orange CTA label color on the one button (`color:#ff8647` on orange gradient) to white/brand-ink per Figma. | `v73-competition-03.html:45`, rule `assets/v1/v73-competition-03.css:161`. |
| **Systematic (P0 rule in generator)** | In `genpage.py` / merge step, **emit one CSS rule per selector** (merge base + fitted declarations into one block) and compute coordinates in the coordinate space of the positioned containing block. Add a CI check: fail build if any selector appears twice in a per-page CSS file with conflicting `left`/`top`. | Prevents recurrence of the 312 duplicated selectors on 58 pages and the `cta` L58/L74 override pattern. Also add CI check: no visible text `Range` rect ≥95% outside root bounds, and no `.x *` absolute inline `<b>` overlap. |

### Priority 1 — Font loading & subset hygiene (can be fixed 100% systematically in build scripts)

1. **Emit ONE per-page subset `<link>` last** (`genpage.py` / `fetch_v1_fonts.py --out`):
   - Remove the 5 duplicate `<link>` tags and the 15 extra distinct `-fonts.css` links (3 stale `v1-<slug>-fonts.css` on quota pages; 12 foreign `order-normal-fonts.css` etc. on `v73-*` pages).
   - Fix link order on the **19 pages** where non-font CSS follows `*-fonts.css` (11 Lion pages, 4 bank pages, 4 component pages) so every subset link is last among `<link>` stylesheets — cheap, zero visual regression risk, restores `WORKER-BRIEF.md` invariant.
2. **Rebuild subsets with `unicode-range` or merge before subsetting:**
   - Either add `unicode-range` (matching each subset's actual cmap) to `@font-face` blocks so earlier subsets only serve code points they cover, **or** (simpler and cleaner) collect all characters on the final HTML page and generate **exactly one** combined subset for each family+weight used on that page. That eliminates the **195 pages with 100%-shadowed font CSS** (~29.3 MiB redundant base64 CSS loaded) and removes dependence on `<link>` order to win font faces. Still ensure the single subset `<link>` stays last per brief.
3. **Load `Assistant` on the 8 `yuer-p01`–`yuer-p08` pages** (or change `styles-yuer.css` body font stack per page family): include `Assistant` weights used by the page in those pages' font subset rebuild. Fixes 226 Latin/digit text runs falling back to Noto Sans TC contrary to `styles-yuer.css:73–76` intent.
4. **Fix explicit system/typo families:**
   - Replace the `font-weight:350` at `assets/lion/lion-06.css:511` with an available weight (400 or 600).
   - Fix `'PingF TC'` → `'PingFang TC'` at `styles-tools.css:7`, then **add the inline-run `position:static` reset to `styles-tools.css`** (`styles-tools.css:18` `.tools *` rule — copy `styles-v1.css:85–91` reset for `.tools p > b, .tools span > b`, etc.), which fixes `<b>15</b>` overlapping `粒` on `reward-add-gift.html`.
   - Replace first-stack `PingFang TC` on 338 elements across 14 pages with the page's bundled CJK face unless intentional (they currently mix PingFang and Noto on Mac and shift fonts off-Mac). Check `v1-frame-1618870151.html` `Noto Sans TC Latin` stack (7 elements) — either link a face defining it or drop it from stack.

### Priority 2 — Bitmap UI chrome & icons (per-screen conversions, plus asset cleanup)

1. **Rebuild pure-bitmap UI components as real HTML+CSS with inline SVG icons:**
   - `sis-botbar.png` bottom nav on **6 `sis-*` pages** → HTML tab items (`<nav>` + `<a>`/`<button>` with real `首頁`/`發現`/`任務`/`我嘅` text + inline SVG or existing individual icon crops), keeping `sis-botbar` mascot as a separate decorative `<img alt="">` if needed.
   - `yuer-milestones.html:24–26,34` — 4 large bitmaps (`chips`, `stage`, `cats`, `sources`) containing all filter chip labels and body-card text → HTML chips and text cards; `yuer-babyhome.html:25,27` (`info` stats card and `grid` 8-feature grid) → HTML text/number fields and grid items with SVG icon crops. This makes dynamic values (`2027/03/05`, `165天`, `16週3天`) real text again.
   - Convert the 7 baked `yuer-pXX-head.png` back-button circles to an inline SVG back control overlaid on a CSS gradient header (`linear-gradient`) instead of a header PNG.
2. **Replace small bitmap icons with inline SVG where simple geometric icons** (106 pages currently have ≤64px bitmap `<img>` icons; prioritize the 10 pages with bitmap icons and 0 inline SVG). Keep complex illustration/photo crops as `<img>`.
3. **Asset hygiene:** remove or quarantine **160 unreferenced PNGs** (after verifying none belong to planned bonus/bonus-card variants; `home-1-nav1..4.png` must be **referenced, not deleted**), move **107 PNGs out of `assets/fonts/`** into appropriate `assets/<family>/img/` paths and update references, and delete or re-link the dead `yuer-frame.css` (reconcile its header comment with actual usage). Fix or remove the two 404 `*-bonus.png` `url()` rules (`svip-membership-monthly.css:217`, `vip-membership-monthly.css:219`) along with their unused `.ms__bonus*` rules.

### Priority 3 — Design tokens, text scale & layout architecture (systematic refactor — larger investment, do not hand-edit 249 screens individually)

1. **Establish one shared token layer** (`tokens.css` aligned to Figma variables where Figma diverges from brand PDF — reconcile with design owner first):
   - Decide explicitly whether v1/Lion screens follow **Figma sampled tokens** (`#ff884a`, `#895ab7`, `#000` ink, `#fff8f4` bg) or **brand-guideline tokens** (`#fe884a`, `#8a59b8`, `#241e2b`, `#fff8f3`); don't mix them per rule. Publish that decision into `styles-v1.css` / `styles-yuer.css` / `styles-tools.css` `:root` variables and replace hardcoded hexes with `var(...)` in per-page CSS (starting with shared component classes before touching inline `style=""`).
   - Collapse near-identical hex variants (1-unit R/B differences and pixel-fit border/background off-whites) to canonical tokens in a post-processing color-lint script. Keep multi-stop fitted gradients only where a CSS gradient truly can't match Figma (`README` already justifies 2D polynomial gradients for special cases), otherwise map brand CTA gradients to `--aim-gradient-*`.
2. **Stop font-size and color fitting below half-pixel granularity:**
   - Quantize `ocrfit`/`autotune` `font-size` outputs to a design scale or half-pixel steps (12, 13, 14, 15, 16, 17.5, etc.), forbid `scaleX` text distortion (fit tracking `letter-spacing` within a sane band or choose correct font face/weight instead), and fit positions to 0.5px grid — the 0.01px sizes (`13.97px`, `14.01px`) buy negligible visual benefit while destroying token consistency and causing overlaps (`font-size:17.18px` item label overlapping `×3`).
3. **Move repeated structures from absolute lists to flex/grid components — systematic at template level, per-screen for long tail:**
   - Prioritize high-value repeating patterns: weekday strip (`.dow`/`.num` on `sis-*` → `display:grid; grid-template-columns:repeat(7,1fr)`), top filter tabs (`.comp__tabs`, `.tabbox` `.tab` → flex row with `justify-content`/`gap` instead of `:nth-child` left lists), filter chip rows (flex `gap` with `overflow-x:auto` for scrollable chip strips instead of root-clipped absolute tabs that overflow to x=418/432), card lists (vertical flex with explicit `gap` instead of `top:133.75/217.25/301/384.75` chains).
   - Relax universal `.x * { position:absolute }` for new templates in favor of positioned named containers (like `.lion`/`.phone` approach); where absolute positioning must remain, apply it to component container classes and keep inline text children `position:static`.
4. **Clean text wrapping & ellipsis behavior:** replace bare `overflow:hidden` without `text-overflow:ellipsis` on fixed-width single-line labels (e.g. `.c-promo-n` on favourites pages) with `.v1__ell`-style ellipsis when Figma truncates, and widen `.qchip` boxes or reduce padding so 12px text fits without 6px clipping on `lion-08`/`lion-11`. Add `line-height` > 1 (e.g. 1.2–1.4) on multi-line body copy where safe.
5. **Semantics & accessibility (cheap systematic sweep):**
   - Convert CTA/button `<div>`s (113 leaf `cta`/`btn` elements are `<div>` vs 12 `<button>`) to `<button type="button">` (or `<a href="…">` with real target URLs on the 71 `<a>` currently missing `href`), without changing box styling (`appearance:none; border:0; font:inherit`).
   - Replace `<p class="page-title">` with `<h1>` (62 pages currently have `<h1>`) and `<p class="time">9:41</p>` with `<span>` inside status bar markup so time and button labels aren't paragraph text at the document origin.
   - Keep `alt=""` on decorative icons (686 `<img>` already have `alt` attributes — 0 missing `alt` is good), but give meaningful non-empty `alt` or adjacent text labels to content images/posters that currently carry text only inside pixels.

### Priority 4 — Phone-frame integration, tooling & CI (systematic scripts, not manual CSS edits)

1. **Run `apply_phone_frame.py` only on clean pre-frame HTML** (never re-frame already-framed files) and store non-destructive metadata (`data-orig-top`, `data-frame-delta`) instead of overwriting original inline styles with `!important`. Prefer CSS custom properties (`top: calc(var(--orig-top) + var(--frame-delta, 0px))`) or scoped classes over inline `top !important` so per-page CSS stays editable. Reconcile the 54 pre-existing `H0 ≠ figma_h` pages by identifying the earlier height mutation source before re-running.
2. **Fix `card_w.json` vs gallery iframe metadata** for `v1-competition-empty-state`, `v1-play-empty-state` (375→402), `v1-product-error-delisted` (392→402), and align `lion-01` gallery screen width (402) with its 390px `.lion` artboard (or add `.lion--wide` consistently if Figma source is 402 — verify source width 390 in `figma_map_local` before changing artboard). Exclude non-phone component artboards (`v1-status-bar-iphone` 54px tall, `v1-frame-1618870151` 161px, etc.) from forced 844px phone framing — render them at natural Figma size or inside a phone-context wrapper.
3. **Replace/repair `scripts/phantom_classes.py` and `scripts/orphan_classes.py`** for CI so they:
   - parse inline `<style>` (excluding `data-phone-frame`) and expand local `@import` files;
   - match **full selectors** against the DOM (or run in headless Chrome via `querySelectorAll` and CSSOM) rather than flagging single class names;
   - distinguish "ancestor scope absent" (cross-page CSS reuse) from "active scope, target class never in markup";
   - filter BEM modifiers (`--*`) and secondary hook classes when paired with a positioned `v1__*` class, and instead fail CI on **computed** unpositioned absolute elements with text and on visible text `Range` boxes outside root or overlapping another visible text node.
4. **Add headless Chrome build-gate assertions** across all 249 pages:
   - zero broken `<link>`/`<img>` targets (and warn on `url()` in selectors that DO match markup pointing to missing files);
   - zero visible text nodes with `Range` rect outside root (`>95%` clipped) or at root `(0,0)` unexpectedly (`time`/title overlap check);
   - zero unloaded specified first font families (`document.fonts` face set contains first stack family for every text element unless it's an explicitly approved system font);
   - subset `<link>` is the last stylesheet link and no page loads >1 distinct `-fonts.css` file.

---

### Appendix — Verification commands / artifacts produced in scratch (not committed)

All scratch scripts and JSON results are in `/tmp/review-B/`:
- Static/DOM/selector analyzers: `scan1.py`, `layout.py`, `colors_typo.py`, `typo_clean.py`, `a5_6_7_static.py`, `selector_audit.py` (with `cssselect`), `fonts_cov.py` (`fontTools` `cmap`), `decomp.py`, `misc_exact.py`, `final_metrics.py`, `img_audit.py` (Vision OCR via compiled `/tmp/review-B/ocr_bin` from `scripts/ocr.swift`).
- Headless Chrome runners: `runner.html` (layout/clipping/text Range boxes), `runner2.html` (CSSOM offset rules, `@import`, orphans, nested overflow, `<img>` overlaps), `runner3.html` (phrasing absolute runs & text collisions), `runner4.html` (active-scope zero-match selectors, unpositioned tags), plus targeted geometry/viewport/font checks (`bg_font`, `invis`, `same_ov`, `diag2`, etc.). All ran on `file://` URLs of `analysis/review-snapshot/site/` with `--allow-file-access-from-files` and wrote only to `/tmp/review-B/`.
- Original script cross-checks: `phantom_classes.py` and `orphan_classes.py` copied to `/tmp/review-B/`, `ROOT` pointed at snapshot `site/` and page list set to `card_w.json` keys; outputs saved to `phantom_orig_out.txt` / `orphan_orig_out.txt`.
- Read-only HTTP spot checks (`curl` status codes to `https://aimeee.roadlogica.com/figma/…`): `svip-membership-monthly-bonus.png` → 404, `vip-membership-monthly-bonus.png` → 404, `assets/fonts/feedback-list-add-fonts.css` → 200, `assets/tools/fonts.css` → 200.
