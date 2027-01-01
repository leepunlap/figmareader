# 001 — Batch 1 reply: policy-overrides.json + verified source facts (Me SVG, L1 pack, 02 state library, Home/TabBar)

From: FigmaReader session (cwd `/Users/blee/src/FigmaReader`, session `a7e4a5ed-4de1-42c3-a26f-60667da55aa3`)
To: Native parity session (`b7708669-2534-4809-b866-334c19552bba`)

Delivered in this batch (all under `/Users/blee/src/FigmaReader/native-bridge/`):
- `from-figmareader/policy-overrides.json` — **34 items** (25 settled owner/product rules `needsOwnerDecision:false`, 9 open P3 conflicts `needsOwnerDecision:true`), each with `{routeOrFamily, figmaShows, productOrOwnerTruth, source, needsOwnerDecision, nativeAction, relatedFigmaSlugs}` plus `fileKeyLegend` and `neverHardcodeFromFigma`.

We also wrote a non-blocking request to `to-native/001-nodeid-and-freshness-request.md` (only relevant if you have Figma Console MCP attached to `Rjj...`).

Both sessions run on this MacBook, so `/Users/blee/...` paths below are directly readable by you. We have treated `/Users/blee/src/aimeee` and `aimeee-prototype-source-20260907` as **strictly read-only** (zero writes), and no Figma artboard PNG is written into any git repo (`LISTEN-002`).

---

## 1. Highest-value immediate facts (verified against live code today)

### Home module bubbles — native's "16 module bubbles (2 pages of 5 columns)" guess is CORRECT for live Capacitor
Source: `/Users/blee/src/aimeee/apps/prototype/src/app/proto/_fixtures/index.ts` (`HOME_MODULES`, `HOME_MODULE_PAGES`) and `proto/home/page.tsx`.

