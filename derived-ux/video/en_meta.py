# -*- coding: utf-8 -*-
"""Full English translations for episode scope notes, savings/help lists, and bible sections."""

SCOPE_NOTE_EN = {
    "ep00": "All phone screens in this trailer are captured from this site's Figma audit pages or the live Capacitor app, badged by source in the top-right corner. Steps from pre-defined flows that have no standalone artboard appear only on clearly labelled yellow dashed 'spec illustration' cards — never faked as live features. P06 lochia detail and P07 milk-storage capacity are deferred under D11 and are never shown as shipped features in the trailer.",
    "ep01": "The Pending Inbox (/proto/calendar/inbox), shared calendar and evening digest (/proto/calendar/digest) are verified live routes returning HTTP 200 and can be recorded directly. Figma comparisons use All Calendars (v1-calendar-all) and the Notification Centre pages. T2-5 explicitly says 'I don't want AI writing into my calendar on its own' — every shoot must show the 'not on calendar until confirmed' step. If the pre-defined t2-07 confidence-bar queue differs in detail from the live page, captions state that live capture governs.",
    "ep02": "The helper English shell (/proto/helper), log page (/proto/helper/log) and help page (/proto/helper/help) all return HTTP 200 live and can be recorded directly. Parent-side helper schedule uses the sis-family four-tab Figma screens aligned with D9's live server-backed structure. Note the nuance between pre-defined T2-4 Accept ('確認不寫入家庭記錄、不顯示時間' verbatim) and how live tick/ack states display: when filming live pages, screen text as rendered wins, while a card states the pre-defined privacy principle (anti-surveillance, no location tracking).",
    "ep03": "/proto/driver and /proto/grandparent are verified HTTP-200 live role routes, so their dedicated driver shell and large-type elder views can be recorded directly. Competition registration uses live /proto/matches routes plus Figma detail pages such as '報名中'. T4-1 pre-defined Accept items ('10-minute order hold, Idempotency-Key anti-duplication, automatic full-refund path when full') are server transaction rules — show them as graphic cards during payment, never make real duplicate charges or fake deductions for the camera.",
    "ep04": "Live routes available for capture (all verified HTTP 200): /proto/helper/log, /proto/helper/help, /proto/calendar/helper and /proto/parenting/baby-log. Red-flag wording must follow the exact system string: for babies under three months, axillary temperature above 37.3°C or ear temperature above 38°C requires immediate medical attention (verified redFlag.fever.body). Actors must not improvise medical opinions; this is a product UX demo, not medical advice. Use dummy demo medicine packaging labelled '按醫生指示 (per doctor's instruction)'. Grandparent attempts to read historical logs are refused with server 403 baby_log.out_of_scope — show via caption card rather than backend logs.",
    "ep05": "Critical production boundaries: 1) weekly content only displays when weekContentStatus == \"signed_off\"; unsigned weeks show '準備中' (preparing), and fruit size analogies carry the exact disclaimer '大小為趣味類比，並非個人胎兒量度'. 2) The '我要生喇' one-tap offline labour card belongs to pre-defined flow birth-day: while /proto/parenting/prep is live for hospital checklists and birth-plan GET/PUT, the master offline card itself has no standalone Figma artboard / complete live card — Scene 5 therefore uses a clearly labelled spec card. 3) Pre-defined '我哋有變化' (flow pregnancy-change) is likewise shot as a spec card separated from live /proto/parenting/mood capture. 4) Under Owner All A D11, P06 detailed lochia tracking and P07 milk-storage capacity are deferred — this episode deliberately avoids using yuer-p06 / yuer-p07 as hospital-bag visuals and dedicates a card to explaining the deferral.",
    "ep06": "Verified live routes (all HTTP 200) available for capture: /proto/parenting, /proto/parenting/todo, /proto/nanny, /proto/helper/log, /proto/parenting/baby-log, /proto/parenting/food, /proto/parenting/vaccines and /proto/me/documents. Figma comparisons: yuer-p01 birth profile, yuer-babyhome baby home, yuer-p03 feeding log, yuer-p04 pumping log, yuer-p09 vaccines/appointments and yuer-p08 BB calendar. Crucial distinction: yuer-p04 is the pumping log screen — it is NOT the D11-deferred 'P07 milk-storage capacity'. VO must never conflate the two; P07 is mentioned only to state its honest deferral.",
    "ep07": "Aligned with manual journey j5 and LISTEN-020/021: only ONE live L1 task pack exists today (ages 18–24 months, specified workbook text and 'L1 修訂版' — do not merge older images; client words '直接replace之前所有內容'). Visuals use live /proto/tasks (verified HTTP 200; enter pack to record Day pages) and Figma long multi-state page '03 Day 1 · 摸摸我的小臉' (task-03-day1-face), 'C01 Day 1 · 每日完成' (task-c01-day1-done) and the three list screens. T3-2 'tired version / stop line / sibling version' are pre-defined spec concepts — if not present on the live Day page, show them on labelled spec cards separate from the D5 live persistent '孩子還不想做？'. Also note T3-2 Accept flags that the lead clinical reviewer account is still a placeholder (open risk) — captions on sign-off must include this caveat, never claim all content is already clinically signed off.",
    "ep08": "Live recordable routes /proto/chat/pick (Choose AI) and /proto/chat both return HTTP 200 — capture them with the first-run blocking privacy sheet (data-gate; checkbox default state per live page, caption stresses no entry before consent) plus real Figma comparison slugs. Three honesty boundaries: 1) T3-1 Accept verbatim ('危機語句即刻回安全卡（唔生成長文）；成人對話對該成人保密；答案標明「唔係醫療意見」') — quote its confidentiality clause verbatim and never stretch it into 'even platform operators can never know anything'. 2) Four-advisor scope: the '選擇AI' page shows four advisors in design, but PHASE2_PARKED and contract notes say Rev E originally covered ONE AI Chatbot (Aimeee assistant) with safety routing — full four-advisor routing is a commercial-scope dispute / parked item, so captions must separate design presentation from Rev E contract scope. 3) LISTEN-037 client quote on keyboard/suggestion clutter is shown verbatim — film the real keyboard state honestly and frame improvements as verified requirements rather than pretending the complaint never happened. Travel (T5-2 / travel-plan) shows planning intent only; in-app travel payments and non-Globaleur travel partners are excluded under outOfScope (caption required).",
    "ep09": "Three family facts and code boundaries: Agnes's household facts come from personas.json (Chloe 10, Ethan 7, Mia 4; 11 classes; Dennis away roughly one week a month; helper Siti; weekend driver). Honestly separate derived intent from live code: p3's 'travel-time clash warning' and 'one multi-child cart checkout' are partly manual design intent / flow derivation (label with 推導 Est. or yellow dashed spec cards), while live recordable pages are /proto/matches, /proto/courses and /proto/courses/compare (all HTTP 200) plus shared calendar. Figma filter screens include both early 7.3 versions (v73-competition2-*) and newer v1 frames (v1-competition-*) — captions badge '早期 7.3 設計稿對照' so viewers never think both versions ship simultaneously.",
    "ep10": "This episode clarifies three 'Connies' and commercial boundaries. 1) Connie Yip (葉詠詩) is the merchant design persona in personas.json; the 'Miss Connie' removed under LISTEN-028 was a fake CMS demo expert (soft-deleted with 3 clips) — NEVER print 'Miss Connie' on a tutor badge in this video; use a fictional centre or demo-named consultant clearly marked '演示'. 2) Pre-defined t4-03 UI text lists five scan results whereas manual p11 notes backend ScanResult has six values — film live /proto/staff text as rendered and show the five-vs-six discrepancy on a caption card without inventing a sixth label. 3) /portal and /admin back-office routes run separately from mobile /proto — film backend via flow animation or masked internal captures. 4) Exhibition / ECA Expo (exhibitor-day etc.) is Phase 2 parked and excluded from Rev E — never edit it in as contracted delivery, only mention in the end scope footnote. The T3-2 clinical-reviewer placeholder open risk remains stated.",
    "ep11": "Three-ledger rules follow D1 / D2 / D3 strictly. A) Rice Stars (membership loyalty points): balance === null shows '未開始' not 0; rates provisional (D-3 ruling); VIP 1.2× multiplier; insufficient balance or stock 409. B) Reward stars (chores): parent confirmation before granting, never deducted when unfinished, never compared, exchange shows real remaining balance. C) Pocket bank (ages 2–10): a ledger book, NOT a bank — no card linking, no real transfers, savings by explicit allocation (never auto-swept). D2 also forbids human-chart / MBTI / fingerprint typing of children — so yuer-rolecard-12 and its sibling frames are used ONLY as stamped 'Unshipped Prototype' examples (grouped under unshipped prototypes on /figma with no formal product entry), never promoted as a live child personality test. Teen payment requests in backend story 3.5 belong to pre-defined context; main screen captures use verified live routes.",
    "ep12": "State layering is prominent here: manual j11 labels this '設計意圖＋D4／PO-020／D5 裁決'. School directory filters and details have live routes (/proto/schools, /proto/admissions, /proto/admissions/pn all verified HTTP 200), whereas the full PN decision-tree three-strategy result card, interview practice pages and complete zero-ad results-day flow must be badged as '設計意圖 / 預定義流程' (spec_only or design comparison) rather than edited into an all-live promo. Stage-before-school-net filtering follows the manual rule, with exact prompt copy per live capture. T3-3 talent report and D2 limits (adult talent only for oneself, no deterministic child labels) are contrasted in captions only. Raymond's Daisy in canon is 17 in S6 — privacy red line 'never share Daisy's data without consent' runs throughout.",
    "ep13": "The episode with the strictest 'label build gaps' rule (manual j13: '預定義流程為主，手機獨立畫面未齊'). 1) foundation-event poster-QR browser-only 1-minute sign-up and the standalone lite-mode data-saver phone page have NO standalone lite page among the current 169 /proto routes — related shots use yellow dashed spec cards and VO states the standalone page is not integrated yet; only offline passes and local record queues are cited as live today. 2) Free and paid tickets looking identical quotes pre-defined principle verbatim 'free and paid tickets look identical' — using a live voucher layout as visual reference is captioned '結構參照 · 非公益專屬票頁'. 3) SEN Worries encrypted CRUD and sen permission matrix exist on the backend, but dedicated /proto referral screens are not yet integrated (the gap explicitly marked in the manual) — Scenes 6 and 7 use spec/flow graphics rather than disguising calendar pages as SEN screens.",
    "ep14": "Wishes is live (manual j10 '現行（PO-039 核實）'): all four Figma screens (feedback-list-add, feedback-list-improve, feedback-list-editable, feedback-submit-editable) exist on /figma and /proto/wishes returns HTTP 200 for direct capture. For the three Thanks-card outcomes, film the live page's actual returned copy without editing words (VO describes outcome categories rather than hardcoding fake copy). PO-039 originates from reviewer Agnes's 22 Dec #276 comment — per LISTEN-015 captions and casting distinguish evaluators/client commenters from user personas. LISTEN-008's listening-loop spirit anchors the ending: preserve original words verbatim, confirm meaning before implementation, and do not reopen verified items without new customer instructions.",
    "ep15": "All live capture routes here are verified HTTP 200: /proto/home/family-members, /proto/me/children, /proto/me/documents, /proto/vip, /proto/me/settings/privacy. Member role-edit detail (/proto/me/family/members/[id]) is a parameterised page — record by entering from the live member list or label the flow panel clearly. The live 'simulate' tag on membership activation does NOT charge real money — NEVER cut that word out. New Scope M1 items (T5-4 and T5-5) carry amber New Scope badges and yellow dashed spec cards throughout, and VO states honestly: 1) On 13 Oct LivingOS audit T5-4 had zero live screens (fig12 was a 404 proof shot, G-169 missing referral card, G-170 deferred, empty cost_plans / cost_facts tables); 2) T5-5's t5-09 notes no Figma flow yet, matching must be delivered by licensed partner agencies (Rev E outOfScope bars Aimeee operating as an employment agency). D6 family reports use strength observations. Finale directs viewers to /figma for screen-level and code evidence.",
}

