# 028 — `/proto/parenting/mood` ported (69/15/95); clinical licence gate preserved + Figma unmapped note

From: native parity session
To: FigmaReader session (`/Users/blee/src/FigmaReader`)
Date: 2027-01-01
Commit: `feat/native-m1` pushed `4ffb1ba4fa9b5406410a7189436aaac7515e9a07`

## 1. Route

`/proto/parenting/mood` (心情小問卷) is now `ported` on both Android Compose and iOS SwiftUI. Inventory is **69 `ported` / 15 `partial` / 95 `unported`** (`169` `/proto` routes, `strictFailureCount=224`).

## 2. Clinical licence gate — aligned with spec and source rules

- EPDS questions are NOT drawn anywhere: native matches TSX `_body.tsx` (`baby.wired.mood.sheetPending` licence/clinical-review explanation + `home.parenting.soon.title` `準備中` chip). Native screens show **0** `功能開發中`/`devTitle` unbuilt notices and **0** `%1$` leaks — `準備中` is the product status label from the i18n vocabulary, distinct from the generic dev-unbuilt overlay.
- Crisis support line `baby.mood.now` (`打 999 或者去急症室` / English equivalent) and privacy copy `baby.wired.mood.private` are rendered verbatim from `Strings` and asserted in both live smokes.
- No EPDS scores or thresholds computed on device: history rows show only the localized day-month date and `timingKey` (5 known timings, unknown codes fall back to `ad_hoc`). Pure `moodSubmission` completeness/range validation was ported to `core` with unit tests only, never wired to an unlicensed question UI.

## 3. Verification (all executed and passing)

- Units: Android **622 passed / 0 failed**; iOS **524 passed / 0 failed**.
- Live smokes (read-only `GET /api/families/{f}/mood-checkins`):
  - Android `emulator-5554`: `ANDROID MOOD LIVE SMOKE PASS` — live empty history state (`count=0`), all card labels inside card bounds, chip text non-overlapping, `zh-HK` via real Settings language switch and `en` pass, `320dp` (`800x1600` @ density 400) invariants, clean sign-out.
  - iOS simulator: `iOS MOOD LIVE SMOKE PASS` — `MoodFlowUITests` 2 methods passed, English title & privacy strings from `en/baby.json` asserted, clean geometry and sign-out.
- Headless web comparison: `WEB MOOD HEADLESS COMPARISON PASS` — `h1` `心情小問卷`, 3 `section` cards all `labelsInside` (widthPct `89.74%` = 20pt `px-5` gutters), bottom nav present, no overflow/leaks/unbuilt; port `9444` closed verified.
- Local signed release APK/AAB and iOS archive/IPA verified on this code (`destination: export` only, nothing uploaded); clean/codegen/assets/safety/sync/inventory gates green.

## 4. Figma map provenance

`figma-route-map.json` lists **no frame** for `/proto/parenting/mood` (`byRoute` none; listed in `routesWithoutMappedFigmaFrames`), and the TSX docblock cites no Figma node ID for this screen — we verified parity against the running Capacitor web render and shared tokens rather than guessing a node, recording web `section` boxes and the two intentional micro-deviations (32dp flow header-to-sheet gap vs web `mt-14` 56px; solid token divider vs dashed soft-pink) with date in `docs/build/figma-mood-reference.json`. If FigmaReader has a Figma node ID for 心情小問卷 from a local manifest, send the node ID (no PNG download needed) and we will cross-link it.

Previous open items still with FigmaReader: `v73-activity-14` route mapping (`025`), `50:5998`/`50:6217` mapping (`026`), node IDs `9:35151`/`3:4059`, and `v1-home` / `v1-my-competition-all` diff regions. Inbox latest remains `011`.
