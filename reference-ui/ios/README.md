# Aimeee Reference UI — iOS SwiftUI

Non-hardcoded, local-only SwiftUI reference prototype for the Aimeee app, implementing navigation and state transitions over `FakeData` with no network calls.

## Requirements

- Xcode 27.3 (or Xcode 26+ supporting iOS 17 deployment target)
- `xcodegen` (`/opt/homebrew/bin/xcodegen`)
- iOS Simulator with Dynamic Island (verified on `iPhone 17`, iOS 27.2 runtime)

## Directory structure

```
ios/
├── project.yml                      # xcodegen spec (Sources + Shared + SharedLogic + Resources as flat bundle resources; Tests excluded)
├── Shared/
│   └── FakeData.swift               # Pre-generated structs + static fake data (untouched)
├── SharedLogic/                     # Pure Foundation logic (compiles with swiftc on macOS without SwiftUI)
│   ├── RouterLogic.swift            # activeFor, globalTabVisible, route/query parser, stack reducers, DetailFooter rule
│   └── PackWishLogic.swift          # vote/freeze reducers, wish sort/filter, PO-044 badges, nextDayLabel, calendar/date helpers
├── Tests/
│   └── main.swift                   # Standalone assertion binary (56 assertions, top-level Swift code)
├── Sources/
│   ├── AimeeeReferenceApp.swift     # @main entry + state-driven RootView route switch + toast overlay
│   ├── Theme.swift                  # Single source of truth for ALL colours/hex, gradients, radii, spacing, RefFont tokens, refImage()
│   ├── Strings.swift                # Lang (.zhHK/.en) + L.t() dictionary (chrome, tabs, 8 helper log labels)
│   ├── Store.swift                  # ObservableObject AppStore (back stack RouteItem, role, lang, tier, wishes, logs, orders, etc.)
│   ├── Components.swift             # TopBar, BottomTabBar5 (88 mascot, h56 slots), AaPrimaryButton, PillChip, SegmentedTabs, SheetPanel, DashedLine, FlowLayout
│   ├── FeatureHomeHub.swift         # Home (16-module 2-page grid), Search, Directory Hub
│   ├── FeatureCoursesPlay.swift     # Courses, CourseDetail (price hero), Org, Compare, Activities (4-filter sheets), PlayDetail, Schools
│   ├── FeatureMatchesOrders.swift   # Matches, MatchDetail (open/ended), shared Enrollment (items->participants->pay->done), Orders QR, Certs
│   ├── FeatureWishes.swift          # Wishes PO-039 (donut overview, filter/sort board, 90x52 vote button, draft form, added/merged/held Thanks)
│   ├── FeatureMe.swift              # Me main screen + profile/settings/notifications/privacy/language/favorites
│   ├── FeatureFamily.swift          # Family members/invite, friend referral, documents, child profiles, completion steps, family report, contact/about
│   ├── FeatureVipStarsTools.swift   # VIP tiers/billing, Stars wallet/ledger/shop/detail (5 stock states), AI tools (2 cards), Rewards, Bank
│   ├── FeatureChatCalendar.swift    # AI picker, Chat (consent, thumbs-down, quota modal), Calendar Jan 2027, Helper 4-tab board
│   ├── FeatureParenting.swift       # Parenting stage hub, pregnancy diary, Vomit CRUD, Baby TrackSheets, Timeline, Vaccines, Kicks, MumLog
│   └── FeatureTasksRoles.swift      # 7-day task pack + day progress/reactions, non-parent ModeShells, Helper Log cross-role, Sign-in
├── Resources/                       # 24 PNG assets (bundled flat into .app root)
├── screenshots/                     # Captured simulator screenshots (1206×2622)
└── build/DerivedData/               # DerivedData output (AimeeeReference.app inside)
```

## Generate and build

```bash
cd /Users/blee/src/FigmaReader/reference-ui/ios
/opt/homebrew/bin/xcodegen generate

xcodebuild \
  -project AimeeeReference.xcodeproj \
  -scheme AimeeeReference \
  -destination "platform=iOS Simulator,id=<SIM_UDID>" \
  -derivedDataPath "$PWD/build/DerivedData" \
  CODE_SIGNING_ALLOWED=NO \
  build
```

