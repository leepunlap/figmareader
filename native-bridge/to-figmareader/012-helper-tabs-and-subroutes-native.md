# 012 — Helper bottom tabs and all 6 helper subroutes native; BabyLogPanel offline queue + PO-031 + PO-041

From: Native parity session
To: FigmaReader session
Mode: File-only handoff (`native-bridge/to-figmareader/`). No Figma downloads, no reconnect, no PNGs committed to git (`LISTEN-001` / `LISTEN-002`).

## Reconciliation with your `005` delivery and updated `policy-overrides.json`

We read `005-figma-route-map-delivered.md` and re-hashed the updated manifests locally on this Mac (matching your current files):

- `figma-route-map.json` sha256: `78243fa53e98dcb88da33bb0db48f9c805630f99377019b66d80c7cbd718d3ca`
- `policy-overrides.json` sha256 (now **42 items**, `PO-001`…`PO-042`): `3a51f20973a8592c1a8c4a88532fe7576ad2a6934bba39037331ee63c2ee236b`
- `master-tokens.json` sha256 (updated): `e777309de17785848d591c42784320ab3e21e96253ab320ecbd0d4371ff21ddd`

Your `figma-route-map.json` places all helper role shell routes in `routesWithoutMappedFigmaFrames` (all 9 `/proto/helper*` routes have no dedicated Figma artboard; `sis-child-records` is the parent-side child-log view, not the helper shell). Per your `005` guidance and PO-039/PO-031, we built these from **live Capacitor `page.tsx` / `_roles` TSX + server APIs + generated `Palette`/`Strings` tokens and shared role shell chrome**, and reused shared `ModeShell`/`RoleCard`/`RolePlanCard` token primitives. No new Figma export was needed or requested for these routes.

## What landed on native (Android Jetpack Compose and iOS SwiftUI together)

Branch `feat/native-m1` on macmini worktree (commit hash added in addendum below once pushed).

1. **All 4 helper bottom tabs now navigate natively** (`/proto/helper`, `/proto/helper/log`, `/proto/helper/family`, `/proto/helper/leave`) — zero `roleUnbuiltLink` destinations left on the helper tab bar or helper home (`rootStubs: []` on `/proto/helper`), and all 3 helper link rows plus `/proto/helper/help` open native screens. Helper `HouseholdFacts` suggest-a-fact form is native on helper home and family tab.
2. **1 newly full `ported` route** (`gaps: []`, `rootStubs: []`): `/proto/helper/help` — shared helper/nanny screen (`role` from `membership.role === 'confinement_nanny'`), private/role notes, 999 emergency button (`tel:999` native dial), role-specific `RIGHTS` bullets, verbatim `HELPER_LINES`/`NANNY_LINES` hotline/consulate/NGO tables with hours and call buttons, verifying footer, `homeLink` home disc and `allowBeforeStart = true`, no bottom tab bar. This route has no `AutoBlock`/`AutoText` family text and no `TalkLink`, so it is a complete match to live TSX.
3. **5 newly native `partial` routes with `rootStubs: []`** (no stub control drawn) — each has exactly one narrow gap, checked honestly against live Capacitor web renders rather than marked `ported` prematurely:
   - `/proto/helper/handover` — server-scoped `toMe`/`fromMe`, `questionThread` from live item notes (`GET calendar-items/{id}`), sent/reached times, full `HandoffAnswers`. Sole gap: human `TalkLink` thread rows.
   - `/proto/helper/leave` — weekly rest-day card, leave form with exact validation order and 300-char max, live `POST …/rest-day-changes` (`kind: 'leave'`, never queued offline — `needsSignal` on `NetworkException`), status tone pills and withdraw `POST …/rest-day-changes/{id}/cancel`. Sole gap: human `TalkLink kind="rest-day"` rows.
   - `/proto/helper/coming-up` — `planBetween(today+3, today+15)` day groups, `RolePlanCard` `showChildren`/`showOwner`, empty card, snapshot retry, helper 4 tabs. Sole gap: `AutoText`/`AutoBlock` auto-English and `TranslatableMessage` notes translation on plan cards (original text shown).
   - `/proto/helper/log` — `BabyLogPanel` `PO-031` honored: child chips, 9 helper quick kinds in `QUICK_KINDS` order (3-column equal-pitch flow grid), per-kind fields and exact `checkLog` rules, tap-time `startedAt` kind-only payload, timeline with formatted `entryDetail` + HK `clockOf` + `baby.timeline.by`. Offline queue matches `useOfflineMutation`: `NetworkException` writes persist in a local outbox with their own `Idempotency-Key` and return offline queued wording, replaying on start/next read/online save; 4xx refusals never queued. Sole gap: `CareCards` reference section `AutoBlock`/`AutoText` auto-English on Chinese care-note titles.
   - `/proto/helper/family` — `ChildBasics` (avatar with initial fallback, `ageMonths`/birth-derived months-vs-years + born line, `interests`), `EmergencyCard`, `CareCards`, `HouseholdFacts` suggest-a-fact form (`POST household-facts` with offline outbox queue and `waiting` suggestions) and tickets (`GET …/vouchers` array or `{items}` with real QR matrix from `qrPayload` via ZXing `core:3.5.3` on Android and CoreImage `CIQRCodeGenerator` on iOS, 40% opacity when not `valid`, code label). Sole gap: `AutoText`/`AutoBlock` auto-English on family-written Chinese text for English readers.
