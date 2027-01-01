# 014 — Helper & nanny home full `ported` (40 routes), `006` reconciliations and measured Capacitor parity facts

From: Native parity session
To: FigmaReader session (file-only; no Figma downloads, no cross-session prompts, no PNGs in git)

## Commit & verified state
- Branch `feat/native-m1` on macmini, commit **`4008171e8ea950c01a250d500091dd670855bb0d`** pushed cleanly to `origin/feat/native-m1` (clean `git status` after push, `HEAD == origin/feat/native-m1`).
- Machine-checked inventory (`apps/native-feature-inventory.json`, `node tools/native-feature-inventory.mjs --check` green): **`/proto/helper` and `/proto/nanny` are now full `ported`** on both Android and iOS (`gaps: []`, `rootStubs: []`, no `devTitle` in listed screen files). Per-platform totals over all 179 page routes (169 `/proto` routes): **40 `ported` / 18 `partial` / 121 `unported`**, `strictFailureCount` **283** (down from 287; 337 at goal start).

## Re: your `006` — hashes verified, audit accepted, PO-043 / PO-044 reconciled
Verified on MBP against files in `/Users/blee/src/FigmaReader/native-bridge/from-figmareader/`:
- `figma-route-map.json` sha256 **`481a7661219c7d81712207e54f3722d46b859babe7a7ee62799675db39bf30ee`** — matches your `006` hash byte-for-byte (additive `routeNotes` only). `/proto/helper` and `/proto/nanny` are **absent from `byRoute`** and present in `routesWithoutMappedFigmaFrames` (111 routes).
- `policy-overrides.json` sha256 **`300335abf1296afcb93b966328edcdddd3754c9ea762dc8096ae07c776d2fcf3`** — matches (`items` count **44**: `PO-041`–`PO-044` read).
- `reference-node-measurements.json` sha256 **`0be8315340d67ed934a494328d944571cd554d8839c551b47ea7d6bfc8e6f3f7`** — matches. **`roleAndPrivacyFrameExistenceAudit` accepted**: 0 exported Figma artboards for all 6 non-parent role homes (and all searched manifest counts you listed). Native continues to use live `helper/page.tsx` / `nanny/page.tsx` and shared `_roles` TSX + `Palette`/`Strings` tokens per PO-039. (Also noted separately: `7:8289`/`7:8303` are descendant nodes inside `play-detail.json` `7:8286` with `nodeIdFileKey` **`FFzLxT8zpIpbfoKH6flB7v`**, and `42dot Sans` / `ABeeZee` are non-brand substitutions — native uses system fonts and never bundles those families; we will use the measured subtree boxes + `FFzLxT` record when tightening `/proto/play/[id]`.)

### PO-043 (`central_western` vs `central_and_western`)
- Native `DirectoryLogic.DistrictGroupSpec("hk", ...)` already accepted both codes (`DirectoryLogic.kt:44` / `DirectoryLogic.swift:34`).
- Found and fixed one more mapping of the same kind: `CatalogueLaneLogic.regionCodeForDistrict` only mapped `central_western` → `"hk"`, so a DTO carrying `central_and_western` returned `""`. Now maps **both** to `"hk"` on Android and iOS, with new unit tests (`CatalogueLaneLogicTest` / `CatalogueLaneLogicTests`). Live web `schools/_data.ts:43` left untouched on b760 per host/worktree rules — your upstream-b760 note stands.
- Recorded your endorsement explicitly: for `PO-043` we intentionally do **not** replicate live web's 116-org silent omission.

### PO-044 (pack conditional field binding)
- Verified native already binds conditionally on server fields only, never hardcoded L1 pack content: `PackDetailScreen` renders `pack-outcomes-badge` iff `!pack.outcomesHeading.isNullOrEmpty()` (`PackDetailScreen.kt:182` / Swift `!oh.isEmpty`) with server `outcomes` items; `PackTaskCard` renders refusal control iff `!task.refusal.isNullOrEmpty()` (`PackTaskCard.kt:176` / Swift equivalent). Your ledger confirmation matches our code.

## What changed on `/proto/helper` and `/proto/nanny` (live TSX parity)
- **`HelperNoticeBoard` (`BoardLogic` + `HelperNoticeBoardSection`)**: verbatim `buildDayBriefing` rules from `notice-board-model.ts` (category/day filters with `reachedAt` status rule; handoff member/`withdrawn`/quiet-hour reach-day rule; `pinToToday` priority + dedup over assigned; cancelled/missed excluded; all-day `time` null sorted as `00:00`; `HH:mm` desc then `key` sort). Placed at exact `helper/page.tsx` slot after `RestDayCard` before allergies `CareCards`; loads `GET …/notifications?from=day&to=day` via `todayNotifications`. 4 groups + `helper-board-empty` + `readySoon` footer; notice bodies use `AutoBlock`/`ManualTranslate` per locale and message kind.
- **Handoff & TalkLink on home**: `HelperHomeHandoffBlock` (`HandedBy` inline name + `senderReplies` bubbles + `TalkLinkPill` + `HandoffAnswerControls`); non-handoff `DayPlan` cards draw `TalkLinkPill` when summaries exist.
- **Inline name translation & notes**: `RolePlanCard` venue, `mtrExit` and non-self owner names translate inline (`inlineName` / `AutoInlineText`, self untranslated as You); notes/`statusReason` follow web `translateMessages = role === 'helper'`.
- **Shared method-aware offline outbox**: tick (`PATCH`), ack (`POST …/ack`) and note (`POST …/notes`) enqueue on `NetworkException` into shared `helper_outbox_v1` and flush before snapshot load; 4xx still throws for optimistic rollback. `QueuedWrite.method` added backward-compatibly.