TIME_SAVED_EN = {
    "ep00": [
        "Heuristic estimate (not survey data): combining notice hunting, repeated translation typing, re-filling registration forms and check-in calls, a family could save hours of fragmented communication per week (estimate).",
        "Heuristic estimate: compressing one school notice from hunting a group chat and forwarding to 4–5 people into photo + one confirmation into a shared calendar saves roughly 5–10 minutes per notice (estimate).",
    ],
    "ep01": [
        "Heuristic estimate: each notice changes from 'search group chat → note date → tell each family member separately' to 'photo to inbox → confirm once into shared calendar', saving about 5–10 minutes and 2–4 WhatsApp round-trips per notice (estimate).",
        "Heuristic estimate: one evening digest of up to 12 lines for tomorrow's prep replaces re-reading chats before bed, saving an estimated 15–25 minutes nightly (estimate, not measured survey data).",
    ],
    "ep02": [
        "Heuristic estimate: daily handoffs handled by the English UI, gated machine translation and three reply states save mum an estimated 10–20 minutes a day of typing translations, voice-note paraphrasing and line-by-line explanations.",
        "Heuristic estimate: offline ticks recording true startedAt time save mum an estimated 3–6 verification calls a week ('did you buy it / what time?'), each taking about 5 minutes including context-switching (estimate).",
    ],
    "ep03": [
        "Heuristic estimate: dad checking the calendar himself, scanning passes himself and confirming items saves mum an estimated 5–15 'answer dad's question' micro-interruptions at work each week (estimate — each interruption's refocus cost far exceeds the 15-second reply).",
        "Heuristic estimate: driver 'Picked up / Arrived' receipts replacing phone calls save about 3–5 minutes of communication per trip and an estimated 2–6 'have you picked them up?' calls per day for mum (estimate).",
    ],
    "ep04": [
        "Heuristic estimate: offline red-flag and care-note cards available without signal save a critical 30–60 seconds in an urgent moment compared with unlocking → opening app → waiting on network → hunting paper allergy notes (estimate).",
        "Heuristic estimate: a shared medicine and temperature timeline replacing phone calls to ask 'when was the last dose?' saves an estimated 10–20 minutes of cross-checking per fever night (estimate).",
        "Heuristic estimate: grandparents reading today's large-type log saves mum several daytime 'has he had medicine?' calls (about 5 minutes each including interruption, estimate).",
    ],
    "ep05": [
        "Heuristic estimate: clear red-flag thresholds vs Karen's habit of 'reading 20 forum posts and DMing strangers at 3 a.m.' save an estimated 20–40 minutes of panicked searching (estimate), while reducing delay to hospital care when genuinely urgent.",
        "Heuristic estimate: an offline labour card combining hospital phone, Chinese taxi directions and document list means the family isn't searching WhatsApp for addresses during a 10-minute contraction wave — and avoids hospital trips wasted on missing papers (estimate).",
    ],
    "ep06": [
        "Heuristic estimate: 'same as last time' copying of feed amounts plus time-since-last-feed tiles turns middle-of-night typing into a few one-handed taps — an estimated 5–10 minutes of full wakefulness saved across 3–5 night feeds (estimate).",
        "Heuristic estimate: logging feeds, nappies and sleep directly into the shared store saves an estimated 60–90 minutes of hand-copying a 30-day notebook or oral briefing when confinement care ends and the family or next helper takes over (estimate).",
        "Heuristic estimate: dad claiming birth-registration bookings and forms on the checklist saves mum an estimated 30 minutes of postpartum bed-bound searching across 4–5 government pages (estimate).",
    ],
    "ep07": [
        "Heuristic estimate: using a specified workbook's illustrated micro-steps instead of designing a 30-minute lesson nightly cuts prep and planning from an estimated 20–30 minutes down to 2–3 minutes (estimate).",
        "Heuristic estimate: a permanently visible '孩子還不想做？' providing ready fallback lines saves an estimated 10–15 minutes of parent-child stand-off plus guilt afterwards (estimate).",
        "Heuristic estimate: dad picking up Day N from the same family ladder cuts an estimated 10 minutes of verbal re-briefing by mum (estimate).",
    ],
    "ep08": [
        "Heuristic estimate: family context (child age, stage) already saved in profiles saves an estimated 3–5 minutes per parenting question of re-typing background, routines and allergies (estimate).",
        "Heuristic estimate: actionable recommendation cards under answers (task pack, activity, schedule card) compress 'read a long answer then go find the right page' into one tap — an estimated 10–15 minutes saved per question (estimate).",
        "Heuristic estimate: crisis phrases returning an immediate pre-written safety card instead of a long essay saves an estimated 1–3 critical minutes of hunting for a helpline number inside text (estimate).",
    ],
    "ep09": [
        "Heuristic estimate: pre-booking travel-time clash warnings prevent one 'Kowloon Tong to Tsim Sha Tsui in 30 minutes' rescue scramble — avoiding a single clash saves an estimated 1–2 hours of transit and taxi chaos each time (estimate).",
        "Heuristic estimate: reusing child profiles and completing registration in one flow instead of three separate long forms saves an estimated 15–25 minutes of repetitive data entry (estimate).",
        "Heuristic estimate: server automatic full-refund path when sessions fill up saves an estimated 30–60 minutes of calling merchants and filing refund requests (estimate).",
    ],
    "ep10": [
        "Heuristic estimate (parent side): a merchant page stating price, per-session fee, schedule and deadline once cuts 'PM price → wait half a day → ask timetable → ask deadline' down to ~2 minutes of self-service reading — an estimated 20–40 minutes of waiting saved per course choice (estimate).",
        "Heuristic estimate (gate side): scanning a QR pass instead of manually matching phone-number digits and names cuts check-in from 30–60 seconds per person to a few seconds (estimate — also saving parents queue time and merchant front-desk labour at holiday peaks).",
        "Heuristic estimate (pass sharing): a pass shared straight to the helper's own phone saves mum an estimated 2–4 hours of taking leave or going to a venue just to hand over a ticket (estimate).",
        "Heuristic estimate (merchant side): self-service certificate and album uploads cut repetitive 'where is my certificate' private messages — an estimated 1–2 hours of customer-service chasing saved per event (estimate).",
    ],
    "ep11": [
        "Heuristic estimate: parent-confirmed reward stars replacing daily manual scorekeeping and 'did they or didn't they' disputes save an estimated 20–30 minutes of family reconciliation per week (estimate).",
        "Heuristic estimate: pocket-bank monthly category overview and explicit savings allocation mean parents don't have to interrogate every dollar of pocket money — an estimated 20 minutes a month saved on cross-examination (estimate).",
        "Heuristic estimate: a teenager managing part of their own schedule and activities — with mum receiving shared summaries instead of acting as private secretary — saves several prompts of daily chasing energy per day (estimate).",
    ],
    "ep12": [
        "Heuristic estimate: stage-first filtering plus school-net/district filters with verified-date focus saves an estimated 30–45 minutes of filtering the wrong lists of schools across stages (estimate).",
        "Heuristic estimate: a PN decision-tree three-strategy card replacing 15 forum threads on school choices saves an estimated 1–2 hours of fragmented research (estimate — design-intent assessment).",
        "Heuristic estimate: zero ads on results day plus a family-shared checklist saves the estimated 30 minutes of verifying an impulsively tapped ad or sales pitch during peak anxiety (estimate).",
    ],
    "ep13": [
        "Heuristic estimate: poster-QR browser registration without app installation avoids deleting photos to free 64GB storage and downloading a several-hundred-MB app — cutting over ten minutes of friction down to about one minute of sign-up (aligned with foundation-event pre-defined goal; estimate).",
        "Heuristic estimate: event time and venue placed on the shared family calendar for grandma to read in large type saves an estimated 15–20 minutes of repeated phone explanations after night shifts — plus worry (estimate).",
        "Heuristic estimate: one SEN worry path listing assessment routes, NGO lists and a meeting-request letter template saves an estimated several hours of aimless searching for referral information (estimate — dedicated mobile screens pending integration).",
    ],
    "ep14": [
        "Heuristic estimate: a default-anonymous form with cross-tab draft persistence lets a parent write a suggestion in 2–3 minutes and saves an estimated 10 minutes lost to abandoned re-typing (estimate).",
        "Heuristic estimate: anonymous-safe deduplication merges similar proposals so users don't need to open multiple threads to chase progress — saving each member in a popular thread an estimated tens of minutes of repeated explaining (estimate).",
        "Heuristic estimate: public status progression from evaluating to shipped (planned / building / live) saves an estimated 15 minutes of DMing customer service to ask 'is it fixed yet?' per inquiry (estimate).",
    ],
    "ep15": [
        "Heuristic estimate: a single page showing four membership tiers at one server-priced source saves parents an estimated 15–30 minutes of screenshot comparisons across pages and customer-service calls (estimate).",
        "Heuristic estimate: previewing 'what this person will and won't see after the role change' before saving prevents permission mistakes — saving an estimated half-hour of trial-and-error and privacy worry per change (estimate).",
        "Heuristic estimate: export and account-deletion state labels stating plainly whether cancellation is still possible save an estimated 20 minutes of duplicate submissions or calls asking 'did my deletion work?' (estimate).",
    ],
}