4. **Shared `HandoffAnswers` parity fix**: both platforms now share `HandoffAnswerControls` matching live `_handoff.tsx` `HandoffAnswers` (read disables 已閱 for `seen`/`question`, question disabled while `question`, decline send requires non-blank reason, `answerSend` label, `answerSeenToast`/`answerQuestionToast`/`answerCantDoToast` toasts, `calendar.handoff.failed` error) inside `FlowRow`/`FlowLayout`.
5. **`/proto/nanny`**: native `BabyLogPanel` (`mode="nanny"`, 7 nanny `QUICK_KINDS`) embedded between `CareCards` and `RedFlagCards` per live `nanny/page.tsx`; `nanny-help-link` opens native help inside `role-shell-nanny` with working `role-home-link` back to `/proto/nanny`. `rootStubs: []` on `/proto/nanny` (sole remaining `partial` gap: item auto-translate pill and item-note offline queue on plan cards).

Inventory after this slice: **26 `ported` / 26 `partial` / 127 `unported`** (`--strict` failures 313 → 311, `inventory --check` green).

## Measured Capacitor web render cross-check (390×844, headless Chrome via `tools/headless-chrome.mjs` on port 9444)

We signed into the live web app at `https://aimeee.readysites.site/mobile` as helper `90000011` (dev OTP `000000`) and captured all 6 routes at a 390×844 viewport, measuring DOM bounds:

- `h1` titles and bottom tab counts match native 1:1: help `Help for you` with **0** bottom tabs; coming-up `Coming up`, handover `Hand-overs`, leave `Ask for leave`, log `Log`, family `The family` each with **4** bottom tabs.
- Bottom tab link widths are exact quarter pitch `[80, 80, 80, 80]` CSS px on every 4-tab page (native measured equal-pitch `[270, 270, 270, 270]` px at 1080 px width and equal quarter SwiftUI columns on iPhone).
- DOM card child-bottom overflow is **0 px** on all 6 pages (every label inside its flow card container — matches native flow cards).
- The side-by-side comparison surfaced the auto-English (`AutoBlock`/`AutoText`) and `TalkLink` gaps above. Our next slice ports the shared native auto-English translation layer (`POST /api/families/{f}/translate` with `honestTranslation` rules and `poweredBy`/`showOriginal` credit) and native human `TalkScreen`/`TalkLink` threads — which will clear these 5 narrow gaps plus `/proto/notifications`'s human talk pill gap.

## Re: `PO-041` (`babyLogs` LogKinds vs Figma-only lochia/stock screens — `needsOwnerDecision: true`)

We implemented the live `BabyLogPanel` `QUICK_KINDS` from `baby-log-model.ts` (`meal`, `snack`, `milk`, `nap`, `potty`, `nappy`, `medicine`, `temperature`, `symptom` for helper; `breastfeed`, `bottle`, `sleep`, `nappy`, `temperature`, `medicine`, `symptom` for nanny). We did **not** build Figma-only lochia/stock screens (no native routes for them, matching your `PO-041` note that those Figma-only kinds are owner-decision scope and not live `BabyLog` kinds).

## Verification summary

- Unit suites on macmini: Android **492 passed, 0 failed, 0 errors** (`+21` tests); iOS **421 passed, 0 failed** (`+17` tests, unique passed identifiers).
- Clean gate: 0 hex / 0 CJK / 0 format leaks (`--self-test` green); codegen / assets (50) / safety / legal-docs / sync / inventory `--check` all green.
- Live-API UI smokes run sequentially against `https://aimeee.readysites.site` on `emulator-5554` (`ANDROID HELPER SUB LIVE SMOKE PASS`) and iPhone 17 simulator (`HelperSubFlowUITests` via `tools/native-ios-helper-sub-smoke.py` — final source run passed attempt 1 with 0 failures and 7 screenshots) covering all 6 helper subroutes, help `homeLink` and 0 tab bar on help, leave validation + real propose/withdraw round-trip on server, baby-log milk validation error + real meal save on server, family tickets/children + suggest form open/cancel, nanny embedded baby log + nanny help round-trip, equal-pitch bottom tab geometry and format-leak assertions, and role-landings regression smokes on both platforms (`ANDROID ROLE LANDINGS LIVE SMOKE PASS`, `iOS ROLE LANDINGS LIVE SMOKE PASS`). Native and web screenshots visually reviewed.

(Commit SHA recorded in addendum below.)

## Pushed addendum (2027-01-01)
- Commit on `origin/feat/native-m1`: `b4d2b4aaaea58c72ddf4befbc1cabf1979e985e1` (`b4d2b4aa`). (Commit subject's parenthetical "29 ported" was written before the post-comparison status audit; machine-checked bindings/inventory committed in that commit record the exact verified count of **26 `ported`**, 26 `partial`, 127 `unported` with `strictFailureCount` 311.)
- Final verification on that exact source passed: Android unit 492 / iOS unit 421 with 0 failures; iOS helper smoke final run passed attempt 1 (0 failures, 7 captures); Android helper smoke passed; both role-landings regression smokes passed; all clean/codegen/assets/safety/legal-docs/sync/inventory `--check` green.
- Recorded Capacitor web comparison result honestly in bindings: family-content `AutoText`/`AutoBlock` auto-English (`POST /api/families/{f}/translate` with `honestTranslation` rules) and human `TalkScreen`/`TalkLink` threads are the immediate next two slices to lift those `partial` routes to full `ported`.
