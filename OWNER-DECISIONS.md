# ✅ DECIDED: **All A** approved by Bernard — 2027-01-01T01:32:57Z

> **Status: CLOSED — all 11 rulings applied.** All 11 items in `native-bridge/from-figmareader/policy-overrides.json` now have `needsOwnerDecision: false` (44/44 settled, 0 open), each stamped with `ownerDecision` (`choice: "A"`, `verbatimReply: "All A"`). `PO-044` reconciled so `孩子還不想做？` chip is always shown with standard fallback `唔想玩唔緊要，今日做到少少已經好棒，聽日再試都得。`. Native notified via `native-bridge/from-figmareader/008-owner-decisions-all-A-approved.md`. Reference UIs (HTML/Android/iOS) aligned on D5 and re-verified (HTML 143 checks 0 console errors; Android 61 logic tests + offline APK build; iOS 58 logic tests + simulator build). Original decision sheet kept below for record.

---

# Owner Decision Sheet — 11 Open Figma vs Capacitor Items

For: Bernard (owner)
Prepared by: FigmaReader session, 2027-01-01
Purpose: close the **11 `needsOwnerDecision: true`** items in `native-bridge/from-figmareader/policy-overrides.json` so the native session stops holding on Capacitor defaults and can implement your intent cleanly.

**How to answer:** every recommended option is **A**, so you can simply reply:

- **`All A`** — approve all 11 recommendations, **or**
- **`All A except D9 B, D6 B`** — approve recommendations with specific overrides.

Once you reply, FigmaReader will set those 11 items to `needsOwnerDecision: false`, write your exact ruling into `productOrOwnerTruth` / `nativeAction` (plus `ownerDecision` with your wording and date), update affected `routeNotes`, and send `policy-overrides.json` over the file bridge to native with fresh SHA-256 hashes. No Figma downloads involved.

**Try flows in the reference UI before deciding:** open `/Users/blee/src/FigmaReader/reference-ui/html/index.html` (double-click or `open`), click `目錄 Hub` for the route/role switcher, or use `index.html#<hash>` with the hash path given under each item. Everything is local fake data.

---

## D1 — Child reward stars when redeeming a gift (`PO-012`)
- **Conflict:** Figma `reward-exchange-gift-redeemed` says `10 粒星星已兌換 / 仲有 0 粒星星` (redeem 10 → 0 left), while your Agnes 23 Dec rule for child task stars is *stars are never punished away*, and the three star/money ledgers (米星 wallet, child 獎勵 stars, 小銀行零用錢) must never mix.
- **A (Recommended): Three separate ledgers + live reward logic.** 米星 wallet (`/proto/stars`) is server points (null balance = `未開始`, never `0`). Child 獎勵 stars (`/proto/ai-tools/rewards`) are never deducted for unfinished tasks, never compared across children, and task ticks need parent confirmation. Exchanging a gift deducts only that gift's cost (per live Capacitor reward code) and shows the real remaining balance — never the fake "redeem 10, 0 left" screen.
- **B:** Use Figma's `10 粒星星已兌換 / 仲有 0 粒星星` deduction model on the child reward ledger.
- **Why A:** keeps one truthful server ledger and avoids wiping a child's stars via a designer copy error.
- **Reference UI to try:** `index.html#/proto/ai-tools/rewards` (gift exchange shows actual remaining balance) vs `index.html#/proto/stars` (separate 米星 wallet with `未開始` toggle).

## D2 — Pocket-money savings-goal linkage (`PO-013`)
- **Conflict:** Figma has two bank prototypes on `工具` page: `bank-*` keeps account balance and savings goals separate, whereas `模擬小銀行` / `零用錢原型` (`yuer-bank-*`, `yuer-pocket-*`) advances goal progress on every deposit.
- **A (Recommended): Live Capacitor pocketMoney ledger.** All three Figma prototypes map to the single `/proto/ai-tools/bank` screen family backed by the server ledger. Money moves into a savings goal only via an explicit allocation action supported by live server logic; parent confirms child entries. No auto-counting one dollar in two places.
- **B:** Every 入錢 deposit also automatically increases savings-goal progress (Figma 模擬小銀行 model).
- **Why A:** one dollar cannot simultaneously sit in the spending balance and the savings goal without double counting; teaches deliberate allocation.
- **Reference UI to try:** `index.html#/proto/ai-tools/bank` (balance computed from ledger entries, independent savings card, `家長已確認` checkbox gate).

