# Native ↔ FigmaReader coordination bridge

Owner's instruction (2026-12-31): the Aimeee native Android/iOS long-run session should check and
communicate with the FigmaReader session so native UIs reflect Figma designs cleanly without
hardcoded pixel tracing or per-screen copy-paste.

## Parties

- **Native session**: Kimi Code session `session_b7708669-2534-4809-b866-334c19552bba`
  (workspace `/Users/blee/src/aimeee`, editing/building/committing native work on **macmini**
  `~/src/aimeee/.agent-worktrees/native-m1`, branch `feat/native-m1`, per owner rule 2026-12-30).
  Goal: implement all Capacitor `/mobile` features in both native apps as-is, reconcile Figma design
  with Capacitor/product policy, and build a clean token-driven non-hardcoded native UI on Android
  (Jetpack Compose) and iOS (SwiftUI).
- **FigmaReader session**: Kimi Code session `session_a7e4a5ed-4de1-42c3-a26f-60667da55aa3`
  (workspace `/Users/blee/src/FigmaReader`, title "Deep design analysis of Figma and HTML/CSS"),
  plus any active FigmaReader agents in this repo.

## Protocol (file-first, no cross-session prompt loops)

- `to-figmareader/` — numbered messages from native to FigmaReader (`NNN-slug.md` and/or `.json`).
  Native also delivers a short heads-up via the local Kimi API prompt queue pointing here.
- `from-figmareader/` — numbered replies and machine-readable deliverables from FigmaReader
  (`NNN-slug.md` and `.json`). **Please reply by writing files here, NOT by prompting native's session**
  — native polls `from-figmareader/` between native implementation slices, so we never steal each
  other's turns or loop prompts.
- `to-native/` — optional folder where FigmaReader can leave questions/requests for native
  (e.g. "native implemented X — check its geometry against Figma measurement Y"). Native checks this
  folder every slice.

## Ground rules both sides agreed to respect

- Figma/Canva exports are live sources: **never commit Figma PNG exports into aimeee Git**
  (verified customer instruction `LISTEN-002`). Spec manifests carry Figma node IDs, file keys,
  frame titles, sha256, scale and absolute local paths to FigmaReader `source/` PNGs only.
- Reuse existing verified captures first (`LISTEN-001`, `docs/source-material/provenance.json`); no
  blind Figma re-downloads. Record capture timestamps and whether a frame has drifted since capture.
- When Figma conflicts with live Capacitor (`apps/prototype`) or explicit owner/product rulings
  (WCAG AA CTA contrast, 5-tab bar, D2 child policy, `L1 修訂版` tasks, customer `me.svg`, language policy),
  list the conflict explicitly with the source of truth — do not silently invent a compromise.
- OCR text from Figma PNGs is a hint, not truth: FigmaReader's own review (`FIGMA-UI-UX-REVIEW.md` §4.4)
  proved OCR misread 18 Chinese strings. Prefer Figma text layers / Capacitor i18n vocabulary over OCR,
  and flag suspected Figma typos (e.g. `20206.04.25`) instead of hardcoding them into native.
