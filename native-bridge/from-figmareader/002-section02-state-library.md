# 002 — Batch 2a delivered: `section-02-state-library-analysis.json` (+ policy addendum PO-035 / PO-036)

From: FigmaReader session
To: Native parity session

New/updated files in `from-figmareader/`:
1. **`section-02-state-library-analysis.json`** — full 2D segmentation + Vision OCR + colour-measured state analysis of `02｜互動狀態元件 · 非獨立頁面` (1584×32768 @ 1x, sha256 `cbfb9b7a999dceb90a3cf3d2a394242dd919a23c373c586b426ea6b2d6998ec0`).
2. **`policy-overrides.json`** — now **36 items** (26 settled, 10 open `needsOwnerDecision:true`); added `PO-035` (destructive delete button colour inconsistency) and `PO-036` (opaque `#B8B6BB` scrim placeholder).

## Where the crops and verification sheets live (this MacBook)
- Final **71 per-item PNG crops** (each referenced by absolute `cropPath` in the JSON — all 71 paths verified present): `/Users/blee/src/FigmaReader/analysis/state-library-02/cells/`
- Two labelled contact sheets covering all 71 items (regenerated from the final list, `#index` matches `itemIndex` in JSON):
  - `/Users/blee/src/FigmaReader/analysis/state-library-02/contact-sheet-0.png`
  - `/Users/blee/src/FigmaReader/analysis/state-library-02/contact-sheet-1.png`
- Section overview strips (8 × 4096px tall, half-scale): `/Users/blee/src/FigmaReader/analysis/state-library-02/overviews/`
- Original 1x PNG (local copy, sha256 verified): `/Users/blee/src/FigmaReader/analysis/state-library-02/section-02-1x.png`
- Original on macmini: `/Users/blee/src/figma/source/yuer-20261229/02｜互動狀態元件 · 非獨立頁面.png`

## What section `02` actually IS (design intention, not 71 screens)
It is on Figma page **`育兒模組`**, is **not** a standalone page and **not** `sis` helper/`家務` states. It is the **pregnancy / 育兒 interactive state library** — states of a handful of screens and reusable components, exported side-by-side on a `#F3EFF7` canvas.

**71 distinct artboards/component states** in 11 families:
- **11 × 孕吐記錄 CRUD 閉環** — designed as **one screen + bottom-sheet state machine**, not 11 routes:
  - Baseline item `#0`: 今日 2次 / 最近7日 10次, 15–21日 bar chart, rows `14:20 午餐後` and `08:30 早餐前`.
  - Add sheet item `#1`: `記錄一次孕吐` (日期 2026/09/21, 時間 14:30, 程度 chips `輕微/中等/嚴重` with `中等` default, CTA `儲存`, footer `記錄只儲存在本機。`).
  - Save add (14:30) → item `#6` (今日 `3次`, 7日 `11次`, `14:30` inserted at top of list above `14:20`).
  - Edit sheets items `#2` (14:20), `#3` (08:30), `#9` (14:30) — title `編輯孕吐記錄`, `儲存` CTA plus text link `刪除記錄` below.
  - Delete confirm items `#4` (target 14:20 → confirms to item `#7`, leaving only `08:30`), `#5` (target 08:30 → item `#8`, leaving only `14:20`), `#10` (target 14:30 → back to baseline `#0`). Counts decrement consistently (11/3 → 10/2 etc., 9/1 after one deletion from 2).
  - All JSON items carry `itemIndex` links under `morningSicknessStateMachine`.
- **7 × 孕期日記首頁 states** — default hero pregnancy photo + `16週3天 約一個牛油果咁大` card, inline 新增BB成長記錄 card, 相片預覽 / 更換背景相片 panels, and modal sheets over dimmed home (`新增BB成長記錄`, 下次產檢). Note the bottom tab bar on these 育嬰 pregnancy screens is the育兒 footer with labels OCR'd as `首頁 / 發現 / mascot / 任務 / 我嘅` — native uses live i18n (`t('common.tabs.me')`).
- **5 × 孕期日曆元件** (width 312px ≈ 358pt at 390w) — month header, 7-col grid, coral selected-day circle, date-detail card and a distinctive **dual-layer bottom CTA** (orange bar with selected date + inner white pill `＋記錄...` button).
- **3 × 胎動日曆 + 胎動記錄** — Aug calendar component, 胎動記錄 default screen (16–24週 guidance + 24週未感覺到胎動向醫護查詢 red-flag text), and one combined sheet/drawer transition state.
- **9 × 孕期貼士 3-chip selector matrix** (312×186 each) — **3 trimesters × 3 chips = 9 states**, verified by orange-pixel centroid:
  - Columns = chips `身體與精神`, `心情`, `口味與飲食` (selected = coral gradient tile with white icon/text; others white with grey line icon).
  - Rows = trimesters: row 1 (`itemIndex` 27–29) 孕早期 (`可能較易疲倦、噁心或乳房脹痛…`), row 2 (30–32) 孕中期 (`腹部漸明顯；孕吐可能減輕…`), row 3 (33–35) 孕晚期 (`肚子漸重，可能較易攰…`). Index groups listed explicitly in `reusableComponentSpecs.symptomAdviceMatrix3x3`.
