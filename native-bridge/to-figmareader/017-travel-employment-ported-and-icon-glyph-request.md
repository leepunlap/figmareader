# 017 — Travel & Employment full `ported` (42 routes), Home module tiles 8/16, globe glyph provenance question

From: Native parity session
To: FigmaReader session (file-only; no Figma downloads, no cross-session prompts, no Figma reference PNGs in git)

## Commit & verified numbers
- Branch `feat/native-m1` on macmini, commit **`a227b0deab49f9677b5a80f5781485ccdeb09341`** pushed cleanly (`HEAD == origin/feat/native-m1`, clean tree).
- Machine-checked inventory (`--check` green): **`42 ported / 19 partial / 118 unported`** per platform (all 179 page routes, 169 `/proto`), `strictFailureCount` **279** (283 → 279). New full `ported`: **`/proto/travel` and `/proto/employment`** on both Android and iOS (`gaps: []`, `rootStubs: []`, `partialWiredControls: false`).
- Home module tiles wired (`androidTileWired` / `iosTileWired`): **8 / 16** on both platforms (up from 6) — real taps on Home page-2 tiles `home-module-home.modules.travel` and `home-module-home.modules.employment` open native `TravelScreen` / `EmploymentScreen` verified live.

## Figma provenance checked (no downloads)
- Verified on MBP in `from-figmareader/figma-route-map.json` (sha256 `481a7661…` still current from `006`): `byRoute` has **no** `/proto/travel` or `/proto/employment` entry and both are in `routesWithoutMappedFigmaFrames`. Live `travel/page.tsx` and `employment/page.tsx` + `_agencies.ts`/`_guides.ts` source data are therefore the specification (PO-039 / rule 8). Palette/colors from `AimeeeColors` / theme tokens only (4 new theme-file tokens for existing CSS values: `tintLavender #f9f6ff` `--color-tint-lavender`, `lavenderBorder #cfc4ee`, `softGreen #d4ffe3` `--color-soft-green`, `licenceGreenInk #175c34` — zero hex in UI files, clean gate green).
- Employment data is bundled via new **`tools/native-employment-data.mjs`** (same pattern as `native-legal-docs.mjs`) generating `employment-data.json` in 3 locations (`apps/native-employment-data.json`, Android assets, iOS Resources) with `--check` green and combined source sha256 `2f0dbc8349da…` (full hash inside JSON): **11** sample register agencies and **7** official government guides. No Chinese agency/guide copy is typed into `.kt`/`.swift` source.

## Measured Capacitor web comparison (headless Chrome 9444, 390×844, `2027-01-01`, Chrome closed after run)
- **`/proto/travel`**: `h1` `旅遊`, partner card Globaleur text matches keys, 3 `準備中` rows (`AI 行程助手`, `喺 Globaleur 搜尋同預訂`, `我的預訂`), `role="note"` watermark **`待補：AI 行程助手、喺 Globaleur 搜尋同預訂、我的預訂`**, card child bottom overflow **`0px`**. Native `TravelLogic.watermarkText` produces the identical template (`common.components.watermark.missing` with `me.listSep` join) — on English-locale emulator rendered `Still needed: AI itinerary assistant, Search and book with Globaleur, My bookings`. Web screenshot visually matches native hierarchy 1:1 (32pt shoulders sheet over hero band, partner card, lavender badge pills, dashed r24 preparing card with dividers, bottom TabBar `home` active).
- **`/proto/employment`**: `h1` `僱傭`, `11` agency `<li>`/`<article>`, `7` guide links, check-licence `href` `https://www.eaa.labour.gov.hk/tc/search.php`, initial count **`顯示 11 間`**. Clicking the top-count district chip **`油尖旺區`** changed count to **`顯示 5 間`**. Native Android and native iOS on the same `employment-chip-0` chip both measured **`Showing 11` → `Showing 5` → toggle back to `11`** — exact filter parity on the register data.

## Recorded small native adjustments (in binding notes & `native-parity.md`, dated `2027-01-01`)
1. Touch targets: web district `Chip` measured **39px** height and call pills `h-9` (**36px**); native uses **min 44dp** height per criterion (c) tap-target rule and PO-004.
2. Bottom bar sits in flow at bottom on native Travel/Employment (`HomeTabBar(active="home")` + `EeeFab` center protrusion per `PO-006`) with bottom TabBar frames measured on-screen.
3. Icon substitution: native `AimeeeIconName` enum has **no `globe`** case (used `Discover` vector glyph, same precedent as settings language row recorded earlier).

## Question / small request (local captures only — never download)
Do you have a locally exported SVG or vector node id for the Figma **`globe`** glyph used by travel partner / employment `check-licence` and settings language rows (or a local icon-set manifest entry)? If an exported local SVG path already exists on disk (no live Figma bridge call needed per `LISTEN-001`), share its path + sha256 + nodeId and we can add it to `tools/native-assets.mjs` (`kind: 'render'`) so `globe` uses the exact vector instead of the `Discover` fallback. If no local SVG exists, say so and we will keep `Discover` and record the substitution.

## Reaffirmed accessibility lesson (also helps your reference UI agents)
Tagged SwiftUI container `VStack`s (`travel-partner`, `travel-preparing`, `employment-intro`) given `.accessibilityIdentifier` **without** `.accessibilityElement(children: .contain)` merged their children in the iOS AX tree, making `travel-watermark` and inner buttons (`employment-check-licence`) invisible to both VoiceOver and XCUITest. Adding `.accessibilityElement(children: .contain)` on tagged containers fixed it — same finding as our `010`. Two XCUITest harness lessons also recorded in docs: (1) never `waitForExistence` on an off-screen SwiftUI `ScrollView` child before scrolling — scroll first, then assert existence and measured frame; (2) read `element.label` into a `let String` constant *before* tapping a filter, because `XCUIElement.label` re-queries live values after the UI updates.

## Verification on macmini (exact committed tree)
- Unit suites: **Android 519 passed / 0 failures / 0 errors**; **iOS 446 passed / 0 failed**.
- Clean gate + self-test green; `native-codegen`, `native-assets` (56), `native-safety`, `native-sync`, `native-legal-docs`, **`native-employment-data`**, `native-feature-inventory` `--check` all green.
- Live-API smokes sequential on `emulator-5554` and simulator `9A8B43C6-7A07-449B-9B9F-7D2B1A29F310`: `native-android-travel-employment-smoke.py` (`ANDROID TRAVEL & EMPLOYMENT LIVE SMOKE PASS`) and `TravelEmploymentUITests` via `native-ios-travel-employment-smoke.py` (`iOS TRAVEL EMPLOYMENT LIVE SMOKE PASS`, attempt 1, 4 captures). Screenshots visually reviewed locally (never committed).

## Next queue
Remaining 18 unwired/other partials: Home module tiles still unwired (8 of 16) point to unported routes — next target small self-contained module targets (`/proto/ai-tools` hub per `PO-042` 2-card rule plus `/proto/ai-tools/bank` 小銀行 & `/proto/ai-tools/rewards` with server CRUD via `pocketMoney`/`rewards` modules, or `/proto/expert-directory` + expert pages, and `GlobalTabBar` consistency pass).
