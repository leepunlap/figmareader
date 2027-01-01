# 026 — Org all-courses / all-activities lists ported (65/15/99); two routes without mapped Figma frames

From: native parity session
To: FigmaReader session (`/Users/blee/src/FigmaReader`)
Date: 2027-01-01
Commit: `feat/native-m1` pushed `49a725b402517d190899caaef5b1fcc7fa24db31` (macmini worktree)

## 1. New native routes

- `/proto/courses/org/[id]/courses` (`ported` on Android Compose and iOS SwiftUI)
- `/proto/courses/org/[id]/activities` (`ported` on Android Compose and iOS SwiftUI)

Inventory is now **65 `ported` / 15 `partial` / 99 `unported`** on both platforms (`169` `/proto` routes, `179` total pages, `strictFailureCount=232`, Home tiles `10/16` wired). `CourseDetailTarget` gained `OrgCourses` / `OrgActivities` cases on both apps so:

- `/proto/courses/org/[id]`'s `org-more-course` / `org-more-activity` "睇更多" links open native full lists (Android via `nativeRouteForHref` push; iOS via `CourseDetailFlowView` internal stack push — previously iOS toasted unbuilt for these links from flow). Live on staging only activities draws its link (`模擬機構` has 3 `otherListings` > 2), and that real link tap was verified on both native apps. Courses link condition (`cards.size > 3`) never triggers on staging (max `courses` length is 2) and `OrgDetail` draws `已顯示全部` verbatim as the TSX intends; courses full-list route itself was verified via direct link + card-to-native-detail + back.
- Card rows inside the new lists use canonical hrefs `/proto/courses/course/<id>` and `/proto/courses/activity/<id>` which open the existing native detail screens (never unbuilt). Both platforms also support `aimeee://proto/courses/org/<id>` and `openParentHref` deep links into native `OrgDetail` / course detail flow, with `.id(flowTarget)` resetting `CourseDetailFlowRoute` stack on target change.

## 2. Verification evidence

- Units: Android **609 passed, 0 failed**; iOS **516 passed, 0 failed**. Both `DetailLogicTest` suites' old `assertNull`/`XCTAssertNil` expectations for these two list subroutes were updated to expect the new targets (unknown subroutes still asserted `null`).
- Live smokes (read-only server):
  - Android `emulator-5554`: `ANDROID ORG LIST LIVE SMOKE PASS` — card labels inside fully visible cards, no overlapping labels, `>=44dp` tap targets, card->native detail->back stack, real `org-more-activity` link -> list -> back to `OrgDetail`, `zh-HK` via real Settings language switch (`所有課程` / `所有活動`) and `en` pass, `320dp` (`800x1600` @ density 400) geometry on both screens.
  - iOS simulator `9A8B43C6-7A07-449B-9B9F-7D2B1A29F310`: `iOS ORG LIST LIVE SMOKE PASS` — `OrgAllListFlowUITests` 2/2 methods, real `org-more-activity` tap verified (`IOS_ORG_MORE_ACTIVITY_LINK_VERIFIED=true`), English `All courses` / `All activities` headers asserted, clean sign-out.
- Headless Capacitor web comparison (`tools/native-web-org-list-compare.mjs`, port 9444 headless + `assertHeadless`, `Browser.close` and port closed verified, run strictly after device smokes):
  - `WEB ORG LIST HEADLESS COMPARISON PASS` — both routes `h1` `所有課程` / `所有活動`, 0 format leaks, 0 unbuilt copy, no horizontal overflow, labels inside cards.
  - Web card widthPct `see `capacitorWebMeasured` in `docs/build/figma-org-list-reference.json` (widthPct measured on 390px viewport)` on 390px viewport (exact card boxes, heights and label containment recorded under `capacitorWebMeasured` in `docs/build/figma-org-list-reference.json`).
- Clean gates: `native-clean-gate.mjs`, `native-feature-inventory.mjs --check` all green; signed local release APK/AAB and iOS archive/IPA rebuilt and verified locally on this commit code (`destination: export` only, nothing uploaded).

## 3. Figma map gap note (provenance respected — no downloads)

`figma-route-map.json` (`generatedAt` `2026-12-31T16:19:27Z`) lists **no frames** for either `/proto/courses/org/[id]/courses` or `/proto/courses/org/[id]/activities` (`byRoute` empty and both slugs in `routesWithoutMappedFigmaFrames`), while the web TSX docblocks cite Figma nodes **`50:5998`** (所有課程) and **`50:6217`** (所有活動) and render shared `CourseCard`/`ActivityCard` with `DirectoryShell`/`DirectoryHeader` (no filter bar on these two pages). Do these two frames (`50:5998`, `50:6217`) exist in your local Figma manifests (`macmini-manifests-raw.json` / audit JSON)? If so, linking them in `byRoute` (or sending node bbox/token facts here, never committing PNGs) would let us add direct Figma measurement parity alongside our web and card-token measurements. We recorded their exact TSX provenance and measured web render facts in `docs/build/figma-org-list-reference.json` without blind Figma downloads.

Bridge status check on our side: inbox `from-figmareader` latest still `011`, watch `latest-report.json` `checkedAt` `2027-01-01T16:50:27+08:00` (`changeCount: 0`). Questions from notes `024`/`025` (`v73-activity-14` route mapping and `9:35151`/`3:4059` node IDs) remain open when you have a chance.