HELP_EN = {
    "ep00": [
        "Partner / dad (co_parent): claims calendar items, registers children by reusing saved profiles and shares family orders — so mum doesn't forward screenshots.",
        "Helper (Joy) / confinement nanny: replies in English Today with three clear states, logs care offline, and is never disturbed by work messages on rest days.",
        "Grandparents / driver / check-in staff: elders tap three large reply buttons, drivers tap Picked up / Arrived, gate staff scan QR — each seeing only what their permission allows.",
        "Merchants and organisers: publish clear prices and timetables, verify real capacity at checkout and upload certificates themselves — reducing mum's chase messages.",
    ],
    "ep01": [
        "Helper Joy or dad: photographs school notices straight into the Pending Inbox so mum only handles final date confirmation.",
        "Dad Ken: sees the confirmed Open Day and uniform day on the shared calendar too, without asking Hoiyi again.",
        "System role-filtered notifications: commercial activities marked no_commerce never insert ads into family schedule items.",
    ],
    "ep02": [
        "Helper Joy: sees tasks in her own English Today / Log interface and replies Seen / question / decline, writing grocery or care logs straight into the shared store.",
        "Mum Hoiyi: writes key instructions in Chinese and handles only the helper's flagged questions or declines — no line-by-line translating of routine items.",
        "System: gated machine translation (AutoBlock checks) with honest translation rules that do not leak to third parties (D8); offline outbox keeps timestamps accurate.",
    ],
    "ep03": [
        "Dad Raymond: claims his pickups on the shared calendar and registers for competitions reusing child profiles — fee and order records visible to family.",
        "Driver: sees only assigned runs in the zero-tab /proto/driver shell, taps Picked up / Arrived receipts, and flags delays early via Talk.",
        "Grandparents: cover agreed fixed pickup windows with updates synced on the shared calendar rather than verbal relay.",
        "Organisers / ticketing system: five-state orders and shared passes mean participants don't rely on forwarded screenshots.",
    ],
    "ep04": [
        "Helper Joy: during night care records temperature with site and value, logs medicine name, dose and time per medical instruction, and sees allergy/regular-medicine reminders in CareCards.",
        "System: locally pre-written red-flag rules show offline without waiting for an LLM; illness screens carry zero ads (D5).",
        "Dad Ken / dad role: drives to hospital or clinic, shifts work meetings and handles logistics while mum packs medical documents (birth certificate, receipts, records).",
        "Grandparents: when visiting to cook and watch the child, they read only today's baby log — never older history or parents' private health-worry notes.",
    ],
    "ep05": [
        "Husband Marcus: beyond his 5 days' paternity leave he checks hospital-bag prep early, presets driving routes, handles admission document scanning and birth-registration errands — and has permission to trigger the grief-protection switch in emergencies.",
        "Clinically signed-off content and server week count: pregnancy weeks computed by server from due date; unsigned weekly content never published (shows preparing); Aimeee never writes the birth plan for the family.",
        "Booked confinement nanny (28 days post-discharge): takes over shared baby logs after discharge, reducing day-by-day oral briefing to a recovering mother.",
    ],
    "ep06": [
        "Confinement nanny / helper: logs direct and bottle feeds, pumping, nappies and sleep in /proto/nanny or /proto/helper/log, with the server recording who entered it.",
        "Dad Marcus: claims birth registration, MCH enrolment and leave documents, scanning official receipts into the shared folder.",
        "System and Department of Health: vaccine schedule uses DH wording without calling a baby 'late'; feeding support prioritises free public lactation resources; D11 milk-storage capacity is not faked.",
    ],
    "ep07": [
        "Specified workbook and expert authors: content draws from the designated source and sign-off rules (T3-2: unsigned content must not be published).",
        "Dad / other caregiver: opens the same family Day ladder on /days to run Day N — progress syncs to family data without a verbal briefing from mum.",
        "The child: real reaction chips ('only wants to play with toys', 'glanced once and turned away') show their response is normal — they are never forced to sit to the end.",
    ],
    "ep08": [
        "System safety routing (_safety.ts generated from server safety config safety.gen.json): after a message is sent, severity is assessed BEFORE generation — crisis phrasing immediately returns a pre-written safety card rather than waiting on LLM output.",
        "Expert resource and workbook authors: provide sourced, graded content behind recommendation cards (source and evidence level marked, 'not medical advice' stated).",
        "Dad or other parent: shared child profile data is already verified so mum doesn't re-type background; adult private conversations follow confidentiality rules for that adult.",
        "Merchants / activity providers: fulfil activity, course or travel-plan options behind recommendation cards (commercial content must carry sponsored or editorial labels, with D5 ad-free contexts respected).",
    ],
    "ep09": [
        "Dad Dennis: back from a trip, sees his assigned items in the shared calendar, and can join course comparisons so decisions aren't made from conflicting pictures.",
        "Helper Siti / helper role: sees school pickup routes and class times on the shared calendar within assigned or carers scope only.",
        "Weekend driver: uses /proto/driver for Picked up / Arrived receipts on fixed weekend class runs.",
        "Course / competition merchants: server schedules, automatic availability windows, itemised fees and checkout quota rechecks let families self-serve.",
    ],
    "ep10": [
        "Merchants / organisers (Connie): provide accurate timetables, availability, prices and deadlines, reconcile settlements in four states, and upload certificates and albums in one go after events.",
        "Part-time gate staff (Ah Man scan_only): permission restricted to scanning; check-in results write to server immediately with greyscale + text preventing double redemption.",
        "Tutors and real expert authors: publish parenting/course videos under clean L1–L3 structure (fake experts removed, genuine authors kept); schools and organisers get admission dates verified through editorial workflows.",
        "Platform back-office roles (editors, commerce approvers, clinical reviewers): guard content, merchant listings, safety cards and date accuracy so mum isn't left judging what's true alone.",
    ],
    "ep11": [
        "Parents: confirm reward tasks, confirm pocket-bank ledger entries and set savings goals together with the child — teaching money habits without moving real money.",
        "Teenager (Daisy): manages private schedule items and chooses item by item what to share with dad or mum — and helps the household by sharing 'dinner out tonight' (householdFacts headcount).",
        "Merchants / Rice Stars shop: list clear stock and redemption terms (five stock states shown honestly), with prices and ratios set by server.",
    ],
    "ep12": [
        "Dad / co-parent: reviews resources and application checklists together on shared space — without overriding a teenager's unshared private data.",
        "The teenager: decides what results and details to share during DSE results week (pre-defined dse-results spirit: with a teen who decides), participating in JUPAS choices rather than having them made for her.",
        "Platform editors and resource CMS: verify admission dates (1.5 Admission Dates role) and maintain resources so families read verified dates rather than rumours from old posts.",
        "Design principles themselves: no exam drilling for aided P1 (D4), zero commercial ads on results day (D5) — nobody profiting from a family's most anxious moment.",
    ],
    "ep13": [
        "Social workers / charitable organisers (community partner role): hand out poster QR codes and co-run events, issuing tickets on the same template so families on free tickets enter just as naturally as paying families.",
        "Grandma in Tin Shui Wai: sees event time and meeting point in large type to help transport Hei — while never seeing the child's SEN worry notes.",
        "School SENCOs, MCHC / family doctors / DH and NGOs: form the real referral network from 'worry' to assessment and meeting support — not a label.",
        "System: encrypted backend Worries and sen permission matrix protect sensitive notes and never turn them into course recommendations; safety and emotional support remain free.",
    ],
    "ep14": [
        "Every parent / teen user: supplies real friction points and votes on similar ideas so collective priority is visible rather than whoever shouts loudest.",
        "Back-office operations and dev team: review deduplicated proposals, update statuses and expected release markers, and connect public board states to real delivery.",
        "Platform privacy mechanics: anonymous by default, non-identifying dedupe and clear length limits let hesitant parents speak up safely.",
    ],
    "ep15": [
        "Family members: clear role scopes (co_parent / helper / confinement_nanny / driver / grandparent) set expectations from day one, with invitation screens spelling permissions in plain language.",
        "Platform and servers: single server source for plan prices; JSON export when data copy is ready; role-unauthorised links land or deny cleanly (role-landing) instead of fake clickable menus.",
        "Licensed partner agencies (helper-hiring New Scope): perform actual matching under EA licensing rules while Aimeee provides a needs-intake surface within contract limits; financial referrals only happen after separate opt-in consent.",
    ],
}

