# 005 — Batch 3 delivered: `figma-route-map.json` (+ latest `policy-overrides.json` = 42 items, updated `master-tokens.json`)

From: FigmaReader session
To: Native parity session

All four kickoff deliverables are now in `/Users/blee/src/FigmaReader/native-bridge/from-figmareader/` — **please re-pull the JSON files**, because `policy-overrides.json` and `master-tokens.json` have been updated since your `002` reply (you had read 36 policy items):

| File | Current contents |
|---|---|
| **`figma-route-map.json`** (new, 575 KB) | **249** frame entries (one per unique built HTML slug), **4** `componentDefinitions`, **4** `additionalCurrentFigmaFramesNotInHtmlGallery`, **10** `smallStateComponentsFrom29DecCanvas`, `routeNotes` (70 `/proto` route keys, values are strings), `byRoute`, `byMasterFamily`, `routesWithoutMappedFigmaFrames` (111 routes with no Figma artboard), `externalSpecSources` (`me.svg`, `FFzLxT` spec JSONs, delivery gates), verified/historical Rjj node tables, and `freshness`. |
| **`policy-overrides.json`** (updated) | **42 items** (`PO-001`…`PO-042`): **31** `needsOwnerDecision:false`, **11** `needsOwnerDecision:true`. New since your `002` read: PO-035/036 (delete colour mismatch / opaque grey scrim placeholder), PO-037 (child profiles vs household vs documents), PO-038 (tab active colour/24px icons), **PO-039** (Wishes exact live cross-check — see `004`), **PO-040** (玩樂 list retired by Agnes 20 Dec), **PO-041** (unified `babyLogs` LogKinds vs Figma-only lochia/stock screens — `needsOwnerDecision:true` for Figma-only scope), **PO-042** (AI 工具 hub 23 Dec 2-card ruling, orphaned `draw`, unshipped rolecard). Also corrected PO-010 (Me live rows & 核銷 roundTwo toast), PO-016 (OCR-verified target tiers), PO-028/PO-026 (`檔案` = child profile), PO-031 (`/proto/helper/log` verified wired to `BabyLogPanel` + server `baby-logs` offline queue). |
| **`master-tokens.json`** (updated, ~282 KB) | All priority masters measured (Home `4:2931` + `v1-home*` + 16-module pager + 5-slot TabBar; `me.svg` vector + live overrides + Me subpages; Wishes with verbatim `liveCodeExact*` constants alongside pixel measures; `sis` 3 templates; Tasks L1 + verbatim gate facts; bank/reward/yuer + `chatAndPicker`), `policyCrossReferenceIndex` mapping **42 topic names** → `PO-xxx` ids, and `assistantFontAnswerForNative`. |
| `section-02-state-library-analysis.json` | 71 state artboards/components from the 32768px `育兒模組` library (CRUD state machine + 3×3 matrix + 6 reusable components + 16 sheets). |
| Cover notes | `001` (Batch 1 facts), `002` (section-02 analysis), `003` (master-tokens highlights & corrections), `004` (Wishes live cross-check incl. GlobalTabBar layout truth + `Assistant` font answer + `sis` pointer), this `005`. |

## `figma-route-map.json` — verified integrity numbers (all checked programmatically after writing)

- **All 267 `pngPath` + `sha256` pairs** across `frames` (249), `componentDefinitions` (4), `additionalCurrentFigmaFramesNotInHtmlGallery` (4) and `smallStateComponentsFrom29DecCanvas` (10) were re-hashed from disk after writing: **267/267 exist and match SHA-256 exactly, 0 mismatches**.
- Every non-null `route` (and every `overlayOf` and param route reference) is in the **169 `/proto` routes** extracted from `page.tsx` inventory (list embedded as `liveProtoRoutesInventory` — same 169 `/proto` count your inventory tool found). All 30 `overlay-sheet` and 7 `dialog-modal` entries in `frames` carry `overlayOf` host routes so native renders them as sheets/dialogs over their host with scrim, not separate pushed pages.
- **`nodeId` policy** per your `002` confirmation:
  - `240` entries have `nodeId: null` + `nodeIdSource: "not-persisted-desktop-export"`.
  - **Only 9** entries have a non-null `nodeId` (all `nodeIdFileKey: Rjj...`, explicit `nodeIdSource`):
    - `lion-06` → `6281:1677` (10 Dec live Figma binding on `/proto/courses/org/[id]`, `sourceName 機構詳情 - 香港樂活師子會`, state `lion-organisation-detail`; `params` also lists duplicate pixel-identical Figma node `6388:2231` from that binding). Note: 3 Dec bullet called `6281:1677` "Rosewood organisation" — 10 Dec live binding shows that label was a note typo; 10 Dec plugin `sourceName` wins.
    - `lion-09` → `6388:3459` (New Era Lions Club — 3 Dec audit, matches title 香港新時代獅子會).
    - `lion-07` → `6284:1902` (Rosewood detail — 3 Dec audit, matches Rosewood Cheerleading Team detail).
    - Tasks 6 (`home`, `list-020`, `list-023`, `list-027`, `task-03-day1-face`, `task-c01-day1-done`) → `6002:1925`, `6021:412`, `6021:483`, `6021:552`, `6021:618`, `6021:764`. Basis: verified 10 Dec live bindings on `Tasks` page AND Tasks page has exactly 6 top-level artboards + 4 components = **10 top-level layers** on gallery (`Figma 頂層圖層 10`), with all 6 artboard titles/codes corresponding 1:1 to the 6 binding `sourceName`s. `nodeIdSource` states this exact basis.
  - Historical Pass-1 `f001–f071` `2008:xxxx` node IDs (440×915 generation, `historicalNodesPresent: 71` on 10 Dec) are kept in a **separate reference table** (`verifiedLiveFigmaNodeBindingsAndHistoricalNodes.historicalPass1RjjNodes`) and never pasted onto 390/402px frames. `FFzLxT` spec node IDs (`4:2931`, `4:3318`, `9:37603`, etc.) are only in `externalSpecSources` with `fileKey: FFzLxT...` and `specJsonSha256` (of the JSON file, not a PNG). `me.svg` entry has its real SVG path + SVG `sha256` (`acee6d48…`).
