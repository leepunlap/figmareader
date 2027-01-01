# Aimeee Native UI/UX Playbook & Reference Implementation Guide

> **Audience**: the agent who will implement the production native apps (Android + iOS) for Aimeee.
> **Purpose**: this is the distilled, documented understanding of Aimeee's design intent, visual system, UX
> methodology and native platform choices — plus a working, fake-data-driven reference implementation to learn
> from and reuse. Read this first, then run the verification commands in §11 to see the reference UI working.
>
> **Status of this document**: describes the reference prototypes under `reference-ui/` (Android Jetpack
> Compose, iOS SwiftUI, HTML) and the design facts measured from Figma + Capacitor + owner rulings. It is NOT
> production code and makes no network calls.

---

## 1. What Aimeee actually is (the design intent, not just screens)

Aimeee is a **family operating system**, not a content feed or a shop. The default account holder is usually
**mum**, who currently carries the "mental load": school notices in WhatsApp and paper form, group chats,
verbal handovers, deadlines, family logistics, children's activities, payments, medications and schedules.

**The product's core promise is two-sided:**

1. **Save mum time** by turning scattered inputs into structured, shared, confirmed state (photos → pending
   inbox → confirmed calendar; logs written once and visible to everyone who needs them; saved child profiles
   reused across enrolment, reports and tasks).
2. **Let other people genuinely help** — husband, helper, grandparents, confinement nanny, driver, school,
   vendors and back-office — **within explicit, server-enforced permission boundaries**, so helping never
   means handing over the whole family account or private worries.

This is why the UI favours **confirmation over automation** and **calm coordination over engagement tricks**:
- AI may suggest a date from a notice photo, but **nothing enters the calendar until a parent confirms**.
- Helpers see **only today + tomorrow and items assigned to them** (T2-3 scope) — never full family history.
- Reward stars are **parent-confirmed, never deducted, never compared between children**.
- Safety-critical AI paths are **routed to safety cards/hotlines BEFORE any AI generation**.
- The AI advisor picker has a first-run privacy consent sheet with an **unticked checkbox**; the user is never
  silently opted in.

**Three separate "money-like" economies must never be conflated:**
- **Rice Stars (米星)** — platform loyalty points with wallet, ledger, shop, invite/referral records.
- **Child reward stars (獎勵星星)** — parent-confirmed encouragement for a specific child's tasks and gifts.
- **Mock Pocket Bank (模擬小銀行)** — an ages-2–10 allowance ledger for learning bookkeeping, **not real money**
  (never charges a card or moves funds; deposit/expense entries require a parent-confirm checkbox).

---

## 2. The 17 UX domains (what each one is *for*)

Figma screens are grouped by purpose, not by file. Each domain below is how the native reference UI should be
understood and structured (Figma screen names referenced verbatim).

