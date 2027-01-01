# Aimeee Android Reference UI (Jetpack Compose)

Clickable, non-hardcoded **Jetpack Compose reference prototype** for the Aimeee app. Uses **local fake data only** (`data/FakeData.kt` + in-memory `AppStore`), makes **zero network calls**, and traces no absolute x/y screen coordinates.

## Environment

- `compileSdk = 36`, `targetSdk = 36`, `minSdk = 26`, Java 17 (`VERSION_17`), Kotlin `2.2.10`, AGP `8.13.0`.
- Compose BOM `2025.10.00` (maps to Compose `1.9.3`), Material3 `1.4.0`, `activity-compose:1.10.1`, `core-ktx:1.16.0` (forced via `resolutionStrategy` to match cached AARs), `lifecycle-runtime-ktx:2.9.4`.
- `local.properties` points `sdk.dir` to `/opt/homebrew/share/android-commandlinetools`.
- `gradle.properties` sets `kotlin.compiler.execution.strategy=in-process` so no Kotlin compiler daemon lingers.

## Offline APK build (exact command)

```bash
cd /Users/blee/src/FigmaReader/reference-ui/android
export ANDROID_HOME=/opt/homebrew/share/android-commandlinetools
export ANDROID_SDK_ROOT=/opt/homebrew/share/android-commandlinetools
/Users/blee/.gradle/wrapper/dists/gradle-8.13-bin/5xuhj0ry160q40clulazy9h7d/gradle-8.13/bin/gradle \
  --offline --no-daemon assembleDebug
```

Output APK: `app/build/outputs/apk/debug/app-debug.apk`

## Pure JVM logic test (no Android imports, no JUnit needed)

`nav/Router.kt` and `state/PureLogic.kt` (plus `data/FakeData.kt`) are pure Kotlin with zero Android/Compose imports.

One-command runner (finds cached Kotlin 2.2.10 compiler + stdlib + coroutines + `annotations` jars, compiles to `/tmp/refui-kt-logic-classes`, runs assertions):

```bash
python3 /Users/blee/src/FigmaReader/reference-ui/android/logic-check/run_logic_check.py
```

Or invoke manually:

```python3
import pathlib, subprocess
gh = pathlib.Path.home() / '.gradle/caches'
jars = [
    list(gh.glob('**/kotlin-compiler-embeddable-2.2.10.jar'))[0],
    list(gh.glob('**/kotlin-stdlib-2.2.10.jar'))[0],
    sorted(gh.glob('**/kotlinx-coroutines-core-jvm-1.9.0.jar'))[-1],
]
ann = sorted((gh / 'modules-2/files-2.1/org.jetbrains/annotations/23.0.0').glob('*/annotations-23.0.0.jar'))[0]
cp = ':'.join(str(j) for j in jars + [ann])
out = pathlib.Path('/tmp/refui-kt-logic-classes'); out.mkdir(exist_ok=True)
base = pathlib.Path('/Users/blee/src/FigmaReader/reference-ui/android/app/src/main/java/com/aimeee/refui')
files = [base/'data/FakeData.kt', base/'nav/Router.kt', base/'state/PureLogic.kt',
         pathlib.Path('/Users/blee/src/FigmaReader/reference-ui/android/logic-check/LogicCheckMain.kt')]
subprocess.run(['java', '-cp', cp, 'org.jetbrains.kotlin.cli.jvm.K2JVMCompiler', '-no-stdlib', '-no-reflect',
                '-classpath', f'{jars[1]}:{ann}', '-d', str(out)] + [str(p) for p in files], check=True)
subprocess.run(['java', '-cp', f'{out}:{jars[1]}:{ann}', 'LogicCheckMainKt'], check=True)
```

## Architecture

