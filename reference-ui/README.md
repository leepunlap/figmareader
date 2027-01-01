# Aimeee Native Reference UI (Android + iOS + HTML)

Fake-data-driven, non-hardcoded reference implementations of Aimeee's native UI/UX — built from measured Figma
intent and Capacitor/owner rulings. **No network calls.** Everything runs offline with local demo data.

## Start here

1. **[`UX-PLAYBOOK.md`](UX-PLAYBOOK.md)** — the documented design understanding for the next agent:
   product intent, the 17 UX domains, visual psychology & UX methodology, native framework choice and limits,
   design tokens, architecture, the 12 golden implementation rules, copy-paste patterns and verification recipes.
2. **[`SHARED-SPEC.md`](SHARED-SPEC.md)** — the full route-by-route specification: golden chrome rules
   (Dynamic Island safety + fixed bottom bar), token values, state-store rules and every route/template.
3. Per-stack guides and verified checks:
   - **Android (Jetpack Compose)**: [`android/README.md`](android/README.md)
     - Pure Kotlin logic: `python3 reference-ui/android/logic-check/run_logic_check.py` → **61 assertions pass**
     - Offline APK: `gradle --offline --no-daemon assembleDebug` → `app/build/outputs/apk/debug/app-debug.apk`
   - **iOS (SwiftUI)**: [`ios/README.md`](ios/README.md)
     - Pure Foundation logic: `swiftc SharedLogic/*.swift Tests/main.swift -o /tmp/refui-ios-logic-tests && /tmp/refui-ios-logic-tests` → **58 assertions pass**
     - `xcodegen generate` + `xcodebuild` → **BUILD SUCCEEDED**, Dynamic Island simulator screenshots in `ios/screenshots/`
   - **HTML walkthrough**: [`html/README.md`](html/README.md)

## What this is and is not

- **Is**: a learning/reference implementation showing navigation, state machines, design tokens and responsive,
  non-hardcoded native layouts for all major Aimeee flows (home, discovery, enrolment, orders, helper board,
  wishes, AI advisor, VIP/stars, Me, parenting, role shells).
- **Is not**: production code. No live API, payments, OTP delivery, camera, real QR signing or phone calls —
  those are explicitly labelled local simulations.