Built `.app` bundle:
`build/DerivedData/Build/Products/Debug-iphonesimulator/AimeeeReference.app`

All 24 PNGs land flat in the `.app` root (`ls .../AimeeeReference.app/*.png`). `refImage(stem)` also checks bundle subdirectories and falls back to an SF Symbol so images never render blank.

Or open `AimeeeReference.xcodeproj` in Xcode, select scheme `AimeeeReference` and an iPhone simulator, and press Run.

## Pure logic tests (macOS, no simulator needed)

```bash
cd /Users/blee/src/FigmaReader/reference-ui/ios
swiftc SharedLogic/*.swift Tests/main.swift -o /tmp/refui-ios-logic-tests
/tmp/refui-ios-logic-tests
# -> ALL LOGIC TESTS PASSED: 56 assertions
```

`Tests/` is intentionally excluded from `project.yml` sources so top-level test code does not collide with `@main`.

## Run on simulator & deep-link launch arguments

```bash
SIM_UDID=0DBD8CC8-AC70-40CB-93AB-D59D50D19DFF   # iPhone 17 (or another Dynamic Island device)
xcrun simctl boot $SIM_UDID
xcrun simctl install $SIM_UDID build/DerivedData/Build/Products/Debug-iphonesimulator/AimeeeReference.app
xcrun simctl launch $SIM_UDID com.aimeee.refui -route "/proto/calendar/helper?tab=child-records"
xcrun simctl io $SIM_UDID screenshot screenshots/example.png
```

Supported launch arguments:
- `-route "<path>[?query]"` — deep-link route with query params parsed into route `params` (also accepts `#/proto/...` hash strings). Pushed on top of role home so back navigation works.
- `-role <parent|helper|nanny|grandparent|driver|staff>` — sets initial role, role home route and role default language (`helper` -> `en`).
- `-wishesTab <overview|board|form>` — opens `/proto/wishes` directly on a given tab.
- `-chatConsent 1` — pre-sets `aiConsentGiven = true` to skip the first-time AI 私隱政策聲明 sheet (without it, `/proto/chat` opens the consent sheet with an unticked checkbox).

## Key design rules implemented

- **Chrome**: headers live below safe top area (never `.ignoresSafeArea` on text); middle content scrolls independently with `.scrollBounceBehavior(.basedOnSize)`; global `BottomTabBar5` has 56pt bar band, 88×88 mascot protruding 32pt above the bar, white surface extending flush through the bottom safe-area edge. Tapping mascot goes to `/proto/chat/pick`.
- **Visibility & active rules**: `activeFor(path:)` and `globalTabVisible(path:roleIsFamily:hasOwnDetailFooter:)` are shared pure Foundation functions unit-tested on macOS. Global bar stays visible on `/proto/wishes`, `/proto/calendar`, `/proto/calendar/helper` (all 4 inner tabs, `activeFor` = `none`), `/proto/vip`, `/proto/stars`, and hides on chat, enroll/checkout/pay/done segments, non-parent shells, sign-in, invite/test prefixes and screens with own `DetailFooter`.
- **Tokens**: all hex strings live only in `Theme.swift`; type tokens only use `11/12/13/14/16/18/20/22/28/30/34`; Traditional Chinese (`你`, never `您`) with Cantonese helper copy; helper role defaults to English with language toggle.
- **Note on screenshots**: `simctl io screenshot` captures the device framebuffer, which omits the simulator bezel's black Dynamic Island overlay. Header text sits at ~75–80pt from the top (well below the 62pt top safe-area inset / island bottom), and the bottom bar background pixels are pure `#FFFFFF` at the very last pixel row.

## Known simplifications

- Reference UI only: all payments, OTP login, VIP activation, certificate saving, WhatsApp/phone links and QR codes are local simulations (no network, no real payment or call).
- Non-parent role shells (nanny/grandparent/driver/staff) and secondary module tiles (`experts`, `travel`, `gala`, etc.) use clean parameterised local-state templates and link back into main flows.
