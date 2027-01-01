# Agent C — Screen Grouping & Taxonomy Review (Figma vs Built Audit Site)

Read-only review of the local review snapshot. No project/site files, servers, or `/Users/blee/src/aimeee` were modified; scratch scripts and contact sheets live in `/tmp/review-C/`. This file is the only repo deliverable.

## 1. Evidence base and measurement method

Primary local sources used:

- Live site mirror: `analysis/review-snapshot/site/` (`index.html`, six `page-*.html`, `site/ preview/v1/`, `detail/`, and built `<screen>.html` files). Every page was parsed programmatically (`<figure>`, `<p class="name">`, chip class, `<span class="kind">`, `<p class="note">`, `iframe src`, `<details class="dropped">`).
- Figma manifests & inventory scripts in `analysis/review-snapshot/manifests/` (`v1-20261229-manifest.json`, `lion-20261229-manifest.json`, `v1raw-screens-manifest.json`, `v1raw73-screens-manifest.json`, `lion-frames.json`, `yuer-module-local-manifest.json`, `tools-local-manifest.json`, `scripts/figma_inventory.py`, `scripts/build_figma_site.py`), plus `audit-sync/` (`EXPORT-QUEUE.md`, `v1-manifest.json`, `v1-metrics.json`, `yuer-manifest.json`), `source/*/manifest.json`, and `taskcomp-build/manifest.json`.
- Pixel comparisons on all 249 mapped Figma PNGs via `analysis/review-snapshot/figma_map_local.json` (`local_png`; all 249 exist on disk under `/tmp/figma-pngs/...`), unbuilt 1× preview PNGs in `site/preview/v1/`, and Tasks PNGs in `source/tasks-20261231/screens/` and `source/tasks-components-20261231/`.
- Pass-1 design-audit findings cited from `/Users/blee/src/aimeee/docs/design/design-language-extraction.md` (read-only): **K0** (lines 145–146, 423): "1,960 INSTANCE nodes exist but most are Apple status bar and home indicator... only 7 local components"; **K7** (three incompatible chip systems), **K9** (sticky action bar), **K10** (sheet: white surface, `r=28pt` top corners, `#000000 @ 40–60%` scrim), **K13** (empty state), six font generations (lines 150–175), 59 fill / 20 text styles unbound (line 424). These come from a 71-frame design-language audit, not a full node-tree export; no full Figma node tree is in the local snapshot.

Pixel metrics used below (so numbers are reproducible):

- Images are composited over white when RGBA (important: raw `convert('RGB')` turns transparent component corners black and inflates MAD by ~20), then downscaled with `BOX` to CSS point dimensions (1×) or to a fixed thumbnail width (`128px` or `96px`, aspect preserved, bottom-padded with white when heights differ).
- `MAD` = mean absolute RGB channel difference on 0–255 scale. `chg%` = share of pixels whose maximum channel difference exceeds 30. Diff bands are contiguous y-intervals (in CSS pt) where >0.5–2% of pixels in a row exceed that threshold (merged across gaps <6–14pt). Component template positions in the long Tasks frame were found by coarse-to-fine grayscale/RGB sliding search and verified at full 1× resolution.

Important builder-version caveat: `manifests/scripts/build_figma_site.py` (Dec 30 snapshot) is older than the live mirror pages (Dec 31 18:26). Live pages were patched by later scripts to add newly built screens/cards and rewrite `index.html` table rows — which explains why card grids and `index.html` rows mostly agree with each other while some `page-*.html` `<p class="sub">` and `<p class="note">` strings and `detail/` pages were left behind. References to code line numbers below are to the snapshot script where the logic is readable; live mirror outputs are cited from the HTML itself.

---

## 2. Page-level reconciliation: Figma top-level layers vs headers vs cards vs index

### 2.1 Master reconciliation table

`已建立` in every `<p class="sub">` and `index.html` sub is computed as `已驗證 + 偏差 + 待重驗` (snapshot `build_figma_site.py:372-373`).

| Figma page (`page-*.html`) | Figma `頂層圖層` (index & sub) | `index.html` row: 已記錄 / 已驗證 / 偏差 / 未建立 / 待讀取 / 待重驗 | Actual `<figure>` cards: chip counts (built cards = iframes) | Unique iframe HTML files | Excluded `<details>` count | Sub `<p class="sub">` vs grid & index |
|---|---|---|---|---|---|---|
| `v73` — v1.0 迭代一（7.3） | 7 | 65 / 63 / 2 / 0 / 0 / 0 | 65 cards: 63 已驗證, 2 偏差 | 65 | 0 (3 top-level containers not exported/segmented are not listed anywhere) | Sub matches grid (`已建立 65 · 已驗證 63 · 偏差 2`) and index row. `已記錄 65` ≠ `頂層圖層 7` because cards are inner screens cut from 4 of 7 sections. |
| `tasks` — Tasks | 10 | 10 / 6 / 0 / 4 / 0 / 0 | 10 cards: 6 已驗證, 4 未建立 (all 4 未建立 have `元件` badge) | 6 | 0 | **STALE**: sub says `已建立 4 · 已驗證 4 · 未建立 6`, contradicting its own grid (`6 / 4`) and `index.html` row (`6 / 4`). Note also stale. |
| `v1` — v1.0 Ready for dev | 202 | 125 / 98 / 11 / 15 / 0 / 1 | 125 cards: 98 已驗證, 11 偏差, 15 未建立, 1 待重驗 | 110 (110 built cards, all unique srcs) | 75 (`已排除 75 個圖層（標註、連線、分區總覽、畫布文字標籤）`) | Sub matches grid (`已建立 110 · 已驗證 98 · 偏差 11 · 待重驗 1 · 未建立 15`) and index row. `202` top-level = 125 cards + 75 excluded + **2 unexported layers not listed by name anywhere**. Header note stale/misleading (see below). |
| `lion` — Lion + Sun | 23 | 23 / 18 / 5 / 0 / 0 / 0 | 23 cards: 18 已驗證, 5 偏差 | **11** (`lion-01..11.html`) | 0 | Sub matches card chips and index row, but `已建立 23` counts 23 cards that point to **11 unique built pages** (12 duplicate cards). |
| `yuer-module` — 育兒模組 | 35 | 23 / 18 / 0 / 5 / 0 / 0 | 23 cards: 18 已驗證, 5 未建立 (all 5 `元件`) | 18 | 3 (all 3 are sections, yet summary label says `標註、連線、分區總覽`) | Sub matches card chips (`已建立 18 · 未建立 5`) and index row, **not** `頂層圖層 35` (`18+5=23`). Cards mix nested screens, grouped instances, and top-level screens. Note ends with stale `整頁未建立。` |
| `tools` — 工具 | 39 | 39 / 39 / 0 / 0 / 0 / 0 | 39 cards: 39 已驗證 | 39 | 0 | Sub, grid, index all match (all 39 built). Note's `平均 2.45%` is slightly stale vs actual mean of displayed card diffs = **2.40%** (n=39). |
| **Total (`index.html`)** | **316** | **285** recorded: 242 / 18 / 24 / 0 / 1 | **285 figures**: 242 已驗證, 18 偏差, 24 未建立, 1 待重驗 (**261 built cards**) | **249** (zero HTML shared across different pages) | 78 details + 2 unaccounted on v1 | Index sub `已建立 261` = 242+18+1 is internally consistent with the 285 cards; `已記錄 285` vs `頂層圖層 316` gap of 31 is unexplained on the page itself. |

Other cross-checks on `index.html` and `site/`:

- Column sums of the `index.html` table are `[頂層圖層 316, 已記錄 285, 已驗證 242, 偏差 18, 未建立 24, 待讀取 0, 待重驗 1]`, matching the sub string (`Figma 頂層圖層 316 · 已建立 261 · 已驗證 242 · 偏差 18 · 待重驗 1 · 未建立 24 · 待讀取 0`). The table has no total row and never explains why `頂層圖層 316` ≠ `已記錄 285`.
- `261` built cards reduce to **`249` unique HTML files** because Lion renders 11 files 23 times (+12 cards). This is the exact provenance of the "249 screens": `figma_map_local.json` has 249 entries and `analysis/figma-audit/figma-audit-249.json` has 249 rows, with zero cross-page iframe sharing across the six pages.
- `site/` root has exactly 250 non-`page-*` HTML files = the 249 built screen files + `tools-gallery.html`. `site/detail/` has only **200** detail pages: there are 212 `詳情` links across all pages (v73 65, lion 23, tasks 4, tools 22, v1 98, yuer-module 0), which resolve to 200 unique targets because Lion's 23 links point to 11 unique files (65 + 11 + 4 + 22 + 98 = 200). The **49 newer built unique screens** (12 v1 new, 17 tools new, 18 yuer-module, 2 tasks new = 49) have `開啟 ↗` only and no `詳情` link, so there are **0 broken links**, but detail coverage and prev/next navigation are inconsistent across cards.

### 2.2 Stale or inaccurate `<p class="note">` narratives

- **`page-tasks.html`**: note says `十個頂層圖層：四個已建立的畫面、一個未建立的長畫面、五個元件集。` Stale: `03 Day 1 · 摸摸我的小臉` (long artboard) and `C01 Day 1 · 每日完成` are now both built and verified (`2.13%`, `5.80%`); 4 remain 未建立 and all 4 are small inner components. `scripts/figma_inventory.py:34` still records `C01 Day 1 · 每日完成` as `kind: component` even though its 4× export is a full `390×883` completion screen.
- **`page-yuer-module.html`**: header note ends with **`整頁未建立。`** ("entire page unbuilt") while all 18 screen cards on the page are built and `已驗證` (1.71–5.64%). It also says `頂層是三個分區、3 個畫面...和 28 個元件實例` (=34 exported items), omitting that 35 − 34 = **1 additional non-exported component instance** accounts for the 35th top-level layer (29 component instances total, 28 exported).
- **`page-v1.html`**: note says `98 張就是已建立的 98 個畫面（全部仍在 Figma，名稱多有更改）` and `12 張是全新的畫面——「姐姐日程」八個、「改善意見」四個`.
  - The 12 new frames (`姐姐日程` 8 + `改善意見` 4) are **now built and verified** and sit in the same 125-card grid, so a reader comparing note (`98` built, `12` new unbuilt) with sub (`已建立 110`) sees conflicting numbers.
  - `名稱多有更改` ("names mostly changed") is contradicted by the manifest: all 98 `match == 'built'` rows have `by == 'name'` and `r['name']` equals `v1raw-screens-manifest.json`'s Chinese `title` for **98 of 98** (`r['label']` is the ASCII slug such as `v1-pick-ai-mum`, not an old Chinese name).
  - Note says `15 張有 2–8% 的差異...需重新匯出 4x 核對`, matching manifest `state == 'edited'` = 15 rows, but on the site only **1** card (`Container-2`, 2.565%) carries `待重驗`; the other 14 are 4 hidden `Connector line` rows in `<details>` and 10 unbuilt `元件` rows shown with plain `未建立` and no edited hint.
- **`page-lion.html`**: header note says `22 個與已建立畫面完全相同（同一設計在頁面上有重複畫面），1 個（活動）由 390 加闊至 402 pt`. In `lion-20261229-manifest.json` the `match` field actually has **`identical: 17`** and **`near: 6`**: the widened 402 `活動` frame itself is tagged `identical` (`match_diff: 0.0`, computed on the shared left 390pt), and the 6 `near` rows are 5 `Chat-答案已生成` (`match_diff` 0.0177–0.0194) plus 1 `屋苑`→`lion-05` (0.0053). Even the "完全相同" summary and the card `重複畫面` notes use different criteria (12 cards carry the note — exactly the 12 repeat cards beyond the first card for each iframe — while the prose says 22).

---

## 3. How Figma layer types, matching, and status chips produce the audit numbers

### 3.1 Exact partition of v1's 202 top-level layers

`v1-20261229-manifest.json` contains `frames` for the **200** top-level layers that produced a 1× PNG on Dec 29 (202 selected − 2 that exported no file = 200). Its `kind` field has **only three values**: `screen` 111, `component` 73, `section` 16. It does **not** distinguish Figma `FRAME`, `INSTANCE`, `COMPONENT`, `COMPONENT_SET`, `SECTION`, or `TEXT` nodes — `kind` is a coarse export classification, later patched only by name prefix in the builder (`Connector line*` → connector, `标注`/`標註` → note). Evidence:

- 22 `Connector line*` rows were typed as 20 `component` + 2 `section` (`Connector line-13` 2817×191 and `Connector line-9` 233×2486 have `kind: section`).
- 8 `标注*` notes were typed `kind: component`.
- 16 small text-label-like layers (`首頁` 228×111, `機構` 233×111, `AI入口` 336×103, etc.) and 3 wider label pills (`我的收藏`/`我的比賽`/`我的米星` 468–472×112) were typed `kind: component`.
- `系统创建的日程` (`385×599`, `kind: screen`) is visually a black flow-diagram wireframe box with a white border and arrow (confirmed from `preview/v1/系统创建的日程.png`), not a phone screen; `疑問` (`493×212`, `kind: component`) is visually a red QA sticky note (`疑問點：每個課程下還有具體的套餐嗎？...`).

Exact reconciliation of the **200 manifest rows → 125 live cards + 75 `<details>` excluded items**:

| Manifest `kind` (after name-prefix connector/note reclass) | Built → cards (all rendered as phone screens) | Unbuilt → `元件` cards | Unbuilt → no-kind-span cards | Excluded in `<details class="dropped">` | Total exported rows |
|---|---|---|---|---|---|
| `screen` | 106 (94 `match=built` + 12 `match=none` new screens) | 0 | 4 (`功能开发中弹窗` 392×852, `比賽-排序` 375×812, `比賽-时间筛选` 375×812, `玩樂-排序` 375×812) | 1 (`系统创建的日程` 385×599, in bare names) | **111** |
| `component` | **4 promoted to phone screens**: `Container` (390×499), `Frame 1618870151` (390×161), `IMG_1142 1` (390×496), `Status Bar - iPhone` (402×54) | 11 | 0 | 58 (20 connectors + 8 `标注` + 30 bare components) | **73** |
| `section` (includes 2 connectors) | 0 | 0 | 0 | 16 (14 sections + 2 connectors labelled `分區`) | **16** |
| **Total** | **110** (94+4 manifest-built + 12 new) | **11** | **4** | **75** | **200** (+2 unexported = **202** top-level) |