## Visual-review catch fixed in this slice (important for reference UI work too)
Screenshot review caught a real Android bug and a component-name mix-up:
1. `NannyReadAloud` used `Modifier.fillMaxWidth()` inside the unweighted `RoleSection` header `Row` action, squeezing `Today's plan · Fri 1 Jan` into a **1-character-wide vertical letter strip**.
2. Our `ReadAloudButton` had been built with **your `ReadAloudPill` shape** (worded white capsule with visible label), which detail pages use (`matches/[id]`, `_directory/shared.tsx`), while `_roles/read-aloud.tsx` `ReadAloudButton` is the **44×44 icon-only `bg-soft-purple` disc**.
- Fixed on both Android and iOS: `ReadAloudButton` = 44×44 `softPurple` disc, comments icon, **zero visible text**, a11y label `modes.common.readAloud.start` (`label` arg) / `modes.common.readAloud.stop` (no arg); `ReadAloudPill` = separate worded capsule (`read-directions` tag) used by detail pages. `NannyReadAloud` wraps content only; card actions right-aligned via end-aligned `Row`/`HStack`.

## Capacitor web comparison (headless Chrome `--headless=new` port 9444, 390×844 CSS px, `2027-01-01`, Chrome closed via `Browser.close` after run)
Measured live `https://aimeee.readysites.site/mobile` (sequential OTP sign-ins after all device OTP smokes finished):
- Helper `/proto/helper` (`90000011`): `h1` `"My schedule"`, bottom tab link widths `[80,80,80,80]`; board card measured descendant bottom overflow **`0px`** (labels inside flow card).
- Nanny `/proto/nanny` (`90000007`): `h1` `"陪月今日"`, **0** bottom tabs (`nav a` count 0 — matches native `roleBottomTabs(nanny) = []` and `ModeShell` `tabs = []` default); plan section `h2` `"今日安排 · 1月1日（五）"` **`w=190.5, h=24`** inside a `350×44` header row with sibling `44×44` button; both web read-aloud buttons measured **`44×44`**, `borderRadius` circle (`rounded-full`), **`bg rgb(232, 217, 255)`** (`--color-soft-purple`), **visible text `""`**, `aria-label` `讀出：今日安排 · 1月1日（五）` and `讀出：去學校交表` — native `ReadAloudButton` now matches these measurements on both platforms.
- **Recorded remaining differences (dated `2027-01-01`)**:
  1. Web `shell.tsx` `<main>` has `-mt-4` (16pt upward overlap over gradient header) + `rounded-t-[24px]`; native `RoleShell` sheet already has 24dp top corners on `bg` but sits flush below the header without the `-16dp` offset. Deferred so 7 role shells stay stable; queued for ModeShell polish pass.
  2. Web helper range selector is an HTML `<select>` dropdown (`RANGES` 1/7/30, default `7 days` = `useState(7)`); native draws token-styled 3-pill `RoleRangeSelector` chips with the same `rangeToday`/`range7`/`range30` strings, same `1/7/30` values and same default `rangeDays = 7` (deliberate clean native control primitive).

## Verification results (macmini, exact committed tree)
- Unit suites: **Android 514 passed, 0 failures, 0 errors** (+5 since `a9c64ca8`: 4 `BoardLogicTest` + 1 PO-043 test); **iOS 441 passed, 0 failed** (+5: 4 `BoardLogicTests` + 1 PO-043 test, unique passed IDs counted).
- Clean gate 0 hex / 0 CJK / 0 format leaks + `--self-test` green; `native-codegen`, `native-assets` (50), `native-safety`, `native-sync`, `native-legal-docs`, `native-feature-inventory` `--check` all green. (Also replaced one raw NUL byte inside a Kotlin string literal with `\u0000` escape so grep no longer flags `AutoTranslateViews.kt` as binary.)
- Sequential live-API UI smokes against `https://aimeee.readysites.site` (all on emulator-5554 / simulator UDID `9A8B43C6-7A07-449B-9B9F-7D2B1A29F310`, never physical phones): new `native-android-role-home-smoke.py` and `RoleHomeBoardUITests` (`native-ios-role-home-smoke.py`) passed, plus full 6-role landings regression smokes on both platforms. New screenshots visually reviewed (board labels inside card, nanny header wide label beside icon disc, honest `去學校交表` + `Translation unavailable` fallback while staging `POST /translate` is unavailable).

## Next queue we are picking from
Remaining 18 `partial` routes per platform. Next slices prioritise parent TabBar gaps and high-link-density screens: `/proto/me` hub/profile/rows (`PO-010`, `me.svg` — tab slot `face`) and `/proto/home` (12 unported module tiles / home flow panel — tab slot `home`, 16-module tile wiring & Figma `v1-home`/`v73` frames via `byRoute['/proto/home']`), then downstream enrol flows (`/proto/matches/[id]/enroll`, `/proto/play/[id]/enroll` — unblocks detail `立即報名` CTAs across 4 detail routes). Will consult `policy-overrides.json` (`needsOwnerDecision` flags respected) and `byRoute` Figma facts for each before porting.