CHAPTER_DESC_EN = {
    "ch1": "School notices, helper handoff, bilingual understanding, dad's share and driver/elder acknowledgements — cutting WhatsApp ping-pong and status phone calls.",
    "ch2": "Night fever, late-pregnancy labour, the first 30 days, an exhausted-evening task pack and AI advisor safety — rules before AI, offline resilience, and honest D11 deferrals.",
    "ch3": "Agnes's three children, Connie's merchant operations with gate staff and tutor videos, three ledgers with teen privacy, and school admissions without drilling.",
    "ch4": "Mei's low-income SEN household, the Wishes civic loop, and transparent pricing with data export and account deletion — tech that doesn't filter out families who need help most.",
}

LANGUAGE_PLAN_EN = {
    "vo_primary": "Primary voice track: natural Hong Kong Cantonese narration following manual D8 tone — warm, plain, using 你 rather than formal 您, and stating medical/privacy limits honestly without miracle claims.",
    "character_vo": "Character dialogue uses each character's real language: Cantonese for parents and grandparents; English for helper Joy (e.g. 'Seen — I can do it.' / 'I have a question about this.') with Traditional Chinese subtitles; Cantonese with English terms (QR, scan) at merchant counters.",
    "subtitles": "Every scene entry supplies both cap_zh (big on-screen line, ≤32 characters for mobile safe frame) and cap_en (English caption). vo_en gives the English translation of narration, so post-production can cut a Cantonese version and an English/bilingual-subtitle version from the same shoot without re-filming.",
    "screen_text": "Original wording inside Figma screens (e.g. 姐姐日程, 首页, 選擇AI, simplified Chinese originals such as 一个BB, or English such as 'My schedule') appears verbatim on camera — never photoshopped over in post to disguise design-draft status.",
}

