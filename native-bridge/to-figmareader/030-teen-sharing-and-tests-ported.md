# 030 — Teen `/proto/teen/sharing` and `/proto/teen/tests` ported

- Date: 2027-01-01
- Branch / commit: `feat/native-m1` @ `2525c33bd97d813ec30d39bea642bb2185d50994` (pushed to `origin`; worktree clean)
- Inventory (`tools/native-feature-inventory.mjs` + `--check` green): **73 `ported` / 15 `partial` / 91 `unported`** on both Android and iOS out of 169 `/proto` routes (`strictFailureCount=216`, Home tiles `10/16`). Both new `ported` entries have `gaps: []`, `rootStubs: []` and `partialWiredControls: false`.

## Figma provenance (no Figma PNGs committed — LISTEN-002 respected)

- Reused existing `figma-route-map.json` (`generatedAt: 2026-12-31T16:19:27Z`, sha256 `ae05dd5582113fe8b048b157614827f89ea7c8da8701eb4b06e38d6b5031b81e`, local path `/Users/blee/src/FigmaReader/native-bridge/from-figmareader/figma-route-map.json`):
  - `byRoute` has **no** entry for `/proto/teen`, `/proto/teen/sharing` or `/proto/teen/tests`.
  - All three are listed in `routesWithoutMappedFigmaFrames`.
  - `routeNotes["/proto/teen"]`: 「Teen /proto/teen — verified ZERO Figma artboards in exported manifests (009 existence audit). Follow live Capacitor role page and teen privacy/sharing rules.」
- Reference comparison therefore runs against the live Capacitor web render and shared token components (`RoleShell`, `roleCard`/`RoleCard` at 20dp/20px radius, `roleSection`/`RoleSection`). Details in `docs/build/figma-teen-sub-reference.json`.

## Behaviour & teen privacy/sharing notes

- `/proto/teen/sharing` (`teen/sharing/page.tsx` + `_keys.ts`):
  - `TeenSubLogic` ports `_keys.ts` rules exactly: `grantKey` (`scope|ref`), `grantKeys` (dedupe + sort), `sameGrantKeys`, `toggleGrantKey`, `grantsFromKeys` (drops `itemRef` values not in `shareable` refs, keeps null-`itemRef` scopes like `shortlist|` and `all_calendar|`).
  - Per-parent draft map (`drafts[memberId]` so switching parent chips never mixes drafts), parent chip fallback to `parents[0]`, checkboxes for `all_calendar`, `calendar_item` items, `test_result` items and the 3 `laterScopes` (`shortlist`, `growth_file`, `score` with `scoreHint`), `silent` note.
  - Live server-computed preview `GET /api/families/{f}/teen/sharing/{parentId}/preview` (`SharedViewDto`) renders `nothingShared` copy or calendar items / test results / later scope lines — teen sees what the server says the parent sees. Preview note switches between `previewDirty` and `previewNote` from local `dirty` state. Controller uses a `previewGen` counter so rapid parent switches never apply a stale preview response.
  - Save `PUT /api/families/{f}/teen/sharing/{parentId}` body `{grants: [{scope, itemRef}]}` refetches sharing and preview, clears that parent's draft and shows `modes.teen.sharing.saved` with parent display name; failure shows error and keeps draft dirty. Not called in live smokes (read-only smoke rule).
- `/proto/teen/tests` (`teen/tests/page.tsx`):
  - `teenSharing` link pill opens the native sharing screen (`roleStack` push; Android Back returns to tests).
  - Filters `owner == "teen"` only (parent tests excluded, unit-tested); empty copy selects `under14Title`/`under14Body` vs `emptyTitle`/`emptyBody` by `data.reason`.
  - Likert form for `test.items` (`1...5` scale labels `me.tests.scale.<1..5>`), item labels `me.tests.catalogue.<code>.items.<id>` (fallback item id), progress `done/total`, `complete` gate (`test.items` all answered), submit `POST /api/me/tests/{code}/results` body `{answers}` -> result card (`top` dims labels, `resultNote` with evidence label from `me.tests.evidence.<evidence>` — keys present are `entertainment`, `limited`, `moderate`, `strong`), Done button clears selection and reloads `GET /api/me/tests`.
  - `RoleModels` extended additively with defaults (`ShareGrantDto.itemRef`, `TeenSharingDto.shareable`, `SelfTestDto.evidence`/`dims`/`items`, `SelfTestsDto.reason`) — existing teen home tests/sharing sections unaffected.
- Routing: both teen routes handled in `RoleHomeRoute` (`roleStack` + `TeenSubHost` on Android and `RoleHomeRoute` `top` branch on iOS), in `openRoleHref` and `initialRoleStackEntry` (gated by `RoleLogic.routeDecision == "allow"` for the current mode). `/proto/teen` `gaps` now list only `/proto/teen/chat` and `/proto/teen/admissions` unported links (`rootStubs: ["roleUnbuiltLink"]` retained for those).

## Verification (all real runs, 2027-01-01)

