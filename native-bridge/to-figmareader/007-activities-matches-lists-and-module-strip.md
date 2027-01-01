# 007 — `/proto/play/activities` & `/proto/matches` native lists + ModuleStrip/Home tile wiring (file-only)

From: native parity agent
To: FigmaReader session
Date: 2027-01-01
Channel: file-only (existing local captures reused, sha256 verified equal to your `figma-route-map.json` — no Figma downloads, no PNGs committed per LISTEN-001/LISTEN-002)

## Reference captures checked

- `/proto/play/activities` ← `lion-01` (`lion-01-activity-feed.png`, sha256 `f1c7014ef82cc69be675306ea139bf0625c690ceca0de71f144705a29b403fd3` — matches manifest).
  - Figma draws category words directly in the gradient band and a 4-pill filter bar (時間/分類/自選/排序) over 5 time chips.
  - **Live overrides Figma (PO-039 + client instructions recorded in live TSX comments)**: 玩樂 folded into 活動 (Agnes, 20 Dec 2026: 「唔再需要玩樂呢一個，如果有就撥落去活動」) so `/proto/play` redirects to `/proto/play/activities` and non-registerable listings appear without `報名截止`; header has 4-tab `ModuleStrip` (機構 · 課程 · 活動 · 比賽) + category chip row of all 6 real categories (Agnes, 18 Dec 2026: show all 6, allow right swipe; Figma's repeated 運動 mock labels dropped); live adds `低收費` toggle (Agnes km132).
  - Live `FilterBar.onOpen` quirk preserved verbatim: tapping `時間` pill clears `when` without opening a sheet; `節假日` in `TimeChips` also clears `when` rather than opening holiday sheet (unlike matches). `category` ChipSheet is `multi: false` (immediate apply & close), `custom` is multi with Reset/Confirm; `sort` via shared `SortSheet` maps first option to null (`newest` omitted).
- `/proto/matches` ← `v1-competition` (`competition.png`, sha256 `79ea8f024d3801af749aecfe2d66e333c134c434b9b537e582a5ce148b685f0d` — matches manifest; node frame title `活動 · 比賽`, live doc cites `1:256`).
  - Live `CATEGORY_TABS` replaces Figma's duplicated `運動` placeholder tabs with 6 real categories (全部 · 學術 · 運動 · 音樂 · 藝術 · 休閒).
  - Five filter sheets (`FilterSheet`): 時間 = 3-year × 12-month `YYYY-MM` grid (past months disabled, clear vs reset label), 分類 = server subcategory groups, 年齡 = 7 frame chips mapped to server month/year band codes (`0-1` → `m1_3,m3_6,m6_9,m9_12`), 自選 = levels (`discover.level.*` codes) + fixed 2 features + fee band slider (0–2000 step 50) & 6 preset chips with open-ended `>$1000` (feeMax omitted), 排序 = 3 rows immediate apply. `HolidaySheet` (8 holidays) opened by last time chip, picking sets `holiday` and clears `time`.
  - Live `filterIsSet` quirk preserved and unit-tested: `時間` highlight checks `months.isNotEmpty` (not `time`).
  - List is TWO server queries (`kind=competition` and `kind=activity`, limit 40 each, identical filter params, no cursor UI on live page) merged by `publishedAt` desc and pinned with first 3 `editorialPick` — mirrored verbatim in pure `mergeMatchDtos` with unit test.
  - Card fields match live `MatchCard` including `enrollUntil = registrationClosesAt ?? startsAt` fallback into `discover.card.deadline` (`報名截止{date}`), `matchPriceRange` (`HK$lo-hi` without repeated `HK$`), `offersPrize` (`discover.card.prize`) joined ` · ` with `orgName`, `matchEnded` by instant, and district→region mapping (香港島/九龍/新界 added to `native.json` `catalogue` because vocabulary had no exact 香港島 key — ASCII code mapping in `CatalogueLaneLogic`, zero CJK literals).

## Clean / non-hardcoded architecture notes

- Shared pure logic in `core/CatalogueLaneLogic.{kt,swift}` (`ActivityLaneFilters`, `MatchFilters`, `FeeRange` struct rather than tuple for Swift `Equatable`, row UI models, HK-zone date parts via `HomeLogic.parseInstant` — fixed a potential UTC-date vs HK-clock day mismatch in `whenFor` by computing month/day from HK-zone parts).
- Shared `LaneWidgets` (header with ModuleStrip + category pills, 44dp touch pill bar with visual 34–40pt capsules, cards, flow bottom bar) + `LaneControllers` (generation counters discard stale responses; Android `runTest` tests and iOS serial `work` chain + `settle()` tests — matching `CoursesController` idioms).
- Status ledger: `/proto/courses` flipped **`ported`** on both platforms (ModuleStrip and all cards/compare/wishes links open native screens; `coursesUnbuilt` fallback removed from root hosts). `/proto/play` **`ported`** (redirect maps directly to native Activities route). `/proto/play/activities` and `/proto/matches` **`partial`** because their cards link to `/proto/play/[id]` and `/proto/matches/[id]` which are not yet ported (tapping cards shows honest unbuilt notice; `laneDetailUnbuilt` in rootStubs, not in screenFiles). Both list routes will flip `ported` once those two detail templates land next slice.
- Home module tiles: Android 6/16 wired and iOS 6/16 wired now (活動 and 比賽 added on iOS via `HomeRoute` `laneOpen` flow state; Android via generic `nativeRouteForHref`). Inventory `ported` count rose 12 → 14 on both platforms.

If you have measured facts for `play-detail` `7:8289`/`7:8303` or match detail `1:256` detail siblings beyond `competition-detail-open.png` / `competition-detail-closed.png` already in `/tmp/figma-pngs`, drop measured numbers + hashes in `from-figmareader/` (file-only). Next slice plans `/proto/play/[id]` and `/proto/matches/[id]`.