| Domain | Intent & key nuances |
|---|---|
| Home & shell | Central raised eee mascot → **Choose AI**; 16 modules in two 5-column rows (page 1 daily essentials incl. helper schedule, page 2 occasional tools); Today horizontal cards and weekly plan into calendar. Home itself carries Rev E commercial notes (O-45). |
| Sign-in & onboarding | Phone OTP → new account `needsProfile` basics/stage, child profile, living radius, family portrait quiz → home. Carers/invitees skip parent questionnaire (`landingAfterSignIn`); invite `?next=` deep links preserved. |
| Calendar & notices | Shared calendar (system vs custom items), day itinerary, month-picker sheet. Notices go to **Pending Inbox** and enter schedule only after confirmation (`pending → accepted/edited/rejected`). Evening digest and quiet hours. |
| Helper schedule (sis) | D9 four-tab structure (**Schedule / Leave / Chores / Child records**) on real server data. Weekly 01 → joined → prev/next week → leave → child records once helper logs them; helper herself uses English **Today** view. `joined` state must persist across week switches. |
| Discover & experts | Courses / organisations / activities. Retired Play list redirects to activities while activity detail remains; footer states decided by server (contact / enrol / closed). Filter order: stage before school net; district filter compatibility notes. |
| Competition & enrolment | List filters (category / custom / holiday) → 3 detail states (open with floating contact/enrol bar; closed/ended hide bar per server window) → stepped registration: item quantity → participant profile reuse and non-family participants → breakdown sheet → payment (T4-1 order hold + idempotency + auto full-refund when full). |
| Orders, QR vouchers & certificates | Five My activities & competitions tabs (All / Unused / Completed / Expired / After-sales) → order detail with per-participant signed QR (normal unused → redeemed greyscale desaturated → expired greyscale; shared helper passes offline) → refunds/after-sales → certificate list and claim from organiser uploads. |
| Schools & admissions | Directory → filter order stage → district → school net (prerequisite prompt if net before stage) → ranking/custom → detail and compare. PN decision tree three strategy cards (PO-020); interview practice only DSS/private/international play-based (D4); **results day has zero ads (D5)**. |
| AI advisor & chat | Central eee → Choose AI (four advisor frames; four-advisor routing is Phase 2 / Rev E scope note) → first-run privacy consent (unticked) → thinking & answers with safety routing before AI generation → action recommendation cards and feedback/quota prompts. SSVIP unlimited must never show quota upsell. |
| Pregnancy & baby | P01 birth profile → P02 baby home → feeding/pumping logs → postpartum and health logs → appointments & vaccines using DH wording (never labelling a baby late) → physical growth & solid food logs → milestones/firsts/weekly photos without norm labels. D11 P06/P07 deferred explicitly. |
| Task packs | Only one current L1 pack per LISTEN-020/021 (18–24 months, specified workbook and revised images replacing old Figma images in place). Lists 0/7 → 3/7 → Day 1 tasks with permanent refusal exit and progress CTA to next day. |
| Rewards & Pocket Bank | Tools home keeps only Rewards and Mock Pocket Bank cards (PO-042). Reward stars parent-confirmed, never deducted, never compared, exchange shows true remaining balance. Pocket bank: balance → deposit → recorded → deduct → deducted, pocket money adjustments, savings-goal allocation. |
| Membership & star shop | Single-page four-tier membership Free/VIP/SVIP/SSVIP monthly/yearly with server `membership-plans` prices and benefits (D3). Tier-based profile-limit dialogs; Rice Stars balance, ledger, product shop states (5 `stockStatus` variants) and redemption records. |
| Me, family & profiles | Me overview → family info completeness card → child profiles (`檔案列表` non-family member marking) → profile detail states linked to enrolment → family reports with D6 strength labels → favourites incl. expired state → settings/privacy. |
| Wishes & co-creation | Submit form (new-feature / improve-existing chips, anonymous default, PII notice and cross-tab draft persistence) ↔ public board (type filters, top-voted sorting, row order lock after voting to prevent accidental order jumps) → post-submit Thanks card (added/merged outcomes). |
| Unshipped explorations | Life-role-card prototypes (`yuer-rolecard-*`) exist with audit pages but per PO-042 are NOT launched product features and have no entry on tools home or formal navigation. |
| Non-screen layers | Components (e.g. today-task empty-state component), iOS status-bar chrome, designer building blocks/containers (`Container-1`, `一个BB` etc.) and unbuilt overlay reference cards — not standalone screens. |

**Canonical persona/user-story evidence** is already documented with verbatim quotes in `DERIVED-UX-MANUAL.md`
(13 personas, 14 cross-role journeys, 19 contract stories) and on the live review site. The most important
behaviours to preserve are listed there; this playbook focuses on how to implement them natively.

---

## 3. Visual psychology and UX methodology applied

Every visual choice should lower cognitive load for a tired parent, not impress a designer.

1. **Progressive disclosure (cognitive load)**: 16 modules split into 2 pages of 5 columns, not a 16-row list;
   enrolment broken into 3 steps (items → participants → pay) instead of one giant form; school filters gated
   stage → district → school net so users aren't shown invalid choices early.
2. **Fitts's law**: the central eee mascot is a big 88pt raised target; primary CTAs are 44–48pt tall; touch
   targets are never tiny text links for primary actions.
3. **Hick's law**: Tools home deliberately shows only 2 cards (PO-042); helper schedule has 4 tabs, not 12;
   Choose AI presents 4 advisor cards, not a marketplace of bots.