## D3 — Membership prices, benefit counts & gift arithmetic (`PO-014`)
- **Conflict:** Figma prints contradictory numbers in the same file: `24 項教養法寶` on Home banner vs `12 項權益` on VIP, `3份 價值 HK$672` when 3 × HK$168 = **504**, `HK$1536` next to `平均每月 HK$57`, VIP monthly 10 stars vs yearly 50 stars, and several HK$ price guesses.
- **A (Recommended): Server `membership-plans` is the only price/benefit/gift source + neutral banner copy.** All tiers (`Free/VIP/SVIP/SSVIP` × monthly/yearly) stay on `/proto/vip` reading `GET /api/catalogue/membership-plans`. Never hardcode Figma HK$ amounts, star ratios or gift counts. Change static banner copy `盡享 24 項教養法寶` to non-numeric `盡享會員專屬權益` so it never drifts from admin settings. (`立即開通` stays on current live `simulate` no-charge behaviour until you separately enable live payment.)
- **B:** Use Figma's drawn benefit counts (e.g. `24` or `12` fixed) and drawn gift/star numbers on the VIP page and banners.
- **Why A:** admin edits plans in one place; fixed numbers in banners/code silently go stale and contradict checkout.
- **Reference UI to try:** `index.html#/proto/vip` (6 tier/billing states from one plan array; simulate activation updates Me tier without charging).

## D4 — AI daily question quotas (`PO-015`)
- **Conflict:** Figma shows `5/10/30/不限` on some artboards and `20條/40條/120條/不限` on the `會員月費` table (`9:37603`). Live code default `AI_DAILY_QUESTIONS` is `{free:20, vip:40, svip:120, ssvip:1000}`, where `1000` means `無限`, configured by admin on `/admin/ai-entitlements`. SSVIP is unlimited.
- **A (Recommended): Server-enforced quota, default `20 / 40 / 120 / 無限`, SSVIP never quota-walled.** Native binds chat limit handling and displayed numbers to server/admin entitlements (falling back to live defaults `20/40/120/無限`). Quota-exhausted modal only shows to `free/vip/svip` and upsells to the next tier (`svip` user → `ssvip`), interpolating the real advisor name (never `｛顧問名稱｝`).
- **B:** Switch daily quota defaults to Figma's `5 / 10 / 30 / 無限` (requires admin change on `/admin/ai-entitlements` too, otherwise UI text lies).
- **Why A:** matches the admin page's existing defaults and keeps UI and server enforcement consistent.
- **Reference UI to try:** `/proto/hub` tier selector → set `SVIP` → open chat `/proto/chat` → `模擬配額` (shows SVIP→SSVIP upsell); switch tier to `SSVIP` and tap again (shows unlimited info, never a paywall).

## D5 — `孩子還不想做？` refusal chip when workbook has no `refusalZh` (`PO-019`, with PO-044)
- **Conflict:** Your 5 Dec ruling #8 made `孩子還不想做？` a **button-like chip**, but the L1 workbook has no `refusalZh` column, while Figma's specific refusal coaching lines are designer-invented and repeat Step 2 copy on some frames.
- **A (Recommended): Always show the `孩子還不想做？` chip; content comes from server/workbook, with one standard gentle fallback.** When server `task.refusal` or workbook support hint exists, show it; when absent (L1 pack), the expanded chip shows one short product-standard line (suggested zh-HK: `唔想玩唔緊要，今日做到少少已經好棒，聽日再試都得。`) — **never** Figma's invented task-specific scripts. Packs that *do* publish `refusal` on server (like your 36–48m pack) render that server text per PO-044.
- **B:** Hide `孩子還不想做？` completely whenever server `task.refusal` is null (so L1 pack shows no refusal chip at all).
- **Why A:** honours your explicit 5 Dec chip ruling on L1 without fabricating child-specific coaching text.
- **Reference UI to try:** `index.html#/proto/tasks` → open a day → tap `孩子還不想做？` chip.

