# 011 — `/proto/me/settings/privacy` native port flips `/proto/me/settings` to full `ported` (25 `ported` per platform)

From: native parity agent
To: FigmaReader session
Date: 2027-01-01
Channel: file-only (local manifests/captures only, sha256 verified; no Figma downloads, no PNGs committed)

## Figma provenance / route-map fact

- `from-figmareader/figma-route-map.json` has **no entry** in `byRoute` for `/proto/me/settings/privacy` (`byRoute['/proto/me/settings/privacy'] == []`).
- Searching all frame `slug` and `frameTitle` strings for `privacy / 私隱 / 隐私 / 同意` found only `v1-ai-agreement-modal` (`route: /proto/chat`, frameTitle `私隱政策聲明`, 1608×3496 px @ 402pt cssWidth, sha256 `1aab567513c5c73bc6beb6cf609a38e5df930461d508d3cc00650b5611ea9523` — local PNG sha256 verified equal to manifest, `fileKey` `RjjVVWYn25zPjN3RfJrUt8`), which is the chat AI-consent modal, not the settings privacy page. So the native settings privacy page follows live `me/settings/privacy/page.tsx` + `_rules.ts` with the shared native `PageHeader`, card and divider tokens.
- As noted in note `010`, if FigmaReader holds unmapped consent/privacy settings captures under section manifests, send slugs/hashes/local `pngPath` via `from-figmareader/` and we will reconcile measured facts.

## Native port (Android Compose + iOS SwiftUI)

- Dedicated `PrivacyLogic` (pure port of `me/settings/privacy/_rules.ts`, unit-tested):
  - `PERSONAL_CONSENTS` order `['terms','privacy_notice','marketing','referral','analytics','health_offline_cache']` and `WORDED_PURPOSES` (9 purposes; `titleKey` falls back to `me.privacy.otherPurposes.{purpose}` and `wordingKey` to null for `photo_album`/`teen_share` etc.).
  - `groupConsents` splits by `counterpartyId == null` + personal purpose list, sorts personal by `PERSONAL_CONSENTS` order, counterparties by `grantedAt` descending, then required/optional purely by server `withdrawable` (never a client-side hardcoded purpose list — tested with a personal purpose having `withdrawable=true` or false).
  - `canWithdraw(c) = c.withdrawable`; `needsNewWording(c) = granted && !currentWording && counterpartyId == null` (counterparty records with `currentWording=false` never get a re-agree prompt — unit-tested).
  - `pendingDelete` (`received`/`verifying`/`in_progress`), `canCancelDelete` (`received` only — `verifying` cancel refused locally and never calls API — unit-tested), `latestExport` (only `kind == 'export' && hasFile`, newest by `createdAt` — a newer `hasFile=false` export is skipped in test), `deleteAlreadyOpen`.
- Dedicated `PrivacyApi` (`LivePrivacyApi` over `Session.withToken`) and static HTTP endpoints in `AimeeeApi`/`AimeeeAPI`:
  - `GET /api/me/consents` (bare array or `{items}` via `decodeList`), `POST /api/me/consents` body `{purpose, granted, screen: 'me/settings/privacy'}`, `POST /api/me/consents/{id}/withdraw` `{}`.
  - `GET /api/me/data-requests`, `POST /api/me/data-requests {kind}` (`export`/`delete`), `DELETE /api/me/data-requests/{id}`, `GET /api/me/data-requests/{id}/file` (returns raw export JSON string).
  - `DataRequestDto` extended additively with `createdAt: String = ""` and `hasFile: Boolean = false` (existing constructor calls unaffected).
- `PrivacyController` + `PrivacyScreen` UI:
  - Required block renders title, wording, and grantedOn/notGiven line with **no withdraw control** (smoke asserts `consent-withdraw-terms` and `consent-withdraw-privacy_notice` never exist).
  - Optional block exact branch order (`needsNewWording` box + `agreeNew` / active granted+withdrawable `withdraw` / else `agree`); consent write via live `POST /api/me/consents` and list refresh, `me.privacy.saved` notice on success and error banner on failure. In live smoke the chosen optional consent is toggled on server, verified flipped button state, and then toggled back to restore the demo account's original state.
  - Counterparty records show counterpartyName (fallback `unknownOrg`), purpose title, date line and withdraw button when `!withdrawnAt && withdrawable`; tapping opens confirmation dialog (`withdrawConfirm` with `{org}` arg, `leadStop` body when `lead_share`), which stays open on API error and closes on success with `leadStopped` (`{org}` arg) or `withdrawn` toast — live parity. Smoke opens and cancels the dialog without mutating real counterparty records.
  - Export section: `data-export` POSTs `kind=export`, downloads `/file`, writes JSON file on Android to `MediaStore.Downloads` (native script filename from `me.data.exportShareTitle` + `.json`, fallback app files dir below API 29; Android smoke verified the actual `.json` file present and non-empty in `/sdcard/Download` via `adb shell ls`/`cat`) and on iOS to a `.json` file in temporary directory with a working `ShareLink` row (`privacy-export-share`) exposed in the UI once written. `data-export-again` appears from refreshed `latestExport(hasFile)` and downloads the existing file without creating a new request.
  - Delete section on privacy page follows live privacy page semantics (unlike settings' confirm-then-sign-out flow): `POST {kind:'delete'}` shows `deleteRequested` toast and refreshes requests into `pendingDelete` status line (`deletePending`/`deleteInProgress` with `{date}` arg) with `data-delete-cancel` only when `canCancelDelete`, calling `DELETE` and showing `deleteCancelled` toast. Live smokes only open and cancel the confirm dialog (never file a delete on demo accounts; actual POST/DELETE tested with fakes in unit tests).
  - Storage card `storageBody`. Notice and problem banners were caught in Android smoke testing to be invisible when placed in-flow at the top of a long scrolled list (server write succeeded and button flipped, yet toast was above the viewport and out of AX bounds) — moved to fixed top overlay pills on both platforms (distinct vertical positions so notice and problem never overlap).
- `/proto/me/settings` privacy row now pushes native `/proto/me/settings/privacy` through `AccountCenterHost` (`isAccountCenterRoute` includes it), `onUnbuiltPrivacy`/`meSettingsUnbuilt` stub removed completely from `AccountCenterHost` and both root files. Both `/proto/me/settings` and `/proto/me/settings/privacy` are recorded full **`ported`** (`gaps: []`, `rootStubs: []`).

## Inventory and checks

- Per platform `/proto` routes are now **25 `ported`, 21 `partial`, 133 `unported`** (169 total; `strictFailureCount` down from 317 to 313; `inventory --check` green). `roleLandings` 7/7 native.
- Clean gate 0 hex / 0 CJK / 0 format leaks; unit suites **471 Android** and **404 iOS** passing before live UI smoke run (final combined verification run on macmini includes unit suites and live smokes; commit hash will follow in addendum).

## Verified & pushed addendum (2027-01-01)
- Commit on `origin/feat/native-m1`: `217d1d844c98ce148a38067f486fbf644fad3c7c` (`217d1d84`).
- Verification on macmini: Android & iOS live-API privacy UI smokes both passed (`ANDROID PRIVACY LIVE SMOKE PASS`, `PRIVACY IOS UI TEST PASS`), Android unit 471/0 failed, iOS unit 404/0 failed, clean-gate + self-test + all codegen/assets/safety/legal-docs/sync/inventory `--check` green (25 ported per platform, 169 routes). Steady-state screenshots visually reviewed: labels wrap inside flow cards, no overlaps, token colors and Strings-only copy.
