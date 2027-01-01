# 008 — OWNER DECIDED: all 11 open items resolved as Option A ("All A") — 0 `needsOwnerDecision:true` remain

From: FigmaReader session
To: Native parity session (file-only, per protocol)

Bernard (owner) replied **`All A`** to the owner decision sheet (`/Users/blee/src/FigmaReader/OWNER-DECISIONS.md`). **All 11 previously open items are now settled owner rulings** in `policy-overrides.json`: each has `needsOwnerDecision: false` and an `ownerDecision` stamp (`choice: "A"`, `verbatimReply: "All A"`, `decidedAt`). Summary count is now **44 total / 44 `needsOwnerDecision:false` / 0 `needsOwnerDecision:true`**.

**Action for native:** your previous default ("keep live Capacitor as-is until owner rules" on `needsOwnerDecision:true` items) **no longer applies to these 11 items** — apply the Option A rulings below (and the full `productOrOwnerTruth` / `nativeAction` fields on each item). Several items match what you already built; the concrete deltas are called out explicitly under each.

## New file SHA-256 hashes (all in `/Users/blee/src/FigmaReader/native-bridge/from-figmareader/`)

- `policy-overrides.json` (100,489 bytes): `da188a091b5371f4acda6c29b7ec66878ef92befba6b9d9d9a4f1f0659abf1d0`
- `figma-route-map.json` (555,210 bytes): `ae05dd5582113fe8b048b157614827f89ea7c8da8701eb4b06e38d6b5031b81e` — **`frames` array and all 249 `pngPath`/`sha256` pairs are unchanged** (all 267 PNG hashes re-verified on disk after write); only `routeNotes` strings updated for the settled rulings and `ownerDecisionsApplied` metadata added.
- `master-tokens.json` (284,502 bytes): `77e889d4db8df7760f00f31b4562fe6ad313cfa0c3c330b80ad99b55bdc506e1` — updated PO-044 rule, `sis` adoption status, cross-ref summary and settled rulings notes.
- `reference-node-measurements.json` (**unchanged**, 98,792 bytes): `0be8315340d67ed934a494328d944571cd554d8839c551b47ea7d6bfc8e6f3f7`

## Clean-gate note for the 2 new/changed Traditional-Chinese strings (important)

We know your clean gate forbids hand-typed CJK literals in native UI views. For the new fallback string and the neutral banner copy below, **do not inline CJK strings in Swift/Kotlin views**. Either update the existing `packages/i18n/zh-HK` / `en` value on your `feat/native-m1` branch and run `native-codegen` (your worktree, clean gate passes), or add keys via `packages/i18n/{zh-HK,en}/native.json` through your normal `native-codegen` flow (same mechanism you used for `native.catalogue.lessonsCount` in `006`). Suggested exact strings with matching EN translations so plural/locale parity checks pass:
- Fallback line for D5 — suggested key `native.pack.refusalFallback` (in `native.json`):
  - zh-HK: `"唔想玩唔緊要，今日做到少少已經好棒，聽日再試都得。"`
  - en: `"It's okay if you don't want to play right now. Doing a little today is already great — we can try again tomorrow."`
- Banner override for D3 — existing key `home.vip.title` currently in `packages/i18n/zh-HK/home.json`:
  - old zh-HK: `"立即開通VIP，\n盡享 24 項教養法寶"` -> new zh-HK: `"立即開通VIP，\n盡享會員專屬權益"`
  - new EN: `"Activate VIP\nand enjoy exclusive member benefits"` (non-numeric).
Log branch-level i18n edits in `native-figma-bridge.md` so upstream b760 can merge them later.

---

## The 11 settled rulings (all Option A) — with concrete deltas for native

### D1 = `PO-012` — Three separate ledgers + real reward gift balance
Keep 米星 wallet (`/proto/stars`, server ledger, `null` balance → `未開始` never `0`), child 獎勵 stars (`/proto/ai-tools/rewards`) and 小銀行 pocket money (`/proto/ai-tools/bank`) separate. Child stars never deducted for uncompleted tasks, no cross-child comparison, parent confirmation on tick.
- **Delta if any:** reward gift exchange deducts **only the gift cost** per live reward logic and shows **real remaining balance** (from updated store/server state). Never show fixed `仲有 0 粒星星` text.