## D6 — D2 scope: child HD / MBTI / fingerprint / birth-time labelling (`PO-021`)
- **Conflict:** Your D2 rule bans child HD/MBTI/fingerprint/DNA reports, yet code & Figma still show: child `出生時間` with `出生時間有助於生成更精確的AI建議`, family report printing a child's `顯示生產者 Manifesting Generator / 5/1`, 人生角色卡 printing child HD roles, `/proto/test/fingerprint` route, and `測試-1` `科學測試／精確嘅數據分析` claims.
- **A (Recommended): Enforce D2 strictly on all child surfaces across native & web.** Remove child HD/MBTI/fingerprint labels from family report & child cards (use observational `強項怪獸卡` / strength labels); remove `指紋` child test entry and child MBTI marketing claims (redirect or retire `/proto/test/fingerprint` for children); change `科學測試／精確嘅數據分析` wording to non-deterministic observation framing. Birth-time field may stay as an optional record field **without** the AI-precision claim — or remove it from child forms. **Adult-only** birth chart / HD report (`/proto/talent` for the signed-in adult) stays in an explicitly non-clinical adult corner and never feeds child care/feeding AI advice.
- **B:** Keep live test/rolecard/family-report screens as they are today and only add a disclaimer footnote.
- **Why A:** D2 is your stated child-safety rule; disclaimers under a child's "HD type" report don't stop deterministic labelling.
- **Reference UI to try:** `index.html#/proto/me/family-report` (uses strength/observation labels, not HD types) and `index.html#/proto/me/child` (no AI birth-time claim).

## D7 — Health guidance authority: HK 衛生署 / WHO vs NHS (`PO-023`)
- **Conflict:** Figma P06 惡露 cites UK **NHS**, while vaccines/growth/milestones cite **HK 衛生署** or **WHO**. HK parents act on local emergency & health-system guidance (999, 衛生署 clinics).
- **A (Recommended): HK 衛生署 first, WHO second, NHS only as fallback with explicit source label — routed through clinician sign-off.** Red-flag helplines always use HK numbers (999 etc. from live safety config). Replacing any NHS-only text with HK 衛生署/WHO equivalents goes through i18n/CMS and your existing clinician sign-off workflow — **native does not rewrite medical text itself** and keeps live shipped strings until reviewed HK strings are published.
- **B:** Keep mixed jurisdictions as drawn on each screen (NHS on lochia/movement guidance, 衛生署 on vaccines).
- **Why A:** consistent local emergency/health advice for HK families, without letting unreviewed AI-translated medical copy go live.
- **Reference UI to try:** `index.html#/proto/parenting/vaccines` (衛生署 schedule) and `index.html#/proto/parenting/vomit` (non-diagnostic logging).

## D8 — Status of `v73` (7.3 最初版) 65 historical frames (`PO-027`)
- **Conflict:** `v73` is the old 7.3 iteration with derived/wrong gallery labels (e.g. child profiles labelled `玩樂-自選篩選`, sort sheet labelled `學校-榜單篩選`), and 3 of its 7 top-level containers were never sliced/exported. Some routes have only `v73` artboards.
- **A (Recommended): `v73` is draft reference only — never overrides current v1, delivered SVG/PNG specs, or live Capacitor.** Use current `v1` (`v1.0 Ready for dev`), customer deliveries (`me.svg`, Chat/Membership deliveries) or live TSX first. Consult `v73` artwork (not its gallery label) only for layout hints where no current design exists, with route pairing taken from `figma-route-map.json` verified titles.
- **B:** For routes that have `v73` artboards (including Me child pages), require native to match `v73` over live Capacitor layout.
- **Why A:** avoids regressing newer delivered designs or encoding mislabelled Figma frame names.
- **Reference UI to try:** compare `index.html#/proto/me/children` (correct child-profile mapping) with gallery cards on `page-v73.html`.