The 75 excluded items break down exactly into: 14 `（分區）` real sections/containers + 2 `（分區）` mislabelled connectors + 20 `（連線）` connectors + 8 `（標註）` notes = 44 labelled items, plus **31 bare-name items**: 16 small label components (~213–336×103–111), 3 wider label pills (468–472×112), 6 wide flow/option strips (`地區` 1108×323, `分類篩選` 1540×329, `時間篩選` 1128×371, `校網` 1525×309, `階段` 1948×274, `添加上限` 845×380), `系统创建的日程` (385×599 wireframe box), `疑問` (493×212 QA sticky), and **4 medium/larger component groups** (`天赋测试 0.5版本实现` 1090×977, `无天赋报告` 942×683, `自创的日程` 240×386, `有天赋报告` 209×141). Of the 14 real sections, only **7** are large multi-screen sections (`任務包` 4407×5717, `課程机构` 3763×8623, `我嘅 0.5版本实现` 4600×2845, `活动` 5162×3075, `比賽支付報名` 4513×1311, `診所-2.0` 2511×2293, `學術資源` 4299×1834); the other 7 are 5 wide label/flow-strip containers (`年齡` 2020×302, `榜單` 2333×221, `排序` 2848×216, `自选` 2483×269, `自選` 2769×209), 1 narrow sliver (`我的比賽-1` 133×3171), and `AI Artwork` (2009×1069 artwork board).

Consequences:

1. **Figma's own feature sections are thrown away.** The 7 large sections on v1 group related screens (`任務包`, `課程机构`, `我嘅 0.5版本实现`, `比賽支付報名`, `活动`, `診所-2.0`, `學術資源`), yet the site excludes them and renders all 125 cards in one flat ungrouped flex-wrap grid. The only grouping left on the site is display-name text.
2. **Built components become "screens", unbuilt components become "missing screens".** Because snapshot `build_frames()` calls `screen(...)` (default `kind="screen"`) for every `match == 'built'` row and `missing(..., kind, ...)` for `match != 'built'`, `Status Bar - iPhone` (402×54, diff `0.00%`) and a 161pt-tall date/time row (`Frame 1618870151`, `5.99%`) are built and counted as verified phone screens inside phone bezels, while `Container-1` (480×223 membership-card board) is a `未建立 元件` card and four other medium components (`天赋测试...`, `无天赋报告` etc.) are silently buried in "畫布文字標籤". Along with `Container-2` (390×838 schedule-timeline fragment on black, manifest `kind=screen`, `待重驗`), at least **5 of the 110 built v1 cards are partial widgets/components rather than full phone screens**.
3. **Two unexported layers vanish from accounting.** `202` top-level is asserted in prose and header, but 2 layers produced no 1× PNG, have no entries in `manifest['frames']`, no cards, and no `<details>` entries. Only 200 layers are individually traceable.

### 3.2 Status logic, two incompatible diff metrics, and the 100× EXPORT-QUEUE unit bug

- `match` (`built` 98, `exported` 90, `none` 12 in manifest) is a **Dec 29 1×-PNG-to-old-export matching result**, not a build check on today's site. The site builder maps `match == 'built'` → build a card for `r['key']`, and `match != 'built'` → `missing()`. Later patch scripts added built cards for the 12 `none` screens (`sis-*`, `feedback-*`) and the 2 new Tasks screens.
- `state` in `v1-manifest.json` is a **Figma 1×-vs-old-export** comparison (`same` 173, `edited` 15, `new` 12; `edited` threshold ≈ `pct96_half` > 2). `pct96_half` is already expressed in percent units (`Container-2` = `2.565` meaning 2.565%; `一个BB` = `5.35` meaning 5.35%). Only `match == 'built' and state == 'edited'` becomes site chip `待重驗` (`changed`, diff shown as `—`). Site `已驗證`/`偏差` chips, by contrast, compare **built HTML vs 4× Figma PNG** against `LIMIT = 6.0`. Thus `待重驗` (2.565% Figma-vs-old-1× half-size diff) and `偏差` (>6% HTML-vs-4× diff) measure different comparisons at different scales and thresholds inside one status vocabulary.
- **Verified 100× unit misread in `audit-sync/EXPORT-QUEUE.md` Batch 2** ("changed frames needing 4× re-export (1× drift 2–8%)"): it multiplied `pct96_half` decimals by 100. Comparing `v1-metrics.json` / `v1-manifest.json` with `EXPORT-QUEUE.md`:

| EXPORT-QUEUE Batch 2 claim | Actual `pct96_half` (percent) | Manifest `state` | Layer type & `pt` in Figma |
|---|---|---|---|
| `疑問 (6.9%)` | **0.069%** | `same` | `kind=component`, 493×212 red QA sticky note |
| `榜單 (4.8%)` | **0.048%** | `same` | `kind=section`, 2333×221 label/flow strip (not the 390×848 `學校-榜單篩選` screen, whose value is 0.0) |
| `階段 (8.0%)` | **0.08%** | `same` | `kind=component`, 1948×274 wide strip (not `學校-階段篩選` 390×848 screen, 0.0) |
| `年齡 (4.6%)` | **0.046%** | `same` | `kind=section`, 2020×302 wide strip (not `玩樂-年齡篩選` 402×874 screen, 0.0) |
| `自选 / 自選 (5.8 / 3.1%)` | **0.058% / 0.031%** | `same` | `kind=section`, 2483×269 / 2769×209 strips (not `自選篩選` screens, all 0.0) |
| `比賽-时间筛选 (2.2%)` | **0.022%** | `same` | `kind=screen` 375×812, **unbuilt** (`match=exported`), not a built screen with drift |
| `我的收藏-內容失效狀態 v1 (2.0%)`, `搜索結果展示 v1 (2.0%)` | **0.02%** | `same` | Real screens, but unchanged in that metric (`state=same`) |
| `首页-2 (5.7%)` | **0.057%** (`首页-2` 390×1659) | `same` | Real screen, unchanged in that metric |
| `系统创建的日程 (3.5%)` | **0.035%** | `same` | `kind=screen`, 385×599 flow wireframe box (excluded bare from cards) |

The genuine 15 `state == 'edited'` layers are: 4 connectors (`Connector line-5, -7, -11, -21`), 1 built partial widget (`Container-2`), and 10 small components (`零个/一个/两个/两个以上BB` 5.35–5.69%, `个性化问候` ×2 5.17–6.28%, 371×84 toast/feedback pills ×4 at 6.435%). Small components with 1× antialiasing/position shifts dominate the list — not 12 changed phone screens. Also `EXPORT-QUEUE.md` Batch 3 still queues all 6 Tasks items as unbuilt, whereas 2 (`C01`, `03`) are now built and 4 are inner components.

---

## 4. Screen families, master templates, overlays, and duplicates (pixel-verified)

### 4.1 Tasks page (`Tasks`, 10 top-level layers)

Live grid: 6 built cards (`已驗證`) and 4 unbuilt `元件` cards — not the sub/note's "4 built + 6 missing / 5 component sets".

| Top-level layer (`figma_inventory.py` order) | Manifest/inventory `kind` | Live card status & slug | CSS size (pt) | Conceptual role |
|---|---|---|---|---|
| `Day 1 · 任務 2 · 孩子還不想做` | `component` | 未建立 `元件` | 318×30 (export 1272×120, 4×) | **Inner component**: reluctance accordion header pill (`♥ 孩子還不想做？` + chevron) |
| `Day 1 · 步驟 3 · 反應與回應` | `component` | 未建立 `元件` | 318×112 | **Inner component** of Step 03 card (2 option buttons + response hint box) |
| `Day 1 · 步驟 2 · 反應與回應` | `component` | 未建立 `元件` | 318×112 | **Inner component** of Step 02 card |
| `Day 1 · 步驟 1 · 反應與回應` | `component` | 未建立 `元件` | 318×112 | **Inner component** of Step 01 card |
| `C01 Day 1 · 每日完成` | `component` (**wrong**) | 已驗證 2.13% (`task-c01-day1-done.html`), rendered as phone screen with no `元件` tag | 390×883 | **Full screen** (completion/celebration screen: `你今天完成了…` card, `連續第 2 天` streak button, secondary button) |
| `03 Day 1 · 摸摸我的小臉` | `screen` (note: `內含多個畫面狀態`) | 已驗證 5.80% (`task-03-day1-face.html`) | 390×2951.61 | **Exploded multi-state artboard** of ONE Day-1 task detail screen (3 step cards stacked with different accordion/response states visible simultaneously) |
| `027 任務清單 · 全部完成` | `screen` (`key=list-027`) | 已驗證 4.10% (`list-027.html`) | 390×990 | State variant of task-list master (`全部完成`) |
| `023 任務清單 · 進行中` | `screen` (`key=list-023`) | 已驗證 3.55% (`list-023.html`) | 390×1032 | State variant of task-list master (`進行中`) |
| `020 任務清單 · 剛開始` | `screen` (`key=list-020`) | 已驗證 3.13% (`list-020.html`) | 390×1074 | State variant of task-list master (`剛開始`) |
| `Home School — 認識自我與個性探索` | `screen` (`key=home`) | 已驗證 3.53% (`home.html`) | 390×1196 | Full-screen template (task-pack home/landing) |

**Direct proof that the 4 component sets are inner parts of the step cards** — template matching each 4× component PNG (alpha-composited over white, scaled to 318pt wide) inside `task-03-day1-face.png` (`390×2951.61` at 1×):

| Component slug | Matched position on `task-03` at 1× (x, y pt) | Matched size (pt) | Best RGB MAD after alpha compositing |
|---|---|---|---|
| `taskstep1-response` | (36, 977) | 318×112 | **0.00** (pixel-exact sub-region) |
| `taskstep2-response` | (36, 1609) | 318×112 | **1.20** |
| `taskday2-child-reluctant` | (36, 1730) | 318×30 | **1.21** |
| `taskstep3-response` | (36, 2327) | 318×112 | **3.28** |