```
app/src/main/java/com/aimeee/refui/
├── MainActivity.kt              # ComponentActivity + setContent, intent extras (route, role), RouteHost, ToastHost
├── data/FakeData.kt             # Pre-supplied typed fake data (untouched)
├── nav/Router.kt                # Pure Kotlin: NavEntry/query parser, activeFor, globalTabVisible, back-stack reducer
├── state/
│   ├── PureLogic.kt             # Pure vote/freeze-order, wish add, day progress, baby-log reducers + RedeemResult
│   └── Store.kt                 # AppStore: mutableStateOf fields wrapping FakeData copies, resetAll(), toast
├── i18n/Strings.kt              # Lang (zhHK / en), t(key, lang) dictionary; helper default EN, parent default zh-HK
├── ui/
│   ├── Theme.kt                 # ALL hex colours (RefColors + STATUS_LOOK), aaCtaBrush, radii, RefType scale (11..34 only)
│   ├── Assets.kt                # Safe R.drawable stem mapping + districtLabel + avatarTint
│   └── components/SharedUi.kt   # AimeeeScaffold, BottomTabBar5, TopBar, Txt, SectionCard, PillChip, SegmentedPills,
│                                # SheetOverlay, CenterOverlay, AaPrimaryButton, QrCanvas, DashedDivider, TabIcon
└── screens/                     # One parameterised view per master family, state via route params + store
    ├── HomeScreens.kt           # Home, Search, Notifications, GenericLanding
    ├── DirectoryScreen.kt       # /proto/hub grouped routes + 6-role switcher + lang + tier + consent reset + reset data
    ├── DiscoveryScreens.kt      # Courses (org/course/activity + district filter), 1:1583 course detail, org, compare,
    │                            # activities (4 working filter sheets), play detail, matches (+sort/holiday sheets),
    │                            # match detail (open/ended), schools (stage/district/校網 prerequisite), school detail
    ├── EnrollOrderScreens.kt    # Shared stepped Enroll (items -> participants -> pay -> done), order QR voucher + preview,
    │                            # my matches tabs, certificate list + claim detail
    ├── WishesScreens.kt         # 2-mode hub, Canvas STATUS_LOOK donut (16dp stroke, building segment conditional),
    │                            # frozen-order repeat votes, 90×52 2-line vote pill, draft-preserving form + Thanks card
    ├── MeScreens.kt             # Me master (warm band, 80 avatar + 邀請家人, family strip, completion card, tier panel,
    │                            # 11-row dashed menu incl 核銷 round-two toast & 登出 confirm, report/contact banners),
    │                            # profile, settings, notifications, privacy (export + delete state machine), language,
    │                            # favorites, family members, family invite, friend invite + records, documents,
    │                            # child list / add-edit form / 3-tab detail, strength report, contact, about, account area
    ├── TasksScreens.kt          # Task market, my packs, pack landing (r8 age holder, outcomesHeading null hidden, day ladder),
    │                            # day detail (script, steps, reactions -> responses, 孩子還不想做？ expand, refusal null-guard),
    │                            # day completion (n/7 bar + dynamic 開始第 n+1 天)
    ├── ToolsAndStarsScreens.kt  # Star wallet (null 未開始 preview, 2×3 grid, check-in), records, shop, product detail
    │                            # (5 stockStatus preview chips + redeem confirm + real deduction), 2-card AI tools hub,
    │                            # child rewards (parent confirm awards only, gift exchange real balance), bank (parent
    │                            # confirm checkbox required before adding entry)
    ├── ChatAndVipScreens.kt     # Advisor picker, chat (explicit unticked privacy consent sheet, friend pill, suggestions,
    │                            # canned Cantonese reply + tappable card, thumbs-up/down feedback sheet, quota upsell modal
    │                            # with real advisor name + SSVIP unlimited guard), VIP 3×2 parameterised plans + table
    ├── CalendarScreens.kt       # Jan 2027 month grid (offset 4 computed via Calendar), event sheets, add event;
    │                            # /proto/calendar/helper 4 inner tabs with persistent global TabBar (activeFor none),
    │                            # week board with persistent joined, leave chat + 2 management sheets, chores, shared babyLogs
    ├── ParentingScreens.kt      # Parenting stage hub, pregnancy home, vomit CRUD (7-day bars, default 中等, danger #C83F55
    │                            # delete confirm), baby-log 4 TrackSheets writing shared babyLogs, timeline, vaccines,
    │                            # shared template for kicks/prep/todo/notices/milestones/mum-log/food/pregcal
    └── RoleScreens.kt           # ModeShell landings for helper (EN default + range chips + Done ticks), helper quick log
                                 # (8 tiles + 1-tap 睇家長視角 cross-role round trip), nanny, grandparent (+4sp scale token),
                                 # driver, staff (code 4821 lookup -> 確認核銷 -> voucherState=used), sign-in (unticked consent)
```

### Golden chrome notes

- Top chrome sits below a non-scrolling `statusBarsPadding()` / `windowInsetsTopHeight(statusBars)` spacer, so headers and scrolled content never draw over status icons or camera cutout.
- Bottom bar is a non-shrinking child of root `Column`, white surface extending through `navigationBarsPadding()` so there is zero cream gap and zero bounce/float. Content area is `Box(Modifier.weight(1f))`.
- `BottomTabBar5`: 56dp bar band inside an 88dp-tall unclipped container; 88×88 `eee_fab` mascot sits at `TopCenter` (protruding 32dp above bar top), clickable across its full 88dp bounds → `/proto/chat/pick`. Mascot + white bar wrapper bottom is flush above the white navigation-bar inset extension.
- `Router.globalTabVisible(path, roleIsFamily, hasOwnDetailFooter)` implements exact `EXCLUDED` prefixes (`/proto/chat` & `/proto/chat/*`, `/proto/helper`, `/proto/staff`, `/proto/invite`, `/proto/test`, etc.), path segments `enroll/checkout/pay/done`, non-family role mode, and screens drawing their own `ownFooter` (`DetailFooter`).

### Intent extras (for optional emulator smoke on another machine)

```bash
adb shell am start -n com.aimeee.refui/.MainActivity --es route /proto/wishes
adb shell am start -n com.aimeee.refui/.MainActivity --es role helper --es route /proto/helper/log
```

This MacBook has no emulator binary installed; APK compilation and JVM logic checks are verified locally, on-device rendering was not run here.