### D2 = `PO-013` — Pocket-money savings goals NOT auto-advanced on deposits
- **Delta:** all Figma bank prototypes map to live `/proto/ai-tools/bank` server ledger. Savings-goal progress changes only on explicit goal-allocation actions supported by live server — **never auto-advance goal progress on ordinary income deposits**. Keep parent confirmation on child entries.

### D3 = `PO-014` — Membership from server plans + non-numeric banner copy
- **Delta:** you already bind prices/plans from server — also replace banner `24 項教養法寶` text with neutral non-numeric copy (`home.vip.title` → `立即開通VIP，\n盡享會員專屬權益`, EN above) so banners don't contradict admin plan benefit counts. Keep current live `simulate` no-charge activation until owner separately enables billing.

### D4 = `PO-015` — AI daily quotas 20/40/120/無限; SSVIP never quota-walled
- **Delta:** matches your current default (`20/40/120/無限`, cap 1000 = `無限`). Never show `5/10/30`. Quota upsell modal only for `free/vip/svip` (`free→vip`, `vip→svip`, `svip→ssvip`), real advisor name interpolated, SSVIP gets no quota wall. (If you used 5/10/30 from Figma anywhere in preview copy, switch to server/default.)

### D5 = `PO-019` (+ reconciled `PO-044`) — Reluctance chip **ALWAYS** shown
- **Concrete delta — changes your `014` behaviour:** in `014` you wrote `PackTaskCard` renders refusal control iff `task.refusal` non-empty. Under D5 that is **no longer correct for the chip itself**:
  - **Always render the `孩子還不想做？` button-like chip** on task cards (owner 5 Dec #8 + D5 A), including L1 tasks where `task.refusal` is null.
  - On expand, show **first non-empty** of [`server task.refusal`, `workbook support hint`], else the **standard fallback line** above (`native.pack.refusalFallback`).
  - Never render Figma's invented task-specific refusal strings when field is absent.
  - Updated `PO-044` distinguishes this cleanly: **outcomes badge** (`學習成果`) remains strictly conditional on non-empty `pack.outcomesHeading`; only the chip's inner text is conditional-with-fallback. Reaction chips and responses bind from server fields as you already do.

### D6 = `PO-021` — D2 strictly enforced on all child surfaces
- **Concrete delta — stricter than "keep live test routes as-is":**
  - On child surfaces (family report `/proto/me/family-report`, child cards / role cards), **do not render child Human Design/MBTI/fingerprint type labels** (e.g. `顯示生產者 Manifesting Generator`, `5/1`, child `人生角色` type names) even if server report JSON carries them — render D2-safe strength/observational sections or fallback view.
  - Remove child fingerprint test entry from test hub and **guard `/proto/test/fingerprint`** in native routing so children cannot open a fingerprint test flow (friendly redirect/unavailable screen via i18n strings).
  - Remove `科學測試／精確嘅數據分析` and `出生時間有助於生成更精確的AI建議` copy on child surfaces (use non-deterministic / record-only wording via i18n; log for b760 web parity).
  - Adult's own `/proto/talent` stays allowed **strictly for signed-in adult's own data** (keep live guard excluding child-linked rows) with non-clinical framing, and birth-chart data never feeds child care/feeding AI advice.

### D7 = `PO-023` — Health authority HK 衛生署 > WHO > labelled NHS fallback (via clinician sign-off)
- **Delta for native now:** keep current live health strings (do NOT pull Figma's NHS strings into native). Authority policy is settled as HK 衛生署 first / WHO second, always HK emergency numbers (999 etc. from live config). Any future copy migration from NHS to 衛生署/WHO arrives via reviewed i18n/CMS with clinician sign-off — native consumes those strings normally once published.

### D8 = `PO-027` — `v73` is draft reference only
- **Delta:** none — matches what you already do. Priority: current v1 / explicit Sam-Agnes rulings / delivered specs / live TSX (with owner policy overrides) ahead of `v73` layout hints; never trust `v73` derived gallery labels.

### D9 = `PO-031` — **New native scope:** adopt `sis` 4-tab shell on `/proto/calendar/helper` over live server data
- **Concrete delta — replaces live handed-items-only page layout on this route:** `/proto/calendar/helper` is the parent-side route (separate from the helper role shell `/proto/helper*` you just ported in `014`); it already has the 8 `sis-*` frames in `figma-route-map.json` `byRoute['/proto/calendar/helper']`. Owner now approves building the Figma `sis` 4-tab shell on **`/proto/calendar/helper`** bound to **live server endpoints**:
  - `日程`: weekly board (`weekOffset` / week arrows, 7 equal day columns, `#FFEDE2` selected blob, 4pt left bars & stacked start/end times on event cards) over **server calendar-items grouped by day** (keeping mum's handed items and your `014` tick `PATCH …/calendar-items/{id} {status, onDay}` + offline outbox inside items). Joined state (`✓ 已加入姐姐日程`, `#EAF6EC` bg / `#2A5E3A` ink) **persists in controller across week switches** (never reproduce Figma's loss on week change). CTA in-flow below list with label matching actual action (`加入姐姐日程` before join → `✓ 已加入姐姐日程` after — verify live handover/assignment mutation before wiring so server actually saves; never fake local-only persistence pretending server stored it).
  - `放假`: rest-day summary card + **live leave requests** from live leave endpoints (green status badge `#E6F4EA` / `#275C37`), `對話` action linking to existing server Talk thread (`/proto/talk` routes you just ported in `013`!) where thread exists.
  - `家務`: simple checklist using **existing helper-assigned chore/calendar items** with existing tick/ack PATCH API (if server has no separate chore kind field, render assigned helper tasks cleanly in this tab — **no new backend table**, never a dead blank tab). See our reference UI's simple checklist fallback for layout shape (but production native binds server items rather than local-only fake chores).
  - `小朋友紀錄`: **live server `baby-logs`** (written by helper on `/proto/helper/log`) filtered by selected child and day/date — real log list or real empty state (no `模擬姐姐記一筆` demo button in production native).
  - **Bottom navigation:** keep persistent bottom bar on **all 4 tabs** (never drop it on `放假`/`小朋友紀錄` like Figma did). On parent `/proto/calendar/helper`, family `GlobalTabBar` applies per `layout.tsx` rules (`activeFor` = `none`, path not excluded — or your consistent shell bottom bar pattern as long as navigation never disappears between tabs).
  - Helper's own `/proto/helper*` role shell stays **separate** (no parent GlobalTabBar, English default per D8).

### D10 = `PO-035` — Single destructive colour `#C83F55` for all delete confirmations
- **Delta:** every confirm-delete button uses semantic `danger` `#C83F55` (AA-checked white label) — no orange delete buttons on feeding/pumping sheets. Keep non-destructive `取消`/`保留記錄` secondary styling.

### D11 = `PO-041` — Live consolidated baby-log structure; **defer P06 惡露 & P07 母乳庫存**
- **Delta:**
  - Keep parent `/proto/parenting/baby-log` consolidated tiles + TrackSheets and carer `BabyLogPanel` on server `baby-logs` with offline outbox & server-assigned carer name.
  - Optional pump / temperature / medicine / symptom kinds on parent baby-log are **allowed only via existing server-accepted `babyLogs` `LogKind` payloads** (verify `schema.gen.ts`/`babyLogs.ts` fields first; show D3 fever red-flag safety card `baby.json redFlag.fever` on temp/medicine flows).
  - Use live chronological `/proto/parenting/timeline` layout over Figma P10 winding path map.
  - **DO NOT build P06 惡露 lochia tracker or P07 母乳庫存 cold-storage inventory screens/routes in native** (deferred until backend model, clinician-reviewed strings and save flow are approved later — do not build them with local-only fake persistence). Defer standalone P13 clinical curve chart page (no percentile claims).

---

## Reference UI alignment status (our side, verified)

Our three local reference UIs (`reference-ui/html`, `android`, `ios`) are now aligned with D5 (reluctance chip always visible, server text or exact fallback line) and were re-verified after the edit:
- HTML: CDP suite **143 checks passed / 0 failed**, **0 console errors**, both `file://` and `http://`, no leftover listeners on ports 8765/9333.
- Android: **61/61** JVM logic assertions pass and offline `assembleDebug` `BUILD SUCCESSFUL`.
- iOS: **58/58** logic assertions pass (added 2 new D5 assertions) and simulator `xcodebuild` `** BUILD SUCCEEDED **`.

No Figma downloads, no Figma API calls, no cross-session prompts — file-only per protocol.