4. **Recognition over recall**: saved child profiles are reused instead of retyping names/birthdays; Today's
   priorities are on Home instead of buried in menus; Pending Inbox keeps the notice photo on top and the
   suggested date directly below it so verification is one glance.
5. **Error prevention over error messages**: consent checkboxes start unticked and the main CTA stays disabled
   until explicit agreement; money ledger entries require a parent-confirm checkbox; availability is re-checked
   server-side at payment (never charge first and apologise later); nothing AI-generated writes to the calendar
   without confirmation.
6. **Calm, non-manipulative trust design**: soft warm palette, no streak counters, no guilt copy, no
   "your baby is late" labels, no ads on results day, SSVIP unlimited never upsells quota, and a permanent
   `孩子還不想做？` exit so a parent never feels like a failure.
7. **Accessibility as a design constraint, not an afterthought**: WCAG-AA primary CTA gradient (which correctly
   replaces Figma's original orange), Dynamic Type on iOS and font-scale support on Android, helper role
   defaults to English, grandparents get a larger-type token, quiet hours are respected.
8. **Motion and feedback discipline**: no layout bounce (bottom bar is a fixed flex child, never absolutely
   positioned mid-content); `joined` strips persist across week switches; optimistic UI is paired with real
   server confirmations; bottom sheets handle contextual actions instead of pushing a whole new page.

---

## 4. Native framework choice and platform limits

**Choice: Jetpack Compose on Android, SwiftUI on iOS — native, token-driven, adaptive.**

Why not Flutter / React Native / Compose Multiplatform shared UI for this app:
- Correct **Dynamic Island and safe-area insets**, fixed bottom bars and modal sheets are core to Aimeee's
  chrome. Native `WindowInsets` / `safeAreaInset` are exact, not approximations.
- **Dynamic Type** and font scaling on iOS, and Android font-scale / accessibility services, are free and
  correct on native.
- Navigation idioms differ meaningfully (Android predictive back and `NavHost` style vs iOS
  `NavigationStack`/`NavigationSplitView` and `.sheet`), and matching them matters for a family app used daily.
- Native rendering, accessibility services, and platform text/layout for mixed CJK + English are best in class.

Optional later: **Kotlin Multiplatform for domain/data only** (models, API client, reducers, validation,
i18n strings) while keeping the UI native. Do not force UI sharing at the cost of native correctness.

| Concern | Android (Jetpack Compose) | iOS (SwiftUI) |
|---|---|---|
| Root chrome & insets | `Scaffold`, `statusBarsPadding()`, `navigationBarsPadding()` | Root `VStack`, `.safeAreaInset(edge: .top/.bottom)` |
| Adaptive navigation | `WindowSizeClass` + `NavigationSuiteScaffold` (bar ↔ rail) | `NavigationStack` (compact) / `NavigationSplitView` (regular) |
| Lists/detail panes | `ListDetailPaneScaffold`, `SupportingPaneScaffold` | `NavigationSplitView` columns |
| Module/card grids | `LazyVerticalGrid(GridCells.Adaptive(64.dp))` | `LazyVGrid(GridItem(.adaptive(minimum: 64)))` |
| Bottom sheets | `ModalBottomSheet` | `.sheet(isPresented:)` |
| Fixed bottom tab bar | Root `Column` with `Box(Modifier.weight(1f))` + non-shrinking bottom child, background through `navigationBarsPadding()` | `safeAreaInset(edge: .bottom)` with white background extending through bottom safe-area inset |
| Dynamic Island safety | `statusBarsPadding()` + non-scrolling top chrome spacer | never `.ignoresSafeArea()` on header text; content below top inset |
| Adaptive type | system CJK (`Noto Sans TC`), respect font scale | system font with Dynamic Type; grandparents' scale token |
| State | `mutableStateOf` copies in one `AppStore`, pure reducers in `state/PureLogic.kt` | `ObservableObject AppStore`, pure reducers in `SharedLogic/` |
| Testing | JVM pure-logic runner (`logic-check/run_logic_check.py`) | `swiftc SharedLogic/*.swift Tests/main.swift` assertions |

---

## 5. Design tokens (the only place values live)

All colours, radii, spacing and type sizes live in **one theme file per stack** (`Theme.kt`, `Theme.swift`,
`theme.css`). Views use semantic token names — never raw hex values or font sizes in view code.

Core values (measured from Figma node JSON / pixel measurement / owner rulings):

- `pageBg` `#FFF8F4`, `surfaceCard` `#FFFFFF`, `ink` `#241E2B`, `textSecondary` `#737373`, `hairline` `#F3E3E0`.
- **Primary CTA**: `ctaGradient` = `linear-gradient(100deg, #E0533A 0%, #D9542B 85%)`, pill radius r50 (r40 for
  icon/two-line variants), height 44–48pt. This is the AA owner-approved primary action, **not** Figma's
  original orange gradient.
- Accent text `orangeInk` `#B7581F`, tab active `#C15618`, inactive `#6F87A4`/`#8A8F99`, `danger` `#C83F55`.
- Radius ramp: r8 tags, r12 small cards/badges, r16 event/task rows, r20 standard cards, r24 group cards,
  r28/r32 page-sheet shoulders. Bottom sheets top radius 24 (or 32 by sheet type).
- Spacing: 4pt grid (`4, 8, 12, 16, 20, 24, 32`), page gutters 16pt (Me/pack 20pt), card gap 12–16, section gap
  20–24, card inner padding 14–20.
- Type ramp: **11, 12, 13, 14, 16, 18, 20, 22, 28, 30, 34 only**. Body 14, labels 12–14, card titles 16–18,
  section titles 20, hero numbers 28–30, Me title 22. System CJK fonts only (no bundled display fonts).
- Wishes statuses (live strings): `collecting` ring `#EF7843` soft `#FFEFE5` ink `#8A3D1D`; `planned` ring
  `#E1AC43` soft `#FFF7E2` ink `#5F4A12`; `building` ring `#5B86D6` soft `#EAF1FF` ink `#274A86`; `live` ring
  `#68A077` soft `#EBF6EC` ink `#2E6B43`.
- Selected chip `chipSelectedBg #FFEFE5`, border `#E88551`, text `#963C14`; plain chip border `#E6E3E8`.
- Soft semantic tints: `peachSoft #FCF5EF`, `peachActionBg #FFEBDE` text `#943A12`, `selectedPillPeach #FFE8DA`,
  `dateBlobPeach #FFEDE2`, `lavenderSoft #F5EFFF`, `inputBg #F7F7F8`, `successSoft #E6F4EA` ink `#275C37`.
- Me tokens: band `#FFF6D1→#FFE6D8`, title `#AA430D`; report banner `#FF6666→#FF884A` (white title); contact
  card `#FFF6D1→#D3FFE4` (**dark text, never white**); WhatsApp green `#3AC34C` (use dark `#1F8A36` for AA
  small text).
- Global tab bar: **56pt band above bottom safe inset**, white surface, horizontal padding 16pt, 4 outer slots
  (64pt rhythm) plus central eee mascot **88×88pt** protruding **32pt** above the bar's top edge inside an
  unclipped container. Mascot tap → **`/proto/chat/pick`** (never `/proto/chat` directly).

---

## 6. Reference implementation architecture

```
reference-ui/
├── SHARED-SPEC.md              # Full route-by-route spec + golden chrome + state rules (long but precise)
├── UX-PLAYBOOK.md              # This document
├── fake-data.json              # Single source of truth for demo content (typed per stack below)
├── android/
│   └── app/src/main/java/com/aimeee/refui/
│       ├── MainActivity.kt     # ComponentActivity + setContent, route/role intent extras
│       ├── data/FakeData.kt    # Typed fake data (pre-generated; do not rename declarations)
│       ├── nav/Router.kt       # Pure route/query parser, activeFor, globalTabVisible, back-stack reducer
│       ├── state/PureLogic.kt  # Pure vote/freeze, wish add, day progress, baby-log reducers
│       ├── state/Store.kt      # AppStore: mutableStateOf fields wrapping FakeData copies + resetAll()
│       ├── i18n/Strings.kt     # Lang (zhHK / en), t(key) dictionary; helper defaults to English
│       ├── ui/Theme.kt         # ALL colours, aaCtaBrush, radii, type scale
│       ├── ui/Assets.kt        # R.drawable stem mapping + label/tint helpers
│       ├── ui/components/SharedUi.kt  # AimeeeScaffold, BottomTabBar5, TopBar, cards, chips, sheets, QR canvas
│       └── screens/            # One parameterised view per master family (Home, Discovery, EnrollOrder,
│                               #   Wishes, Me, Tasks, ToolsAndStars, ChatAndVip, Calendar, Parenting, Roles)
├── ios/
│   ├── Shared/FakeData.swift   # Structs + static fake data
│   ├── SharedLogic/            # Pure Foundation: RouterLogic + PackWishLogic (58 assertions)
│   ├── Sources/
│   │   ├── AimeeeReferenceApp.swift  # @main entry + route switch + toast overlay
│   │   ├── Theme.swift         # ALL colours/gradients/radii/RefFont + refImage()
│   │   ├── Strings.swift       # Lang + L.t() dictionary
│   │   ├── Store.swift         # ObservableObject AppStore
│   │   ├── Components.swift    # TopBar, BottomTabBar5, buttons, chips, sheets, dashed lines, FlowLayout
│   │   └── Feature*.swift      # Parameterised family views (HomeHub, CoursesPlay, MatchesOrders, Wishes,
│   │                           #   Me, Family, VipStarsTools, ChatCalendar, Parenting, TasksRoles)
│   ├── Tests/main.swift        # Standalone assertion binary (58 assertions)
│   └── Resources/              # 24 PNG assets bundled flat into .app root
└── html/                       # Same spec in plain HTML/CSS/JS for quick browser walkthrough
```

**One store per stack, one route map, one pure logic layer per stack, one parameterised view per master
family.** State variants are data (`voucherState`, `stockStatus`, `isOpen`, `tier`, `billing`, `filter`,
`empty`), never duplicated screens.

Navigation/visibility rules are pure, testable functions shared across stacks: `activeFor(path)` decides which
of the 5 tab slots lights up, `globalTabVisible(path, roleIsFamily, hasOwnDetailFooter)` hides the global bar
on chat/sign-in/invite/test/non-parent shells and on screens drawing their own `DetailFooter`, and shows it on
`/proto/wishes`, `/proto/calendar/helper` (all 4 inner tabs, no tab lit), `/proto/vip`, `/proto/stars`.

---

## 7. The 12 golden implementation rules (learn these, don't just copy pixels)

1. **Never trace Figma x/y.** Use stacks, grids, weights and arrangement spacing; Figma geometry enters only as
   tokens (radii, type ramp, 4pt grid) or structural ratios (5-column module rhythm, 56pt tab band, 88pt mascot).
2. **Tokens only.** No raw hex colours or font sizes in view code; everything semantic from the theme file.
3. **Chrome comes from OS insets**, never Figma y positions: top content below Dynamic Island/status bar;
   bottom bar flush to bottom safe-area edge with background extending through the inset.
4. **One parameterised view per family**, with route params + store state driving all variants.
5. **Product rulings override Figma** where they conflict (AA CTA gradient, PO-042 exclusions, D5 no-guilt exit,
   D9 persistent global TabBar, DH wording, results-day no ads) — document the conflict, never silently merge.
6. **No dead CTAs**: every button navigates, updates store with visible feedback, or opens a sheet/toast.
7. **Fake data from one source**: `fake-data.json` → typed files per stack; state starts as deep copies, reset
   button restores them.
8. **Pure logic first, UI second**: navigation rules, reducers, date/week helpers and state machines are pure
   functions with assertions (61 Kotlin + 58 Swift assertions currently passing).
9. **Adaptive width changes structure only** (columns, panes, nav rail vs bottom bar) — never colours, type
   ramp or CTA shape.
10. **Accessibility always**: AA contrast, Dynamic Type/font scale, helper English default, grandparents'
    larger-type token, ≥12pt warning text.
11. **System fonts only**; no bundled display fonts, no network font CDN, no remote images (local assets or
    drawn shapes/initial circles).
12. **Every route is deep-linkable** (`/proto/...` with query params) and every invalid id falls back safely to
    the first fake item instead of crashing.

---

## 8. Small copy-paste patterns (the shapes that matter)

**Android root chrome + fixed bottom bar (Compose)**

```kotlin
Column(Modifier.fillMaxSize().background(RefColors.pageBg)) {
    Spacer(Modifier.windowInsetsTopHeight(WindowInsets.statusBars))
    TopBar(title = t("home.title", lang))
    Box(Modifier.weight(1f).fillMaxWidth()) { ScreenBody() }
    if (globalTabVisible(route.path, roleIsFamily, hasOwnFooter)) {
        BottomTabBar5(route, onNavigate)   // 56dp band + 88dp eee mascot in unclipped container,
                                            // white surface extending through navigationBarsPadding()
    }
}
```

**iOS root chrome + fixed bottom bar (SwiftUI)**

```swift
VStack(spacing: 0) {
    TopBar(title: L.t("home.title", lang))
    ScrollView { ScreenBody() }
        .scrollBounceBehavior(.basedOnSize)
}
.safeAreaInset(edge: .bottom) {
    if globalTabVisible(path: route.path, roleIsFamily: isFamily, hasOwnDetailFooter: hasFooter) {
        BottomTabBar5(route: route, onNavigate: navigate)  // white background flush through bottom inset
    }
}
```

**Adaptive module grid (both platforms)**

```kotlin
LazyVerticalGrid(columns = GridCells.Adaptive(64.dp), contentPadding = PaddingValues(16.dp),
                 horizontalArrangement = Arrangement.spacedBy(8.dp),
                 verticalArrangement = Arrangement.spacedBy(8.dp)) {
    items(modules) { m -> ModuleBubble(m) }
}
```

```swift
LazyVGrid(columns: [GridItem(.adaptive(minimum: 64), spacing: 8)], spacing: 8) {
    ForEach(modules) { m in ModuleBubble(m) }
}
.padding(.horizontal, 16)
```

**Parameterised detail with own footer**

```kotlin
@Composable fun ProductDetail(stockStatus: StockStatus, onRedeem: () -> Unit) {
    when (stockStatus) {
        StockStatus.Available -> AaPrimaryButton(text = t("redeem.now", lang), onClick = onRedeem)
        else -> DisabledReasonButton(reason = stockStatus.label(lang))
    }
}
```

Never create five separate screens for the five stock states; the same view handles all five from data.

---

## 9. What the reference implementation deliberately does NOT do

- **No network, no real payments, no OTP delivery, no real QR signing, no camera capture, no real WhatsApp or
  phone calls.** All are local simulations labelled 示範/demo, so reviewers can click through entire flows
  offline safely.
- **No hardcoded content copies**: text and demo data come from `fake-data.json` and i18n dictionaries; if
  something looks like a placeholder (`X 位`, `｛顧問名稱｝`), that is a bug to fix, not content to ship.
- **No hidden unlaunched features** (PO-042 role cards etc. stay out of Tools home and formal navigation).
- **Deferred scope stays marked as deferred**: D11 P06 lochia detail and P07 milk-storage capacity are shown
  honestly as deferred, not silently implemented.
- Android on-device rendering was not tested on this MacBook (APK compile + JVM logic checks are verified;
  iOS was verified on the iPhone 17 Dynamic Island simulator).
- Figma audit currently has 18 drift cards, 1 recheck and 24 unbuilt component/overlay cards — those are open
  fidelity gaps, not proof of pixel perfection, and this playbook does not pretend otherwise.

---

## 10. How the next agent should work from this

1. **Read `SHARED-SPEC.md`** for exact per-route requirements and this playbook for intent and method.
2. **Run the reference implementations** (§11) and click through the flows: Home → Discover → course/match
   detail → stepped enrolment → order voucher; helper role quick log → parent `/proto/calendar/helper` →
   小朋友紀錄 (cross-role round trip); Wishes vote/freeze; AI consent → chat → quota modal by tier.
3. **Reuse the tokens and shared components** rather than writing new screens from scratch: `BottomTabBar5`,
   `AimeeeScaffold`/`TopBar`, `AaPrimaryButton`, `PillChip`, `SheetPanel`, `DashedLine`, `QrCanvas`.
4. **Swap fake data for the real API behind the same store interface** (route/state shape stays identical) —
   first read-only models, then mutations with server confirmations, keeping all pure reducers unchanged.
5. **Verify with the same matrix** before calling anything done: logic assertions green, APK/xcodebuild green,
   bottom bar flush to bottom edge, header below Dynamic Island, zero horizontal overflow, zero console errors,
   every route deep-linkable, every CTA meaningful.

---

## 11. Verification commands (currently passing)

**Android — pure Kotlin logic (61 assertions)**

```bash
python3 /Users/blee/src/FigmaReader/reference-ui/android/logic-check/run_logic_check.py
# -> ALL 61 LOGIC ASSERTIONS PASSED
```

**Android — offline APK build**

```bash
cd /Users/blee/src/FigmaReader/reference-ui/android
export ANDROID_HOME=/opt/homebrew/share/android-commandlinetools
export ANDROID_SDK_ROOT=/opt/homebrew/share/android-commandlinetools
/Users/blee/.gradle/wrapper/dists/gradle-8.13-bin/5xuhj0ry160q40clulazy9h7d/gradle-8.13/bin/gradle \
  --offline --no-daemon assembleDebug
# Output: app/build/outputs/apk/debug/app-debug.apk
```

**iOS — pure Foundation logic (58 assertions)**

```bash
cd /Users/blee/src/FigmaReader/reference-ui/ios
swiftc SharedLogic/*.swift Tests/main.swift -o /tmp/refui-ios-logic-tests
/tmp/refui-ios-logic-tests
# -> ALL LOGIC TESTS PASSED: 58 assertions
```

**iOS — generate, build, launch on Dynamic Island simulator and screenshot**

```bash
cd /Users/blee/src/FigmaReader/reference-ui/ios
/opt/homebrew/bin/xcodegen generate
SIM=0DBD8CC8-AC70-40CB-93AB-D59D50D19DFF   # iPhone 17 (Dynamic Island)
xcodebuild -project AimeeeReference.xcodeproj -scheme AimeeeReference \
  -destination "platform=iOS Simulator,id=$SIM" -derivedDataPath "$PWD/build/DerivedData" \
  CODE_SIGNING_ALLOWED=NO build
xcrun simctl boot $SIM
xcrun simctl install $SIM build/DerivedData/Build/Products/Debug-iphonesimulator/AimeeeReference.app
xcrun simctl launch $SIM com.aimeee.refui -route "/proto/home"
xcrun simctl io $SIM screenshot screenshots/home.png
# More routes: /proto/wishes, /proto/me, /proto/calendar/helper?tab=child-records,
# /proto/chat/pick, /proto/vip?tier=svip, /proto/tasks, /proto/matches/mine
xcrun simctl shutdown $SIM
```

Verification gates for every screen: bottom bar flush to bottom edge with no floating gap; header text below
Dynamic Island; no horizontal overflow at 390pt or tablet widths; all CTAs navigate or update state; zero
console errors; every listed route opens by deep link.

---

## 12. Source evidence behind this playbook

- `native-bridge/from-figmareader/master-tokens.json` — measured tokens/shell geometry (Figma node JSON, SVG,
  pixel measurement, delivery-gate rules, live code) with `sourceType` provenance per value.
- `native-bridge/from-figmareader/figma-route-map.json` — route ↔ frame nodeId/slug/pngPath/sha256/scale/
  masterFamily/params/status (never mix the two Figma fileKeys).
- `DERIVED-UX-MANUAL.md` — 13 personas, 14 journeys, 19 contract stories, permission matrix, 169-route
  directory (parallel 中文 + English).
- `native-bridge/from-figmareader/policy-overrides.json` — Figma vs Capacitor/owner truth and
  `needsOwnerDecision` flags.
- Live Capacitor `/proto` route map and i18n dictionaries (read-only reference, no repo edits).
- `reference-ui/SHARED-SPEC.md` — full route-by-route specification this reference implementation follows.