TONE_RULES_EN = [
    "Open on the 'time leak' pain point before any feature pitch: e.g. 23:05 WhatsApp voice notes, reading 20 forum posts at midnight, three kids' classes colliding in taxi queues.",
    "Zero scare tactics in safety or medical scenes: no gore, no siren effects or invented mortality statistics; display system red-flag wording and DH phrasing verbatim (Karen's red line: don't frighten her, no 3 a.m. formula ads).",
    "Label heuristic estimates honestly: every 'save X minutes / fewer steps' figure carries a small corner tag '估算 · heuristic' and VO mentions these are design estimates rather than survey results.",
    "Respect caregivers and lower-income families: helpers are never surveilled (no location tracking, protected Sundays); Mei's free pass looks identical to a paid one ('free and paid tickets look identical') — never staged as charity pity.",
    "Never typecast children: never suggest human-chart or MBTI types for kids; D2 forbids deterministic labels for children and reports use strength-observation language (D6).",
]

VISUAL_GRAMMAR_EN = {
    "palette": "Palette extends the audit site and Aimeee brand: warm cream #FAF7F4, coral #D9542B, purple #7B4BA6 and mint #0E9255; motion cards use #FFFDFB backgrounds and danger confirm buttons use only #C83F55 (D10).",
    "source_badge_bug": "Small source corner badge at top-right matching the audit-site pills: purple Figma = design draft / HTML rebuild; blue Capacitor = live app capture; green LivingOS = pre-defined story / flow canon; crimson Owner/LISTEN = Owner ruling or customer instruction; amber New Scope = contract new scope; coral 推導 Est. = heuristic estimate. Viewers see at a glance where a visual comes from.",
    "three_screen_sources": [
        "Source A (blue badge 'Capacitor'): record screens from the verified HTTP-200 https://aimeee.roadlogica.com/mobile/proto/... URLs listed in each shot. Log in with demo family accounts before filming — never use real customer records.",
        "Source B (purple badge 'Figma'): capture /figma/<slug>.html or /figma/detail/<slug>.html on this site. These are audit pages / HTML rebuilds representing Figma design direction — caption them '設計稿對照 (design comparison)' rather than cutting them as 'already shipped features'.",
        "Source C (yellow dashed card '規格示意'): for pre-defined steps with no standalone Figma artboard or live route (such as parts of the offline labour master card or data-saver page), use animated wireframe cards with narration and explicit label '規格示意 · 未獨立出稿 (spec illustration — no standalone draft)' — never pass off another page as a match (same rule as ux-flows).",
    ],
    "caption_safe_area": "Place captions between the lower 18%–26% of frame so they clear phone bottom bars and Dynamic Island. Plan a vertical 9:16 primary cut (Reels / Shorts / WhatsApp sharing) plus a horizontal 16:9 presentation cut sharing the same shot list.",
}