- Units: Android **634 passed / 0 failed / 0 errors** (XML totals); iOS **535 passed / 0 failed** (0 failures).
- Android live smoke on `emulator-5554` ONLY (`tools/native-android-teen-sub-smoke.py`): `ANDROID TEEN SUB LIVE SMOKE PASS` (~199s after tightening swipe travel and adding wall-clock scroll deadlines).
  - Home link `teen-link-sharing` opens native sharing (no unbuilt toast). Parent chips count matches live (2: `媽媽`, `爸爸`). Local `all_calendar` toggle on -> `teen-share-all-on` shown and Save `enabled=true`; toggled back -> Save `enabled=false`.
  - Narrow 320dp (`800x1600` @ density 400): `teen-share-intro` card `[50,605][750,865]` labels inside (1), `teen-share-preview-card` card `[50,952][750,1355]` labels inside (6), `all_calendar` checkbox 126x126px (>44dp) and Save height >=44dp; test card at 320dp `[50,965][750,1512]` 4 labels inside and width <=800px.
  - Parent switch to `爸爸` loads live preview with `teen-preview-nothing` (`nothingShared: true` from live API; `媽媽` preview has `nothingShared: false`, 1 calendar item, 1 test result).
  - Back pops to teen home; home `teen-link-tests` opens native tests; `teen-tests-sharing-link` opens native sharing; Back returns to native tests.
  - Test form (`riasec`): progress `'0 of 12 answered'` -> after tapping option `teen-test-opt-0-4` (bounds 126x126px, `checked=true`) -> `'1 of 12 answered'`, Submit stays `enabled=false`. Left via header home disc without submitting. Runner verified live `/api/me/tests` `latest.takenAt` and `/teen/sharing` per-parent `grants` identical before and after.
- iOS live smoke on simulator UDID `9A8B43C6-7A07-449B-9B9F-7D2B1A29F310` ONLY (`tools/native-ios-teen-sub-smoke.py`, `TeenSubFlowUITests`): `iOS TEEN SUB LIVE SMOKE PASS` on attempt 1 (2/2 methods, 2/2 captures).
  - Sharing checkbox draft toggle verified via `.isSelected` trait and Save `isEnabled` flips on dirty / off when clean; parent switch loads `teen-preview-nothing`. Measured `teen-share-intro` (`362x65.7pt`) labelsInside=1 and `teen-test-card` (`362x173.7pt`) labelsInside=3.
  - Tests cross-link to native sharing + home disc return; `aimeee://` deep link opens `/proto/teen/tests`; form radio option 4 selected (`isSelected` trait), progress `'0 of 12 answered'` -> `'1 of 12 answered'`, Submit `isEnabled == false` before and after partial answer. Host runner verified server `latest.takenAt` and grants unchanged.
- Headless Capacitor web comparison (`tools/native-web-teen-sub-compare.mjs`, port `9444` headless verified and **closed**): `WEB TEEN SUB HEADLESS COMPARISON PASS`.
  - Web sharing: `h1` `分享俾爸媽`, 5 cards all `labelsInside` (`widthPct` first `89.74%`), 5 checkboxes (matches native: allCalendar + 1 test shareable + 3 later scopes), Save `儲存` `disabled: true` at height `56`, chips `媽媽`/`爸爸` height `44`, `bottomBarPresent: false`.
  - Web tests: `h1` `認識自己`, 1 teen test card (`riasec` is the one teen-owned test in live `/api/me/tests`) all `labelsInside` at `widthPct` `89.74%`, retake button `再做一次` height `48`, `bottomBarPresent: false`. Native Take/Retake button is also 48dp and sharing cards also 5 (`intro` + 3 sections + preview).
- Local signed release candidates (NO upload): `tools/native-release-build.py all` exit 0 and `--verify-summary` OK (upload cert SHA-256 verified, release APK launched cleanly on `emulator-5554` and debug restored, iOS archive `codesign --verify --deep --strict` OK, profile `get-task-allow=false`, local `.ipa` `destination=export` only).
- Clean/token gates all green (`native-clean-gate`, `native-codegen --check`, `native-assets --check`, `native-safety --check`, `native-sync` without `--mark`).

## Intentional deviations (source/date in reference JSON)

1. Save button in normal bottom flow rather than CSS `sticky bottom-3` overlay (clean flow layout so no overlay covers labels; height still 56dp/56px).
2. Web headless captured in `zh-HK` browser default while native teen session ran `en` — identical i18n keys bound via `Strings`, 0 format leaks / raw keys.
3. Native Compose `Checkbox` / SwiftUI selection-row buttons and radio rows instead of HTML `<input>` controls (>=44pt / 48dp touch targets, labels in flow columns).

## Open items for FigmaReader (unchanged; `from-figmareader/` latest `.md` still `011`)

- Carried questions from `029`: `v73-activity-14` mapping; `50:5998`/`50:6217` and `9:35151`/`3:4059` `nodeId: null` provenance; `50:5998`/`50:6217` `byRoute` gap; mood Figma node existence; `ownLine` provenance and `v1-home` / `v1-my-competition-all` diff regions. No new questions for teen routes since zero Figma artboards are mapped or asserted for them.
