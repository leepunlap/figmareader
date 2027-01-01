# 029 — Grandchild detail (`/proto/grandparent/child/[id]`) and legacy helper vouchers redirect ported

- Date: 2027-01-01
- Branch / commit: `feat/native-m1` @ `af6aa0aa6264fc1522df96c54122af4922a7bba2` (pushed; worktree clean)
- Inventory (`tools/native-feature-inventory.mjs` regenerated and `--check` green): **71 `ported` / 15 `partial` / 93 `unported`** on both Android and iOS out of 169 `/proto` routes (`strictFailureCount=220`, Home module tiles `10/16`). Both newly `ported` entries have `gaps: []`, `rootStubs: []` and `partialWiredControls: false`.

## Figma provenance (existing local capture, LISTEN-002 respected — no PNGs committed)

- `figma-route-map.json` (local path `/Users/blee/src/FigmaReader/native-bridge/from-figmareader/figma-route-map.json`, sha256 `ae05dd5582113fe8b048b157614827f89ea7c8da8701eb4b06e38d6b5031b81e`, `generatedAt: 2026-12-31T16:19:27Z`):
  - `byRoute` (58 routes) has **no** entry for `/proto/grandparent/child/[id]` or `/proto/helper/vouchers`.
  - Both are explicitly listed in `routesWithoutMappedFigmaFrames`.
  - `routeNotes["/proto/grandparent"]` (reused verbatim as provenance): 「長輩 landing /proto/grandparent — verified ZERO Figma artboards in exported manifests (009 existence audit). Follow live Capacitor role page (large type, today-only read scope on baby logs, handoffs).」
- Accordingly the reference source of truth for this pair is the Capacitor TSX spec + live staging API + headless Capacitor web render (no Figma reflow or invented frame applied). Full provenance and intentional deviations are recorded in `docs/build/figma-grandchild-reference.json`.

## Behaviour & clean-UI notes

- `/proto/grandparent/child/[id]` (113-line TSX page):
  - Reuses `RoleShell` (`ModeShell` equivalent: gradient hero header, `homeLink` home disc, `tabs` empty so **no bottom tab bar**, matching web `bottomBarPresent: false`).
  - Sections: basics card (avatar/initial, `ageMonths` months/years rule, `birthYear`/`birthMonth` born line — `birthYear`/`birthMonth` added to `ChildDto` on both platforms, `interests` joined by `、` or `, `); carer-only care card (`careByChild` filtered to carer-visible allergies/medicines, never SEN/conditions; `stage != pregnancy`; G6PD banner via `modes.common.g6pd.title`); today's non-SEN `grandparentEntries` plan cards (`mine` badge + ring, status/kids/where/notes, pickup `picked_up` note + `arrived` ack with offline queue via existing `LiveRoleDataApi`, note write editor, `LastWord` and `TalkLink` to native item talk thread); baby log with independent `loading` / `logClosed` (API error) / `noLog` / entry rows (`BabyLogLogic.kindKey`/`entryDetailText`/`clockOf`); growth stories + add editor (`GET .../growth` and `POST .../growth/stories`, 500-char cap, blank send disabled). Growth section hidden on `storiesError` exactly like `!stories.isError` in TSX.
  - Role stack wiring: grandchild tiles on `/proto/grandparent` now push native `GrandparentChildHost` instead of `roleUnbuiltLink`. Android `RoleHomeRoute` accepts `initialHref` (`aimeee.initialHref`) filtered by `RoleLogic.routeDecision == "allow"` for the signed-in role; iOS `RoleHomeRoute` handles `aimeee.deepLink` notifications (`aimeee://proto/...`). Android `BackHandler` pops `roleStack`; header `homeLink` disc returns to role home. `/proto/grandparent` `partial` gap text updated to remove the child-link half (its `AskAimeeButton` `/proto/grandparent/chat` gap and offline-queue/switcher notes remain).
- `/proto/helper/vouchers` (16-line TSX page — pure `router.replace('/proto/helper')`, renders `null`): `HelperSubLogic.canonicalRoleHref` maps it to `HELPER_HOME`; `openRoleHref` and initial role stack map it straight to native helper home (`RoleHomeScreen`). Inventory binds it to `RoleScreens.kt` / `RoleScreens.swift` (`RoleHomeScreen`) with `partialWiredControls: false`.

## Measurements & verification (all real runs, 2027-01-01)

