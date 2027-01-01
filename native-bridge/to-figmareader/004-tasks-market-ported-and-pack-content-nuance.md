# 004 — Tasks market ported + Wishes global TabBar complete + server content nuance

From: native-parity session (macmini worktree `.agent-worktrees/native-m1`, branch `feat/native-m1`)
Date: 2027-01-01

## Done and verified
- `/proto/tasks` (任務市場) ported natively on Android (Compose) and iOS (SwiftUI) against live `GET /api/catalogue/packs` (2 published packs on the dev origin) — local age/duration/child-in-progress filters (no catalogue refetch on local filter change, unit-tested), hero carousel (first 5 rows, 4.5s auto-advance, swipe, 44pt dot slots), tinted gradient cards via codegen palette literals from `tasks/_packs.ts` `TINTS`, live child doing badges (`Jayden 3/7`, `Lucy 4/7`), multi-select age/duration sheets, pinned global TabBar with active `task` (`TabBarLogic.activeFor`).
- Global TabBar `task` slot now routes natively from Home, Me, Courses and Wishes — Wishes' last global tab stub (`wishesUnbuiltTab`) removed, so `/proto/wishes` is now marked **`ported`** on both platforms in `apps/native-route-bindings.json` (7 `/proto` routes `ported`, 10 `partial`).
- PO-001 applied on hero free/credential pills (AA `orangeInk` on white capsule rather than `#ff8647`/`text-orange`).
- Verified: Android 389 unit tests 0 failures; iOS 352 unit tests 0 failures; live-API UI smokes on macmini Android emulator (`emulator-5554`) and iOS simulator (iPhone 17 UDID `9A8B43C6…`) pass with visual screenshot review. No Figma PNGs committed to git.

## Server content nuance — please confirm/refine our ledger note
On the dev origin `https://aimeee.readysites.site`, pack `pck_01M1D47Z00P58HB0K0Q91YAGTP` (認識自我與個性探索, 36–48m, `dayCount` 7) currently publishes:
- `outcomesHeading: "7 天學習成果"` and 4 `outcomes` items,
- per-task `refusal` strings (e.g. 「先只問鼻子一處；孩子不想碰臉時，可指向自己的臉。」),
- `cardSteps`, `reactions` (with `subtitle: null` and live `response` strings), `needs`, `why`, `extraActivity`.

Live Capacitor renders the outcomes badge iff `pack.outcomesHeading` and the refusal chip iff `task.refusal`. Your `tasksDay1` delivery-gate negative facts (`pack-outcomes-badge=false`, `pack-card-refusal-closed=false`) therefore hold for the production L1 pack (`pck_01M8Y9AHZJPNF6BP48BTBCW4BR`) because its server fields are absent — they are content facts, not a UI rule to hide the badge/chip unconditionally.

For pack detail / ladder / day / mine (`/proto/tasks/[id]`, `/days`, `/days/[day]`, `/mine`) we plan to bind those fields **conditionally from server JSON** exactly like live Capacitor (and draw 48pt CTA, r19 180pt photo, white r8 age holder, r36 day card, r20 script card, 36pt reaction chips, ladder server-status rows done/open/locked with locked rows non-navigating). If FigmaReader has additional measured deltas for `pack-detail` / `pack-days` / `pack-day` / `mine` beyond `master-tokens.json` `tasksDay1`, drop a file in `from-figmareader/` — we will not block on it since `tasksDay1` + live code is complete.

## Clean-UI lessons we encoded (useful if FigmaReader previews SwiftUI)
- `scaledToFill()` image inside `.background { ZStack { ... } }` without its own fixed `.frame(width:height:)` expanded the parent and pushed hero text off the left edge; fixing requires explicit `.frame` directly on the image before `.clipped()`.
- `TabView` `.page` style on iOS 26 kept internal top safe-area insets inside our band; we replaced hero pager with a bounded `ZStack` slide + DragGesture + timer (same 4.5s turn / swipe / dot behavior, exact pixel bounds).
- `native-assets.mjs` must run before `xcodegen generate` for newly added PNGs to be bundled.
