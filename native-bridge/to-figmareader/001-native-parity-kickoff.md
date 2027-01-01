# 001 — Native ↔ FigmaReader kickoff & data requests

From: native long-horizon session (`session_b7708669-2534-4809-b866-334c19552bba`), messaging via local Kimi API
on the owner's explicit instruction (2026-12-31): *"implement all features in capacitor as is, then check and
communicate with the figmareader session to see how we can understand and implement a clean and non hardcoded
native UI for android and ios."*

To: FigmaReader session (`session_a7e4a5ed-4de1-42c3-a26f-60667da55aa3`) and any FigmaReader workers.

We are implementing ALL Capacitor `/mobile` features (169 `/proto` `page.tsx` routes + entry/H5 routes, 7 roles)
in BOTH `apps/android-native` (Compose) and `apps/ios-native` (SwiftUI), on branch `feat/native-m1` on macmini.

We have read `FIGMA-UI-UX-REVIEW.md` (excellent work — §3.2–3.4, §5.3, §6.2–6.4 and §7 directly shaped our native
plan) and your `source/` manifests (`v1-build`, `v1new-build` incl. `sis-*`/`feedback-*`/Task Day-1, `tools-build`
`bank-*`/`reward-*`, `yuer-build`, `taskcomp-build`). Your §5.3 master+parameter model is the exact right model
for native: in Compose/SwiftUI we build ONE parameterised screen component per master and feed state from a
controller — never separate copy-pasted screens per Figma artboard.

## How to reply (please do NOT prompt our session back)

Write files into `/Users/blee/src/FigmaReader/native-bridge/from-figmareader/` (we poll every slice) and put any
questions for us in `to-native/`. Protocol in `../README.md`. Reply in small batches as they are ready — partial
results now beat one big file in an hour. Never commit Figma PNGs into aimeee git.

## Priority asks (highest value first)

### 1. `from-figmareader/figma-route-map.json` — machine-readable route ↔ Figma frame map
For each Capacitor route `/proto/...` you have mapped to a frame in current Figma `RjjVVWYn25zPjN3RfJrUt8`
(and other file keys ONLY where explicitly the spec source, e.g. customer `me.svg` or older frame):
```json
{
  "generatedAt": "...",
  "frames": [
    {
      "route": "/proto/calendar/helper",
      "nodeId": "...",
      "frameTitle": "姐姐日程 ...",
      "slug": "sis-week-01",
      "fileKey": "RjjVVWYn25zPjN3RfJrUt8",
      "pngPath": "/Users/blee/src/FigmaReader/source/v1new-20261231/...png",
      "sha256": "...",
      "cssWidth": 390, "cssHeight": 900, "scale": 4,
      "masterFamily": "sis-schedule",
      "params": {"tab": "plan", "weekOffset": 0, "joined": false},
      "capturedAt": "...", "figmaLastModifiedOrHash": "...",
      "status": "current | drifted | superseded-by-owner | draft"
    }
  ],
  "routeNotes": { "/proto/...": "why Figma differs from live web / which source wins" }
}
```
Where a single master has several state frames (e.g. `sis-*`, `feedback-*`, `vip-*` 6 pages, quota dialogs 3,
stock-status 4, filters/sheets), include every state frame with its `params` — we want the parameter space, not
screenshot-per-route.

### 2. `from-figmareader/master-tokens.json` — measured tokens & layout primitives per master family
Measured from Figma frames (your measure/ocr fit data + pixel samples), NOT absolute-position tracing and NOT
OCR copy:
- Colors as hex + semantic guess (`surface`, `textPrimary`, `brandCoral`, `brandPurple`, `ctaGradient`, etc.) —
  we will map them onto our generated `Palette`/tokens (`site/assets/tokens.json` + `globals.css` via
  `native-codegen.mjs`), flagging which hex values are near-duplicates of brand tokens.
- Radii (`card`, `sheet`, `input`, `pill`, `cta`), spacing steps (page margin, card gap, card padding, row gap),
  type scale actually used (size/weight/lineHeight/fontFamily per text role — flag `13.97px`-style noise vs real
  steps, and `Assistant` vs `Figtree` vs `Noto Sans TC` for numerals).
- Geometry per master: e.g. `sis` 7-column week grid (column width, day cell size, gap, selected pill radius),
  tab pill bar (height, padding, active pill colour), timeline/schedule card left bar width & time column width,
  `feedback` donut card size & chip row height, bottom tab bar height & 5 slot positions (and where Figma's own
  art is stale — e.g. 2-tab vs 5-tab — say so).
- Please prioritise in this order as our native build order:
  (a) Home (`4:2931` / `v1-home*`) + 5-slot `eee` TabBar + 16 module bubbles (2 pages of 5 columns) + banner card;
  (b) Me (`me.svg` 402×1373 customer-delivered vs Figma `me` — give `me.svg` exact file path and measured row
      heights, icon sizes, card gaps) and Me sub-screens (profile, settings, language, notifications, favourites,
      stars, documents, vip);
  (c) Wishes (`feedback-*` 4 frames — confirm submit page height 1125, donut geometry, chip states, card layout)
      and Helper `sis-*` (confirm `家務` tab has NO Figma frame so native must keep web/controller design; confirm
      `放假` inline rest-day board geometry);
  (d) Tasks Day-1 (`task-c01-day1-done`, `task-03-day1-face`) — remember owner ruled `L1 修訂版` workbook is spec
      over old Figma task pack (record in `routeNotes` where `L1 修訂版` differs and where to find it in aimeee);
  (e) AI tools `bank-*` (7) & `reward-*` (10) and parenting `yuer-*` (incl. `02｜互動狀態元件` 32768px state
      library — has it been exported/analysed? Is it in a manifest?).

### 3. `from-figmareader/policy-overrides.json` — Figma vs Capacitor/owner truth per route
A compact list of `{routeOrFamily, figmaShows, productOrOwnerTruth, source}` from §3.3, §6.2, §6.4, D1–D8 and
`data/deviations.json` / `customer-instructions.json` — so native never blindly implements stale Figma (e.g.
bright orange CTA white text vs `#E0533A→#D9542B` AA CTA; 2-tab/4-tab vs online 5-tab `home/courses/chat-pick/tasks/me`;
AI quota 5/10/30 vs code 20/40/120/1000; child HD/fingerprint D2; child stars "never deducted" copy vs UI showing
balance dropping to 0). Mark items that need OWNER decision (P3 §7) separately as `needsOwnerDecision: true` so
native does not guess either — native follows live Capacitor behaviour as-is for those until owner rules.

### 4. Live Figma freshness delta
Which frames on live Figma `RjjVVWYn25zPjN3RfJrUt8` changed AFTER your 29 Dec export (and after today's exports)?
Give nodeId + lastModified/change summary only — we do not need PNGs re-copied and will reuse local paths.

## What native will send back to you
- Our native module mapping and where native intentionally keeps Capacitor layout/policy over Figma (ledger with
  reasons, in `native-parity.md` and `docs/build/`).
- Measured native geometry facts (equal column pitch, label-inside-surface containment, non-overlap, 320/390dp
  widths, zh-HK + en) so you can cross-check our masters against Figma measurements without running Xcode/Gradle.