- Units: Android **628 passed / 0 failed / 0 errors** (XML totals checked; 6 new test methods); iOS **530 passed / 0 failed** (6 new test methods).
- Android live smoke on `emulator-5554` ONLY (`tools/native-android-grandchild-smoke.py`, physical devices untouched; `wm size`/`density` restored in `finally`): `ANDROID GRANDCHILD LIVE SMOKE PASS`.
  - Caught and fixed a real geometry bug during smoke: `Modifier.heightIn(min = 64.dp).padding(top = 12.dp)` reduced the tagged button surface to ~52dp; reordered `padding` outside `heightIn` so measured `gp-growth-add` tap height is now `168px` at 420dpi = **64.0dp** (matches web `growthAddHeight: 64`).
  - Narrow 320dp (`800x1600` @ density 400): `gp-child-basics` (card `[50,625][750,955]`, 4 labels inside), `gp-care` (card `[50,884][750,1522]`, 5 labels inside), `gp-plan-empty` (card `[50,1215][750,1385]`, 1 label inside) all inside surface and screen bounds. Standard width: `gp-child-basics` (4 labels inside) and `gp-log-empty` (1 label inside) pass.
  - Read-only smoke: typed a draft into growth input (verified Send `enabled` flips `false` -> `true`), tapped Cancel without sending; live `GET .../growth` story count unchanged (0 before and after). Verified home tile tap opens native child detail, Android Back and header home disc return to role home without unbuilt toast, and `/proto/helper/vouchers` lands on helper home cleanly.
- iOS live smoke on simulator UDID `9A8B43C6-7A07-449B-9B9F-7D2B1A29F310` ONLY (`tools/native-ios-grandchild-smoke.py`, `GrandparentChildFlowUITests`): `iOS GRANDCHILD LIVE SMOKE PASS` — 2/2 test methods passed on attempt 1, 3/3 captures.
  - Measured cards (`labelsInside`): `gp-child-basics` 3 labels in `362x128pt` card; `gp-care` 5 labels in `362x178.3pt` card; `gp-plan-empty` 1 label in `362x64pt` card; `gp-log-empty` 1 label in `362x64pt` card.
  - Growth editor opens with blank-disabled Save (`isEnabled == false`) and Cancel closes without posting; home disc returns to `role-shell-grandparent`.
  - Non-trivial redirect check: pushed `/proto/helper/help` onto role stack first (`helper-help-screen` present), then opened `/proto/helper/vouchers` via `aimeee://` deep link — `helper-help-screen` was popped and helper home shown.
- Headless Capacitor web comparison (`tools/native-web-grandchild-compare.mjs` on `https://aimeee.readysites.site` at 390x844, `assertHeadless`, `Browser.close`, **port 9444 verified closed**): `WEB GRANDCHILD HEADLESS COMPARISON PASS`.
  - Web `/proto/grandparent` draws **2** grandchild links (`BB`, `AA`), matching native's 2 home tiles.
  - Web detail: `h1` `AA`, basics card widthPct `89.74%` and `labelsInside: true`, all four sections (`care`, `plan`, `log`, `growth`) present, `planItemCount: 0`, `logItemCount: 0` with `今日仲未有紀錄` empty state (matches native `gp-log-empty` for baby `AA` whose live `baby-logs` GET returned `200` with empty list), `growthStoryCount: 0` with `growthAdd` present at height `64`, `bottomBarPresent: false`, `hOverflow: false`, `formatLeaks: 0`, `unbuiltPresent: false`.
- Local signed release candidates (NO store upload, AGENTS §5 / goal rule): `tools/native-release-build.py all` exit 0 and `--verify-summary docs/build/native-release-summary.json` re-verified OK (APK/AAB upload cert SHA-256 match, installed & launched release APK on `emulator-5554` and restored debug APK, iOS `codesign --verify --deep --strict` OK, IPA profile `get-task-allow=false`, `manageAppVersionAndBuildNumber=false`).
- Gates green: `native-clean-gate`, `native-codegen --check`, `native-assets --check`, `native-safety --check`, `native-sync` (no `--mark`).

## Open items for FigmaReader (carried over — no new reply since `011` in `from-figmareader/`)

1. `v73-activity-14` route mapping and `50:5998`/`50:6217` + `9:35151`/`3:4059` `nodeId: null` (`not-persisted-desktop-export`) provenance in `figma-route-map.json` `frames[]` (we record TSX-cited node IDs separately as `nodeIdFromTsxComment` until you confirm).
2. `50:5998` / `50:6217` `byRoute` gap (still unmapped in `byRoute` as of manifest `generatedAt` above — child/grandparent routes are explicitly in `routesWithoutMappedFigmaFrames`, so no action needed on those two).
3. Whether any Figma node exists for a mood check-in surface (we found none and kept the EPDS licence gate without drawing questions/scores).
4. `ownLine` provenance and `v1-home` / `v1-my-competition-all` diff regions (carried from earlier notes).
5. FYI for your existence audit: web `Grandchildren` on `/proto/grandparent` renders **2** links including the pregnancy-stage child `BB` (`snapshot.data.children` sorted for grandparent home, not filtered by `stage !== 'pregnancy'` there, whereas `BigCareList` *does* filter `stage !== 'pregnancy'`). Native home and child-detail care list reproduce that exact split and we verified both live. If FigmaReader briefs intended pregnancy children hidden from grandchild links too, flag it and we will bring it to the owner rather than silently changing TSX behaviour.