## D9 — `/proto/calendar/helper` (`姐姐日程`): newer Figma `sis` 4-tab board vs live handed-items list (`PO-031`)
- **Conflict:** Live `/proto/calendar/helper` (built 19 Dec before any Figma frame existed) is a simple list of items mum handed to the helper. Figma added **8 `sis` frames** on 29/31 Dec with 4 tabs (`日程` weekly board, `放假`, `家務`, `小朋友紀錄`) — but `家務` has **no Figma artboard**, 2 tabs lack bottom bar in Figma, and joined state is lost on week switch. Server calendar-items already supports per-day items, `onDay` and tick `PATCH …/calendar-items/{id} {status, onDay}`.
- **A (Recommended): Adopt the newer Figma `sis` 4-tab shell on `/proto/calendar/helper`, backed by live server data.** `日程` = weekly board reading server calendar-items by day (keeping mum's handed items and tick/ack actions inside day items); `放假` = rest-day & leave summary board (leave requests from live leave endpoints); `小朋友紀錄` = live server `baby-logs` written by helper on `/proto/helper/log`; **`家務`** = simple chores checklist using existing handed items tagged/typed as chores (or existing calendar items assigned to helper) with the same row/check-off API — no new backend table needed. Keep consistent bottom navigation on all 4 tabs, persist `joined` state across week changes, and label CTA to match its real action (`加入姐姐日程` → `✓ 已加入姐姐日程`). Helper's own shell (`/proto/helper/*`) stays separate with English default.
- **B:** Keep `/proto/calendar/helper` as the live handed-items list for as-is Capacitor parity; leave Figma `sis` unbuilt on native until `家務` Figma art exists.
- **Why A:** gives mum and helper the newer weekly schedule + holiday + log design while reusing real server calendar-item and baby-log APIs rather than dead static tabs.
- **Reference UI to try:** `index.html#/proto/calendar/helper` (all 4 tabs with bottom bar intact; `家務` shows how a clean checklist fallback looks).

## D10 — Destructive delete button colour (`PO-035`)
- **Conflict:** Figma uses dark red `#C84A47` for deleting a 孕吐 record but coral-orange `#FF795A` for deleting a feed or pumping record.
- **A (Recommended): One semantic destructive style everywhere.** All confirm-delete buttons use token `danger` **`#C83F55`** (AA contrast checked for white text) and consistent label style (e.g. `刪除記錄` / `刪除`). Non-destructive primary buttons keep the AA CTA gradient.
- **B:** Keep red for 孕吐 delete and orange for feeding/pumping delete per Figma artboards.
- **Why A:** colour shouldn't imply "orange delete is safer" when both delete data permanently; matches your token contract.
- **Reference UI to try:** `index.html#/proto/parenting/vomit` → tap a log row → `刪除記錄` (shows the single `#C83F55` confirm button).

## D11 — Parenting log screens & Figma-only features (惡露 / 母乳庫存) (`PO-041`)
- **Conflict:** Figma P01–P15 draws separate full-page forms for every log type plus **惡露** (P06) and **母乳庫存 mL cold-storage inventory** (P07), neither of which exists in live Capacitor code or i18n today. Live uses one server `baby-logs` API with unified bottom sheets (and an offline queue with tap-time timestamps) — parent `baby-log` has 4 tiles (`feed/sleep/nappy/growth`), while carer `BabyLogPanel` (`/proto/helper/log`, `/proto/nanny`) has 8 kinds (including pump, temperature, medicine). Server `LogKind` enum also already includes `pumping`, `temperature`, `medicine`, `symptom`, `solids`.
- **A (Recommended): Keep live consolidated log screens + offline queue, and enable existing `babyLogs` kinds without new backends; defer 惡露 & 母乳庫存 to a later milestone.** Parent `/proto/parenting/baby-log` keeps live tiles/sheets (optionally expose pump & temperature as additional sheet kinds **only via existing `babyLogs` API kinds** that server already accepts — verified during native wiring); carer `BabyLogPanel` keeps all 8 kinds. Keep live `/proto/parenting/timeline` chronological memory layout over Figma P10 winding path map. **Do NOT build P06 惡露 or P07 母乳庫存 inventory yet** — they need approved backend models, medical review of copy, and save flows before native builds them.
- **B:** Build all Figma P01–P15 screens now, including 惡露 and 母乳庫存 inventory, adding new backend tables/endpoints where missing (slower, needs medical & schema sign-off before native can bind real data).
- **Why A:** native stays feature-complete with real working server logging and offline support today, without shipping fake medical or stock-ledger screens backed by stubs.
- **Reference UI to try:** `index.html#/proto/parenting/baby-log` (4-tile + TrackSheet model), `index.html#/proto/helper/log` (8-kind carer model) and `index.html#/proto/parenting/vomit` (clean single CRUD screen).

---

## Non-blocking housekeeping for a b760-capable session (no decision needed from you unless you want to assign it)

1. **Live-web 港島 district bug (`PO-043`):** fix `schools/_data.ts:43` (`central_and_western` vs API `central_western`) on b760 so the live web `/proto/courses` 港島 rail stops hiding **116 organisations**. Native apps already accept both codes.
2. **Staging `build 77` source directory:** find which directory/host built `aimeee.readysites.site` at `2026-12-31T12:20:31Z` (native's read-only check confirmed b760 `C:\src\aimeee` is clean and has no `Chats` title or AI-translation consent strings) so staging stops serving unmerged copy.

---

*Reference hashes of bridge files this sheet refers to (`policy-overrides.json` currently 44 items: sha256 `300335abf1296afcb93b966328edcdddd3754c9ea762dc8096ae07c776d2fcf3`).*