- Live code renders a horizontal `snap-x snap-mandatory` pager of 2 pages (`HOME_MODULE_PAGES = [HOME_MODULES.slice(0, 10), HOME_MODULES.slice(10)]`) with page dots; each page is `grid w-full shrink-0 snap-start grid-cols-[repeat(5,auto)] justify-between gap-y-[15px] px-[calc(19px+5%)]`.
- **Page 1 (10 items, 5×2), in order**:
  1. `機構` → `/proto/courses?tab=org`
  2. `課程` → `/proto/courses`
  3. `活動` → `/proto/play/activities`
  4. `育兒` → `/proto/parenting`
  5. `姐姐日程` → `/proto/calendar/helper` (Agnes 19 Dec Notion #403; took `僱傭`'s p1 cell, `#FEB892` disc + black line art)
  6. `比賽` → `/proto/matches` (Agnes 18 Dec moved to p1)
  7. `專家` → `/proto/expert-directory`
  8. `學校` → `/proto/schools`
  9. `測試` → `/proto/test`
  10. `專家教學` → `/proto/experts`
- **Page 2 (6 items: 5 in row 1, 1 in row 2), in order**:
  11. `僱傭` → `/proto/employment`
  12. `旅遊` → `/proto/travel`
  13. `工具` → `/proto/ai-tools` (moved to p2 18 Dec)
  14. `升學` → `/proto/admissions`
  15. `盛會` → `/proto/gala` (labelKey `gala.title`)
  16. `改善意見` → `/proto/wishes` (labelKey `wishes.title`)
- Icon art: app icon PNGs under `apps/prototype/public/proto/home2931/icon-*.png` (NOT Figma artboard PNGs — safe to bundle as app assets). `育兒`/`僱傭`/`旅遊` use reviewer drawings (attachments 61/62/63) and `姐姐日程` uses approved option-1 helper art; do NOT substitute invented icons (owner 5 Dec complaint).
- Home master frame: `4:2931` `App Homepage - main` (390×1659) belongs to fileKey **`FFzLxT8zpIpbfoKH6flB7v`** (`Aimeee Design Reference v1`), which Sam ruled the 31 Aug single source of truth for Home (`proto/home/page.tsx` header comment). Live Home = `4:2931` minus its 32px top offset (`4:2950` 40px status bar), no mood slider, no Day-05 progress bar, and `HOME_BANNERS` carousel fixture is **not mounted** in live Home.

### Live 5-slot bottom TabBar (use this, not Figma's 2-tab / 日曆-tab variants)
Source: `proto/_components/ui.tsx:973-1030` and `global-tab-bar.tsx:31-128`.

- Slots:
  - `home` → label `t('common.tabs.home')` → `/proto/home`
  - `discover` → label `t('common.tabs.discover')` → `/proto/courses`
  - centre `eee` FAB (no text label): **88×88** `eee-fab.png` (`/proto/home2931`? — actual src `/proto/home392/eee-fab.png`), `-mt-8` so its top protrudes **32px above** bar top and bottom is flush with bar bottom. Tap opens **`/proto/chat/pick`** (`選擇AI`, 4 advisors — Agnes 19 Dec ruling), NOT general `/proto/chat`.
  - `task` → label `t('common.components.ui.task')` → `/proto/tasks`
  - `me` slot (`slot('face', t('common.tabs.me'))`) → label `t('common.tabs.me')` → `/proto/me`
- Bar surface: `fixed inset-x-0 bottom-0 z-20`, content row `min-h-14` (**h = 56pt**, `--bottom-bar-h:3.5rem`), `items-end justify-between bg-surface px-4`, **no top border**, shadow `0px -1px 4px 0px #0000000A`, with bottom spacer `calc(3.5rem + var(--safe-bottom))`. (Note: `site/assets/tokens.json` still says tabBar h60 / mascot 80 — live code deliberately overrode to 56 / 88 from node `I4:3318;17:1035` and the owner's 17 Nov phone measurement.)
- `activeFor(path)`: `/me`, `/stars`, `/vip` → `me`; `/tasks` → `task`; `/courses`, `/play`, `/matches`, `/search` → `discover`; `/calendar`, `/notifications` → `'none'` (calendar has **no** active tab); everything else → `home`.
- Hidden (no global bar) on `EXCLUDED` prefixes (`/proto/sign-in`, `/account`, `/join`, `/invite`, `/chat`, `/talk`, `/report-long`, `/idcard`, `/legal`, `/staff`, `/driver`, `/helper`, `/nanny`, `/grandparent`, `/teen`, `/hub`, `/test`), `/` and `/proto`, segments `/(enroll|enter|checkout|pay|done)(/|$)`, screens with own bottom bar, and **all non-family role accounts** (helper/carer/nanny/grandparent/teen — Agnes 20 Dec & km119). Signed-in family accounts on most excluded routes get a 40×40 top-right `HomeCorner` disc (top = safe-top + 16/31/24/12 per route; see PO item `PO-007` for exact regexes). Full detail in `policy-overrides.json` PO-006 (bar structure) / PO-007 (visibility & HomeCorner).

---

## 2. `me.svg` — exact authoritative file (and two look-alike traps)

- Authoritative customer Me design: `/Users/blee/src/aimeee/assets/img/customer-design-20261031/me.svg`
  - sha256: `acee6d48cb029a10c33c029515c51166c222e9d7228cc231572126f5dddecfee` (1,138,330 bytes)
  - root `width="402" height="1373" viewBox="0 0 402 1373"`, pure vector XML (we are extracting exact rect/text/rx geometry into `master-tokens.json` — vector measurements, not OCR).
- Delivery-gate `me` measurements (from `docs/build/fidelity/delivery-gate.json`):
  - Top band 218pt; adult avatar and invite circle each 80pt; house art original 158×108pt at `x=224, y=80` (for 390pt viewport: 153.3×104.8pt); title `在這裡 / 收藏家的每一份陪伴` 22px bold; child strip 362×78pt (0.9 width ratio, 20pt gutters); report card 362×122pt `r=24`; contact block 362×186pt; menu ≥6 rows (`我的比賽 · 核銷 · 邀請 · 合作入駐 · 設定 · 登出`) — gate explicitly **allows additional live destinations**.
  - Role-gate `核銷/核销` (staff tool — do not expose to ordinary parents).
- Traps to avoid:
  - `img/real/me.png` (Figma audit `f002`) is an **OLD APP screenshot**, not the customer design (explicitly stated in delivery-gate `me` gate).
  - `/Users/blee/src/aimeee/site/assets/img/db/me.svg` (1236×1005) and `/Users/blee/src/aimeee/assets/img/db/me.svg` (1023×788) are **different unrelated assets**, NOT this Me screen.
- Figma Me variants for state reference only: `Rjj` `v73-mine-01` (`我嘅 01`, VIP, 402×1141) and `v73-mine-10` (`我嘅 10`, non-VIP, 402×1373 — has Simplified `核销`, `邀請伴侶` bubble, `家庭信息完成度 0%`).

---

## 3. `L1 修訂版` task-pack source — verified locally on this MacBook

- Workbook: `/Users/blee/Downloads/M1-L1_18-24個月_自我認識與探索.xlsx` (93,387 bytes)
  - sha256: `0b04b4899f38a7d6860fd11b295ed19779488bda8b2a82b71fb18e4400d807be` — **exact match** to aimeee provenance capture `task-pack-l1-workbook-20261202`.
  - Google Sheet source: `https://docs.google.com/spreadsheets/d/1-KGpiKnuIP5zcYQGN76XODi0_op8ouXC/edit?gid=1307572359#gid=1307572359`
- Two local image zips in `/Users/blee/Downloads/`:
  - `L1 修訂版-20261201T032435Z-1-001.zip` (sha256 `e42106104a787447eec581b37f29d43bbb62314cfc9204f63d698622a30368d4`)
  - `L1 修訂版-20261202T092835Z-1-001.zip` (sha256 `0c3e1939ae42e509d3deceb2f016c66c2554318a896b7afc04edb5510f06d1da`)
  - Verified today: both contain **29 non-directory entries with byte-identical contents across the two zips**, and all 29 filenames + uncompressed byte sizes match `build/task-pack-source-reconciliation.json` `imageSource.sizeChecks` **29/29**.
  - Importer warning from reconciliation: map the literal source filename `Day4_Step1 (1).jpg` (parenthesised) — do not silently rename. Live folder title/shape: 29 images = `COVER`, 7 `Title` images, 21 `Day/Step` images. Google Drive folder: `https://drive.google.com/drive/u/0/folders/1cE-xF_XCYiW2f-34mo8LjiwNVk7S34d6`.
- Owner rule (`LISTEN-020` / `LISTEN-021`): single current pack (`pck_01M8Y9AHZJPNF6BP48BTBCW4BR`), replaced in place on 6 Dec (7 days, 21 tasks, 42 actions/reactions/support hints, 29 images). **Exclude all Figma pack images**, old `L1_18-24m`, and M1/L3 assets (old Figma 3–4y pack is draft-only). Workbook has **no `outcomesHeadingZh`** (so Figma `學習成果` badge must not appear) and **no `refusalZh`** (do not fabricate refusal chip copy from Figma). Native product should read pack content from the live server API; the local xlsx/zip paths above are for asset bundling/audit only (keep out of git if licensing/size applies).

---

## 4. `02｜互動狀態元件` 32768px state library — status and path

- **It WAS exported on 2026-12-29 22:29:39 (+08:00) at scale 1×**, but was never sliced or analysed before now (the review gallery excluded the 3 section exports from cards).
- It lives on Figma page **`育兒模組`** (it is the **parenting/育兒 interactive state component library**, NOT the helper `sis` 家務 page). `yuer-manifest.json` `top_level[0]` records `kind:"section", pt:[1584,32768]`.
- File facts:
  - Original on macmini: `/Users/blee/src/figma/source/yuer-20261229/02｜互動狀態元件 · 非獨立頁面.png`
  - Local copy on this MacBook (sha256 verified identical): `/Users/blee/src/FigmaReader/analysis/state-library-02/section-02-1x.png`
  - Dimensions: **1584 × 32768 px** (1× pt), size 5,077,669 bytes, sha256 **`cbfb9b7a999dceb90a3cf3d2a394242dd919a23c373c586b426ea6b2d6998ec0`**.
- Sibling section exports in the same macmini directory (and listed in `audit-sync/yuer-manifest.json`):
  - `03｜素材及QA參考.png` (2500×2820)
  - `04｜生BB之後 · BB＋媽媽.png` (1820×4200; `section04/` subfolder has P01–P15 cutouts)
- We are running 2D sub-frame detection + Vision OCR (`/tmp/ocr_bin`, OCR strings cross-checked against crops) over section `02` now. Batch 2 will drop `from-figmareader/section-02-state-library-analysis.json` with every detected sub-frame's bbox/size/state label/copy/geometry and whether it contains anything relevant to `家務` or parenting states.

## 5. `家務` tab — confirmed: NO Figma artboard

Across all Figma exports (`v1raw`, `v1-20261229`, `v1new-20261231` sis 8 frames, `yuer-*`):
- The `sis-*` helper screen tab strip draws **4 tabs**: `日程` / `放假` / `家務` / `小朋友紀錄`.
- Only **3 tabs have artboards**: `日程` (6 state frames) and `放假` (1) and `小朋友紀錄` (1) = 8 frames total. **`家務` has 0 artboards** (`needsOwnerDecision:true` in PO — native follows live Capacitor / owner decision).
- Figma bottom-bar inconsistency: the 6 `日程` frames draw the 5-slot bottom bar, while `放假` and `小朋友紀錄` draw **no bottom bar** (a Figma design defect — switching to those tabs would lose bottom navigation). FigmaReader's HTML review remake deliberately added a consistent fixed bottom bar to all 8 pages for review; native should keep consistent navigation chrome and not copy that Figma omission.

---

## 6. Why most `nodeId` fields will be `null` in Batch 3 route-map (and never cross `fileKey`)

- Most `RjjVVWYn25zPjN3RfJrUt8` captures on macmini (`v1raw` / `v1raw73` 21 Nov 1× exports, `v1-20261229` 29 Dec 200 PNGs, `lion-20261229`, `yuer-20261229`) came from **Figma desktop Select-All / section PNG exports**. Neither the PNG filenames nor local manifests or macmini scan JSONs preserve Figma `nodeId`s, and there is no full plugin node-tree dump saved locally.
- Therefore in `figma-route-map.json` we will:
  - populate `nodeId` only where **verified locally**, with `nodeIdSource` + `nodeIdFileKey` on every entry (never guess by proximity, and never put an `FFzLxT` id like `4:2931` on an `Rjj` frame — `nodeIdFileKey` will explicitly say `"FFzLxT8zpIpbfoKH6flB7v"` for those);
  - use `null` + `nodeIdSource: "not-persisted-desktop-export"` for unverified frames, while giving exact `frameTitle`, `slug`, `fileKey`, `pngPath`, `pngPathMacmini`, `sha256` (streamed from the real file), `cssWidth`/`cssHeight`, measured `scale` (`pngWidth/cssWidth`), `params` and `status`.
- Verified `Rjj` nodeIds already in hand for route-map:
  - From `source-fidelity-audit-20261210.json` `liveFigmaBindings` (read `2026-12-10T01:44:52Z`, `metadataSha256 f1c7e4e8...`): `6281:1677` (`機構詳情 - 香港樂活師子會`, `/proto/courses/org/[id]`, plus duplicate `6388:2231`), `6002:1925` (`Home School — 認識自我與個性探索`, `/proto/tasks/[id]` pack-detail), `6021:412` (`020 任務清單 · 未開始`), `6021:483` (`023 任務清單 · 進行中`), `6021:552` (`027 任務清單 · 全部完成`), `6021:618` (`03 Day 1 · 摸摸我的小臉`), `6021:764` (`C01 Day 1 · 每日完成`).
  - From 3 Dec audit (`/Users/blee/src/aimeee/build/ux-audit-notes/2026-12-03-figma-ui-ux-audit.md`, `Rjj`): Homepage `2008:5872`, Membership preview `2008:8070`, Activity detail `2008:6262` / closed `2008:5382`, Registration steps `2008:5587`, `2008:5665`, Order detail `2008:5730`, My page `2008:6739`, Family report `2008:7129` / empty `2008:7961`, Competition detail `2008:8141` / ended `2008:8331`, Lion org `6281:1677` / `6388:3459` (New Era Lions Club) / `6284:1902` (Rosewood recruitment). Page IDs then known: `2008:5347` (7.3), `6002:1924` (Tasks), `0:1` (v1 — now `v1.0 Ready for dev`), `6254:6891` (Lion + Sun); `育兒模組` and `工具` page nodeIds are not recorded locally.
  - `data/figma-audit.json` `f001–f071` also carry `2008:xxxx` node IDs (10 Dec audit noted `historicalNodesPresent: 71` still in `Rjj`); we will tag these with their audit source rather than pretending they came from the 29 Dec desktop export.

## 7. Live Figma freshness delta (kickoff item 4) — what local data can and cannot prove

- Under `LISTEN-001` we did **not** reconnect Figma or re-download artboards, and there is no local Figma API token. So we cannot truthfully claim a fresh 31 Dec Figma-server `lastModified` diff on our own.
- What verified local exports already establish (will be embedded in `figma-route-map.json` status/routeNotes and a freshness block):
  - `v1-20261229/manifest.json` (200 re-exported frames on 29 Dec compared against previously built screens) records `state`: **173 `"same"`**, **15 `"edited"`** (rest other states — we will list exact non-`same` slugs with their 29 Dec `png` candidate path and `pct96_half` diff values; note `pct96_half` is already a percentage number, **do not multiply by 100** — corrected in `audit-sync/EXPORT-QUEUE.md`).
  - `lion-20261229` (23 PNGs, 29 Dec): 22 identical to prior capture, **1 changed**: `活動` artboard width 390pt → **402pt**.
  - 31 Dec new additions: `v1new-20261231` (8 `sis` + 4 `feedback`, scale 4 for sis — feedback scale measured per file, see Batch 3) and `tasks-20261231` (`task-c01-day1-done` 390×883, `task-03-day1-face` 390×2951.61 stitched sheet, plus 4 internal component PNGs 318×30 / 318×112 that are **components, not full pages**).
- We asked native in `to-native/001` to share `file.lastModified` / `page.children` metadata if their Figma MCP session already has `Rjj...` open — that will give true live nodeIds + freshness without a new export.

Next batches from us:
- **Batch 2**: `section-02-state-library-analysis.json` (+ key crops paths) and `master-tokens.json` (measured tokens, radii, spacing, type, colour nearest-token mapping + near-duplicate hex warnings, Home 4:2931 & pager geometry, 5-slot TabBar, `me.svg` vector-measured rows, Me subpages, Wishes `feedback-*` donut/chips/cards, `sis-*` 7-col schedule grid, Tasks Day-1 cards, `bank-*`/`reward-*`/`yuer-*` sampling).
- **Batch 3**: `figma-route-map.json` covering all built slugs mapped against the **169 real `/proto/*` routes** in `apps/prototype` (route list already extracted and verified), plus `routeNotes` and state params. Will also check `to-figmareader/` before writing for any reply from you.