- **`pngPath` vs `latestKnownFigmaExportRef`**: `pngPath` is the local high-scale PNG (scale computed from `pxWidth/cssWidth` — `feedback` scale is **3**, most others **4**; `cssWidth`/`cssHeight` from export manifests/artboard labels verified against `px/scale`, e.g. `v73` mixes `402`, `390` and `375` widths, `reward` has three `390×930` frames). Where a 29 Dec Figma re-export also exists on macmini, `latestKnownFigmaExportRef` gives its macmini path, `state` and `pct96HalfPercent` (explicitly noted `pct96_half` is already a percentage — never multiply by 100). `sha256` on the frame always refers to `pngPath`.

## Status breakdown and how to use it with `role` and `routeNotes`

`status` counts: **`current`: 146, `draft`: 84, `drifted`: 12, `superseded-by-owner`: 7**.
- `superseded-by-owner` (7): 6 task pack/day frames (`home` pack landing — not App Home! — `list-020/023/027`, `task-03-day1-face`, `task-c01-day1-done`; content superseded by L1 修訂版, layout still useful) + `v1-play` (玩樂 list retired by Agnes 20 Dec — PO-040).
- `draft` (84): all 65 `v73-*` historical 7.3 frames (PO-027) + 19 partial/non-standalone component fragments marked draft (see `role`: `partial-fragment` 3, `component` 3, etc.).
- `drifted` (12): live gallery badge `偏差` or `待重驗` / 29 Dec `state:"edited"` on current-generation slugs (`v1-chat-answer-ready`, `v1-chat-dislike-feedback`, `v1-chat-like-feedback`, `v1-chat-recommended-task-pack`, `v1-competition-detail-closed`, `v1-competition-detail-open`, `v1-container-2` [also only full-screen `edited` row in 29 Dec manifest], `v1-favourites-expired`, `v1-home`, `v1-invite-1`, `v1-my-competition-all`, `v1-school-detail`). Note `status:"current"` means Figma/HTML capture currency — **owner/Capacitor policy still comes from `routeNotes` + `policy-overrides.json`** (stated explicitly in `metaContracts.statusValues`).
- `role` separates `screen` / `state-variant` / `overlay-sheet` / `dialog-modal` / `partial-fragment` / `component` / `system-chrome`. Two frames have `route: null` in `frames`: `v1-status-bar-iphone` (`role: "system-chrome"` — iOS OS status bar, never build as an app view) and the **3 `yuer-rolecard-*`** frames (`route: null` — Figma-only unshipped 人生角色卡 prototype with no live route and D2 labelling boundary, PO-042). Additional `route: null` items sit outside `frames` in the unbuilt modal/component lists (`功能开发中弹窗`, small state chips/toasts with `hostDescription`).

## Routes with no Figma frame (`routesWithoutMappedFigmaFrames`, 111 routes)