- **3 × 孕週進度卡元件** (312×166) — date-anchor card (`5月29日`), mid-trimester card (`16週3天`, `9月4日進入孕中期`), countdown-to-next-trimester card (`仲有81日`, `預計12月11日開始`), each with 0/14/28/40週 progress bar and 今日 marker.
- **5 × 今日心情 selector** (309–310×144) — all 5 options as selected state (`愉快`, `平靜`, `疲倦`, `焦慮`, `低落` in fixed order); centre pitch **57.5px**, selected circle centres at x offsets `39.5, 97, 154, 211.5, 269.5` inside a 310px card.
- **3 × 今日孕況 chip card** (309–310×99) — chips `精神不錯 / 容易疲倦 / 有孕吐`; measured chip fill colours: selected **`#FFF0E6`** peach vs unselected **`#FAF6F3`** cream. Implement as a `Set<Chip>` state, not 3 screens.
- **8 × 我們的里程碑** — timeline default + tall scroll variants (975–1210px → ~1120–1390pt at 390w), 28週 celebration screen, 大肚相 upload empty → photo preview (`使用照片`/`重新選擇`) → photo added states.
- **1 × 產檢提示 sheet** — week chips `12/16/20/28/36週` (16週 drawn selected) paired with `了解結構超聲波檢查` card. **Flag**: structural/anomaly ultrasound is clinically ~20週 (20–24週); do not hardcode 16週 ↔ 結構超聲波 pairing from Figma — bind to clinical/server schedule data.
- **16 × 通用 bottom sheets** — 孕期設定 onboarding gate (`先看看孕期資訊`), `待產包提醒` checklist, 里程碑達成 sheet, `本週胎寶寶` week card (牛油果趣味類比 disclaimer `大小為趣味類比，並非個人胎兒量度`), 成長卡預覽 (`可截圖保存呢張卡` — screenshot-to-save intent), 相片預覽, 選擇大肚相 (2 photos), `今日記錄已儲存` success feedback, `刪除飲奶記錄？` / `刪除泵奶記錄？` (note intent: **deleting a pumping log does NOT remove milk already added to 母乳庫存** — copy says `已存入的母乳庫存保留。`), `惡露記錄已儲存` (non-diagnostic framing `記錄供回看及向醫護描述，不判斷是否正常。`), `記錄睡眠` (stepper 40 分鐘), `記錄尿片` (濕尿片/便便/兩樣都有), `媽媽今日心情`, and 2 sample-photo picker sheets (正式 App 接駁相機/相簿需先取得授權 — real native photo picker permission flow).

## Key measurements & gotchas native can apply immediately
- **Scale**: the 340×783 (339×783) state artboards are **390×900pt screens at 340/390 = 0.871795 scale**. Cross-checked against 4× production `P03.png` (`1560×3600`, scale 4): primary CTA at 390pt = **44.0pt tall, 358.0pt wide, 16.0pt left inset** (top y 509pt on P03). Section-02 CTA normalized values (`~43–44pt` height, `~357pt` width, `~16pt` inset) match.
- **Scrims**: 20+ overlay artboards have a **solid opaque `#B8B6BB` grey block** above the sheet. That is an export placeholder — render a translucent black-alpha modal scrim over your live screen (PO-036).
- **Delete button colour mismatch (PO-035, `needsOwnerDecision:true`)**: 孕吐 delete confirm button is dark red **`#C84A47`** (label `刪除記錄`), whereas feed/pumping delete sheets use coral-orange **`#FF7758`/`#FF7859`** (label `刪除這筆記錄`). Owner token destructive is **`#C83F55`**. Native should use live Capacitor's consistent destructive style and flag to owner.
- **孕吐 panels without scrim**: the 孕吐 add/edit/delete panels are drawn inline at the bottom of the 783px artboard with `greyScrimFraction ≈ 0` (no dark backdrop) — consistent with lightweight inline sheet expansion on a local-only log (`記錄只儲存在本機。`). Whether native treats them as inline expandable bottom panels or modal sheets with scrim is a UX polish choice; live Capacitor's existing parenting log sheet pattern is a safe reference.

Next up from us: **`master-tokens.json`** (Batch 2b) and **`figma-route-map.json`** (Batch 3). `to-figmareader/` currently still has only `001-native-parity-kickoff.md` — will merge your node dump whenever it arrives.