- `x=36` is exactly the inner horizontal margin `(390 − 318) / 2 = 36pt` inside the 3 step cards. In side-by-side visual crops (`/tmp/review-C/task_comp_side.png`), Step 01 shows `孩子指向自己的鼻子` selected + `你找到自己的鼻子了。`; Step 02 shows `孩子摸或指出一個部位` selected + `你摸到自己的耳朵了。` with the `孩子還不想做？` accordion **expanded** below it (matching the component's chevron-up header at y=1730); Step 03 shows `孩子指出一個部位` selected + `你選了這裡，我也找到了。` while Step 01's `孩子還不想做？` is **collapsed** (`v` chevron).
- So `03` is a **design specification board** that stacks mutually exclusive runtime states of the same screen vertically (expanded vs collapsed accordion states and different per-step chip selections at the same time). Its 2952pt height is a spec-board dimension, not a device viewport. Building and verifying it as one 2952pt scrolling page (`task-03-day1-face.html`) treats a state-spec sheet as a runtime screen.
- The 3 task-list frames are **1 master + 3 progress states**: `020` vs `023` MAD=6.40 (`chg%` 7.8 — checkmarks/progress bar and collapsed completed rows; height 1074→1032); `020` vs `027` MAD=20.5 (height 1074→990 as completed cards collapse). `C01` is a separate completion result layout (MAD 28–33 vs list screens).
- **Orphan component HTML already exists**: `taskcomp-build/` contains 4 built fragment HTMLs (`taskday2-child-reluctant.html` 1014 B, `taskstep1/2/3-response.html` ~1337–1339 B, titles matching the 4 component names) built from `source/tasks-components-20261231/manifest.json` (same 4 slugs/sizes; `taskcomp-build/manifest.json` also lists `dir`). They are **not** referenced on `page-tasks.html`, which still shows the 4 components as `未建立` — and conceptually they are partials of the task-detail card, not standalone screens.
- **Conceptual count for Tasks (10 layers)**: **4 full-screen templates** (Home landing; task-list master with 3 progress states; Day-1 task-detail master behind `03`; `C01` completion screen) + **2 inner component definitions** (response-selector component with 3 step copy variants; reluctance accordion component with expanded/collapsed states) covering the 4 small component artboards + 0 genuinely missing standalone phone screens + 1 exploded multi-state board (`03`) + 1 mislabelled full screen (`C01`).

### 4.2 Lion + Sun (`Lion + Sun`, 23 top-level layers → 11 built pages)

`lion-20261229-manifest.json` `key` mapping and live cards (`key` multiplicity across the 23 frames; 23 cards point to only 11 unique `lion-XX.html` iframes):

| Built iframe (`key`) | # of Figma frames / cards mapped | Frame names & sizes on Figma (`lion-20261229` `css`) | `match` values (`match_diff`) | Live card statuses (diff %) | Duplicate notes on cards |
|---|---|---|---|---|---|
| `lion-01` | 1 | `活動` [402×874] | `identical` (0.0) | 1× 已驗證 (4.38) | Has 402 black-strip note; **no** duplicate note |
| `lion-02` | 1 | `活動` [390×874] | `identical` (0.001) | 1× 已驗證 (4.53) | None |
| `lion-03` | 2 | `屋苑` [390×848], `機構` [390×848] | `identical` (0.0027, 0.0006) | 2× 已驗證 (both 4.12) | 1 (`機構` card: `與「屋苑」內容完全相同`) |
| `lion-04` | 2 | `屋苑` [390×848], `機構` [390×848] | `identical` (0.0017, 0.0006) | 2× 已驗證 (both 4.26) | 1 |
| `lion-05` | 2 | `屋苑` [390×848], `機構` [390×848] | `near` (`屋苑` 0.0053), `identical` (`機構` 0.0042) | 2× 已驗證 (both 3.81) | 1 |
| `lion-06` | **4** | `屋苑詳情` [390×1428] ×1 + `機構詳情 - 香港樂活師子會` [390×1428] **×3** | all `identical` (0.0015–0.0043) | **4× 偏差, all 6.24%** | 3 (`機構詳情` cards all say `與「屋苑詳情」內容完全相同`) |
| `lion-07` | **4** | `屋苑詳情` [402×1918] ×1 + `機構活動詳情 - Rosewood Cheerleading Team` [402×1918] ×3 | all `identical` (0.0014–0.0015) | **4× 已驗證, all 5.59%** | 3 |
| `lion-08` | **4** | `Chat-答案已生成` [390×928] **×4** | all `near` (0.0193–0.0194) | **4× 已驗證, all 5.97%** | 3 (all 4 cards have identical display name) |
| `lion-09` | 1 | `機構詳情 - 香港新時代獅子會` [390×1428] | `identical` (0.0022) | 1× **偏差 6.94%** | None |
| `lion-10` | 1 | `機構活動詳情 - Rosewood Cheerleading Team` [402×1918] ×1 | `identical` (0.0014) | 1× 已驗證 (3.77) | **None** (first card for `lion-10`, despite 4 frames with that name) |
| `lion-11` | 1 | `Chat-答案已生成` [390×928] ×1 | `near` (0.0177) | 1× 已驗證 (5.81) | **None** (5th `Chat-答案已生成` card on page) |
| **Total** | **23** | `key` counts: `lion-01:1, 02:1, 03:2, 04:2, 05:2, 06:4, 07:4, 08:4, 09:1, 10:1, 11:1` | `identical` 17, `near` 6 | 18 已驗證, 5 偏差 | Exactly **12** cards have `重複畫面` note = the 12 repeat cards beyond the first card per iframe |

Verified answers to specific Lion questions:

- **Which cards have 3 identical entries**: `機構詳情 - 香港樂活師子會` appears as **3 identical cards** (same name, same `lion-06.html` iframe, same 6.24% diff) and shares its iframe with a 4th card (`屋苑詳情`), making 4 identical-iframe cards under `lion-06`. Likewise `lion-07` has 3 identical-name `機構活動詳情 - Rosewood Cheerleading Team` cards + 1 `屋苑詳情` = 4 cards on one iframe, and `lion-08` has **4 cards all named `Chat-答案已生成`** on one iframe (with a 5th `Chat-答案已生成` card pointing to `lion-11`).
- **5 cards over 6%**: `5` 偏差 cards = **4 cards of `lion-06` (6.24%) + 1 card of `lion-09` (6.94%)**. So 5 red/amber chips on the grid correspond to **only 2 unique built pages failing**; conversely `lion-08` has 4 cards at 5.97% (one small regression pushes 4 cards over 6% simultaneously). In unique-page terms Lion is **9 of 11 built pages verified and 2 drifted**, not "18 verified / 5 drifted".
- **Widened 390→402 frame with black strip**: `lion-20261229` records `活動` at `css [402,874]` → `key: lion-01` with note `畫面由 390 加闊至 402 pt：左邊 390 pt 與已建立畫面逐像素相同，右邊 12 pt 為純黑邊`. On the live card, `<iframe src="lion-01.html" width="402">` and `.phone__screen` width are set to **402px**, but `figma_map_local.json` for `lion-01.html` is the original `390×874` (1560×3496 px) export (`css [390,874]`). So a page built at 390pt is framed in a 402px phone slot because of the widened duplicate's dimensions.
- **`屋苑` / `屋苑詳情` placeholder note is verified**: `機構` and `屋苑` pairs point to identical iframes with identical card diffs (`lion-03/04/05`); `屋苑詳情` and `機構詳情 - 香港樂活師子會` share `lion-06` and `屋苑詳情` also shares `lion-07` with `機構活動詳情`. The header note (`「屋苑／屋苑詳情」目前是「機構…」的複製，還沒有新設計`) matches the mapping. This is **copy-paste placeholder reuse** by the designer, not new estate-specific design.
- **Canonical Lion PNGs themselves contain variants and overlays**: inspecting the 11 mapped Figma PNGs in `figma_map_local.json` shows `lion-02` (390×874) is a `分類` bottom-sheet artboard over a dimmed activity feed; `lion-03` vs `lion-04` are list content variants (MAD 11.24, diff bands in rows y=187–584); `lion-08` vs `lion-11` are two Chat answer text variants (MAD 5.02, diff bands y=450–462 and 546–720); `lion-06` vs `lion-09` are different org detail layouts (MAD 37.45). Cross-page reuse: `lion-08`'s canonical Figma PNG vs v1 `Chat-答案已生成` Figma PNG (390×928) has MAD 9.3 (`chg%` 7.49) — the same Chat conversation screen reused on the Lion page.
- **Conceptual Lion model**: 23 Figma layers → **11 built HTML files** → roughly **5–7 full-screen/overlay templates** (activity feed; `分類` bottom-sheet overlay; estate/org list master with data variants; org/club detail template with 2 header/body variants; activity detail master with poster/content variants; plus Chat screen shared with v1) once placeholder copies and same-iframe repeats are collapsed (range reflects imperfect correspondence between old `lion-XX` slugs and newly named Figma frames).

---

### 4.3 `v1.0 Ready for dev` — master + state/data families

#### A. `姐姐日程` (`sis-*`, 8 frames, all 390×900, 4× PNGs, all built & `已驗證` 2.15–4.26%)

Top segmented control on all 8 frames has **4 tabs: `日程`, `放假`, `家務`, `小朋友紀錄`**. Only **3 tabs have frames** — **`家務` has no separate frame** (confirmed visually on all 8 thumbnails; `日程` is active on 6, `放假` on 1, `小朋友紀錄` on 1).

| Slug | Figma frame name (site card name) | Week range / selected day | Key body content | Pairwise pixel facts (1× BOX resize to 390×900) |
|---|---|---|---|---|
| `sis-week-01` | `姐姐日程 · 01 每週日程` | `12月28日–1月3日`, day `2` (Sat), `1月2日（星期六）` | `2 項安排` (`09:00 接小朋友`, `14:00 買餸`) + gradient `開始日程` CTA; `日程` tab active; bottom app tab bar; **no** green banner | Baseline. vs `03 已加入`: MAD 13.58, chg 16.6%, bands y≈268–592 & 632–674pt |
| `sis-week-03-joined` | `姐姐日程 · 03 已加入` | Same week `12月28日–1月3日`, same day `2` | Adds green banner **`✓ 已加入姐姐日程`** and a 3rd item **`10:30 準備燈籠材料`** (`3 項安排`), same CTA | vs `sis-week-01`: bands start at y≈268pt (banner insertion + list reflow), CTA band y≈632–674 |
| `sis-week-prev` | `姐姐日程 · 上一週` | `12月21日–12月27日`, day `26`, `12月26日（星期六）` | Empty state `0 項安排` / `當日未有安排`, **no CTA, no banner** | vs `sis-joined-prev`: **MAD = 0.0, chg% = 0.0 (pixel-identical)** |
| `sis-week-next` | `姐姐日程 · 下一週` | `1月4日–1月10日`, day `9`, `1月9日（星期六）` | Same empty-day layout | vs `sis-joined-next`: **MAD = 0.0 (pixel-identical)**; vs `sis-week-prev`: MAD 1.31, chg 1.5% confined to y=143–158 (week range text), 208–220 (day numerals), 272–287 (date title) |
| `sis-joined-prev` | `姐姐日程 · 已加入 · 上一週` | Same as `上一週` | **No green banner despite `已加入` in name** | Exact pixel duplicate of `sis-week-prev` (misleading name or designer failed to apply joined state) |
| `sis-joined-next` | `姐姐日程 · 已加入 · 下一週` | Same as `下一週` | **No green banner despite `已加入` in name** | Exact pixel duplicate of `sis-week-next` |
| `sis-child-records` | `姐姐日程 · 小朋友紀錄` | Date carousel `12月28日` (`今日 · 星期一`) | Child switcher chips `Ethan` (selected) / `Mia` / `Chloe`; mascot empty card `Ethan 今日未有紀錄`; `小朋友紀錄` tab active | vs `sis-week-01`: MAD 13.63, chg 16.7%, bands y≈3.1–11.5% (header/tab), 140–555pt (body), 808–867pt (tab bar highlight region) |
| `sis-holiday` | `姐姐日程 · 放假` | — | `休息日與假期`: `Siti` carer row (`逢星期日`), `放假申請` card with `✓已同意` and `1月7日 → 1月13日`, `對話` button, `管理假期` buttons; `放假` tab active | vs `sis-week-01`: MAD 14.10, chg 16.6%, genuinely different body layout under same page header & bottom tab bar |

Model: **1 page shell** (back header `姐姐日程` + 4 top tabs + bottom app tab bar) with **3 tab-body templates**: (1) weekly schedule body (parameters: `weekOffset` [dates], `selectedDay`, `joined` [green banner toggle], `scheduleItems` [data list → `項數` and whether `開始日程` CTA renders]); (2) child records body (`child` chip parameter + date + record list/empty state); (3) holiday/leave body. `已加入 · 上一週` and `已加入 · 下一週` are **exact duplicate frames mislabelled with state names** — 8 Figma frames reduce to **6 pixel-distinct PNGs**, and 5–6 meaningful states of 1 shell. Note `已加入` banner semantics: `03 已加入` has it, both `已加入 · 上/下一週` do not.

#### B. `改善意見` (`feedback-*`, 4 frames, scale-3 PNGs, all built & `已驗證` 2.99–4.23%)

| Slug | Figma name | CSS size | Segment active / filter chip active | Body content |
|---|---|---|---|---|
| `feedback-list-editable` | `改善意見 · 大家的意見 · Editable v1` | 390×900 | `大家的意見` segment / `全部意見` filter | Shared stats card (donut `24` 則意見, `待整理 13`, `評估中 8`, `已推出 3`), 3 filter chips (`全部意見`, `新增功能`, `改善現有功能`), 3 feedback rows (`✓ 已支持 28票`, `+ 支持 16票`, `+ 支持 12票`), CTA `+ 提出新意見`, bottom app tab bar |
| `feedback-list-add` | `改善意見 · 大家的意見 · 新增功能` | 390×900 | `大家的意見` / `新增功能` selected | Same stats card; filtered to **2 rows** (`新增家庭儲蓄目標`, `親子任務支援收藏`); same CTA & tab bar |
| `feedback-list-improve` | `改善意見 · 大家的意見 · 改善現有功能` | 390×900 | `大家的意見` / `改善現有功能` selected | Same stats card; filtered to **1 row** (`日程提醒可自訂時間`) leaving whitespace below; same CTA & tab bar |
| `feedback-submit-editable` | `改善意見 · 提意見 · Editable v1` | 390×1125 | `提意見` segment active (left segment in orange-tinted control) | Sibling **form view**: hero `一齊令 Aimeee 更好` + phone illustration, `意見類別` radio pills (`✓ 新功能` selected / `改善現有功能`), required opinion input, optional detail textarea, privacy note, `公開顯示名稱` pills (`✓ 匿名` / `顯示用戶名稱`), CTA `提交意見 →`, link `睇吓大家嘅意見 ›`, **and bottom app tab bar** |

- The 3 list frames differ by `chg%` 13.2–17.2% (MAD 10.0–13.1), with changed bands concentrated in y≈176–790pt (the filter chip row and list rows); the header, segment control, and stats card above y≈158pt are unchanged. They are **one list template with a `filter` parameter**, not 3 screen designs.
- `feedback-submit-editable` is **not a modal**: it is 390×1125pt tall and **retains the bottom app tab bar** both in the Figma PNG and in the built DOM (`feedback-submit-editable.html` has `<!-- ================= tab bar ================= -->` with five `position: fixed !important; bottom: 20–45px` elements labelled `首頁`, `發現`, mascot, `任務`, `我嘅`). It is the other half of the top `提意見 / 大家的意見` segmented page. Building it with fixed-position tab-bar assets at `bottom: 20px` (rather than a shared footer component) is a brittle hardcode; conceptually it is **1 form template under the same `改善意見` shell** (switches with `提意見` segment state, can share a single static shell template without tab bar if navigation semantics prefer, but Figma explicitly draws tab bar on both).

#### C. Membership matrix, membership card states, and membership modals

- **Paywall master (`VIP / SVIP / SSVIP × 月費 / 年費`)** — 6 built frames on v1, all `已驗證` (5.37–5.85%):

| Figma name | Slug (`v1-…`) | CSS size | Top tier pill selected | Price card (`月費` / `年費`) | Bonus strip (`開通會員限時贈送+`) & tier highlights |
|---|---|---|---|---|---|
| `VIP會員月費` | `vip-membership-monthly` | 390×2202 | `VIP` | `HK$8` / `HK$88` (`HK$30` struck, `平均每月 HK$7`) | Strip **absent** on monthly → height 2202; `12 項權益`, `10 粒` daily stars |
| `VIP会员年費` (simplified `会员`) | `vip-membership-yearly` | 390×2285 | `VIP` | same prices, `年費` card highlighted | Bonus strip `天賦報告 (全長68頁) 1 份` **present** (+~83pt height vs monthly); still `12 項權益` headline |
| `SVIP會員月費` | `svip-membership-monthly` | 390×2207 | `SVIP` | `HK$68` / `HK$688` | Bonus strip absent on monthly (height 2207); `14 項權益`, `50 粒` stars |
| `SVIP會員年費` | `svip-membership-yearly` | 390×2285 | `SVIP` | same SVIP prices | Bonus strip `3 份` present; height 2285 |
| `SSVIP會員月費` | `ssvip-membership-monthly` | 390×2280 | `SSVIP` | `HK$168` / `HK$1388` | Bonus strip **present even on monthly** (`1 份`); purple gradient theme; `20 項權益`, `100 粒` stars |
| `SSVIP會員年費` | `ssvip-membership-yearly` | 390×2280 | `SSVIP` | same SSVIP prices | Same height 2280 as monthly; strip changes `1 份` → `8 份` |

  Pixel proof of master + parameters: `SSVIP月` vs `SSVIP年` have identical height (2280) and differ in **only 0.58% of pixels** (MAD 0.41), in 3 small bands: y=241–339 (billing toggle pill), y=383–418 (price highlight), and y=2190–2227 (bottom footnote/button). For VIP and SVIP, monthly→yearly inserts the bonus-gift banner row (~83–85pt taller), shifting everything below by ~84pt so naive top-aligned diff flags y=366–2174 as changed (15–20% of pixels); **after aligning by the +85/+84pt shift below y=350pt, RGB MAD drops to 1.67 (VIP) and 1.79 (SVIP)**. Tier changes recolor the header (orange vs purple for SSVIP), tier tab pill, `12/14/20 項權益` headline, price numbers, star quotas (`10/50/100 粒`), bonus-report count (`1/3/8 份`), and highlighted column of the benefit comparison table below. All 6 are **1 master template with `(tier, billing)` parameters** (and bonus-banner block optional per tier/billing), not 6 separate page designs.
- **Membership card (`會員卡`) states**: there is **no Figma layer literally named `會員卡`** (checked all 200 manifest rows and all v73 titles). The membership-card state design is **`Container-1` (`480×223`, `kind=component`, unbuilt `元件` card, note `未建立 · 舊匯出圖「Container-1」`)**. Viewing `preview/v1/Container-1.png` enlarged shows its header `會員狀態預覽` and **4 membership card variants side by side in one component board**: `未開通會員` (grey, `立即開通`), `會員已開通` **VIP** (orange gradient, `2026.12.31 到期`, `續費或升級`), **SVIP** (pink gradient), **SSVIP** (purple gradient), with a color legend row at bottom. So `會員卡` is **1 card component definition with 4 tier modifier classes** (`.mc--free/.mc--vip/.mc--svip/.mc--ssvip`), currently misnamed `Container-1` and counted as 1 missing component-set artboard.
- **`會員紀錄`**: 1 separate full-screen list (`v1-membership-records.html`, 390×848, `<title>會員紀錄</title>`, `已驗證 3.63%`) — 1 screen template, unrelated layout to the paywall or card component.
- **Two membership-driven modal families, 3 tier variants each** (both drawn over a dimmed underlying page, exported at full phone size):

| Family (Figma names) | Sizes / slugs | Pixel diff between tiers (1×) | What changes (verified in diff crops `/tmp/review-C/quota_diff.png`) |
|---|---|---|---|
| `次數用盡提醒-免費用戶`, `次數用盡提醒-VIP用戶`, `次數用盡提醒-SVIP用戶` (**3 frames; no `次數用盡提醒-SSVIP用戶` frame exists**) | all 390×844; mapped to slugs `v1-quota-exhausted-{free,vip,ssvip}.html` respectively (so Figma `SVIP用戶` maps to slug `ssvip`, Figma `VIP用戶` to slug `vip`) | free vs VIP: chg 3.4%, MAD 4.51, bands y=632–693 & 759–775; VIP vs SVIP: chg 8.33%, MAD 13.03, bands y=530–599 (modal top/title shift), 613–693 (body text wraps 1 line → 2 lines), 759–775 (CTA) | **1 two-button modal template** (`知道啦` + gradient CTA) with tier-parameterized body & CTA: `免費用戶`→`即刻升級做 VIP…` + `去開通VIP`; `VIP用戶`→`立即升級 SVIP…` + `升級解鎖更多次數`; `SVIP用戶`→`立即升級 SSVIP…` + `升級解鎖無限次…` (upsell ladder free→VIP→SVIP→SSVIP; slug `ssvip` refers to the *upsell target* in the copy while the Figma name refers to the *current user tier* — naming-convention collision). |
| `档案数量上限-普通会员`, `档案数量上限-vip会员`, `档案数量上限-svip会员` | all 390×848; `v1-profile-limit-{standard,vip,ssvip}.html` | std vs VIP: chg 2.19%, MAD 2.71, only y=684–717 & 784–800; VIP vs SVIP: chg 1.63%, MAD 2.26, **only y=684–717** | **Same modal shell as above / 1 modal template**: body copy changes (`即刻升級做 VIP…` → `做 SVIP` → `做 SSVIP，解鎖不限家庭成員添加數量`) and CTA label (`去開通 VIP` vs `升級解鎖更多檔案`); all changes confined to 1 copy line + button label. |

  Note the slug convention difference on quota: the 3 HTML slugs `free`/`vip`/`ssvip` align with the *upsell target* of the first three rungs (`去開通VIP`, `升級…` for VIP→SVIP, `升級 SSVIP` for SVIP→SSVIP), whereas the Figma frame names use the *current user tier* (`免費用戶`/`VIP用戶`/`SVIP用戶`). Any grouping key built from slugs (`v1-quota-exhausted-ssvip`) vs Figma names (`SVIP用戶`) will mislabel the tier axis by one rung.

#### D. Filter/sort sheets, modals, share sheets, and overlays — taxonomy of 28 overlay artboards on v1

On v1 there are **28 bottom-sheet/modal overlay artboards**: **24 built + 4 unbuilt**. Only **4** of them appear without `元件` badge in `未建立` — i.e., **all 4 non-`元件` `未建立` items on v1 are overlays, and 0 plain full-page screens are unbuilt on v1**. Their artboards bake host page + scrim + sheet into one static PNG (or, in two cases, a synthetic solid background):

| Group | Figma names / site cards (sizes in pt) | Built / unbuilt | Overlay type & background | Verified relationships |
|---|---|---|---|---|
| `排序` sort sheet | `比賽-排序` [375×812], `玩樂-排序` [375×812] | **Both 未建立** (kind `screen` in manifest, no `元件` tag) | Bottom sheet (`排序`, chevron close, radio rows `最新上架` ✓, `低收費優先`, `高收費優先`) over dimmed `暫無比賽` empty page (`10:18` status clock) | **`比賽-排序` and `玩樂-排序` are pixel-identical (MAD = 0.0)** — 2 exact duplicates under 2 feature names. Both also match built **`v73-competition2-08.html`** (`排序` sheet, 375×812): **MAD 0.587, chg 0.29%** — near-exact built twin already on `page-v73` |
| `時間` filter sheet | `比賽-时间筛选` [375×812] | **未建立** | Bottom sheet (`時間` year/month grid 2026–2029, `清空` + orange `確定`) over dimmed competition page | Near-exact twin of built **`v73-competition2-04.html`**: **MAD 1.02, chg 1.5%**. `v73-competition2-04` DOM has `<div class="c204__bg"></div>` (`<!-- dimmed page behind the sheet -->`), `<div class="c204__clock">10:18</div>`, `<div class="c204__sheet">`, `<h1 class="c204__title">時間</h1>` |
| `分類` chip-grid sheet | `比賽-分類篩選` [390×848] (built, 4.01%), `玩樂-分類篩選` [402×874] (built, 4.26%) | 2 built | Tall bottom sheets over dimmed competition / play pages (`分類` title + chevron, grouped section chips `學術/運動/音樂/藝術` etc., bottom `重置` + `確定`) | MAD 17.75 between them — shared chip-grid section template with different category options and host page behind scrim |
| `自選` multi-group chip sheet | `比賽-自選篩選` [390×874] (3.57%), `玩樂-自選篩選` [390×874] (3.20%), `學校-自選篩選` [390×1100] (3.36%) | 3 built | Bottom sheet with multiple chip groups + price range slider (`比賽`/`玩樂` have `HK$0–HK$2000` slider; `學校` has `類型/階段/課程/宗教/男女學校` chip groups) | `比賽-自選` vs `玩樂-自選` MAD 6.0 — parameter variants of same chip-group sheet; `學校-自選` artboard is **1100pt tall** because designer extended the frame to fit 5 chip groups (exceeds phone viewport — inner scroll needed, not a taller phone) |
| `年齡` sheet | `玩樂-年齡篩選` [402×874], `玩樂-年齡篩選-1` [402×874] | 2 built (both `已驗證 3.54%`) | `年齡` bottom sheet over dimmed play detail (photo card visible behind scrim): `學前階段` + `學齡階段` chip groups | **Pixel-identical duplicates (MAD = 0.0)** — explains identical 3.54% diff on both cards. Also separate from excluded `年齡` section strip [2020×302] |
| `地區` 2-col region sheet | `玩樂-地區篩選` [390×848] (2.41%), `學校-地區篩選` [390×848] (2.44%) | 2 built | `地區` bottom sheet over dimmed host (`港島/九龍/新界/離島` left column, district list right column; `學校` version shows selected school row behind scrim) | Same 2-column region-sheet skeleton with different host/selection |
| `校網` sheet (2 states) | `學校-校網篩選` [390×848] (3.36%), `學校-校網篩選-1` [390×848] (1.83%) | 2 built | Both `校網` bottom sheets | **2 genuine states of 1 sheet**: `校網篩選` = populated 2-col list (`14 網`, `16 網`…); `校網篩選-1` = prerequisite **empty state** with mascot, `請先選擇階段後，才能查看相應校網`, CTA `去選擇階段`. Whole-image MAD 37.8 because sheet body is completely replaced |
| `階段` / `榜單` radio-list sheets | `學校-階段篩選` [390×848] (2.74%), `學校-榜單篩選` [390×848] (3.83%) | 2 built | Single-column radio list sheets over dimmed school list (`全部` highlighted with check): `階段` (`學前班…大專/大學`) vs `榜單` (`幼稚園TOP100`…) | MAD 33.8 — share one radio-option-list bottom-sheet template with different option arrays (same template also covers `排序` and `校網` list variant) |
| Privacy policy modal | `ai协议窗口` [402×874] → `v1-ai-agreement-modal.html` | Built (`已驗證 4.22%`) | Lower bottom sheet/modal (white rounded card starts ≈y=495pt, height ≈379pt) over dimmed grey host | **Name/content mismatch**: frame called `ai协议窗口` actually contains **`私隱政策聲明`** consent copy + `取消` / `同意` buttons — 1 consent modal variant of shared 2-button dialog shell |
| Feature-in-dev modal | `功能开发中弹窗` [392×852] | **未建立** (no `元件` badge) | Bottom alert sheet (`Aimeee`, `敬請期待`, `功能開發中`, single orange CTA `好的`) on a **solid `#000000` black artboard** (top two-thirds mean luminance = **0.0**, not a dimmed page) | Closest visual family among built PNGs is `檔案數量上限` modal (gray thumb MAD 19.1) — shares white rounded sheet + title/body/orange CTA anatomy. 1 genuinely unbuilt alert-modal concept (black backdrop is an export/canvas placeholder, not real scrim) |
| Share sheets & poster | `分享-比賽` [402×874] (3.70%), `分享-玩樂` [402×874] (4.24%), `分享海報` [402×874] (3.10%) | 3 built | `分享` bottom sheet (`分享` title + chevron, poster preview card, QR row, 4 channel icons `複製連結/WhatsApp/Instagram/Facebook`, CTA `保存海報圖片`) over a **flat grey scrim** (no host page visible behind grey) | **1 share-sheet template + 1 poster sub-component**: `分享-比賽` vs `分享-玩樂` differ only inside poster card (chg 4.34%, bands y=212–632; channel row & CTA identical, MAD 3.96). `分享海報` swaps poster to mascot/avatar poster (`Aimeee分享`). Directly connects to unbuilt toasts `提示-圖片保存成功` and `提示-複製成功` (triggered by `保存海報圖片` and `複製連結`) |

Other overlays counted elsewhere on v1 (4 more of the 28):

- `Chat-點踩反饋-1` (390×848, built `已驗證 5.08%`): `AI專家反饋` bottom feedback sheet (rounded top corners, chevron down close) over dimmed chat screen, reason chips (`內容令人反感/不安全`, `與事實不符`, `與指令不符`, `語言有誤`, `其他`), `提供其他反饋（選填）` input, CTA `確認提交` — an **overlay sheet on Chat**, not a variant of the answer-ready chat page. (Whereas `Chat-點踩反饋` without `-1` is a full chat page with the dislike icon lit — confusing names.)
- `次數用盡提醒` ×3 and `檔案數量上限` ×3 (6 built modal artboards over dimmed host pages — covered in §4.3C).
- Total: 13 built filter cards + 3 unbuilt sort/time sheets = 16 filter/sort artboards; + `ai协议` (1) + `功能开发中` (1) + share (3) + `Chat-點踩反饋-1` (1) + quota (3) + limit (3) = **28 overlay artboards (24 built, 4 unbuilt)**.

What overlay artboards mean for standalone pages vs overlays: a bottom sheet is **a component/overlay state of a host route**, not an independent top-level destination. In Figma the designer exported full-frame artboards (host screenshot/frame + scrim + sheet, or synthetic grey/black backdrop) so each state is visible on canvas without prototyping. Treating each exported artboard as a separate screen template causes three problems: (1) the dimmed host background dominates pixel-similarity matching (which is why a `時間` sheet matched `play-district-filter` at score 0.955 and a `排序` sheet matched `school-ranking-filter` at score 0.961 — see v73 below); (2) the same sheet on two host pages (`比賽` vs `玩樂` / `學校`) gets counted as two different screens; (3) sheets on black/grey dummy backgrounds (`功能开发中`, `分享`) bake non-realistic scrims into the page.

#### E. Chat feedback, task pack, chat states, and toast components

7 built full-size `Chat-*` cards on v1 (all 390×928 except noted) plus 4 unbuilt 371×84 toast components:

| Figma name / slug | CSS size | Site status | Role & exact relation to master |
|---|---|---|---|
| `Chat-家庭資料完成度不足` → `v1-chat-incomplete-profile` | 390×928 | 已驗證 3.15% | Chat master + `家庭信息完成度 0%` banner card (`去補充` button) inserted below greeting + pending row `家教顧問正在分析中，請稍候` under user bubble (vs `答案已生成`: chg 9.31%, bands y=247–397, 504–636, etc.) |
| `Chat-思考中` → `v1-chat-thinking` | 390×928 | 已驗證 3.24% | Chat master in **thinking/loading state**: `家教顧問正在分析中，請稍候` status row instead of AI answer card (vs `答案已生成`: chg 5.56%, MAD 8.48, bands y=504–636 & bottom input area y=837–888) |
| `Chat-答案已生成` → `v1-chat-answer-ready` | 390×928 | 偏差 6.02% | Base **answer-ready chat master**: gradient header `家教顧問` + child chip `Mommy`, greeting `Hello, Hoiyi` + `可能想問嘅` prompt chips, user bubble, full AI answer card with **outline** `👍 👎` icons, bottom input bar |
| `Chat-點贊反饋` → `v1-chat-like-feedback` | 390×928 | 偏差 6.02% | **Same answer screen with thumbs-up icon turned orange** (`like` vs `dislike` chg only **0.09%** in tiny bbox x=54–97, y=756–770 — one 44×14pt icon region!). Vs `答案已生成` chg 3.58% (MAD 3.17) |
| `Chat-點踩反饋` → `v1-chat-dislike-feedback` | 390×928 | 偏差 6.02% | **Same answer screen with thumbs-down icon turned orange** — despite the word `反饋`, there is no toast or form on this frame |
| `Chat-點踩反饋-1` → `v1-chat-dislike-feedback-1` | 390×848 | 已驗證 5.08% | **Different role: feedback bottom sheet overlay** (`AI專家反饋` form over dimmed chat) — chg 50.95% vs `Chat-點踩反饋` |
| `Chat-推薦任務包` → `v1-chat-recommended-task-pack` | 390×1243 | 偏差 7.30% | Chat master with answer + **task-pack carousel card appended** (`情緒小怪獸：識別與安撫` card + peek of next card, action icons below card); artboard is **1243pt tall** to show long scroll content (vs `答案已生成` chg 14.88%, extra height +315pt) |

- The 3 `Chat-答案已生成`/`點贊`/`點踩` frames are so close (`like`↔`dislike` chg 0.09%) that all 3 have **identical 6.02% diff against their respective Figma PNGs** — strong evidence that the 3 built HTML pages render virtually the same state and do not faithfully differentiate all Figma micro-states (built HTML file sizes are ~5185 vs 5224 B).
- The 4 unbuilt `371×84` `元件` components are **all one toast/snackbar component** (white rounded pill with thin border, icon + 1-line text, transparent rounded margins around the pill — opaque area 56.4% of the 371×84 box):

| Component Figma name | Rendered toast text (read from preview PNG) | Icon style | Pairwise RGBA MAD |
|---|---|---|---|
| `提示-圖片保存成功` | `圖片已保存到相冊！` | green ✓ circle | vs `提示-複製成功`: 2.88; vs 點贊/點踩: 5.90–6.02 |
| `提示-複製成功` | `邀請碼已複製！` | green ✓ circle | vs 點贊: 5.56 |
| `點贊反饋` (371×84 `元件`) | `好高興可以幫上你，我會繼續努力！` | orange `!` circle | vs 點踩: 5.00 |
| `點踩反饋` (371×84 `元件`) | `謝謝你的反饋！我們會持續改進` | orange `!` circle | — |

  So `點贊反饋`/`點踩反饋` at 371×84 are **success-confirmation toasts** shown after liking/disliking, whereas `Chat-點贊反饋`/`Chat-點踩反饋` at 390×928 are **chat pages with an icon toggled**, and `Chat-點踩反饋-1` is a **reason-feedback sheet**. Same vocabulary ("點贊反饋"), three completely different Figma roles — naming alone cannot group them. Component-wise the 4 toasts are **1 toast component × 2 style variants (`success` green / `info` orange) × text parameter** (and they belong as overlay toasts on chat/share/invite screens, not as 4 missing screens).

#### F. `我的收藏`, `我的比賽` + 證書, `商品詳情` 異常, `訂單詳情`

- **`我的收藏` (2 built cards)**: `我的收藏-1` (390×848, `我嘅收藏`, category tabs `全部 課程 機構 活動 學校 比賽…`) vs `我的收藏-內容失效狀態` (390×1558, `偏差 7.06%`, +710pt taller). Both share the same list shell; in the失效 artboard more cards are shown (longer scroll capture) and individual cards carry **overlay status badges on dimmed thumbnails** (`比賽已結束`, `內容已下架` white pill labels over darkened images — diff bands y=230–389 and 405–488pt on shared top region). Model: **1 favourites list template + per-card `availability` modifier (`normal` / `ended` / `removed`) + scroll position/count parameter**. Height difference 848 vs 1558 is capture length, not a new screen template.
- **`我的比賽` (8 built cards, all 390×848)**:
  - 5 status tabs `我的比賽-{全部, 售後中, 已失效, 已完成, 待使用}` = **1 order-list master template** with `tab` state and card status pill/action variants. `全部` vs each other tab changes tab highlight (y=142–171) + order card contents/status buttons (`chg%` 5.54–12.9%); `售後中` vs `已完成` differ by only 1.73% of pixels (tab indicator + small status text bands y=212, 365–404, 465–474, 631–643). Even `售後中` and `已完成` source PNGs are near-identical (`MAD` 1.47 at 1× — tiny status-tag copy changes on same order cards).
  - 3 證書 frames actually span **2 different screens** (verified in `/tmp/review-C/cert_fav_sheet.png`): `我的比賽-比賽證書` (`<title>`/inner header `參加證書`) is a **certificate list screen** with 4 rows (`青年組特等獎` `已發放` pill, `少兒組二等獎` `待領取`, etc.). `我的比賽-比賽證書-待领取` and `-已领取` are a **certificate poster/save screen** under the same `參加證書` nav bar, consisting of a large **unpainted grey placeholder box** (~390×540pt — designer left poster image unpopulated, matching the 1.4KB built HTMLs) and a bottom CTA. `-待领取` vs `-已领取` differ **only in button label** (`領取並保存證書` vs `保存證書`: chg 0.44%, MAD 0.31, bbox x=134–255, y=780–796). So 8 cards → **3 screen templates** (status-tab order list [5 tab states], certificate list, certificate poster view [2 button-label states]).
- **`商品詳情` 異常 (base + 4 exception frames, all 402×874, all `已驗證`)** — these are **full-page CTA/body states, not modals**:
  - `商品詳情` (base: `額外一份天賦報告`, `500 米星`, 兌換說明 card, orange CTA `立即兌換`) vs each of `庫存不足` / `米星不足` / `達到兌換上限` differs **only in y=781–844** (bottom CTA bar: orange `立即兌換` → pale disabled button).
  - Among the 3 disabled-button error frames, pairwise differences are **only in the button label text** at bbox `x=148–253, y=804–820` (105×16pt): `庫存不足` vs `已達兌換上限` chg 0.25% (MAD 0.107), `已達兌換上限` vs `米星不足` chg 0.24% (MAD 0.103). Text labels: `庫存不足`, `米星不足`, `已達兌換上限`.
  - `商品詳情-異常-商品已下架` is a **different body layout**: whole product info replaced below y≈146 by mascot + `當前商品已下架` + `請返回查看其他商品` empty state (chg 36.2–36.3% vs other 4 frames), while keeping the disabled bottom CTA.
  - Model: **1 product-detail template** with button-state modifier (`.btn--primary` `立即兌換` / `.btn--disabled` + label parameter) + **1 body-level empty/delisted state variant** (or shared `empty-state` partial replacing body slot).
- **`訂單詳情` (5 built frames, all 402×977)** — bonus micro-state example: `訂單詳情-正常` and 4 voucher frames (`憑證已核銷`, `憑證已過期`, plus `-1` versions of each). `已核銷` vs `已過期` differ **only in a 26pt-tall status pill band** (`chg` 0.14%, y=549–574; and on the `-1` layout variant `chg` **0.03%**, y=548–562), while `已核銷` vs `已核銷-1` differ by 2.2% in the lower voucher panel (two slightly different voucher card layouts). Model: **1 order-detail template** with voucher panel variant + `status-pill` component states — 5 Figma frames do not require 5 page designs.

#### G. Child-count chips, greeting components, and component state boards on v1

Among the 11 `未建立` `元件` cards on v1, the 11 cards collapse to **only 4 component definitions**:

| Group of `元件` cards | Sizes & names | Component definition | Variants represented by the artboards | Manifest `state` / `pct96_half` |
|---|---|---|---|---|
| 幼兒數量 chips (4 cards) | all `355×64`: `零个BB`, `一个BB`, `两个BB`, `两个以上BB` | **1** child-count selector/chip row (width 355, height 64) | 4 count states (0 / 1 / 2 / 2+ children — separate single-state component instances arranged on canvas, NOT one 4-in-1 board) | all `edited` (5.35–5.69%) |
| `个性化问候` (2 cards) | both `353×43`: `个性化问候-已天赋测试`, `个性化问候-未天赋测试` | **1** personalized greeting banner | 2 states (talent test completed vs not completed) | both `edited` (6.28%, 5.17%) |
| Toast / feedback pills (4 cards) | all `371×84` (listed above) | **1** toast component (`.toast--success` / `.toast--info`) | 4 copy/icon variants | all `edited` (`pct96_half` 6.435 — identical metric for all 4 because toast shape/border dominates pixel comparison) |
| Membership card board (1 card) | `480×223` `Container-1` | **1** membership card component | 4 tier cards drawn side-by-side inside one spec board | `same` (0.0) |

This explains why `state=edited` was mostly small components: 1× exports of small 43–84pt-tall pills are hypersensitive to subpixel shifts (`pct96_half` 5–6.4%) even when the design is unchanged in structure, and a `0.02` percent value in `v1-metrics` is 0.02%, not 2%.

---

### 4.4 `育兒模組` (`page-yuer-module.html`): 35 top-level layers, 18 built screens, 4 component types ×7

Exact arithmetic from `audit-sync/yuer-manifest.json` and live HTML:

- **35 Figma top-level layers = 3 sections + 3 top-level screens + 29 component instances** (28 exported + 1 that produced no PNG). `yuer-manifest.json` `top_level` array holds the **34** exported 1× layers (`kind` Counter: `component` 28, `section` 3, `screen` 3); `not_exported` holds 1 (`Aimeee / 胎動記錄 / 日常感覺`, shown as a 5th `未建立` `元件` card).
- The **28 exported component instances** belong to **4 component names, 7 instances each** (verified in both `top_level` names Counter and `components[].count` = `[7, 7, 7, 7]`, sum = 28):
  - `Aimeee · original supplied SVG` [64×54] ×7 — logo SVG component
  - `原 App 漸層 Header` [390×140] ×7 — gradient header component
  - `中間內容 · 可垂直捲動` [390×702] ×7 — scrollable middle content container component
  - `原 App Footer · 元件實例` [398×106] ×7 — footer tab-bar component
- The site collapses each group of 7 instances into **1 card** (`未建立 · 元件實例 ×7`), hence 4 cards each saying `×7` (= 28 instances, not 4×7 additional cards). Plus 1 unexported instance card = **5 `未建立` cards standing for 29 component instances**.
- The **3 sections are excluded** in `<details>` (`已排除 3 個圖層（標註、連線、分區總覽）` — label text is wrong since all 3 are sections):
  - `02｜互動狀態元件 · 非獨立頁面` [1584×**32768**] — literally named "**interactive state components · NOT standalone pages**" by the designer. A 32,768pt-tall state-component library, completely excluded from cards and never audited for coverage.
  - `03｜素材及QA參考` [2500×2820] — assets & QA reference material (non-page reference board).
  - `04｜生BB之後 · BB＋媽媽` [1820×4200] — post-birth feature section containing **15 inner screens P01–P15** (all 390×900), which were segmented out and **added to the card grid even though they are not top-level layers**.
- Note also section numbering: top-level sections are `02`, `03`, `04` — there is **no `01` section** among the top-level layers on this page.
- **Card-grid unit mixing**: `18` built cards = 3 true top-level screens + 15 screens nested inside section `04`; `5` 未建立 cards represent 29 loose top-level component instances; 3 sections are in `<details>`. So `頂層圖層 35` and `已記錄 23` count different units, and `已建立 18` is mostly nested screens while `未建立 5` is grouped component instances. **None of the 5 `未建立` cards is a screen**: 3 of the 4 grouped component types (`Header`, `Footer`, `SVG logo`) are **already present inside the 18 built screens**; the 5th is an unexported instance.

**The 18 built screens — pregnancy top-level trio vs post-birth P01–P15 (all `已驗證` 1.71–5.64%)**

Footer check (bottom 80pt strip at 1×): all 3 top-level pregnancy screens share an **identical** pregnancy bottom tab bar (`首頁 / 發現 / mascot / 任務 / 我嘅` — `里程碑` last-80pt vs `孕吐記錄` last-80pt MAD = **0.016**); `P03` etc. have a **different BB/post-birth tab bar** (pregnancy vs `P03` bottom-80pt MAD = 1.16; `P01` and `P11` lack the tab bar entirely: bottom-strip MAD vs `P03` = 26.33 and 28.53, `bottom_mean_lum` 232.9/229.8 vs uniform 240.9 on the other 13 P-screens).

| Screen (slug) | Frame name vs inner screen title | Domain & layout skeleton | Bottom tab bar? |
|---|---|---|---|
| `yuer-pregnancy` | `孕吐記錄 · 唯一頁面實例` → inner `孕吐記錄` (`過去7天，未嘔返喺…`) | **Pregnancy nausea log**: `最近 7 日` bar chart summary (`10 次` 孕吐, `2 次` 已…), `9月` day dots row, dated log list (`9月21日` `14:20 午餐後` etc.) + `+ 記錄一次` pill | Yes — pregnancy footer |
| `yuer-babyhome` | `育嬰首頁 · 成長與個人記錄` → inner **`育嬰`** (`孕期日記`) | **Pregnancy diary home hub** (despite frame name `育嬰首頁` suggesting baby home!): pregnancy week tag `孕中期`, mum photo + `16週3天` avocado baby-size card, CTA `今日已記錄 · 修改`, 8-icon feature grid (`里程碑/孕期日曆/胎動記錄/待產包/…`), `下次覆診` card | Yes — pregnancy footer |
| `yuer-milestones` | `里程碑 · 唯一頁面實例` → inner **`我們的里程碑`** (`16週3天 · 孕中期`) | **Pregnancy milestone tracker**, 390×**1210** (long scroll artboard): stage tabs `全部/孕早期/孕中期/孕晚期`, 0–40週 progress bar, `16週3天` header with photo, 3 category tiles (`身體與精神/心情/口味與飲食`), note card + 2 CTAs + `資料來源` links | Yes — pregnancy footer (at y≈1130–1210) |
| `P01` (`yuer-p01`) | `P01 出生資料` → inner `歡迎你，晴晴` | **Baby birth-profile onboarding form**: full-bleed soft gradient background (not standard app-bar sheet), white welcome card with avatar + name/birthday/gender fields + orange CTA | **No** — first-run setup flow |
| `P02` (`yuer-p02`) | `P02 BB首頁` | **Post-birth baby home dashboard**: baby switcher pills (`晴晴` / `Agnes`), baby photo card, status chips, growth timeline strip, metric summary `70`/`12` | Yes — BB footer (MAD 0.004 vs P03 strip) |
| `P03` (`yuer-p03`) | `P03 飲奶記錄` | **Bottle/feed record form**: large `60` ml arc dial + time/type chip rows + bottom CTA | Yes |
| `P04` (`yuer-p04`) | `P04 泵奶記錄` | **Pumping record form** (timer/dial variant of feed form): `90` timer card + left/right ml `20`/`85` steppers + `85` dial + CTA | Yes |
| `P05` (`yuer-p05`) | `P05 媽媽產後記錄` → inner **`媽媽日常`** (`產後第40日`) | **Mother postpartum check-in/dashboard hybrid**: photo card with day badge + `90` summary tiles + check-in rows + CTA | Yes |
| `P06` (`yuer-p06`) | `P06 惡露記錄` | **Lochia chip-group record form**: info banner + date row + grouped option chips (`顏色/量多…` pill grids) + CTA | Yes |
| `P07` (`yuer-p07`) | `P07 母乳庫存` | **Breast-milk inventory dashboard**: 3 summary stat tiles (`90`/`0`/`90`) + storage-rule card + `60` amount input + CTA | Yes |
| `P08` (`yuer-p08`) | `P08 BB日曆` | **Baby calendar view**: month grid (`2026年9月`, selected day `23` highlighted) + selected date agenda list (`9月24日`) + CTA | Yes |
| `P09` (`yuer-p09`) | `P09 預約與疫苗` | **Appointment/vaccine record form**: date-time row (`9月24日 10:30`) + clinic/vaccine chip groups + notes + CTA | Yes |
| `P10` (`yuer-p10`) | `P10 成長地圖` | **Growth-map visual timeline**: winding path graphic with baby avatar milestone nodes (`第一次…` labels) + CTA | Yes |
| `P11` (`yuer-p11`) | `P11 第一次記錄` → inner **`第一次笑`** | **Milestone "first-time" photo-record form**: `第一次笑` card with photo-upload placeholder box + date/label rows + orange CTA + secondary link on pink gradient background | **No** — pushed capture flow from outside tab root |
| `P12` (`yuer-p12`) | `P12 每週一相` | **Weekly photo journal**: week selector (`第6週` chips) + big weekly photo + CTA + `之後的照片` thumbnail strip | Yes |
| `P13` (`yuer-p13`) | `P13 身體成長` | **Growth chart + record hybrid**: metric tabs + line chart (`4.40`) + metric input row (`4.40` + unit) + CTA | Yes |
| `P14` (`yuer-p14`) | `P14 健康記錄` | **Health symptom record form**: symptom chip grid + temperature stepper (`36.5`) + note rows + CTA | Yes |
| `P15` (`yuer-p15`) | `P15 加固記錄` | **Solid-food record form**: food-type chips + meal/amount rows + CTA | Yes |

Why P01 and P11 lack tab bars: both are **non-tab-root onboarding/capture flows** — `P01` is initial baby-profile setup (`歡迎你，晴晴` welcome card on full-bleed gradient, reached once at onboarding) and `P11` is a focused milestone first-record photo capture (`第一次笑` inside `第一次記錄` frame, reached from a prompt) — whereas the other 13 P-screens are tab-root pages designed with the persistent bottom navigation. In static HTML this is simply a shell modifier (`app-shell--no-tabbar`) on the shared form/card shell, not a separate design system.

Template grouping of the 18 Yuer screens (best-supported estimate, explicit assumptions): **~12–14 body templates** (range **11–14**) under 2 main shells (pregnancy shell for the 3 top-level screens; post-birth BB shell for the 13 tabbed P-screens) plus the no-tabbar modifier:
- Shared **record-form skeleton** (gradient header + white rounded sheet + date/chip/stepper rows + orange CTA) covers **P03, P04, P06, P09, P14, P15** (6 screens → ~3–4 body templates if dial-form P03/P04 and chip-form P06/P09/P14/P15 are each one master; pairwise thumb MADs among them are 9–14 because middle body rows change while header, CTA, and footer stay fixed); **P11** reuses the chip/field form layout minus tab bar; **P05** and **P14** are close neighbours (postpartum check-in hybrid vs health form).
- Distinct body layouts: pregnancy log (`孕吐`), pregnancy home hub (`yuer-babyhome`), pregnancy milestone tracker (`里程碑` 1210pt), BB home (`P02`, MAD 27.05 vs `yuer-babyhome` — **genuinely different layouts**, name similarity is misleading), inventory dashboard (`P07`), calendar+agenda (`P08`), growth-map path (`P10`), weekly photo journal (`P12`), growth chart form (`P13`), onboarding welcome form (`P01` — can be same form shell without standard header/tab bar).
- Domain cross-cutting view: P03/P04/P07 cluster around **milk feeding/pumping/inventory**; P08/P09 around **calendar & vaccine appointments**; P10/P11/P12 around **growth milestones & photo memories** (with `里程碑` being the pre-birth pregnancy counterpart); P05/P06/P14/P15 around **mother postpartum & baby health/intake logging**; `孕吐` & `yuer-babyhome` & `里程碑` form the **pregnancy-phase trio** copied/adapted for a different lifecycle stage (`04｜生BB之後 · BB＋媽媽` was built out as the post-birth section while pregnancy pages remained loose at top level).

---

### 4.5 `v1.0 迭代一（7.3）` (`page-v73.html`, 65 segmented screens from 7 top-level sections/containers)

Facts from live HTML and `v1raw73-screens-manifest.json` (65 rows):

- **Structure & coverage**: page header and note say the 7 top-level layers are **all sections or containers**; only **4 section exports** were segmented to produce the 65 screens (`section` field counts: `competition2` 24, `activity` 15, `mine` 15, `competition` 11). The **other 3 top-level containers are neither segmented nor listed in `<details>`** — they appear nowhere on the page except the sub string `Figma 頂層圖層 7`. Note explicitly warns `分區是否已完全覆蓋尚未核對`. Widths of the 65 crops: **51 are 402pt wide**, 10 are 390pt, 2 are 375pt, 1 is 403pt, 1 is 404pt — mixed device/canvas widths inside one page.
- **Display titles are 100% derived, never read from Figma** (proven programmatically):
  - **44 rows** have a `match` slug + `family` + `score` and their `title` is **exactly `<matched v1 card name>（最初版）` for 44 of 44**. They make up the 44 titles ending in `（最初版）`.
  - **21 rows** have **no `match`, `family`, or `score` key at all**, and all 21 get **positional placeholder titles** (`活動 05`, `活動 07`, …, `我嘅 01`–`我嘅 08`/`10`/`12`, `比賽 01`, `比賽 17`–`20` — 21 titles of the form `<活動|我嘅|比賽> NN`).
  - Because `title` is generated from a many-to-one `match` to v1, duplicate display names are mechanical: 7 display names are shared by multiple cards (`學校-地區篩選（最初版）` ×4, `玩樂-自選篩選（最初版）` ×4, `訂單詳情-正常（最初版）` ×3, `玩樂活動詳情（最初版）` ×2, `選擇月份（最初版）` ×2, `分享-比賽（最初版）` ×2, `我的比賽-已完成（最初版）` ×2) = **19 cards in 7 name groups** (12 cards beyond one per title). Corresponding `match` multiplicities: `school-district-filter` ×4, `play-custom-filter` ×4, `order-normal` ×3, `play-activity-detail` ×2, `calendar-pick-month` ×2, `share-competition` ×2, `my-competition-completed` ×2.
- **Fuzzy `match`/`score` is unreliable for sheets and labels some cards wrongly**:
  - `score` for the 44 matched rows ranges **0.739–1.0** (mean **0.957**); `score` 0.905–0.961 can still be wrong because ~85–95% of a bottom-sheet artboard is the dimmed host background.
  - Verified wrong label 1: `v73-competition2-04` has display title **`玩樂-地區篩選（最初版）`** (`match: play-district-filter`, `score: 0.955`), yet its HTML `<title>` is **`時間篩選（最初版）`**, its heading is `時間` (2026–2028 month grid), its DOM is `c204__sheet` over `c204__bg`, and its Figma PNG matches unbuilt v1 `比賽-时间筛选` with **pixel MAD 1.02**.
  - Verified wrong label 2: `v73-competition2-08` has display title **`學校-榜單篩選（最初版）`** (`match: school-ranking-filter`, `score: 0.961`), yet its HTML `<title>` is **`活動 · 比賽 · 排序（最初版）`** and its content is the `排序` sheet — pixel MAD **0.587** to unbuilt v1 `比賽-排序` and **`比賽-排序` vs `玩樂-排序` are exact twins on v1 still marked `未建立`**.
  - Two more loose matches vs v1 Figma PNGs (128px thumb MAD): `v73-mine-09` labelled `Chat-點踩反饋-1（最初版）` (`score` 0.739) has MAD **50.9** (chg 60.5%) vs `v1-chat-dislike-feedback-1` Figma PNG; `選擇月份（最初版）` (`activity-08` and `competition2-23`, `score` 0.905) has MAD **55.1** (chg **78.1%**) vs `v1-calendar-pick-month`.
  - Conversely, many v73 screens really **are carry-over copies of v1 designs**: among the 44 matched pairs, comparing v73 Figma PNG vs matched v1 Figma PNG (128w thumb, white-padded): **21 have MAD <0.3** (near-exact pixel carry-overs, 18 with MAD ≤0.25), **6 have MAD 0.3–3** (minor tweaks), **0 in 3–10**, **9 in 10–30**, and **8 ≥30** (layout/state differences or false matches). Also `lion`/`v1` cross-page overlap exists outside `match` too (`v1-order-normal` ↔ `v73-competition-09` and `v73-competition2-22` all pixel-identical).
- **v73 internal duplicate structure (hidden by section boundaries and positional titles)**: comparing the 65 v73 source PNGs (same CSS size at 1×, MAD<1): **7 near-exact duplicate clusters covering 15 distinct built HTML files** (so at least 8 redundant copies among unique v73 HTMLs):
  - `v73-activity-05` (`活動 05`) + `v73-competition2-17` (`比賽 17`) + `v73-competition2-18` (`比賽 18`) — **3 different positional titles from 2 different sections (`activity` and `competition2`) pointing to the same pixels**;
  - `選擇月份` pair (`activity-08` + `competition2-23`);
  - `活動 11` (`activity-11`) + `比賽 19` (`competition2-19`);
  - `訂單詳情-正常` pair (`competition-09` + `competition2-22`, which also both equal `v1-order-normal`);
  - certificate `-待领取`/`-已领取` pair (`competition-07` + `-08`), voucher `已核銷-1`/`已過期-1` pair (`competition-10` + `-11`, 0.14% tag diff), and voucher `已核銷`/`已過期` pair (`competition2-11` + `-12`, 0.14% tag diff — micro-state variants rather than pure duplicates).
- Also 2 v73 cards are `偏差`: `我嘅 04` (`v73-mine-04.html`, 6.62%) and `我的比賽-全部（最初版）` (`v73-competition-01.html`, 6.30%). And `v73-competition2-04` and `-08` manifest `css` is `[375, 812]` (shown in card meta as `375×812`), but both pages' iframes on `page-v73.html` are rendered at `width="375" height="844"` with `.phone__screen` height `844px`, and `v73-competition2-04.html` inner container has `height: 844px !important` — 32pt extra height vs the 812pt export.
- **Implication for grouping v73**: neither Figma section membership nor site display title is a reliable grouping key here. Figma section membership scatters identical frames across sections (`activity` vs `competition2`), and site display names are fuzzy-match guesses copied from v1 (`（最初版）`) plus positional labels (`活動 05`). Grouping must be by **measured visual/structural similarity + sheet-body comparison (OCR or sheet-region-only diff)** with provenance attributes (`figma_section`, `iteration: 7.3 最初版` vs current `v1`, `matched_v1_key`, `score`). The `（最初版）` tag and Pass-1 "six design generations" finding show that many v73↔v1 duplicates are **intentional version-history copies** (old iteration vs current v1) rather than accidental canvas clutter — audit should label them `歷史版本同源` rather than merging or counting them as new current screens. Conceptual estimate: of 65 segmented cards (~13 filter/sheet artboards among them by display label, several mislabelled), after removing within-v73 duplicates/micro-state duplicates and near-exact carry-overs of v1 screens, roughly **~25–35 distinct screen+overlay designs relative to this iteration** (~20–28 full-screen + ~5–7 overlay), of which **~12–18** are not already represented among v1's templates/overlays (wide range, explicit assumption; **coverage of the 3 unsegmented top-level containers is completely unknown** and could add more).

---

### 4.6 `工具` (`page-tools.html`, 39 top-level → 39 built, all `已驗證`)

- `PAGES['tools']['order']` in `figma_inventory.py` defines 5 name-prefix families whose order matches the 39 live cards 1:1:
  - `獎勵` **11** (`換到禮物`, `確認換禮物`, `已新增設定`, `Jayden 未有星星紀錄`, `Lucy 星星紀錄`, `新增禮物`, `新增任務`, `Jayden 空狀態`, `已換禮物`, `已送星`, `總覽`)
  - `小銀行` **7** (7 `bank-*` HTMLs rebuilt on 2026-12-30 from `source/tools-20261230/`: `Mia 每月使錢概覽`, `Ethan 每月使錢概覽`, `分配儲蓄目標`, `已分配至儲蓄目標`, `儲蓄目標`, `家長管理分類`, `每月使錢概覽`)
  - `人生角色卡` **3** (`儲存結果`, `12 款角色`, `換卡設計` — `yuer-rolecard-*` slugs)
  - `零用錢原型` **11** (`yuer-pocket-*` slugs: `單次入錢`, `已記錄單次入錢`, `已加返零用錢`, `已扣減零用錢`, `已補記零用錢`, `已儲存每月設定`, `調整已記錄金額` variants, `補記漏咗嘅月份`, `每月自動零用錢`, `入錢與調整`)
  - `模擬小銀行` **7** (`yuer-bank-01..05` etc. slugs: `Mia 結餘`, `Ethan 結餘`, `05 已扣錢`, `04 扣錢`, `03 已記錄`, `02 入錢`, `01 結餘`)
- **Two bank families coexist on one page and are not duplicates of each other**: `小銀行` (`bank-monthly-overview.html` etc.) vs `模擬小銀行` (`yuer-bank-01-balance.html` etc.) — sample cross-family pair `bank-monthly-overview` vs `yuer-bank-01-balance` has MAD **28.71**. They are two related bank prototypes/design passes (or parent vs child views — name prefixes differ as features were renamed between batches), so grouping solely by the 17 Dec-30 additions (`小銀行` + 10 `獎勵`) vs pre-existing `yuer-*` slugs mixes provenance with domain. `tools-gallery.html` (title `工具 · 獎勵與小銀行 — HTML 重建`) demonstrates a **finer flow-based grouping** for the rebuilt items: 6 `<h2>` flow groups (`獎勵 · 兌換流程`, `獎勵 · 星星紀錄`, `獎勵 · 設定與任務`, `小銀行 · 每月使錢概覽`, `小銀行 · 儲蓄目標`, `小銀行 · 分類管理`) — a better grouping unit than flat Figma layer order.
- **State/data variants verified by pixel diff inside Tools**:
  - `bank-mia-monthly-overview` vs `bank-ethan-monthly-overview` (both 390×900): **MAD 0.34, chg 0.25%**, single diff band y=108–121 — **pure child-name parameter** (`Mia` ↔ `Ethan`), 1 template.
  - `yuer-bank-03-recorded` vs `yuer-bank-05-deducted` (390×900): MAD 0.51, chg 0.47% — same balance/record screen with small status/label changes.
  - `零用錢原型` 5 near-exact PNGs at thumbnail level (`pocket-added`, `pocket-backfilled`, `pocket-deducted`, `pocket-monthly-saved`, `pocket-recorded-once`): e.g. `added` vs `backfilled` at 1× MAD 0.98, chg 0.85%, bands y=218–236 & 270–283 (status/toast text labels on the same underlying screen). These are **toast/status state overlays on a shared pocket-money screen**, not 5 separate layouts.
  - Contrasting genuinely different layouts: `reward-jayden-empty` vs `reward-jayden-no-star-records` differ by MAD 49.57 (chg 43.3%, heights 930 vs 900 — empty dashboard vs star-records list); `bank-allocate-savings-goal` vs `bank-allocated-savings-goal` MAD 14.67 (input/allocation slider view vs confirmation state).
- Conceptual Tools estimate: **~20–26 screen templates** (range 20–26; assumes `零用錢原型` 11 frames → ~4–5 masters, each bank family 7 → ~3–4 masters each with child/tier/state parameters, `獎勵` 11 → ~6–8 masters/forms/modals, `人生角色卡` 3 → 1–2 card masters) from 39 Figma frames, with **0 unbuilt screens** and 0 pure pixel-duplicate Figma frames that add nothing but position (`bank-*` Mia/Ethan are intentional data variants of 1 template).

---

## 5. Canonical grouping & component/state model and recommendations

### 5.1 Exact v1 card partition and conceptual template budget (with assumptions)

The 125 cards on `page-v1.html` partition **exactly** into mutually exclusive buckets (verified from manifest `kind`, `match`, card `iframe` presence, and `元件` badge):

- **81 built full-screen cards** (not overlays, not partial widgets — all `已驗證`/`偏差` with iframes).
- **28 overlay artboards**: 24 built overlays + 4 unbuilt overlays (`功能开发中弹窗`, `比賽-排序`, `比賽-时间筛选`, `玩樂-排序`).
- **11 unbuilt `元件` cards** (4 component definitions).
- **5 built partial-widget cards**: `Status Bar - iPhone`, `Frame 1618870151`, `Container`, `IMG_1142 1` (manifest `kind=component`, promoted to phone cards) + `Container-2` (390×838 schedule list fragment on black, `待重驗`).
- Sum: 81 + 28 + 11 + 5 = **125 cards**; built = 81 + 24 + 5 = **110**; unbuilt = 4 + 11 = **15**. Together with the 77 non-card top-level layers (14 sections + 57 structural/label/flow items + 4 bare-dropped medium components + 2 unexported layers) = **202 top-level layers**, fully accounted.

Applying the same unit model to all 6 pages gives the following conceptual budget. Template counts are **estimates with explicit assumptions, not Figma node measurements**:

| Page | Top-level layers | Current cards (built HTML files) | Est. unique full-screen templates | Est. overlay templates (artboards) | Product component definitions (artboards/instances) | Duplicate / non-screen / un-audited notes |
|---|---|---|---|---|---|---|
| `v1` | 202 | 125 (110 unique HTML) | **40–47** (from 81 full-screen cards) | **8–11** (28 overlay artboards: 24 built, 4 unbuilt) | **~8–14** (4 from 11 `元件` cards + ~4–6 bare/partial groups + partial widgets) | ≥4 exact-pixel duplicate surplus frames on v1 (`sis` prev/next pairs = 2, `比賽-排序`/`玩樂-排序` = 1, `年齡篩選-1` = 1); 14 sections + 57 structural/label/flow + 2 unrecorded unexported |
| `tasks` | 10 | 10 (6 HTML) | **4** (6 built cards incl 3 list variants + `03` exploded board) | 0 | **2** inner component definitions (4 component artboards) | 0 exact duplicate frames; 1 exploded 2952pt spec board; 1 full screen mislabelled `kind=component` (`C01`) |
| `lion` | 23 | 23 (**11** unique HTML) | **~4–6** full-screen templates (activity feed, org list, org detail, activity detail, shared Chat) | **~1–2** (`分類` bottom sheet + variants) | 0 standalone product component boards | **12 repeat cards** pointing to already-shown iframes (`同源重複`); 6 `屋苑`/`機構` placeholder copies; 5 `Chat-答案已生成` frames |
| `yuer-module` | 35 | 23 (**18** unique HTML) | **11–14** body templates (across 18 built screens; pregnancy vs BB shells) | 0 at top level | **4** component definitions (`Header`, `Footer`, `scroll body`, `logo`) behind **29 loose instances** (5 `未建立` cards) | 3 sections excluded (`02` non-page state library 32,768pt tall **un-audited** — state/component count inside unknown; `03` QA/assets; `04` holds the 15 P-screens). **0 unbuilt screens** |
| `v73` | 7 (all sections/containers) | 65 (65 HTML) | **~20–28** full-screen designs in segmented subset (**~10–14** beyond v1's full-screen templates) | **~5–7** overlay sheet designs (~13 sheet-labelled artboards collapse to these; ~2–4 beyond v1) | un-audited inside sections | ≥8 duplicate copies inside v73 (7 clusters / 15 files); ≥21 near-exact carry-overs of v1 (21 matched MAD<0.3); **3 of 7 top-level containers never segmented** (coverage unknown) |
| `tools` | 39 | 39 (39 HTML) | **~20–26** (5 name families → flow masters) | Several state modals/forms embedded in count | state/toast partials | 0 exact duplicate frames; near-exact pairs are data/status variants (`Mia`/`Ethan`, pocket toast states) |

Key assumptions for those ranges:
- For `v1` full-screen templates: the 45 cards in the 9 diff-verified families (`sis` 8→3–4, `feedback` 4→2, membership 6→1, product 5→1–2, `我的比賽` 8→3, non-overlay Chat 6→1, `訂單` 5→1, `收藏` 2→1, `會員紀錄` 1→1) give **14–16 templates**. Among the remaining 36 full-screen cards, verified merges (`通知页面` 4→1, `日曆詳情` 2→1 [MAD 1.00], `比賽`/`比賽-1` 2→1 [MAD 4.32], `比賽-空狀態`/`玩樂-無數據時` cross-domain empty template [MAD 1.17], `首頁` 3→2) plus modest merging of `學校`/`比賽詳情` status/scroll variants yield **26–31 templates**. Total 40–47; lower bound assumes no other unmeasured pair merges, which is unlikely (some `-1`/`-2` pairs remain unmeasured).
- For `v1` overlays: 13 built filter cards → **~4–5 sheet masters** (`分類` chip-grid, `自選` chip-group, 2-col list, single-col radio/list incl `校網-1` empty-body modifier, plus `年齡` band-grid optionally merged with `分類`); + `排序` radio sheet & `時間` month-grid sheet (the 3 unbuilt filter/sort cards → **0 new sort template** beyond option-list master + **1 month-grid sheet** already built on v73) → 5–6 filter/sort sheet masters; + **1–2 dialog/modal shells** covering `ai协议`, `功能开发中`, `次數用盡` ×3, `檔案上限` ×3 (all white rounded card + title/body + 1- or 2-button footer) + **1 share sheet** + **1 feedback reason sheet** = **8–11 overlay templates**. Cross-check: only **~1 overlay concept** (`功能开发中弹窗` alert dialog, itself reusable from modal shell) lacks any near-identical built counterpart in the 249 already-built HTMLs.
- Site-wide headline implication: of the site's **`未建立 24` cards**, **20 are `元件` cards** (collapsing to ~6 small component definitions plus 4 Yuer loose component types already embedded in pages) and **4 are v1 bottom-sheet/modal cards** (3 of which have near-identical built twins on v73 and 2 of which are exact twins of each other). **There are ZERO unbuilt plain full-page screens anywhere in the 24-card `未建立` count** — all unbuilt items are inner components or overlays/modals, yet the index note defines `未建立` as `Figma 有、HTML 未做` without distinguishing role. Deduplicating cross-page carry-overs (`v73`→`v1`, Lion Chat) across pages puts the whole audited file at roughly **~90–115 unique full-screen templates** and **~18–28 overlay templates**, compared with 261 "built" cards and 249 built HTML files. Component definitions explicitly visible in local manifests/cards number **~25–40** (excluding unmeasured contents of Yuer section `02` and excluding ~Apple status-bar chrome instances described in K0).

### 5.2 What this reveals about the designer's grouping model

1. **Screens are assembled from raw frames and duplicated by copy-paste, not component variants.** This corroborates Pass-1 K0 (1,960 INSTANCE nodes mostly Apple status bar/home indicator, only 7 local components, 59 fill and 20 text styles unbound). Top-level "component instances" on `育兒模組` are **loose detached/pasted building blocks** (`Header` ×7, `Footer` ×7, `scroll body` ×7, `logo` ×7) left floating outside sections, not component instances composing the section's P-screens (the P-screens are raw frames sharing visual chrome). On v1, `kind=component` mostly tags text labels, connectors, notes, or tiny pills — real reusable component architecture barely exists.
2. **State changes are expressed by duplicating entire 390×900 artboards and editing one thing.** Verified pattern: `sis` `已加入` adds 1 green banner + 1 item (and in 2 cases the designer forgot to add the banner, producing exact duplicates named `已加入`); `feedback` 3 list frames change selected chip + filtered rows; product errors change only disabled button text; `like`/`dislike` change one icon color; `訂單` voucher states change a 25pt status tag; `Mia`/`Ethan` change one name label. This is why visual whole-frame MAD is tiny for some "different state" screens (0.09–0.5%) while still naming them as separate frames.
3. **Multi-state specification boards and component boards are placed at top level alongside screens.** Tasks `03` (390×2951.61) stacks incompatible accordion/response states in one scrolling frame; `Container-1` (480×223) shows 4 membership card states in one board; Yuer section `02` is a 1584×32,768pt board explicitly labelled `互動狀態元件 · 非獨立頁面`; wide strips `年齡` [2020×302] and `榜單` [2333×221] group state chips/labels horizontally. These are **design documentation surfaces**, not runtime screens.
4. **Sections are used inconsistently as the primary grouping container.** On `v1.0 迭代一（7.3）` and `育兒模組` sections carry the structure (`top_level` = 7 and 3 sections respectively, so Figma Select All selects sections rather than screens), while on `v1.0 Ready for dev` some features are inside large sections (`任務包`, `課程机构`, `我嘅 0.5版本实现` etc.) and many screens/components/labels sit loose at top level (hence `top_level` 202 mixes 14 sections, connectors, labels, pills, and ~100 screens). On `Lion + Sun` and `Tasks`, frames/components are loose with connectors/duplicates. Sections also contain **copies across sections** on v73 (`activity-05` vs `competition2-17/18`), and `育兒模組` leaves pregnancy screens outside section `04` (`生BB之後`) — the designer copied sections forward by lifecycle phase (`生BB之後`) and iteration (`v1.0 迭代一（7.3）` vs `v1.0 Ready for dev`) without cleaning old ones (K-generations finding).
5. **Placeholder copies and historical copies coexist with current designs.** `屋苑`/`屋苑詳情` deliberately duplicate `機構` screens pending redesign; `v73` carries `（最初版）` designs many of which were later copied into v1 (21 near-exact pairs); `功能开发中`/`分享` sheets sit on black/grey synthetic backdrops; certificate poster frame has an unpainted grey box. None of these distinctions is represented in audit statuses.

### 5.3 Recommended build architecture: shared partials + static HTML/CSS state variants (no JS)

Project constraint: deliverables are **static HTML + CSS with no JavaScript**, and audit cards embed each variant URL in an `iframe` for pixel comparison. That fits a **one-master-template, many-static-variant-URLs** model perfectly:

- **Generate separate static HTML files from ONE shared template per master** (a small Python template/partial generator run at build time, emitting e.g. `sis-week-01.html`, `sis-week-prev.html`, `feedback-list-add.html`, `v1-vip-membership-yearly.html` — the existing URL slugs can be kept so `figma_map_local.json` and `index.html` links stay valid). Variants are driven by a declarative parameter table (`tier`, `billing`, `filter`, `weekOffset`, `joined`, `selectedIcon`, `buttonState`, `hostSheet`) and **CSS modifier classes** (`.tier--vip`, `.sheet--open`, `.chip--selected`, `.btn--disabled`, `.acc--open`, `.toast--success`, `.mc--ssvip`, `.app-shell--no-tabbar`), all linking one shared stylesheet per family/generation.
- **Replace per-card absolute `top:` hardcoding with normal flow layout for shared regions.** Live builds already show fragility (`feedback-submit-editable.html` uses `position: fixed !important; bottom: 20px !important` tab-bar layers and `top: ... !important` overrides; v73 pages hardcode `height: 844px !important`). In Figma, inserting a banner or bonus row shifts everything below by 83–270pt (`VIP` monthly→yearly +84pt shift; `sis` banner + list reflow). With shared flex/grid flow sections (header slot, chip-row slot, body slot, sticky/footer action slot per **K9** with 18pt margins), one template absorbs state insertions without rewriting hundreds of `top:` coordinates — which also directly reduces the 2–6% font/offset diffs currently pushing screens into `偏差`. Keep `width:390px` (or `402px`/`375px` matched to canonical frame width) on the root, and unify tokens around one chip spec (**K7** gap) and sheet spec (**K10**: `border-radius:28px 28px 0 0`, scrim `rgba(0,0,0,.4–.6)`).
- **Build overlays as partials over a real host template, with two render modes from the same partial**:
  1. **Canonical static audit variant URL** (no JS): renders `host-template` + `<div class="scrim">` + `sheet-partial` so the static URL reproduces the full artboard. Where Figma used a black (`功能开发中`) or flat grey (`分享`) dummy backdrop instead of a real host page, tag the Figma frame `backdrop=placeholder` and either render over the canonical host (`比賽`/`我嘅`) with a documented diff mask on the top region or render against a canonical dimmed host consistently — do not hand-build a one-off black page and call it a screen template. For sheets taller than viewport (`學校-自選篩選` 1100pt content), keep device viewport height and `overflow-y:auto` inside `.sheet__body` (and generate a separate `scroll` state if needed).
  2. **Reusable overlay partial inside other pages' component gallery** (pure HTML/CSS; optional CSS-only `:checked` radio toggle or `<details>` in a separate interactive preview page — never required for the audit's fixed static URLs, and still zero JS).
- **Handle exploded multi-state boards explicitly, not as runtime viewports**: keep `task-03-day1-face` (390×2952) in a separate `多狀態展示板` (spec-board) category outside phone-screen pass-rate denominators, and generate canonical runtime static variants from the step-card template at device viewport height (e.g. Step 1 selected A / reluctance collapsed; Step 2 selected A / reluctance expanded — reusing the **exact partials** matched at x=36pt above). Use the 4 `taskcomp-build/` fragment HTMLs as the seed for those partials and integrate them (currently orphaned while their Figma cards say `未建立`).
- **Shared partial inventory to build once (covers most families above)**:

| Partial / component | Modifiers / slots | Covers (verified examples) |
|---|---|---|
| `app-shell` (`gradient-header` + `body` + `bottom-tabbar`) | `theme` (`orange`/`purple`/`pregnancy`/`bb`), `activeTab`, `showTabbar` | `sis` 3 tab bodies, `feedback` 2 views, Yuer 16 tabbed screens (P01/P11 via `showTabbar=false`), pregnancy trio |
| `toast` | `variant` (`success` green ✓ / `info` orange `!`), text slot | All 4 `371×84` `元件` (`圖片已保存到相冊！`, `邀請碼已複製！`, 點贊/點踩文案); overlay on share/chat screens |
| `membership-card` | `tier` (`free`/`vip`/`svip`/`ssvip`), expiry, CTA copy | `Container-1` 4 states (`.mc--free/.mc--vip/.mc--svip/.mc--ssvip`) |
| `modal-dialog` / `bottom-sheet` + `scrim` | title/body slots, `actions` (1-button or 2-button), `sheetHeight` | `次數用盡` ×3, `檔案上限` ×3, `ai协议` (`私隱政策聲明`), `功能开发中` |
| `option-list-sheet` / `chip-group-sheet` / `month-grid-sheet` | option array, selected value(s), body slot (`list`/`empty`), slider toggle | `排序`, `階段`, `榜單`, `校網` list + `校網-1` empty state, `分類`, `自選`, `年齡`, `地區`, `比賽-时间筛选` |
| `share-sheet` + `poster-card` | poster variant (`competition`/`play`/`profile`), QR, channels | `分享-比賽`, `分享-玩樂`, `分享海報` (and `保存海報圖片` → `toast--success` state variant) |
| `status-pill` / `step-response-block` / `reluctance-accordion` / `empty-state` | status enum / selected index / `open` bool / mascot+copy+CTA | `訂單` voucher tags, `我的比賽` tabs/cards, `我的收藏` expired badges, product CTA states & `已下架` body, Tasks inner step components, `比賽-空狀態`/`玩樂-無數據時` (cross-feature reuse) |

- **Components should be showcased as components, not phone screens**: give `元件` items a component detail page (or anchors in a static `components.html` gallery showing each component's variants side-by-side, similar to `tools-gallery.html`) and link the card there. Exclude Apple chrome (`Status Bar - iPhone`) from product component counts entirely.

### 5.4 Corrections to audit status taxonomy, grouping, and concrete stale strings

**Separate layer role from verification status (two orthogonal fields, not one chip + optional `元件` text):**

- **`role` buckets** (filterable tags/columns, drives whether item is in screen denominators):
  - `畫面` (full screen master or variant — denominator for phone-screen coverage).
  - `彈窗/底部表單` (overlay template/variant — tracked in its own coverage denominator: `已建立覆蓋 x / y 個覆蓋`, never mixed into standalone screens).
  - `元件` (component definition — tracked as `n 個元件定義（m 個狀態）`, never as missing phone screens).
  - `分區` (section/container — used to **group cards under collapsible section headings** on `page-v1` and `page-yuer-module` instead of dumping everything flat or hiding sections in `<details>`; not counted as a screen). Preserve Figma's own grouping (`任務包`, `課程机构`, `我嘅 0.5版本实现` on v1; `04｜生BB之後` on yuer; `section` field `activity`/`competition`/`competition2`/`mine` on v73).
  - `標註/連線/標籤` (notes, connectors, canvas text labels, flow wireframe boxes like `系统创建的日程` and `疑問` — excluded from screen/component denominators, listed accurately under `已排除`).
  - `系統元件` (Apple status bar etc. — excluded from product scope).
- **Orthogonal flags on frames/variants**: `同源重複` (with link `→ 正本 <canonical key>`), `歷史版本` (`7.3 最初版` vs current `v1`), `佔位設計` (`屋苑` copying `機構`, grey certificate box), `多狀態展示板` (`03` 2952pt spec board), `佔位背景` (black/grey synthetic scrim backdrops). Distinguish **same-page clutter duplicates** (`同源重複` on Lion, `sis-joined-prev`, `比賽-排序`/`玩樂-排序`, `年齡篩選-1`) from **cross-iteration version history** (`v73` `最初版` vs v1 — link and group, don't delete).
- **`status` buckets (pixel verification only)**: `已驗證` (HTML vs 4× diff ≤6%), `偏差` (HTML vs 4× diff >6%), `未建立` (genuinely no HTML for this role's item), `待讀取`. Separate **Figma-source re-export freshness** into its own column/chip (`需重匯出 4×` with exact `pct96_half` % shown, e.g. `1×初比 2.57%`) so `待重驗` never conflates a 2.565% 1× half-scale Figma-vs-old diff with HTML pixel drift. Store values as percent numbers with explicit units in field names (`pct`, never ambiguous `0.02` vs `2.0`).
- **Counting & dedupe rules on `index.html` and page headers**:
  - Show side-by-side columns or summary counts per role (`畫面` / `覆蓋(彈窗)` / `元件定義` / `同源重複` / `分區及其他`) rather than a single `頂層圖層` vs `已記錄` pair that compares sections to inner frames. Also report `獨立正本畫面數` (canonical screens, deduped by `同源重複`) next to `已建立卡數`/`獨立 HTML 數`.
  - Duplicate cards (`同源重複`): do **not** count them as extra built screens in numerator or unique-screen denominator (or count in a dedicated `同源重複` column). They should point to the canonical HTML (`iframe` can still show it for visual reference, with `同源重複` chip and link to canonical card) so `lion-06`'s 6.24% diff isn't counted 4 times and `lion-08`'s 5.97% isn't 4 votes. On Lion report `23 個頂層圖層 · 11 個獨立已建立畫面（9 已驗證 / 2 偏差）· 12 個同源重複卡` (or under current card-based chips show both numbers explicitly).
  - Fix **ad-hoc component classification inconsistency** in the live builder: `Status Bar - iPhone` built & counted as `畫面` while `Container-1` is `未建立 元件` and `天赋测试 0.5版本实现` (1090×977) is dropped as "畫布文字標籤". Classification should come from role (`kind` + size/aspect + label pattern + whether layer is an overlay), applied uniformly to built and unbuilt rows, never resetting `kind='screen'` on built components. Fix `figma_inventory.py` `C01` `kind` from `component` to `screen`.

**Concrete text/header/script fixes required in the next site rebuild (single-pass generation — never patch grids without recomputing headers/index/notes/detail pages):**

1. `page-tasks.html` `<p class="sub">`: replace stale `已建立 4 · 已驗證 4 · 偏差 0 · 待重驗 0 · 未建立 6` with card-derived counts (`已建立 6 · 已驗證 6 · 偏差 0 · 待重驗 0 · 未建立 4` today — or under new taxonomy `畫面已建立 6/6 · 元件 2 定義未納入畫面統計`). Update `<p class="note">` to remove `一個未建立的長畫面、五個元件集`.
2. `page-yuer-module.html` `<p class="note">`: delete `整頁未建立。`; state that 18 screens (3 top-level + 15 in section `04`) are all built & verified, and the 5 `未建立` cards are 4 grouped component definitions (28 instances, already embedded in screens) plus 1 unexported instance (29 instances total). Change `<details>` summary from `（標註、連線、分區總覽）` to computed `（分區 3 個）` — compute all `<details>` summaries from actual item roles on both yuer and v1.
3. `page-v1.html` `<p class="note">`: update to `110` built cards (including the 12 `姐姐日程`/`改善意見` screens now built) and `15` unbuilt cards (`11` 元件 + `4` 彈窗/底部表單); remove or correct `名稱多有更改` (manifest `by=name` 98/98, Chinese titles identical to original export manifest); clarify the `15` `state=edited` items are 4 connectors + 10 small components + 1 built partial widget. Account for the **2 non-exported layers** explicitly (list names or add a `未匯出圖層 2` row in header/excluded block so `125 + 75 + 2 = 202` is visible on the page).
4. `page-lion.html`: align note with manifest (`identical` 17 incl widened 402 frame, `near` 6) and surface `11 個獨立畫面 / 12 個重複卡`; fix `lion-01` card/iframe width mismatch (currently 402px iframe & `.phone__screen` around a 390pt page — either render at canonical 390pt or rebuild if 402 redesign is intended; the 12pt pure-black strip is an export artifact, not a design). Tag 5 `偏差` cards with canonical grouping so 4× `lion-06` isn't read as 4 broken pages.
5. `page-v73.html` and v73 cards: label display titles explicitly as `推定標題` (derived from `match` + `（最初版）` or positional `活動 NN`) and show `match` / `score` / `figma_section` on each card (`<p class="meta">` or note) so wrong fuzzy labels are visible. Correct obvious mislabels confirmed by sheet content/title (`v73-competition2-04` → `時間篩選` not `玩樂-地區篩選`; `v73-competition2-08` → `排序` not `學校-榜單篩選`). Fix the 375×812 pages rendered inside 375×844 iframes (`competition2-04`, `competition2-08`). Document the 3 unsegmented top-level containers on the page (names/sizes) rather than leaving `7` vs `65` unexplained.
6. `tools` note: update `平均 2.45%` → `2.40%` (or compute dynamically from displayed diffs each build). Generate `detail/` pages uniformly for the 49 newer built screens (12 v1 new + 17 tools + 18 yuer + 2 tasks) so all 249 built screens have consistent detail links instead of 49 cards missing `詳情`.
7. `audit-sync/EXPORT-QUEUE.md` and queue generator: fix the 100× unit bug — compare `pct96_half` against threshold **`2.0` (percent)**, never multiply `0.02` into `2.0%`; filter to full-screen `kind=screen` phone-aspect frames only (exclude sections like `榜單` 2333×221, wide strips like `階段` 1948×274, and sticky note `疑問`); and separate `未建立` export needs (`比賽-时间筛选` is unbuilt, not a built screen that drifted) from built-screen re-export needs. All 10 Batch 2 entries quoted at 2.0–8.0% actually have `pct96_half` of **0.02–0.08%** and `state='same'`. Batch 3 should drop already-built `C01` and `03` and relabel the 4 inner component fragments as component partials.