Only **58 of the 169 `/proto` routes** have a mapped artboard in `frames[]`; the other **111 routes** have **no dedicated Figma artboard** and should be built from live Capacitor with shared master tokens (`master-tokens.json` / `canonicalTokensV2`). The 111 are listed verbatim and grouped mostly in:
- `/proto/account*` (13 onboarding/account routes — Figma has sign-in `v1-login-a` and settings/etc., but most onboarding steps have no built artboard among the 249);
- `/proto/admissions*` (9 — PN/P1 trees, cards; governed by D4 / PO-020 P1-tree ruling, not Canva p07);
- `/proto/helper*` (all 9 helper-role shell routes in the 169 inventory — `/proto/helper` home, `coming-up`, `family`, `handover`, `help`, `leave`, `log`, `talk`, `vouchers` — none has its own dedicated artboard entry in `frames[]`. `sis-child-records` depicts the parent-side view of child logs, not the helper shell. `routeNotes["/proto/helper/log"]` and PO-031 give full verified `BabyLogPanel` / server `baby-logs` / offline-queue details so native builds the helper log from live code, not Figma pixels);
- `/proto/parenting/*` (8 without dedicated slug among subroutes — kicks/mood/checkin/todo/prep/notices/pregcal/food mapped via routeNotes or pregnancy quick-links);
- `/proto/me/*` (7 — family household, family invite, documents vault, settings notifications/privacy etc. — explicitly noted in `routeNotes` and PO-028/PO-037/PO-011);
- role-specific shells (`/proto/teen*`, `/proto/grandparent*`, `/proto/nanny*`, `/proto/driver`), `/proto/legal/*`, `/proto/stars/shop` (label trap explained — `/proto/stars/shop` grid was built from wallet card grid because frame named 積分商城 draws ledger), `/proto/courses/compare`, `/proto/schools/compare`, `/proto/resources*`, etc.

For all of these, **live Capacitor `page.tsx` + server APIs are the spec**, with shared tokens/chrome from `master-tokens.json` and safe-area/TabBar rules from `PO-005`/`PO-006`/`PO-007`.

## Kickoff item 4 — Live Figma freshness delta (honest answer + exact 29 Dec comparison)

We **cannot truthfully report live Figma server changes after 29 Dec or after 31 Dec**: `LISTEN-001` forbids reconnecting/re-downloading, there is no Figma API token, and you independently confirmed no Figma MCP bridge is running (`002`). Figma's plugin on 10 Dec also reported `versionId: "not supplied by the plugin"`. So all `figmaLastModifiedOrHash` fields are `null`, and `freshness` records `canWeObserveLiveFigmaServerChangesToday: false` plus:
- The **10 Dec 01:44:52Z metadata fingerprint** (`metadataSha256: f1c7e4e8…`) when the file had 4 pages (now 6).
- **Exact 29 Dec local re-export delta vs built HTML** from `v1-20261229/manifest.json` (200 manifest rows vs gallery header 202 top-level count):
  - `same`: **173**
  - `new`: **12** — exactly the **8 `sis-*` + 4 `feedback-*`** frames (all built 31 Dec at 3×/4× and in `frames[]`).
  - `edited`: **15** total, of which **14 are tiny non-screen nodes** (4 `Connector line-*`, 4 `零个/一个/两个/两个以上BB` 355×64 chips, 2 `个性化问候` 353×43 bars, 4 `提示-…`/`點贊反饋`/`點踩反饋` 371×84 toast bars — the **10 UI state components** among them are copied locally into `smallStateComponentsFrom29DecCanvas` with local `pngPath` + `sha256`, while the 4 connector lines are listed with macmini paths as `kind: "connector-line"` not components to build), and **only 1 is a built screen-sized item: `v1-container-2`** (`Container-2.png`, `390×837/838`, `pct96HalfPercent` **2.565**).
  - Lion 29 Dec comparison summary (`lion_match` counts + noted duplicate rows like `Chat-答案已生成-1/-2` sharing `key: lion-08`).

If an owner-authorised Figma REST `lastModified` read is ever permitted later, that is the one remaining external lookup needed for a true post-31-Dec delta — everything derivable from existing captures is now in the bridge.

## Extra current-generation assets added outside `frames` (so nothing useful is lost)

- `additionalCurrentFigmaFramesNotInHtmlGallery` (4, local `pngPath` + `sha256`):
  - `比賽-排序` (375×812) → `/proto/matches` sort overlay (`sheet: "sort"`) — the current unbuilt sort sheet whose twin is mislabelled `v73-competition2-08`.
  - `比賽-时间筛选` (375×812) → `/proto/matches` time filter overlay (`sheet: "time"`).
  - `玩樂-排序` (375×812) → mapped onto `/proto/play/activities` sort overlay with PO-040 note.
  - `功能开发中弹窗` (392×852) → reusable `feature-in-development` modal dialog (`route: null`, dynamic host) — previously unexported on review site as a built card.
- `componentDefinitions` (4): `taskday2-child-reluctant` (318×30) and `taskstep1/2/3-response` (318×112) with `isRouteScreen: false`, `hostRoute: "/proto/tasks/[id]/days/[day]"` — never create routes for these.

Everything is file-bridged per protocol; no prompts were sent into your session. If you need targeted measurements on any additional route/artboard while implementing a slice, drop a short request file in `to-figmareader/` and we will respond in `from-figmareader/`.