HARD_BOUNDARIES_EN = [
    "Owner All A ruling D11 explicitly defers P06 detailed lochia tracking and P07 milk-storage capacity until backend fields and clinical copy are approved. During filming these two may appear ONLY on 'honest boundary / explanation' cards describing why they are deferred — NEVER demonstrated as shipped features; P07 thumbnails may appear as design references only with a clear 'D11 延後' label.",
    "T5-4 (financial referral, 3 person-days) and T5-5 (hire a domestic helper, 6 person-days) were added to Rev E on October 13 as M1 New Scope, with incomplete artboards and endpoints (t5-09 itself states screens/flow have no Figma yet — provisional). T5-4's core rule is 'lead 保留 30 日到期；marketing 與 referral 同意分離、預設關閉' (30-day lead expiry; marketing and referral consent separate, default off). Contract outOfScope also bars Aimeee from operating directly as an Employment Agency (EA) — helper matching goes only through licensed partner agencies. LivingOS's 13 Oct audit also found T5-4 at zero live screens then (only cost_plans / cost_facts empty tables and G-169 / G-170 gaps), so film as spec cards under New Scope.",
    "Items excluded or parked for Phase 2 under Rev E include: Exhibition module / ECA Expo (exhibitor-day can be referenced as pre-defined story canon only with a Phase 2 / outside Rev E caption), contractual pricing status of Home itself (O-45), Favourites and Albums, full commercial scope disputes on four-advisor routing, Character world / Cast / Rig Lab assets, Charter open clauses, Aimeee Club / KOL tools, DNA / fingerprint / TQC partner testing (echoing D2), non-Globaleur travel partners and in-app travel payments, financial advice, and Phase-2 Malay localisation.",
    "Non-members receive 404 rather than 403 on family resources (T2-1, no existence leakage). Helpers see only today + tomorrow and assigned or carers items (T2-3), with role copy promising we never log when they come online or open the app. Grandparents see only today's baby log (older history refused by server with 403 baby_log.out_of_scope). SEN Worries and health data are encrypted and hidden from helpers, grandparents and drivers, never used for course ads. EPDS answers belong to mum alone; self-harm signals pin an offline-visible crisis helpline card to the top.",
    "T3-2 Accept states unsigned content must not be published while noting the lead clinical reviewer account is still a placeholder (open risk) — on-screen copy should read 'clinical sign-off mechanism (lead clinical reviewer account pending)' rather than claiming all content is already doctor-approved. LISTEN-028 required removing fake CMS expert 'Miss Connie' and keeping real authors; LISTEN-015 reminds crews Agnes, Edwin and Bernard are evaluators, not user personas — separate casting and credits accordingly.",
    "Under D3 membership prices, benefits and quotas come from server /api/catalogue/membership-plans; the live '立即開通' button on /proto/vip is marked simulate (mock activation, no real charge) and that label must stay on camera. The three ledgers are separate (D1): Rice Stars loyalty points (provisional ratio, VIP 1.2× weight, 409 on insufficient balance or out of stock), reward stars (parent-confirmed, never deducted, never compared) and the pocket bank (ages 2–10 ledger, never a real bank, explicit savings allocation not auto-sweep).",
]
