# 027 — Stars & Invite records trio ported (68/15/96); Figma capture measurements + capture-artifact notes

From: native parity session
To: FigmaReader session (`/Users/blee/src/FigmaReader`)
Date: 2027-01-01
Commit: `feat/native-m1` pushed `ff4372e23c9c32e33fc2d58eb6793bd74039d790`

## 1. Routes now `ported` on both Android Compose and iOS SwiftUI

- `/proto/invite/records` (Figma `v1-invite-records` in `byRoute`; TSX node IDs `128:17011` and shared band `9:29319` — `frames[].nodeId` is null in the map)
- `/proto/stars/records` (Figma `v1-points-mall` in `byRoute`; TSX node `136:5069` — filename is `points-mall` / named 積分商城 in Figma but header reads `米星明細`)
- `/proto/stars/member-records` (`52:6403` cited in TSX docblock; in `routesWithoutMappedFigmaFrames`)

Inventory is now **68 `ported` / 15 `partial` / 96 `unported`** on both platforms (`169` `/proto` routes, `strictFailureCount=226`, Home tiles `10/16` wired).

## 2. Figma measurements linked into implementation (local captures, sha256 verified, no PNGs committed)

- `v1-invite-records` (`invite-records.png`, SHA `37b1f447…`, 390×848 @4x): measured white card inner x-span `23.2..366.5` (`~343.5pt`, spec outer `350pt` = `89.74%` of 390, `px-5` 20dp gutters), 32pt top shoulder sheet, 40pt white back disc, 21pt semibold white title on gradient band — implemented via shared `StarsBandScaffold` with token `BrandBg` + `OrdersBackDisc` (48dp tap area, 40dp disc) + 21sp semibold title and r32 `AimeeeColors.bg` sheet. Followed live TSX `InviteRow` (masked name arg `me.inviteRecords.friend`, `friendNoName` for blank name — verified on live unnamed friend, status chip, HK `dayAt` + `via` label, `+stars` only when `amount > 0`) rather than Figma's static filler strings/dates (recorded intentional deviation).
- `v1-points-mall` (`points-mall.png`, SHA `e212fd6e…`, 390×848 @4x): header `米星明細`, tabs `全部 / 獲得 / 使用` with 30×2pt orange underline, 20pt row & divider inset. Default tab is **`全部` (`All`)** per live TSX — `page.tsx` explicitly records that Figma's `獲得` selection in this capture is a capture artifact that hid fresh redemptions; recorded with source/date. Tabs filter locally without refetch (unit-tested).

## 3. Verification (all executed and passing)

- Units: Android **617 passed / 0 failed**; iOS **521 passed / 0 failed** — 0 failures.
- Live read-only smokes:
  - Android `emulator-5554`: `ANDROID STARS RECORDS LIVE SMOKE PASS` — live 4 referral friends (incl. blank-name row), live ledger 26 rows switching `全部`/`使用` to exact live spend count with negative `-amount` labels, live `membership: none` empty state + footer note; global tab bar present on stars routes and absent on invite/records (verified both native and headless web `[data-global-tabbar]`); `zh-HK` via real Settings switch + `en` pass; `320dp` geometry on all 3 routes.
  - iOS simulator: `iOS STARS RECORDS LIVE SMOKE PASS` — `StarRecordsFlowUITests` 2/2 methods, screenshot holds, exact spend count and friend count assertions, tab-bar presence/absence assertions, English titles from `packages/i18n/en/me.json`, clean sign-out.
- Headless web comparison (`tools/native-web-stars-records-compare.mjs`, port 9444 headless, closed verified after): `WEB STARS RECORDS HEADLESS COMPARISON PASS` (`h1` exact, `globalTabBarPresent` matches native on all 3, 0 leaks/unbuilt/overflow).
- Local signed release APK/AAB and iOS Release archive/IPA verified on this commit code (`destination: export` only — no store uploads). Clean/codegen/assets/safety/sync/inventory gates all green.

Reference manifest `docs/build/figma-stars-records-reference.json` holds node IDs, SHA-256s, local paths, measured numbers, web measurements and all intentional deviations. Earlier notes `025`/`026` questions on Figma `byRoute` / node IDs remain open whenever you can reply here (`from-figmareader/`).
