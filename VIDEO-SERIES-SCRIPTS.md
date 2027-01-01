# 《媽媽嘅時間，全家一齊守》 Aimeee: Giving Mum Her Time Back

> **狀態：劇本階段（Scripts only）— 未開拍、未剪接、未渲染任何影片。** 呢份文件係完整拍攝腳本同後期規格，拍攝留待稍後執行。
>
> **網上瀏覽版：** https://aimeee.roadlogica.com/figma/video-scripts.html ｜ **UX 用戶手冊：** https://aimeee.roadlogica.com/figma/derived-ux-manual.html ｜ **全部畫面目錄：** https://aimeee.roadlogica.com/figma/sitemap.html

- **系列定位**：Aimeee 唔係叫媽媽再多做一樣功課，而係令老公、姐姐、祖父母、陪月、司機同商戶，各自喺啱嘅位置幫到手。
- **English tagline**：Aimeee is not one more chore for mum — it is how partners, helpers, grandparents, nannies, drivers and vendors each take a real share.
- **規模**：1 條預告片（EP00）＋ 15 集正片（EP01–EP15），合共 **132 個鏡頭**，總片長估算剪輯基準約 **49:46**（2986 秒，由逐個鏡頭秒數實加；實際節奏可按剪接微調）。引用 **102 個不重複 Figma 已建審核畫面**（全部有本站 `screen-thumbs/` 迷你縮圖）。
- **內容摘要**：用 15 集正片（對應全部 14 條推導用戶旅程）加 1 條預告片，展示同一個設計主張：將散落喺 WhatsApp、紙本通告、腦入面同手抄簿嘅家庭資訊，變成媽媽睇得明、幫手做得來、商戶接得住嘅共享系統。每集先演「以前點樣消耗媽媽時間」，再演「邊個角色用邊個功能接手」，最後講明現行 App 做到邊、Figma 設計意圖同 Owner 裁決到邊、邊啲屬 New Scope 或 D11 延後。

---

## 目錄 Contents

- [系列聖經 Series Bible](#series-bible)
- [正典覆蓋總表 Canon Coverage（7 Personas / 19 合約故事 / 14 推導旅程）](#canon-coverage)
- [EP00 · 預告片：媽媽嘅時間，全家一齊守（01:36）](#ep00)
- [EP01 · 通告唔再靠記性：由 WhatsApp 長圖到凌晨唔響嘅安靜時段（03:02）](#ep01)
- [EP02 · 媽媽唔做翻譯機：Joy 嘅英文 Today、三態回覆同港鐵離線日誌（03:06）](#ep02)
- [EP03 · 爸爸接手唔使傳話：Raymond 認領日程、代報名同司機接送回執（03:07）](#ep03)
- [EP04 · 凌晨 04:10 發燒：紅旗熱線離線響起，姐姐、爸媽同祖父母各有位置（03:06）](#ep04)
- [EP05 · 凌晨 02:10 陣痛：Karen 唔想再爬論壇——紅旗界線、生產卡與「我哋有變化」（03:28）](#ep05)
- [EP06 · BB 出世頭 30 日：出世登記唔錯過、單手餵奶記錄同陪月出月交接（03:04）](#ep06)
- [EP07 · 攰到冇力諗嘅晚上：5 分鐘任務包同長駐「孩子還不想做？」台階（03:03）](#ep07)
- [EP08 · 問 AI 之前先做安全分流：廣東話問答、私隱閘門同撳得郁嘅建議卡（03:28）](#ep08)
- [EP09 · 三個仔女十一個興趣班：Agnes 撞期預警、課程比較同多孩報名（03:04）](#ep09)
- [EP10 · 商戶、導師、掃碼員工同後台：少 no-show、少對數，媽媽唔使做中間人（03:33）](#ep10)
- [EP11 · 三個帳本唔亂晒：米星、獎勵星星、小銀行，同青少年自己嘅私隱界線（03:06）](#ep11)
- [EP12 · 升學唔操題、放榜零廣告：校網先後次序、PN 三策略同青少年決定權（03:07）](#ep12)
- [EP13 · Mei 的一個星期六同一個星期三：冇數據都要入到公益活動，SEN 支援去標籤（03:11）](#ep13)
- [EP14 · 「許願池」：匿名提意見唔怕重複，親眼見到一句建議變成「已推出」（03:03）](#ep14)
- [EP15 · 你的資料你作主：角色白紙黑字、透明定價、隨時匯出註銷，同 New Scope 同意邊界（03:42）](#ep15)
- [拍攝執行附錄 Production Appendix](#production-appendix)

<a id="series-bible"></a>
## 一、系列聖經 Series Bible

### 1.1 目標觀眾與用途 Audiences

| 觀眾 Audience | 點解要拍呢條片 Why |
|---|---|
| **產品、設計、Android／iOS 原生工程團隊**<br>Product, design & native Android/iOS engineers | 對白同旁白全部對應 Figma 畫面名、現行 /proto 路由、LivingOS flows／Story Accept 原文同 Owner D1–D11 裁決，拍攝剪接時知道邊個狀態係真代碼、邊個係設計意圖，唔會把規格示意當成已上線功能。<br><sub>Every scene maps to named Figma screens, /proto routes, LivingOS flow/Accept canon and Owner D1–D11 rulings so teams see what is live code versus design intent.</sub> |
| **客戶決策者、投資者、機構與學校／商戶合作夥伴**<br>Client stakeholders, partners, schools & merchant organisers | 用香港真實家庭情境講清楚點解 Aimeee 慳到媽媽時間，同時清楚展示商戶點樣減少 no-show、減少對數同自助核銷，同埋 New Scope／Phase 2 嘅商業邊界。<br><sub>Shows concrete value for families and vendors (fewer no-shows, less reconciliation, self-serve check-in) without overstating commercial scope.</sub> |
| **香港家庭觀眾（媽媽、爸爸、照顧者）與外籍照顧者社群**<br>Hong Kong families and domestic-helper communities | 旁白用自然廣東話（D8：用「你」唔用「您」），Joy 同英文介面場景保留英文對白同英文字幕，令姐姐聽得明、覺得受尊重，唔覺得被監控。<br><sub>Natural Hong Kong Cantonese narration (D8: 你 not 您) plus authentic English lines for helper Joy and English subtitles.</sub> |

### 1.2 節目格式與四輯分章 Format & Chapters

- EP00 系列預告片（由鏡頭秒數實加計算，約 1 分半）— 用 8 個快速對照場景串起全系列主張，適合喺介紹頁頂部或簡報開場播放。
- EP01–EP15 共 15 集正片：每集由 8–9 個鏡頭組成，長度由逐個鏡頭秒數實加計算（一般約 2 分 35 秒至 3 分 35 秒），分四輯編排，完整覆蓋手冊全部 14 條推導旅程（j1–j14）與全部 19 條預定義合約故事（T2-1–T5-5）。

| 輯數 Chapter | 主題 Theme | 劇集 Episodes | 說明 Description |
|---|---|---|---|
| 第一輯：交接與分工 — 媽媽唔使再做唯一傳話人<br>Chapter 1 · Handoff & Shared Load | — | [EP00](#ep00)、[EP01](#ep01)、[EP02](#ep02)、[EP03](#ep03) | 處理通告、姐姐交接、雙語理解、爸爸接手與司機／長者回執，減少 WhatsApp 來回同查問電話。<br><sub>School notices, helper handoff, bilingual understanding, dad's share and driver/elder acknowledgements — cutting WhatsApp ping-pong and status phone calls.</sub> |
| 第二輯：安全、孕產與成長 — 護理時刻唔賣嘢、唔嚇人<br>Chapter 2 · Safety, Pregnancy & Growth | — | [EP04](#ep04)、[EP05](#ep05)、[EP06](#ep06)、[EP07](#ep07)、[EP08](#ep08) | 凌晨發燒、孕晚期陣痛、初生 30 日、攰透嘅夜晚任務包，加埋 AI 顧問安全分流——安全規則先於 AI、離線可用、D11 未成熟功能誠實延後。<br><sub>Night fever, late-pregnancy labour, the first 30 days, an exhausted-evening task pack and AI advisor safety — rules before AI, offline resilience, and honest D11 deferrals.</sub> |
| 第三輯：課外、金錢與商戶 — 由報名到核銷一條龍協作<br>Chapter 3 · Activities, Money & Vendors | — | [EP09](#ep09)、[EP10](#ep10)、[EP11](#ep11)、[EP12](#ep12) | Agnes 三孩撞期、Connie 商戶同掃碼員工同導師內容、三帳本同青少年私隱、升學選校唔操題。<br><sub>Agnes's three children, Connie's merchant operations with gate staff and tutor videos, three ledgers with teen privacy, and school admissions without drilling.</sub> |
| 第四輯：公平、被聽見與數據自主<br>Chapter 4 · Equity, Voice & Data Autonomy | — | [EP13](#ep13)、[EP14](#ep14)、[EP15](#ep15) | Mei 基層 SEN 家庭、改善意見許願池、會員透明定價與資料匯出／註銷——科技唔應該篩走最需要幫忙嘅家庭。<br><sub>Mei's low-income SEN household, the Wishes civic loop, and transparent pricing with data export and account deletion — tech that doesn't filter out families who need help most.</sub> |

### 1.3 劇集總表 Episode List & Runtimes（由鏡頭秒數實加）

| 編號 | 劇名（中／英） | 預計片長 Runtime | 鏡頭數 | 主角／覆蓋角色 Personas | 對應推導旅程 | 主要預定義故事 |
|---|---|---|---|---|---|---|
| [00](#ep00) | **預告片：媽媽嘅時間，全家一齊守**<br>Series Trailer · Giving Mum Her Time Back | **01:36**（96s） | 8 | P01 媽媽、P06 姐姐、P05 爸爸、P12 商戶、P04 SEN 媽媽、P02 孕產媽 | j1、j3 | （personas／flows／LISTEN 正典） |
| [01](#ep01) | **通告唔再靠記性：由 WhatsApp 長圖到凌晨唔響嘅安靜時段**<br>School Notices Without the Mental Load | **03:02**（182s） | 8 | P01 媽媽、P05 爸爸、P06 姐姐 | （流程正典主導） | T2-5、T2-6 |
| [02](#ep02) | **媽媽唔做翻譯機：Joy 嘅英文 Today、三態回覆同港鐵離線日誌**<br>Mum Stops Being the Translator · Joy's English Today | **03:06**（186s） | 8 | P01 媽媽、P06 姐姐 | j1、j2 | T2-4、T2-3 |
| [03](#ep03) | **爸爸接手唔使傳話：Raymond 認領日程、代報名同司機接送回執**<br>Dad Takes a Real Share · Pickups, Registration & Driver Updates | **03:07**（187s） | 8 | P05 爸爸、P01 媽媽、P10 司機、P09 祖父母 | j3 | T4-1、T4-2 |
| [04](#ep04) | **凌晨 04:10 發燒：紅旗熱線離線響起，姐姐、爸媽同祖父母各有位置**<br>04:10 Fever Night · Red Flags, Logs & Calm Family Roles | **03:06**（186s） | 8 | P06 姐姐、P01 媽媽、P05 爸爸、P09 祖父母 | j4 | （personas／flows／LISTEN 正典） |
| [05](#ep05) | **凌晨 02:10 陣痛：Karen 唔想再爬論壇——紅旗界線、生產卡與「我哋有變化」**<br>02:10 Contractions · Karen's Calm Path Through Labour | **03:28**（208s） | 9 | P02 孕產媽 | j7、j14 | （personas／flows／LISTEN 正典） |
| [06](#ep06) | **BB 出世頭 30 日：出世登記唔錯過、單手餵奶記錄同陪月出月交接**<br>The First 30 Days · Feeds at 3 a.m. and a Smooth Handover | **03:04**（184s） | 8 | P02 孕產媽、P08 陪月、P05 爸爸、P06 姐姐 | j8 | T5-1、T2-2 |
| [07](#ep07) | **攰到冇力諗嘅晚上：5 分鐘任務包同長駐「孩子還不想做？」台階**<br>Too Tired to Plan · The 5-Minute Task Pack Exit Ramp | **03:03**（183s） | 8 | P01 媽媽、P05 爸爸、P04 SEN 媽媽 | j5 | T3-2 |
| [08](#ep08) | **問 AI 之前先做安全分流：廣東話問答、私隱閘門同撳得郁嘅建議卡**<br>Safety Before AI · Cantonese Answers That Turn Into Action | **03:28**（208s） | 9 | P01 媽媽、P04 SEN 媽媽、P05 爸爸 | j9 | T3-1、T5-2 |
| [09](#ep09) | **三個仔女十一個興趣班：Agnes 撞期預警、課程比較同多孩報名**<br>Three Kids, Eleven Classes · Clash Warnings & Clean Checkout | **03:04**（184s） | 8 | P03 三孩媽、P05 爸爸、P06 姐姐、P10 司機 | j3 | （personas／flows／LISTEN 正典） |
| [10](#ep10) | **商戶、導師、掃碼員工同後台：少 no-show、少對數，媽媽唔使做中間人**<br>The Vendor Side · Check-in Scans, Clear Prices & Platform Governance | **03:33**（213s） | 9 | P12 商戶、P11 核銷員、P13 平台後台、P03 三孩媽、P06 姐姐 | j3 | T4-3 |
| [11](#ep11) | **三個帳本唔亂晒：米星、獎勵星星、小銀行，同青少年自己嘅私隱界線**<br>Three Ledgers, Never Mixed · Teen Boundaries Included | **03:06**（186s） | 8 | P01 媽媽、P05 爸爸、P07 青少年 | j6 | T5-3 |
| [12](#ep12) | **升學唔操題、放榜零廣告：校網先後次序、PN 三策略同青少年決定權**<br>Admissions Without Drilling · Verified Dates & Quiet Results Day | **03:07**（187s） | 8 | P05 爸爸、P07 青少年、P01 媽媽 | j11 | T3-4、T3-3 |
| [13](#ep13) | **Mei 的一個星期六同一個星期三：冇數據都要入到公益活動，SEN 支援去標籤**<br>Mei's Saturday and Wednesday · Dignity on 5GB and an Old Phone | **03:11**（191s） | 8 | P04 SEN 媽媽、P09 祖父母 | j13 | （personas／flows／LISTEN 正典） |
| [14](#ep14) | **「許願池」：匿名提意見唔怕重複，親眼見到一句建議變成「已推出」**<br>The Wishing Well · Anonymous Ideas That Actually Ship | **03:03**（183s） | 8 | P01 媽媽、P07 青少年、P13 平台後台 | j10 | T4-4 |
| [15](#ep15) | **你的資料你作主：角色白紙黑字、透明定價、隨時匯出註銷，同 New Scope 同意邊界**<br>Your Family, Your Data · Honest Pricing, Export, Delete & Consent | **03:42**（222s） | 9 | P01 媽媽、P05 爸爸、P06 姐姐、P12 商戶 | j12 | T2-1、T5-4、T5-5 |

### 1.4 語言與字幕計劃 ZH-HK / English Language Plan

- 主聲道：香港廣東話旁白（貼近手冊 D8 語氣：親切、白話、用「你」，唔用公文式「您」；醫療同私隱用白話講清楚限制，唔包裝成奇蹟）。
  - EN: Primary voice track: natural Hong Kong Cantonese narration following manual D8 tone — warm, plain, using 你 rather than formal 您, and stating medical/privacy limits honestly without miracle claims.
- 角色對白跟角色真實語言：媽媽／爸爸／祖父母講廣東話；工人姐姐 Joy 講英文（例如 “Seen — I can do it.”／“I have a question about this.”）並配繁中字幕；商戶前線講廣東話夾英文術語（QR、scan）。
  - EN: Character dialogue uses each character's real language: Cantonese for parents and grandparents; English for helper Joy (e.g. 'Seen — I can do it.' / 'I have a question about this.') with Traditional Chinese subtitles; Cantonese with English terms (QR, scan) at merchant counters.
- 每個鏡頭劇本表同時列出 `cap_zh`（畫面大字字幕，≤32 字，適合手機短片安全框）同 `cap_en`（英文字幕）。旁白備 `vo_en` 英文翻譯稿，後期可剪一條全廣東話版同一條全英文／雙語字幕版，唔使重拍。
  - EN: Every scene entry supplies both cap_zh (big on-screen line, ≤32 characters for mobile safe frame) and cap_en (English caption). vo_en gives the English translation of narration, so post-production can cut a Cantonese version and an English/bilingual-subtitle version from the same shoot without re-filming.
- Figma 畫面內嘅原文（例如 `姐姐日程`、`首页`、`選擇AI`、簡體原文 `一个BB` 或英文 `"My schedule"`）保持原樣出鏡，唔喺後期改字掩飾設計稿現狀。
  - EN: Original wording inside Figma screens (e.g. 姐姐日程, 首页, 選擇AI, simplified Chinese originals such as 一个BB, or English such as 'My schedule') appears verbatim on camera — never photoshopped over in post to disguise design-draft status.

### 1.5 語氣與價值規則 Tone Rules（跟 D8 語感與 Aimeee 紅線）

- 先演痛點嘅「時間黑洞」，唔一開頭賣功能：例如 23:05 WhatsApp 長語音、凌晨論壇爬 20 個 post、三個興趣班撞車趕的士。
  - EN: Open on the 'time leak' pain point before any feature pitch: e.g. 23:05 WhatsApp voice notes, reading 20 forum posts at midnight, three kids' classes colliding in taxi queues.
- 安全與醫療場景零嚇人手法：唔用血腥、紅色警報音效或虛構死亡統計；照抄系統紅旗字句同衛生署原文（Karen 紅線：唔好嚇人、唔好凌晨推奶粉廣告）。
  - EN: Zero scare tactics in safety or medical scenes: no gore, no siren effects or invented mortality statistics; display system red-flag wording and DH phrasing verbatim (Karen's red line: don't frighten her, no 3 a.m. formula ads).
- 誠實標示推導估算：所有「慳 X 分鐘／慳幾步」字幕角落必加 `估算 · heuristic` 細字，旁白亦講明係設計估算而非實測調查。
  - EN: Label heuristic estimates honestly: every 'save X minutes / fewer steps' figure carries a small corner tag '估算 · heuristic' and VO mentions these are design estimates rather than survey results.
- 尊重照顧者與弱勢家庭：姐姐唔被監控（無位置追蹤、星期日免打擾）、Mei 攞免費票外觀同付費票一樣（`free and paid tickets look identical`），唔拍成施捨。
  - EN: Respect caregivers and lower-income families: helpers are never surveilled (no location tracking, protected Sundays); Mei's free pass looks identical to a paid one ('free and paid tickets look identical') — never staged as charity pity.
- 小朋友唔被定型：唔講「你個仔係邊種人類圖／MBTI」；D2 禁止兒童定型標籤，報告用強項觀察語言（D6）。
  - EN: Never typecast children: never suggest human-chart or MBTI types for kids; D2 forbids deterministic labels for children and reports use strength-observation language (D6).

### 1.6 視覺文法與來源角標 Visual Grammar & Source Badges

- **色票 Palette**：延續審核站與 Aimeee 視覺：暖米白 `#FAF7F4`、珊瑚橙 `#D9542B`、紫 `#7B4BA6`、薄荷綠 `#0E9255`；字卡背景用 `#FFFDFB`，危險確認色只用 `#C83F55`（D10）。
  - EN: Palette extends the audit site and Aimeee brand: warm cream #FAF7F4, coral #D9542B, purple #7B4BA6 and mint #0E9255; motion cards use #FFFDFB backgrounds and danger confirm buttons use only #C83F55 (D10).
- **來源角標 Source badge bug**：畫面右上角放細小來源角標（同審核站彩色藥丸一致）：紫色 `Figma`＝設計稿／HTML 重建畫面；藍色 `Capacitor`＝現行 App 實錄；綠色 `LivingOS`＝預定義故事／流程正典；紅色 `Owner/LISTEN`＝Owner 裁決或客戶指示；琥珀 `New Scope`＝合約新範圍；珊瑚 `推導 Est.`＝推論估算。觀眾一眼分辦「畫面從哪來」。
  - EN: Small source corner badge at top-right matching the audit-site pills: purple Figma = design draft / HTML rebuild; blue Capacitor = live app capture; green LivingOS = pre-defined story / flow canon; crimson Owner/LISTEN = Owner ruling or customer instruction; amber New Scope = contract new scope; coral 推導 Est. = heuristic estimate. Viewers see at a glance where a visual comes from.
- **三種屏幕錄製來源 Three screen sources**：
  - 來源 A（藍角標 Capacitor 實錄）：用劇本列明已實測 HTTP 200 嘅 `https://aimeee.roadlogica.com/mobile/proto/...` 連結錄屏。拍前用演示家庭帳號登入，唔好用真人客戶資料。
    - EN: Source A (blue badge 'Capacitor'): record screens from the verified HTTP-200 https://aimeee.roadlogica.com/mobile/proto/... URLs listed in each shot. Log in with demo family accounts before filming — never use real customer records.
  - 來源 B（紫角標 Figma 設計稿）：用 `/figma/<slug>.html` 或 `/figma/detail/<slug>.html` 錄製。呢啲係本站審核頁／HTML 重建，代表 Figma 設計方向；字幕標「設計稿對照」，唔好剪接成「已上線功能」。
    - EN: Source B (purple badge 'Figma'): capture /figma/<slug>.html or /figma/detail/<slug>.html on this site. These are audit pages / HTML rebuilds representing Figma design direction — caption them '設計稿對照 (design comparison)' rather than cutting them as 'already shipped features'.
  - 來源 C（黃色虛線卡 規格示意）：預定義流程（例如離線生產卡某個分支、慳數據模式專頁）未見獨立 Figma 畫面／現行路由時，用動畫線框卡＋旁白文字交代，明寫 `規格示意 · 未獨立出稿`——絕不攞其他頁冒認（參照 ux-flows 同樣規矩）。
    - EN: Source C (yellow dashed card '規格示意'): for pre-defined steps with no standalone Figma artboard or live route (such as parts of the offline labour master card or data-saver page), use animated wireframe cards with narration and explicit label '規格示意 · 未獨立出稿 (spec illustration — no standalone draft)' — never pass off another page as a match (same rule as ux-flows).
- **字幕安全區**：字幕放喺畫面下 18%–26% 位置，避開手機底欄同 Dynamic Island；直向 9:16 主剪版（Reels／Shorts／WhatsApp 分享）＋橫向 16:9 簡報版共用同一套鏡頭表。
  - EN: Place captions between the lower 18%–26% of frame so they clear phone bottom bars and Dynamic Island. Plan a vertical 9:16 primary cut (Reels / Shorts / WhatsApp sharing) plus a horizontal 16:9 presentation cut sharing the same shot list.

### 1.7 硬邊界：D11、New Scope、Phase 2、私隱與假專家 Hard Scope & Honesty Boundaries

- **D11 醫療與產後成熟功能延後**：Owner 已批准 All A 嘅 D11 明確將 P06 惡露詳細追蹤 同 P07 母乳庫存容量 延後至後端欄位及醫護文案獲批。拍攝時呢兩項只可以喺「誠實邊界／說明卡」提及延後原因，絕對唔好當成已推出功能演示；P07 畫面縮圖只可作設計稿參考展示並加 D11 延後 字樣。
  - EN: Owner All A ruling D11 explicitly defers P06 detailed lochia tracking and P07 milk-storage capacity until backend fields and clinical copy are approved. During filming these two may appear ONLY on 'honest boundary / explanation' cards describing why they are deferred — NEVER demonstrated as shipped features; P07 thumbnails may appear as design references only with a clear 'D11 延後' label.
- **New Scope M1 暫定範圍：理財轉介 T5-4 同請工人姐姐 T5-5**：T5-4（理財轉介，3 人天）同 T5-5（請工人姐姐，6 人天）係 10 月 13 日先加入 Rev E 嘅 M1 新範圍，原稿與端點未齊（t5-09 自註畫面與流程未有 Figma、屬 provisional）。T5-4 核心規則係 lead 保留 30 日到期；marketing 與 referral 同意分離、預設關閉；合約 outOfScope 亦禁止 Aimeee 以職業介紹所（EA）身分直接營運配對——請工人姐姐只能講「由合作持牌中介提供」。另外 T5-4 喺 13/10 審核時線上 0 畫面（只見 cost_plans 空表同 G-169／G-170 缺口），拍攝必須用規格示意並標 New Scope。
  - EN: T5-4 (financial referral, 3 person-days) and T5-5 (hire a domestic helper, 6 person-days) were added to Rev E on October 13 as M1 New Scope, with incomplete artboards and endpoints (t5-09 itself states screens/flow have no Figma yet — provisional). T5-4's core rule is 'lead 保留 30 日到期；marketing 與 referral 同意分離、預設關閉' (30-day lead expiry; marketing and referral consent separate, default off). Contract outOfScope also bars Aimeee from operating directly as an Employment Agency (EA) — helper matching goes only through licensed partner agencies. LivingOS's 13 Oct audit also found T5-4 at zero live screens then (only cost_plans / cost_facts empty tables and G-169 / G-170 gaps), so film as spec cards under New Scope.
- **Phase 2 泊車與合約外項目**：Rev E 排除或泊車項目包括：展覽模組 Exhibition／ECA Expo（exhibitor-day 只可作預定義故事參照，字幕必須標 Phase 2／不在 Rev E）、首頁 Home 本身嘅合約計價爭議（O-45）、收藏與相簿、四顧問分流嘅完整收費範圍爭議、Aimeee Club／KOL 工具、DNA／指紋／TQC 夥伴測試（呼應 D2）、Globaleur 以外旅遊夥伴同 App 內旅遊付款、任何財務建議、馬來西亞本地化等。
  - EN: Items excluded or parked for Phase 2 under Rev E include: Exhibition module / ECA Expo (exhibitor-day can be referenced as pre-defined story canon only with a Phase 2 / outside Rev E caption), contractual pricing status of Home itself (O-45), Favourites and Albums, full commercial scope disputes on four-advisor routing, Character world / Cast / Rig Lab assets, Charter open clauses, Aimeee Club / KOL tools, DNA / fingerprint / TQC partner testing (echoing D2), non-Globaleur travel partners and in-app travel payments, financial advice, and Phase-2 Malay localisation.
- **私隱、角色權限與反監控承諾**：非成員對家庭資源得 404 唔係 403（T2-1，唔洩露存在）；姐姐只見今日＋聽日／被指派或 carers 項目（T2-3），確認用三態而系統承諾「你唔會見到佢幾時上線、幾時打開 Aimeee 或者回覆得幾快」；祖父母只睇到「今日」寶寶日誌（翻舊數據 server 回 403 baby_log.out_of_scope）；SEN Worries 同 health 類加密，姐姐、祖父母、司機睇唔到，永不攞去做課程推薦；EPDS 答案只屬媽媽本人，自傷訊號觸發離線可見危機熱線卡置頂。
  - EN: Non-members receive 404 rather than 403 on family resources (T2-1, no existence leakage). Helpers see only today + tomorrow and assigned or carers items (T2-3), with role copy promising we never log when they come online or open the app. Grandparents see only today's baby log (older history refused by server with 403 baby_log.out_of_scope). SEN Worries and health data are encrypted and hidden from helpers, grandparents and drivers, never used for course ads. EPDS answers belong to mum alone; self-harm signals pin an offline-visible crisis helpline card to the top.
- **內容簽核與「唔好假專家」誠實規則**：T3-2 Accept 明寫「未簽核內容不得出版」，同時註明臨床負責人帳戶當時仍為 placeholder（open risk）——拍攝時字幕用「醫護簽核機制（臨床負責人帳戶待落實）」而唔好吹成「全部已由醫生審批」。LISTEN-028 要求移除純設計假專家 Miss Connie、保留真實作者；LISTEN-015 提醒 Agnes／Edwin／Bernard 係評審者唔係用戶 persona——拍片選角同署名要分清。
  - EN: T3-2 Accept states unsigned content must not be published while noting the lead clinical reviewer account is still a placeholder (open risk) — on-screen copy should read 'clinical sign-off mechanism (lead clinical reviewer account pending)' rather than claiming all content is already doctor-approved. LISTEN-028 required removing fake CMS expert 'Miss Connie' and keeping real authors; LISTEN-015 reminds crews Agnes, Edwin and Bernard are evaluators, not user personas — separate casting and credits accordingly.
- **金錢、收費與會員模擬**：D3 會員價錢／權益／配額以 server /api/catalogue/membership-plans 為準；現行 /proto/vip 嘅「立即開通」標明 simulate 模擬開通唔真扣錢，拍攝時要出呢個標籤。三帳本（D1）分開：米星積分（比率 provisional、VIP 1.2× 加權、缺貨或餘額不足 409）、獎勵星星（家長確認、未完成唔扣唔比較）、小銀行（2–10 歲記帳本唔係真銀行、儲蓄明確分配非自動）。
  - EN: Under D3 membership prices, benefits and quotas come from server /api/catalogue/membership-plans; the live '立即開通' button on /proto/vip is marked simulate (mock activation, no real charge) and that label must stay on camera. The three ledgers are separate (D1): Rice Stars loyalty points (provisional ratio, VIP 1.2× weight, 409 on insufficient balance or out of stock), reward stars (parent-confirmed, never deducted, never compared) and the pocket bank (ages 2–10 ledger, never a real bank, explicit savings allocation not auto-sweep).

<a id="canon-coverage"></a>
## 二、正典覆蓋證明 Canon Coverage Matrices

### 2.1 7 個預定義 personas.json 角色原話覆蓋（全部 verbatim quote 各展示一次）

| personas.json ID | 姓名 | 原話 Quote（一字不改） | 展示集數 |
|---|---|---|---|
| `hoiyi` | Hoiyi Chan 陳凱怡 | 「我唔係要多一個 app 話我知仲有咩未做——我要有人幫我做埋佢。」 | [EP00](#ep00) |
| `karen` | Karen Lau 劉嘉欣 | 「我想知咩係正常，咩要即刻去醫院——唔好淨係同我講「請諮詢醫生」。」 | [EP05](#ep05) |
| `agnes` | Agnes Ho 何雅詩 | 「三個仔女，十一個興趣班，我要一眼睇晒邊個幾點喺邊度。」 | [EP09](#ep09) |
| `raymond` | Raymond Tsang 曾偉明 | 「我想幫阿女，但佢唔想我睇晒佢啲嘢。」 | [EP03](#ep03) |
| `mei` | Mei Wong 黃美玲 | 「免費嘅嘢我最想要，但唔好搞到我好似乞人咁。」 | [EP13](#ep13) |
| `joy` | Joy Dela Cruz | 「Ma'am tells me on WhatsApp at 11 p.m. I need to know before I sleep, not at 7 when Lucy is crying.」 | [EP02](#ep02) |
| `connie` | Connie Yip 葉詠詩 | 「我要少啲 no-show、少啲對數，多啲真係啱我哋嘅家長。」 | [EP10](#ep10) |

### 2.2 19 條預定義合約故事（T2-1–T5-5）覆蓋（全部 userStory 與 Accept 原文）

| 故事 ID | 標題 | User Story 原話 | 劇集連結 |
|---|---|---|---|
| `T2-1` | 建立帳戶並加入家庭 | 作為家長，我想用電話號碼登入並組成家庭，咁之後家人先有一個共同空間。 | [EP15](#ep15) |
| `T2-2` | 新增孩子檔案 | 作為家長，我想為每個孩子建檔，報名同報告先有對象。 | [EP06](#ep06) |
| `T2-3` | 家庭行事曆（週／日） | 作為家長，我想一眼看到全家的週，並能深入單一日行程。 | [EP02](#ep02) |
| `T2-4` | 交接給照顧者 | 作為家長，我想把一件事交畀工人姐姐，並知道佢知唔知。 | [EP02](#ep02) |
| `T2-5` | AI 匯入家庭行程 | 作為家長，我想把 WhatsApp 通告變成行程，但唔想 AI 亂寫入我個曆。 | [EP01](#ep01) |
| `T2-6` | 通知與安靜時段 | 作為家長，我想凌晨唔收通知，但交接讀妥唔會漏。 | [EP01](#ep01) |
| `T3-1` | 問教養問題，攞到可核實答案 | 作為家長，我想問「點解佢唔肯做功課」，答案要有來源同分級。 | [EP08](#ep08) |
| `T3-2` | 專家資源與任務包 | 作為家長，我想攞有專業資歷簽核嘅內容，並可以直接變成今晚的行動。 | [EP07](#ep07) |
| `T3-3` | 天賦報告 | 作為家長，我想為孩子生成天賦報告（結果版 f005 / 未測版 f004）。 | [EP12](#ep12) |
| `T3-4` | 搵學校、排升學 | 作為家長，我想按校網/學費/語言篩學校，然後有一條可追蹤嘅申請清單。 | [EP12](#ep12) |
| `T4-1` | 由發現到報名 | 作為家長，我想由首頁一路行到「報名 → 數量 → 參賽者 → 支付 → 憑證」。 | [EP03](#ep03) |
| `T4-2` | 我的訂單與憑證 | 作為家長，我想隨時搵返憑證同證書。 | [EP03](#ep03) |
| `T4-3` | 商戶刊登、場次、掃描、結算 | 作為商家，我想刊登、看名額、掃碼核銷、對帳。 | [EP10](#ep10) |
| `T4-4` | 平台內容治理 | 作為平台，我想內容有審核簽核先出版。 | [EP14](#ep14) |
| `T5-1` | 懷孕與寶寶記錄 | 作為孕婦，我想追週數同產檢；照顧者可以幫手記日志。 | [EP06](#ep06) |
| `T5-2` | AI 旅遊 | 作為家長，我想講吓想要咩旅程，攞到可預訂嘅行程。 | [EP08](#ep08) |
| `T5-3` | 米星賺取與兌換 | 作為家長，我想因家庭行動賺米星，並喺商城兌換。 | [EP11](#ep11) |
| `T5-4` | 理財轉介 | 作為家長，我想喺明確同意之後先有人接觸我。 | [EP15](#ep15) |
| `T5-5` | 請工人姐姐 | 作為家長，我想講需求然後配對。 | [EP15](#ep15) |

### 2.3 14 條推導旅程（j1–j14）覆蓋

| 旅程 ID | 手冊旅程名稱 | 劇集連結 |
|---|---|---|
| `j1` | 清晨交接鏈：媽媽 7:45 開會前交低任務，姐姐地鐵站離線確認，爸爸放工接手 | [EP02](#ep02) |
| `j2` | 雙語家庭唔再靠媽媽做翻譯機：中文吩咐 → 英文理解 → 英文回覆 → 誠實原文核對 | [EP02](#ep02) |
| `j3` | 周末比賽報名到入場：爸爸代報名 → 姐姐攞獨立票券送賽 → 門市掃碼 → 電子證書 | [EP10](#ep10) |
| `j4` | 凌晨發燒與換更接力：姐姐記體溫用藥 → 紅旗提示求醫 → 媽媽同爸爸接手，祖父母只看今日 | [EP04](#ep04) |
| `j5` | 媽媽攰到冇力諗：5 分鐘親子遊戲任務包，小朋友唔肯玩都有台階落 | [EP07](#ep07) |
| `j6` | 三個帳本唔亂晒：獎勵星星、小銀行零用錢同米星積分各歸各位 | [EP11](#ep11) |
| `j7` | 孕期安心週記：一撳心情打卡 → 孕吐次數記錄 → 醫護簽核週知識 → 全家一齊準備待產 | [EP05](#ep05) |
| `j8` | BB 出世後嘅頭 30 日：出世登記唔好錯過、餵奶快記、夜更接力、衛生署疫苗表 | [EP06](#ep06) |
| `j9` | 幫媽媽諗好一步嘅 AI 顧問：先過安全關 → 廣東話理解 → 一撳執行推薦卡 | [EP08](#ep08) |
| `j10` | 「許願池」公民參與：匿名提意見 → 不怕重複或洩私 → 投票 → 親眼見到「已推出」 | [EP14](#ep14) |
| `j11` | 面試升學唔操題：PN 決策樹三策略、校網先後順序與放榜日零廣告 | [EP12](#ep12) |
| `j12` | 家庭行政與數據自主：三種「成員／檔案／文件」分清、會員升級透明、隨時匯出或註銷 | [EP15](#ep15) |
| `j13` | Mei 的一個星期日與星期三：冇數據都要入到公益活動，仔女有擔心有免費出路 | [EP13](#ep13) |
| `j14` | 凌晨 02:10 陣痛與不可預測嘅轉變：Karen 嘅離線生產卡同「我哋有變化」 | [EP05](#ep05) |

---

<a id="ep00"></a>
## EP00 · 預告片：媽媽嘅時間，全家一齊守
**Series Trailer · Giving Mum Her Time Back** ｜ 所屬：第一輯：交接與分工 — 媽媽唔使再做唯一傳話人

- **片長 Runtime**：**01:36**（96 秒 · 8 個鏡頭，逐鏡秒數實加）
- **手冊角色 Personas**：P01 媽媽（[手冊](https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p1)）、P06 姐姐（[手冊](https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p6)）、P05 爸爸（[手冊](https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p5)）、P12 商戶（[手冊](https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p12)）、P04 SEN 媽媽（[手冊](https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p4)）、P02 孕產媽（[手冊](https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p2)）
- **正典對照 Canon refs**：合約故事 — ｜ 預定義流程 helper-handoff, notice-to-calendar, merchant-ops ｜ 規則／指示 D3, D5, D6, D11
- **來源標籤 Source pills**：LivingOS、Capacitor、Figma、Owner/LISTEN

**本集故事主線 Premise**：90 秒快剪預告：由晚上 23:05 嘅 WhatsApp 通知海，切到一個每個人都有自己角色介面、各司其職嘅家庭——預告 15 集正片用戶故事。

*English premise*: A 90-second fast-cut trailer opening on a 23:05 WhatsApp flood and cutting to a family where every helper has their own calm role view — previewing 14 user-story episodes.

### 省時估算 Time Saved（Heuristic Estimates — 全部為推論估算，非問卷實測）

- 推論估算（heuristic estimate）：將通告翻查、重複打字翻譯、代報名重填同查問電話合計，每個家庭每星期可慳返數個鐘嘅碎片化溝通（估算值，非問卷統計）。
  - EN: Heuristic estimate (not survey data): combining notice hunting, repeated translation typing, re-filling registration forms and check-in calls, a family could save hours of fragmented communication per week (estimate).
- 推論估算：一張通告由翻群組＋轉發 4–5 人壓縮成影相＋確認一次入曆，每份慳約 5–10 分鐘（估算）。
  - EN: Heuristic estimate: compressing one school notice from hunting a group chat and forwarding to 4–5 people into photo + one confirmation into a shared calendar saves roughly 5–10 minutes per notice (estimate).

### 其他人點樣幫手 How Others Help

- 爸爸（co_parent）：認領日程、代報名重用孩子檔案、共享訂單票券——唔使媽媽截圖轉發。
  - EN: Partner / dad (co_parent): claims calendar items, registers children by reusing saved profiles and shares family orders — so mum doesn't forward screenshots.
- 姐姐（helper／陪月 nanny）：英文 Today 三態回覆、離線照顧日誌，星期日放假唔被工作訊息打擾。
  - EN: Helper (Joy) / confinement nanny: replies in English Today with three clear states, logs care offline, and is never disturbed by work messages on rest days.
- 祖父母／司機／驗票員：長者三個大掣回覆、司機已接／已到回執、商戶前線 QR 掃碼核銷，各自只見自己權限範圍。
  - EN: Grandparents / driver / check-in staff: elders tap three large reply buttons, drivers tap Picked up / Arrived, gate staff scan QR — each seeing only what their permission allows.
- 商戶與主辦方：價錢課表寫清、名額實時核對、賽後自助發證書，減少媽媽私訊追問。
  - EN: Merchants and organisers: publish clear prices and timetables, verify real capacity at checkout and upload certificates themselves — reducing mum's chase messages.

### 現行實作、設計意圖與範圍邊界 Scope & Honesty Notes

> 預告片內所有手機畫面都用本站 Figma 審核頁或現行 Capacitor 頁實錄，右上角標來源角標；涉及預定義未獨立出稿嘅步驟只用明確黃色虛線「規格示意」卡，唔冒認已上線。P06 惡露與 P07 母乳庫存容量按 D11 明確延後，預告唔展示為已推出功能。
>
> **EN**: All phone screens in this trailer are captured from this site's Figma audit pages or the live Capacitor app, badged by source in the top-right corner. Steps from pre-defined flows that have no standalone artboard appear only on clearly labelled yellow dashed 'spec illustration' cards — never faked as live features. P06 lochia detail and P07 milk-storage capacity are deferred under D11 and are never shown as shipped features in the trailer.

### 本集引用正典原文 Verbatim Canon Evidence（LivingOS／personas.json／flows.json／預定義域故事）

- **預定義原型原話（`personas.json` id `hoiyi` · LivingOS）**：「我唔係要多一個 app 話我知仲有咩未做——我要有人幫我做埋佢。」
  - 角色：Hoiyi Chan 陳凱怡 ｜ 紅線（原文）：Selling her family's data to insurers or banks without asking; A push notification at 07:00 on a Saturday; Being told Lucy is 'weak' at something
  - 手冊章節：https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p1
- **flows.json 預定義流程 `helper-handoff`（Handing tomorrow to the helper）**：Goal 原話 = Joy knows tomorrow's plan, in English, before she goes to sleep; Hoiyi knows she has seen it.；Trigger = 21:40 — Po Po cannot pick Lucy up tomorrow, and it is photo day at KG.
- **flows.json 預定義流程 `notice-to-calendar`（School notice to calendar）**：Goal 原話 = From notice to confirmed dates and to-dos in under a minute, with nothing added that she did not check.；Trigger = A paper notice comes home in the school bag, or a PDF lands in a WhatsApp group.
- **flows.json 預定義流程 `merchant-ops`（Merchant: publish, check in, hand out certificates, follow up leads）**：Goal 原話 = Less admin, fewer no-shows, clean settlement and consented leads.；Trigger = A new term, a competition, or an Expo booth.

### 逐鏡頭拍攝劇本 Scene-by-Scene Shooting Script

#### 鏡頭 1 · 00:00–00:12（12 秒）· 實拍情境

- **鏡頭性質／英文 Shot type**：實拍情境 / Live action
- **畫面與動作 Visual & Camera (ZH)**：夜晚 23:05，太古一間細客廳只開一盞檯燈。Hoiyi 瞓喺沙發上，手機 WhatsApp 群組不斷彈出老師長語音、PDF 通告同其他家長嘅『收到』。特寫手機螢幕反光映喺佢眼鏡片，桌面仲有未簽嘅紙本回條。鏡頭由手機慢慢拉遠，字幕打出佢嘅心声。
- **Visual & Camera (English)**：11:05 p.m. in a small Quarry Bay living room lit by one table lamp. Hoiyi is on the sofa while her phone pings non-stop with WhatsApp group voice notes, PDF notices and endless 'noted' replies. Close-up on phone glare reflected in her glasses and an unsigned paper reply slip on the table. Camera slowly pulls back as on-screen text lands.
- **旁白 VO（香港廣東話）**：「晚上十一點零五分，通告仲喺度嚟。校網、eNotice、紙本回條、群組語音——每一樣都好似要媽媽一個人接住。」
- **旁白英文對照 VO (English)**：11:05 pm — and the notices are still coming. School eNotices, paper forms, voice notes — all landing on one person.
- **畫面大字字幕 Caption ZH**：**深夜 23:05 · 通告仲喺度嚟**
- **英文字幕 Caption EN**：23:05 · The notices never stop
- **音效／音樂 Sound**：手機連續震動聲，背景冰箱低鳴，鋼琴單音淡入

#### 鏡頭 2 · 00:12–00:23（11 秒）· Figma 設計稿對照錄製

- **鏡頭性質／英文 Shot type**：Figma 設計稿對照錄製 / Figma design comparison capture
- **畫面與動作 Visual & Camera (ZH)**：畫面切到 Hoiyi 引用卡字卡（白底珊瑚左邊線，粗體原話），背景虛化播放 v1-home 首頁審核頁緩慢向上捲。角標：LivingOS 綠色。
- **Visual & Camera (English)**：Cut to Hoiyi's quote card (white card with coral left bar, bold verbatim quote), over a softly blurred slow scroll of the v1-home audit page. Top-right corner badge: green LivingOS.
  - Figma 畫面：**「首页」**（圖層名：首页 ｜ 英文：Home · Main） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-home.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-home.html) · 縮圖 `screen-thumbs/v1-home.webp`
- **旁白 VO（香港廣東話）**：「Hoiyi 喺預定義角色檔案入面講過一句好真嘅話：我唔係想多一個 App 話我知仲有咩未做——我要有人幫我做埋佢。」
- **旁白英文對照 VO (English)**：Hoiyi's pre-defined persona says it best: I don't need another app telling me what's undone. I need someone to actually help do it.
- **畫面大字字幕 Caption ZH**：**「我要有人幫我做埋佢」**
- **英文字幕 Caption EN**："I need someone to actually do it with me."
- **音效／音樂 Sound**：通知聲骤停，溫暖弦樂起

#### 鏡頭 3 · 00:23–00:38（15 秒）· 實拍＋手機畫面分屏

- **鏡頭性質／英文 Shot type**：實拍＋手機畫面分屏 / Split screen: live action + phone UI
- **畫面與動作 Visual & Camera (ZH)**：左邊實拍朝早 07:40 廚房，Hoiyi 將採購項目寫入姐姐日程；右邊手機錄屏姐姐 Joy 嘅英文 Today 介面出現新項目。鏡頭分屏同步切換，強調同一資料兩種語言。
- **Visual & Camera (English)**：Split screen: on the left, live-action 07:40 kitchen as Hoiyi enters a grocery item into the helper schedule; on the right, screen recording of Joy's English Today view receiving the new item. Switch both halves in sync to stress one shared record in two languages.
  - Figma 畫面：**「姐姐日程 · 01 每週日程」**（圖層名：姐姐日程 · 01 每週日程 ｜ 英文：Helper Schedule · Weekly Overview） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/sis-week-01.html) · [原始頁](https://aimeee.roadlogica.com/figma/sis-week-01.html) · 縮圖 `screen-thumbs/sis-week-01.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/helper` — https://aimeee.roadlogica.com/mobile/proto/helper
- **旁白 VO（香港廣東話）**：「朝早七點四十分，媽媽中文寫一次；姐姐用英文睇到安排，一撳確認。媽媽唔使再做翻譯機。」
- **旁白英文對照 VO (English)**：At 7:40 in the morning, mum writes once in Chinese. Her helper sees it in English and replies in one tap.
- **角色對白 Dialogue — Joy（英語原聲）**：我今日會買低敏奶。（英語原聲：Seen — I've got the low-allergy milk today.） ／ EN: Seen — I've got the low-allergy milk today.
- **畫面大字字幕 Caption ZH**：**中文寫一次 · 英文即時睇到**
- **英文字幕 Caption EN**：Written once in Chinese · Seen in English
- **音效／音樂 Sound**：清脆提示音一下

#### 鏡頭 4 · 00:38–00:49（11 秒）· 屏幕錄製（Capacitor 實錄）

- **鏡頭性質／英文 Shot type**：屏幕錄製（Capacitor 實錄） / Screen recording (live Capacitor)
- **畫面與動作 Visual & Camera (ZH)**：實拍港鐵車廂，Joy 喺車門旁低頭用手機，網絡圖示消失（飛行模式拍攝提示卡）。畫面插入 /proto/helper 屏幕錄製：項目 tick 離線入隊列，稍後恢復訊號自動同步。字幕標藍色 Capacitor 實錄 與 離線記真實時間。
- **Visual & Camera (English)**：Live-action inside an MTR carriage: Joy stands by the doors on her phone as signal bars drop to zero (caption notes airplane mode used for filming). Insert screen recording of /proto/helper: a tick goes into an offline queue and syncs automatically when signal returns. Caption badges it blue 'Capacitor live capture' with 'real time recorded offline'.
  - Capacitor 實錄（HTTP 200 實測）：`/proto/helper` — https://aimeee.roadlogica.com/mobile/proto/helper
- **旁白 VO（香港廣東話）**：「就算港鐵地底冇訊號，姐姐照樣剔完成；系統記低佢撳掣嗰刻嘅真實時間，有網先自動補送。」
- **旁白英文對照 VO (English)**：Even with no signal underground, Joy ticks items off. The app records the real time she tapped and syncs when back online.
- **畫面大字字幕 Caption ZH**：**冇網都記真時間 · 唔使追問**
- **英文字幕 Caption EN**：Offline queue · True tap time
- **音效／音樂 Sound**：港鐵關門聲遠去

#### 鏡頭 5 · 00:49–01:01（12 秒）· 實拍＋手機畫面分屏

- **鏡頭性質／英文 Shot type**：實拍＋手機畫面分屏 / Split screen: live action + phone UI
- **畫面與動作 Visual & Camera (ZH)**：三格快速分屏：左格爸爸喺共享日程認領接送；中格祖父母大字介面三個大圓掣（收到／想問／唔得）；右格司機零底欄接送清單撳「已接」。每格都係真實路由錄屏，配角色標籤。
- **Visual & Camera (English)**：Three-way vertical split screen: left, dad claiming a school pickup on the shared calendar; centre, grandparent large-type view tapping one of three big buttons (Got it / Question / Can't do); right, driver tapping 'Picked up' on a zero-tab pickup list. All three halves use live route captures, each labelled with the role.
  - Capacitor 實錄（HTTP 200 實測）：`/proto/calendar` — https://aimeee.roadlogica.com/mobile/proto/calendar
  - Capacitor 實錄（HTTP 200 實測）：`/proto/grandparent` — https://aimeee.roadlogica.com/mobile/proto/grandparent
  - Capacitor 實錄（HTTP 200 實測）：`/proto/driver` — https://aimeee.roadlogica.com/mobile/proto/driver
- **旁白 VO（香港廣東話）**：「爸爸認領接送，祖父母撳大掣回話「收到」，司機一撳「已接」。唔使每個人都問晒媽媽先知道做乜。」
- **旁白英文對照 VO (English)**：Dad claims a pickup, grandparents tap one big reply button, the driver taps Picked up. Nobody has to ask mum first.
- **畫面大字字幕 Caption ZH**：**每個人都有自己嘅清晰位置**
- **英文字幕 Caption EN**：Everyone has a clear place in the loop
- **音效／音樂 Sound**：三段輕快敲擊節拍

#### 鏡頭 6 · 01:01–01:13（12 秒）· 實拍＋手機畫面分屏

- **鏡頭性質／英文 Shot type**：實拍＋手機畫面分屏 / Split screen: live action + phone UI
- **畫面與動作 Visual & Camera (ZH)**：快切三組畫面：比賽報名頁（v1-competition-detail-open）→ 門市職員掃 QR 後票券變灰階「憑證已核銷」（v1-order-voucher-verified）→ 家長電子證書頁（v1-my-competition-certificate）。每段標明角標。
- **Visual & Camera (English)**：Rapid three-shot montage: competition detail page (v1-competition-detail-open) → gate staff scanning a QR pass turning it greyscale '憑證已核銷' redeemed (v1-order-voucher-verified) → parent certificate page (v1-my-competition-certificate). Source corner badge on every segment.
  - Figma 畫面：**「比赛详情-報名中」**（圖層名：比赛详情-報名中 ｜ 英文：Competition Detail · Registration Open） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-competition-detail-open.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-competition-detail-open.html) · 縮圖 `screen-thumbs/v1-competition-detail-open.webp`
  - Figma 畫面：**「訂單詳情-憑證已核銷」**（圖層名：訂單詳情-憑證已核銷 ｜ 英文：Order Detail · Voucher Redeemed） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-order-voucher-verified.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-order-voucher-verified.html) · 縮圖 `screen-thumbs/v1-order-voucher-verified.webp`
  - Figma 畫面：**「我的比賽-比賽證書」**（圖層名：我的比賽-比賽證書 ｜ 英文：Certificate of Participation） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-my-competition-certificate.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-my-competition-certificate.html) · 縮圖 `screen-thumbs/v1-my-competition-certificate.webp`
- **旁白 VO（香港廣東話）**：「商戶價錢課表寫清楚，職員掃碼幾秒核銷；姐姐拎住獨立門票帶小朋友入場，主辦方賽後直接上架證書。」
- **旁白英文對照 VO (English)**：Clear prices and schedules from vendors, a quick scan at the door, and certificates uploaded straight to the family.
- **畫面大字字幕 Caption ZH**：**商戶接得住 · 媽媽唔使追**
- **英文字幕 Caption EN**：Vendors step in · Mum steps back
- **音效／音樂 Sound**：掃描嗶聲

#### 鏡頭 7 · 01:13–01:25（12 秒）· 實拍＋手機畫面分屏

- **鏡頭性質／英文 Shot type**：實拍＋手機畫面分屏 / Split screen: live action + phone UI
- **畫面與動作 Visual & Camera (ZH)**：情緒轉靜：暖色慢鏡頭對比三幕——凌晨手機低光夜晚模式記錄餵奶；孕期一撳記錄心情卡；小孩玩玩具時任務頁下方長駐「孩子還不想做？」。角標紫 Figma 與藍 Capacitor 並列。
- **Visual & Camera (English)**：Shift to calm, warm slow motion contrasting three moments: a night feed logged in low-light night mode; a one-tap pregnancy mood check-in card; a task page with '孩子還不想做？' permanently visible at the bottom. Purple Figma and blue Capacitor badges side by side.
  - Figma 畫面：**「育嬰首頁 · 成長與個人記錄」**（圖層名：育嬰首頁 · 成長與個人記錄 ｜ 英文：Baby Home · Growth & Personal Log） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/yuer-babyhome.html) · [原始頁](https://aimeee.roadlogica.com/figma/yuer-babyhome.html) · 縮圖 `screen-thumbs/yuer-babyhome.webp`
  - Figma 畫面：**「孕吐記錄 · 唯一頁面實例」**（圖層名：孕吐記錄 · 唯一頁面實例 ｜ 英文：Morning Sickness / Nausea Log） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/yuer-pregnancy.html) · [原始頁](https://aimeee.roadlogica.com/figma/yuer-pregnancy.html) · 縮圖 `screen-thumbs/yuer-pregnancy.webp`
  - Figma 畫面：**「03 Day 1 · 摸摸我的小臉」**（圖層名：03 Day 1 · 摸摸我的小臉 ｜ 英文：Day 1 · Touch My Face (Multi-state)） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/task-03-day1-face.html) · [原始頁](https://aimeee.roadlogica.com/figma/task-03-day1-face.html) · 縮圖 `screen-thumbs/task-03-day1-face.webp`
- **旁白 VO（香港廣東話）**：「安全同溫度先於生意：發燒紅旗離線即刻睇到，醫護文案未批嘅功能就老實講延後，小朋友唔想做都有台階落。」
- **旁白英文對照 VO (English)**：Safety and calm come before sales: offline red-flag guidance, honest deferrals for unready features, and an exit ramp when a child says no.
- **角色對白 Dialogue — 字卡字幕（旁白）**：P06 惡露詳細追蹤與 P07 母乳庫存容量：D11 明確延後 ／ EN: P06 lochia detail & P07 milk storage: deferred under D11
- **畫面大字字幕 Caption ZH**：**安全先於商業 · 未成熟就延後**
- **英文字幕 Caption EN**：Safety before sales · Honest deferrals
- **音效／音樂 Sound**：音樂收細，留下心跳般低音

#### 鏡頭 8 · 01:25–01:36（11 秒）· 動畫字卡／規格示意

- **鏡頭性質／英文 Shot type**：動畫字卡／規格示意 / Motion card / spec illustration
- **畫面與動作 Visual & Camera (ZH)**：總結海報卡：暖米白底，中央標題《媽媽嘅時間，全家一齊守》／Aimeee: Giving Mum Her Time Back。下面列出四輯標題與 14 集索引，底部細字註明「預定義故事 × Figma 設計 × 現行 Capacitor × Owner 裁決」同 估算非實測 提示。
- **Visual & Camera (English)**：Closing title card on warm cream background: main title 《媽媽嘅時間，全家一齊守》 / Aimeee: Giving Mum Her Time Back. Below it the four chapter titles and 15-episode index; small footer credits 'Pre-defined stories × Figma design × live Capacitor × Owner rulings' and a note that savings are estimates.
  - Capacitor 實錄（HTTP 200 實測）：`/proto/home` — https://aimeee.roadlogica.com/mobile/proto/home
- **旁白 VO（香港廣東話）**：「十五集正片，十四條完整用戶旅程：慳媽媽嘅時間，令家人、照顧者同商戶，真係幫到手。」
- **旁白英文對照 VO (English)**：Fifteen feature episodes across fourteen complete user journeys — one promise: saving mum's time by helping everyone else truly help.
- **畫面大字字幕 Caption ZH**：**媽媽嘅時間，全家一齊守**
- **英文字幕 Caption EN**：Giving Mum Her Time Back — trailer + 15 feature episodes
- **音效／音樂 Sound**：主題音樂收束一個溫暖和弦

---

<a id="ep01"></a>
## EP01 · 通告唔再靠記性：由 WhatsApp 長圖到凌晨唔響嘅安靜時段
**School Notices Without the Mental Load** ｜ 所屬：第一輯：交接與分工 — 媽媽唔使再做唯一傳話人

- **片長 Runtime**：**03:02**（182 秒 · 8 個鏡頭，逐鏡秒數實加）
- **手冊角色 Personas**：P01 媽媽（[手冊](https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p1)）、P05 爸爸（[手冊](https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p5)）、P06 姐姐（[手冊](https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p6)）
- **正典對照 Canon refs**：合約故事 T2-5, T2-6 ｜ 預定義流程 notice-to-calendar, typhoon-morning, evening-digest, home-today ｜ 規則／指示 D5, D6, T2-6 held_quiet_hours
- **來源標籤 Source pills**：LivingOS、Capacitor、Figma、Owner/LISTEN

**本集故事主線 Premise**：以 Hoiyi 星期四朝早到夜晚為主線：學校兩張通告、一個改期通知、凌晨停課提示——Aimeee 將『影相 → 待確認 → 入共享日曆 → 晚間摘要』串起，而唔係叫 AI 亂改媽媽嘅日曆。

*English premise*: One Thursday in Hoiyi's life: two school notices, a date change, and an overnight alert — showing photo-to-inbox, parent confirmation, shared calendar and the quiet-hours evening digest.

### 省時估算 Time Saved（Heuristic Estimates — 全部為推論估算，非問卷實測）

- 推論估算：每份學校通告由『翻群組搵圖 → 記低日期 → 逐個家人講一次』縮成『影相入待確認 → 確認一次入共享日曆』，每份慳約 5–10 分鐘同 2–4 條 WhatsApp 往返（估算）。
  - EN: Heuristic estimate: each notice changes from 'search group chat → note date → tell each family member separately' to 'photo to inbox → confirm once into shared calendar', saving about 5–10 minutes and 2–4 WhatsApp round-trips per notice (estimate).
- 推論估算：晚間摘要一次過列出聽日最多 12 行準備事項，慳返睡前逐群重看 15–25 分鐘（估算，非實測統計）。
  - EN: Heuristic estimate: one evening digest of up to 12 lines for tomorrow's prep replaces re-reading chats before bed, saving an estimated 15–25 minutes nightly (estimate, not measured survey data).

### 其他人點樣幫手 How Others Help

- 姐姐或爸爸：見到學校通告直接影相上傳待確認收件匣，媽媽只負責最後核實日期。
  - EN: Helper Joy or dad: photographs school notices straight into the Pending Inbox so mum only handles final date confirmation.
- 爸爸 Ken：共享日曆上同樣見到已入曆嘅開放日同校服日，唔使再問 Hoiyi。
  - EN: Dad Ken: sees the confirmed Open Day and uniform day on the shared calendar too, without asking Hoiyi again.
- 系統按角色過濾通知：涉及商業活動嘅項目（`no_commerce`）永不插商業廣告入家庭日程。
  - EN: System role-filtered notifications: commercial activities marked no_commerce never insert ads into family schedule items.

### 現行實作、設計意圖與範圍邊界 Scope & Honesty Notes

> 「待確認收件匣」（`/proto/calendar/inbox`）、共享日曆與晚間摘要（`/proto/calendar/digest`）均為已實測 HTTP 200 嘅現行路由，可直接實錄；Figma 對照用 `全部日曆`（v1-calendar-all）與消息中心頁。T2-5 明確要求『唔想 AI 亂寫入我個曆』——所有拍攝都必須展示『未確認唔入曆』呢一步。預定義 `t2-07` 隊列信心條若與現行頁細節不同，字幕標明以現行路由實錄為準。
>
> **EN**: The Pending Inbox (/proto/calendar/inbox), shared calendar and evening digest (/proto/calendar/digest) are verified live routes returning HTTP 200 and can be recorded directly. Figma comparisons use All Calendars (v1-calendar-all) and the Notification Centre pages. T2-5 explicitly says 'I don't want AI writing into my calendar on its own' — every shoot must show the 'not on calendar until confirmed' step. If the pre-defined t2-07 confidence-bar queue differs in detail from the live page, captions state that live capture governs.

### 本集引用正典原文 Verbatim Canon Evidence（LivingOS／personas.json／flows.json／預定義域故事）

- **合約故事 T2-5：AI 匯入家庭行程**（LivingOS／合約預定義）
  - User Story 原話：作為家長，我想把 WhatsApp 通告變成行程，但唔想 AI 亂寫入我個曆。
  - Accept 原話：（原檔此欄留空）
  - 原檔畫面對照：t2-07「待確認隊列（信心條）」 待確認隊列（信心條）
- **合約故事 T2-6：通知與安靜時段**（LivingOS／合約預定義）
  - User Story 原話：作為家長，我想凌晨唔收通知，但交接讀妥唔會漏。
  - Accept 原話：安靜時段 held → DeliveryStatus held_quiet_hours；停課卡走 SMS 後備
  - 原檔畫面對照：t2-08「通知摘要（「Sent 22:05 · reached you 06:30」）」 通知摘要（「Sent 22:05 · reached you 06:30」）
- **flows.json 預定義流程 `typhoon-morning`（A typhoon or black-rain morning）**：Goal 原話 = Every carer knows, per child, whether school is on — and who stays home — before 07:00.；Trigger = 05:45 — the Observatory issues a Red Rainstorm Warning; or Typhoon Signal No. 3 is up.
- **flows.json 預定義流程 `evening-digest`（The evening digest: 聽日要準備）**：Goal 原話 = Whoever is on duty tomorrow knows what's coming, once, at a time that suits them.；Trigger = Every evening after the family's bedtime.
- **flows.json 預定義流程 `home-today`（Home at a glance: 今日 and 要處理）**：Goal 原話 = The adult knows today's first item, who owns it and what needs her, in five seconds — from real data.；Trigger = Any morning: a five-second glance before the school run.
- **LivingOS 預定義域故事 §3.3（Calendar & Scheduling）**：As a Parent, I need to manage family schedules with sophisticated handoff and roster features. ｜ 範例規則：Types: event, class, pickup, deadline, todo, appointment；Fields: title, start/end times, all-day flag, recurrence (rrule), exceptions
- **LivingOS 預定義域故事 §3.8（Home Screen (首頁)）**：As a family member, I need a personalized today view based on my role. ｜ 範例規則：Today's schedule (max 3 items, max 1 task per child)；"todayMore" count for items that didn't fit

### 逐鏡頭拍攝劇本 Scene-by-Scene Shooting Script

#### 鏡頭 1 · 00:00–00:22（22 秒）· 實拍情境

- **鏡頭性質／英文 Shot type**：實拍情境 / Live action
- **畫面與動作 Visual & Camera (ZH)**：朝早 07:58，鰂魚涌港鐵站閘口外。Hoiyi 一手攞咖啡一手拉 5 歲 Lucy 嘅手，手機群組 99+ 紅點。畫面特寫群組入面老師尋晚 22:40 貼嘅兩張相：一張是『下星期五開放日』海報、一張是『星期六 09:00 改期到 09:30』文字。Hoiyi 想放大張圖，下一秒畫面被『收到，唔該老師』洗上去。實拍配手機屏幕特寫框。
- **Visual & Camera (English)**：07:58 a.m. outside Quarry Bay MTR gate. Hoiyi holds a coffee in one hand and 5-year-old Lucy's hand with the other; WhatsApp shows 99+ unread. Tight insert on two images buried in the group: an Open Day poster for next Friday and a text moving Saturday 09:00 to 09:30. She tries to pinch-zoom one image as a wave of 'noted' messages washes it away. Live action with a framed screen inset.
  - Figma 畫面：**「首页」**（圖層名：首页 ｜ 英文：Home · Main） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-home.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-home.html) · 縮圖 `screen-thumbs/v1-home.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/home` — https://aimeee.roadlogica.com/mobile/proto/home
- **旁白 VO（香港廣東話）**：「下星期五開放日？ Hoiyi 尋晚瞓之前明明睇過老師張圖，而家被四十幾個『收到』淹沒晒。佢企喺閘口，靠記性記住一個日期，返到公司仲記掛住。」
- **旁白英文對照 VO (English)**：Open day next Friday? Hoiyi saw the teacher's photo last night, now buried under forty 'noted' replies. She is standing at the MTR gate holding the date in her head.
- **畫面大字字幕 Caption ZH**：**群組 99+ · 搵一個日期要好幾分鐘**
- **英文字幕 Caption EN**：99+ unread · Hunting one date takes minutes
- **音效／音樂 Sound**：港鐵廣播聲、手機群組連環提示音

#### 鏡頭 2 · 00:22–00:46（24 秒）· 屏幕錄製（Capacitor 實錄）

- **鏡頭性質／英文 Shot type**：屏幕錄製（Capacitor 實錄） / Screen recording (live Capacitor)
- **畫面與動作 Visual & Camera (ZH)**：切到屏幕錄製（藍色 Capacitor 實錄 角標）：打開已實測 HTTP 200 嘅 /proto/calendar/inbox 頁。畫面清晰見到上方係通告相片、下方係系統建議日期，而家仲未入曆。鏡頭並排插入 Figma 日曆頁（v1-calendar-all）做視覺對照，但旁白明確區分兩者來源。
- **Visual & Camera (English)**：Screen recording with blue 'Capacitor live capture' badge: open the verified live route /proto/calendar/inbox. Frame clearly shows the notice photo on top and the suggested date below — not yet in the calendar. Put the Figma calendar page (v1-calendar-all) beside it as a design comparison, with narration explicitly distinguishing the two sources.
  - Figma 畫面：**「全部日曆」**（圖層名：全部日曆 ｜ 英文：All Calendars） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-calendar-all.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-calendar-all.html) · 縮圖 `screen-thumbs/v1-calendar-all.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/calendar/inbox` — https://aimeee.roadlogica.com/mobile/proto/calendar/inbox
- **旁白 VO（香港廣東話）**：「而家佢或者姐姐見到紙本通告，第一件事唔係抄落手機備忘錄，係影一張相放入『待確認收件匣』。相片喺上面，系統建議嘅日期喺下面——最重要嘅係：佢未撳確認，就唔會寫入日曆。」
- **旁白英文對照 VO (English)**：Now she or Joy simply snaps a photo into the Pending Inbox. Photo on top, suggested date below — and nothing enters the calendar until a parent confirms it.
- **角色對白 Dialogue — 旁白補充（字幕同步）**：預定義用戶故事 T2-5：我想把 WhatsApp 通告變成行程，但唔想 AI 亂寫入我個曆。 ／ EN: Pre-defined story T2-5: Turn a WhatsApp notice into an event — without AI writing into my calendar on its own.
- **畫面大字字幕 Caption ZH**：**未確認，唔入曆 · AI 唔會亂寫你個曆**
- **英文字幕 Caption EN**：Not confirmed, not on the calendar
- **音效／音樂 Sound**：相機快門一聲

#### 鏡頭 3 · 00:46–01:08（22 秒）· 實拍＋手機畫面分屏

- **鏡頭性質／英文 Shot type**：實拍＋手機畫面分屏 / Split screen: live action + phone UI
- **畫面與動作 Visual & Camera (ZH)**：左邊實拍中午 12:35，Hoiyi 喺公司茶水間排緊咖啡機，單手攞手機核實通告日期；右邊屏幕錄製她檢查建議日期後撳『加入日程』，項目寫入 /proto/calendar。接著畫面切到 v1-calendar-day-schedule 與 v1-calendar-custom 展示入曆後嘅當日行程結構，右上角標『設計稿對照』。
- **Visual & Camera (English)**：Split screen: left, live-action 12:35 lunch break in the office pantry as Hoiyi queues at the coffee machine holding her phone one-handed; right, screen recording of her checking the suggested date and tapping Add to schedule, writing into /proto/calendar. Cut to v1-calendar-day-schedule and v1-calendar-custom showing the saved day's structure, badged 'Design comparison'.
  - Figma 畫面：**「某天日程」**（圖層名：某天日程 ｜ 英文：Day Schedule List） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-calendar-day-schedule.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-calendar-day-schedule.html) · 縮圖 `screen-thumbs/v1-calendar-day-schedule.webp`
  - Figma 畫面：**「自創日曆」**（圖層名：自創日曆 ｜ 英文：Add Custom Event） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-calendar-custom.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-calendar-custom.html) · 縮圖 `screen-thumbs/v1-calendar-custom.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/calendar/inbox` — https://aimeee.roadlogica.com/mobile/proto/calendar/inbox
  - Capacitor 實錄（HTTP 200 實測）：`/proto/calendar` — https://aimeee.roadlogica.com/mobile/proto/calendar
- **旁白 VO（香港廣東話）**：「午休三十秒，佢打開收件匣，睇一眼老師寫嘅係下星期五定呢個星期五，核實咗先撳加入。一經確認，寫入嘅係家庭共享日曆——唔係佢一個人嘅私藏記事簿。」
- **旁白英文對照 VO (English)**：In a thirty-second lunch break she checks whether Friday means this week or next, confirms it once, and it lands on the shared family calendar — not in her private notes alone.
- **畫面大字字幕 Caption ZH**：**核實一次 · 寫入全家共享日曆**
- **英文字幕 Caption EN**：Confirm once · Written to the family calendar
- **音效／音樂 Sound**：咖啡機蒸氣聲轉輕快

#### 鏡頭 4 · 01:08–01:32（24 秒）· 實拍＋手機畫面分屏

- **鏡頭性質／英文 Shot type**：實拍＋手機畫面分屏 / Split screen: live action + phone UI
- **畫面與動作 Visual & Camera (ZH)**：晚上 20:15，姐姐 Joy 喺北角接完 Lucy 放學（畫面外音或背影交代），見到學校群組貼咗更改開放日時間嘅新圖，佢用手機影相上傳同一個收件匣。畫面切返媽媽手機收到一項『待你確認嘅日期更改』提示，媽媽核實後更新原項目。插入 T2-3 權限說明字幕條：姐姐只見今日＋聽日／被指派或 carers 項目，未確認項目唔會污染日曆。
- **Visual & Camera (English)**：8:15 p.m., helper Joy back from picking Lucy up from KG. She spots an updated date-change image in the school group, photographs it and uploads it into the same inbox. Cut back to Hoiyi's phone showing 'a suggested date change to confirm'; mum checks and updates the event. Lower third states T2-3 scope: helper sees only today + tomorrow and assigned or carers-visible items.
  - Figma 畫面：**「自創日曆」**（圖層名：自創日曆 ｜ 英文：Add Custom Event） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-calendar-custom.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-calendar-custom.html) · 縮圖 `screen-thumbs/v1-calendar-custom.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/calendar/inbox` — https://aimeee.roadlogica.com/mobile/proto/calendar/inbox
- **旁白 VO（香港廣東話）**：「呢個改期圖甚至唔使媽媽自己影。姐姐放學接小朋友順手影低傳入去，媽媽見到『有人建議改呢個日期』，撳一下先正式改。姐姐嘅權限清清楚楚：只睇到今日聽日同分派俾佢嘅事，改唔了成個家庭嘅歷史。」
- **旁白英文對照 VO (English)**：Joy can photograph the update after school pickup. Mum sees a suggested date change and approves it. The helper's scope stays tight: today and tomorrow, assigned or carers-visible items only.
- **畫面大字字幕 Caption ZH**：**姐姐幫手影相 · 權限有邊界**
- **英文字幕 Caption EN**：Helper captures · Boundaries hold
- **音效／音樂 Sound**：柔和木琴兩音

#### 鏡頭 5 · 01:32–01:56（24 秒）· 屏幕錄製（Capacitor 實錄）

- **鏡頭性質／英文 Shot type**：屏幕錄製（Capacitor 實錄） / Screen recording (live Capacitor)
- **畫面與動作 Visual & Camera (ZH)**：夜晚 22:05，客廳大燈已熄。手機推送設定展示晚間摘要與安靜時段（錄製 /proto/notifications 或 /proto/me/settings/notifications 現行頁，並插入 v1-notifications 同 v1-notifications-1 設計稿對照）。畫面放大字卡展示 T2-6 真實 Accept 機制：held_quiet_hours 同摘要原文『Sent 22:05 · reached you 06:30』。
- **Visual & Camera (English)**：22:05 at night, living room lights off. Record notification/quiet-hours settings at the live route (/proto/notifications shown, plus me/settings/notifications mention in labels) with design comparisons v1-notifications and v1-notifications-1. Zoom in on a clean graphic quoting the T2-6 mechanism verbatim: held_quiet_hours and the summary text 'Sent 22:05 · reached you 06:30'.
  - Figma 畫面：**「通知页面」**（圖層名：通知页面 ｜ 英文：Notification Centre） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-notifications.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-notifications.html) · 縮圖 `screen-thumbs/v1-notifications.webp`
  - Figma 畫面：**「通知页面-1」**（圖層名：通知页面-1 ｜ 英文：Notifications · System Tab） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-notifications-1.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-notifications-1.html) · 縮圖 `screen-thumbs/v1-notifications-1.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/notifications` — https://aimeee.roadlogica.com/mobile/proto/notifications
- **旁白 VO（香港廣東話）**：「到咗夜晚十點零五分，媽媽要瞓喇。系統唔會為咗『已讀率』凌晨三點推個叮嚀叫醒佢——安靜時段入面，一般通知會 hold 住，變成 held_quiet_hours，朝早六點半先真係送到佢眼前。」
- **旁白英文對照 VO (English)**：At 10:05 at night, non-urgent notifications are held in quiet hours — held_quiet_hours — and actually reach mum at 06:30, instead of waking her at 3 a.m.
- **角色對白 Dialogue — 畫面字卡原話**：Sent 22:05 · reached you 06:30 ／ EN: Sent 22:05 · reached you 06:30
- **畫面大字字幕 Caption ZH**：**22:05 安靜時段 · 06:30 先送到**
- **英文字幕 Caption EN**：Quiet hours: sent 22:05, reached you 06:30
- **音效／音樂 Sound**：環境聲靜下來，鐘擺輕響一下

#### 鏡頭 6 · 01:56–02:18（22 秒）· 實拍情境

- **鏡頭性質／英文 Shot type**：實拍情境 / Live action
- **畫面與動作 Visual & Camera (ZH)**：緊接前一晚深夜或清早嘅對照場景：字幕標『打風停課特別情境』。手機模擬香港天文台黑色暴雨或八號風球警告畫面（用道具字卡，唔冒認官方新聞台 logo），顯示學校停課決定。說明卡展示 T2-6 另一條 Accept：一般通知入 quiet hours 會 held，但停課卡有 SMS 後備提醒。媽媽同 Ken 嘅手機先後亮起停課通知，两人對望一眼知道聽朝安排。
- **Visual & Camera (English)**：Follow immediately with a typhoon-morning contrast scene. Prop card (no fake news channel logo) showing Observatory typhoon/black-rainstorm signal and school closure. Caption card states T2-6's second Accept: normal pushes are held in quiet hours, but closure alerts have an SMS fallback. Both mum's and Ken's phones light up with closure alerts and they exchange a knowing look.
  - Figma 畫面：**「通知页面-2」**（圖層名：通知页面-2 ｜ 英文：Notifications · Activity Reminders） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-notifications-2.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-notifications-2.html) · 縮圖 `screen-thumbs/v1-notifications-2.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/notifications` — https://aimeee.roadlogica.com/mobile/proto/notifications
- **旁白 VO（香港廣東話）**：「不過如果係打風停課呢啲真係影響朝早返學嘅緊急決定，規則寫明咗：停課卡唔會無聲無息困喺安靜時段，佢有 SMS 後備通道。媽媽同爸爸都收到，唔使靠其中一個瞓醒先發現。」
- **旁白英文對照 VO (English)**：But for a typhoon school-closure decision, rules explicitly give closure alerts an SMS fallback — mum and dad both know before morning drop-off.
- **畫面大字字幕 Caption ZH**：**平時要安靜 · 停課要送到**
- **英文字幕 Caption EN**：Quiet by default · Typhoon days get through
- **音效／音樂 Sound**：雨聲由窗外傳入，短促 SMS 提示音

#### 鏡頭 7 · 02:18–02:42（24 秒）· 屏幕錄製（Capacitor 實錄）

- **鏡頭性質／英文 Shot type**：屏幕錄製（Capacitor 實錄） / Screen recording (live Capacitor)
- **畫面與動作 Visual & Camera (ZH)**：屏幕錄製現行晚間摘要路由 /proto/calendar/digest（藍色角標），並排顯示共享日曆下星期預覽（v1-calendar-pick-month 月份選擇設計稿作切換月份意象補充）。畫面旁白同步逐行標出摘要入面嘅『聽日要準備』重點：星期四帶圖書袋、星期五開放日 09:30 地點、邊個負責接送。
- **Visual & Camera (English)**：Screen record the live evening-digest route /proto/calendar/digest (blue badge), alongside Figma month-picker v1-calendar-pick-month to illustrate month navigation. As VO lists each item, highlight lines of the digest's '聽日要準備' (prepare for tomorrow): book bag on Thursday, 09:30 Open Day location, who handles pickup.
  - Figma 畫面：**「選擇月份」**（圖層名：選擇月份 ｜ 英文：Month Picker Sheet） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-calendar-pick-month.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-calendar-pick-month.html) · 縮圖 `screen-thumbs/v1-calendar-pick-month.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/calendar/digest` — https://aimeee.roadlogica.com/mobile/proto/calendar/digest
- **旁白 VO（香港廣東話）**：「臨瞓前十分鐘，佢唔使再翻十個群組。晚間摘要將聽日要準備嘅嘢濃縮成最多十二行：邊本簿、幾點接、邊個帶去。媽媽睇完，將電話反扣喺床頭。」
- **旁白英文對照 VO (English)**：Ten minutes before bed, she doesn't reopen ten group chats. The evening digest sums up tomorrow's prep in up to twelve lines. She reads, and flips her phone face-down.
- **畫面大字字幕 Caption ZH**：**聽日要準備 · 最多 12 行講晒**
- **英文字幕 Caption EN**：Tomorrow's prep · In up to 12 lines
- **音效／音樂 Sound**：低音鋼琴慢和弦

#### 鏡頭 8 · 02:42–03:02（20 秒）· 動畫字卡／規格示意

- **鏡頭性質／英文 Shot type**：動畫字卡／規格示意 / Motion card / spec illustration
- **畫面與動作 Visual & Camera (ZH)**：片尾一張乾淨對照圖卡（珊瑚邊框標『推導估算 Heuristic Estimate』）：左欄『以前』列出 4 個步驟同來回訊息，右欄『之後』列出 2 步（影相／確認 → 共享日曆）；下方三個來源 pill 圖標提示本片依據 LivingOS notice-to-calendar／evening-digest、T2-5／T2-6 Accept 同現行路由實測。
- **Visual & Camera (English)**：End card — a clean two-column comparison framed in coral and labelled '推論估算 Heuristic Estimate': left 'Before' with four steps and message ping-pong; right 'After' with two steps (photo/confirm → shared calendar). Three source pills at the bottom cite LivingOS flows notice-to-calendar / evening-digest, T2-5 and T2-6 Accept, and live route captures.
  - Figma 畫面：**「首页」**（圖層名：首页 ｜ 英文：Home · Main） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-home.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-home.html) · 縮圖 `screen-thumbs/v1-home.webp`
  - Figma 畫面：**「全部日曆」**（圖層名：全部日曆 ｜ 英文：All Calendars） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-calendar-all.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-calendar-all.html) · 縮圖 `screen-thumbs/v1-calendar-all.webp`
- **旁白 VO（香港廣東話）**：「呢個就係設計主張：AI 唔係幫你決定，而係幫你整理好，等你一撳確認。之後慳返嘅唔止係五分鐘，係嗰種成日驚漏咗嘢嘅掛住。」
- **旁白英文對照 VO (English)**：That's the design thesis: AI organises, you confirm. What it saves isn't only five minutes — it's the nagging fear that you missed something.
- **畫面大字字幕 Caption ZH**：**AI 整理好 · 你嚟確認（時間數字屬推論估算）**
- **英文字幕 Caption EN**：AI organises · You confirm (savings are estimates)
- **音效／音樂 Sound**：主題短句收尾

---

<a id="ep02"></a>
## EP02 · 媽媽唔做翻譯機：Joy 嘅英文 Today、三態回覆同港鐵離線日誌
**Mum Stops Being the Translator · Joy's English Today** ｜ 所屬：第一輯：交接與分工 — 媽媽唔使再做唯一傳話人

- **片長 Runtime**：**03:06**（186 秒 · 8 個鏡頭，逐鏡秒數實加）
- **手冊角色 Personas**：P01 媽媽（[手冊](https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p1)）、P06 姐姐（[手冊](https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p6)）
- **正典對照 Canon refs**：合約故事 T2-4, T2-3 ｜ 預定義流程 helper-handoff, helper-rest-day, baby-log, sign-out-handover ｜ 規則／指示 D7, D8, D9, 反監控承諾
- **來源標籤 Source pills**：LivingOS、Capacitor、Figma、Owner/LISTEN

**本集故事主線 Premise**：Hoiyi 同姐姐 Joy 嘅雙語日常：中文交托喺英文 Today 變得清楚，姐姐用『Seen／問題／做不到』三態回覆，港鐵離線照樣記真時間，星期日放假唔被打擾，而家長亦睇唔到姐姐幾點上線。

*English premise*: Hoiyi and helper Joy's bilingual week: Chinese instructions read in an English Today view, three clear reply states, offline logging on the MTR, and a protected Sunday rest day — without surveillance.

### 省時估算 Time Saved（Heuristic Estimates — 全部為推論估算，非問卷實測）

- 推論估算：日常交代靠英文介面＋合格先顯示嘅機器翻譯＋三態按鈕，媽媽每日慳約 10–20 分鐘打字翻譯、錄音轉述同逐句解釋（估算）。
  - EN: Heuristic estimate: daily handoffs handled by the English UI, gated machine translation and three reply states save mum an estimated 10–20 minutes a day of typing translations, voice-note paraphrasing and line-by-line explanations.
- 推論估算：姐姐離線 tick 記真實 `startedAt` 時間，慳返媽媽每週 3–6 次『你買咗未／幾點做嘅』致電核實（估算，每次連前後約 5 分鐘）。
  - EN: Heuristic estimate: offline ticks recording true startedAt time save mum an estimated 3–6 verification calls a week ('did you buy it / what time?'), each taking about 5 minutes including context-switching (estimate).

### 其他人點樣幫手 How Others Help

- 姐姐 Joy：喺自己英文 Today／Log 介面睇清任務，主動回覆 Seen／question／decline，買餸、記小朋友用藥或體溫直接寫入共享庫。
  - EN: Helper Joy: sees tasks in her own English Today / Log interface and replies Seen / question / decline, writing grocery or care logs straight into the shared store.
- 媽媽 Hoiyi：用中文寫清重點，只需處理姐姐提出嘅『問題』或『做不到』，唔使逐句翻譯全部日常項。
  - EN: Mum Hoiyi: writes key instructions in Chinese and handles only the helper's flagged questions or declines — no line-by-line translating of routine items.
- 系統：合格機器翻譯（AutoBlock 四條件）＋不外連第三方嘅誠實翻譯規則（D8）；離線佇列令時間線準確。
  - EN: System: gated machine translation (AutoBlock checks) with honest translation rules that do not leak to third parties (D8); offline outbox keeps timestamps accurate.

### 現行實作、設計意圖與範圍邊界 Scope & Honesty Notes

> 姐姐英文殼 `/proto/helper`、記錄頁 `/proto/helper/log`、求助頁 `/proto/helper/help` 均實測 HTTP 200，可直接錄屏；姐姐日程家長視角四頁籤採用 `sis` 家族 Figma 頁（`姐姐日程` 系列）並符合 D9 現行 server 資料結構。特別留意 T2-4 預定義 Accept 原文『確認不寫入家庭記錄、不顯示時間』同現行 tick／ack 狀態顯示細節要如實並陳：影片拍現行實錄時以現行屏幕文字為準，並用字卡標出預定義私隱原則（反監控、無位置追蹤）。
>
> **EN**: The helper English shell (/proto/helper), log page (/proto/helper/log) and help page (/proto/helper/help) all return HTTP 200 live and can be recorded directly. Parent-side helper schedule uses the sis-family four-tab Figma screens aligned with D9's live server-backed structure. Note the nuance between pre-defined T2-4 Accept ('確認不寫入家庭記錄、不顯示時間' verbatim) and how live tick/ack states display: when filming live pages, screen text as rendered wins, while a card states the pre-defined privacy principle (anti-surveillance, no location tracking).

### 本集引用正典原文 Verbatim Canon Evidence（LivingOS／personas.json／flows.json／預定義域故事）

- **預定義原型原話（`personas.json` id `joy` · LivingOS）**：「Ma'am tells me on WhatsApp at 11 p.m. I need to know before I sleep, not at 7 when Lucy is crying.」
  - 角色：Joy Dela Cruz ｜ 紅線（原文）：Work messages on Sunday; Being blamed for what the app 'reminded' her of; Location tracking
  - 手冊章節：https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p6
- **合約故事 T2-4：交接給照顧者**（LivingOS／合約預定義）
  - User Story 原話：作為家長，我想把一件事交畀工人姐姐，並知道佢知唔知。
  - Accept 原話：helper 只能「✓ Seen／我有問題／我做唔到…」，確認不寫入家庭記錄、不顯示時間
  - 原檔畫面對照：t2-04「發出請求」 發出請求, t2-05「照顧者回應」 照顧者回應, t2-10「照顧者模式」 照顧者模式
- **合約故事 T2-3：家庭行事曆（週／日）**（LivingOS／合約預定義）
  - User Story 原話：作為家長，我想一眼看到全家的週，並能深入單一日行程。
  - Accept 原話：helper 只見今日+聽日、被指派或 carers 可見項；no_commerce 項目永遠唔見廣告
  - 原檔畫面對照：t2-01「週曆」 週曆, t2-02「今日清單」 今日清單, t2-03「行程詳情（步驟、MTR 出口、可見範圍）」 行程詳情（步驟、MTR 出口、可見範圍）, t2-06「新增行程」 新增行程, f048「篩選 · 時間」 時間篩選 sheet
- **flows.json 預定義流程 `helper-rest-day`（A helper's rest day）**：Goal 原話 = Joy's day off is hers: nothing reaches her, nothing she owns is left hanging, and the family doesn't need to message her.；Trigger = Saturday evening before Joy's Sunday off.
- **flows.json 預定義流程 `baby-log`（Logging a 3 a.m. feed, one-handed）**：Goal 原話 = A log in two taps, in the dark, shared with everyone on the night shift, with gentle patterns rather than judgement.；Trigger = The baby wakes at 03:10.
- **flows.json 預定義流程 `sign-out-handover`（Signing out and handing a phone over）**：Goal 原話 = Anyone can leave any mode cleanly, and the next person starts in their own language.；Trigger = A shared or spare phone changes hands.
- **LivingOS 預定義域故事 §3.4（Roster & Rest Day Management）**：As a Parent managing shift workers, I need roster patterns and rest day management. ｜ 範例規則：Shift patterns: weekday shifts (0-6), dates, start/end times (HH:mm)；Supports overnight shifts (end before start runs past midnight)
- **LivingOS 預定義域故事 §3.12（Household Facts (屋企資料)）**：As a Parent, I need to maintain household information accessible to carers. ｜ 範例規則：Create with label and value；Standing facts or date-specific

### 逐鏡頭拍攝劇本 Scene-by-Scene Shooting Script

#### 鏡頭 1 · 00:00–00:23（23 秒）· 實拍情境

- **鏡頭性質／英文 Shot type**：實拍情境 / Live action
- **畫面與動作 Visual & Camera (ZH)**：晚上 21:35，北角陳家廚房檯面。Hoiyi 寫緊聽日採購同照顧安排，手機 WhatsApp 對話框上面仲有尋晚 23:12 佢發出去嘅英文長語音，後面跟住 Joy 第二朝 07:12 先回嘅『Sorry ma'am, just saw this』。Hoiyi 揉揉眉心——呢個就係 Joy 預定義檔案原話入面嘅痛。畫面側邊淡入 Joy 英文原話字幕卡。
- **Visual & Camera (English)**：21:35 in the Hoiyi family kitchen in North Point. Hoiyi writes tomorrow's plan while her WhatsApp thread shows last night's 23:12 English voice note to Joy, answered at 07:12 this morning with 'Sorry ma'am, just saw this'. Hoiyi rubs her brow. Fade in Joy's English quote from her pre-defined persona file along the side.
  - Figma 畫面：**「姐姐日程 · 01 每週日程」**（圖層名：姐姐日程 · 01 每週日程 ｜ 英文：Helper Schedule · Weekly Overview） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/sis-week-01.html) · [原始頁](https://aimeee.roadlogica.com/figma/sis-week-01.html) · 縮圖 `screen-thumbs/sis-week-01.webp`
- **旁白 VO（香港廣東話）**：「Joy 喺預定義檔案入面有一句英文原話，香港好多姐姐都聽過類似嘅感受：『Ma'am 夜晚十一點喺 WhatsApp 同我講，我瞓前要知道，唔係朝早七點 Lucy 喊嘅時候先知道。』」
- **旁白英文對照 VO (English)**：Joy's pre-defined persona quote: 'Ma'am tells me on WhatsApp at 11 p.m. I need to know before I sleep, not at 7 when Lucy is crying.'
- **畫面大字字幕 Caption ZH**：**Joy 的心聲：瞓前知，唔係七點先知道**
- **英文字幕 Caption EN**：Know before I sleep — not at 7 when the baby cries
- **音效／音樂 Sound**：夜晚時鐘滴答聲

#### 鏡頭 2 · 00:23–00:47（24 秒）· 實拍＋手機畫面分屏

- **鏡頭性質／英文 Shot type**：實拍＋手機畫面分屏 / Split screen: live action + phone UI
- **畫面與動作 Visual & Camera (ZH)**：切到第二天早上 07:42：左邊實拍 Hoiyi 送 Jayden 去 playgroup 前喺手機 /proto/calendar/helper 檢視『姐姐日程』週表，加入一項『採購：Lucy 指定低敏奶粉＋買餸（芫荽走、生薑少）』。右邊同步展示 sis-week-01（設計稿紫角標）同現行路由結構對照。鏡頭特寫家長視角四頁籤。
- **Visual & Camera (English)**：Next morning 07:42: split screen — left, live-action Hoiyi adding a note in /proto/calendar/helper before taking Jayden to playgroup ('grocery: Lucy's low-allergy formula + veg (no coriander, little ginger)'). Right shows sis-week-01 design comparison (purple badge) and the live route layout. Tight shot of the four parent-side tabs.
  - Figma 畫面：**「姐姐日程 · 01 每週日程」**（圖層名：姐姐日程 · 01 每週日程 ｜ 英文：Helper Schedule · Weekly Overview） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/sis-week-01.html) · [原始頁](https://aimeee.roadlogica.com/figma/sis-week-01.html) · 縮圖 `screen-thumbs/sis-week-01.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/calendar/helper` — https://aimeee.roadlogica.com/mobile/proto/calendar/helper
- **旁白 VO（香港廣東話）**：「而家朝早七點四十二分，媽媽用自己順口嘅中文寫低『奶粉低敏、芫荽唔要』。姐姐日程用四個頁籤分開日程、放假、家務同小朋友紀錄，唔使將所有嘢塞入一句 WhatsApp。」
- **旁白英文對照 VO (English)**：Now at 7:42 in the morning, mum writes naturally in Chinese. The helper schedule separates Schedule, Leave, Chores and Records into four clear tabs.
- **畫面大字字幕 Caption ZH**：**四個頁籤：日程 · 放假 · 家務 · 紀錄**
- **英文字幕 Caption EN**：Four tabs: Schedule · Leave · Chores · Records
- **音效／音樂 Sound**：筆尖輕觸聲轉提示音

#### 鏡頭 3 · 00:47–01:12（25 秒）· 屏幕錄製（Capacitor 實錄）

- **鏡頭性質／英文 Shot type**：屏幕錄製（Capacitor 實錄） / Screen recording (live Capacitor)
- **畫面與動作 Visual & Camera (ZH)**：切到 Joy 手機屏幕錄製（藍色角標 Capacitor）：打開現行英文介面 /proto/helper。畫面特寫底欄英文標籤 Today／Log／Family／Leave（依實際現行版本原字出鏡），英文 'My schedule' 項目清楚顯示時間、地點同備註。鏡頭示範姐姐撳回覆按鈕，畫面字卡並列三個預定義回覆狀態 Seen／我有問題／我做唔到。
- **Visual & Camera (English)**：Screen recording of Joy's phone with blue Capacitor badge: open the live English shell /proto/helper. Close-up on the English bottom tabs (Today / Log / Family / Leave, filmed with their exact live labels) and an English 'My schedule' item showing time, place and note. Demonstrate tapping reply while a card beside it lists the three pre-defined reply states Seen / 我有問題 / 我做唔到.
  - Capacitor 實錄（HTTP 200 實測）：`/proto/helper` — https://aimeee.roadlogica.com/mobile/proto/helper
- **旁白 VO（香港廣東話）**：「Joy 手機開出嚟係佢熟嘅英文，唔使估『家務』嗰兩個中文字係撳左定撳右。見到安排佢可以撳 Seen，有疑問可以揀『我有問題』，真係做不到可以提早揀『我做唔到』——三個狀態，媽媽一眼睇明。」
- **旁白英文對照 VO (English)**：Joy opens an interface in the language she knows. She can confirm with Seen, flag a question, or say she can't do it early enough for mum to rearrange.
- **角色對白 Dialogue — Joy（英語原聲）**：收到。今日我三點半前會買齊，不過幼稚園門口嗰間舖如果冇低敏裝，我可唔可以買另一個牌子？ ／ EN: Seen. I'll buy it before 3:30 — if the shop at the KG doesn't have the low-allergy one, can I get another brand?
- **畫面大字字幕 Caption ZH**：**Seen · 我有問題 · 我做唔到 — 三態交代**
- **英文字幕 Caption EN**：Seen · I have a question · I can't do it
- **音效／音樂 Sound**：手機輕震一下

#### 鏡頭 4 · 01:12–01:35（23 秒）· 屏幕錄製（Capacitor 實錄）

- **鏡頭性質／英文 Shot type**：屏幕錄製（Capacitor 實錄） / Screen recording (live Capacitor)
- **畫面與動作 Visual & Camera (ZH)**：實拍港鐵地底月台，訊號格顯示零格（用飛行模式道具註明）。屏幕錄製 /proto/helper 或 /proto/helper/log：Joy 喺車站超市買好奶粉後撳完成，畫面出現離線佇列標示（程式設計機制 helper_outbox_v1、NetworkException 捕獲、記錄真實 startedAt）。畫面右上角貼出『之後自動 PATCH 補送』小圖解。
- **Visual & Camera (English)**：Live-action underground MTR platform with signal at zero bars (filmed in airplane mode with a small caption noting it). Screen recording of /proto/helper or /proto/helper/log: Joy taps complete at the station shop and an offline-queue indicator appears (caption explains helper_outbox_v1, NetworkException capture, real startedAt time). Small diagram top-right says 'auto-PATCH sync when back online'.
  - Capacitor 實錄（HTTP 200 實測）：`/proto/helper` — https://aimeee.roadlogica.com/mobile/proto/helper
  - Capacitor 實錄（HTTP 200 實測）：`/proto/helper/log` — https://aimeee.roadlogica.com/mobile/proto/helper/log
- **旁白 VO（香港廣東話）**：「跟住佢落港鐵地底，訊號一格都冇。以前佢會擔心返到地面先寫，媽媽以為佢冇做。而家系統接住 NetworkException，將 tick 寫入本機佇列，記低佢撳掣嗰刻嘅 startedAt，返到有網地方自動補送。」
- **旁白英文對照 VO (English)**：Down in the MTR with zero bars, the offline outbox saves the tick locally with the true tap time, then syncs automatically once signal returns.
- **畫面大字字幕 Caption ZH**：**地鐵冇網照樣剔 · 記低真實撳掣時間**
- **英文字幕 Caption EN**：Offline tick · True timestamp saved
- **音效／音樂 Sound**：列車進站風聲

#### 鏡頭 5 · 01:35–01:59（24 秒）· 實拍＋手機畫面分屏

- **鏡頭性質／英文 Shot type**：實拍＋手機畫面分屏 / Split screen: live action + phone UI
- **畫面與動作 Visual & Camera (ZH)**：中午 13:10，Hoiyi 喺公司開完會午休。畫面左邊展示 sis-week-03-joined（姐姐日程 · 已加入狀態）設計稿對照，右邊現行 /proto/calendar/helper 同步狀態。鏡頭特寫已完成項目同未完成項目分開。之後用一張簡潔動畫卡解釋機器翻譯 AutoBlock 四個檢查條件：available == true、machine 標記、合格質素條件與原文並排核對（旁白用白話講，字卡標明四條件來自程式碼檢查，第四條以代碼實錄畫面為準）。
- **Visual & Camera (English)**：13:10 lunch break: Hoiyi back at her desk after a meeting. Left shows design sis-week-03-joined (joined state); right shows live /proto/calendar/helper state. Focus on completed items vs an item where Joy flagged a question. Then a short graphic explains AutoBlock machine-translation checks in plain language (cards cite code conditions available and machine flag, with original text kept side by side).
  - Figma 畫面：**「姐姐日程 · 03 已加入」**（圖層名：姐姐日程 · 03 已加入 ｜ 英文：Helper Schedule · Joined State） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/sis-week-03-joined.html) · [原始頁](https://aimeee.roadlogica.com/figma/sis-week-03-joined.html) · 縮圖 `screen-thumbs/sis-week-03-joined.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/calendar/helper` — https://aimeee.roadlogica.com/mobile/proto/calendar/helper
- **旁白 VO（香港廣東話）**：「媽媽午休一眼睇到：買奶粉已加入，買餸嗰項姐姐標咗個問題。佢淨係要答嗰一條問題。至於中文備註變英文，系統唔係盲目翻譯晒——程式入面嘅 AutoBlock 檢查翻譯是否齊全可靠先顯示，並保留原文畀人核對，亦唔會偷偷將家庭對話送去第三方。」
- **旁白英文對照 VO (English)**：At lunch Hoiyi only has to answer the one flagged question. Machine translation only appears when its quality checks pass, with the original Chinese kept visible and no third-party leak.
- **畫面大字字幕 Caption ZH**：**只處理例外 · 翻譯要合格先顯示**
- **英文字幕 Caption EN**：Handle exceptions · Verified translation only
- **音效／音樂 Sound**：辦公室背景白噪音

#### 鏡頭 6 · 01:59–02:21（22 秒）· 實拍＋手機畫面分屏

- **鏡頭性質／英文 Shot type**：實拍＋手機畫面分屏 / Split screen: live action + phone UI
- **畫面與動作 Visual & Camera (ZH)**：星期六傍晚鏡頭：Joy 用手機 /proto/helper/log 記錄 Jayden 今日大便同食奶份量，家長手機同步喺『小朋友紀錄』見到（左邊現行屏幕錄製，右邊 Figma sis-child-records 紫角標對照）。鏡頭最後拉去一本合上嘅手寫紙本奶簿，放喺枱角無人再翻。
- **Visual & Camera (English)**：Evening Log scene: Joy logs Jayden's nappy and milk amount in /proto/helper/log. Left half shows the live screen recording, right half shows Figma sis-child-records (purple badge) updating the same record on the parent's view. Pull focus to a paper notebook closed and untouched at the corner of the table.
  - Figma 畫面：**「姐姐日程 · 小朋友紀錄」**（圖層名：姐姐日程 · 小朋友紀錄 ｜ 英文：Helper Schedule · Child Records） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/sis-child-records.html) · [原始頁](https://aimeee.roadlogica.com/figma/sis-child-records.html) · 縮圖 `screen-thumbs/sis-child-records.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/helper/log` — https://aimeee.roadlogica.com/mobile/proto/helper/log
- **旁白 VO（香港廣東話）**：「交托唔止係買餸。小朋友食咗幾多、瞓咗幾耐、用過咩藥，姐姐喺 Log 記低之後，直接入咗家庭共享紀錄。以前媽媽出月要手抄陪月本、放假要逐日口述嗰三十分鐘，而家變成隨手幾下。」
- **旁白英文對照 VO (English)**：Care logs go straight into the shared record — feeding, sleep, medication — so mum no longer hand-copies paper notebooks or relays the day's details.
- **畫面大字字幕 Caption ZH**：**記一次 · 全家時間線同步**
- **英文字幕 Caption EN**：Logged once · Shared timeline updates
- **音效／音樂 Sound**：柔和紙張合上聲

#### 鏡頭 7 · 02:21–02:44（23 秒）· 屏幕錄製（Capacitor 實錄）

- **鏡頭性質／英文 Shot type**：屏幕錄製（Capacitor 實錄） / Screen recording (live Capacitor)
- **畫面與動作 Visual & Camera (ZH)**：星期日朝早，畫面字卡『星期日 · Joy 放假』。左邊實拍 Joy 喺維園同朋友食早餐笑住講英文，手機設為靜音放喺手袋；右邊展示 sis-holiday 放假頁籤設計稿同現行 /proto/calendar/helper 放假檢視。螢幕下方打出預定義反監控與放假承諾原文字幕。
- **Visual & Camera (English)**：Sunday morning, title card 'Sunday · Joy's day off'. Left live-action: Joy having breakfast and laughing with friends in Victoria Park, phone on silent inside her bag. Right: design sis-holiday Leave tab and live Leave view in /proto/calendar/helper. Verbatim anti-surveillance promise appears as a lower-third quote.
  - Figma 畫面：**「姐姐日程 · 放假」**（圖層名：姐姐日程 · 放假 ｜ 英文：Helper Schedule · Day Off） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/sis-holiday.html) · [原始頁](https://aimeee.roadlogica.com/figma/sis-holiday.html) · 縮圖 `screen-thumbs/sis-holiday.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/calendar/helper` — https://aimeee.roadlogica.com/mobile/proto/calendar/helper
- **旁白 VO（香港廣東話）**：「星期日係姐姐嘅休息日。預定義流程叫 helper-rest-day：佢嘅紅線係星期日唔收工作訊息、唔被 App 提醒連坐責怪、亦唔要被位置追蹤。放假日期喺共享表上清清楚楚，媽媽安排活動前一眼睇到。」
- **旁白英文對照 VO (English)**：Sunday is Joy's rest day. Work messages stay quiet, location is never tracked, and her rest days are visible on the shared schedule before mum plans anything.
- **角色對白 Dialogue — 媽媽 Hoiyi（旁白）**：佢放緊假，我冇嘢急要佢做；真係有突發都唔會將日常訊息轟炸落佢嘅星期日。 ／ EN: It's her day off. Nothing urgent here — I'm not flooding her Sunday with routine messages.
- **畫面大字字幕 Caption ZH**：**星期日放假 · 唔收工作訊息 · 無位置追蹤**
- **英文字幕 Caption EN**：Protected Sunday rest · No location tracking
- **音效／音樂 Sound**：周末公園雀鳥聲

#### 鏡頭 8 · 02:44–03:06（22 秒）· 動畫字卡／規格示意

- **鏡頭性質／英文 Shot type**：動畫字卡／規格示意 / Motion card / spec illustration
- **畫面與動作 Visual & Camera (ZH)**：片尾誠實承諾卡（深灰底白字，清楚易讀）：逐行打出權限原文『你唔會見到佢幾時上線、幾時打開 Aimeee 或者回覆得幾快，我哋根本唔會記錄呢啲。』下方標明來自權限語言包 roleSees（家人可見矩陣）同 T2-4 Accept 原文引述。最後小字加上本片省時數字標籤『推論估算 Heuristic Estimate』。
- **Visual & Camera (English)**：End card on dark charcoal background (high-contrast white text): display the verbatim permission-promise sentence line by line — '你唔會見到佢幾時上線、幾時打開 Aimeee 或者回覆得幾快，我哋根本唔會記錄呢啲。' — labelled as roleSees permission copy, with a reference to T2-4 Accept. Small footer marks all time-saving figures as '推論估算 Heuristic Estimate'.
  - Figma 畫面：**「姐姐日程 · 03 已加入」**（圖層名：姐姐日程 · 03 已加入 ｜ 英文：Helper Schedule · Joined State） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/sis-week-03-joined.html) · [原始頁](https://aimeee.roadlogica.com/figma/sis-week-03-joined.html) · 縮圖 `screen-thumbs/sis-week-03-joined.webp`
- **旁白 VO（香港廣東話）**：「最有力嘅協作，係建立在信任上面。Aimeee 喺權限語言包白紙黑字寫明：我哋唔記錄佢幾點上線、幾點打開 App。慳媽媽時間，唔應該用監控另一個人嚟換。」
- **旁白英文對照 VO (English)**：Real teamwork runs on trust. The role permission copy says it in black and white: we do not log when she comes online, opens the app, or how fast she replies. Saving mum's time never means surveilling someone else.
- **畫面大字字幕 Caption ZH**：**慳媽媽時間，唔靠監控姐姐換嚟**
- **英文字幕 Caption EN**：Saving mum's time never costs someone's dignity
- **音效／音樂 Sound**：溫暖弦樂輕收

---

<a id="ep03"></a>
## EP03 · 爸爸接手唔使傳話：Raymond 認領日程、代報名同司機接送回執
**Dad Takes a Real Share · Pickups, Registration & Driver Updates** ｜ 所屬：第一輯：交接與分工 — 媽媽唔使再做唯一傳話人

- **片長 Runtime**：**03:07**（187 秒 · 8 個鏡頭，逐鏡秒數實加）
- **手冊角色 Personas**：P05 爸爸（[手冊](https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p5)）、P01 媽媽（[手冊](https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p1)）、P10 司機（[手冊](https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p10)）、P09 祖父母（[手冊](https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p9)）
- **正典對照 Canon refs**：合約故事 T4-1, T4-2 ｜ 預定義流程 competition-register, grandparent-pickup ｜ 規則／指示 PO-025, PO-043, D1
- **來源標籤 Source pills**：LivingOS、Capacitor、Figma、Owner/LISTEN

**本集故事主線 Premise**：爸爸 Raymond 喺護士老婆 Winnie 輪班嘅屋企，由『開會時發訊息問老婆』變成『自己查日程、代報名、共享票券』；同一條鏈入面，司機用『已接／已到』兩個掣回報，祖父母亦一眼睇到家人同步狀態。

*English premise*: With nurse wife Winnie on rotating shifts, dad Raymond moves from messaging mum during meetings to owning pickups, registration and shared tickets — while drivers report Picked up / Arrived with one tap.

### 省時估算 Time Saved（Heuristic Estimates — 全部為推論估算，非問卷實測）

- 推論估算：爸爸自己查日程、掃票券、認領確認，每週慳返媽媽 5–15 次『回答老公問題』嘅工作微中斷（估算；每次打斷後重新專注嘅成本遠超回覆本身 15 秒）。
  - EN: Heuristic estimate: dad checking the calendar himself, scanning passes himself and confirming items saves mum an estimated 5–15 'answer dad's question' micro-interruptions at work each week (estimate — each interruption's refocus cost far exceeds the 15-second reply).
- 推論估算：司機用『已接／已到』回執代替致電，每程接送慳約 3–5 分鐘溝通，媽媽每日慳約 2–6 通『接到未』電話（估算）。
  - EN: Heuristic estimate: driver 'Picked up / Arrived' receipts replacing phone calls save about 3–5 minutes of communication per trip and an estimated 2–6 'have you picked them up?' calls per day for mum (estimate).

### 其他人點樣幫手 How Others Help

- 爸爸 Raymond：喺共享日程認領自己負責嘅接送、用重用孩子檔案流程代報名比賽，繳費紀錄全家見到。
  - EN: Dad Raymond: claims his pickups on the shared calendar and registers for competitions reusing child profiles — fee and order records visible to family.
- 司機：零底欄 `/proto/driver` 只看指派接送清單，一撳『已接／已到』回執，遇到臨時狀態用 Talk 提早通知。
  - EN: Driver: sees only assigned runs in the zero-tab /proto/driver shell, taps Picked up / Arrived receipts, and flags delays early via Talk.
- 祖父母：接手固定接送時段並喺共享日程同步，家人唔使靠口頭接力。
  - EN: Grandparents: cover agreed fixed pickup windows with updates synced on the shared calendar rather than verbal relay.
- 主辦方／票務系統：訂單五狀態與憑證共享，參加人唔使收家長轉發嘅截圖。
  - EN: Organisers / ticketing system: five-state orders and shared passes mean participants don't rely on forwarded screenshots.

### 現行實作、設計意圖與範圍邊界 Scope & Honesty Notes

> `/proto/driver` 同 `/proto/grandparent` 均為實測 HTTP 200 現行角色路由，可以直接錄屏（司機角色零底欄獨立殼、祖父母大字介面）。比賽報名流程用現行路由 `/proto/matches` 同 Figma `比賽詳情 · 報名中` 等畫面對照。T4-1 預定義 Accept 入面『下單保留 10 分鐘、Idempotency-Key 防重、額滿自動全額退款路徑』屬伺服器交易規則，拍支付段時用字卡展示，唔好為咗拍片真的重複付款或製造假扣款。
>
> **EN**: /proto/driver and /proto/grandparent are verified HTTP-200 live role routes, so their dedicated driver shell and large-type elder views can be recorded directly. Competition registration uses live /proto/matches routes plus Figma detail pages such as '報名中'. T4-1 pre-defined Accept items ('10-minute order hold, Idempotency-Key anti-duplication, automatic full-refund path when full') are server transaction rules — show them as graphic cards during payment, never make real duplicate charges or fake deductions for the camera.

### 本集引用正典原文 Verbatim Canon Evidence（LivingOS／personas.json／flows.json／預定義域故事）

- **預定義原型原話（`personas.json` id `raymond` · LivingOS）**：「我想幫阿女，但佢唔想我睇晒佢啲嘢。」
  - 角色：Raymond Tsang 曾偉明 ｜ 紅線（原文）：Sharing Daisy's data without her consent; Hard sell from overseas agencies or lenders; Wrong JUPAS information
  - 手冊章節：https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p5
- **合約故事 T4-1：由發現到報名**（LivingOS／合約預定義）
  - User Story 原話：作為家長，我想由首頁一路行到「報名 → 數量 → 參賽者 → 支付 → 憑證」。
  - Accept 原話：收款時重查名額，額滿後才成功 → 自動全額退款路徑；Idempotency-Key 防重；下單保留 10 分鐘；超量 → order.too_many
  - 原檔畫面對照：f018「首頁」 首頁, f019「活動列表 (分類 tabs + 篩選)」/f027「列表空狀態 暫無活動」/f020「活動詳情 · 收費」/f028「活動詳情 (捲動)」 活動列表與詳情, f046「比賽列表」/f047「比賽詳情」/f071「比賽詳情 (報名 + 比賽日期)」/f059「比賽詳情 (地址、主辦方、嘉賓、相冊)」 比賽列表與詳情, f049「篩選 · 分類」–f053「篩選 · 節假日」 篩選, f021「比賽報名項目」/f060「比賽報名項目 (數量)」 報名項目, f022「報名項目 + 參賽者」/f061「報名項目 + 參賽者 + 確認支付」 確認支付, f023「新增參賽者」/f062「新增參賽者 (已添加)」/f063「變更參賽者」 參賽者, f024「支付成功」/f064「支付成功 (比賽)」 支付成功
- **合約故事 T4-2：我的訂單與憑證**（LivingOS／合約預定義）
  - User Story 原話：作為家長，我想隨時搵返憑證同證書。
  - Accept 原話：（原檔此欄留空）
  - 原檔畫面對照：f033「活動和比賽 · 全部」–f037「活動和比賽 · 售後中」 五個訂單 tab, f041「消費憑證 · 待使用」–f043「消費憑證 · 已過期」 消費憑證三態, f069「比賽憑證 · 待使用」/f056「比賽憑證 · 已核銷」/f057「比賽憑證 · 已過期」 比賽憑證, f038「參加證書 列表」–f040「參加證書 · 保存」 證書, f025「明細 sheet」/f066「明細 sheet (比賽)」 明細 sheet
- **flows.json 預定義流程 `competition-register`（Register several children for a competition）**：Goal 原話 = All entries in one checkout, a voucher per participant, the day in the calendar, and the certificate in each child's growth profile.；Trigger = The 中國語文菁英計劃 opens registration; deadline 21 Feb.
- **flows.json 預定義流程 `grandparent-pickup`（Grandparent pick-up and voice notes）**：Goal 原話 = Everyone sees the pick-up happened, and a change from Po Po reaches the right person in words they can read.；Trigger = Po Po picks Lucy up three afternoons a week.
- **LivingOS 預定義域故事 §3.5（Commerce & Orders）**：As a Parent, I need to book activities and manage payments with teen payment request capability. ｜ 範例規則：Create from listings with entry lines；Contact info: phone, WhatsApp, email (STORE-RISK)

### 逐鏡頭拍攝劇本 Scene-by-Scene Shooting Script

#### 鏡頭 1 · 00:00–00:23（23 秒）· 實拍情境

- **鏡頭性質／英文 Shot type**：實拍情境 / Live action
- **畫面與動作 Visual & Camera (ZH)**：早上 08:20，中環寫字樓電梯大堂，爸爸 Raymond 着住恤衫拎公文包等緊升降機。手機彈出老婆 Winnie（護士，啱啱交更後補眠）嘅留言：『今晚我返夜班，Kelvin 興趣班邊個接？阿女場比賽你報咗未？』畫面同時插入另一部手機模擬上個月佢曾經連環傳十條訊息問老婆『邊條街停車』『要帶咩表格』嘅對比小窗。
- **Visual & Camera (English)**：08:20 a.m., Central office lift lobby. Dad Raymond in a shirt with a briefcase checks his phone: wife Winnie (a nurse coming off a shift and catching up on sleep) has messaged 'I'm on nights tonight — who's picking up Kelvin? Did you enter Daisy's competition?' A small inset replays an older thread where he fired ten questions at her about parking streets and forms.
  - Figma 畫面：**「全部日曆」**（圖層名：全部日曆 ｜ 英文：All Calendars） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-calendar-all.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-calendar-all.html) · 縮圖 `screen-thumbs/v1-calendar-all.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/calendar` — https://aimeee.roadlogica.com/mobile/proto/calendar
- **旁白 VO（香港廣東話）**：「Winnie 做護士輪更，有時佢瞓緊覺補眠，Raymond 又開緊會。以前兩公婆互相幫手，反而變成日間十幾個『邊個去接』『報咗未』嘅訊息往返。」
- **旁白英文對照 VO (English)**：Winnie is a nurse on rotating shifts, often sleeping after a night shift while Raymond is in meetings. Helping each other used to mean ten relay texts a day.
- **畫面大字字幕 Caption ZH**：**兩個都忙 · 但唔應該靠傳話分工**
- **英文字幕 Caption EN**：Both busy · Too much relay messaging
- **音效／音樂 Sound**：電梯叮聲

#### 鏡頭 2 · 00:23–00:45（22 秒）· 屏幕錄製（Capacitor 實錄）

- **鏡頭性質／英文 Shot type**：屏幕錄製（Capacitor 實錄） / Screen recording (live Capacitor)
- **畫面與動作 Visual & Camera (ZH)**：屏幕錄製現行共享日曆路由 /proto/calendar，並插入 v1-calendar-day-schedule 與 v1-calendar-all 設計稿對照。鏡頭示範日曆項目上嘅負責人標示與時間篩選，字卡標出 Raymond 喺手冊入面嘅 UX 重點：打開共享日程／行程檢視，睇到自己負責邊場接送。
- **Visual & Camera (English)**：Screen record live shared calendar /proto/calendar with design comparisons v1-calendar-day-schedule and v1-calendar-all. Show responsible-person tags on calendar events and time filters; lower-third highlights Raymond's manual point — opening the shared calendar or My itinerary view to see which pickups are his.
  - Figma 畫面：**「某天日程」**（圖層名：某天日程 ｜ 英文：Day Schedule List） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-calendar-day-schedule.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-calendar-day-schedule.html) · 縮圖 `screen-thumbs/v1-calendar-day-schedule.webp`
  - Figma 畫面：**「全部日曆」**（圖層名：全部日曆 ｜ 英文：All Calendars） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-calendar-all.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-calendar-all.html) · 縮圖 `screen-thumbs/v1-calendar-all.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/calendar` — https://aimeee.roadlogica.com/mobile/proto/calendar
- **旁白 VO（香港廣東話）**：「而家佢打開共享日曆，直接睇到今日邊一項寫咗佢個名做負責人。Kelvin 興趣班四點半係佢接，已經寫晒喺日程上面——唔使再發訊息叫醒補眠嘅老婆。」
- **旁白英文對照 VO (English)**：Now Raymond opens the shared calendar and sees his own name on Kelvin's 4:30 activity. He doesn't have to wake his wife with a text to find out.
- **畫面大字字幕 Caption ZH**：**負責人寫喺日程上 · 自己查就知**
- **英文字幕 Caption EN**：Owner on the event · Check it yourself
- **音效／音樂 Sound**：鍵盤輕敲兩下

#### 鏡頭 3 · 00:45–01:10（25 秒）· 實拍＋手機畫面分屏

- **鏡頭性質／英文 Shot type**：實拍＋手機畫面分屏 / Split screen: live action + phone UI
- **畫面與動作 Visual & Camera (ZH)**：左邊實拍晚飯後餐桌，Raymond 同 13 歲 Kelvin 講『星期六嗰個機械人比賽報名』，Kelvin 指住電腦螢幕；右邊屏幕錄製比賽詳情頁（現行路由 /proto/matches 系列對照 Figma v1-competition-detail-open 同 v73-competition2-03）。畫面特寫『報名』按鈕仍可撳（對比已截止狀態 v1-competition-detail-closed 在角落小圖快閃 1 秒說明分別）。
- **Visual & Camera (English)**：Split screen: left live-action after dinner with Raymond and 13-year-old Kelvin talking about Saturday's robotics competition; right, screen record of competition detail (live /proto/matches flow beside Figma v1-competition-detail-open and v73-competition2-03). Focus on an active '報名' register button, with a 1-second corner flash of the closed state (v1-competition-detail-closed) to contrast.
  - Figma 畫面：**「比赛详情-報名中」**（圖層名：比赛详情-報名中 ｜ 英文：Competition Detail · Registration Open） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-competition-detail-open.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-competition-detail-open.html) · 縮圖 `screen-thumbs/v1-competition-detail-open.webp`
  - Figma 畫面：**「比赛详情-報名中（最初版）」**（圖層名：比赛详情-報名中（最初版） ｜ 英文：7.3 Competition · Detail Open） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v73-competition2-03.html) · [原始頁](https://aimeee.roadlogica.com/figma/v73-competition2-03.html) · 縮圖 `screen-thumbs/v73-competition2-03.webp`
  - Figma 畫面：**「比赛详情-已結束」**（圖層名：比赛详情-已結束 ｜ 英文：Competition Detail · Closed） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-competition-detail-closed.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-competition-detail-closed.html) · 縮圖 `screen-thumbs/v1-competition-detail-closed.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/matches` — https://aimeee.roadlogica.com/mobile/proto/matches
- **旁白 VO（香港廣東話）**：「食飯時 Kelvin 話想參加星期六嗰場比賽。以前要媽媽開電腦搵舊表格、上載相、填返晒啲資料。而家爸爸喺比賽詳情確認仲報名緊，一撳直接入報名流程。」
- **旁白英文對照 VO (English)**：Kelvin mentions the robotics competition at dinner. Dad checks the competition detail page, confirms registration is open, and starts right there.
- **畫面大字字幕 Caption ZH**：**仲報名緊？一撳直入 · 檔案重用**
- **英文字幕 Caption EN**：Still open? One tap · Reuse child profiles
- **音效／音樂 Sound**：輕快點擊節奏

#### 鏡頭 4 · 01:10–01:34（24 秒）· 屏幕錄製（Capacitor 實錄）

- **鏡頭性質／英文 Shot type**：屏幕錄製（Capacitor 實錄） / Screen recording (live Capacitor)
- **畫面與動作 Visual & Camera (ZH)**：屏幕錄製步驟式報名頁（現行路由用瀏覽器或真機錄製流程；畫面並列 Figma v73-competition2-03 與報名相關設計頁 v73-competition2-19 添加檔案示意，字幕標『7.3 早期設計稿對照』）。演示揀參賽者時直接選 Kelvin 已有檔案，顯示『已選 N 位』真實數字；彈出明細彈窗後關閉，已揀項目與數量冇被洗走。字幕條打出 T4-1 伺服器保障：10 分鐘下單保留、Idempotency-Key 防重複扣款、額滿自動全額退款路徑。
- **Visual & Camera (English)**：Screen record step-by-step registration flow (real phone/browser capture of the live flow) alongside early Figma references v73-competition2-03 and add-profile screen v73-competition2-19, labelled '7.3 early design comparison'. Demonstrate selecting Kelvin's saved profile with a true '已選 N' count, opening the fee breakdown sheet and closing it without losing selections. Lower banner cites T4-1 server guarantees: 10-minute hold, Idempotency-Key, automatic full-refund path.
  - Figma 畫面：**「比赛详情-報名中（最初版）」**（圖層名：比赛详情-報名中（最初版） ｜ 英文：7.3 Competition · Detail Open） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v73-competition2-03.html) · [原始頁](https://aimeee.roadlogica.com/figma/v73-competition2-03.html) · 縮圖 `screen-thumbs/v73-competition2-03.webp`
  - Figma 畫面：**「比賽 19」**（圖層名：比賽 19 ｜ 英文：7.3 Add Child Profile (Early)） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v73-competition2-19.html) · [原始頁](https://aimeee.roadlogica.com/figma/v73-competition2-19.html) · 縮圖 `screen-thumbs/v73-competition2-19.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/matches` — https://aimeee.roadlogica.com/mobile/proto/matches
- **旁白 VO（香港廣東話）**：「揀參賽者嗰陣直接勾 Kelvin 嘅現成檔案，資料自動帶入；中途撳開收費明細睇完閂返，頭先揀咗嘅嘢唔會冇咗。而且後台喺收錢嗰刻會再查一次名額，真係爆滿唔會硬收你錢，走自動全額退款路徑。」
- **旁白英文對照 VO (English)**：Participants' saved profiles fill the form, and opening the fee breakdown sheet doesn't wipe selections. At checkout the server rechecks quota, with an automatic full-refund path if full.
- **角色對白 Dialogue — 字卡（T4-1 伺服器保障摘要）**：10 分鐘下單保留 · 防重複扣款 · 額滿自動退款路徑（以 server 規則為準） ／ EN: 10-min order hold · Anti-duplicate payment · Full-refund path
- **畫面大字字幕 Caption ZH**：**重用檔案 · 收費前重查名額 · 明細彈窗不洗單**
- **英文字幕 Caption EN**：Saved profiles · Quota rechecked at checkout
- **音效／音樂 Sound**：頁面切換柔和聲效

#### 鏡頭 5 · 01:34–01:58（24 秒）· 屏幕錄製（Capacitor 實錄）

- **鏡頭性質／英文 Shot type**：屏幕錄製（Capacitor 實錄） / Screen recording (live Capacitor)
- **畫面與動作 Visual & Camera (ZH)**：星期六上午活動中心門外。實拍司機落車幫小朋友開門，小朋友自己上車；畫面插入司機手機屏幕錄製現行路由 /proto/driver（藍色角標，零底欄專屬接送殼）：只顯示指派俾佢嘅接送清單，司機撳『已接』。鏡頭示範抵達目的地後撳『已到』。字幕標『司機視角只見接送任務』。
- **Visual & Camera (English)**：Saturday morning outside the activity centre. Live-action driver opens the door as the child gets in. Insert screen recording of the driver's phone on live route /proto/driver (blue badge, clean zero-tab pickup shell): only assigned runs listed, driver taps '已接' (Picked up). Show tapping '已到' (Arrived) at the venue. Caption: 'Driver view shows pickup tasks only'.
  - Figma 畫面：**「比赛详情-報名中」**（圖層名：比赛详情-報名中 ｜ 英文：Competition Detail · Registration Open） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-competition-detail-open.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-competition-detail-open.html) · 縮圖 `screen-thumbs/v1-competition-detail-open.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/driver` — https://aimeee.roadlogica.com/mobile/proto/driver
- **旁白 VO（香港廣東話）**：「周末如果屋企叫咗司機幫手接載（好似 Agnes 屋企嘅週末司機咁），司機打開嘅唔係成家人二十項日程，而係一個零底欄、淨係接送嘅清單。接到小朋友撳『已接』，到咗場館撳『已到』。」
- **旁白英文對照 VO (English)**：On a weekend when a driver helps with the class run, the driver sees only assigned pickups in a clean shell — one tap for Picked up, one for Arrived.
- **畫面大字字幕 Caption ZH**：**司機兩個掣：已接 · 已到**
- **英文字幕 Caption EN**：Driver's two buttons: Picked up · Arrived
- **音效／音樂 Sound**：車門關上聲

#### 鏡頭 6 · 01:58–02:20（22 秒）· 實拍＋手機畫面分屏

- **鏡頭性質／英文 Shot type**：實拍＋手機畫面分屏 / Split screen: live action + phone UI
- **畫面與動作 Visual & Camera (ZH)**：媽媽（以家庭成員角度）喺商場買緊嘢，手機收到『已到達』狀態更新（畫面用共享通知示意，註明系統同步）；她冇打出電話。緊接一個對照小畫面：以前每程打一次電話問司機『接到未』，畫面角落計數牌『今日查問電話：0 通（示意）』並附『估算對照』細字。亦展示司機如果用 Talk 回覆遲到／車壞（driver/talk 路徑只在字卡註明，主畫面用已驗證 /proto/driver 頁）。
- **Visual & Camera (English)**：Split screen: family member shopping gets an 'Arrived' status update on the shared view (labelled as shared status sync) and doesn't call. Contrast inset of old multiple check-in calls, with a counter badge reading '查問電話查詢次數對比（示意）' and small 'estimate' text. Caption notes drivers can reply with a question/issue via Talk (filmed on the verified driver route).
  - Figma 畫面：**「通知页面」**（圖層名：通知页面 ｜ 英文：Notification Centre） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-notifications.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-notifications.html) · 縮圖 `screen-thumbs/v1-notifications.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/driver` — https://aimeee.roadlogica.com/mobile/proto/driver
- **旁白 VO（香港廣東話）**：「媽媽或者太太喺另一邊做緊自己嘅事，見到狀態已經變咗『已到』，就唔使停低手頭工作打電話去問。有意外改期，司機亦可以喺交托回覆或對話提早預警，而唔係已讀不回。」
- **旁白英文對照 VO (English)**：Mum sees Arrived on the shared status and doesn't interrupt her work with a phone call. If a car breaks down, an early reply beats a read receipt.
- **畫面大字字幕 Caption ZH**：**睇狀態就得 · 唔使打通查問電話**
- **英文字幕 Caption EN**：Check the status · Skip the check-in call
- **音效／音樂 Sound**：手機短訊提示一下，隨即安靜

#### 鏡頭 7 · 02:20–02:44（24 秒）· 實拍＋手機畫面分屏

- **鏡頭性質／英文 Shot type**：實拍＋手機畫面分屏 / Split screen: live action + phone UI
- **畫面與動作 Visual & Camera (ZH)**：晚上 21:00，Winnie 返到屋企，攞自己手機打開『我的活動和比賽』類似訂單列表（錄製現行 /proto/matches/mine 現行頁，右邊並列 v1-my-competition-unused 與 v1-my-competition-all 設計稿）。展示 全部／待使用／已完成／已失效／售後中 分頁同 訂單詳情 憑證頁（v1-order-normal）。特寫母子下星期入場 QR 喺家庭成員各自手機可見。
- **Visual & Camera (English)**：21:00 at home, Winnie opens family orders on her phone — live /proto/matches/mine capture on left, Figma v1-my-competition-unused and v1-my-competition-all on right. Show the five tabs 全部／待使用／已完成／已失效／售後中 and order detail voucher (v1-order-normal). Close-up of next week's entry QR visible on family members' own phones.
  - Figma 畫面：**「我的比賽-待使用」**（圖層名：我的比賽-待使用 ｜ 英文：My Competitions · Unused） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-my-competition-unused.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-my-competition-unused.html) · 縮圖 `screen-thumbs/v1-my-competition-unused.webp`
  - Figma 畫面：**「我的比賽-全部」**（圖層名：我的比賽-全部 ｜ 英文：My Competitions · All） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-my-competition-all.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-my-competition-all.html) · 縮圖 `screen-thumbs/v1-my-competition-all.webp`
  - Figma 畫面：**「訂單詳情-正常」**（圖層名：訂單詳情-正常 ｜ 英文：Order Detail · Active） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-order-normal.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-order-normal.html) · 縮圖 `screen-thumbs/v1-order-normal.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/matches/mine` — https://aimeee.roadlogica.com/mobile/proto/matches/mine
- **旁白 VO（香港廣東話）**：「Winnie 收工返到屋企，唔使問老公攞張截圖，佢自己打開家庭訂單就見到嗰張飛喺『待使用』。到時候邊個帶 Kelvin 去，邊個用自己手機開憑證。」
- **旁白英文對照 VO (English)**：Winnie gets home from shift and sees the booking under Unused in family orders. Whoever brings Kelvin that day opens the pass on their own phone — no forwarded screenshot.
- **畫面大字字幕 Caption ZH**：**訂單家庭共享 · 唔使微信傳截圖**
- **英文字幕 Caption EN**：Shared orders · No QR screenshots over chat
- **音效／音樂 Sound**：開門鎖匙聲

#### 鏡頭 8 · 02:44–03:07（23 秒）· 動畫字卡／規格示意

- **鏡頭性質／英文 Shot type**：動畫字卡／規格示意 / Motion card / spec illustration
- **畫面與動作 Visual & Camera (ZH)**：片尾温馨收尾：Raymond 收工喺廚房煮飯，問 Hoiyi 式嘅父母通用旁白（標題字卡總結三人協作圖：爸爸認領日程／司機回執／媽媽免查問，下方列出三項推論估算數字並加醒目『Heuristic Estimates 推論估算』標籤）。最後一句字幕呼應 Raymond 私隱原則（幫手唔等於偷睇子女私隱——系列內青少年私隱邊界專題詳談）。
- **Visual & Camera (English)**：Warm closing: Raymond home cooking dinner. Central graphic shows the three-way handoff loop (dad claims calendar items / driver reports status / mum skips check-in calls) with the three heuristic-estimate savings below under a bold 'Heuristic Estimates 推論估算' label. Final caption bridges to teen privacy (helping never means reading everything of a teenager's).
  - Figma 畫面：**「全部日曆」**（圖層名：全部日曆 ｜ 英文：All Calendars） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-calendar-all.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-calendar-all.html) · 縮圖 `screen-thumbs/v1-calendar-all.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/home` — https://aimeee.roadlogica.com/mobile/proto/home
- **旁白 VO（香港廣東話）**：「當爸爸自己睇日程、司機自己交回執、票券自己喺手機度，媽媽慳返嘅唔止係時間，仲係成日要做『家庭總機』嗰份精神負荷。推論估算每星期慳返 5–15 次工作中斷——呢個數字係估算，但嗰份安靜係真嘅。」
- **旁白英文對照 VO (English)**：When dad checks the calendar, the driver reports arrival, and tickets live on family phones, mum loses the switchboard role. The estimate is five to fifteen fewer work interruptions a week — a heuristic number, but a real sense of quiet.
- **畫面大字字幕 Caption ZH**：**卸低『家庭總機』包袱（慳時數字為推論估算）**
- **英文字幕 Caption EN**：Less switchboard duty (savings are estimates)
- **音效／音樂 Sound**：炒菜聲溫馨收尾

---

<a id="ep04"></a>
## EP04 · 凌晨 04:10 發燒：紅旗熱線離線響起，姐姐、爸媽同祖父母各有位置
**04:10 Fever Night · Red Flags, Logs & Calm Family Roles** ｜ 所屬：第二輯：安全、孕產與成長 — 護理時刻唔賣嘢、唔嚇人

- **片長 Runtime**：**03:06**（186 秒 · 8 個鏡頭，逐鏡秒數實加）
- **手冊角色 Personas**：P06 姐姐（[手冊](https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p6)）、P01 媽媽（[手冊](https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p1)）、P05 爸爸（[手冊](https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p5)）、P09 祖父母（[手冊](https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p9)）
- **正典對照 Canon refs**：合約故事 — ｜ 預定義流程 baby-log, advisor-safety, helper-handoff ｜ 規則／指示 D3, D5, D7, baby_log.out_of_scope
- **來源標籤 Source pills**：Capacitor、LivingOS、Owner/LISTEN、Figma

**本集故事主線 Premise**：小朋友凌晨發燒，最怕唔係黑，係三個人同時改藥時間、唔知上次幾點食藥、仲有 App 喺呢個時候彈廣告。呢集展示姐姐記錄、離線紅旗卡、父母醫療文件接手同祖父母『只看今日』嘅邊界。

*English premise*: A child spikes a fever at 4:10 a.m. The real danger isn't the dark — it's conflicting medication times, missing records and ads at the worst moment. Watch roles, offline red flags and boundaries work together.

### 省時估算 Time Saved（Heuristic Estimates — 全部為推論估算，非問卷實測）

- 推論估算：離線紅旗卡與照顧須知離線可見，危急時慳返『開 App → 等網絡載入 → 翻相冊搵過敏資料』嘅關鍵 30–60 秒（估算）。
  - EN: Heuristic estimate: offline red-flag and care-note cards available without signal save a critical 30–60 seconds in an urgent moment compared with unlocking → opening app → waiting on network → hunting paper allergy notes (estimate).
- 推論估算：用藥與體溫共享時間線取代逐人致電問『上次幾點食』，每次發燒夜慳約 10–20 分鐘混亂查問（估算）。
  - EN: Heuristic estimate: a shared medicine and temperature timeline replacing phone calls to ask 'when was the last dose?' saves an estimated 10–20 minutes of cross-checking per fever night (estimate).
- 推論估算：祖父母睇今日大圖卡，慳返媽媽日間數通『食咗藥未』查問電話（每通約 5 分鐘，估算）。
  - EN: Heuristic estimate: grandparents reading today's large-type log saves mum several daytime 'has he had medicine?' calls (about 5 minutes each including interruption, estimate).

### 其他人點樣幫手 How Others Help

- 姐姐 Joy：夜更時記錄體溫部位與數值、按醫囑記錄藥名劑量時間，CareCards 即時提示已登記過敏與常規藥。
  - EN: Helper Joy: during night care records temperature with site and value, logs medicine name, dose and time per medical instruction, and sees allergy/regular-medicine reminders in CareCards.
- 系統：本地預寫紅旗規則（唔等 LLM 生成）離線即時顯示；生病畫面零商業廣告（D5）。
  - EN: System: locally pre-written red-flag rules show offline without waiting for an LLM; illness screens carry zero ads (D5).
- 爸爸 Ken／爸爸角色：負責送診開車、改期工作、安排交接；媽媽負責執醫療文件（出世紙、收據、病歷）。
  - EN: Dad Ken / dad role: drives to hospital or clinic, shifts work meetings and handles logistics while mum packs medical documents (birth certificate, receipts, records).
- 祖父母：到訪幫手煲粥睇住小朋友時，只見『今日嘅寶寶日誌』，唔會翻舊紀錄或睇父母健康憂慮。
  - EN: Grandparents: when visiting to cook and watch the child, they read only today's baby log — never older history or parents' private health-worry notes.

### 現行實作、設計意圖與範圍邊界 Scope & Honesty Notes

> 現行可錄屏路由：`/proto/helper/log`、`/proto/helper/help`、`/proto/calendar/helper`、`/proto/parenting/baby-log`（均實測 HTTP 200）。紅旗文案以系統本地核實字句為準：三個月以下寶寶腋下體溫高過 37.3°C 或耳溫高過 38°C 要立即去睇醫生（`redFlag.fever.body`）——拍攝時嚴格按原字顯示，演員唔好加自己的醫學判斷台詞。強調本片係產品 UX 演示而唔係醫療建議；藥物劑量場景只用虛構演示藥盒並標『按醫生指示』。祖父母超出範圍查閱歷史紀錄時 server 回 403 `baby_log.out_of_scope`，可用字幕卡呈現（不必真拍後台 log）。
>
> **EN**: Live routes available for capture (all verified HTTP 200): /proto/helper/log, /proto/helper/help, /proto/calendar/helper and /proto/parenting/baby-log. Red-flag wording must follow the exact system string: for babies under three months, axillary temperature above 37.3°C or ear temperature above 38°C requires immediate medical attention (verified redFlag.fever.body). Actors must not improvise medical opinions; this is a product UX demo, not medical advice. Use dummy demo medicine packaging labelled '按醫生指示 (per doctor's instruction)'. Grandparent attempts to read historical logs are refused with server 403 baby_log.out_of_scope — show via caption card rather than backend logs.

### 本集引用正典原文 Verbatim Canon Evidence（LivingOS／personas.json／flows.json／預定義域故事）

- **flows.json 預定義流程 `advisor-safety`（When a question is sensitive: advisor safety）**：Goal 原話 = Put safety first, then practical help and a real referral — without diagnosing or alarming.；Trigger = 「我個仔成日話想死」, 「BB 發燒 39.5 度」, or 「佢做功課發脾氣打人」.
- **LivingOS 預定義域故事 §3.2（Children Management）**：As a Parent, I need comprehensive child profile management with development tracking. ｜ 範例規則：Basic: first name, English name, birth date/year/month, due date；School: school year (auto-derived), session (am/pm/whole_day)

### 逐鏡頭拍攝劇本 Scene-by-Scene Shooting Script

#### 鏡頭 1 · 00:00–00:23（23 秒）· 實拍情境

- **鏡頭性質／英文 Shot type**：實拍情境 / Live action
- **畫面與動作 Visual & Camera (ZH)**：凌晨 04:10，房間只開床頭一盞微黃小燈。2 歲 Jayden 面紅紅瞓得唔安穩，姐姐 Joy 輕手抱佢坐起身，用耳溫槍量體溫，滴滴一聲後 Joy 眉頭一皺。畫面左下角打時間碼 04:10，背景一片漆黑安靜，冇誇張驚悚音效。
- **Visual & Camera (English)**：04:10 a.m., only a small warm bedside lamp lit. Two-year-old Jayden is flushed and restless; Joy gently sits him up and takes his ear temperature — a single beep and her brow tightens. Bottom-left timecode reads 04:10. No horror music or dramatic flashing.
- **旁白 VO（香港廣東話）**：「凌晨四點十分，間房好靜，靜到只聽到體溫槍一聲『滴』。小朋友發燒嗰刻，最怕嘅唔係黑，係三個人都唔確定上次幾點食過藥。」
- **旁白英文對照 VO (English)**：Four-ten in the morning. The room is silent except for the thermometer beep. When a child has a fever, the scariest part is not knowing when the last dose was.
- **畫面大字字幕 Caption ZH**：**04:10 · 上次食藥係幾點？**
- **英文字幕 Caption EN**：04:10 · When was the last dose?
- **音效／音樂 Sound**：耳溫槍『滴』一聲，深夜靜音

#### 鏡頭 2 · 00:23–00:47（24 秒）· 屏幕錄製（Capacitor 實錄）

- **鏡頭性質／英文 Shot type**：屏幕錄製（Capacitor 實錄） / Screen recording (live Capacitor)
- **畫面與動作 Visual & Camera (ZH)**：屏幕錄製姐姐現行記錄頁 /proto/helper/log（藍色角標）：選擇『體溫』，揀測量部位（腋溫／耳溫／額溫選擇項清晰入鏡），輸入演示數值，並選擇對應小朋友 Jayden。鏡頭展示同頁或切換到照顧須知 CareCards 提示區：已登記過敏同常規藥物提醒。右上角彈出離線記錄圖示（飛行模式圖示疊加）。
- **Visual & Camera (English)**：Screen record Joy's live log page /proto/helper/log (blue badge): choose '體溫' temperature, select measurement site (axillary / ear / forehead options clearly in frame), enter a demo reading and tag child Jayden. Show the CareCards care-notes panel nearby with registered allergies and regular medicines. Overlay an airplane-mode icon indicating offline logging.
  - Figma 畫面：**「姐姐日程 · 小朋友紀錄」**（圖層名：姐姐日程 · 小朋友紀錄 ｜ 英文：Helper Schedule · Child Records） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/sis-child-records.html) · [原始頁](https://aimeee.roadlogica.com/figma/sis-child-records.html) · 縮圖 `screen-thumbs/sis-child-records.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/helper/log` — https://aimeee.roadlogica.com/mobile/proto/helper/log
- **旁白 VO（香港廣東話）**：「Joy 打開英文 Log，揀體溫——佢唔係隨便填個數字，因為耳溫同腋溫標準唔同，所以要揀測量部位。旁邊照顧須知即刻提醒佢小朋友登記咗嘅過敏同藥物，唔使摸黑去翻櫃桶搵張舊紙。」
- **旁白英文對照 VO (English)**：In the English Log Joy chooses body temperature, selects the measurement site — because ear and underarm thresholds differ — and sees registered allergies and regular medicines right beside it.
- **畫面大字字幕 Caption ZH**：**先揀部位再記數 · 過敏提醒同頁見**
- **英文字幕 Caption EN**：Site first, then reading · Allergies on screen
- **音效／音樂 Sound**：手機輕觸聲

#### 鏡頭 3 · 00:47–01:11（24 秒）· 動畫字卡／規格示意

- **鏡頭性質／英文 Shot type**：動畫字卡／規格示意 / Motion card / spec illustration
- **畫面與動作 Visual & Camera (ZH)**：系統紅旗卡動畫放大展示（畫面用米白底配深色字，旁邊放電話聽筒圖示，唔用紅色閃爍驚悚效果）：打出系統核實原文字句——三個月以下寶寶『腋下體溫高過 37.3°C 或耳溫高過 38°C 要立即去睇醫生』（標明 redFlag.fever.body 核實字串）。字卡標明：本地預寫規則、唔經 LLM 生成、離線都睇到。鏡頭特寫電話圖示可一撳致電求助（對應 /proto/helper/help 頁，現行 HTTP 200 可實錄切鏡）。
- **Visual & Camera (English)**：Enlarged red-flag card animation on cream background (dark text and phone icon — NOT flashing red alarm graphics). Display the verified system wording verbatim: for babies under three months, axillary temp above 37.3°C or ear temp above 38°C requires immediate medical attention (labelled verified redFlag.fever.body string). Card notes pre-written locally, no LLM involved, visible offline. Cut briefly to live route /proto/helper/help.
  - Capacitor 實錄（HTTP 200 實測）：`/proto/helper/help` — https://aimeee.roadlogica.com/mobile/proto/helper/help
- **旁白 VO（香港廣東話）**：「如果情況去到紅旗線——例如三個月以下 BB 腋溫高過 37.3 度或者耳溫高過 38 度——系統彈出嚟嘅唔係 AI 寫嘅一段長文章，而係一張一早寫好、離線都開到嘅紅旗卡，直接叫你去睇醫生。」
- **旁白英文對照 VO (English)**：When readings cross the red-flag line, what appears is not an AI-generated essay — it is a pre-written offline card that tells you directly to seek medical care now.
- **畫面大字字幕 Caption ZH**：**本地紅旗卡 · 唔等 AI · 離線開到**
- **英文字幕 Caption EN**：Pre-written red-flag card · No LLM wait · Offline
- **音效／音樂 Sound**：一下清晰但唔刺耳嘅提示音

#### 鏡頭 4 · 01:11–01:35（24 秒）· 實拍＋手機畫面分屏

- **鏡頭性質／英文 Shot type**：實拍＋手機畫面分屏 / Split screen: live action + phone UI
- **畫面與動作 Visual & Camera (ZH)**：凌晨 04:25，Hoiyi 同 Ken 起身接手（實拍房門外客廳暖光）。媽媽打開 /proto/calendar/helper 嘅『小朋友紀錄』頁（同時展示 Figma sis-child-records 設計稿預覽），見到時間線寫住幾點體溫幾多、幾點按醫生指引食過藥。Ken 用手機開共享日程改期今早工作會議（畫面字卡表示：改期操作喺共享日程完成，並插入 v1-calendar-day-schedule 對照）。
- **Visual & Camera (English)**：Split screen, 04:25 a.m., Hoiyi and Ken taking over in the hallway's warm light. Mum opens '小朋友紀錄' in /proto/calendar/helper (with Figma sis-child-records beside it) showing the timeline of temperatures and medicine times. Ken opens the shared calendar to shift his morning meetings (graphic notes edit in shared calendar) beside v1-calendar-day-schedule.
  - Figma 畫面：**「姐姐日程 · 小朋友紀錄」**（圖層名：姐姐日程 · 小朋友紀錄 ｜ 英文：Helper Schedule · Child Records） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/sis-child-records.html) · [原始頁](https://aimeee.roadlogica.com/figma/sis-child-records.html) · 縮圖 `screen-thumbs/sis-child-records.webp`
  - Figma 畫面：**「某天日程」**（圖層名：某天日程 ｜ 英文：Day Schedule List） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-calendar-day-schedule.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-calendar-day-schedule.html) · 縮圖 `screen-thumbs/v1-calendar-day-schedule.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/calendar/helper` — https://aimeee.roadlogica.com/mobile/proto/calendar/helper
- **旁白 VO（香港廣東話）**：「媽媽接手嘅時候，唔使問 Joy『你頭先幫佢食咗啲咩』——時間線已經寫住幾點幾分做過咩。爸爸負責開車送診同改期上午嘅會議，媽媽負責執病歷，三個人唔會三把聲。」
- **旁白英文對照 VO (English)**：When mum takes over she doesn't have to interrogate Joy — the timeline shows every reading and dose with time. Dad handles driving and rescheduling meetings while mum gathers medical papers.
- **畫面大字字幕 Caption ZH**：**一條時間線 · 三個人唔再撞車**
- **英文字幕 Caption EN**：One timeline · No conflicting instructions
- **音效／音樂 Sound**：拉開抽屜聲、輕微雨聲

#### 鏡頭 5 · 01:35–01:57（22 秒）· 屏幕錄製（Capacitor 實錄）

- **鏡頭性質／英文 Shot type**：屏幕錄製（Capacitor 實錄） / Screen recording (live Capacitor)
- **畫面與動作 Visual & Camera (ZH)**：錄製文件頁現行路由 /proto/me/documents（藍角標）。畫面展示文件分類（出世紙、證件、收據等），媽媽手機或平板喺文件夾快速揀小朋友相關文件。鏡頭疊加藥物紀錄特寫（/proto/helper/log 藥物項目：藥名、劑量、時間欄位），旁白重點提醒：所有用藥劑量嚴格按醫生／包裝標籤指示記錄，App 只記事實同防重複提醒。
- **Visual & Camera (English)**：Screen record live documents folder /proto/me/documents (blue badge): categories such as birth certificate, IDs and medical receipts. Show selecting the child's relevant file. Overlay close-up of the medicine log entry (/proto/helper/log medicine item: name, dosage, time fields). On-screen note: doses follow doctor/pack-label instructions only; the app records facts to prevent duplicate dosing.
  - Capacitor 實錄（HTTP 200 實測）：`/proto/me/documents` — https://aimeee.roadlogica.com/mobile/proto/me/documents
- **旁白 VO（香港廣東話）**：「去急症室或者診所最驚漏咗文件。出世紙、證件同醫療收據喺文件夾有固定位置；醫生問『幾點食過邊隻藥、幾多劑量』，佢哋直接將紀錄畀醫生睇，唔使喺診症室入面靠估。」
- **旁白英文對照 VO (English)**：Birth certificate, ID and receipts sit in one folder, and when the doctor asks what dose was given and at what time, the exact log is right there to show.
- **畫面大字字幕 Caption ZH**：**文件有固定位置 · 用藥紀錄直接出示**
- **英文字幕 Caption EN**：Documents filed · Dose history ready
- **音效／音樂 Sound**：拉鏈聲

#### 鏡頭 6 · 01:57–02:22（25 秒）· 實拍＋手機畫面分屏

- **鏡頭性質／英文 Shot type**：實拍＋手機畫面分屏 / Split screen: live action + phone UI
- **畫面與動作 Visual & Camera (ZH)**：翌日中午 11:30，爺爺嫲嫲嚟屋企幫手煲粥睇住小朋友（實拍長者溫馨畫面）。畫面右半錄製祖父母現行大字介面 /proto/grandparent（藍色角標）：見到『今日嘅寶寶日誌』大圖卡顯示今日食藥同睡眠記錄；隨後插一張清楚動畫卡演示權限界線：嘗試翻尋日／過去一星期紀錄時，server 拒絕回傳（標明 403 baby_log.out_of_scope），亦睇唔到父母嘅健康憂慮筆記。長者笑住指住大圖同 Hoiyi 講『佢今朝食過藥喇，你放心去返工』。
- **Visual & Camera (English)**：11:30 next morning, grandparents arrive to cook congee and watch the child (warm live action). Right half records live grandparent view /proto/grandparent (blue badge): large-type '今日嘅寶寶日誌' today's log showing medication and sleep times. Then an animation card demonstrates scope: trying to open yesterday's or last week's entries is refused by the server (labelled 403 baby_log.out_of_scope) and parents' private worry notes stay hidden. Grandma smiles and tells Hoiyi he already had medicine so she can go to work.
  - Figma 畫面：**「育嬰首頁 · 成長與個人記錄」**（圖層名：育嬰首頁 · 成長與個人記錄 ｜ 英文：Baby Home · Growth & Personal Log） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/yuer-babyhome.html) · [原始頁](https://aimeee.roadlogica.com/figma/yuer-babyhome.html) · 縮圖 `screen-thumbs/yuer-babyhome.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/grandparent` — https://aimeee.roadlogica.com/mobile/proto/grandparent
- **旁白 VO（香港廣東話）**：「到咗中午，婆婆過嚟幫手煲粥睇住孫仔。佢用自己手機嘅大字版，睇到『今日』幾點食過藥——就咁夠佢安心幫手。佢翻唔到上個星期嘅舊帳，server 會擋住；媽媽自己嘅憂慮筆記佢亦睇唔到。幫手要有權限，但權限剛剛好就夠。」
- **旁白英文對照 VO (English)**：Grandma sees today's log in large type — enough to care for him this afternoon. Yesterday's history is refused by the server, and mum's private worry notes stay private.
- **角色對白 Dialogue — 婆婆（廣東話原聲）**：佢今朝十點食過藥啦，你放心去開會，我睇住佢。 ／ EN: He had his medicine at ten this morning — go to your meeting with peace of mind.
- **畫面大字字幕 Caption ZH**：**祖父母只看今日 · 翻舊帳會被 server 擋**
- **英文字幕 Caption EN**：Grandparents see today only · History blocked server-side
- **音效／音樂 Sound**：廚房煲粥聲

#### 鏡頭 7 · 02:22–02:44（22 秒）· 動畫字卡／規格示意

- **鏡頭性質／英文 Shot type**：動畫字卡／規格示意 / Motion card / spec illustration
- **畫面與動作 Visual & Camera (ZH)**：全屏安靜承諾字卡（D5 圖示：無廣告圓圈斜線）：左邊列出『在 Aimeee 生病／護理畫面入面』——零商業推廣、精選與贊助分開、紅旗熱線離線顯示；右邊展示 T2-3 Accept 原文片段：「no_commerce 項目永遠唔見廣告」同「helper 只見今日+聽日」原則。畫面背景模糊播放平靜嘅客廳午後陽光，小朋友瞓緊覺。
- **Visual & Camera (English)**：Full-screen calm-promise graphic with D5 no-ad icon: left side lists what holds on Aimeee illness/care screens — zero commercial promotion, editorial vs sponsored separated, offline red-flag helplines; right side quotes T2-3 Accept lines verbatim ('no_commerce 項目永遠唔見廣告' and helper scope today + tomorrow). Soft-focus background of quiet afternoon light and a sleeping child.
  - Capacitor 實錄（HTTP 200 實測）：`/proto/helper/help` — https://aimeee.roadlogica.com/mobile/proto/helper/help
- **旁白 VO（香港廣東話）**：「呢種凌晨場景仲有一條好重要嘅規矩：生病同護理畫面，零商業推廣。三點幾發緊燒，冇一個媽媽應該喺嗰刻見到『快啲買呢支增強免疫力補充品』嘅廣告。」
- **旁白英文對照 VO (English)**：One more rule for nights like this: zero commercial promotion on illness and care screens. No parent should see a supplement ad at 3 a.m.
- **畫面大字字幕 Caption ZH**：**生病護理時刻 · 零廣告打擾**
- **英文字幕 Caption EN**：Zero ads during illness and care
- **音效／音樂 Sound**：靜音三秒後柔和鋼琴一音

#### 鏡頭 8 · 02:44–03:06（22 秒）· 動畫字卡／規格示意

- **鏡頭性質／英文 Shot type**：動畫字卡／規格示意 / Motion card / spec illustration
- **畫面與動作 Visual & Camera (ZH)**：片尾總結卡（三欄角色貢獻圖＋估算標籤）：姐姐（記錄＋離線警號）→ 爸媽（送診＋文件＋改期）→ 祖父母（今日陪伴＋煲粥）；下方列出三項推論估算慳時點（每項附『估算』標記）同免責細字『本片為產品體驗演示，醫療判斷請遵醫囑』。
- **Visual & Camera (English)**：Closing three-column role-summary card plus estimate labels: Joy (logging + offline red flag) → parents (doctor visit + documents + rescheduling) → grandparents (today's care + soup). List the three estimated time savings below, each marked '估算', with a clear footer '本片為產品體驗演示，醫療判斷請遵醫囑 (Product UX demo, not medical advice)'.
  - Figma 畫面：**「姐姐日程 · 小朋友紀錄」**（圖層名：姐姐日程 · 小朋友紀錄 ｜ 英文：Helper Schedule · Child Records） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/sis-child-records.html) · [原始頁](https://aimeee.roadlogica.com/figma/sis-child-records.html) · 縮圖 `screen-thumbs/sis-child-records.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/parenting/baby-log` — https://aimeee.roadlogica.com/mobile/proto/parenting/baby-log
- **旁白 VO（香港廣東話）**：「發燒夜慳返嘅十幾二十分鐘，買唔到嘅係安心。App 唔醫病，佢只係將混亂嘅交接變得有秩序，等最緊要嗰幾分鐘留返俾小朋友同醫生。」
- **旁白英文對照 VO (English)**：The app doesn't treat illness — it removes chaos from the handoff, so the critical minutes belong to the child and the doctor.
- **畫面大字字幕 Caption ZH**：**App 唔醫病 · 佢令交接唔亂（時間為推論估算）**
- **英文字幕 Caption EN**：It doesn't treat — it keeps handoffs calm (estimates labelled)
- **音效／音樂 Sound**：主題音樂柔和收尾

---

<a id="ep05"></a>
## EP05 · 凌晨 02:10 陣痛：Karen 唔想再爬論壇——紅旗界線、生產卡與「我哋有變化」
**02:10 Contractions · Karen's Calm Path Through Labour** ｜ 所屬：第二輯：安全、孕產與成長 — 護理時刻唔賣嘢、唔嚇人

- **片長 Runtime**：**03:28**（208 秒 · 9 個鏡頭，逐鏡秒數實加）
- **手冊角色 Personas**：P02 孕產媽（[手冊](https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p2)）
- **正典對照 Canon refs**：合約故事 — ｜ 預定義流程 pregnancy-today, birth-day, pregnancy-change, postpartum-mood, advisor-safety ｜ 規則／指示 D3, D5, D11, weekContentStatus signed_off
- **來源標籤 Source pills**：LivingOS、Capacitor、Owner/LISTEN、Figma、推導 Est.

**本集故事主線 Premise**：Karen 38 週懷孕，佢最想要嘅唔係更多資訊，而係一句清楚界線：『咩係正常，咩要即刻去醫院』。呢集由孕晚期記錄行到臨產分岔路，亦正面講出哀傷保護同 D11 延後範圍。

*English premise*: At 38 weeks Karen doesn't want more information — she wants to know what is normal and what needs hospital care now. From late-pregnancy tracking to labour branches, including honest grief-care and D11 boundaries.

### 省時估算 Time Saved（Heuristic Estimates — 全部為推論估算，非問卷實測）

- 推論估算：紅旗界線直接寫清楚，比起 Karen 凌晨『論壇爬 20 個 post 再 PM 人問』慳約 20–40 分鐘恐慌搜尋（估算），並避免延誤真正要即刻入院嘅情況。
  - EN: Heuristic estimate: clear red-flag thresholds vs Karen's habit of 'reading 20 forum posts and DMing strangers at 3 a.m.' save an estimated 20–40 minutes of panicked searching (estimate), while reducing delay to hospital care when genuinely urgent.
- 推論估算：`我要生喇` 離線卡將產房電話、中文的士路線同待產文件放一齊，陣痛緊嗰 10 分鐘唔使全家分工翻 WhatsApp 搵地址（估算；避免因漏文件白行一趟醫院嘅幾個鐘）。
  - EN: Heuristic estimate: an offline labour card combining hospital phone, Chinese taxi directions and document list means the family isn't searching WhatsApp for addresses during a 10-minute contraction wave — and avoids hospital trips wasted on missing papers (estimate).

### 其他人點樣幫手 How Others Help

- 老公 Marcus：5 日侍產假之外，提早喺共享頁核對待產包、設定車路線、外出處理入院文件掃描同出世紙手續；陣痛或哀傷緊急情況佢亦有權幫手觸發保護開關。
  - EN: Husband Marcus: beyond his 5 days' paternity leave he checks hospital-bag prep early, presets driving routes, handles admission document scanning and birth-registration errands — and has permission to trigger the grief-protection switch in emergencies.
- 醫護簽核內容與 server 孕週：孕週按預產期 280 日計，週內容未經醫護簽核唔出街（顯示準備中）；Aimeee 唔代寫生育計劃。
  - EN: Clinically signed-off content and server week count: pregnancy weeks computed by server from due date; unsigned weekly content never published (shows preparing); Aimeee never writes the birth plan for the family.
- 陪月（預約 28 日產後更）：出院後接共享寶寶日誌，少啲逐日口述問新媽媽。
  - EN: Booked confinement nanny (28 days post-discharge): takes over shared baby logs after discharge, reducing day-by-day oral briefing to a recovering mother.

### 現行實作、設計意圖與範圍邊界 Scope & Honesty Notes

> 重要拍攝邊界：① `weekContentStatus == "signed_off"` 先顯示孕週內容，未簽核要出『準備中』；水果大小對比附免責聲明『大小為趣味類比，並非個人胎兒量度』。② `我要生喇` 一撳離線總卡屬預定義 flow `birth-day` 關鍵設計（`/proto/parenting/prep` 現行已可實錄待產清單同 birth-plan GET/PUT，但離線總卡本身未見獨立 Figma 畫面／完整現行卡）——劇本第 5 鏡頭明確用『規格示意卡』拍，唔當已上線功能宣傳。③ 預定義 `我哋有變化`（flow `pregnancy-change`）同樣用規格示意＋現行 `/proto/parenting/mood` 實錄分清。④ **D11（All A）明確延後 P06 惡露詳細追蹤與 P07 母乳庫存容量**——本集刻意唔用 `yuer-p06`／`yuer-p07` 圖當待產清單預覽，並設專鏡頭解釋延後原因。
>
> **EN**: Critical production boundaries: 1) weekly content only displays when weekContentStatus == "signed_off"; unsigned weeks show '準備中' (preparing), and fruit size analogies carry the exact disclaimer '大小為趣味類比，並非個人胎兒量度'. 2) The '我要生喇' one-tap offline labour card belongs to pre-defined flow birth-day: while /proto/parenting/prep is live for hospital checklists and birth-plan GET/PUT, the master offline card itself has no standalone Figma artboard / complete live card — Scene 5 therefore uses a clearly labelled spec card. 3) Pre-defined '我哋有變化' (flow pregnancy-change) is likewise shot as a spec card separated from live /proto/parenting/mood capture. 4) Under Owner All A D11, P06 detailed lochia tracking and P07 milk-storage capacity are deferred — this episode deliberately avoids using yuer-p06 / yuer-p07 as hospital-bag visuals and dedicates a card to explaining the deferral.

### 本集引用正典原文 Verbatim Canon Evidence（LivingOS／personas.json／flows.json／預定義域故事）

- **預定義原型原話（`personas.json` id `karen` · LivingOS）**：「我想知咩係正常，咩要即刻去醫院——唔好淨係同我講「請諮詢醫生」。」
  - 角色：Karen Lau 劉嘉欣 ｜ 紅線（原文）：Alarmist content or scary statistics; Baby-product sales pushed at 3 a.m.; Wrong medical information
  - 手冊章節：https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p2
- **flows.json 預定義流程 `pregnancy-today`（Pregnancy: onboarding, Today and when to worry）**：Goal 原話 = A calm daily companion that knows the week, the appointments and exactly when something is a reason to call the hospital.；Trigger = 「我懷孕了」 during onboarding, or later from 育兒.
- **flows.json 預定義流程 `birth-day`（Labour starts: the one-tap hospital card）**：Goal 原話 = Everything needed in one place, working without signal: the hospital number, the route, the bag checklist and who to tell.；Trigger = Contractions at 02:10 at 38+6 weeks.
- **flows.json 預定義流程 `pregnancy-change`（「我哋有變化」: when a pregnancy ends or a baby needs special care）**：Goal 原話 = Stop everything that would hurt, offer the right support, and let the family decide what to keep.；Trigger = A miscarriage, a stillbirth, or a baby admitted to special care.
- **flows.json 預定義流程 `postpartum-mood`（A gentle postpartum mood check-in）**：Goal 原話 = Notice low mood early and connect her to real help, privately.；Trigger = An opt-in check in the third trimester, then at about 6–8 weeks and 4–6 months after the birth (timing set by the clinical lead).
- **LivingOS 預定義域故事 §3.13（Mood Check-in）**：As a family member, I need to record my daily mood privately. ｜ 範例規則：HomeMood: 充滿能量, 平靜安穩, 有點緊繃；Personal only (「只有你自己睇到」)
- **LivingOS 預定義域故事 §1.4（Safety Cards (ClinicalReviewer)）**：As a Clinical Reviewer, I need to manage crisis cards and red-flag safety content with version control. ｜ 範例規則：Columns: card title, live version, draft version, last updated；Actions: Create version, Publish version

### 逐鏡頭拍攝劇本 Scene-by-Scene Shooting Script

#### 鏡頭 1 · 00:00–00:23（23 秒）· 實拍情境

- **鏡頭性質／英文 Shot type**：實拍情境 / Live action
- **畫面與動作 Visual & Camera (ZH)**：凌晨 00:40，Karen 側瞓喺床度好辛苦先起身，攞手機想查新出現嘅身體症狀。特寫手機瀏覽器 6 個開啟分頁：討論區、母嬰論壇、匿名帖。佢臉上寫住猶豫同驚。畫面疊出 Karen 預定義紅線卡：『唔好嚇人統計數字 · 唔好凌晨推奶粉廣告 · 唔好錯誤醫療資訊』。
- **Visual & Camera (English)**：00:40 a.m. Karen sits up slowly in bed, unable to sleep comfortably, and reaches for her phone to check a new physical symptom. Close-up on six open mobile browser tabs: forums and anonymous threads. Her face shows hesitation and worry. Overlay Karen's pre-defined red-line card: no scary statistics, no 3 a.m. formula ads, no wrong medical info.
  - Figma 畫面：**「孕吐記錄 · 唯一頁面實例」**（圖層名：孕吐記錄 · 唯一頁面實例 ｜ 英文：Morning Sickness / Nausea Log） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/yuer-pregnancy.html) · [原始頁](https://aimeee.roadlogica.com/figma/yuer-pregnancy.html) · 縮圖 `screen-thumbs/yuer-pregnancy.webp`
- **旁白 VO（香港廣東話）**：「三十八週嘅 Karen 做過老師，慣咗做資料搜集；但懷孕最後三個星期，凌晨爬二十個論壇帖，佢只會越睇越驚。」
- **旁白英文對照 VO (English)**：Karen is a teacher and used to researching everything. But at thirty-eight weeks, scrolling twenty forum threads at midnight only makes her more afraid.
- **畫面大字字幕 Caption ZH**：**38 週凌晨 · 20 個論壇帖只會更驚**
- **英文字幕 Caption EN**：38 weeks · 20 forum posts won't calm you down
- **音效／音樂 Sound**：夜晚冷氣低鳴

#### 鏡頭 2 · 00:23–00:48（25 秒）· 屏幕錄製（Capacitor 實錄）

- **鏡頭性質／英文 Shot type**：屏幕錄製（Capacitor 實錄） / Screen recording (live Capacitor)
- **畫面與動作 Visual & Camera (ZH)**：屏幕錄製現行孕期主頁 /proto/parenting/pregnancy（藍色角標 Capacitor 實錄）。展示由 server 按預產期 280 日計算嘅孕週同倒數，鏡頭特寫頁面上孕週內容嘅簽核標示；插入動畫註解卡：未簽核狀態顯示「準備中」，通過 weekContentStatus == "signed_off" 先出內容。下方並排展示水果大小趣味類比同原字免責聲明『大小為趣味類比，並非個人胎兒量度』。左上角放 Karen 引用字卡淡入淡出。
- **Visual & Camera (English)**：Screen record live pregnancy view /proto/parenting/pregnancy (blue Capacitor badge). Show server-calculated week and countdown from due date (280 days), framing any signed-off label on weekly content; add a clean graphic noting unapproved content shows '準備中' (preparing) until weekContentStatus == "signed_off". Show the fruit-size analogy with its exact disclaimer '大小為趣味類比，並非個人胎兒量度'. Fade in Karen's quote card top-left.
  - Figma 畫面：**「里程碑 · 唯一頁面實例」**（圖層名：里程碑 · 唯一頁面實例 ｜ 英文：Milestones） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/yuer-milestones.html) · [原始頁](https://aimeee.roadlogica.com/figma/yuer-milestones.html) · 縮圖 `screen-thumbs/yuer-milestones.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/parenting/pregnancy` — https://aimeee.roadlogica.com/mobile/proto/parenting/pregnancy
- **旁白 VO（香港廣東話）**：「Karen 嘅預定義檔案原話係：『我想知咩係正常，咩要即刻去醫院——唔好淨係同我講「請諮詢醫生」』。所以 App 裏面孕週由伺服器計，每週內容要過咗醫護簽核先出得街；連胎兒大小用生果做類比，都白紙黑字寫明只係趣味類比，唔係幫你個 BB 度過尺寸。」
- **旁白英文對照 VO (English)**：Karen's persona quote: 'Tell me what is normal and what needs the hospital now — don't just tell me to consult a doctor.' Pregnancy weeks come from the server, and weekly content only appears after clinical sign-off.
- **畫面大字字幕 Caption ZH**：**孕週以伺服器為準 · 週內容要醫護簽核**
- **英文字幕 Caption EN**：Server-calculated week · Clinically signed-off content
- **音效／音樂 Sound**：輕柔心跳節拍

#### 鏡頭 3 · 00:48–01:10（22 秒）· 實拍＋手機畫面分屏

- **鏡頭性質／英文 Shot type**：實拍＋手機畫面分屏 / Split screen: live action + phone UI
- **畫面與動作 Visual & Camera (ZH)**：下午 15:00，Karen 喺屋企梳化一撳記錄今日狀態：左邊現行路由錄製 /proto/parenting/checkin（今日孕況晶片選中 #FFF0E6、五種心情選擇器）；右邊現行 /proto/parenting/vomit 頁面展示孕吐記錄列表，並插入 Figma yuer-pregnancy（標示其真實畫面名）作 4x 對照。鏡頭示範新增紀錄、7 日柱狀圖更新，再示範撳刪除時彈出二次確認『刪除後不能還原』，主按鈕用單一危險紅 danger #C83F55（D10），旁邊小字強調『數字旁只講次數事實，唔判斷是否異常』。
- **Visual & Camera (English)**：3:00 p.m., Karen logging on the sofa in one tap. Split screen: left live capture of /proto/parenting/checkin (selected pregnancy chip #FFF0E6 and five mood choices); right live /proto/parenting/vomit list with Figma yuer-pregnancy (labelled by its real gallery title) as 4x comparison. Show adding an entry and the 7-day bar chart updating, then a delete two-step confirm with verbatim '刪除後不能還原' and single danger-red button #C83F55 (D10). Side note: counts are stated as facts, never labelled abnormal.
  - Figma 畫面：**「孕吐記錄 · 唯一頁面實例」**（圖層名：孕吐記錄 · 唯一頁面實例 ｜ 英文：Morning Sickness / Nausea Log） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/yuer-pregnancy.html) · [原始頁](https://aimeee.roadlogica.com/figma/yuer-pregnancy.html) · 縮圖 `screen-thumbs/yuer-pregnancy.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/parenting/checkin` — https://aimeee.roadlogica.com/mobile/proto/parenting/checkin
  - Capacitor 實錄（HTTP 200 實測）：`/proto/parenting/vomit` — https://aimeee.roadlogica.com/mobile/proto/parenting/vomit
- **旁白 VO（香港廣東話）**：「日常記錄佢淨係想一撳就儲存：今日精神點、有冇孕吐，數字就係數字，系統唔亂判『異常』嚇你。真係要刪一筆記錄，就用一次明確嘅二次確認，一隻統一嘅危險紅掣，唔好成頁掣都紅色令人亂撳。」
- **旁白英文對照 VO (English)**：Daily check-ins log facts in one tap without labelling them abnormal. Deleting a record asks once for clear confirmation in a single danger-red button.
- **畫面大字字幕 Caption ZH**：**一撳記事實 · 唔亂判異常 · 刪除一次確認**
- **英文字幕 Caption EN**：Tap to log facts · No alarmist labels · D10 clear delete
- **音效／音樂 Sound**：柔和木琴點音

#### 鏡頭 4 · 01:10–01:34（24 秒）· 屏幕錄製（Capacitor 實錄）

- **鏡頭性質／英文 Shot type**：屏幕錄製（Capacitor 實錄） / Screen recording (live Capacitor)
- **畫面與動作 Visual & Camera (ZH)**：傍晚 18:30，老公 Marcus 收工返嚟負責待產包。屏幕錄製現行 /proto/parenting/prep（藍角標）：展示待產包提醒 sheet（尚待準備 N 項）同家庭生產計劃清單；畫面特寫 Aimeee 原則字卡『Aimeee 唔會代寫生育計劃』——自然產／剖腹偏好、陪產人選由家庭決定。接著錄製 /proto/me/documents，Marcus 將入院文件影相／掃描存入文件夾。
- **Visual & Camera (English)**：6:30 p.m., husband Marcus takes over hospital-bag prep after work. Screen record live /proto/parenting/prep (blue badge): hospital-bag reminder sheet (尚待準備 N 項 count) and family birth-plan checklist. Overlay principle card 'Aimeee 唔會代寫生育計劃' — vaginal vs C-section preferences and birth partner are chosen by the family. Cut to recording /proto/me/documents as Marcus scans admission documents into the folder.
  - Figma 畫面：**「P08 BB日曆」**（圖層名：P08 BB日曆 ｜ 英文：P08 Baby Calendar） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/yuer-p08.html) · [原始頁](https://aimeee.roadlogica.com/figma/yuer-p08.html) · 縮圖 `screen-thumbs/yuer-p08.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/parenting/prep` — https://aimeee.roadlogica.com/mobile/proto/parenting/prep
  - Capacitor 實錄（HTTP 200 實測）：`/proto/me/documents` — https://aimeee.roadlogica.com/mobile/proto/me/documents
- **旁白 VO（香港廣東話）**：「待產呢part交俾老公。頁面會提你仲爭幾多項未執，生育計劃清單由你兩公婆自己決定點寫——Aimeee 唔會代你揀剖腹定自然產。Marcus 負責將入院文件掃入文件夾，出門嗰日唔使全家搵出世紙影本。」
- **旁白英文對照 VO (English)**：Marcus takes over hospital-bag prep. The checklist counts remaining items, the family writes their own birth-plan preferences, and Marcus scans admission documents into the shared folder.
- **畫面大字字幕 Caption ZH**：**爸爸執文件 · 家庭自己決定生育計劃**
- **英文字幕 Caption EN**：Dad handles the paperwork · Family owns the birth plan
- **音效／音樂 Sound**：拉鏈收袋聲

#### 鏡頭 5 · 01:34–02:00（26 秒）· 動畫字卡／規格示意

- **鏡頭性質／英文 Shot type**：動畫字卡／規格示意 / Motion card / spec illustration
- **畫面與動作 Visual & Camera (ZH)**：規格示意鏡頭（黃色虛線框卡，角標 LivingOS flow birth-day · 規格示意）：動畫線框呈現預定義離線生產卡 我要生喇：上方大字宮縮間隔計時器，中央一個大電話圖示『致電產房』，下方『中文大字路線』卡俾司機睇同『待產文件清單』打勾狀態。明確疊加右上角細字『預定義設計意圖 · 未見獨立 Figma 畫面／完整現行總卡』。旁白朗讀時後面插一段實拍：凌晨的士後座，Marcus 揸電話俾司機睇大字中文醫院地址，Karen 握住手冊呼吸。
- **Visual & Camera (English)**：SPEC ILLUSTRATION SHOT (yellow dashed frame card, badge 'LivingOS flow birth-day · 規格示意'): animated wireframe of the pre-defined offline '我要生喇' labour card: contraction-interval timer on top, large phone icon '致電產房' in centre, big-Chinese-character taxi directions card below plus document checklist ticks. Clear small tag top-right: '預定義設計意圖 · 未見獨立 Figma 畫面／完整現行總卡'. Intercut with live action in a night taxi: Marcus holds the phone with large Chinese hospital directions toward the driver while Karen grips the handbook and breathes.
  - 鏡頭性質：**規格示意鏡頭（非獨立 Figma 已建全頁，絕不冒認已上線）**
  - Capacitor 實錄（HTTP 200 實測）：`/proto/parenting/prep` — https://aimeee.roadlogica.com/mobile/proto/parenting/prep
- **旁白 VO（香港廣東話）**：「到咗凌晨兩點十分真係開始陣痛嗰刻，預定義設計有一張 我要生喇 離線總卡：宮縮計時、產房電話、中文大字路線同文件清單放埋一齊。呢張卡而家仲係預定義規格方向，所以我哋用示意圖畀你睇——佢想慳嘅，係陣痛緊嗰十分鐘全家互相問『地址喺邊』嘅混亂。」
- **旁白英文對照 VO (English)**：At 02:10 when contractions start, the pre-defined birth-day flow describes one offline card: contraction timer, maternity ward phone number, big Chinese taxi directions and document checklist. This is pre-defined intent, shown here as a spec card.
- **畫面大字字幕 Caption ZH**：**規格示意：我要生喇 離線總卡（flow birth-day）**
- **英文字幕 Caption EN**：Spec illustration: offline labour card (flow birth-day)
- **音效／音樂 Sound**：時鐘秒針滴答變慢，音樂溫柔托住

#### 鏡頭 6 · 02:00–02:20（20 秒）· 動畫字卡／規格示意

- **鏡頭性質／英文 Shot type**：動畫字卡／規格示意 / Motion card / spec illustration
- **畫面與動作 Visual & Camera (ZH)**：誠實邊界字卡（深紫灰標題條『D11 · All A 裁決』）：白紙黑字寫明 P06 惡露詳細追蹤 同 P07 母乳庫存容量 延後 至後端欄位與醫護文案獲批，timeline 先採現行列表版式。畫面右側小窗放一般孕產列表版式示意（yuer-p05 媽媽產後記錄或 yuer-p03 飲奶記錄——只用一般記錄頁作版式對照，並加字『非 D11 延後細項』）。
- **Visual & Camera (English)**：Honesty boundary card (deep slate title bar 'D11 · All A 裁決'): plain statement that P06 detailed lochia tracking and P07 breast-milk storage capacity are deferred until backend fields and clinical copy are approved, with timeline using the current list layout. Right inset shows a general postpartum/feeding list layout (yuer-p05 mother postpartum log or yuer-p03 feeding log — general list pages only, tagged '版式對照 · 非 D11 延後細項').
  - Figma 畫面：**「P05 媽媽產後記錄」**（圖層名：P05 媽媽產後記錄 ｜ 英文：P05 Postpartum Mother Log） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/yuer-p05.html) · [原始頁](https://aimeee.roadlogica.com/figma/yuer-p05.html) · 縮圖 `screen-thumbs/yuer-p05.webp`
- **旁白 VO（香港廣東話）**：「有啲位我哋特登唔拍成已經做到：P06 惡露詳細追蹤同 P07 母乳庫存容量，Owner 已經明確裁決延後，等後端欄位同醫護文案批咗先做好佢。半桶水嘅假醫療功能，寧願唔出。」
- **旁白英文對照 VO (English)**：Two items we deliberately do not present as shipped: P06 detailed lochia tracking and P07 milk-storage capacity are deferred by Owner ruling D11 until backend fields and clinical copy are approved.
- **畫面大字字幕 Caption ZH**：**D11：未成熟功能誠實延後**
- **英文字幕 Caption EN**：D11: unready features deferred honestly
- **音效／音樂 Sound**：平靜單音

#### 鏡頭 7 · 02:20–02:42（22 秒）· 動畫字卡／規格示意

- **鏡頭性質／英文 Shot type**：動畫字卡／規格示意 / Motion card / spec illustration
- **畫面與動作 Visual & Camera (ZH)**：溫柔轉場，光線由暖黃轉成安靜的晨灰。規格示意鏡頭（黃虛線卡 flow pregnancy-change）：動畫展示預定義路徑「我哋有變化」：一個克制、唔花巧嘅開關，下面寫『可由媽媽或 Marcus 觸發』，撳下後字卡顯示即時靜音一般孕期推送（Pushes pause）、收起生育提醒轟炸、轉入哀傷支援資訊。全程冇嬰兒用品圖案。
- **Visual & Camera (English)**：Gentle lighting shift from warm yellow to quiet morning grey. SPEC ILLUSTRATION card (yellow dashed frame 'flow pregnancy-change'): animated wireframe of pre-defined path '我哋有變化' — one restrained toggle labelled as triggerable by mum or Marcus; after tapping, text shows routine pregnancy pushes paused (Pushes pause) and quiet bereavement-support content replacing milestone reminders. No baby-product graphics anywhere on screen.
  - 鏡頭性質：**規格示意鏡頭（非獨立 Figma 已建全頁，絕不冒認已上線）**
- **旁白 VO（香港廣東話）**：「但懷孕唔總係童話結局。預定義流程入面有一個保護開關叫『我哋有變化』——如果遇到流產、死胎或者 BB 需要特殊護理，媽媽或者 Marcus 一撳，一般孕期提醒就即刻暫停，介面換成安靜、溫和嘅支援內容，唔會第二朝仲彈『恭喜你進入第 39 週』。」
- **旁白英文對照 VO (English)**：Not every pregnancy has the ending we hope for. The pre-defined '我們有變化' switch — triggered by mum or Marcus — pauses routine pregnancy pushes and replaces them with quiet bereavement support.
- **畫面大字字幕 Caption ZH**：**「我哋有變化」：即時靜音一般提醒 · 哀傷支援**
- **英文字幕 Caption EN**：When pregnancy changes: pause reminders, offer quiet support
- **音效／音樂 Sound**：音樂近乎靜止，只留溫暖低音

#### 鏡頭 8 · 02:42–03:06（24 秒）· 屏幕錄製（Capacitor 實錄）

- **鏡頭性質／英文 Shot type**：屏幕錄製（Capacitor 實錄） / Screen recording (live Capacitor)
- **畫面與動作 Visual & Camera (ZH)**：接著用實錄連結返到真實支援：錄製現行 /proto/parenting/mood（藍角標 Capacitor 實錄，EPDS 頁面）。畫面強調三點並用放大字卡呈現 T5-1 Accept 私隱規則：『health 類加密；私密內容永不進 advisor context；helper 只見自己填過的』。動畫示範當答案觸發自傷風險訊號時，危機支援卡（離線可見熱線電話號碼）置頂出現，旁邊冇任何購物或育兒課程推薦。
- **Visual & Camera (English)**：Connect back to real live support: screen record live route /proto/parenting/mood (blue badge, EPDS page). Highlight three facts with large captions quoting T5-1 Accept verbatim: 'health 類加密；私密內容永不進 advisor context；helper 只見自己填過的'. Animated demo shows when answers trigger self-harm risk signals, the crisis support card (offline-visible helpline numbers) pins to the top — with zero shopping or parenting-course ads beside it.
  - Figma 畫面：**「孕吐記錄 · 唯一頁面實例」**（圖層名：孕吐記錄 · 唯一頁面實例 ｜ 英文：Morning Sickness / Nausea Log） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/yuer-pregnancy.html) · [原始頁](https://aimeee.roadlogica.com/figma/yuer-pregnancy.html) · 縮圖 `screen-thumbs/yuer-pregnancy.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/parenting/mood` — https://aimeee.roadlogica.com/mobile/proto/parenting/mood
- **旁白 VO（香港廣東話）**：「日常真係有低落嘅日子，佢可以喺私隱保護下自願做 EPDS 自評——健康類資料加密，答案永遠唔會攞去餵 AI 顧問當背景資料，連姐姐都睇唔到。一旦出現自傷風險訊號，頁面最頂即刻係危機支援熱線，而且離線都睇到個電話號碼。」
- **旁白英文對照 VO (English)**：Voluntary EPDS answers stay encrypted, never enter advisor context, and are invisible to the helper. Self-harm risk pins an offline-visible crisis helpline card to the top — never shopping ads.
- **畫面大字字幕 Caption ZH**：**EPDS 私密自評 · 自傷訊號 → 離線熱線置頂**
- **英文字幕 Caption EN**：Private EPDS · Crisis helpline pinned offline
- **音效／音樂 Sound**：溫暖弦樂慢慢回升

#### 鏡頭 9 · 03:06–03:28（22 秒）· 動畫字卡／規格示意

- **鏡頭性質／英文 Shot type**：動畫字卡／規格示意 / Motion card / spec illustration
- **畫面與動作 Visual & Camera (ZH)**：片尾總結（三張卡並排）：① 日常可錄屏（prep、checkin、vomit、mood 已實測 200）② 預定義規格方向（離線生產總卡、我哋有變化 保護流）③ D11 明確延後（P06／P07）——將三類界線分色標出，旁邊列出兩項推論估算慳時數字（加『估算』標）。最後打出 Karen 原話尾句：『先講清楚界線，媽媽先可以安心。』
- **Visual & Camera (English)**：Closing three-column summary cards: 1) Live capture today (prep, checkin, vomit, mood all verified HTTP 200) 2) Pre-defined design intent (offline labour master card, pregnancy-change protection flow) 3) Deferred under D11 (P06 / P07). Colour-code the three tiers and list the two heuristic time-saving estimates with '估算' tags. End on Karen's line rendered as a clean end card.
  - Figma 畫面：**「里程碑 · 唯一頁面實例」**（圖層名：里程碑 · 唯一頁面實例 ｜ 英文：Milestones） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/yuer-milestones.html) · [原始頁](https://aimeee.roadlogica.com/figma/yuer-milestones.html) · 縮圖 `screen-thumbs/yuer-milestones.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/parenting/prep` — https://aimeee.roadlogica.com/mobile/proto/parenting/prep
- **旁白 VO（香港廣東話）**：「呢一集想講嘅係：真係關心一個孕婦，唔係將所有嘢包成『已經做到』，而係清楚講明今日做到邊、目標係點、邊啲寧願延後。界線清楚，媽媽同 Marcus 先分得落手互相幫。」
- **旁白英文對照 VO (English)**：Caring for a pregnant woman means being honest about what is live today, what is designed intent, and what we deliberately defer. Clear boundaries let Karen and Marcus help each other.
- **畫面大字字幕 Caption ZH**：**現行 · 預定義 · 延後 — 三樣分清楚**
- **英文字幕 Caption EN**：Live · Pre-defined · Deferred — clearly separated
- **音效／音樂 Sound**：主題音樂收束

---

<a id="ep06"></a>
## EP06 · BB 出世頭 30 日：出世登記唔錯過、單手餵奶記錄同陪月出月交接
**The First 30 Days · Feeds at 3 a.m. and a Smooth Handover** ｜ 所屬：第二輯：安全、孕產與成長 — 護理時刻唔賣嘢、唔嚇人

- **片長 Runtime**：**03:04**（184 秒 · 8 個鏡頭，逐鏡秒數實加）
- **手冊角色 Personas**：P02 孕產媽（[手冊](https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p2)）、P08 陪月（[手冊](https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p8)）、P05 爸爸（[手冊](https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p5)）、P06 姐姐（[手冊](https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p6)）
- **正典對照 Canon refs**：合約故事 T5-1, T2-2 ｜ 預定義流程 baby-log, sign-out-handover, helper-handoff ｜ 規則／指示 D5, D9, D11
- **來源標籤 Source pills**：Capacitor、Figma、LivingOS、Owner/LISTEN

**本集故事主線 Premise**：由 Karen 出院返屋企開始：點樣由懷孕介面轉到 BB 介面而舊紀錄唔洗白，爸爸做埋政府登記行政，陪月單手記奶量，夜晚開低光模式，去健康院打針前全家見到同一張衛生署表。

*English premise*: From discharge home: switching from pregnancy to baby view without losing history, dad handling birth registration admin, one-handed logs, low-light night feeds and DH vaccine schedules.

### 省時估算 Time Saved（Heuristic Estimates — 全部為推論估算，非問卷實測）

- 推論估算：『同上次一樣』複製上次餵奶份量＋四磁貼顯示距離上次幾耐，凌晨單手記錄由逐格打字縮成幾秒一撳（估算每夜 3–5 次合計慳 5–10 分鐘清醒時間）。
  - EN: Heuristic estimate: 'same as last time' copying of feed amounts plus time-since-last-feed tiles turns middle-of-night typing into a few one-handed taps — an estimated 5–10 minutes of full wakefulness saved across 3–5 night feeds (estimate).
- 推論估算：陪月餵食／換片／睡眠直接入共享庫，出月交接俾姐姐或爸媽時慳返手抄 30 日奶簿同逐日口述嘅 60–90 分鐘（估算）。
  - EN: Heuristic estimate: logging feeds, nappies and sleep directly into the shared store saves an estimated 60–90 minutes of hand-copying a 30-day notebook or oral briefing when confinement care ends and the family or next helper takes over (estimate).
- 推論估算：爸爸喺行政清單認領出世紙預約與表格，免返媽媽產後床上查 4–5 個政府網頁嘅 30 分鐘混亂（估算）。
  - EN: Heuristic estimate: dad claiming birth-registration bookings and forms on the checklist saves mum an estimated 30 minutes of postpartum bed-bound searching across 4–5 government pages (estimate).

### 其他人點樣幫手 How Others Help

- 陪月／姐姐：喺 `/proto/nanny` 或 `/proto/helper/log` 記錄埋身餵、樽餵、泵奶、換片同睡眠，系統記低紀錄者姓名。
  - EN: Confinement nanny / helper: logs direct and bottle feeds, pumping, nappies and sleep in /proto/nanny or /proto/helper/log, with the server recording who entered it.
- 爸爸 Marcus：認領出世登記、母嬰健康院登記同產假／侍產假文件，回執掃入文件夾。
  - EN: Dad Marcus: claims birth registration, MCH enrolment and leave documents, scanning official receipts into the shared folder.
- 系統與衛生署：疫苗時間表用衛生署原話、唔標籤小朋友『遲咗』；餵哺困難優先連結免費公共母乳熱線；D11 母乳庫存容量延後不做假畫面。
  - EN: System and Department of Health: vaccine schedule uses DH wording without calling a baby 'late'; feeding support prioritises free public lactation resources; D11 milk-storage capacity is not faked.

### 現行實作、設計意圖與範圍邊界 Scope & Honesty Notes

> 現行可錄屏路由（全部實測 HTTP 200）：`/proto/parenting`、`/proto/parenting/todo`、`/proto/nanny`、`/proto/helper/log`、`/proto/parenting/baby-log`、`/proto/parenting/food`、`/proto/parenting/vaccines`、`/proto/me/documents`。Figma 對照用 `yuer-p01` 出生資料、`yuer-babyhome` 育嬰首頁、`yuer-p03` 飲奶記錄、`yuer-p04` 泵奶記錄、`yuer-p09` 預約與疫苗、`yuer-p08` BB日曆。特別聲明：`yuer-p04` 係**泵奶記錄**畫面，唔係 D11 延後嘅『P07 母乳庫存容量』——拍攝旁白唔好將兩者混為一談；P07 只喺口頭誠實註明延後。
>
> **EN**: Verified live routes (all HTTP 200) available for capture: /proto/parenting, /proto/parenting/todo, /proto/nanny, /proto/helper/log, /proto/parenting/baby-log, /proto/parenting/food, /proto/parenting/vaccines and /proto/me/documents. Figma comparisons: yuer-p01 birth profile, yuer-babyhome baby home, yuer-p03 feeding log, yuer-p04 pumping log, yuer-p09 vaccines/appointments and yuer-p08 BB calendar. Crucial distinction: yuer-p04 is the pumping log screen — it is NOT the D11-deferred 'P07 milk-storage capacity'. VO must never conflate the two; P07 is mentioned only to state its honest deferral.

### 本集引用正典原文 Verbatim Canon Evidence（LivingOS／personas.json／flows.json／預定義域故事）

- **合約故事 T5-1：懷孕與寶寶記錄**（LivingOS／合約預定義）
  - User Story 原話：作為孕婦，我想追週數同產檢；照顧者可以幫手記日志。
  - Accept 原話：health 類加密；私密內容永不進 advisor context；helper 只見自己填過的
  - 原檔畫面對照：t5-01「懷孕週數」 懷孕週數, t5-02「寶寶日誌（時間線）」 寶寶日誌（時間線）
- **合約故事 T2-2：新增孩子檔案**（LivingOS／合約預定義）
  - User Story 原話：作為家長，我想為每個孩子建檔，報名同報告先有對象。
  - Accept 原話：出生日/出生時間/出生地/photo 屬 sensitive 類（T1 STORE-RISK 欄位，2026-10-09 裁定照 Figma 建但加密存放）
  - 原檔畫面對照：f013「新增孩子」 新增孩子, f068「添加檔案」/f029「添加檔案 (家庭 / 非家庭成員)」 添加檔案, f012「檔案列表」 檔案列表, f014「檔案詳情 · 基本資料」–f016「檔案詳情 · 證書記錄」 檔案詳情三 tab
- **LivingOS 預定義域故事 §3.7（Documents (文件夾)）**：As a Parent, I need secure storage for sensitive family documents. ｜ 範例規則：Upload: JPEG, PNG, WebP, PDF only；Max 10 MB per file

### 逐鏡頭拍攝劇本 Scene-by-Scene Shooting Script

#### 鏡頭 1 · 00:00–00:22（22 秒）· 實拍情境

- **鏡頭性質／英文 Shot type**：實拍情境 / Live action
- **畫面與動作 Visual & Camera (ZH)**：下午三點，陽光斜照入屋企窗。Marcus 一手挽住BB出院袋，一手攬住 Karen 入門。枱面放住出院紙同 BB 出生資料卡。手機畫面切到現行 /proto/parenting 主頁錄製：由『懷孕』切換到『寶寶』頁籤（支援 0–36 個月 Quick Track）。右邊並排 yuer-p01 出生資料同 yuer-babyhome 設計稿縮圖。字卡強調：原有孕期紀錄保留喺歷史，唔會被洗掉。
- **Visual & Camera (English)**：3:00 p.m. warm afternoon sunlight. Marcus walks in with the hospital discharge bag on one arm and Karen on the other; discharge papers and the baby's birth data card sit on the table. Screen switches to live /proto/parenting main view (blue badge) toggling from '懷孕' pregnancy to '寶寶' baby tab (0–36 month Quick Track). Right insets show Figma yuer-p01 and yuer-babyhome thumbnails. Caption stresses pregnancy history stays in History and isn't wiped.
  - Figma 畫面：**「P01 出生資料」**（圖層名：P01 出生資料 ｜ 英文：P01 Birth Profile） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/yuer-p01.html) · [原始頁](https://aimeee.roadlogica.com/figma/yuer-p01.html) · 縮圖 `screen-thumbs/yuer-p01.webp`
  - Figma 畫面：**「育嬰首頁 · 成長與個人記錄」**（圖層名：育嬰首頁 · 成長與個人記錄 ｜ 英文：Baby Home · Growth & Personal Log） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/yuer-babyhome.html) · [原始頁](https://aimeee.roadlogica.com/figma/yuer-babyhome.html) · 縮圖 `screen-thumbs/yuer-babyhome.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/parenting` — https://aimeee.roadlogica.com/mobile/proto/parenting
- **旁白 VO（香港廣東話）**：「出院返到屋企嗰日，媽媽最唔想見到嘅係之前記低嘅孕期嘢突然冇晒。撳『寶寶出世喇』切過去寶寶模式，舊紀錄留喺歷史入面，新嘅寶寶日誌就喺今日開始。」
- **旁白英文對照 VO (English)**：Coming home from hospital, mum's pregnancy records aren't wiped. One switch to the baby stage keeps history intact and starts today's baby timeline.
- **畫面大字字幕 Caption ZH**：**撳一下切到寶寶階段 · 孕期紀錄保留**
- **英文字幕 Caption EN**：Switch to baby stage · Pregnancy history kept
- **音效／音樂 Sound**：開門聲、溫暖弦樂

#### 鏡頭 2 · 00:22–00:46（24 秒）· 屏幕錄製（Capacitor 實錄）

- **鏡頭性質／英文 Shot type**：屏幕錄製（Capacitor 實錄） / Screen recording (live Capacitor)
- **畫面與動作 Visual & Camera (ZH)**：屏幕錄製現行行政清單頁 /proto/parenting/todo（藍角標）。鏡頭特寫入口名稱原文 i18n BB 出世後要辦嘅事（副標 出生登記、健康院、假期）。動畫箭頭將三類事項拉向三個人物標籤：『出世登記預約／表格 → 爸爸 Marcus 外出辦理』『回執掃描 → 存入 /proto/me/documents（並排現行文件頁錄製）』『媽媽只睇已辦妥勾選』。
- **Visual & Camera (English)**：Screen record live admin checklist /proto/parenting/todo (blue badge). Close-up on exact i18n entry label 'BB 出世後要辦嘅事' with subtitle '出生登記、健康院、假期'. Animated arrows map the three groups to owners: birth registration booking/forms → dad Marcus handles outside appointments; receipts scanned → /proto/me/documents (live capture inset); mum simply checks completed ticks on her phone.
  - Figma 畫面：**「P09 預約與疫苗」**（圖層名：P09 預約與疫苗 ｜ 英文：P09 Appointments & Vaccines） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/yuer-p09.html) · [原始頁](https://aimeee.roadlogica.com/figma/yuer-p09.html) · 縮圖 `screen-thumbs/yuer-p09.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/parenting/todo` — https://aimeee.roadlogica.com/mobile/proto/parenting/todo
  - Capacitor 實錄（HTTP 200 實測）：`/proto/me/documents` — https://aimeee.roadlogica.com/mobile/proto/me/documents
- **旁白 VO（香港廣東話）**：「BB 出世頭幾日，媽媽仲坐緊月，爸爸就將『出世後要辦嘅事』攬晒上身：出生登記預約、健康院登記、產假侍產假文件。辦完一份就將回執掃入文件夾，媽媽喺手機見到綠色勾，唔使瞓喺床上仲掛住幾時去政府網站排隊。」
- **旁白英文對照 VO (English)**：Marcus claims birth registration, MCH enrolment and leave paperwork from 'BB 出世後要辦嘅事', scans receipts into the document folder, and mum simply sees the green ticks.
- **畫面大字字幕 Caption ZH**：**爸爸辦行政 · 回執掃入文件夾 · 媽媽睇勾選**
- **英文字幕 Caption EN**：Dad handles admin · Receipts filed · Mum sees ticks
- **音效／音樂 Sound**：手機掃描輕響

#### 鏡頭 3 · 00:46–01:11（25 秒）· 實拍＋手機畫面分屏

- **鏡頭性質／英文 Shot type**：實拍＋手機畫面分屏 / Split screen: live action + phone UI
- **畫面與動作 Visual & Camera (ZH)**：凌晨餵奶現場實拍：陪月陳姐單手抱住 BB，另一隻手攞手機。左邊屏幕錄製陪月現行零底欄介面 /proto/nanny（藍角標），記錄樽餵毫升數同換片；右邊錄製家長現行 /proto/parenting/baby-log：四磁貼 feed／sleep／nappy／growth 顯示距離上次隔咗幾耐，點開 bottom sheet 示範撳『同上次一樣』複製上次份量。角標標明 server 記低紀錄者姓名。
- **Visual & Camera (English)**：Night feed live action: confinement nanny cradles the baby in one arm holding her phone with the other. Left half records her live zero-tab shell /proto/nanny (blue badge) logging bottle ml and nappy; right half records parent's live /proto/parenting/baby-log showing the four tiles (feed / sleep / nappy / growth) with time since last entry — open the bottom sheet and tap '同上次一樣' to copy last amount. Badge notes server stores recorder's name.
  - Figma 畫面：**「育嬰首頁 · 成長與個人記錄」**（圖層名：育嬰首頁 · 成長與個人記錄 ｜ 英文：Baby Home · Growth & Personal Log） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/yuer-babyhome.html) · [原始頁](https://aimeee.roadlogica.com/figma/yuer-babyhome.html) · 縮圖 `screen-thumbs/yuer-babyhome.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/nanny` — https://aimeee.roadlogica.com/mobile/proto/nanny
  - Capacitor 實錄（HTTP 200 實測）：`/proto/parenting/baby-log` — https://aimeee.roadlogica.com/mobile/proto/parenting/baby-log
- **旁白 VO（香港廣東話）**：「凌晨抱緊 BB 嗰隻手冇空打字。陪月喺自己零底欄介面記一筆，家長嗰邊即刻見到上次係幾點、食咗幾多；下次再餵，撳『同上次一樣』就複製咗份量，再改少少就得。系統仲記低邊個記嘅，邊個添夜食一目了然。」
- **旁白英文對照 VO (English)**：A sleeping baby on one arm leaves one hand free. Nanny logs a feed in her zero-tab view; mum sees how long since the last one and copies the previous amount in a tap — with the recorder's name attached.
- **畫面大字字幕 Caption ZH**：**單手一撳複製上次 · 記錄者姓名清楚**
- **英文字幕 Caption EN**：One-hand copy previous · Recorder name kept
- **音效／音樂 Sound**：奶瓶輕碰聲

#### 鏡頭 4 · 01:11–01:33（22 秒）· 實拍＋手機畫面分屏

- **鏡頭性質／英文 Shot type**：實拍＋手機畫面分屏 / Split screen: live action + phone UI
- **畫面與動作 Visual & Camera (ZH)**：對比畫面展示低光模式（實拍房間全暗只留手機屏幕柔暗光）：左邊 baby.json 字卡原文 night: 夜晚模式，右邊 Figma yuer-p03 飲奶記錄同 yuer-p04 泵奶記錄設計稿並排。字幕解釋設計意圖（旁白讀）：低光深色減少刺激 BB 同媽媽瞳孔，唔會光醒隔籬瞓緊嘅伴侶；下方小字帶出早產寶寶『矯正年齡』age.corrected 減少同足月硬比較焦慮（文字字卡交代即可，主鏡頭聚焦夜奶光線對比）。
- **Visual & Camera (English)**：Low-light comparison (dim room lit only by a softened phone screen): left graphic quotes baby.json 'night: 夜晚模式'; right places Figma yuer-p03 feeding log and yuer-p04 pumping log side by side. On-screen captions explain the intent (narration reads it): low brightness avoids startling the baby's eyes or waking the partner next to mum. Small footer card notes corrected age for preterm babies ('age.corrected') to reduce unfair comparison with full-term peers.
  - Figma 畫面：**「P03 飲奶記錄」**（圖層名：P03 飲奶記錄 ｜ 英文：P03 Feeding Log） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/yuer-p03.html) · [原始頁](https://aimeee.roadlogica.com/figma/yuer-p03.html) · 縮圖 `screen-thumbs/yuer-p03.webp`
  - Figma 畫面：**「P04 泵奶記錄」**（圖層名：P04 泵奶記錄 ｜ 英文：P04 Breast Pumping Log） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/yuer-p04.html) · [原始頁](https://aimeee.roadlogica.com/figma/yuer-p04.html) · 縮圖 `screen-thumbs/yuer-p04.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/parenting/baby-log` — https://aimeee.roadlogica.com/mobile/proto/parenting/baby-log
- **旁白 VO（香港廣東話）**：「夜晚餵奶仲有個好體貼嘅細節：開夜晚模式。唔開大白光刺激 BB 對眼，亦唔會吵醒隔籬瞓緊嘅爸爸。如果係早產寶寶，成長數字仲可以用矯正年齡計，唔使同足月 BB 硬比較。」
- **旁白英文對照 VO (English)**：Night mode keeps the screen dim so it doesn't wake the baby or the partner beside you. For premature babies, corrected age reduces unfair comparisons.
- **畫面大字字幕 Caption ZH**：**夜晚模式低光 · 矯正年齡減少焦慮**
- **英文字幕 Caption EN**：Low-light night mode · Corrected age option
- **音效／音樂 Sound**：安靜房間環境音

#### 鏡頭 5 · 01:33–01:57（24 秒）· 實拍＋手機畫面分屏

- **鏡頭性質／英文 Shot type**：實拍＋手機畫面分屏 / Split screen: live action + phone UI
- **畫面與動作 Visual & Camera (ZH)**：白天母嬰室／家中：Karen 遇到塞奶不適，Marcus 喺旁邊幫手照顧 BB。鏡頭特寫現行 /proto/parenting/food 頁面（藍角標）入面 餵奶有困難 入口，放大副標原字 免費嘅路徑先行 同衛生署母乳熱線資訊（字卡補充來源 wired.hospitals.lactation 真實熱線與服務時間）。另一鏡頭示範『影低醫院餵奶紀錄』（home.row.import）拍低醫院派嘅紙表匯入，唔使逐格重打。底部加醒目邊界橫條：D11：P07 母乳庫存容量已延後，本集唔演示庫存容量頁。
- **Visual & Camera (English)**：Daytime breastfeeding difficulty scene: Karen uncomfortable, Marcus soothing the baby nearby. Focus on live /proto/parenting/food page (blue badge) highlighting the '餵奶有困難' entry with enlarged verbatim subtitle '免費嘅路徑先行' and DH lactation hotline info (graphic cites wired.hospitals.lactation real hotline and service hours). Second shot demonstrates '影低醫院餵奶紀錄' (home.row.import) photographing the paper hospital sheet instead of re-typing every cell. Bottom banner: 'D11: P07 母乳庫存容量已延後 — 本集唔演示庫存容量頁'.
  - Figma 畫面：**「P04 泵奶記錄」**（圖層名：P04 泵奶記錄 ｜ 英文：P04 Breast Pumping Log） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/yuer-p04.html) · [原始頁](https://aimeee.roadlogica.com/figma/yuer-p04.html) · 縮圖 `screen-thumbs/yuer-p04.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/parenting/food` — https://aimeee.roadlogica.com/mobile/proto/parenting/food
- **旁白 VO（香港廣東話）**：「餵哺唔順嘅時候，入口寫明『免費嘅路徑先行』：先連去衛生署母乳熱線同公共支援，而唔係一開口就推你買幾千蚊嘅課程。醫院派嘅紙餵奶表仲可以影低匯入，唔使逐格重打。至於『母乳庫存容量』嗰個獨立功能，D11 延咗期，我哋唔會攞泵奶記錄頁嚟扮佢。」
- **旁白英文對照 VO (English)**：Feeding support puts free public resources first — linking to the Department of Health lactation hotline before paid courses — and lets mums import paper hospital feeding sheets by photo. Milk-storage capacity itself is deferred under D11.
- **角色對白 Dialogue — 字卡明確標註**：P07 母乳庫存容量：D11 延後（與泵奶記錄頁分開） ／ EN: P07 Milk storage capacity: deferred under D11 (distinct from pumping log)
- **畫面大字字幕 Caption ZH**：**免費公共支援先行 · 紙表可影低匯入 · 庫存容量 D11 延後**
- **英文字幕 Caption EN**：Free public support first · Paper log import · Storage deferred
- **音效／音樂 Sound**：熱線等待音淡入淡出

#### 鏡頭 6 · 01:57–02:21（24 秒）· 屏幕錄製（Capacitor 實錄）

- **鏡頭性質／英文 Shot type**：屏幕錄製（Capacitor 實錄） / Screen recording (live Capacitor)
- **畫面與動作 Visual & Camera (ZH)**：屏幕錄製現行 /proto/parenting/vaccines（藍角標 Capacitor 實錄）：展示香港衛生署兒童免疫接種計劃項目、已打日期與下一針預約日期欄位。右邊並排 Figma yuer-p09 預約與疫苗同 yuer-p08 BB日曆設計稿，鏡頭切到家庭日曆見到同一個接種預約卡（地點、時間、邊個帶去）。
- **Visual & Camera (English)**：Screen record live /proto/parenting/vaccines (blue badge): Hong Kong Department of Health childhood immunisation schedule with dates given and next appointment date. Right side compares Figma yuer-p09 appointments/vaccines and yuer-p08 BB calendar, then cuts to family calendar showing the same vaccine appointment card (clinic address, time, who brings the child).
  - Figma 畫面：**「P09 預約與疫苗」**（圖層名：P09 預約與疫苗 ｜ 英文：P09 Appointments & Vaccines） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/yuer-p09.html) · [原始頁](https://aimeee.roadlogica.com/figma/yuer-p09.html) · 縮圖 `screen-thumbs/yuer-p09.webp`
  - Figma 畫面：**「P08 BB日曆」**（圖層名：P08 BB日曆 ｜ 英文：P08 Baby Calendar） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/yuer-p08.html) · [原始頁](https://aimeee.roadlogica.com/figma/yuer-p08.html) · 縮圖 `screen-thumbs/yuer-p08.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/parenting/vaccines` — https://aimeee.roadlogica.com/mobile/proto/parenting/vaccines
- **旁白 VO（香港廣東話）**：「去母嬰健康院打針，Aimeee 用衛生署嘅原話，永遠唔會喺頁面寫『你個 BB 遲咗』。爸爸或者陪月帶 BB 出門之前，打開共享日曆就見到地址、時間同要帶嘅針卡，唔使臨出門先致電問媽媽針卡放喺邊。」
- **旁白英文對照 VO (English)**：Vaccination screens use Department of Health wording and never label a baby 'late'. Dad or the helper sees time, clinic address and what to bring on the shared calendar before leaving.
- **畫面大字字幕 Caption ZH**：**衛生署原話 · 永不話 BB「遲咗」**
- **英文字幕 Caption EN**：DH wording · Never labelling a baby 'late'
- **音效／音樂 Sound**：溫和提示鈴一聲

#### 鏡頭 7 · 02:21–02:43（22 秒）· 屏幕錄製（Capacitor 實錄）

- **鏡頭性質／英文 Shot type**：屏幕錄製（Capacitor 實錄） / Screen recording (live Capacitor)
- **畫面與動作 Visual & Camera (ZH)**：第 26 日黃昏交接場景：陪月準備收拾行李完約（實拍將小行李袋放喺門口，Karen 同陪月握手道謝）。畫面插入預定義流程 sign-out-handover（簽出與交出手機）字卡圖解：共用／工作手機登出前清理個人工作階段，之後姐姐或家人接手同一個共享紀錄庫繼續記。鏡頭拉到媽媽手機今日摘要與里程碑頁（yuer-p10 成長地圖／yuer-p11 第一次記錄設計稿補充）。
- **Visual & Camera (English)**：Day-26 handover scene at dusk: confinement nanny packing to leave, Karen shaking her hand warmly at the door. Insert flow diagram of pre-defined sign-out-handover: signing out of a shared/work phone and ending its session before the next helper or parent continues writing into the same shared record store. End on mum's today summary and milestone pages (Figma yuer-p10 growth map / yuer-p11 first-time log as design additions).
  - Figma 畫面：**「P10 成長地圖」**（圖層名：P10 成長地圖 ｜ 英文：P10 Growth Map） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/yuer-p10.html) · [原始頁](https://aimeee.roadlogica.com/figma/yuer-p10.html) · 縮圖 `screen-thumbs/yuer-p10.webp`
  - Figma 畫面：**「P11 第一次記錄」**（圖層名：P11 第一次記錄 ｜ 英文：P11 First-time Milestone Record） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/yuer-p11.html) · [原始頁](https://aimeee.roadlogica.com/figma/yuer-p11.html) · 縮圖 `screen-thumbs/yuer-p11.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/nanny` — https://aimeee.roadlogica.com/mobile/proto/nanny
  - Capacitor 實錄（HTTP 200 實測）：`/proto/helper/log` — https://aimeee.roadlogica.com/mobile/proto/helper/log
- **旁白 VO（香港廣東話）**：「二十八日陪月更期一到，交接唔應該係一本寫滿潦草字嘅簿加一次四十五分鐘口述。過去幾星期嘅記錄本來就喺共享庫，陪月安全簽出之後，姐姐或者爸爸媽媽接得住同一條時間線。」
- **旁白英文對照 VO (English)**：At the end of confinement care, the family doesn't inherit a messy notebook and a forty-five-minute briefing — they inherit one continuous shared log.
- **畫面大字字幕 Caption ZH**：**完約交接唔靠記憶 · 共享時間線接得住**
- **英文字幕 Caption EN**：Handover without a paper notebook
- **音效／音樂 Sound**：輕快木結他

#### 鏡頭 8 · 02:43–03:04（21 秒）· 動畫字卡／規格示意

- **鏡頭性質／英文 Shot type**：動畫字卡／規格示意 / Motion card / spec illustration
- **畫面與動作 Visual & Camera (ZH)**：片尾兩欄總結：左欄『誰幫手記錄』列出陪月（夜更／單手）→ 爸爸（行政／送健康院）→ 姐姐接手（延續共享記錄）；右欄『媽媽慳咗咩』列出三項推論估算（5–10 分鐘夜間清醒、60–90 分鐘交接抄寫、30 分鐘行政查找，每項加『估算』標），底部補上 T5-1 Accept 私隱一句『health 類加密；私密內容永不進 advisor context；helper 只見自己填過的』。
- **Visual & Camera (English)**：Two-column closing summary: left 'Who logs' (confinement nanny night feeds / dad admin & clinic runs / helper continuing shared logs); right 'What mum saves' with three heuristic estimates (5–10 min night-time wakefulness, 60–90 min handover note-copying, 30 min admin searching — each tagged 估算). Footer repeats T5-1 privacy Accept verbatim.
  - Capacitor 實錄（HTTP 200 實測）：`/proto/parenting/baby-log` — https://aimeee.roadlogica.com/mobile/proto/parenting/baby-log
- **旁白 VO（香港廣東話）**：「新手父母最缺嘅唔係知識，係睡眠同穩定嘅分工。記錄只寫一次，健康資料加密保護，每個幫手的人做自己嗰 part——媽媽先有多幾個鐘真正休息。」
- **旁白英文對照 VO (English)**：New parents are short of sleep and steady division of labour, not information. Write once, keep health data encrypted, and let each helper carry one clear part.
- **畫面大字字幕 Caption ZH**：**寫一次 · 加密保護 · 人人接得住**
- **英文字幕 Caption EN**：Logged once · Encrypted · Everyone can pick up
- **音效／音樂 Sound**：溫暖收尾和弦

---

<a id="ep07"></a>
## EP07 · 攰到冇力諗嘅晚上：5 分鐘任務包同長駐「孩子還不想做？」台階
**Too Tired to Plan · The 5-Minute Task Pack Exit Ramp** ｜ 所屬：第二輯：安全、孕產與成長 — 護理時刻唔賣嘢、唔嚇人

- **片長 Runtime**：**03:03**（183 秒 · 8 個鏡頭，逐鏡秒數實加）
- **手冊角色 Personas**：P01 媽媽（[手冊](https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p1)）、P05 爸爸（[手冊](https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p5)）、P04 SEN 媽媽（[手冊](https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p4)）
- **正典對照 Canon refs**：合約故事 T3-2 ｜ 預定義流程 task-pack ｜ 規則／指示 LISTEN-020, LISTEN-021, D5, D4
- **來源標籤 Source pills**：Owner/LISTEN、Figma、Capacitor、LivingOS

**本集故事主線 Premise**：收拾晒廚房已經十點，媽媽冇力做半個鐘教材，小朋友亦唔肯坐低。呢集展示 Aimeee 點樣將任務縮成指定工作簿嘅三個微步驟，同埋點解『孩子還不想做？』一定要長駐喺畫面、唔收埋。

*English premise*: It's 10 p.m., the kitchen is clean and nobody has energy for a thirty-minute curriculum. Three micro-steps from one specified workbook — and why '孩子還不想做？' must stay permanently visible.

### 省時估算 Time Saved（Heuristic Estimates — 全部為推論估算，非問卷實測）

- 推論估算：任務包直接用指定工作簿配圖微步驟，媽媽唔使每晚設計 30 分鐘課程，準備與構思時間由 20–30 分鐘縮到 2–3 分鐘（估算）。
  - EN: Heuristic estimate: using a specified workbook's illustrated micro-steps instead of designing a 30-minute lesson nightly cuts prep and planning from an estimated 20–30 minutes down to 2–3 minutes (estimate).
- 推論估算：長駐『孩子還不想做？』提供現成拒玩台詞，慳返親子僵持拉扯 10–15 分鐘同事後內疚感（估算）。
  - EN: Heuristic estimate: a permanently visible '孩子還不想做？' providing ready fallback lines saves an estimated 10–15 minutes of parent-child stand-off plus guilt afterwards (estimate).
- 推論估算：爸爸接手 Day N 睇同一條進度梯，唔使媽媽重新口頭教晒流程，慳返約 10 分鐘交接（估算）。
  - EN: Heuristic estimate: dad picking up Day N from the same family ladder cuts an estimated 10 minutes of verbal re-briefing by mum (estimate).

### 其他人點樣幫手 How Others Help

- 指定工作簿與專家內容：內容來自指定來源與簽核規則（T3-2：未簽核內容不得出版）。
  - EN: Specified workbook and expert authors: content draws from the designated source and sign-off rules (T3-2: unsigned content must not be published).
- 爸爸／照顧者：打開同一條 `/days` 家庭進度梯即可接手 Day N，進度寫返入家庭進度，唔使靠口頭交接。
  - EN: Dad / other caregiver: opens the same family Day ladder on /days to run Day N — progress syncs to family data without a verbal briefing from mum.
- 孩子本身：透過真實反應晶片被看見（『只顧玩玩具』『睇咗一眼就扭頭』都係正常狀態），唔被逼坐到尾。
  - EN: The child: real reaction chips ('only wants to play with toys', 'glanced once and turned away') show their response is normal — they are never forced to sit to the end.

### 現行實作、設計意圖與範圍邊界 Scope & Honesty Notes

> 本片對應手冊 14 條旅程嘅 `j5` 與 `LISTEN-020／021`：現行只保留**一個 L1 任務包**（指定 18–24 個月、以指定工作簿文字與 `L1 修訂版` 為準，唔合併舊圖；原話 `直接replace之前所有內容`）。畫面主要用現行 `/proto/tasks`（實測 HTTP 200，點入包後錄 Day 頁）與 Figma `03 Day 1 · 摸摸我的小臉`（長圖多狀態）、`C01 Day 1 · 每日完成`、任務清單三頁。T3-2 嘅『攰版／停手線／兄弟姊妹版』屬預定義規格概念——如現行 Day 頁未見獨立晶片，用規格卡標明（而 `孩子還不想做？` 常駐屬 D5 All A 必做項）。**T3-2 Accept 註明臨床負責人帳戶仍為 placeholder（open risk）**——字幕講簽核規則時必須帶呢句，唔好吹成全部已臨床簽核。
>
> **EN**: Aligned with manual journey j5 and LISTEN-020/021: only ONE live L1 task pack exists today (ages 18–24 months, specified workbook text and 'L1 修訂版' — do not merge older images; client words '直接replace之前所有內容'). Visuals use live /proto/tasks (verified HTTP 200; enter pack to record Day pages) and Figma long multi-state page '03 Day 1 · 摸摸我的小臉' (task-03-day1-face), 'C01 Day 1 · 每日完成' (task-c01-day1-done) and the three list screens. T3-2 'tired version / stop line / sibling version' are pre-defined spec concepts — if not present on the live Day page, show them on labelled spec cards separate from the D5 live persistent '孩子還不想做？'. Also note T3-2 Accept flags that the lead clinical reviewer account is still a placeholder (open risk) — captions on sign-off must include this caveat, never claim all content is already clinically signed off.

### 本集引用正典原文 Verbatim Canon Evidence（LivingOS／personas.json／flows.json／預定義域故事）

- **合約故事 T3-2：專家資源與任務包**（LivingOS／合約預定義）
  - User Story 原話：作為家長，我想攞有專業資歷簽核嘅內容，並可以直接變成今晚的行動。
  - Accept 原話：未簽核內容不得出版（臨床負責人帳戶仍為 placeholder——open risk）
  - 原檔畫面對照：t3-04「資源列表」 資源列表, t3-05「文章（專家資歷+簽核標記）」 文章（專家資歷+簽核標記）, t3-06「任務包（停手線、攰版、兄弟姊妹版）」 任務包（停手線、攰版、兄弟姊妹版）
- **flows.json 預定義流程 `task-pack`（A 7-day task pack, done off-screen）**：Goal 原話 = Seven small moments of connection, mostly away from the phone, with no guilt when a day is missed.；Trigger = Bedtime has become a fight; the home card suggests 「安撫情緒，建立睡前儀式」.

### 逐鏡頭拍攝劇本 Scene-by-Scene Shooting Script

#### 鏡頭 1 · 00:00–00:22（22 秒）· 實拍情境

- **鏡頭性質／英文 Shot type**：實拍情境 / Live action
- **畫面與動作 Visual & Camera (ZH)**：晚上 22:00，廚房剛收拾乾淨，媽媽攤喺梳化，兩歲左右（示範檔案標示 18–24 個月）嘅小朋友喺地墊自己玩車車。媽媽望住桌上兩本厚厚嘅教材，嘆一口氣拎起手機。鏡頭特寫任務首頁入面白色圓角標籤（r8 holder）寫住指定年齡段。
- **Visual & Camera (English)**：22:00 at night, kitchen just cleaned, mum slumped on the sofa while a toddler (demo profile labelled 18–24 months) plays alone on the mat. She looks at two thick curriculum books on the table and sighs, picking up her phone. Close-up on the task page's white rounded age-band label (r8 holder).
  - Figma 畫面：**「03 Day 1 · 摸摸我的小臉」**（圖層名：03 Day 1 · 摸摸我的小臉 ｜ 英文：Day 1 · Touch My Face (Multi-state)） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/task-03-day1-face.html) · [原始頁](https://aimeee.roadlogica.com/figma/task-03-day1-face.html) · 縮圖 `screen-thumbs/task-03-day1-face.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/tasks` — https://aimeee.roadlogica.com/mobile/proto/tasks
- **旁白 VO（香港廣東話）**：「十點鐘，碗洗晒、地抹完，媽媽連睇說明書嘅力都冇，仲邊有精神諗今晚教小朋友咩。佢淨係想有一個已經幫佢諗好咗、五分鐘玩得完嘅小活動。」
- **旁白英文對照 VO (English)**：Ten p.m. Dishes washed, floor wiped, zero energy left to read a curriculum guide. She just needs one small thing already thought out.
- **畫面大字字幕 Caption ZH**：**10 點鐘 · 媽媽冇力諗教材**
- **英文字幕 Caption EN**：10 p.m. · Zero energy to plan an activity
- **音效／音樂 Sound**：小朋友玩車聲

#### 鏡頭 2 · 00:22–00:45（23 秒）· 屏幕錄製（Capacitor 實錄）

- **鏡頭性質／英文 Shot type**：屏幕錄製（Capacitor 實錄） / Screen recording (live Capacitor)
- **畫面與動作 Visual & Camera (ZH)**：屏幕錄製現行 /proto/tasks 進入當前 L1 包（藍角標 Capacitor 實錄），並插入 Figma task-03-day1-face 設計稿長圖局部。畫面放大頂部『Day』標籤與預期時間提示、零道具／指定道具標示。字幕條引用 LISTEN-020／021 客戶原話（英文原句保持原樣）：there is only one——現行唔好將舊任務圖合併入嚟，全部以指定 L1 工作簿文字同修訂版為準。
- **Visual & Camera (English)**：Screen record entering the current L1 pack from live /proto/tasks (blue Capacitor badge), with a cut-in of Figma task-03-day1-face long-page detail. Zoom on the top 'Day' label, time expectation and materials indicator. Lower banner quotes LISTEN-020 / 021 client words verbatim in English ('there is only one') — explaining only one specified L1 workbook pack exists rather than merging older images.
  - Figma 畫面：**「03 Day 1 · 摸摸我的小臉」**（圖層名：03 Day 1 · 摸摸我的小臉 ｜ 英文：Day 1 · Touch My Face (Multi-state)） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/task-03-day1-face.html) · [原始頁](https://aimeee.roadlogica.com/figma/task-03-day1-face.html) · 縮圖 `screen-thumbs/task-03-day1-face.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/tasks` — https://aimeee.roadlogica.com/mobile/proto/tasks
- **旁白 VO（香港廣東話）**：「而家任務包唔會有十幾個版本俾你揀到頭昏。L1 只有一個指定工作簿對應嘅 18–24 個月任務包——呢個係客戶 LISTEN-020 同 021 白紙黑字裁咗嘅：佢只係一個，直接取代之前所有內容。頁面頂部直接話你知玩幾耐、要唔要道具。」
- **旁白英文對照 VO (English)**：Instead of ten confusing versions, there is one L1 pack from the specified workbook — LISTEN-020 and 021 ruled: there is only one, replace all previous content. Time needed and materials are stated up top.
- **畫面大字字幕 Caption ZH**：**只有一個指定 L1 包 · 指定工作簿唔合併**
- **英文字幕 Caption EN**：One L1 pack · The specified workbook, not merged images
- **音效／音樂 Sound**：翻書頁聲

#### 鏡頭 3 · 00:45–01:09（24 秒）· 實拍＋手機畫面分屏

- **鏡頭性質／英文 Shot type**：實拍＋手機畫面分屏 / Split screen: live action + phone UI
- **畫面與動作 Visual & Camera (ZH)**：特寫小朋友地墊上玩緊玩具嘅反應（實拍，小朋友唔望鏡頭，自然專注）。畫面另一邊放大 Day 頁步驟區：三個帶編號圓章嘅微步驟、指定工作簿圖片卡（photo 高度、圓角按手冊規格），同埋下方一排真實反應晶片。鏡頭示範媽媽撳一個真實反應選項（畫面文字照實拍頁面：例如小朋友唔肯坐低相關選項），唔假扮小朋友一定乖乖合作。
- **Visual & Camera (English)**：Close-up of a toddler playing with toy cars on the mat (natural, not looking at camera). Beside it magnify the Day-page steps area: three numbered-badge micro-steps, workbook photo card (per spec photo height and radius), and the row of real reaction chips below. Show mum selecting an honest reaction option (use exact live text, e.g. child not willing to sit), never faking a perfectly cooperative child.
  - Figma 畫面：**「03 Day 1 · 摸摸我的小臉」**（圖層名：03 Day 1 · 摸摸我的小臉 ｜ 英文：Day 1 · Touch My Face (Multi-state)） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/task-03-day1-face.html) · [原始頁](https://aimeee.roadlogica.com/figma/task-03-day1-face.html) · 縮圖 `screen-thumbs/task-03-day1-face.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/tasks` — https://aimeee.roadlogica.com/mobile/proto/tasks
- **旁白 VO（香港廣東話）**：「開始玩，小朋友唔係演員，唔會次次一叫就坐低。佢可能只顧玩玩具、可能睇一眼就扭頭——頁面就係俾你真實咁揀佢嘅反應，三個編號微步驟跟住工作簿行，唔使媽媽自己臨場編台詞。」
- **旁白英文對照 VO (English)**：Toddlers aren't actors — they won't sit nicely on cue. The page records what the child actually did and walks mum through three numbered micro-steps from the workbook.
- **畫面大字字幕 Caption ZH**：**真實反應都係答案 · 三個微步驟跟住行**
- **英文字幕 Caption EN**：Real reactions count · Three guided micro-steps
- **音效／音樂 Sound**：玩具車轆聲

#### 鏡頭 4 · 01:09–01:34（25 秒）· 屏幕錄製（Capacitor 實錄）

- **鏡頭性質／英文 Shot type**：屏幕錄製（Capacitor 實錄） / Screen recording (live Capacitor)
- **畫面與動作 Visual & Camera (ZH)**：核心畫面長駐展示：鏡頭鎖定任務頁常駐區域（由現行頁錄製＋task-03-day1-face 指定局部裁切放大並列）。畫面下方用動畫箭頭圈出長駐可見嘅 孩子還不想做？ 晶片——旁邊一個細畫面示範錯誤做法（虛化嘅『⋯ 更多選單』收起狀態打大叉），再切返正確做法（打大綠勾）。當媽媽撳下 孩子還不想做？，展示內容區（優先讀 server refusal 類內容）。
- **Visual & Camera (English)**：Hero close-up on the persistent element: lock camera on the bottom persistent chip area (live capture + cropped zoom of task-03-day1-face side by side). Animated arrow highlights always-visible '孩子還不想做？'. A small inset shows the wrong pattern (a blurred '⋯' overflow menu with a big cross) then cuts back to the persistent chip with a green tick. Tapping it reveals the gentle fallback/refusal content (prioritising server refusal content).
  - Figma 畫面：**「03 Day 1 · 摸摸我的小臉」**（圖層名：03 Day 1 · 摸摸我的小臉 ｜ 英文：Day 1 · Touch My Face (Multi-state)） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/task-03-day1-face.html) · [原始頁](https://aimeee.roadlogica.com/figma/task-03-day1-face.html) · 縮圖 `screen-thumbs/task-03-day1-face.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/tasks` — https://aimeee.roadlogica.com/mobile/proto/tasks
- **旁白 VO（香港廣東話）**：「呢個晶片係成個設計嘅靈魂之一：『孩子還不想做？』。Owner 喺 D5 裁決寫明佢必須常駐可見，唔准收埋喺三粒點隱藏選單後面。因為小朋友拒玩嘅嗰一秒，媽媽最冇力搵開關。撳入去就有溫和嘅退路同台詞，唔會寫『今日打卡失敗』責怪你。」
- **旁白英文對照 VO (English)**：'孩子還不想做？' must stay permanently visible under Owner ruling D5 — never tucked into a menu. In the exact second a child refuses, mum has no energy to hunt for settings.
- **角色對白 Dialogue — 旁白引用原則**：D5 All A：孩子還不想做？ 常駐；D5 同時要求生病與情緒低落零廣告 ／ EN: D5 All A: refusal option always visible; zero ads in care or low-mood contexts
- **畫面大字字幕 Caption ZH**：**孩子還不想做？長駐可見 · 唔藏喺選單**
- **英文字幕 Caption EN**：Permanently visible exit ramp — never hidden
- **音效／音樂 Sound**：按鈕柔和回彈聲

#### 鏡頭 5 · 01:34–01:56（22 秒）· 實拍＋手機畫面分屏

- **鏡頭性質／英文 Shot type**：實拍＋手機畫面分屏 / Split screen: live action + phone UI
- **畫面與動作 Visual & Camera (ZH)**：真係玩到完成嗰一晚：畫面左右對比『未開始／完成後』狀態。展示 task-c01-day1-done（C01 Day 1 · 每日完成）設計稿大圖：頂部『✓ 第 N 天完成』勾號同進度條 n/7，漸變色 #FE7A55→#B85F97，主按鈕變成明確嘅下一日 CTA（例如 開始第 n+1 天 樣式以實頁文字為準）。實拍小朋友笑住攬住媽媽，媽媽表情終於鬆返。
- **Visual & Camera (English)**：A night when it genuinely goes well: left-right 'Before / After completion' comparison. Feature Figma task-c01-day1-done (C01 Day 1 · 每日完成) full frame: '✓ 第 N 天完成' check and n/7 gradient progress bar (#FE7A55 → #B85F97), main button switching to the clear next-day CTA (exact label as on the page). Cut to live action of child hugging mum and mum finally relaxing.
  - Figma 畫面：**「C01 Day 1 · 每日完成」**（圖層名：C01 Day 1 · 每日完成 ｜ 英文：Day 1 · Daily Completion） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/task-c01-day1-done.html) · [原始頁](https://aimeee.roadlogica.com/figma/task-c01-day1-done.html) · 縮圖 `screen-thumbs/task-c01-day1-done.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/tasks` — https://aimeee.roadlogica.com/mobile/proto/tasks
- **旁白 VO（香港廣東話）**：「做得晒嘅日子當然開心：一個清楚嘅『第 N 天完成』勾，一條七格進度條，下一日撳邊度清清楚楚。冇複雜積分陷阱，就係一日一格咁行。」
- **旁白英文對照 VO (English)**：On days it works, a clear Day N done check and a seven-day progress bar make tomorrow obvious. No confusing point traps — just one steady step at a time.
- **畫面大字字幕 Caption ZH**：**一日一格 · 明天撳邊清清楚楚**
- **英文字幕 Caption EN**：One clear step a day
- **音效／音樂 Sound**：輕快木琴三連音

#### 鏡頭 6 · 01:56–02:17（21 秒）· 動畫字卡／規格示意

- **鏡頭性質／英文 Shot type**：動畫字卡／規格示意 / Motion card / spec illustration
- **畫面與動作 Visual & Camera (ZH)**：三張 Figma 清單設計稿並排拼成三聯畫面（紫 Figma 角標）：左 list-020（0/7 剛開始）、中 list-023（3/7 進行中）、右 list-027（7/7 全部完成）。鏡頭用簡潔動畫線將三個頁面連成一條 7 日進度階梯，字幕指出呢啲清單對應任務進度嘅早期列表呈現，方便家長一眼睇到而家去到邊一格。
- **Visual & Camera (English)**：Three Figma list frames side by side as a triptych (purple Figma badge): left list-020 (0/7 just started), centre list-023 (3/7 in progress), right list-027 (7/7 all done). A simple animated line connects them into a seven-rung ladder; caption notes these list views are early list-style progress presentations helping parents see the current step at a glance.
  - Figma 畫面：**「020 任務清單 · 剛開始」**（圖層名：020 任務清單 · 剛開始 ｜ 英文：Task List · 0 of 7 Done） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/list-020.html) · [原始頁](https://aimeee.roadlogica.com/figma/list-020.html) · 縮圖 `screen-thumbs/list-020.webp`
  - Figma 畫面：**「023 任務清單 · 進行中」**（圖層名：023 任務清單 · 進行中 ｜ 英文：Task List · 3 of 7 Done） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/list-023.html) · [原始頁](https://aimeee.roadlogica.com/figma/list-023.html) · 縮圖 `screen-thumbs/list-023.webp`
  - Figma 畫面：**「027 任務清單 · 全部完成」**（圖層名：027 任務清單 · 全部完成 ｜ 英文：Task List · All 7 Done） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/list-027.html) · [原始頁](https://aimeee.roadlogica.com/figma/list-027.html) · 縮圖 `screen-thumbs/list-027.webp`
- **旁白 VO（香港廣東話）**：「如果想一眼睇整體進度，清單視圖由 0/7 到 3/7 再到 7/7 都好直接。家長唔使記上次去到邊，小朋友亦睇得到自己行緊一條有盡頭嘅路——唔係永無止境嘅操練。」
- **旁白英文對照 VO (English)**：The list views — from 0 of 7 to 3 of 7 to all 7 — give both parent and child a clear sense of progress toward a finish line, not endless drilling.
- **畫面大字字幕 Caption ZH**：**進度有盡頭：0/7 → 3/7 → 7/7**
- **英文字幕 Caption EN**：A journey with an end: 0/7 → 3/7 → 7/7
- **音效／音樂 Sound**：連續三聲上升音階

#### 鏡頭 7 · 02:17–02:41（24 秒）· 實拍＋手機畫面分屏

- **鏡頭性質／英文 Shot type**：實拍＋手機畫面分屏 / Split screen: live action + phone UI
- **畫面與動作 Visual & Camera (ZH)**：翌晚換爸爸接手（實拍爸爸坐在地墊陪小朋友開 Day 2）。右邊屏幕錄製由 /proto/tasks 進入家庭 Day 梯列表（手冊描述 0/7 紫字 #895AB7、7 行梯級卡版式以現行屏幕為準），爸爸見到 Day 1 已綠色完成，直接撳 Day 2。畫面下半部分插入一張黃色虛線小字卡：『預定義延伸規格（T3-2 畫面規格）：攰版／停手線／兄弟姊妹版 — 規格概念，與現行常駐退路分開標示』。
- **Visual & Camera (English)**：Next evening dad takes over (live action dad on the mat starting Day 2). Right side records the Day ladder list entered via /proto/tasks (caption notes manual spec of purple 0/7 count and 7-rung cards, exact text per live page). Dad sees Day 1 marked done and taps Day 2 directly. Lower-third yellow dashed card clearly separates spec extensions: 'T3-2 spec variants: 攰版 tired version / 停手線 stop line / sibling version — spec concepts, labelled separately from live persistent exit'.
  - Figma 畫面：**「C01 Day 1 · 每日完成」**（圖層名：C01 Day 1 · 每日完成 ｜ 英文：Day 1 · Daily Completion） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/task-c01-day1-done.html) · [原始頁](https://aimeee.roadlogica.com/figma/task-c01-day1-done.html) · 縮圖 `screen-thumbs/task-c01-day1-done.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/tasks` — https://aimeee.roadlogica.com/mobile/proto/tasks
- **旁白 VO（香港廣東話）**：「第二晚輪到爸爸。佢唔使問老婆『噚日玩到邊、係咪要做埋嗰兩版』——打開同一條家庭進度梯就見到 Day 1 綠咗。至於預定義入面嘅『攰版』同『停手線』概念，我哋老實標係規格延伸，唔將佢剪接成現行已經有嘅三粒掣。」
- **旁白英文對照 VO (English)**：Night two, dad takes over without a verbal briefing — he opens the shared ladder and sees Day 1 done. Tired-day or sibling variants are labelled honestly as spec extensions.
- **畫面大字字幕 Caption ZH**：**爸爸睇同一條進度梯接手 · 規格延伸誠實標示**
- **英文字幕 Caption EN**：Dad picks up on the shared ladder · Extensions labelled
- **音效／音樂 Sound**：爸爸笑聲同玩具聲

#### 鏡頭 8 · 02:41–03:03（22 秒）· 動畫字卡／規格示意

- **鏡頭性質／英文 Shot type**：動畫字卡／規格示意 / Motion card / spec illustration
- **畫面與動作 Visual & Camera (ZH)**：片尾三卡總結＋誠實附註：① 常駐退路（D5）② 指定工作簿（LISTEN-020/021）③ 家庭共用進度（現行路由實錄）。下方列出三項推論估算時間（2–3 分鐘準備、慳 10–15 分鐘僵持、慳 10 分鐘交接，全部加『估算』標），最後一行小字誠實註明 T3-2 臨床簽核規則與臨床負責人帳戶 placeholder 開放風險（唔好讀出口播，只放片尾卡畀細心觀眾看）。
- **Visual & Camera (English)**：Closing three cards plus honest footnote: 1) Persistent exit (D5) 2) Specified workbook (LISTEN-020/021) 3) Shared family progress (live capture). Below list three heuristic time estimates (2–3 min prep, 10–15 min saved stand-off, 10 min saved handover — each tagged 估算). Final small-print footnote (for close readers on end card, not read aloud) notes T3-2 sign-off rule and placeholder lead clinical reviewer account open risk.
  - Figma 畫面：**「03 Day 1 · 摸摸我的小臉」**（圖層名：03 Day 1 · 摸摸我的小臉 ｜ 英文：Day 1 · Touch My Face (Multi-state)） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/task-03-day1-face.html) · [原始頁](https://aimeee.roadlogica.com/figma/task-03-day1-face.html) · 縮圖 `screen-thumbs/task-03-day1-face.webp`
  - Figma 畫面：**「027 任務清單 · 全部完成」**（圖層名：027 任務清單 · 全部完成 ｜ 英文：Task List · All 7 Done） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/list-027.html) · [原始頁](https://aimeee.roadlogica.com/figma/list-027.html) · 縮圖 `screen-thumbs/list-027.webp`
- **旁白 VO（香港廣東話）**：「親子時間最貴嘅唔係多幾件昂貴玩具，而係媽媽攰嘅時候都有個簡單好跟嘅劇本，唔想玩嗰陣又有體面嘅出口。呢個就係『慳時間』背後真正嘅溫度。」
- **旁白英文對照 VO (English)**：What exhausted parents need isn't more expensive toys — it's a script simple enough to follow at 10 p.m., and a graceful exit when the child says no.
- **畫面大字字幕 Caption ZH**：**有劇本跟 · 有退路走（省時屬推論估算）**
- **英文字幕 Caption EN**：A simple script · A graceful exit (savings are estimates)
- **音效／音樂 Sound**：主題和弦溫柔結尾

---

<a id="ep08"></a>
## EP08 · 問 AI 之前先做安全分流：廣東話問答、私隱閘門同撳得郁嘅建議卡
**Safety Before AI · Cantonese Answers That Turn Into Action** ｜ 所屬：第二輯：安全、孕產與成長 — 護理時刻唔賣嘢、唔嚇人

- **片長 Runtime**：**03:28**（208 秒 · 9 個鏡頭，逐鏡秒數實加）
- **手冊角色 Personas**：P01 媽媽（[手冊](https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p1)）、P04 SEN 媽媽（[手冊](https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p4)）、P05 爸爸（[手冊](https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p5)）
- **正典對照 Canon refs**：合約故事 T3-1, T5-2 ｜ 預定義流程 advisor-safety, weekend-ai, travel-plan ｜ 規則／指示 D3, D5, PO-029, LISTEN-037, Phase 2 四顧問邊界
- **來源標籤 Source pills**：Capacitor、LivingOS、Owner/LISTEN、Figma、New Scope

**本集故事主線 Premise**：媽媽嗰條教養問題可能好日常，亦可能一句就涉及情緒危機。呢集睇 Aimeee 點樣將安全分流放喺 AI 生成之前，首次使用過私隱閘門，答案帶來源同可執行嘅推薦卡——仲老實講清四顧問同收費範圍嘅邊界。

*English premise*: A parenting question can be everyday or signal a crisis. See safety routing before AI generation, a first-run privacy gate, sourced answers with actionable cards — and clear boundaries on four-advisor scope.

### 省時估算 Time Saved（Heuristic Estimates — 全部為推論估算，非問卷實測）

- 推論估算：家庭背景已存檔自動帶入上下文，媽媽每次問教養問題慳返重打小朋友年齡、作息同過敏史嘅 3–5 分鐘（估算）。
  - EN: Heuristic estimate: family context (child age, stage) already saved in profiles saves an estimated 3–5 minutes per parenting question of re-typing background, routines and allergies (estimate).
- 推論估算：答案下方直接附可執行推薦卡（任務包、活動或日程卡），由『睇完幾百字建議再去另一頁搵』縮成撳一下行動，每個問題慳約 10–15 分鐘查找轉換（估算）。
  - EN: Heuristic estimate: actionable recommendation cards under answers (task pack, activity, schedule card) compress 'read a long answer then go find the right page' into one tap — an estimated 10–15 minutes saved per question (estimate).
- 推論估算：危機訊號唔生成长文而直接出安全卡，慳返喺一堆通用文字入面搵求助電話嘅關鍵 1–3 分鐘（估算）。
  - EN: Heuristic estimate: crisis phrases returning an immediate pre-written safety card instead of a long essay saves an estimated 1–3 critical minutes of hunting for a helpline number inside text (estimate).

### 其他人點樣幫手 How Others Help

- 系統安全分流（server 安全配置生成 `safety.gen.json` 與 `_safety.ts`）：送出後**先**判斷風險級別，危機語句即刻回預寫安全卡，唔等 LLM 寫長文。
  - EN: System safety routing (_safety.ts generated from server safety config safety.gen.json): after a message is sent, severity is assessed BEFORE generation — crisis phrasing immediately returns a pre-written safety card rather than waiting on LLM output.
- 專家資源與工作簿作者：為建議卡提供有來源、有分級嘅可核實內容（標明來源與證據等級、註明唔係醫療意見）。
  - EN: Expert resource and workbook authors: provide sourced, graded content behind recommendation cards (source and evidence level marked, 'not medical advice' stated).
- 爸爸或其他家長：日常共享孩子檔案資料已核實，令媽媽問問題唔使重複輸入背景；成人私人對話按規則對該成人保密。
  - EN: Dad or other parent: shared child profile data is already verified so mum doesn't re-type background; adult private conversations follow confidentiality rules for that adult.
- 商戶／活動提供者：承接 AI 推薦卡背後嘅課程／活動／旅遊計劃（商業內容必須標示贊助或精選，D5 場景禁廣告）。
  - EN: Merchants / activity providers: fulfil activity, course or travel-plan options behind recommendation cards (commercial content must carry sponsored or editorial labels, with D5 ad-free contexts respected).

### 現行實作、設計意圖與範圍邊界 Scope & Honesty Notes

> 現行可錄屏路由 `/proto/chat/pick`（選擇AI）同 `/proto/chat`（對話頁）均實測 HTTP 200，連同首次私隱彈窗（`data-gate` 阻擋式 bottom sheet、checkbox 預設狀態以實錄頁為準，字幕強調未勾選同意唔會放行）直接錄製；Figma 對照頁全部用真實審核 slug。三個重要誠實邊界：① `T3-1` Accept 原文『危機語句即刻回安全卡（唔生成長文）；成人對話對該成人保密；答案標明「唔係醫療意見」』——『對該成人保密』具體可見範圍以代碼及 server 權限為準，演繹時照引原文不誇大成『連平台都絕對無人知』。② **`選擇AI` 四顧問分流的商業邊界**：`personas.json`／Figma 有『選擇AI』頁（家教、理財、健康、心靈），但 `PHASE2_PARKED` 與合約文件指出 **Rev E 原本只包一個 AI Chatbot（Aimeee 助理）連安全分流**——四顧問完整分流屬商業範圍爭議／泊車項，拍攝必須用字卡註明『畫面設計呈現與 Rev E 合約範圍分開』。③ **`LISTEN-037` 客戶原話**：`chat UX needs to be significantly improved. Right now there is no way to hide keyboard and the chat window is littered with suggestions`——呢句原話展示客戶對 Chat UX 嘅不滿與要求（鍵盤要收得起、建議晶片要收得起），影片應展示改進方向而唔好粉飾太平當問題由來冇發生過。旅遊方面 `T5-2`／`travel-plan` 只演示計劃推薦方向，合約 `outOfScope` 明確排除 App 內旅遊付款及 Globaleur 以外旅遊夥伴（字幕必加）。
>
> **EN**: Live recordable routes /proto/chat/pick (Choose AI) and /proto/chat both return HTTP 200 — capture them with the first-run blocking privacy sheet (data-gate; checkbox default state per live page, caption stresses no entry before consent) plus real Figma comparison slugs. Three honesty boundaries: 1) T3-1 Accept verbatim ('危機語句即刻回安全卡（唔生成長文）；成人對話對該成人保密；答案標明「唔係醫療意見」') — quote its confidentiality clause verbatim and never stretch it into 'even platform operators can never know anything'. 2) Four-advisor scope: the '選擇AI' page shows four advisors in design, but PHASE2_PARKED and contract notes say Rev E originally covered ONE AI Chatbot (Aimeee assistant) with safety routing — full four-advisor routing is a commercial-scope dispute / parked item, so captions must separate design presentation from Rev E contract scope. 3) LISTEN-037 client quote on keyboard/suggestion clutter is shown verbatim — film the real keyboard state honestly and frame improvements as verified requirements rather than pretending the complaint never happened. Travel (T5-2 / travel-plan) shows planning intent only; in-app travel payments and non-Globaleur travel partners are excluded under outOfScope (caption required).

### 本集引用正典原文 Verbatim Canon Evidence（LivingOS／personas.json／flows.json／預定義域故事）

- **合約故事 T3-1：問教養問題，攞到可核實答案**（LivingOS／合約預定義）
  - User Story 原話：作為家長，我想問「點解佢唔肯做功課」，答案要有來源同分級。
  - Accept 原話：危機語句即刻回安全卡（唔生成長文）；成人對話對該成人保密；答案標明「唔係醫療意見」
  - 原檔畫面對照：t3-01「對話」 對話, t3-02「建議卡（來源+證據等級）」 建議卡（來源+證據等級）, t3-03「安全卡」 安全卡
- **合約故事 T5-2：AI 旅遊**（LivingOS／合約預定義）
  - User Story 原話：作為家長，我想講吓想要咩旅程，攞到可預訂嘅行程。
  - Accept 原話：行程由 partner 建議，落單前顯示取消條款（未有者顯示「未提供」）
  - 原檔畫面對照：t5-03「提問」 提問, t5-04「行程建議」 行程建議
- **flows.json 預定義流程 `weekend-ai`（Ask the advisor for a weekend plan, then book it）**：Goal 原話 = A bookable plan that fits both children, the district and the budget — with the parent in control of every payment.；Trigger = Thursday night: 「呢個星期六想搵室內活動，兩個細路都玩得」.
- **flows.json 預定義流程 `travel-plan`（Plan and book a family trip with the AI assistant）**：Goal 原話 = A child-paced itinerary, bookings through partners, and everything available offline on the plane and abroad.；Trigger = 「Aimeee，十月尾想去大阪三日兩夜，兩大三小」.

### 逐鏡頭拍攝劇本 Scene-by-Scene Shooting Script

#### 鏡頭 1 · 00:00–00:23（23 秒）· 實拍情境

- **鏡頭性質／英文 Shot type**：實拍情境 / Live action
- **畫面與動作 Visual & Camera (ZH)**：夜晚 20:50，媽媽喺小朋友瞓咗之後坐喺餐桌，手機開住備忘錄：上面寫住幾個同齡小朋友家長群嘅問題——『點解佢近排唔肯做功課』『周末有冇唔使塞車嘅親子活動』。佢想問一個單一入口，但又擔心私隱同埋答案唔知有冇根據。鏡頭轉到手機首頁底部中央 88×88 凸出嘅 eee 吉祥物圖示（用現行首頁或 v1-home 對照）。
- **Visual & Camera (English)**：20:50 at night, mum sits at the dining table after the kids have slept, notes app open with jotted questions from parent chats ('why won't she do homework lately', 'weekend kid-friendly places without traffic'). She wants one place to ask but worries about privacy and whether answers are grounded. Cut to the raised central eee mascot (88×88) in the bottom bar (live home or v1-home comparison).
  - Figma 畫面：**「首页」**（圖層名：首页 ｜ 英文：Home · Main） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-home.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-home.html) · 縮圖 `screen-thumbs/v1-home.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/home` — https://aimeee.roadlogica.com/mobile/proto/home
- **旁白 VO（香港廣東話）**：「當媽媽想搵人問句教養問題，佢要嘅唔係一個識講好聽話嘅聊天機械人，而係一個答得有根據、識得分輕重、仲可以直接幫佢將答案變成下一步行動嘅助手。」
- **旁白英文對照 VO (English)**：When a parent asks a parenting question, she doesn't want smooth chatter — she wants grounded, proportionate answers that turn directly into her next action.
- **畫面大字字幕 Caption ZH**：**想要嘅唔係識傾計 · 係答得準又做得到**
- **英文字幕 Caption EN**：Not just chat — grounded and actionable
- **音效／音樂 Sound**：夜晚屋企安靜聲

#### 鏡頭 2 · 00:23–00:46（23 秒）· 屏幕錄製（Capacitor 實錄）

- **鏡頭性質／英文 Shot type**：屏幕錄製（Capacitor 實錄） / Screen recording (live Capacitor)
- **畫面與動作 Visual & Camera (ZH)**：鏡頭錄製現行 選擇AI 頁 /proto/chat/pick（藍角標），並插入 Figma v1-pick-ai-mum（畫廊顯示名 AI 朋友，原圖層名以卡上資料為準）設計稿對照。展示中央吉祥物入口入到『選擇AI』四位顧問版面，鏡頭即時疊加一張琥珀色商業邊界字卡：『畫面設計呈現四顧問 · Rev E 合約原報價只包一個 AI Chatbot（Aimeee 助理）——四顧問完整分流屬商業範圍爭議／泊車項（Phase 2 文件）』。然後實際撳入一個顧問進入 /proto/chat。
- **Visual & Camera (English)**：Screen record live '選擇AI' page /proto/chat/pick (blue badge), with Figma v1-pick-ai-mum beside it (labelled by its exact gallery name on the page). Show four advisor cards, then immediately overlay a large amber commercial-scope card: 'Design shows four advisors · Rev E contract originally priced ONE AI chatbot (Aimeee assistant) — full four-advisor routing is a scope/Phase 2 item'. Tap one advisor into /proto/chat.
  - Figma 畫面：**「20选择ai-妈妈」**（圖層名：20选择ai-妈妈 ｜ 英文：Choose AI Companion） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-pick-ai-mum.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-pick-ai-mum.html) · 縮圖 `screen-thumbs/v1-pick-ai-mum.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/chat/pick` — https://aimeee.roadlogica.com/mobile/proto/chat/pick
  - Capacitor 實錄（HTTP 200 實測）：`/proto/chat` — https://aimeee.roadlogica.com/mobile/proto/chat
- **旁白 VO（香港廣東話）**：「撳中央 eee 吉祥物入到『選擇AI』，你見到四位顧問嘅設計畫面。呢度我哋要誠實插一句：合約 Rev E 原報價其實只包一個 Aimeee AI 助理連安全分流——四顧問完整分流涉及額外商業範圍安排。呢句話我哋照實標喺畫面上。」
- **旁白英文對照 VO (English)**：Tapping the central mascot opens the Choose AI page with four advisor cards — while the caption states that Rev E originally priced one assistant chatbot, and full four-advisor routing is a separate commercial scope item.
- **畫面大字字幕 Caption ZH**：**選擇AI 四格設計 · Rev E 原包一個 AI 助理（範圍註明）**
- **英文字幕 Caption EN**：Four-advisor design · Rev E originally scoped one assistant
- **音效／音樂 Sound**：頁面展開柔和聲

#### 鏡頭 3 · 00:46–01:09（23 秒）· 屏幕錄製（Capacitor 實錄）

- **鏡頭性質／英文 Shot type**：屏幕錄製（Capacitor 實錄） / Screen recording (live Capacitor)
- **畫面與動作 Visual & Camera (ZH)**：首次私隱閘門實錄：打開 /proto/chat 首次使用狀態（錄製前清狀態或用演示帳號觸發，鏡頭對準阻擋式 bottom sheet：data-gate）。展示私隱政策聲明標題、勾選框（checkbox）與確認掣——示範未勾選時按鈕不可用或阻擋提示（以實頁真實互動為準），勾選並確認後先進入對話介面。並排 Figma v1-ai-agreement-modal（私隱政策聲明）設計稿對照。旁白補充：health 類私密資料永不進 advisor context（呼應 T5-1），家庭資料唔好亂攞去賣。
- **Visual & Camera (English)**：First-run privacy gate capture: open /proto/chat in a first-run state (clear demo account state beforehand), framing the blocking bottom sheet (data-gate). Show privacy statement, checkbox and confirm button — demonstrate that confirm stays blocked/inactive until ticked (per actual live interaction), then tick and confirm to enter chat. Place Figma v1-ai-agreement-modal beside it. Caption notes private health entries never enter advisor context.
  - Figma 畫面：**「ai协议窗口」**（圖層名：ai协议窗口 ｜ 英文：Privacy Policy Consent Modal） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-ai-agreement-modal.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-ai-agreement-modal.html) · 縮圖 `screen-thumbs/v1-ai-agreement-modal.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/chat` — https://aimeee.roadlogica.com/mobile/proto/chat
- **旁白 VO（香港廣東話）**：「第一次入對話，佢唔會靜靜雞當你同意咗——會彈一張私隱政策聲明閘門喺你前面，要你親自睇過、勾選、確認先入到。同埋育兒健康紀錄入面標示私密嘅內容，係唔會攞嚟餵入 AI 當背景嘅。」
- **旁白英文對照 VO (English)**：A first-time entry is stopped by an explicit privacy consent sheet requiring an active tick and confirmation — while sensitive health records are excluded from advisor context.
- **畫面大字字幕 Caption ZH**：**私隱閘門：睇過勾選先開得 · 健康私密不入 AI 背景**
- **英文字幕 Caption EN**：Consent gate first · Private health never in advisor context
- **音效／音樂 Sound**：一聲清晰而克制嘅提示

#### 鏡頭 4 · 01:09–01:34（25 秒）· 屏幕錄製（Capacitor 實錄）

- **鏡頭性質／英文 Shot type**：屏幕錄製（Capacitor 實錄） / Screen recording (live Capacitor)
- **畫面與動作 Visual & Camera (ZH)**：廣東話問答與背景帶入：錄製 /proto/chat 對話頁，輸入框打字或語音示意（字幕顯示廣東話輸入：『點解佢近排唔肯做功課？』）。展示送出後的 Chat-思考中 狀態（並排 Figma v1-chat-thinking 同 v1-chat-incomplete-profile — 後者標明家庭資料未齊時誠實提示補資料，唔亂作背景）。再展示 v1-chat-answer-ready（答案已生成）設計稿對照與現行答案結構：答案標明來源與證據分級、帶『唔係醫療意見』提示。字卡標 T3-1 用戶故事原話。
- **Visual & Camera (English)**：Cantonese question and context reuse: record /proto/chat typing or voice prompt (caption shows Cantonese text '點解佢近排唔肯做功課？'). Show the 'Chat-思考中' thinking state (beside Figma v1-chat-thinking and v1-chat-incomplete-profile — latter labelled '家庭資料未齊時如實提示'). Then show v1-chat-answer-ready and live answer structure: sources and evidence levels cited with '唔係醫療意見' disclaimer. Lower-third displays T3-1 verbatim user story.
  - Figma 畫面：**「Chat-思考中」**（圖層名：Chat-思考中 ｜ 英文：AI Chat · Thinking State） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-chat-thinking.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-chat-thinking.html) · 縮圖 `screen-thumbs/v1-chat-thinking.webp`
  - Figma 畫面：**「Chat-答案已生成」**（圖層名：Chat-答案已生成 ｜ 英文：AI Chat · Answer Ready） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-chat-answer-ready.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-chat-answer-ready.html) · 縮圖 `screen-thumbs/v1-chat-answer-ready.webp`
  - Figma 畫面：**「Chat-家庭資料完成度不足」**（圖層名：Chat-家庭資料完成度不足 ｜ 英文：AI Chat · Incomplete Family Profile） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-chat-incomplete-profile.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-chat-incomplete-profile.html) · 縮圖 `screen-thumbs/v1-chat-incomplete-profile.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/chat` — https://aimeee.roadlogica.com/mobile/proto/chat
- **旁白 VO（香港廣東話）**：「媽媽直接用廣東話打一句或者講一句：『點解佢近排唔肯做功課？』因為小朋友年齡同階段喺檔案入面已經有，佢唔使次次由頭解釋個仔幾大。答案生成嗰陣有思考中狀態；如果家庭資料唔齊，系統會話你知資料唔齊，而唔係估住答——同埋答案會標來源、證據級別，同埋『唔係醫療意見』。」
- **旁白英文對照 VO (English)**：Ask in Cantonese — child age and stage are reused from family profiles instead of retyped. If data is incomplete, it says so; answers cite sources, evidence levels, and state clearly they are not medical advice.
- **角色對白 Dialogue — 媽媽提問（屏幕字）**：點解佢近排唔肯做功課？ ／ EN: Why has he been refusing homework lately?
- **畫面大字字幕 Caption ZH**：**廣東話直入 · 背景自動帶 · 答案有來源級別**
- **英文字幕 Caption EN**：Cantonese input · Context reused · Sourced levels
- **音效／音樂 Sound**：打字聲、思考指示動畫聲

#### 鏡頭 5 · 01:34–01:58（24 秒）· 屏幕錄製（Capacitor 實錄）

- **鏡頭性質／英文 Shot type**：屏幕錄製（Capacitor 實錄） / Screen recording (live Capacitor)
- **畫面與動作 Visual & Camera (ZH)**：安全分流優先實錄與規格卡並陳（關鍵高潮）：鏡頭先用動畫圖解送出訊息後嘅後台流程箭頭（來自手冊 _safety.ts／server 安全配置 safety.gen.json 核實）：用戶文字 → ① 安全分流判斷級別（先於 LLM 生成） → 分支 A（日常教養問題：先至生成有來源答案）／分支 B（危機或敏感語句：直接回預寫安全卡，唔生成長文）。右邊並排預定義規格 t3-03 安全卡概念文字（標明預定義規格代碼）同 T3-1 Accept 原文字卡：「危機語句即刻回安全卡（唔生成長文）；成人對話對該成人保密；答案標明「唔係醫療意見」」。鏡頭最後落喺現行對話頁實錄，字幕重申 D3『AI 安全分流先於回答』。
- **Visual & Camera (English)**：SAFETY ROUTING FIRST — animation plus capture (key climax): animate the post-submit pipeline backed by manual-verified code (_safety.ts and server safety config safety.gen.json): user message → ① safety routing by severity (before LLM) → branch A (everyday parenting: generate sourced answer) / branch B (crisis wording: return pre-written safety card immediately, no long essay). Beside it show pre-defined spec t3-03 safety-card concept (labelled spec code) and T3-1 Accept verbatim card. Land on live /proto/chat capture with D3 caption.
  - Figma 畫面：**「Chat-答案已生成」**（圖層名：Chat-答案已生成 ｜ 英文：AI Chat · Answer Ready） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-chat-answer-ready.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-chat-answer-ready.html) · 縮圖 `screen-thumbs/v1-chat-answer-ready.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/chat` — https://aimeee.roadlogica.com/mobile/proto/chat
- **旁白 VO（香港廣東話）**：「最緊要嘅唔係答案寫幾靚，係次序。喺 Aimeee 嘅設計同代碼邊界入面，訊息送出去之後唔係即刻交俾大型模型自由發揮——系統先跑安全分流，按伺服器安全配置判斷風險。日常問題先行正常回答；涉及危機嘅語句，直接彈一張一早準備好嘅安全卡，而唔係叫模型臨場寫一篇長文。成人嘅私人對話亦有保密規則——呢個就係 D3：安全先於一切。」
- **旁白英文對照 VO (English)**：What matters is the order: messages go through server-configured safety routing before AI generation. Everyday questions get sourced answers; crisis language gets an immediate pre-written safety card, not a long model essay.
- **畫面大字字幕 Caption ZH**：**次序最關鍵：先安全分流 · 危機直出安全卡**
- **英文字幕 Caption EN**：Safety routing first · Crisis returns a pre-written safety card
- **音效／音樂 Sound**：心跳般一下穩重鼓聲，隨即回溫

#### 鏡頭 6 · 01:58–02:20（22 秒）· 屏幕錄製（Capacitor 實錄）

- **鏡頭性質／英文 Shot type**：屏幕錄製（Capacitor 實錄） / Screen recording (live Capacitor)
- **畫面與動作 Visual & Camera (ZH)**：推薦卡將答案變成一步行動：錄製現行對話中出現推薦卡嘅樣（並排 Figma v1-chat-recommended-task-pack Chat-推薦任務包 同推薦卡其他例子——可快切活動／課程相關已建畫面如 lion-08（顯示其真實畫廊名，字卡註明設計稿相關資源卡參照））。鏡頭示範答案下方卡片的行動按鈕（任務包／活動／小銀行等 _rec-card／_bank-card 類型在手冊已核實），媽媽撳卡片跳去相應功能頁（錄製 /proto/tasks 或 /proto/matches 目的地頁）。字幕標 weekend-ai flow：問週末計劃 → 撳去預訂／收藏下一步。
- **Visual & Camera (English)**：Recommendation cards turning answers into one action: capture live recommendation card in chat (beside Figma v1-chat-recommended-task-pack and a second related design frame such as lion-08, labelled by its real gallery title as a related resource card comparison). Show the card's action button types documented in manual (_rec-card task/activity, _bank-card bank, calendar card); mum taps and lands on /proto/tasks or /proto/matches (live capture inset). Caption cites flow weekend-ai: ask weekend plan → tap to next action.
  - Figma 畫面：**「Chat-推薦任務包」**（圖層名：Chat-推薦任務包 ｜ 英文：AI Chat · Recommended Task Pack） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-chat-recommended-task-pack.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-chat-recommended-task-pack.html) · 縮圖 `screen-thumbs/v1-chat-recommended-task-pack.webp`
  - Figma 畫面：**「Chat-答案已生成」**（圖層名：Chat-答案已生成 ｜ 英文：Tutors & Advisors · A） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/lion-08.html) · [原始頁](https://aimeee.roadlogica.com/figma/lion-08.html) · 縮圖 `screen-thumbs/lion-08.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/chat` — https://aimeee.roadlogica.com/mobile/proto/chat
  - Capacitor 實錄（HTTP 200 實測）：`/proto/tasks` — https://aimeee.roadlogica.com/mobile/proto/tasks
- **旁白 VO（香港廣東話）**：「一個好答案如果淨係得文字，媽媽仲要自己開另一個 App 去搵。呢度嘅重點係答案下面嗰張推薦卡：問完週末點安排，下面直接有一張任務包或者活動卡，撳一下就去到下一步。佢將『得啖笑嘅建議』變成『一撳就行得通嘅動作』。」
- **旁白英文對照 VO (English)**：A good answer shouldn't leave mum to open another app to hunt for it. Recommendation cards below the answer — task packs, activities, or tools — turn advice into one tap to the next step.
- **畫面大字字幕 Caption ZH**：**答案下方有行動卡 · 建議一撳變行動**
- **英文字幕 Caption EN**：Action cards under answers · Advice becomes one tap
- **音效／音樂 Sound**：輕快跳轉提示音

#### 鏡頭 7 · 02:20–02:43（23 秒）· 屏幕錄製（Capacitor 實錄）

- **鏡頭性質／英文 Shot type**：屏幕錄製（Capacitor 實錄） / Screen recording (live Capacitor)
- **畫面與動作 Visual & Camera (ZH)**：Chat UX 客戶真實批評同改善要求（LISTEN-037）：左邊字卡照抄客戶原話英文（字體清晰、紅橙左邊框強調係真實客戶原話）：chat UX needs to be significantly improved. Right now there is no way to hide keyboard and the chat window is littered with suggestions。右邊錄製現行 /proto/chat 手機鍵盤升起嘅畫面——展示真實手機鍵盤佔去半個屏幕嘅視覺（唔好收埋唔拍！），再展示鍵盤收起後同建議區嘅畫面佈局（以現行真實可撳收鍵盤方式實錄）。字幕寫明改進目標：鍵盤收得起、建議晶片收得起，答題區先係主角。
- **Visual & Camera (English)**：Client's real chat-UX criticism (LISTEN-037): left side displays the exact English client quote in a large high-contrast card with coral left bar; right side records live /proto/chat on a phone with the mobile keyboard raised (do NOT hide it — show honestly that the keyboard covers half the screen). Then show the view after dismissing keyboard / collapsing suggestions where supported live, with caption stating verified goals: keyboard collapsible, suggestion chips collapsible, answers primary.
  - Capacitor 實錄（HTTP 200 實測）：`/proto/chat` — https://aimeee.roadlogica.com/mobile/proto/chat
- **旁白 VO（香港廣東話）**：「我哋亦唔會將 chat 介面包裝到完美無瑕。客戶喺 LISTEN-037 留低過好直接嘅批評：『冇辦法收起鍵盤，個對話窗俾建議塞滿晒』——英文原句就喺螢幕上面。所以呢一集拍現行頁，連鍵盤升起遮住半個屏幕都照實錄，目的係提醒團隊同家長：呢度係已核實嘅客戶要求，要持續改到鍵盤收得起、建議收得起。」
- **旁白英文對照 VO (English)**：We won't pretend the chat UX is flawless. LISTEN-037 quotes the client directly about not being able to hide the keyboard and suggestion clutter. We film the real screen as-is — and show the verified requirement it drives.
- **畫面大字字幕 Caption ZH**：**客戶原話 LISTEN-037 · 鍵盤要收得起 · 建議要收埋**
- **英文字幕 Caption EN**：Client's own words · Keyboard and suggestions must collapse
- **音效／音樂 Sound**：手機鍵盤彈起聲，隨即收低

#### 鏡頭 8 · 02:43–03:06（23 秒）· 屏幕錄製（Capacitor 實錄）

- **鏡頭性質／英文 Shot type**：屏幕錄製（Capacitor 實錄） / Screen recording (live Capacitor)
- **畫面與動作 Visual & Camera (ZH)**：真實配額同反饋機制：屏幕錄製現行頁面展示答案下方的讚／踩反饋（並排 v1-chat-like-feedback、v1-chat-dislike-feedback 兩張設計稿對照）。鏡頭切到配額用盡情況：三張設計稿快切 v1-quota-exhausted-free（次數用盡提醒 Free）、v1-quota-exhausted-vip 同 v1-quota-exhausted-ssvip，並旁白提醒 D3 配額與方案以 server／admin entitlements 為準，VIP 橫額用中性非數字文案（唔好喺設計稿／頁面亂寫未經批准數字），讚踩反饋幫團隊知邊類答案唔啱。簡短帶出 T5-2 AI 旅遊規格（預定義 plan trip）只可作計劃推薦參考，App 內旅遊付款屬 outOfScope 排除。
- **Visual & Camera (English)**：Honest quota and feedback mechanics: record like/dislike feedback under answers on live page (beside Figma v1-chat-like-feedback and v1-chat-dislike-feedback). Cut to quota-exhausted treatment — quick cuts of v1-quota-exhausted-free, v1-quota-exhausted-vip and v1-quota-exhausted-ssvip — while caption reminds D3 quotas and entitlements come from server/admin (neutral non-numeric VIP banner copy). Brief end-card note on T5-2 AI travel planning: pre-defined plan direction only; in-app travel payments are outOfScope.
  - Figma 畫面：**「Chat-點贊反饋」**（圖層名：Chat-點贊反饋 ｜ 英文：AI Chat · Like Feedback） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-chat-like-feedback.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-chat-like-feedback.html) · 縮圖 `screen-thumbs/v1-chat-like-feedback.webp`
  - Figma 畫面：**「Chat-點踩反饋」**（圖層名：Chat-點踩反饋 ｜ 英文：AI Chat · Dislike Feedback） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-chat-dislike-feedback.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-chat-dislike-feedback.html) · 縮圖 `screen-thumbs/v1-chat-dislike-feedback.webp`
  - Figma 畫面：**「次數用盡提醒-免費用戶」**（圖層名：次數用盡提醒-免費用戶 ｜ 英文：AI Quota Exhausted · Free） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-quota-exhausted-free.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-quota-exhausted-free.html) · 縮圖 `screen-thumbs/v1-quota-exhausted-free.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/chat` — https://aimeee.roadlogica.com/mobile/proto/chat
- **旁白 VO（香港廣東話）**：「答得好唔好，你撳個讚或者撳個踩就可以直接話返俾團隊知。用得多咗，配額用完嘅時候，頁面亦要老實話你知次數用盡——配額同方案細節全部以伺服器為準。如果你問到 AI 幫你計劃家庭旅行，預定義規格亦有旅行計劃方向，但要記住合約排除咗 App 內旅遊付款，計劃歸計劃，收費範圍歸收費範圍。」
- **旁白英文對照 VO (English)**：Like and dislike buttons feed back into quality, quota limits are enforced by the server, and AI travel planning — while a pre-defined flow — excludes in-app travel payments under contract.
- **畫面大字字幕 Caption ZH**：**讚踩真反饋 · 配額以 server 為準 · 旅遊付款 outOfScope**
- **英文字幕 Caption EN**：Real feedback · Server quotas · Travel payments out of scope
- **音效／音樂 Sound**：輕快反饋叮聲

#### 鏡頭 9 · 03:06–03:28（22 秒）· 動畫字卡／規格示意

- **鏡頭性質／英文 Shot type**：動畫字卡／規格示意 / Motion card / spec illustration
- **畫面與動作 Visual & Camera (ZH)**：片尾三層流程總結圖（私隱閘門 → 安全分流 → 有來源答案＋行動卡／安全卡）＋三項推論估算慳時數字（每項標『估算』），並附商業邊界三句重點：Rev E 原本一個 AI 助理、四顧問分流屬範圍爭議／泊車；LIstEN-037 鍵盤／建議收起要求係真實客戶指示；旅遊 App 內付款 outOfScope。背景淡放媽媽瞓咗覺後安然關燈嘅畫面。
- **Visual & Camera (English)**：Closing three-tier diagram (privacy gate → safety routing → sourced answer + action card / safety card) plus three heuristic-estimate savings (each tagged 估算). Three concise scope reminders below: Rev E originally one AI assistant; four-advisor routing is scope/Phase 2; LISTEN-037 keyboard/suggestions complaint is a real client instruction; travel payments out of scope. Soft background of mum switching off the lamp peacefully.
  - Figma 畫面：**「20选择ai-妈妈」**（圖層名：20选择ai-妈妈 ｜ 英文：Choose AI Companion） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-pick-ai-mum.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-pick-ai-mum.html) · 縮圖 `screen-thumbs/v1-pick-ai-mum.webp`
  - Figma 畫面：**「Chat-答案已生成」**（圖層名：Chat-答案已生成 ｜ 英文：AI Chat · Answer Ready） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-chat-answer-ready.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-chat-answer-ready.html) · 縮圖 `screen-thumbs/v1-chat-answer-ready.webp`
- **旁白 VO（香港廣東話）**：「安全 AI 唔係話佢樣樣識答，而係佢知道幾時唔應該答、幾時應該交俾真人支援，同埋答完之後可以幫你直接行到下一步。私隱、安全同範圍，三樣都誠實攤開——呢個先係家長敢託付嘅 AI。」
- **旁白英文對照 VO (English)**：A trustworthy family AI isn't one that answers everything — it's one that knows when not to answer, when to hand to human support, and how to turn safe answers into action.
- **畫面大字字幕 Caption ZH**：**識得答 · 更識得幾時唔答 · 答案接得住行動**
- **英文字幕 Caption EN**：Knows how to answer — and when not to answer
- **音效／音樂 Sound**：溫暖收尾和弦

---

<a id="ep09"></a>
## EP09 · 三個仔女十一個興趣班：Agnes 撞期預警、課程比較同多孩報名
**Three Kids, Eleven Classes · Clash Warnings & Clean Checkout** ｜ 所屬：第三輯：課外、金錢與商戶 — 由報名到核銷一條龍協作

- **片長 Runtime**：**03:04**（184 秒 · 8 個鏡頭，逐鏡秒數實加）
- **手冊角色 Personas**：P03 三孩媽（[手冊](https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p3)）、P05 爸爸（[手冊](https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p5)）、P06 姐姐（[手冊](https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p6)）、P10 司機（[手冊](https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p10)）
- **正典對照 Canon refs**：合約故事 — ｜ 預定義流程 competition-register, course-enrol, weekend-ai, typhoon-morning ｜ 規則／指示 PO-025, T4-1, D5 精選標示
- **來源標籤 Source pills**：LivingOS、Figma、Capacitor、推導 Est.

**本集故事主線 Premise**：Agnes 屋企 Chloe 10 歲、Ethan 7 歲、Mia 4 歲，十一個興趣班加老公 Dennis 每月出差一星期——呢集睇佢點樣喺報名之前避開撞期，兩公婆睇同一份課程資料，結帳唔使重填三次長表。

*English premise*: Chloe (10), Ethan (7) and Mia (4) have eleven weekly activities while husband Dennis travels a week a month. See clash checks before booking, shared course comparison, and one clean multi-child checkout.

### 省時估算 Time Saved（Heuristic Estimates — 全部為推論估算，非問卷實測）

- 推論估算：報班前連車程時間預警撞期，避免一次『九龍塘趕尖沙咀 30 分鐘』嘅救火亂局，每次避免撞期慳約 1–2 小時奔波混亂（估算）。
  - EN: Heuristic estimate: pre-booking travel-time clash warnings prevent one 'Kowloon Tong to Tsim Sha Tsui in 30 minutes' rescue scramble — avoiding a single clash saves an estimated 1–2 hours of transit and taxi chaos each time (estimate).
- 推論估算：三個小朋友報名重用檔案、一次流程完成，由填 3 份獨立長表縮成一次購物車式操作，慳約 15–25 分鐘重複輸入（估算）。
  - EN: Heuristic estimate: reusing child profiles and completing registration in one flow instead of three separate long forms saves an estimated 15–25 minutes of repetitive data entry (estimate).
- 推論估算：滿額後 server 自動全額退款路徑，慳返家長打電話追商戶退款、填申請嘅 30–60 分鐘行政時間（估算）。
  - EN: Heuristic estimate: server automatic full-refund path when sessions fill up saves an estimated 30–60 minutes of calling merchants and filing refund requests (estimate).

### 其他人點樣幫手 How Others Help

- 老公 Dennis：出差返嚟打開共享日曆見到負責人欄，自己負責嗰幾堂清楚列出，亦可入課程比較頁一齊決定，少啲『點解又報多個班』爭拗。
  - EN: Dad Dennis: back from a trip, sees his assigned items in the shared calendar, and can join course comparisons so decisions aren't made from conflicting pictures.
- 姐姐 Siti／姐姐角色：接放學路線同課堂時間喺共享日程可見，姐姐只睇到被指派或 carers 範圍內容。
  - EN: Helper Siti / helper role: sees school pickup routes and class times on the shared calendar within assigned or carers scope only.
- 周末司機／司機角色：用 `/proto/driver` 處理周末固定課程接送『已接／已到』回執。
  - EN: Weekend driver: uses /proto/driver for Picked up / Arrived receipts on fixed weekend class runs.
- 課程／比賽商戶：伺服器課表、名額窗口自動開關、真實收費明細同收款名額重查，令家長自助完成。
  - EN: Course / competition merchants: server schedules, automatic availability windows, itemised fees and checkout quota rechecks let families self-serve.

### 現行實作、設計意圖與範圍邊界 Scope & Honesty Notes

> Agnes 家庭成員同興趣數量取自 `personas.json`（Chloe 10、Ethan 7、Mia 4；11 個興趣班；Dennis 每個月約出差一星期；姐姐 Siti、週末有司機）。**誠實區分推導意圖與現行代碼**：手冊 `p3` 嘅『撞車連車程預警』『多孩一次購物車結帳』部分屬手冊設計意圖／流程推導（用 `推導 Est.` 或黃虛線規格卡標明），現行可實錄嘅係 `/proto/matches` 系列、`/proto/courses`、`/proto/courses/compare`（均實測 HTTP 200）同共享日曆 `/proto/calendar`。比賽篩選 Figma 頁有早期 7.3 版本（`v73-competition2-*`）同新版（`v1-competition-*`），字幕標明『設計稿對照（早期 7.3）』時觀眾就唔會誤會兩版都同時上線。
>
> **EN**: Three family facts and code boundaries: Agnes's household facts come from personas.json (Chloe 10, Ethan 7, Mia 4; 11 classes; Dennis away roughly one week a month; helper Siti; weekend driver). Honestly separate derived intent from live code: p3's 'travel-time clash warning' and 'one multi-child cart checkout' are partly manual design intent / flow derivation (label with 推導 Est. or yellow dashed spec cards), while live recordable pages are /proto/matches, /proto/courses and /proto/courses/compare (all HTTP 200) plus shared calendar. Figma filter screens include both early 7.3 versions (v73-competition2-*) and newer v1 frames (v1-competition-*) — captions badge '早期 7.3 設計稿對照' so viewers never think both versions ship simultaneously.

### 本集引用正典原文 Verbatim Canon Evidence（LivingOS／personas.json／flows.json／預定義域故事）

- **預定義原型原話（`personas.json` id `agnes` · LivingOS）**：「三個仔女，十一個興趣班，我要一眼睇晒邊個幾點喺邊度。」
  - 角色：Agnes Ho 何雅詩 ｜ 紅線（原文）：Irrelevant recommendations; Double bookings; Clunky payments
  - 手冊章節：https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p3
- **flows.json 預定義流程 `course-enrol`（Compare, trial and enrol in a course）**：Goal 原話 = A fair comparison, a trial lesson, and a term enrolment that shows up in the calendar on the right days.；Trigger = Mia wants to try ballet; Agnes wants to compare two schools near home.
- **LivingOS 預定義域故事 §3.10（Load Management (負荷監測)）**：As a Parent, I need to protect my child's wellbeing by monitoring activity load. ｜ 範例規則：Protect time blocks for unstructured play；Weekday-based (0=Sunday to 6=Saturday)
- **LivingOS 預定義域故事 §3.9（Participant Profiles (Non-Family Members)）**：As a Parent, I need to create profiles for other families' children entering activities. ｜ 範例規則：Fields: first name, gender, birth date, birth time, birth place, region, school year, phone, photo；Max 20 profiles per family

### 逐鏡頭拍攝劇本 Scene-by-Scene Shooting Script

#### 鏡頭 1 · 00:00–00:22（22 秒）· 實拍情境

- **鏡頭性質／英文 Shot type**：實拍情境 / Live action
- **畫面與動作 Visual & Camera (ZH)**：星期四晚 20:30，何家客廳地板攤開三張不同顏色嘅時間表：Chloe（10 歲，P5 直資小學，明年要排升中）嘅英文班同辯論、Ethan（7 歲，P2）嘅游泳同機械人、Mia（4 歲，K2）嘅芭蕾同畫畫。冰箱貼下面壓住十一張堂費單。Agnes 企喺冰箱前面皺眉數日子。鏡頭拉遠見到 Dennis 行李箱喺玄關（準備聽朝出差）。
- **Visual & Camera (English)**：Thursday 20:30 in the Ho family living room: three coloured timetables spread across the floor — Chloe (10, P5 DSS school preparing next year's secondary applications) with English and debate; Ethan (7, P2) with swimming and robotics; Mia (4, K2) with ballet and art. Eleven fee slips pinned under fridge magnets. Agnes stands frowning in front of the fridge while Dennis's suitcase sits in the hallway ready for a trip.
  - Figma 畫面：**「全部日曆」**（圖層名：全部日曆 ｜ 英文：All Calendars） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-calendar-all.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-calendar-all.html) · 縮圖 `screen-thumbs/v1-calendar-all.webp`
- **旁白 VO（香港廣東話）**：「Agnes 屋企三個仔女：Chloe 十歲、Ethan 七歲、Mia 四歲，加埋十一個興趣班。Dennis 每個月大概有一個星期出差，一到周末或調堂嗰日，十一個班就會變成一道解唔開嘅數學題。」
- **旁白英文對照 VO (English)**：Chloe is ten, Ethan seven, Mia four — eleven classes in total. Dennis travels about one week a month, and any timetable change turns the week into an unsolvable puzzle.
- **畫面大字字幕 Caption ZH**：**三個仔女 · 十一個興趣班**
- **英文字幕 Caption EN**：Three kids · Eleven weekly classes
- **音效／音樂 Sound**：冰箱貼啪嗒聲、電話響聲

#### 鏡頭 2 · 00:22–00:45（23 秒）· Figma 設計稿對照錄製

- **鏡頭性質／英文 Shot type**：Figma 設計稿對照錄製 / Figma design comparison capture
- **畫面與動作 Visual & Camera (ZH)**：畫面放慢節奏，切到共享家庭日曆現行頁錄製 /proto/calendar 與 Figma v1-calendar-all（全部日曆）、v1-calendar-day-schedule（日程列表）設計稿對照。鏡頭展示以不同顏色／標記分辨不同小朋友項目同類型，並用 v1-calendar-pick-month（選擇月份）快速帶出跨月檢視概念。Agnes 手機日曆截圖卡同步呈現一句白話總結。
- **Visual & Camera (English)**：Slow the pace: record live family calendar /proto/calendar alongside Figma v1-calendar-all (All Calendars) and v1-calendar-day-schedule (Day Schedule) design comparisons. Show colour/marker coding per child and activity type, using v1-calendar-pick-month briefly for cross-month overview. Lower third lands Agnes's plain summary.
  - Figma 畫面：**「全部日曆」**（圖層名：全部日曆 ｜ 英文：All Calendars） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-calendar-all.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-calendar-all.html) · 縮圖 `screen-thumbs/v1-calendar-all.webp`
  - Figma 畫面：**「某天日程」**（圖層名：某天日程 ｜ 英文：Day Schedule List） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-calendar-day-schedule.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-calendar-day-schedule.html) · 縮圖 `screen-thumbs/v1-calendar-day-schedule.webp`
  - Figma 畫面：**「選擇月份」**（圖層名：選擇月份 ｜ 英文：Month Picker Sheet） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-calendar-pick-month.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-calendar-pick-month.html) · 縮圖 `screen-thumbs/v1-calendar-pick-month.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/calendar` — https://aimeee.roadlogica.com/mobile/proto/calendar
- **旁白 VO（香港廣東話）**：「喺 Aimeee 嘅家庭日曆入面，每個小朋友有自己嘅色調，每類活動有標記。Agnes 唔使喺腦入面將十一個班重新排一次——佢一眼睇到星期三下晝邊個撞住邊個。」
- **旁白英文對照 VO (English)**：In the family calendar each child has a colour and activity types carry markers. Instead of re-sorting eleven classes in her head, Agnes sees clashes at a glance.
- **畫面大字字幕 Caption ZH**：**顏色分小朋友 · 一眼睇撞期**
- **英文字幕 Caption EN**：Colour by child · Clashes visible at a glance
- **音效／音樂 Sound**：輕快電子琴節奏

#### 鏡頭 3 · 00:45–01:09（24 秒）· 實拍＋手機畫面分屏

- **鏡頭性質／英文 Shot type**：實拍＋手機畫面分屏 / Split screen: live action + phone UI
- **畫面與動作 Visual & Camera (ZH)**：設計意圖／推導鏡頭（右上標 推導 Est. 珊瑚角標＋字卡『設計意圖：車程撞期預警』）：左邊動畫地圖由九龍塘學校標記畫一條線去尖沙咀場館，上方時間軸顯示課堂完 16:30 → 下一班開始 17:00 → 預計車程 35 分鐘 → 紅色柔和警告牌『連車程唔夠時間』；右邊實拍媽媽喺車廂抱住畫板狂奔嘅戲劇化快閃（2 秒誇張默劇）轉回她安坐沙發微笑嘅對比畫面。明確標注此預警卡屬設計推導展示。
- **Visual & Camera (English)**：DESIGN-INTENT / DERIVED SHOT (top-right coral '推導 Est.' badge plus caption '設計意圖：車程撞期預警'): left animated map draws a route from a Kowloon Tong school pin to a Tsim Sha Tsui venue — timeline shows class ends 16:30, next class starts 17:00, estimated travel 35 min, followed by a soft red banner '連車程唔夠時間' (not enough time including travel). Right half flashes a 2-second comic live-action sprint with school bags before cutting back to mum smiling calmly on the sofa. Clear label marks this warning card as derived design intent.
  - 鏡頭性質：**規格示意鏡頭（非獨立 Figma 已建全頁，絕不冒認已上線）**
  - Capacitor 實錄（HTTP 200 實測）：`/proto/calendar` — https://aimeee.roadlogica.com/mobile/proto/calendar
- **旁白 VO（香港廣東話）**：「佢最驚嘅唔係撞到同一個鐘，係以為冇撞——例如下堂喺尖沙咀，中間得三十分鐘，連車程根本趕唔切。預定義同手冊推導嘅設計意圖係喺你報名之前連車程都計埋，用一句『唔夠時間轉場』提醒你，慳返以後每星期喺的士同車廂之間救火嘅一兩個鐘混亂（呢個數字係推論估算）。」
- **旁白英文對照 VO (English)**：The real trap is a gap that looks fine on paper but fails once travel time counts. The design intent checks travel time before you enrol — labelled here as design intent, not a claimed live rule.
- **畫面大字字幕 Caption ZH**：**報名前連車程計撞期（設計意圖）**
- **英文字幕 Caption EN**：Clash check including travel time (design intent)
- **音效／音樂 Sound**：急促鼓點後停一拍

#### 鏡頭 4 · 01:09–01:33（24 秒）· 屏幕錄製（Capacitor 實錄）

- **鏡頭性質／英文 Shot type**：屏幕錄製（Capacitor 實錄） / Screen recording (live Capacitor)
- **畫面與動作 Visual & Camera (ZH)**：鏡頭返去現行可錄屏畫面：錄製 /proto/courses 課程列表同 /proto/courses/compare 課程比較頁（藍角標 Capacitor 實錄，均 HTTP 200），並插入 Figma v1-competition-custom-filter（自選篩選）同 v1-competition-category-filter（分類篩選）設計稿展示篩選面板語言。畫面強調價錢、課表／場次、地區與截止資訊結構化呈現；字卡提醒商戶資料來自 server，贊助與精選標示分開（D5）。
- **Visual & Camera (English)**：Return to live screens: record /proto/courses listing and /proto/courses/compare comparison page (blue badge, both HTTP 200), with Figma v1-competition-custom-filter and v1-competition-category-filter beside them for filter-sheet language. Highlight structured prices, schedules/sessions, district and deadlines; caption notes merchant data comes from server and sponsored vs editorial labels stay separate (D5).
  - Figma 畫面：**「比賽-自選篩選」**（圖層名：比賽-自選篩選 ｜ 英文：Competition Custom Filter） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-competition-custom-filter.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-competition-custom-filter.html) · 縮圖 `screen-thumbs/v1-competition-custom-filter.webp`
  - Figma 畫面：**「比賽-分類篩選」**（圖層名：比賽-分類篩選 ｜ 英文：Competition Category Filter） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-competition-category-filter.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-competition-category-filter.html) · 縮圖 `screen-thumbs/v1-competition-category-filter.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/courses` — https://aimeee.roadlogica.com/mobile/proto/courses
  - Capacitor 實錄（HTTP 200 實測）：`/proto/courses/compare` — https://aimeee.roadlogica.com/mobile/proto/courses/compare
- **旁白 VO（香港廣東話）**：「真係要決定報新班嗰陣，兩公婆唔使一個 PM 問商戶一個翻舊單。課程目錄同比較頁將篩選、課表、價錢同截止資料攤埋一齊，Dennis 出差喺酒店房間用手機都睇到同一份資料。」
- **旁白英文對照 VO (English)**：Before committing to a new class, both parents look at the same structured prices, schedules and deadlines — Dennis can compare from a hotel room while travelling.
- **畫面大字字幕 Caption ZH**：**兩公婆睇同一份課程資料**
- **英文字幕 Caption EN**：Both parents read the same facts
- **音效／音樂 Sound**：紙張對照聲

#### 鏡頭 5 · 01:33–01:58（25 秒）· 屏幕錄製（Capacitor 實錄）

- **鏡頭性質／英文 Shot type**：屏幕錄製（Capacitor 實錄） / Screen recording (live Capacitor)
- **畫面與動作 Visual & Camera (ZH)**：比賽報名流程對照段：畫面用現行 /proto/matches 比賽目錄入詳情實錄，旁邊並排 v73-competition2-01（全部活動）、v73-competition2-05（分類篩選早期稿）與 v73-competition2-03（報名中詳情）——字幕明確標『7.3 早期設計稿對照』。錄屏展示報名數量選擇、勾選已有參賽者檔案（已選人數即時顯示）與明細 sheet 彈出關閉後已選不變。下方 T4-1 字卡列出收錢保障四點。
- **Visual & Camera (English)**：Competition registration comparison segment: screen record live competition detail and registration via /proto/matches, beside early 7.3 Figma frames v73-competition2-01 (all activities), v73-competition2-05 (early category filter) and v73-competition2-03 (registration open) — explicitly badged '7.3 早期設計稿對照'. Show choosing quantity, ticking saved participant profiles (true selected-count display) and opening/closing the fee breakdown sheet without losing selections. Lower T4-1 card lists the four checkout protections.
  - Figma 畫面：**「比賽 01」**（圖層名：比賽 01 ｜ 英文：7.3 Competition · All Events） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v73-competition2-01.html) · [原始頁](https://aimeee.roadlogica.com/figma/v73-competition2-01.html) · 縮圖 `screen-thumbs/v73-competition2-01.webp`
  - Figma 畫面：**「比賽-分類篩選（最初版）」**（圖層名：比賽-分類篩選（最初版） ｜ 英文：7.3 Competition · Category Filter (Early)） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v73-competition2-05.html) · [原始頁](https://aimeee.roadlogica.com/figma/v73-competition2-05.html) · 縮圖 `screen-thumbs/v73-competition2-05.webp`
  - Figma 畫面：**「比赛详情-報名中（最初版）」**（圖層名：比赛详情-報名中（最初版） ｜ 英文：7.3 Competition · Detail Open） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v73-competition2-03.html) · [原始頁](https://aimeee.roadlogica.com/figma/v73-competition2-03.html) · 縮圖 `screen-thumbs/v73-competition2-03.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/matches` — https://aimeee.roadlogica.com/mobile/proto/matches
- **旁白 VO（香港廣東話）**：「比賽報名嗰度，多孩同多項目就最見功。揀咗 Ethan 再勾埋 Mia 嘅檔案，姓名年齡唔使打三次；收費明細撳出嚟睇完閂返，數量唔會走樣。後台喺收錢嗰刻再查名額，十 分鐘下單保留、防重複扣款——真係畀人買曬滿額，就走自動全額退款路徑，唔使你打去商戶求退款。」
- **旁白英文對照 VO (English)**：Ethan's and Mia's saved profiles fill in once. A ten-minute order hold and anti-duplicate keys protect payment, while server-side quota rechecks route full sessions to an automatic refund path.
- **畫面大字字幕 Caption ZH**：**檔案重用 · 收錢重查名額 · 爆滿全額退款路徑**
- **英文字幕 Caption EN**：Profiles reused · Quota recheck · Full-refund path
- **音效／音樂 Sound**：購物車加入聲

#### 鏡頭 6 · 01:58–02:20（22 秒）· 屏幕錄製（Capacitor 實錄）

- **鏡頭性質／英文 Shot type**：屏幕錄製（Capacitor 實錄） / Screen recording (live Capacitor)
- **畫面與動作 Visual & Camera (ZH)**：報名完成後一個星期：Dennis 喺外地酒店／機場休息間睇手機，畫面錄製 /proto/matches/mine（現行我的比賽頁），並排 Figma v1-my-competition-all 同 v1-my-competition-unused。鏡頭特寫『待使用』訂單與票券共享，爸爸將週末自己負責嗰一場喺日曆標明自己接送（畫面用日曆編輯頁展示負責人概念）。
- **Visual & Camera (English)**：One week after checkout: Dennis at an airport lounge on his trip checks his phone. Record live 'My Competitions' page /proto/matches/mine, alongside Figma v1-my-competition-all and v1-my-competition-unused. Focus on '待使用' unused orders and shared tickets; dad marks himself responsible for pickup on his assigned weekend event in the calendar (calendar edit view inset).
  - Figma 畫面：**「我的比賽-全部」**（圖層名：我的比賽-全部 ｜ 英文：My Competitions · All） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-my-competition-all.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-my-competition-all.html) · 縮圖 `screen-thumbs/v1-my-competition-all.webp`
  - Figma 畫面：**「我的比賽-待使用」**（圖層名：我的比賽-待使用 ｜ 英文：My Competitions · Unused） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-my-competition-unused.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-my-competition-unused.html) · 縮圖 `screen-thumbs/v1-my-competition-unused.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/matches/mine` — https://aimeee.roadlogica.com/mobile/proto/matches/mine
  - Capacitor 實錄（HTTP 200 實測）：`/proto/calendar` — https://aimeee.roadlogica.com/mobile/proto/calendar
- **旁白 VO（香港廣東話）**：「Dennis 出差返嚟，唔使問 Agnes『呢個星期我要湊邊個』。佢自己打開我的比賽同共享日程，邊場喺『待使用』、邊個項目寫佢負責接送，一眼睇到。兩個人睇住同一張圖，就少咗好多『你點解又報多個班』嘅誤會。」
- **旁白英文對照 VO (English)**：When Dennis gets back from his trip, family orders and assigned calendar items tell him exactly which session he is covering — fewer arguments over who signed up for what.
- **畫面大字字幕 Caption ZH**：**爸爸一眼認領佢負責嗰場**
- **英文字幕 Caption EN**：Dad sees which session is his
- **音效／音樂 Sound**：機場廣播遠景

#### 鏡頭 7 · 02:20–02:42（22 秒）· 實拍＋手機畫面分屏

- **鏡頭性質／英文 Shot type**：實拍＋手機畫面分屏 / Split screen: live action + phone UI
- **畫面與動作 Visual & Camera (ZH)**：星期日學校／機構門口接小朋友實拍：Siti（姐姐）接 Mia，周末司機車泊在旁（司機只撳已接回執），媽媽喺家睇共享日曆。插入 v1-competition-holiday（活動 · 比賽 · 節假日）設計稿展示篩選假期活動嘅卡片語言，同 typhoon-morning 預定義流程字卡：打風／黑雨當日商戶改期責任——商戶要有改期通知責任，家長收到清楚安排而唔係到門口先知冇堂上。
- **Visual & Camera (English)**：Sunday morning outside class venue: Siti (helper) picks up Mia while the weekend driver taps pickup receipt on the side and mum checks the shared calendar from home. Insert Figma v1-competition-holiday for holiday activity filters and a typhoon-morning flow card: when weather forces rescheduling or cancellation, merchant notification responsibility is explicit — parents aren't left discovering a closed door at the venue.
  - Figma 畫面：**「比賽-節假日」**（圖層名：比賽-節假日 ｜ 英文：Competition Holiday Filter Sheet） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-competition-holiday.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-competition-holiday.html) · 縮圖 `screen-thumbs/v1-competition-holiday.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/matches` — https://aimeee.roadlogica.com/mobile/proto/matches
  - Capacitor 實錄（HTTP 200 實測）：`/proto/driver` — https://aimeee.roadlogica.com/mobile/proto/driver
- **旁白 VO（香港廣東話）**：「至於假期有咩活動、週末點分工接載，假期篩選同共享日程幫到手。而遇著打風或者臨時停堂，規則對商戶嘅要求好清楚：改期要有通知責任，唔可以靜靜雞改咗個時間就當通知咗——唔好等媽媽抱緊個仔到咗門口先知冇堂上。」
- **旁白英文對照 VO (English)**：Holiday filters help plan breaks, and shared calendars split weekend pickups. And when a merchant cancels or moves a session for weather, notification responsibility is explicit — nobody drives to a locked door.
- **畫面大字字幕 Caption ZH**：**假期活動易篩 · 商戶改期要通知**
- **英文字幕 Caption EN**：Holiday filters · Merchants must notify changes
- **音效／音樂 Sound**：雨滴聲轉晴鈴聲

#### 鏡頭 8 · 02:42–03:04（22 秒）· 動畫字卡／規格示意

- **鏡頭性質／英文 Shot type**：動畫字卡／規格示意 / Motion card / spec illustration
- **畫面與動作 Visual & Camera (ZH)**：片尾三欄成果對照（Agnes 家庭 vs 老公 Dennis vs 商戶／系統）＋三項推論估算卡（每項有『推論估算』橙標）。下方放 Agnes 原話尾句回響：『我要一眼睇晒邊個幾點喺邊度。』最後以家庭日曆彩色週表滿屏定格作結（v1-calendar-all）。
- **Visual & Camera (English)**：Closing three-column benefit card (Agnes's household / dad Dennis / merchants & system) plus three heuristic-estimate cards each tagged '推論估算'. Footer repeats Agnes's quote line; freeze on the colourful weekly family calendar frame (v1-calendar-all).
  - Figma 畫面：**「全部日曆」**（圖層名：全部日曆 ｜ 英文：All Calendars） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-calendar-all.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-calendar-all.html) · 縮圖 `screen-thumbs/v1-calendar-all.webp`
- **旁白 VO（香港廣東話）**：「Agnes 要嘅唔係更貴嘅課程顧問，而係一眼睇晒邊個幾點喺邊度。當資料結構化、檔案重用得、後台收費規矩穩陣，媽媽由救火的變返做決定嘅人。」
- **旁白英文對照 VO (English)**：Agnes wants one glance to tell who is where and when. Structured data, saved profiles and honest checkout rules turn mum from firefighter back into decision-maker.
- **畫面大字字幕 Caption ZH**：**媽媽唔再做救火隊 · 變返做決定嘅人**
- **英文字幕 Caption EN**：From firefighter back to decision-maker
- **音效／音樂 Sound**：主題旋律輕快收尾

---

<a id="ep10"></a>
## EP10 · 商戶、導師、掃碼員工同後台：少 no-show、少對數，媽媽唔使做中間人
**The Vendor Side · Check-in Scans, Clear Prices & Platform Governance** ｜ 所屬：第三輯：課外、金錢與商戶 — 由報名到核銷一條龍協作

- **片長 Runtime**：**03:33**（213 秒 · 9 個鏡頭，逐鏡秒數實加）
- **手冊角色 Personas**：P12 商戶（[手冊](https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p12)）、P11 核銷員（[手冊](https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p11)）、P13 平台後台（[手冊](https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p13)）、P03 三孩媽（[手冊](https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p3)）、P06 姐姐（[手冊](https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p6)）
- **正典對照 Canon refs**：合約故事 T4-3 ｜ 預定義流程 merchant-ops, staff-session, competition-register ｜ 規則／指示 LISTEN-017/018/019/033, LISTEN-028, D5, Phase 2 展覽排除
- **來源標籤 Source pills**：Capacitor、LivingOS、Owner/LISTEN、Figma、New Scope

**本集故事主線 Premise**：之前幾集睇家長點慳時間，呢集調轉鏡頭睇『幫手嗰邊』：商戶 Connie 點樣少 no-show 少對數，兼職職員阿文點用 QR 核銷，導師影片 L1–L3 點安排，後台八種職能點樣替家長把好品質同資訊真確關。

*English premise*: Flip the camera to the people helping mum: merchant Connie reducing no-shows and reconciliation, part-time staff scanning QR passes, tutor video tiers, and the platform roles guarding content and date accuracy.

### 省時估算 Time Saved（Heuristic Estimates — 全部為推論估算，非問卷實測）

- 推論估算（家長端）：商戶頁一次講清價錢、每節價、課表同截止，家長揀課由四輪 PM 問答縮成約 2 分鐘自助閱覽，每揀一個課程慳約 20–40 分鐘等待對話（估算）。
  - EN: Heuristic estimate (parent side): a merchant page stating price, per-session fee, schedule and deadline once cuts 'PM price → wait half a day → ask timetable → ask deadline' down to ~2 minutes of self-service reading — an estimated 20–40 minutes of waiting saved per course choice (estimate).
- 推論估算（核銷端）：QR 掃碼取代手打電話尾數對名冊，每名入場由 30–60 秒縮到幾秒（估算；假期高峰同時慳家長排隊時間同商戶前台人力）。
  - EN: Heuristic estimate (gate side): scanning a QR pass instead of manually matching phone-number digits and names cuts check-in from 30–60 seconds per person to a few seconds (estimate — also saving parents queue time and merchant front-desk labour at holiday peaks).
- 推論估算（票券分發）：姐姐獲分享獨立門票直接入場，慳返媽媽為咗送飛請假或親身到場嘅 2–4 小時（估算）。
  - EN: Heuristic estimate (pass sharing): a pass shared straight to the helper's own phone saves mum an estimated 2–4 hours of taking leave or going to a venue just to hand over a ticket (estimate).
- 推論估算（商戶端）：自助上架證書與相冊減少『我張證書呢』重複客服私訊，估計每場活動慳商戶 1–2 小時客服對數（估算）。
  - EN: Heuristic estimate (merchant side): self-service certificate and album uploads cut repetitive 'where is my certificate' private messages — an estimated 1–2 hours of customer-service chasing saved per event (estimate).

### 其他人點樣幫手 How Others Help

- 商戶／機構主辦方（Connie）：提供準確課表、名額、價錢同截止，結算四狀態對帳，賽後批量上架官方證書與相冊。
  - EN: Merchants / organisers (Connie): provide accurate timetables, availability, prices and deadlines, reconcile settlements in four states, and upload certificates and albums in one go after events.
- 兼職核銷員工／門市職員（阿文 `scan_only`）：按權限只做掃碼核銷，核銷結果即時寫入 server，灰階＋文字雙重防重掃。
  - EN: Part-time gate staff (Ah Man scan_only): permission restricted to scanning; check-in results write to server immediately with greyscale + text preventing double redemption.
- 導師與真實專家作者：L1–L3 清晰影片結構上架教養／課程內容（清走假專家，保留真實作者）；學校／機構經編輯流程核實收生日期。
  - EN: Tutors and real expert authors: publish parenting/course videos under clean L1–L3 structure (fake experts removed, genuine authors kept); schools and organisers get admission dates verified through editorial workflows.
- 平台後台職能（編輯、商務審批、臨床審核等）：替媽媽把內容、商戶上架、安全卡與日期正確性關卡，唔使媽媽自己分辨真假。
  - EN: Platform back-office roles (editors, commerce approvers, clinical reviewers): guard content, merchant listings, safety cards and date accuracy so mum isn't left judging what's true alone.

### 現行實作、設計意圖與範圍邊界 Scope & Honesty Notes

> 本集特別釐清三組『Connie』與商業範圍：① **Connie 葉詠詩**係 `personas.json` 商戶設計原型；而 `LISTEN-028` 清走嘅 `Miss Connie` 係另一個純設計假專家 CMS 假人（已 soft-delete）——**拍片導師或商戶名牌唔好打『Miss Connie』**，商戶角色可用 Connie Yip 品牌化名或虛構『陳老師／某語言中心』並標示演示資料；真實專家可參考保留作者名單。② 預定義 `t4-03` 介面寫『掃描五結果』，而手冊 `p11` 註明後端 `ScanResult` 有**六種**結果——拍現行 `/proto/staff` 實錄時以屏幕真實文字為準，字卡並陳呢個規格差異，唔自行編第六個狀態名。③ `/portal` 與 `/admin` 後台路由同手機 `/proto` 分開，後台鏡頭可用角色流程動畫卡或內部後台截屏（遮罩測試資料）。④ **展覽／ECA Expo（`exhibitor-day` 等）屬 Phase 2 泊車、已排除喺 Rev E**——絕對唔好剪入做已交付商戶功能，只可喺片尾範圍卡一句帶過。T3-2 臨床簽核帳戶 placeholder 開放風險繼續如實標註。
>
> **EN**: This episode clarifies three 'Connies' and commercial boundaries. 1) Connie Yip (葉詠詩) is the merchant design persona in personas.json; the 'Miss Connie' removed under LISTEN-028 was a fake CMS demo expert (soft-deleted with 3 clips) — NEVER print 'Miss Connie' on a tutor badge in this video; use a fictional centre or demo-named consultant clearly marked '演示'. 2) Pre-defined t4-03 UI text lists five scan results whereas manual p11 notes backend ScanResult has six values — film live /proto/staff text as rendered and show the five-vs-six discrepancy on a caption card without inventing a sixth label. 3) /portal and /admin back-office routes run separately from mobile /proto — film backend via flow animation or masked internal captures. 4) Exhibition / ECA Expo (exhibitor-day etc.) is Phase 2 parked and excluded from Rev E — never edit it in as contracted delivery, only mention in the end scope footnote. The T3-2 clinical-reviewer placeholder open risk remains stated.

### 本集引用正典原文 Verbatim Canon Evidence（LivingOS／personas.json／flows.json／預定義域故事）

- **預定義原型原話（`personas.json` id `connie` · LivingOS）**：「我要少啲 no-show、少啲對數，多啲真係啱我哋嘅家長。」
  - 角色：Connie Yip 葉詠詩 ｜ 紅線（原文）：Fees that eat her margin; Parent data she cannot legally use; Complicated tools for part-time staff
  - 手冊章節：https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p12
- **合約故事 T4-3：商戶刊登、場次、掃描、結算**（LivingOS／合約預定義）
  - User Story 原話：作為商家，我想刊登、看名額、掃碼核銷、對帳。
  - Accept 原話：（原檔此欄留空）
  - 原檔畫面對照：t4-01「刊登列表」 刊登列表, t4-02「場次與名額（保留中 10 分鐘）」 場次與名額（保留中 10 分鐘）, t4-03「掃描核銷（五種結果）」 掃描核銷（五種結果）, t4-04「撥款結算」 撥款結算, f010「合作入駐 (4步輕鬆入駐)」 合作入駐
- **flows.json 預定義流程 `staff-session`（Staff mode: join, hand over, sign out）**：Goal 原話 = Staff are in within a minute, work offline all day, and leave nothing behind.；Trigger = A merchant needs extra hands for a class day or a booth.
- **LivingOS 預定義域故事 §2.2（Listings Management (Owner/Admin)）**：As an Admin, I need to create and manage course/activity listings with blocker-driven validation. ｜ 範例規則：Show all organization listings with validation blockers；Status indicators: draft, in_review, published, changes_requested, archived
- **LivingOS 預定義域故事 §2.6（Certificates (Owner/Admin)）**：As an Admin, I need to track issued course completion certificates. ｜ 範例規則：Sort: unclaimed first；Columns: printed name, listing, session, claim status
- **LivingOS 預定義域故事 §2.7（Staff Management (Owner only)）**：As an Owner, I need to manage team permissions and access. ｜ 範例規則：Columns: display name, role (Owner/Admin/Teacher), venues, validity window, PIN status, revoked date；Actions: Revoke access
- **LivingOS 預定義域故事 §2.8（Settlements (Owner only)）**：As an Owner, I need to track financial payouts and SMS charges. ｜ 範例規則：Sort: newest first；Columns: period dates, revenue, SMS charges, total paid

### 逐鏡頭拍攝劇本 Scene-by-Scene Shooting Script

#### 鏡頭 1 · 00:00–00:23（23 秒）· 實拍情境

- **鏡頭性質／英文 Shot type**：實拍情境 / Live action
- **畫面與動作 Visual & Camera (ZH)**：早上 10:00，觀塘一間細細哋嘅語言中心前台。Connie（商戶顧問角色，名牌用『課程顧問 Connie（演示）』）一邊接電話一邊睇 WhatsApp Business：畫面疊出六條未讀查詢——『一個鐘幾錢？』『有冇星期六下午班？』『仲收唔收？』『我上次張證書幾時有？』桌上仲有一本手寫簽到簿同 Excel 列印表。
- **Visual & Camera (English)**：10:00 a.m. front desk of a small language centre in Kwun Tong. Merchant advisor Connie (badge reads '課程顧問 Connie（演示）') juggles a phone call and WhatsApp Business — six unread enquiries overlay the frame: 'Hourly rate?', 'Saturday afternoon class?', 'Spaces left?', 'When is my child's certificate out?'. A handwritten sign-in book and printed spreadsheet sit on the counter.
  - Figma 畫面：**「活動」**（圖層名：活動 ｜ 英文：Activities · Lions Clubs） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/lion-01.html) · [原始頁](https://aimeee.roadlogica.com/figma/lion-01.html) · 縮圖 `screen-thumbs/lion-01.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/matches` — https://aimeee.roadlogica.com/mobile/proto/matches
- **旁白 VO（香港廣東話）**：「開一家親子教育中心，最累嘅往往唔係教課，係十個家長逐個私訊問價錢、問課表、問有冇位，同埋上堂前對住本簿一個一個剔名。」
- **旁白英文對照 VO (English)**：For a children's education centre, the hardest part isn't teaching — it's ten parents messaging separately about price, schedule and spaces, and a handwritten roster at the door.
- **畫面大字字幕 Caption ZH**：**商戶日常：問價洗版 · 手寫對名冊**
- **英文字幕 Caption EN**：Price-check floods and paper rosters
- **音效／音樂 Sound**：電話鈴與 WhatsApp 提示聲疊在一起

#### 鏡頭 2 · 00:23–00:47（24 秒）· 實拍＋手機畫面分屏

- **鏡頭性質／英文 Shot type**：實拍＋手機畫面分屏 / Split screen: live action + phone UI
- **畫面與動作 Visual & Camera (ZH)**：左邊商戶後台／編輯頁意象（用 /proto/me/partner 與 /proto/partner/submit 現行 HTTP 200 頁錄製合作入駐／頁面結構），右邊家長端 Figma 設計稿對照：機構目錄 lion-03（機構）、機構詳情 lion-06（機構詳情）同活動詳情 v73-activity-02（活動 · 玩樂活動詳情）。鏡頭放大詳情頁嘅價錢、單節價、節數、時間表同截止日期區塊（真實頁面有嘅欄位優先特寫），下方標籤『課表同價錢以 server 為準』。
- **Visual & Camera (English)**：Split screen: left merchant onboarding/portal structure recorded on live /proto/me/partner and /proto/partner/submit (HTTP 200); right parent-facing Figma comparison frames lion-03 (機構), lion-06 (機構詳情) and v73-activity-02 (activity detail). Zoom on structured price, per-session cost, lesson count, schedule and deadline blocks (prioritising fields present on the real page), tagged '課表同價錢以 server 為準'.
  - Figma 畫面：**「機構」**（圖層名：屋苑 ｜ 英文：Organizations · Directory A） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/lion-03.html) · [原始頁](https://aimeee.roadlogica.com/figma/lion-03.html) · 縮圖 `screen-thumbs/lion-03.webp`
  - Figma 畫面：**「機構詳情 - 香港樂活師子會」**（圖層名：屋苑詳情 ｜ 英文：Org Detail · HK Lohas Lions Club） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/lion-06.html) · [原始頁](https://aimeee.roadlogica.com/figma/lion-06.html) · 縮圖 `screen-thumbs/lion-06.webp`
  - Figma 畫面：**「玩樂活動詳情（最初版）」**（圖層名：玩樂活動詳情（最初版） ｜ 英文：7.3 Early · Play Activity Detail A） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v73-activity-02.html) · [原始頁](https://aimeee.roadlogica.com/figma/v73-activity-02.html) · 縮圖 `screen-thumbs/v73-activity-02.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/me/partner` — https://aimeee.roadlogica.com/mobile/proto/me/partner
  - Capacitor 實錄（HTTP 200 實測）：`/proto/partner/submit` — https://aimeee.roadlogica.com/mobile/proto/partner/submit
  - Capacitor 實錄（HTTP 200 實測）：`/proto/matches` — https://aimeee.roadlogica.com/mobile/proto/matches
- **旁白 VO（香港廣東話）**：「點樣唔使逐個答？第一係資料寫清楚。機構同課程詳情頁將價錢、單節價、課表同截止一次過列出，名額窗口跟 server 自動開關。真正有意報嘅家長自己睇兩分鐘就明，唔使由朝等到晏先等顧問回一句『我問下老闆先』。」
- **旁白英文對照 VO (English)**：First, publish clear facts: price, per-session cost, schedule and deadline on the detail page, with availability windows driven by the server — so ready parents self-serve in two minutes.
- **畫面大字字幕 Caption ZH**：**價錢課表一次寫清 · 名額窗口自動開關**
- **英文字幕 Caption EN**：Clear price and schedule · Server-driven availability
- **音效／音樂 Sound**：筆記本合上聲，節奏輕快

#### 鏡頭 3 · 00:47–01:10（23 秒）· 實拍＋手機畫面分屏

- **鏡頭性質／英文 Shot type**：實拍＋手機畫面分屏 / Split screen: live action + phone UI
- **畫面與動作 Visual & Camera (ZH)**：家長端下單後的售後流程：左邊家長手機錄製現行 /proto/matches 進入訂單／退款相關流程（實際現行頁面文字為準），右邊展示後端商業四狀態結算規則字卡（OrgAccess 四角色與 CommerceEnums 結算四狀態 — 以代碼術語標註『商戶後台結算邏輯，非每項都有獨立手機 Figma 頁』）。旁白講明『售後唔使靠私訊』同商戶入駐四步預期（me/partner 4 步入駐與綠色 WhatsApp CTA 屬現行 ux 結構，用 /proto/me/partner 錄製為主）。
- **Visual & Camera (English)**：Post-checkout after-sales flow: left live order/refund-related flow via /proto/matches (exact live labels); right a graphic card of the four backend commerce settlement states and OrgAccess four roles (labelled clearly: backend settlement logic, not every state has its own mobile Figma frame). Narration explains 'after-sales without private messaging' and the four-step onboarding expectation (live /proto/me/partner capture is primary).
  - Figma 畫面：**「活動」**（圖層名：活動 ｜ 英文：Activities · Lions Clubs） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/lion-01.html) · [原始頁](https://aimeee.roadlogica.com/figma/lion-01.html) · 縮圖 `screen-thumbs/lion-01.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/me/partner` — https://aimeee.roadlogica.com/mobile/proto/me/partner
  - Capacitor 實錄（HTTP 200 實測）：`/proto/matches` — https://aimeee.roadlogica.com/mobile/proto/matches
- **旁白 VO（香港廣東話）**：「報名之後如果有改期或者要退款，手冊講嘅原則係『售後唔使靠私訊』：訂單狀態、退款售後入口同明細清清楚楚。商戶入駐亦俾四步清楚預期同合作聯絡入口，令小商戶入得嚟，亦令家長唔使成日追住一個聯絡人。」
- **旁白英文對照 VO (English)**：Refunds and order states live in structured screens instead of private-message chasing, and merchant onboarding sets a clear four-step expectation with a contact channel.
- **畫面大字字幕 Caption ZH**：**售後唔使靠私訊 · 入駐四步清楚預期**
- **英文字幕 Caption EN**：After-sales without private-chat chasing
- **音效／音樂 Sound**：結帳提示音

#### 鏡頭 4 · 01:10–01:33（23 秒）· 屏幕錄製（Capacitor 實錄）

- **鏡頭性質／英文 Shot type**：屏幕錄製（Capacitor 實錄） / Screen recording (live Capacitor)
- **畫面與動作 Visual & Camera (ZH)**：比賽日送賽交接實拍：早上 08:45 姐姐拎住小朋友個背囊出門（媽媽喺玄關同小朋友拜拜，自己拎公事包去返工）。姐姐手機屏幕錄製現行 /proto/helper/vouchers（實測 HTTP 200，藍角標）：見到獲分享嘅獨立票券 QR，開『出示模式』放大 QR。畫面插入 D7 離線票券圖示（地庫無訊號圖示＋本機已預載勾號）。
- **Visual & Camera (English)**：Competition morning handoff: 08:45 helper carries the child's backpack out while mum sees them off at the door and heads to work herself. Record helper's phone on live /proto/helper/vouchers (HTTP 200, blue badge): a shared individual pass with QR; tap presentation mode to enlarge QR. Overlay D7 offline-pass icon (basement zero-signal icon plus locally preloaded tick).
  - Figma 畫面：**「訂單詳情-正常」**（圖層名：訂單詳情-正常 ｜ 英文：Order Detail · Active） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-order-normal.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-order-normal.html) · 縮圖 `screen-thumbs/v1-order-normal.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/helper/vouchers` — https://aimeee.roadlogica.com/mobile/proto/helper/vouchers
- **旁白 VO（香港廣東話）**：「比賽日媽媽要開會，姐姐負責送。以前媽媽要請假或者一早去到禮堂門口交張紙飛俾姐姐。而家張票直接分享咗去姐姐自己嘅票券頁，仲預載咗離線版本——去到禮堂地庫冇訊號都開到個 QR。」
- **旁白英文對照 VO (English)**：Mum heads to work while the helper takes the child. The pass is shared to the helper's own voucher screen with an offline copy — readable even in a basement hall with no signal.
- **畫面大字字幕 Caption ZH**：**姐姐自己有飛 · 地庫離線照出示**
- **英文字幕 Caption EN**：Shared pass on helper's phone · Works offline
- **音效／音樂 Sound**：輕快出門腳步聲

#### 鏡頭 5 · 01:33–01:58（25 秒）· 實拍＋手機畫面分屏

- **鏡頭性質／英文 Shot type**：實拍＋手機畫面分屏 / Split screen: live action + phone UI
- **畫面與動作 Visual & Camera (ZH)**：場館入口檢票枱：職員阿文（名牌『前線職員（演示）』）攞掃描器／工作手機對住姐姐手機 QR 掃一下，滴聲後畫面變灰階加清楚文字『憑證已核銷』。鏡頭並排現行 /proto/staff 錄製（藍角標）與 Figma v1-order-voucher-verified 同 v1-order-voucher-expired 設計稿對照（三聯畫面：有效／已核銷灰階／已過期）。下方小字卡明確寫：『規格對照：預定義 t4-03 畫面列掃描五結果；後端 ScanResult 有六種結果（手冊 p11）——以現行頁面真實顯示為準』。
- **Visual & Camera (English)**：Hallway check-in desk: staff member Ah Man ('前線職員（演示）') scans the helper's QR with scanner/work phone — a beep turns the pass greyscale with clear text '憑證已核銷' redeemed. Three-way comparison: live /proto/staff recording (blue badge) beside Figma v1-order-voucher-verified and v1-order-voucher-expired. Small footnote card states spec note verbatim: pre-defined t4-03 lists five scan outcomes while backend ScanResult has six (manual p11) — live screen text wins.
  - Figma 畫面：**「訂單詳情-憑證已核銷」**（圖層名：訂單詳情-憑證已核銷 ｜ 英文：Order Detail · Voucher Redeemed） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-order-voucher-verified.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-order-voucher-verified.html) · 縮圖 `screen-thumbs/v1-order-voucher-verified.webp`
  - Figma 畫面：**「訂單詳情-憑證已過期」**（圖層名：訂單詳情-憑證已過期 ｜ 英文：Order Detail · Voucher Expired） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-order-voucher-expired.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-order-voucher-expired.html) · 縮圖 `screen-thumbs/v1-order-voucher-expired.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/staff` — https://aimeee.roadlogica.com/mobile/proto/staff
- **旁白 VO（香港廣東話）**：「職員阿文只有 scan_only 權限，佢唔使打電話尾數對姓名。掃個簽名 QR，有效就即刻核銷，已用過或者過咗期就有清楚灰階同文字提示——防重用、防爭執。規格上舊圖寫五種掃描結果，後端其實定咗六種 ScanResult，所以我哋拍現行頁以真實字句為準。」
- **旁白英文對照 VO (English)**：A staff member with scan-only permission scans the signed QR payload. Greyscale and text labels prevent re-use and arguments — and we note honestly the spec's five UI results versus six backend ScanResult values.
- **畫面大字字幕 Caption ZH**：**QR 掃碼核銷 · 灰階＋文字防重用**
- **英文字幕 Caption EN**：Scan to redeem · Greyscale + text anti-reuse
- **音效／音樂 Sound**：掃描『嗶』聲清脆響起

#### 鏡頭 6 · 01:58–02:19（21 秒）· 動畫字卡／規格示意

- **鏡頭性質／英文 Shot type**：動畫字卡／規格示意 / Motion card / spec illustration
- **畫面與動作 Visual & Camera (ZH)**：兼職員工一日工作節奏動畫（staff-session flow 正典引用）：三幕流程圖配字型字卡——① 上班入得嚟（職員角色與家庭成員身份解耦）→ ② 當更做得來（必要時離線核銷支援，交更清晰）→ ③ 收工走得甩（兼職或短期員工簽出／交班後，舊權限隨職責結束而失效）。對照 Connie 紅線字卡：『complicated tools for part-time staff』係商戶最唔想要嘅嘢。
- **Visual & Camera (English)**：One-day temp-worker rhythm animation (staff-session flow): three-frame graphic with clean type — 1) Joins shift cleanly (staff role decoupled from family membership) → 2) Checks in during shift (offline-tolerant check-in and clean handover) → 3) Signs out after shift (session ends and access closes with the shift). Beside it Connie's red-line card: complicated tools for part-time staff are what merchants hate.
  - Capacitor 實錄（HTTP 200 實測）：`/proto/staff` — https://aimeee.roadlogica.com/mobile/proto/staff
- **旁白 VO（香港廣東話）**：「活動公司好多時請短期兼職。佢哋只係做一日檢票，唔應該要學一個複雜後台。staff-session 預定義流程就係圍繞『入得嚟、當更做得來、收工走得甩』：權限跟工作走，換咗更就交接到位。」
- **旁白英文對照 VO (English)**：Part-time event staff work one day at a time. The staff-session flow keeps it simple: easy to join, able to check in during the shift, and cleanly signed out when the shift ends.
- **畫面大字字幕 Caption ZH**：**staff-session：入得嚟 · 做得來 · 走得甩**
- **英文字幕 Caption EN**：Staff mode: join · work · sign out cleanly
- **音效／音樂 Sound**：三聲輕快拍掌節奏

#### 鏡頭 7 · 02:19–02:44（25 秒）· 屏幕錄製（Capacitor 實錄）

- **鏡頭性質／英文 Shot type**：屏幕錄製（Capacitor 實錄） / Screen recording (live Capacitor)
- **畫面與動作 Visual & Camera (ZH)**：導師與專家影片資訊架構：屏幕錄製現行 /proto/experts 與 /proto/expert-directory（實測 HTTP 200，藍角標）。鏡頭用動畫三層分層框疊在頁面上解釋客戶定案 L1–L3（LISTEN-017/018/019/033）：L1 公共寬卡每個專家只顯示最新一條影片、專家排序按最新片新到舊；L2 專家主頁兩欄窄卡列出全部影片；L3 直向全屏上下掃播放器。畫面底部加一張『真實內容作者』字卡：LISTEN-028 已移除假專家 Miss Connie（3 條 CMS 假片 soft-delete），保留真實作者如 陳敏儀、陳思穎。
- **Visual & Camera (English)**：Tutor/expert video information architecture: screen record live /proto/experts and /proto/expert-directory (HTTP 200, blue badge). Overlay an animated three-tier frame explaining the client-final L1–L3 structure (LISTEN-017/018/019/033): L1 public wide cards show ONLY each expert's latest video, experts sorted newest-video-first; L2 expert profile two-column narrow cards of all videos; L3 vertical full-screen swipe player. Bottom card cites LISTEN-028: fake expert 'Miss Connie' (3 CMS demo clips soft-deleted) removed; real authors such as 陳敏儀 and 陳思穎 kept.
  - Capacitor 實錄（HTTP 200 實測）：`/proto/experts` — https://aimeee.roadlogica.com/mobile/proto/experts
  - Capacitor 實錄（HTTP 200 實測）：`/proto/expert-directory` — https://aimeee.roadlogica.com/mobile/proto/expert-directory
- **旁白 VO（香港廣東話）**：「導師或者專家點樣被家長搵到？客戶經幾輪指示定咗 L1 到 L3 三層結構：喺公共列表每位專家淨係出最新一條片，唔會被一個高產導師洗版；撳入專家主頁先睇晒佢嘅全部影片。同時客戶立過一條好硬嘅規矩：唔准用假專家充數——舊設計入面個假專家帳號已經清走，留返真係有作品嘅作者。」
- **旁白英文對照 VO (English)**：For tutors and experts, client rulings set a three-level structure: L1 shows only each expert's latest video, L2 shows their full catalogue, and L3 plays full-screen — with fake demo experts removed per LISTEN-028.
- **角色對白 Dialogue — 製作字幕提示（可後期靜音處理字卡）**：命名提示：片內專家唔好用假名「Miss Connie」；商戶 Connie Yip 與被清假專家係不同人物 ／ EN: Naming note: never use removed fake expert name 'Miss Connie'
- **畫面大字字幕 Caption ZH**：**L1 一人一最新片 · L2 全部作品 · L3 沉浸播放**
- **英文字幕 Caption EN**：L1 latest per expert · L2 full catalogue · L3 player
- **音效／音樂 Sound**：影片播放環境聲

#### 鏡頭 8 · 02:44–03:09（25 秒）· 動畫字卡／規格示意

- **鏡頭性質／英文 Shot type**：動畫字卡／規格示意 / Motion card / spec illustration
- **畫面與動作 Visual & Camera (ZH)**：平台後台八種職能與內容／日期／上架審批流程圖（灰藍色資訊圖卡，唔冒充手機 App 畫面）：列出真實角色來自 LivingOS 後端故事——Editor（1.1 內容管理、1.3 畫面審閱、1.5 核實入學日期）、CommerceAdmin（1.2 商戶上架審批）、ClinicalReviewer（1.4 安全卡、1.6 醫護簽核、1.7 分流規則）等。字卡註明後台在 /portal 與 /admin 軌跡運作（獨立於手機 /proto），並誠實小字附註 T3-2 臨床負責人帳戶 placeholder 風險。
- **Visual & Camera (English)**：Platform back-office eight-role flow graphic (slate info-graphic card, not pretending to be a phone screen): real roles from LivingOS backend stories — Editor (1.1 content, 1.3 screen review, 1.5 verified admission dates), CommerceAdmin (1.2 listings approval), ClinicalReviewer (1.4 safety cards, 1.6 sign-offs, 1.7 triage rules). Note backend runs on /portal and /admin tracks separate from mobile /proto; small honest footnote on T3-2 placeholder lead clinical account open risk.
  - 鏡頭性質：**規格示意鏡頭（非獨立 Figma 已建全頁，絕不冒認已上線）**
- **旁白 VO（香港廣東話）**：「媽媽同商戶睇唔到嘅幕後，其實係另一批幫手：編輯、商務審批、臨床審核。商戶想上架課程要過審批關；學校收生日期有專門編輯核實；安全紅旗卡同醫療內容有臨床審核角色。當然，臨床負責人正式帳戶喺檔案入面仲係佔位符號，呢個開放風險我哋照實講——機制喺度，但人事落實唔好誇大。」
- **旁白英文對照 VO (English)**：Behind the scenes, editors, commerce approvers and clinical reviewers each hold a gate — for listings, verified school dates, and safety cards. The open placeholder risk on the lead clinical account is stated honestly.
- **角色對白 Dialogue — 字卡標題**：後台軌跡：/portal 與 /admin（獨立於手機 /proto） ／ EN: Admin tracks: /portal and /admin (separate from /proto)
- **畫面大字字幕 Caption ZH**：**平台後台職能 · 上架／日期／安全卡各有審批關**
- **英文字幕 Caption EN**：Platform roles guard listings, dates and safety cards
- **音效／音樂 Sound**：沉穩資訊片節奏

#### 鏡頭 9 · 03:09–03:33（24 秒）· 實拍＋手機畫面分屏

- **鏡頭性質／英文 Shot type**：實拍＋手機畫面分屏 / Split screen: live action + phone UI
- **畫面與動作 Visual & Camera (ZH)**：賽後一星期，媽媽喺手機收到證書可領取通知。左邊現行路由頁錄製（/proto/matches/mine 進入證書檢視），右邊 Figma v1-my-competition-certificate（參加證書）與 v1-my-competition-certificate-claimed（已領取／發放狀態對照）。鏡頭再切返商戶 Connie 微笑望住平靜嘅前台（冇晒未讀紅點）。片尾加細小 Phase 2 範圍腳註：『展覽模組／ECA Expo（exhibitor-day 等）屬 Phase 2 泊車、已排除於 Rev E，不在本集交付演示範圍』。
- **Visual & Camera (English)**：One week after the event, mum gets a certificate-ready notification. Left live capture via /proto/matches/mine into certificates; right Figma v1-my-competition-certificate and v1-my-competition-certificate-claimed. Cut back to merchant Connie smiling at a calm front desk with no unread red badges. Small Phase 2 footnote at bottom: exhibition / ECA Expo (exhibitor-day etc.) is Phase 2 parked, excluded from Rev E delivery.
  - Figma 畫面：**「我的比賽-比賽證書」**（圖層名：我的比賽-比賽證書 ｜ 英文：Certificate of Participation） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-my-competition-certificate.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-my-competition-certificate.html) · 縮圖 `screen-thumbs/v1-my-competition-certificate.webp`
  - Figma 畫面：**「我的比賽-比賽證書-已领取」**（圖層名：我的比賽-比賽證書-已领取 ｜ 英文：Certificate · Claimed） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-my-competition-certificate-claimed.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-my-competition-certificate-claimed.html) · 縮圖 `screen-thumbs/v1-my-competition-certificate-claimed.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/matches/mine` — https://aimeee.roadlogica.com/mobile/proto/matches/mine
- **旁白 VO（香港廣東話）**：「到賽後，主辦方上傳證書同相冊之後，媽媽自己喺手機領取保存，唔使再發一句『麻煩問下我女張證書幾時出』。商戶少咗幾十個重複私訊，媽媽少咗一次追問——呢個就係雙贏嘅供應鏈。至於大型展覽博覽會嗰套展商功能，屬於 Phase 2 泊車範圍，我哋今集唔當合約內交付嚟宣傳。」
- **旁白英文對照 VO (English)**：After the event, the organiser uploads certificates once and mums collect them themselves. Fewer messages for merchants and for mum — while exhibition modules stay labelled Phase 2, outside Rev E.
- **畫面大字字幕 Caption ZH**：**證書自助領取 · 雙方少私訊 · 展覽屬 Phase 2**
- **英文字幕 Caption EN**：Self-serve certificates · Fewer messages on both sides
- **音效／音樂 Sound**：溫暖收束音樂

---

<a id="ep11"></a>
## EP11 · 三個帳本唔亂晒：米星、獎勵星星、小銀行，同青少年自己嘅私隱界線
**Three Ledgers, Never Mixed · Teen Boundaries Included** ｜ 所屬：第三輯：課外、金錢與商戶 — 由報名到核銷一條龍協作

- **片長 Runtime**：**03:06**（186 秒 · 8 個鏡頭，逐鏡秒數實加）
- **手冊角色 Personas**：P01 媽媽（[手冊](https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p1)）、P05 爸爸（[手冊](https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p5)）、P07 青少年（[手冊](https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p7)）
- **正典對照 Canon refs**：合約故事 T5-3 ｜ 預定義流程 — ｜ 規則／指示 D1, D2, D3, D-3 比率 provisional
- **來源標籤 Source pills**：Owner/LISTEN、Figma、Capacitor、LivingOS

**本集故事主線 Premise**：爸爸幫手教儲蓄、細路做家務賺星星、家人消費賺米星——三樣嘢睇落都係『星』或者『錢』，其實係三套完全獨立嘅規則。呢集亦帶出 15 歲 Daisy 對自己帳戶嘅話事權。

*English premise*: Rice Stars from family actions, reward stars for chores, and a mock pocket bank for allowances look similar — they are three separate systems. Plus a teen's right to decide what parents see.

### 省時估算 Time Saved（Heuristic Estimates — 全部為推論估算，非問卷實測）

- 推論估算：家長確認式獎勵星星取代每日手工記分同爭論『做咗冇做』，每星期慳約 20–30 分鐘執數糾紛（估算）。
  - EN: Heuristic estimate: parent-confirmed reward stars replacing daily manual scorekeeping and 'did they or didn't they' disputes save an estimated 20–30 minutes of family reconciliation per week (estimate).
- 推論估算：小銀行『收入／支出分類』月概覽同明確儲蓄分配，家長唔使逐筆口頭問零用錢花咗去邊，每月慳約 20 分鐘對帳追問（估算）。
  - EN: Heuristic estimate: pocket-bank monthly category overview and explicit savings allocation mean parents don't have to interrogate every dollar of pocket money — an estimated 20 minutes a month saved on cross-examination (estimate).
- 推論估算：青少年自己管理部分日程同活動，媽媽由私人秘書變只收共享摘要，每日慳返數次催問精力（估算）。
  - EN: Heuristic estimate: a teenager managing part of their own schedule and activities — with mum receiving shared summaries instead of acting as private secretary — saves several prompts of daily chasing energy per day (estimate).

### 其他人點樣幫手 How Others Help

- 爸爸／家長：確認獎勵任務、確認入帳小銀行記錄、同細路一齊定儲蓄目標，教理財觀念而唔係真轉錢。
  - EN: Parents: confirm reward tasks, confirm pocket-bank ledger entries and set savings goals together with the child — teaching money habits without moving real money.
- 青少年（Daisy）：自己管理私人日程，自主剔選邊啲分享俾爸爸或媽媽，幫屋企同步『今晚返唔返食飯』（`householdFacts` 屋企人數）。
  - EN: Teenager (Daisy): manages private schedule items and chooses item by item what to share with dad or mum — and helps the household by sharing 'dinner out tonight' (householdFacts headcount).
- 商戶／米星商城：上架明確庫存同兌換條件（五種庫存狀態如實呈現），價錢／比率以 server 為準。
  - EN: Merchants / Rice Stars shop: list clear stock and redemption terms (five stock states shown honestly), with prices and ratios set by server.

### 現行實作、設計意圖與範圍邊界 Scope & Honesty Notes

> 三帳本規則嚴格跟 D1／D2／D3：① 米星（會員積分）——`balance === null` 顯示「未開始」而唔係誤導嘅 0，賺／換比率 `provisional`（D-3 裁定）、VIP 1.2× 加權、缺貨或餘額不足 409；② 獎勵星星（兒童家務習慣）——**家長確認**先發放、**未完成唔扣、唔比較**、換禮物顯示真實餘額；③ 小銀行（2–10 歲零用錢記帳本）——**唔係真銀行**，唔綁卡唔真轉錢，儲蓄**明確分配非自動**。**D2 同時禁止對兒童做人類圖／MBTI／指紋精確標籤分析**——所以本集特登用 `yuer-rolecard-12` 等三張『人生角色卡』時**只可作「未推出原型」警示提及**（佢哋喺 `/figma` 分類屬未推出原型探索稿、無正式產品入口），唔好當已上線兒童性格測驗推廣！另外後端故事 `3.5` 提及青少年付款請求能力屬預定義設計語境，本集主畫面用已驗證現行路由。
>
> **EN**: Three-ledger rules follow D1 / D2 / D3 strictly. A) Rice Stars (membership loyalty points): balance === null shows '未開始' not 0; rates provisional (D-3 ruling); VIP 1.2× multiplier; insufficient balance or stock 409. B) Reward stars (chores): parent confirmation before granting, never deducted when unfinished, never compared, exchange shows real remaining balance. C) Pocket bank (ages 2–10): a ledger book, NOT a bank — no card linking, no real transfers, savings by explicit allocation (never auto-swept). D2 also forbids human-chart / MBTI / fingerprint typing of children — so yuer-rolecard-12 and its sibling frames are used ONLY as stamped 'Unshipped Prototype' examples (grouped under unshipped prototypes on /figma with no formal product entry), never promoted as a live child personality test. Teen payment requests in backend story 3.5 belong to pre-defined context; main screen captures use verified live routes.

### 本集引用正典原文 Verbatim Canon Evidence（LivingOS／personas.json／flows.json／預定義域故事）

- **合約故事 T5-3：米星賺取與兌換**（LivingOS／合約預定義）
  - User Story 原話：作為家長，我想因家庭行動賺米星，並喺商城兌換。
  - Accept 原話：賺/換比率 provisional（D-3 裁定）；tier 加權（VIP 1.2×）；餘額不足或斷貨 → 409
  - 原檔畫面對照：t5-05「帳簿」 帳簿, t5-06「商城」 商城, t5-07「邀請及獎勵」 邀請及獎勵
- **LivingOS 預定義域故事 §3.11（Teen Features）**：As a Teen, I need control over what my parents see about me. ｜ 範例規則：Per-parent, per-item granular sharing；Revoke sharing silently (parent not notified)

### 逐鏡頭拍攝劇本 Scene-by-Scene Shooting Script

#### 鏡頭 1 · 00:00–00:22（22 秒）· 實拍情境

- **鏡頭性質／英文 Shot type**：實拍情境 / Live action
- **畫面與動作 Visual & Camera (ZH)**：星期六晚飯後，客廳茶几上面放咗三樣道具：一張米星商城小冊子、一張畫住五粒星嘅小朋友貼紙獎勵表、一個寫住『儲蓄罐』嘅透明膠罐。Daisy／弟弟搶住問『我做咗洗碗，係咪應該有三粒星加零用錢？』爸爸被問到頭痕。鏡頭用三個色框將三件道具圈開，打出三個大字標題：米星 · 獎勵星 · 小銀行。
- **Visual & Camera (English)**：After Saturday dinner on the family coffee table sit three props: a Rice Stars shop booklet, a paper reward chart with five drawn stars, and a transparent jar labelled 'savings'. A child asks why dishwashing shouldn't earn both stars and allowance; dad looks stumped. Three colour-coded frames group the three props under big labels: 米星 · 獎勵星 · 小銀行.
  - Figma 畫面：**「我的米星-1」**（圖層名：我的米星-1 ｜ 英文：My Rice Stars） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-my-stars-1.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-my-stars-1.html) · 縮圖 `screen-thumbs/v1-my-stars-1.webp`
  - Figma 畫面：**「獎勵 · 總覽」**（圖層名：獎勵 · 星星與兌換 ｜ 英文：Rewards · Stars & Exchange） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/yuer-reward-stars.html) · [原始頁](https://aimeee.roadlogica.com/figma/yuer-reward-stars.html) · 縮圖 `screen-thumbs/yuer-reward-stars.webp`
- **旁白 VO（香港廣東話）**：「好多家庭幫細路做獎勵計劃，做咗兩個月就亂，因為三樣嘢撈埋咗一齊：賺積分換禮物、做家務賺獎勵星、同埋每星期嘅零用錢。佢哋應該係三個獨立帳本。」
- **旁白英文對照 VO (English)**：Reward charts often collapse after two months because three different things get mixed: loyalty points, chore stars, and pocket money. They belong in three separate ledgers.
- **畫面大字字幕 Caption ZH**：**三種『星同錢』· 三個獨立帳本**
- **英文字幕 Caption EN**：Three systems that must never mix
- **音效／音樂 Sound**：硬幣叮噹聲

#### 鏡頭 2 · 00:22–00:46（24 秒）· 屏幕錄製（Capacitor 實錄）

- **鏡頭性質／英文 Shot type**：屏幕錄製（Capacitor 實錄） / Screen recording (live Capacitor)
- **畫面與動作 Visual & Camera (ZH)**：帳本 A（米星錢包）：屏幕錄製現行 /proto/stars（藍角標 Capacitor 實錄），右邊並排 Figma v1-my-stars-1（我的米星）同 v1-points-mall（米星明細）設計稿。鏡頭展示餘額顯示邏輯（字卡示範 balance === null 時顯示『未開始』而非 0）以及米星賺取明細。字幕引用 T5-3 Accept 原則：賺／換比率屬 provisional、VIP 加權 1.2×、餘額不足或斷貨 server 回 409。
- **Visual & Camera (English)**：Ledger A (Rice Stars wallet): screen record live /proto/stars (blue badge), with Figma v1-my-stars-1 and v1-points-mall beside it. Show balance display rule (graphic shows when balance === null the page says '未開始' Not Started rather than a misleading 0) and earning ledger rows. Caption quotes T5-3 Accept: earn/redeem rate provisional, VIP 1.2× multiplier, insufficient balance or out-of-stock returns 409.
  - Figma 畫面：**「我的米星-1」**（圖層名：我的米星-1 ｜ 英文：My Rice Stars） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-my-stars-1.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-my-stars-1.html) · 縮圖 `screen-thumbs/v1-my-stars-1.webp`
  - Figma 畫面：**「積分商城」**（圖層名：積分商城 ｜ 英文：Rice Star Ledger / Points Mall） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-points-mall.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-points-mall.html) · 縮圖 `screen-thumbs/v1-points-mall.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/stars` — https://aimeee.roadlogica.com/mobile/proto/stars
- **旁白 VO（香港廣東話）**：「第一個帳本係米星——係家庭會員積分。佢嘅餘額同比率由伺服器話事：伺服器未開通呢項資料嗰陣，頁面誠實顯示『未開始』，唔好畫個 0 嚇人以為你嘅分冇咗。換禮物嘅比率目前標明係暫定，缺貨或者唔夠分，系統就回 409 唔會硬扣。」
- **旁白英文對照 VO (English)**：Ledger A is Rice Stars, a membership loyalty balance. If the server returns null, it honestly shows Not Started rather than zero, and rates are explicitly marked provisional.
- **畫面大字字幕 Caption ZH**：**米星＝會員積分 · 餘額 null 顯示未開始 · 比率暫定**
- **英文字幕 Caption EN**：Ledger A: loyalty points · Honest empty balance
- **音效／音樂 Sound**：硬幣入罐聲

#### 鏡頭 3 · 00:46–01:09（23 秒）· 屏幕錄製（Capacitor 實錄）

- **鏡頭性質／英文 Shot type**：屏幕錄製（Capacitor 實錄） / Screen recording (live Capacitor)
- **畫面與動作 Visual & Camera (ZH)**：商城五種庫存狀態拼圖：中央放 v1-product-detail 商品詳情大圖，四角快速切換 v1-product-error-out-of-stock（缺貨）、v1-product-error-delisted（已下架）、v1-product-error-limit-reached（達換領上限）與 v1-product-error-not-enough-stars（星星不足）四張設計稿裁切特寫（紫角標 Figma 對照）。旁白逐一點出四種情境嘅顧客體驗：頁面直接講明原因同可做的事，唔係一撳落去先彈個莫名其妙錯誤代碼。
- **Visual & Camera (English)**：Five product stock states collage: centre large v1-product-detail, four corners switching to crops of v1-product-error-out-of-stock, v1-product-error-delisted, v1-product-error-limit-reached and v1-product-error-not-enough-stars (purple Figma badge). VO walks through each customer situation: page states the reason and available next step up front rather than dropping an obscure error code after a failed tap.
  - Figma 畫面：**「商品詳情」**（圖層名：商品詳情 ｜ 英文：Product Detail） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-product-detail.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-product-detail.html) · 縮圖 `screen-thumbs/v1-product-detail.webp`
  - Figma 畫面：**「商品詳情-異常-庫存不足」**（圖層名：商品詳情-異常-庫存不足 ｜ 英文：Product Detail · Out of Stock） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-product-error-out-of-stock.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-product-error-out-of-stock.html) · 縮圖 `screen-thumbs/v1-product-error-out-of-stock.webp`
  - Figma 畫面：**「商品詳情-異常-商品已下架」**（圖層名：商品詳情-異常-商品已下架 ｜ 英文：Product Detail · Delisted） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-product-error-delisted.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-product-error-delisted.html) · 縮圖 `screen-thumbs/v1-product-error-delisted.webp`
  - Figma 畫面：**「商品詳情-異常-達到兌換上限」**（圖層名：商品詳情-異常-達到兌換上限 ｜ 英文：Product Detail · Limit Reached） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-product-error-limit-reached.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-product-error-limit-reached.html) · 縮圖 `screen-thumbs/v1-product-error-limit-reached.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/stars` — https://aimeee.roadlogica.com/mobile/proto/stars
- **旁白 VO（香港廣東話）**：「家長最嬲嘅係拎住部電話試咗三次先知道『原來冇貨』。商城商品頁將五種庫存狀態拆得清清楚楚：有貨可換、冇貨、已經下架、已經到咗換領上限、同埋米星唔夠——每個狀態直接畀原因同下一步，唔用神秘錯誤代碼。」
- **旁白英文對照 VO (English)**：Instead of tapping three times to discover an item is gone, product pages separate five states — in stock, out of stock, delisted, limit reached, insufficient stars — each with a clear reason and next step.
- **畫面大字字幕 Caption ZH**：**商城五態：有貨 · 缺貨 · 下架 · 達上限 · 唔夠分**
- **英文字幕 Caption EN**：Five honest product states
- **音效／音樂 Sound**：四聲柔和卡片切換音

#### 鏡頭 4 · 01:09–01:34（25 秒）· 實拍＋手機畫面分屏

- **鏡頭性質／英文 Shot type**：實拍＋手機畫面分屏 / Split screen: live action + phone UI
- **畫面與動作 Visual & Camera (ZH)**：帳本 B（兒童獎勵星星）：左邊現行路由錄製 /proto/ai-tools/rewards（藍角標），右邊並排 Figma yuer-reward-stars（獎勵 · 星星與兌換）同 reward-add-task（獎勵 · 新增任務）／reward-add-gift（獎勵 · 新增禮物）設計稿。鏡頭示範『新增任務』同『確認後先發放』流程意象，大字卡強調 D1 三不：未完成唔扣 · 唔比較 · 家長確認先發放。畫面小窗放 reward-stars-sent（已送星）同 reward-gift-exchanged（已換禮物）表示確認後回執。
- **Visual & Camera (English)**：Ledger B (children's reward stars): left live route recording /proto/ai-tools/rewards (blue badge); right Figma yuer-reward-stars, reward-add-task and reward-add-gift. Demonstrate adding a task and parent confirmation flow, with a large card stating D1's three rules: not deducted when unfinished, never compared, granted only after parent confirmation. Corner thumbnails reward-stars-sent and reward-gift-exchanged show post-confirm receipts.
  - Figma 畫面：**「獎勵 · 總覽」**（圖層名：獎勵 · 星星與兌換 ｜ 英文：Rewards · Stars & Exchange） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/yuer-reward-stars.html) · [原始頁](https://aimeee.roadlogica.com/figma/yuer-reward-stars.html) · 縮圖 `screen-thumbs/yuer-reward-stars.webp`
  - Figma 畫面：**「獎勵 · 新增任務」**（圖層名：獎勵 · 新增任務 ｜ 英文：Rewards · Add Task） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/reward-add-task.html) · [原始頁](https://aimeee.roadlogica.com/figma/reward-add-task.html) · 縮圖 `screen-thumbs/reward-add-task.webp`
  - Figma 畫面：**「獎勵 · 已送星」**（圖層名：獎勵 · 已送星 ｜ 英文：Stars Sent Confirmation） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/reward-stars-sent.html) · [原始頁](https://aimeee.roadlogica.com/figma/reward-stars-sent.html) · 縮圖 `screen-thumbs/reward-stars-sent.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/ai-tools/rewards` — https://aimeee.roadlogica.com/mobile/proto/ai-tools/rewards
- **旁白 VO（香港廣東話）**：「第二個帳本係獎勵星星——係屋企俾小朋友嘅好習慣獎勵，同米星完全分開。佢最重要嘅規矩係家長確認先發得星：做完家務由爸爸或者媽媽確認，未完成唔會倒扣，更加唔會將兩兄弟嘅星放埋一齊排名比較。換禮物嗰陣頁面顯示真實剩低嘅星數，唔會換完先話你知唔夠。」
- **旁白英文對照 VO (English)**：Ledger B is reward stars. They are only granted after a parent confirms the task — never deducted for unfinished tasks and never ranked against a sibling — and exchange pages show real remaining stars.
- **畫面大字字幕 Caption ZH**：**獎勵星：家長確認 · 唔扣 · 唔比較**
- **英文字幕 Caption EN**：Reward stars: parent-confirmed · Never deducted or ranked
- **音效／音樂 Sound**：星星入盒清脆聲

#### 鏡頭 5 · 01:34–01:56（22 秒）· 實拍＋手機畫面分屏

- **鏡頭性質／英文 Shot type**：實拍＋手機畫面分屏 / Split screen: live action + phone UI
- **畫面與動作 Visual & Camera (ZH)**：家長確認嘅細節補充：鏡頭掃過一組唔同角度嘅獎勵紀錄頁（reward-lucy-star-records Lucy 星星紀錄、reward-jayden-no-star-records Jayden 未有星星紀錄、reward-jayden-empty Jayden 空狀態、reward-settings-added 已新增設定）——用四格小拼圖 2 秒一頁快切，旁白講解空狀態設計：冇紀錄時直接話『未有紀錄』，唔造假數據填充畫面，亦唔因為空白令家長誤會系統壞咗。
- **Visual & Camera (English)**：Detail follow-up on parent confirmation: quick 2-second montage of four Figma frames — reward-lucy-star-records (Lucy's records), reward-jayden-no-star-records (no records yet), reward-jayden-empty (empty state) and reward-settings-added (settings saved) — as a 4-up grid. Narration explains honest empty states: blank means blank, never padded with dummy names or points to look busy.
  - Figma 畫面：**「獎勵 · Lucy 星星紀錄」**（圖層名：獎勵 · Lucy 星星紀錄 ｜ 英文：Rewards · Lucy Star Records） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/reward-lucy-star-records.html) · [原始頁](https://aimeee.roadlogica.com/figma/reward-lucy-star-records.html) · 縮圖 `screen-thumbs/reward-lucy-star-records.webp`
  - Figma 畫面：**「獎勵 · Jayden 未有星星紀錄」**（圖層名：獎勵 · Jayden 未有星星紀錄 ｜ 英文：Rewards · Jayden No Star Records） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/reward-jayden-no-star-records.html) · [原始頁](https://aimeee.roadlogica.com/figma/reward-jayden-no-star-records.html) · 縮圖 `screen-thumbs/reward-jayden-no-star-records.webp`
  - Figma 畫面：**「獎勵 · Jayden 空狀態」**（圖層名：獎勵 · Jayden 空狀態 ｜ 英文：Rewards · Jayden Empty State） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/reward-jayden-empty.html) · [原始頁](https://aimeee.roadlogica.com/figma/reward-jayden-empty.html) · 縮圖 `screen-thumbs/reward-jayden-empty.webp`
  - Figma 畫面：**「獎勵 · 已新增設定」**（圖層名：獎勵 · 已新增設定 ｜ 英文：Rewards · Settings Added） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/reward-settings-added.html) · [原始頁](https://aimeee.roadlogica.com/figma/reward-settings-added.html) · 縮圖 `screen-thumbs/reward-settings-added.webp`
- **旁白 VO（香港廣東話）**：「連空狀態都有誠實設計：新設定好獎勵任務仲未有人完成嗰陣，佢直接話你『未有星星紀錄』或者空狀態，而唔係塞啲假名假分落去。媽媽睇到空，就知真係仲未開始。」
- **旁白英文對照 VO (English)**：Even empty states tell the truth: when no stars have been earned yet, the screen says so plainly rather than padding the view with dummy names or scores.
- **畫面大字字幕 Caption ZH**：**空狀態都誠實 · 唔塞假數據**
- **英文字幕 Caption EN**：Honest empty states · No fake numbers
- **音效／音樂 Sound**：卡片翻頁聲

#### 鏡頭 6 · 01:56–02:21（25 秒）· 屏幕錄製（Capacitor 實錄）

- **鏡頭性質／英文 Shot type**：屏幕錄製（Capacitor 實錄） / Screen recording (live Capacitor)
- **畫面與動作 Visual & Camera (ZH)**：帳本 C（模擬小銀行）：錄製現行 /proto/ai-tools/bank（藍角標），並排 Figma bank-monthly-overview（小銀行 · 每月使錢概覽）、bank-savings-goal（儲蓄目標）同 bank-allocate-savings-goal（分配儲蓄目標）。鏡頭跟住爸爸同小朋友一齊撳入分配儲蓄，再切到 bank-allocated-savings-goal（已分配至儲蓄目標）。字幕強調『2–10 歲記帳本，唔係真銀行 · 唔綁卡唔轉真錢 · 儲蓄明確分配非自動』，可插入 yuer-bank-01-balance 或 yuer-pocket-monthly-auto 作補充分類／週期紀錄對照（標明設計稿）。
- **Visual & Camera (English)**：Ledger C (simulated pocket bank): record live /proto/ai-tools/bank (blue badge), with Figma bank-monthly-overview, bank-savings-goal and bank-allocate-savings-goal beside it. Follow dad and child allocating money into a savings goal, then cut to bank-allocated-savings-goal. Strong caption: ages 2–10 teaching ledger, NOT a real bank — no cards linked, no real money transferred, savings allocated by explicit choice (small insets yuer-bank-01-balance or yuer-pocket-monthly-auto labelled design comparison).
  - Figma 畫面：**「小銀行 · 每月使錢概覽」**（圖層名：小銀行 · 每月使錢概覽 ｜ 英文：Pocket Bank · Monthly Overview） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/bank-monthly-overview.html) · [原始頁](https://aimeee.roadlogica.com/figma/bank-monthly-overview.html) · 縮圖 `screen-thumbs/bank-monthly-overview.webp`
  - Figma 畫面：**「小銀行 · 儲蓄目標」**（圖層名：小銀行 · 儲蓄目標 ｜ 英文：Pocket Bank · Savings Goal） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/bank-savings-goal.html) · [原始頁](https://aimeee.roadlogica.com/figma/bank-savings-goal.html) · 縮圖 `screen-thumbs/bank-savings-goal.webp`
  - Figma 畫面：**「小銀行 · 分配儲蓄目標」**（圖層名：小銀行 · 分配儲蓄目標 ｜ 英文：Pocket Bank · Allocate Savings Goal） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/bank-allocate-savings-goal.html) · [原始頁](https://aimeee.roadlogica.com/figma/bank-allocate-savings-goal.html) · 縮圖 `screen-thumbs/bank-allocate-savings-goal.webp`
  - Figma 畫面：**「小銀行 · 已分配至儲蓄目標」**（圖層名：小銀行 · 已分配至儲蓄目標 ｜ 英文：Pocket Bank · Goal Allocated） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/bank-allocated-savings-goal.html) · [原始頁](https://aimeee.roadlogica.com/figma/bank-allocated-savings-goal.html) · 縮圖 `screen-thumbs/bank-allocated-savings-goal.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/ai-tools/bank` — https://aimeee.roadlogica.com/mobile/proto/ai-tools/bank
- **旁白 VO（香港廣東話）**：「第三個帳本係模擬小銀行，俾二至十歲小朋友學記帳——佢係一本記帳簿，唔係真銀行：唔會扣你張信用卡，唔會真係轉錢入户口。小朋友見到『每月使錢概覽』邊度使多咗，再由自己決定將幾多零用錢明確撥入儲蓄目標——係『撥入』唔係幫佢自動扣，學嘅正正係選擇。」
- **旁白英文對照 VO (English)**：Ledger C is a mock pocket bank for ages two to ten — a teaching ledger, never linked to real cards or real transfers. Saving happens by an explicit allocation choice, not an automatic sweep.
- **畫面大字字幕 Caption ZH**：**小銀行＝記帳本 · 儲蓄自己撥入 · 非真銀行**
- **英文字幕 Caption EN**：Ledger C: a ledger, not a bank · Explicit saving choice
- **音效／音樂 Sound**：膠罐存錢聲

#### 鏡頭 7 · 02:21–02:44（23 秒）· 實拍＋手機畫面分屏

- **鏡頭性質／英文 Shot type**：實拍＋手機畫面分屏 / Split screen: live action + phone UI
- **畫面與動作 Visual & Camera (ZH)**：轉到屋企另一個成員——15 歲嘅青少年（Daisy 獨立帳戶原型）：實拍中學生喺自己房間用手機設定今晚活動日程，選擇分享俾爸爸定媽媽。左邊顯示權限頁文字原文引用卡（語言包 teenNote 原文）：『佢加入之後，佢嘅嘢預設係私人嘅。要佢自己剔咗先會分享俾你，而且可以逐個家長、逐樣揀。』右邊顯示共享日程上多出的一項簡潔資訊（例如「今晚外食」標記），媽媽屋企飯枱多一張空位少一碗米（屋企資料 householdFacts 人數概念）。
- **Visual & Camera (English)**：Shift to the household's teenager (15-year-old Daisy independent-account prototype): live action teen in their bedroom adding tonight's study session on their own phone and choosing whether to share with dad or mum. Left overlay displays the verbatim teenNote language-pack card: '佢加入之後，佢嘅嘢預設係私人嘅。要佢自己剔咗先會分享俾你，而且可以逐個家長、逐樣揀。' Right shows one simple shared calendar item (e.g. 'Dinner out tonight') and the dinner table with one fewer place setting (householdFacts headcount concept).
  - Figma 畫面：**「自創日曆」**（圖層名：自創日曆 ｜ 英文：Add Custom Event） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-calendar-custom.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-calendar-custom.html) · 縮圖 `screen-thumbs/v1-calendar-custom.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/home` — https://aimeee.roadlogica.com/mobile/proto/home
- **旁白 VO（香港廣東話）**：「講完錢，講私隱。屋企嘅中學生唔係小朋友咁細——佢哋有自己嘅獨立帳戶同日程。語言包原話寫得好清楚：佢嘅嘢預設係私人嘅，要佢自己剔先分享俾你，仲可以逐個家長逐樣揀。佢揀咗分享『今晚唔返屋企食飯』，全家就知道今晚煮幾多飯，但唔使查佢去咗邊。」
- **旁白英文對照 VO (English)**：Teenagers have their own accounts. As the permission copy states verbatim, their items are private by default and shared item by item with each parent — so mum knows headcount for dinner without demanding location details.
- **角色對白 Dialogue — 青少年 Daisy（原聲）**：我今晚同同學溫書，食埋飯先返，我放咗上共享日曆俾你哋知。 ／ EN: I'm studying with classmates and eating out — I put it on the shared calendar so you know I'm not home for dinner.
- **畫面大字字幕 Caption ZH**：**青少年預設私人 · 自己逐項剔分享**
- **英文字幕 Caption EN**：Teen accounts private by default · Choose what to share
- **音效／音樂 Sound**：房門輕關聲

#### 鏡頭 8 · 02:44–03:06（22 秒）· 動畫字卡／規格示意

- **鏡頭性質／英文 Shot type**：動畫字卡／規格示意 / Motion card / spec illustration
- **畫面與動作 Visual & Camera (ZH)**：D2 原則警示與原型辨別鏡頭：左邊列三個清晰藍綠勾『三帳本分開／兒童記帳非銀行／青少年私隱自選』；右邊展示三張 Figma 縮圖 yuer-rolecard-12、yuer-rolecard-swap、yuer-rolecard-saved（人生角色卡原型），上方蓋一個清楚嘅琥珀／灰色標籤章：「未推出原型 · Unshipped Prototype」；下方字卡寫明 D2 禁止對兒童做人類圖／MBTI／指紋精確標籤（而 DNA／指紋／TQC 夥伴測試亦喺 M1 之後先可能討論嘅泊車範圍）。用嚟教育觀眾同拍片者：見到 Figma 有圖唔代表係已推出產品功能。
- **Visual & Camera (English)**：D2 boundary and prototype labelling shot: left three clean green checks (three ledgers separated / pocket bank is non-bank ledger / teen privacy opt-in); right three Figma thumbnails yuer-rolecard-12, yuer-rolecard-swap and yuer-rolecard-saved stamped with a prominent amber-grey badge '未推出原型 · Unshipped Prototype'. Caption states D2 forbids human-chart / MBTI / fingerprint deterministic typing of children (and DNA/fingerprint/TQC partner tests are also parked beyond M1). Used deliberately to teach viewers and crew: seeing a frame on Figma does not mean a launched feature.
  - Figma 畫面：**「人生角色卡 · 12 款角色」**（圖層名：人生角色卡 · 12 款角色 ｜ 英文：Choose Life Role Card） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/yuer-rolecard-12.html) · [原始頁](https://aimeee.roadlogica.com/figma/yuer-rolecard-12.html) · 縮圖 `screen-thumbs/yuer-rolecard-12.webp`
  - Figma 畫面：**「人生角色卡 · 換卡設計」**（圖層名：人生角色卡 · 換卡設計 ｜ 英文：Design Life Role Card） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/yuer-rolecard-swap.html) · [原始頁](https://aimeee.roadlogica.com/figma/yuer-rolecard-swap.html) · 縮圖 `screen-thumbs/yuer-rolecard-swap.webp`
- **旁白 VO（香港廣東話）**：「最後提多一個好重要嘅判斷：Figma 或者本站見到嘅『人生角色卡』原型圖，目前只係未推出探索稿，而且 D2 明確禁止用定型標籤去分析小朋友——唔好人雲亦云話 Aimeee 幫小朋友算命。三個帳本分得清，小朋友亦唔會被一張卡定型，呢個先係我哋想要嘅家庭協作。」
- **旁白英文對照 VO (English)**：Those role-card frames on the site are explicitly unshipped prototypes, and D2 forbids personality-typing labels for children. Seeing a Figma frame never means a feature is launched — and a child is never one label.
- **畫面大字字幕 Caption ZH**：**未推出原型唔當已上線 · D2 唔為兒童定型**
- **英文字幕 Caption EN**：Unshipped prototypes are labelled · Never labelling children (D2)
- **音效／音樂 Sound**：穩重收束音

---

<a id="ep12"></a>
## EP12 · 升學唔操題、放榜零廣告：校網先後次序、PN 三策略同青少年決定權
**Admissions Without Drilling · Verified Dates & Quiet Results Day** ｜ 所屬：第三輯：課外、金錢與商戶 — 由報名到核銷一條龍協作

- **片長 Runtime**：**03:07**（187 秒 · 8 個鏡頭，逐鏡秒數實加）
- **手冊角色 Personas**：P05 爸爸（[手冊](https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p5)）、P07 青少年（[手冊](https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p7)）、P01 媽媽（[手冊](https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p1)）
- **正典對照 Canon refs**：合約故事 T3-4, T3-3 ｜ 預定義流程 dse-results, p1-plan, interview-practice ｜ 規則／指示 D4, D5, PO-020, PO-042
- **來源標籤 Source pills**：LivingOS、Owner/LISTEN、Capacitor、Figma、推導 Est.

**本集故事主線 Premise**：Raymond 屋企 Daisy 17 歲讀中六面對 DSE 同 JUPAS，細仔 Kelvin 同妹妹級嘅家庭煩惱又係 PN 選校。呢集睇 Aimeee 點樣幫家長排先後次序、核實日期，同時守住『唔操題』『放榜日零廣告』同青少年私隱。

*English premise*: Raymond's household faces both DSE/JUPAS for S6 Daisy and school-search questions. A calm system checks filter order, verified admission dates, play-based practice boundaries and a zero-ad results day.

### 省時估算 Time Saved（Heuristic Estimates — 全部為推論估算，非問卷實測）

- 推論估算：先選階段再篩校網／地區＋核實日期標示，慳返家長喺錯誤階段校網名單入面白篩十幾間學校嘅 30–45 分鐘（估算）。
  - EN: Heuristic estimate: stage-first filtering plus school-net/district filters with verified-date focus saves an estimated 30–45 minutes of filtering the wrong lists of schools across stages (estimate).
- 推論估算：PN 決策樹三策略卡取代爬 15 個升學論壇比較帖，慳約 1–2 小時碎片化搜集（估算；屬設計意圖評估）。
  - EN: Heuristic estimate: a PN decision-tree three-strategy card replacing 15 forum threads on school choices saves an estimated 1–2 hours of fragmented research (estimate — design-intent assessment).
- 推論估算：放榜日零廣告同家人共享清單，慳返焦慮下誤撳推銷廣告後 30 分鐘資料核實麻煩（估算）。
  - EN: Heuristic estimate: zero ads on results day plus a family-shared checklist saves the estimated 30 minutes of verifying an impulsively tapped ad or sales pitch during peak anxiety (estimate).

### 其他人點樣幫手 How Others Help

- 爸爸／共同家長：喺共享日程同升學中心一齊檢視資源庫、報名／申請清單進度，但唔強行翻青少年未同意分享嘅私隱資料。
  - EN: Dad / co-parent: reviews resources and application checklists together on shared space — without overriding a teenager's unshared private data.
- 青少年本人：放榜結果週由自己決定分享範圍（`dse-results` 預定義精神：with a teen who decides），JUPAS 抉擇參與其中而非被代決。
  - EN: The teenager: decides what results and details to share during DSE results week (pre-defined dse-results spirit: with a teen who decides), participating in JUPAS choices rather than having them made for her.
- 平台後台編輯與資源庫 CMS：核實入學／報名日期（`1.5 Admission Dates`）、維護資源庫，令家長睇到已核實日期而唔係舊帖道聽塗說。
  - EN: Platform editors and resource CMS: verify admission dates (1.5 Admission Dates role) and maintain resources so families read verified dates rather than rumours from old posts.
- 設計原則本身：官津 P1 唔操題（D4），放榜日零商業廣告（D5）——冇人喺家庭最緊張嗰日落井下石賣課程。
  - EN: Design principles themselves: no exam drilling for aided P1 (D4), zero commercial ads on results day (D5) — nobody profiting from a family's most anxious moment.

### 現行實作、設計意圖與範圍邊界 Scope & Honesty Notes

> 本集狀態分層好明顯：手冊 `j11` 標示為『**設計意圖＋D4／PO-020／D5 裁決**』——即係部分學校目錄篩選與詳情有現行路由（`/proto/schools`、`/proto/admissions`、`/proto/admissions/pn` 均實測 HTTP 200，可實錄），而 **PN 決策樹完整三策略結果卡、面試練習頁同放榜零廣告全流程**要以『設計意圖／預定義流程』方式標示（`spec_only` 或設計稿對照），唔好剪成全部已上線。學校篩選次序規則（先階段後校網／未選階段揀校網時給清楚前置提示）按手冊原文演繹，具體現行提示文案以實錄頁為準。`T3-3` 天賦報告同 `D2` 邊界只可作對照提及——**成人 talent 只限本人、兒童禁定型標籤**；Raymond 嘅 Daisy 喺 canon 係 17 歲中六，私隱原則『未同意唔分享 Daisy 資料』貫穿全片。
>
> **EN**: State layering is prominent here: manual j11 labels this '設計意圖＋D4／PO-020／D5 裁決'. School directory filters and details have live routes (/proto/schools, /proto/admissions, /proto/admissions/pn all verified HTTP 200), whereas the full PN decision-tree three-strategy result card, interview practice pages and complete zero-ad results-day flow must be badged as '設計意圖 / 預定義流程' (spec_only or design comparison) rather than edited into an all-live promo. Stage-before-school-net filtering follows the manual rule, with exact prompt copy per live capture. T3-3 talent report and D2 limits (adult talent only for oneself, no deterministic child labels) are contrasted in captions only. Raymond's Daisy in canon is 17 in S6 — privacy red line 'never share Daisy's data without consent' runs throughout.

### 本集引用正典原文 Verbatim Canon Evidence（LivingOS／personas.json／flows.json／預定義域故事）

- **合約故事 T3-4：搵學校、排升學**（LivingOS／合約預定義）
  - User Story 原話：作為家長，我想按校網/學費/語言篩學校，然後有一條可追蹤嘅申請清單。
  - Accept 原話：（原檔此欄留空）
  - 原檔畫面對照：t3-07「學校列表」 學校列表, t3-08「學校詳情（已核實日期）」 學校詳情（已核實日期）, t3-09「升學行程」 升學行程
- **合約故事 T3-3：天賦報告**（LivingOS／合約預定義）
  - User Story 原話：作為家長，我想為孩子生成天賦報告（結果版 f005 / 未測版 f004）。
  - Accept 原話：（原檔此欄留空）
  - 原檔畫面對照：f004「我家庭嘅報告 (未有測試結果)」, f005「我家庭嘅報告 (有結果)」
- **flows.json 預定義流程 `dse-results`（DSE results week, with a teen who decides）**：Goal 原話 = Daisy sees her realistic options and acts before the deadline; Raymond helps within the privacy Daisy sets.；Trigger = Results day in July.
- **flows.json 預定義流程 `p1-plan`（Primary One plan: from 「暫時未有概念」 to submitted forms）**：Goal 原話 = The one right DP school, a DSS/private plan if wanted, every deadline in the calendar and a checklist per school — understood, not gambled, and without drilling a five-year-old.；Trigger = A home card: 「Lucy 升小一：9月17日開始遞交申請表」, or a worried search at 22:00.
- **flows.json 預定義流程 `interview-practice`（Interview familiarisation as play (DSS, private, international P1, KG and S1 DP only)）**：Goal 原話 = Five to ten playful minutes that build a child's confidence, with the parent coached — no scores for the child.；Trigger = The family is applying to schools that interview (DSS, private, international).
- **LivingOS 預定義域故事 §3.6（Admissions (升學)）**：As a Parent, I need to navigate Hong Kong school admissions with tracking and practice tools. ｜ 範例規則：Opens March 1st of application year；Four stages with track for each child
- **LivingOS 預定義域故事 §1.5（Admission Dates (Editor)）**：As an Editor, I need to manage school admission key dates with source verification. ｜ 範例規則：Filter: cycle, school, verification state；Sort: unverified first (work queue)

### 逐鏡頭拍攝劇本 Scene-by-Scene Shooting Script

#### 鏡頭 1 · 00:00–00:23（23 秒）· 實拍情境

- **鏡頭性質／英文 Shot type**：實拍情境 / Live action
- **畫面與動作 Visual & Camera (ZH)**：沙田一間居屋客廳，放學後枱面上攤開中學選校資料單張同一份 JUPAS 日程表。17 歲 Daisy 坐在一邊戴耳機溫習，爸爸 Raymond 想幫手又唔敢亂翻佢本筆記，細仔 Kelvin 喺隔籬房做緊功課。媽媽 Winnie 返完護士早更瞓醒出嚟，一家人問起升中／升大學校網。畫面疊出 Raymond 預定義紅線三條：未同意唔分享 Daisy 資料 · 海外代理／貸款硬銷 · 錯誤 JUPAS 資訊。
- **Visual & Camera (English)**：Shatin estate living room after school: secondary-selection leaflets and a JUPAS schedule spread on the table. 17-year-old Daisy studies with headphones on one side while dad Raymond wants to help without rummaging through her notebook; younger brother Kelvin does homework nearby. Nurse mum Winnie emerges after her morning shift as they discuss school nets. Overlay Raymond's three pre-defined red lines: don't share Daisy's data without consent, no overseas-agency/loan hard sell, no wrong JUPAS info.
  - Figma 畫面：**「學校」**（圖層名：學校 ｜ 英文：Schools · Main） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-school.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-school.html) · 縮圖 `screen-thumbs/v1-school.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/schools` — https://aimeee.roadlogica.com/mobile/proto/schools
  - Capacitor 實錄（HTTP 200 實測）：`/proto/admissions` — https://aimeee.roadlogica.com/mobile/proto/admissions
- **旁白 VO（香港廣東話）**：「一個屋企有兩個升學關口，大個女面對 DSE 同 JUPAS，細個又要諗學校。爸爸想幫手，但最怕兩樣嘢：攞到過時嘅日期，或者未問過個女就將佢成績底細分享晒出去。」
- **旁白英文對照 VO (English)**：One household, two admissions crossroads. Dad wants to help, but fears outdated dates and sharing his daughter's details without consent.
- **畫面大字字幕 Caption ZH**：**升學資訊要準 · 子女私隱要守**
- **英文字幕 Caption EN**：Admissions data must be right · Teen privacy respected
- **音效／音樂 Sound**：紙頁翻動聲

#### 鏡頭 2 · 00:23–00:47（24 秒）· 屏幕錄製（Capacitor 實錄）

- **鏡頭性質／英文 Shot type**：屏幕錄製（Capacitor 實錄） / Screen recording (live Capacitor)
- **畫面與動作 Visual & Camera (ZH)**：屏幕錄製現行學校目錄 /proto/schools（藍角標），並插入 v1-school（學校）與 v1-school-1（學校-1）設計稿。鏡頭依次點開篩選面板：v1-school-stage-filter（階段篩選）→ v1-school-district-filter（地區篩選）→ v1-school-network-filter（校網篩選）／v1-school-network-filter-1（校網篩選-1）與 v1-school-ranking-filter（榜單篩選）。畫面用動畫箭頭強調『先揀階段（幼稚園／小學／中學）→ 再篩地區／校網』嘅先後次序（字幕標明：選校網前要先選階段嘅規則出自設計規則，實際提示字句以實錄頁為準）。
- **Visual & Camera (English)**：Screen record live school directory /proto/schools (blue badge) with Figma v1-school and v1-school-1 comparisons. Sequentially open filter sheets: v1-school-stage-filter → v1-school-district-filter → v1-school-network-filter and v1-school-network-filter-1, plus v1-school-ranking-filter. Animated arrows emphasise 'stage (KG / primary / secondary) first → then district / school net' (caption notes pre-selection rule comes from design rules; exact live prompt copy per captured page).
  - Figma 畫面：**「學校」**（圖層名：學校 ｜ 英文：Schools · Main） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-school.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-school.html) · 縮圖 `screen-thumbs/v1-school.webp`
  - Figma 畫面：**「學校-階段篩選」**（圖層名：學校-階段篩選 ｜ 英文：School Stage Filter） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-school-stage-filter.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-school-stage-filter.html) · 縮圖 `screen-thumbs/v1-school-stage-filter.webp`
  - Figma 畫面：**「學校-校網篩選」**（圖層名：學校-校網篩選 ｜ 英文：School Net Filter） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-school-network-filter.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-school-network-filter.html) · 縮圖 `screen-thumbs/v1-school-network-filter.webp`
  - Figma 畫面：**「學校-校網篩選-1」**（圖層名：學校-校網篩選-1 ｜ 英文：School Net Filter Variant 1） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-school-network-filter-1.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-school-network-filter-1.html) · 縮圖 `screen-thumbs/v1-school-network-filter-1.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/schools` — https://aimeee.roadlogica.com/mobile/proto/schools
- **旁白 VO（香港廣東話）**：「好多家長第一步就錯咗：未揀讀幼稚園定小學，就直接篩『第幾校網』——因為校網主要對應小一派位，唔揀階段淨篩校網就會將唔同階段嘅學校溝埋一齊。設計規則要求先選階段再篩校網，幫家長將比較範圍收窄到真係相關嘅學校。」
- **旁白英文對照 VO (English)**：A common first mistake is filtering by school net before choosing kindergarten or primary. School nets map to Primary One allocation — the rule is stage first, then school net and district.
- **畫面大字字幕 Caption ZH**：**先選階段 · 再篩校網同地區**
- **英文字幕 Caption EN**：Stage first · Then school net and district
- **音效／音樂 Sound**：篩選按鈕輕響

#### 鏡頭 3 · 00:47–01:10（23 秒）· 實拍＋手機畫面分屏

- **鏡頭性質／英文 Shot type**：實拍＋手機畫面分屏 / Split screen: live action + phone UI
- **畫面與動作 Visual & Camera (ZH)**：學校詳情與自選比較：左邊實錄現行學校詳情頁（由 /proto/schools 點入），右邊並排 Figma v1-school-detail（聖保羅堂幼稚園 · 學校詳情——字幕標明呢個 Figma 原稿例子本身係幼稚園詳情稿）同 v1-school-custom-filter（自選篩選）。鏡頭特寫詳情頁嘅入學／收生相關日期與資訊區塊，旁邊打出字卡解釋後台 1.5 Admission Dates（Editor 職能）負責核實入學日期——並插入 LivingOS 預定義目標原文摘要卡『核實日期』概念，提醒用戶以學校官方公佈為最終準。
- **Visual & Camera (English)**：School detail and custom comparison: left records live school detail page entered from /proto/schools; right compares Figma v1-school-detail (caption explicitly notes this Figma master is a kindergarten detail sample — SKH St. Paul's) and v1-school-custom-filter. Close-up on admission/application date blocks while a graphic card explains the backend 1.5 Admission Dates editorial role verifying dates, adding that official school announcements remain final.
  - Figma 畫面：**「学校详情」**（圖層名：学校详情 ｜ 英文：School Detail · SKH St. Paul's Kindergarten） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-school-detail.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-school-detail.html) · 縮圖 `screen-thumbs/v1-school-detail.webp`
  - Figma 畫面：**「學校-自選篩選」**（圖層名：學校-自選篩選 ｜ 英文：School Custom Filter） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-school-custom-filter.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-school-custom-filter.html) · 縮圖 `screen-thumbs/v1-school-custom-filter.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/schools` — https://aimeee.roadlogica.com/mobile/proto/schools
- **旁白 VO（香港廣東話）**：「篩出嚟嘅名單入到學校詳情，最緊要係日期唔好過期。喺 LivingOS 嘅預定義分工入面，入學同收生日期有專門嘅編輯職能核實維護；預定義用戶故事亦明寫『學校詳情（已核實日期）』——當然，最終遞交前家長都應該對返學校官方通告。」
- **旁白英文對照 VO (English)**：Inside a school detail page, admission dates matter most. LivingOS assigns an editorial Admission Dates role to verify them — while families still confirm against the school's official notice.
- **畫面大字字幕 Caption ZH**：**核實日期標示 · 官方通告為準**
- **英文字幕 Caption EN**：Verified-date focus · Official school notice final
- **音效／音樂 Sound**：日曆翻頁聲

#### 鏡頭 4 · 01:10–01:35（25 秒）· 動畫字卡／規格示意

- **鏡頭性質／英文 Shot type**：動畫字卡／規格示意 / Motion card / spec illustration
- **畫面與動作 Visual & Camera (ZH)**：設計意圖鏡頭（黃色虛線框 推導/Owner 裁決 D4 · PO-020 角標）：動畫步驟圖展示預定義 PN 升小選校決策樹流程（p1-plan flow：由『暫時未有概念』到填交表格）：家長答幾條關於地區、家庭期待、教學語言／學費考量嘅問題 → 產生 三個策略結果卡（動畫畫出三張不同色邊卡片，只標『策略 A／策略 B／策略 C』概括概念，唔好自行編造三個策略嘅虛構專有名詞——或寫『以實際頁面三策略文案為準』細字）。下方附帶說明面試準備邊界：只限直資／私立／國際學校嘅家長主導遊戲式準備；官津小一唔操題（D4）。
- **Visual & Camera (English)**：DESIGN-INTENT SHOT (yellow dashed frame '推導 / Owner ruling D4 · PO-020' badge): animated step flow of pre-defined PN school-choice decision tree (p1-plan flow: from 'no idea yet' to submitted forms). Parent answers a few questions on district, family priorities and language/fee preferences → three strategy cards (draw three differently bordered cards labelled Strategy A / B / C with small text '以實際頁面三策略文案為準' — never invent fictional branded strategy names). Bottom notes practice boundary: parent-led familiarisation games only for DSS / private / international schools; no exam drilling for aided P1 (D4).
  - 鏡頭性質：**規格示意鏡頭（非獨立 Figma 已建全頁，絕不冒認已上線）**
  - Capacitor 實錄（HTTP 200 實測）：`/proto/admissions/pn` — https://aimeee.roadlogica.com/mobile/proto/admissions/pn
- **旁白 VO（香港廣東話）**：「至於想入幼稚園或者準備升小一嗰啲家長，手冊推導加 D4 裁決嘅設計方向係用一條 PN 決策樹：答幾條關於地區同家庭價值嘅問題，出三個策略卡俾你比較，而唔係俾你一個『非黑即白』嘅標準答案。面試準備方面，直資私立國際學校可以玩『家長主導遊戲』熟習情境，官津小一就明確唔操題。」
- **旁白英文對照 VO (English)**：Design intent under D4 and PO-020 uses a PN decision tree leading to three strategy options — never a single rigid verdict — and keeps aided-school Primary One prep free of exam drilling.
- **畫面大字字幕 Caption ZH**：**設計意圖：PN 決策樹三策略 · 官津 P1 唔操題（D4）**
- **英文字幕 Caption EN**：Design intent: PN decision tree, three strategies · No exam drilling
- **音效／音樂 Sound**：思維導圖生長聲

#### 鏡頭 5 · 01:35–01:57（22 秒）· 屏幕錄製（Capacitor 實錄）

- **鏡頭性質／英文 Shot type**：屏幕錄製（Capacitor 實錄） / Screen recording (live Capacitor)
- **畫面與動作 Visual & Camera (ZH)**：返到現行可錄屏的升學入口：/proto/admissions（藍角標現行頁）與資源庫概覽，鏡頭展示爸爸同媽媽可以喺同一個共享空間睇申請相關資料（對照手冊 j11 提到嘅資源庫 CMS 支援概念），插入 T3-4 預定義用戶故事原文字幕：『作為家長，我想按校網/學費/語言篩學校，然後有一條可追蹤嘅申請清單。』鏡頭最後展示手機日曆將核實咗嘅截止日期加入提醒（v1-calendar-custom 新增日程設計稿補充）。
- **Visual & Camera (English)**：Return to live recordable admissions: record /proto/admissions (blue badge) and resources overview. Show parents reviewing application-related information together in shared space (per j11 CMS-supported resources note). Overlay T3-4 verbatim user story card. End with a verified deadline added as a calendar reminder (Figma v1-calendar-custom as design illustration).
  - Figma 畫面：**「自創日曆」**（圖層名：自創日曆 ｜ 英文：Add Custom Event） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-calendar-custom.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-calendar-custom.html) · 縮圖 `screen-thumbs/v1-calendar-custom.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/admissions` — https://aimeee.roadlogica.com/mobile/proto/admissions
- **旁白 VO（香港廣東話）**：「講到底，家長想要嘅唔係一個神秘 AI 幫佢決定入邊間，而係一條追蹤到嘅清單：幾時截止、要交咩文件、邊一步未做。預定義故事 T3-4 就係咁樣寫，將截止日期變成日程上嘅提醒，爸爸媽媽一齊跟住做。」
- **旁白英文對照 VO (English)**：What parents really want is a trackable checklist — verified deadlines turned into calendar reminders both parents can follow.
- **畫面大字字幕 Caption ZH**：**申請有清單可追蹤 · 截止變提醒**
- **英文字幕 Caption EN**：A trackable application checklist
- **音效／音樂 Sound**：勾選清脆聲

#### 鏡頭 6 · 01:57–02:22（25 秒）· 動畫字卡／規格示意

- **鏡頭性質／英文 Shot type**：動畫字卡／規格示意 / Motion card / spec illustration
- **畫面與動作 Visual & Camera (ZH)**：放榜日零廣告專題（安靜米白底，D5 大圖示卡）：動畫分屏——左邊『一般商業 App 放榜日』畫滿刺眼紅色『最後三個名額補習班！海外大學保證取錄！低息貸款！』廣告被逐個劃走消失；右邊 Aimeee 放榜相關頁面乾淨留白，只有清晰嘅結果查看入口同官方查詢連結。畫面明確標 D5 禁廣告場景：生病／護理、情緒低落、放榜日（同 D3 價錢 server 為準並列小字）。鏡頭底部引用 Raymond 紅線『唔要海外代理或貸款機構硬銷』。
- **Visual & Camera (English)**：Results-day zero-ad feature (quiet cream background, large D5 graphic): split animation — left a fictional 'typical commercial app on results day' plastered with glaring red 'Only 3 tutorial seats left!', 'Guaranteed overseas offer!', 'Low-interest study loans!' banners that get crossed out one by one; right Aimeee results pages kept clean with clear result access and official enquiry links only. Badge D5 zero-ad contexts explicitly: illness/care, low mood, results day. Footer cites Raymond's red line against overseas agency and lender hard-sell.
  - 鏡頭性質：**規格示意鏡頭（非獨立 Figma 已建全頁，絕不冒認已上線）**
- **旁白 VO（香港廣東話）**：「到香港放榜嗰幾日，好多平台趁住家長最慌張嘅時候落廣告：『最後三個位』『保證取錄』『升學貸款』。Owner 喺 D5 明確裁決：放榜日零商業推廣，同生病護理、情緒低落畫面列喺同一級禁區。因為一個家庭最脆弱嗰一刻，唔應該俾人攞嚟做生意。」
- **旁白英文對照 VO (English)**：Results days are when families are most vulnerable to pressure selling. Owner ruling D5 places results days alongside illness care and low mood as zero-ad zones.
- **畫面大字字幕 Caption ZH**：**放榜日 · 生病護理 · 情緒低落 — 零廣告**
- **英文字幕 Caption EN**：Zero ads on results day, in illness and in low mood
- **音效／音樂 Sound**：廣告噪音轟然停住，一片寧靜

#### 鏡頭 7 · 02:22–02:45（23 秒）· 動畫字卡／規格示意

- **鏡頭性質／英文 Shot type**：動畫字卡／規格示意 / Motion card / spec illustration
- **畫面與動作 Visual & Camera (ZH)**：DSE 結果週預定義流程 dse-results 插圖卡（標『LivingOS 預定義流程：DSE results week, with a teen who decides』）：畫面三幕——① 結果公布前，青少年帳戶同家長共享嘅『升學時程』各自可見邊界；② 放榜後由 Daisy 自己決定揀選分享邊啲結果同埋想父母幫手睇邊部分（呼應 T3-3／資料分享私隱原則）；③ 48 小時 JUPAS 改選窗口用日程提醒幫手標時間（字幕註明 48h 源自手冊角色背景與流程語境，具體年份日期以考評局／大學官方公布為準——唔好由 App 亂報）。
- **Visual & Camera (English)**：DSE results-week pre-defined flow dse-results storyboard card (labelled 'LivingOS pre-defined flow: DSE results week, with a teen who decides'): three beats — 1) before release, clear boundaries on teen vs parent shared items; 2) after release Daisy decides what results and parts to share with parents (reflecting T3-3/data-sharing privacy intent); 3) 48-hour JUPAS modification window marked with calendar reminders (caption notes 48h comes from manual persona/flow context and exact dates must always follow HKEAA and institution announcements).
  - 鏡頭性質：**規格示意鏡頭（非獨立 Figma 已建全頁，絕不冒認已上線）**
  - Capacitor 實錄（HTTP 200 實測）：`/proto/admissions` — https://aimeee.roadlogica.com/mobile/proto/admissions
- **旁白 VO（香港廣東話）**：「Raymond 嘅大女十七歲讀中六。預定義流程叫 dse-results，副題已經講明精神：一個青少年自己做決定嘅放榜週。佢可以自己決定分享咩俾爸媽，爸媽幫手核實官方時間表同提醒重要時限——記住，正確 JUPAS 日期一定要以考評局同院校官方公布為準，呢個亦係 Raymond 嘅紅線。」
- **旁白英文對照 VO (English)**：Raymond's daughter is seventeen. The pre-defined dse-results flow centres on a teen who decides what to share, while parents help verify official dates from HKEAA and institutions.
- **畫面大字字幕 Caption ZH**：**DSE 週由青少年決定分享 · 日期跟官方**
- **英文字幕 Caption EN**：Teen decides what to share · Dates from official sources
- **音效／音樂 Sound**：柔和緊湊節拍

#### 鏡頭 8 · 02:45–03:07（22 秒）· 屏幕錄製（Capacitor 實錄）

- **鏡頭性質／英文 Shot type**：屏幕錄製（Capacitor 實錄） / Screen recording (live Capacitor)
- **畫面與動作 Visual & Camera (ZH)**：收束到真實現行頁面：家長手機打開現行通知中心（/proto/notifications 藍色實錄）與學校列表（/proto/schools），鏡頭橫拉展示家長兩公婆一齊坐喺梳化傾計，青少年 Daisy 喺房門口主動同爸爸分享一張她自己揀嘅單張。片尾總結字卡列『現行可錄（學校目錄、篩選、通知）』與『設計意圖（PN 三策略細節、放榜零廣告執行細節）』標示，並列出推論估算慳時點（附估算標）。
- **Visual & Camera (English)**：Close on real live pages: parent's phone opens live notifications (/proto/notifications blue capture) and school list (/proto/schools). Camera widens to both parents talking on the sofa while Daisy comes to the door and voluntarily hands dad a leaflet she chose to share. End summary card separates 'Live capture today (school directory, filters, notifications)' from 'Design intent (full PN strategy cards, full results-day flow)' and lists heuristic time estimates tagged 估算.
  - Figma 畫面：**「學校-1」**（圖層名：學校-1 ｜ 英文：Schools · Variant 1） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-school-1.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-school-1.html) · 縮圖 `screen-thumbs/v1-school-1.webp`
  - Figma 畫面：**「通知页面」**（圖層名：通知页面 ｜ 英文：Notification Centre） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-notifications.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-notifications.html) · 縮圖 `screen-thumbs/v1-notifications.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/notifications` — https://aimeee.roadlogica.com/mobile/proto/notifications
  - Capacitor 實錄（HTTP 200 實測）：`/proto/schools` — https://aimeee.roadlogica.com/mobile/proto/schools
- **旁白 VO（香港廣東話）**：「好嘅升學工具唔係替孩子決定前程，而係將資料整齊、將時限標明、喺最緊張嘅日子收埋啲廣告。等一家人坐低傾嗰陣，傾嘅係目標，唔係慌亂。」
- **旁白英文對照 VO (English)**：Good admissions tools don't decide a child's future — they organise facts, mark real deadlines and mute ads on hard days, leaving the conversation to the family.
- **畫面大字字幕 Caption ZH**：**整理好資料 · 收埋廣告 · 留返決定俾家庭**
- **英文字幕 Caption EN**：Organised facts · Fewer ads · Family decides
- **音效／音樂 Sound**：溫暖弦樂收尾

---

<a id="ep13"></a>
## EP13 · Mei 的一個星期六同一個星期三：冇數據都要入到公益活動，SEN 支援去標籤
**Mei's Saturday and Wednesday · Dignity on 5GB and an Old Phone** ｜ 所屬：第四輯：公平、被聽見與數據自主

- **片長 Runtime**：**03:11**（191 秒 · 8 個鏡頭，逐鏡秒數實加）
- **手冊角色 Personas**：P04 SEN 媽媽（[手冊](https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p4)）、P09 祖父母（[手冊](https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p9)）
- **正典對照 Canon refs**：合約故事 — ｜ 預定義流程 foundation-event, lite-mode, worry-to-support, task-pack ｜ 規則／指示 D5 安全支援免費, T2-5 未確認唔入曆, T2-6 SMS 後備, D11
- **來源標籤 Source pills**：LivingOS、Owner/LISTEN、推導 Est.、Capacitor

**本集故事主線 Premise**：Mei 係單親媽媽，手機得 64GB、每月數據得 5GB，八歲兒子 Hei 有 ADHD 同讀寫障礙。呢集話你知：點樣令佢攞免費公益門票都唔覺得被標籤，同埋『我有啲擔心』點樣去標籤咁連去真支援——並明講邊啲手機畫面仲喺待接入。

*English premise*: Mei is a single mum with a 64GB phone and 5GB monthly data; her eight-year-old Hei has ADHD and dyslexia. A story about dignity at free community events and de-stigmatised SEN support — with honest build gaps labelled.

### 省時估算 Time Saved（Heuristic Estimates — 全部為推論估算，非問卷實測）

- 推論估算：社工海報 QR 用瀏覽器免安裝登記，慳返喺 64GB 已滿手機刪相騰位＋下載幾百 MB App 嘅十幾分鐘掙扎，登記縮到約 1 分鐘（對應 `foundation-event` 預定義目標，屬設計估算）。
  - EN: Heuristic estimate: poster-QR browser registration without app installation avoids deleting photos to free 64GB storage and downloading a several-hundred-MB app — cutting over ten minutes of friction down to about one minute of sign-up (aligned with foundation-event pre-defined goal; estimate).
- 推論估算：活動時間地點直接入家庭共享日程俾外婆大字體睇，慳返媽媽夜更下班後重複口述交代嘅 15–20 分鐘同擔心（估算）。
  - EN: Heuristic estimate: event time and venue placed on the shared family calendar for grandma to read in large type saves an estimated 15–20 minutes of repeated phone explanations after night shifts — plus worry (estimate).
- 推論估算：SEN 擔心路徑一次過列出評估途徑、NGO 名單同約會面書信範本，慳返媽媽無頭蒼蠅咁亂搵轉介資訊嘅幾個鐘（估算；手機專屬畫面尚待接入）。
  - EN: Heuristic estimate: one SEN worry path listing assessment routes, NGO lists and a meeting-request letter template saves an estimated several hours of aimless searching for referral information (estimate — dedicated mobile screens pending integration).

### 其他人點樣幫手 How Others Help

- 社工／公益機構（商戶／機構角色延伸）：派海報 QR 合作辦公益活動、用普通門票模板發票——免費家庭喺門口同付費家庭一樣自然入場。
  - EN: Social workers / charitable organisers (community partner role): hand out poster QR codes and co-run events, issuing tickets on the same template so families on free tickets enter just as naturally as paying families.
- 外婆（天水圍嘅媽媽）：喺大字體祖父母介面睇到活動時間地點幫手接送，**唔會見到**孫仔嘅 SEN 擔心筆記。
  - EN: Grandma in Tin Shui Wai: sees event time and meeting point in large type to help transport Hei — while never seeing the child's SEN worry notes.
- 學校 SENCO、母嬰健康院／家庭醫生／衛生署同 NGO：組成轉介支援網絡，由『擔心』去到實際評估同約見方法，而非一個標籤。
  - EN: School SENCOs, MCHC / family doctors / DH and NGOs: form the real referral network from 'worry' to assessment and meeting support — not a label.
- 系統：後端 `Worries` 加密與 `sen` 權限矩陣保護，擔心資料永不攞去做課程推廣；安全與情緒支援保持免費。
  - EN: System: encrypted backend Worries and sen permission matrix protect sensitive notes and never turn them into course recommendations; safety and emotional support remain free.

### 現行實作、設計意圖與範圍邊界 Scope & Honesty Notes

> 本集係全系列最強調『誠實標示實作差距』嘅一集（手冊 `j13` 明寫『預定義流程為主，手機獨立畫面未齊』）：① `foundation-event` 社工 QR 免安裝 1 分鐘登記同 `lite-mode` 獨立『慳數據模式』手機頁——**現行 169 條 `/proto` 路由未見獨立 lite 頁**，劇本相關鏡頭全部用黃虛線『規格示意』卡呈現，旁白必須照讀『呢個手機獨立頁仲未接入』，只將現行已有嘅離線票券同本機紀錄佇列當現行能力。② 公益門票『外觀同付費飛一樣』引用預定義原則原文 `free and paid tickets look identical`——用現行票券出示結構做視覺對照時字幕標明『結構參照，非公益專屬票頁』。③ SEN `Worries` **後端加密 CRUD 與 `sen` 權限矩陣已具備**，但**專屬 `/proto` 手機轉介頁尚待接入**（手冊明確標嘅 gap）——第 5、6 鏡頭用規格卡＋流程動畫，唔好攞一般日曆頁假裝 SEN 頁。
>
> **EN**: The episode with the strictest 'label build gaps' rule (manual j13: '預定義流程為主，手機獨立畫面未齊'). 1) foundation-event poster-QR browser-only 1-minute sign-up and the standalone lite-mode data-saver phone page have NO standalone lite page among the current 169 /proto routes — related shots use yellow dashed spec cards and VO states the standalone page is not integrated yet; only offline passes and local record queues are cited as live today. 2) Free and paid tickets looking identical quotes pre-defined principle verbatim 'free and paid tickets look identical' — using a live voucher layout as visual reference is captioned '結構參照 · 非公益專屬票頁'. 3) SEN Worries encrypted CRUD and sen permission matrix exist on the backend, but dedicated /proto referral screens are not yet integrated (the gap explicitly marked in the manual) — Scenes 6 and 7 use spec/flow graphics rather than disguising calendar pages as SEN screens.

### 本集引用正典原文 Verbatim Canon Evidence（LivingOS／personas.json／flows.json／預定義域故事）

- **預定義原型原話（`personas.json` id `mei` · LivingOS）**：「免費嘅嘢我最想要，但唔好搞到我好似乞人咁。」
  - 角色：Mei Wong 黃美玲 ｜ 紅線（原文）：Hidden costs; Tuition ads she cannot afford; Being labelled poor in front of others
  - 手冊章節：https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p4
- **flows.json 預定義流程 `foundation-event`（A free community event on a tight data plan）**：Goal 原話 = Registered in a minute, with a ticket that works with no data, and no sense of being a charity case.；Trigger = Her social worker shares a poster QR for a free children's emotions carnival on Saturday.
- **flows.json 預定義流程 `lite-mode`（Lite mode and running out of data）**：Goal 原話 = The app keeps working on what it has, says honestly why it can't sync, and costs little data.；Trigger = A full phone, prepaid data, or a quota that runs out mid-week.
- **flows.json 預定義流程 `worry-to-support`（「我有啲擔心」: from a worry to real support）**：Goal 原話 = Understand what the signs might mean, know the next step and where to go — free, without a label, without an upsell.；Trigger = Hei's teacher writes in the 手冊 that he cannot sit still and mixes up characters.
- **LivingOS 預定義域故事 §4.1（Catalogue Browsing (Anonymous Access)）**：As a public user, I need to browse activities and courses without creating an account. ｜ 範例規則：Public access (no authentication required)；Authenticated users get distance calculations from home district

### 逐鏡頭拍攝劇本 Scene-by-Scene Shooting Script

#### 鏡頭 1 · 00:00–00:24（24 秒）· 實拍情境

- **鏡頭性質／英文 Shot type**：實拍情境 / Live action
- **畫面與動作 Visual & Camera (ZH)**：星期六早上 10:30，天水圍公共圖書館自修區。Mei 著住清潔公司制服外套（啱交完更），用佢部有花痕嘅舊手機連圖書館免費 Wi-Fi。手機設定頁特寫：儲存空間剩低極少（道具字卡 64GB 接近滿、每月數據 5GB）。旁邊放住社工派嘅一張彩色海報：『兒童情緒嘉年華』附一個大 QR code。Mei 想下載 App，App Store 彈出『儲存空間不足』提示（道具截圖演示，字幕標情境重演）。
- **Visual & Camera (English)**：10:30 a.m. Saturday in a Tin Shui Wai public library study area. Mei, still in her cleaning-company uniform jacket after finishing a shift, uses her scuffed old phone on library free Wi-Fi. Close-up on settings prop cards: 64GB nearly full storage and 5GB monthly data. Beside her a colourful social-worker poster for a children's emotional-wellbeing carnival with a large QR code. She tries to install the app and a simulated 'insufficient storage' alert pops up (prop screenshot captioned as dramatised re-enactment).
  - 鏡頭性質：**規格示意鏡頭（非獨立 Figma 已建全頁，絕不冒認已上線）**
- **旁白 VO（香港廣東話）**：「Mei 每個月得五個 GB 數據，部電話得 64GB 儲存。社工派張海報叫佢掃碼報名免費嘉年華，佢一掃就話要下載 App——然後系統彈出『空間不足』。對佢嚟講，一張免費飛門檻一啲都唔低。」
- **旁白英文對照 VO (English)**：Mei gets 5GB of data a month on a 64GB phone. A free community event poster asks her to install an app — and the phone says Storage Full. Even 'free' can have a high wall.
- **畫面大字字幕 Caption ZH**：**64GB 手機 · 5GB 數據 · 連『免費』都有門檻**
- **英文字幕 Caption EN**：64GB phone · 5GB data · Even 'free' has a barrier
- **音效／音樂 Sound**：圖書館輕聲翻頁

#### 鏡頭 2 · 00:24–00:47（23 秒）· 動畫字卡／規格示意

- **鏡頭性質／英文 Shot type**：動畫字卡／規格示意 / Motion card / spec illustration
- **畫面與動作 Visual & Camera (ZH)**：轉折用雙路徑對比動畫（黃虛線規格示意卡＋現行可錄屏補充）：左邊『舊路徑』——刪相 → 去 App Store → 下載 300MB → 註冊 → 填表（紅叉標記步驟繁多）；右邊『預定義 foundation-event 路徑』——相機掃海報 QR → 手機瀏覽器直接開網頁 → 手機號碼簡短登記（動畫進度條由 0% 到 100%，大字標 目標：約 1 分鐘），明確右上角標『預定義規格示意 · 免安裝獨立登記流程未見獨立現行路由』。底部補一行現行可錄畫面 /proto/matches（藍角標小窗）展示現行公開活動瀏覽入口。
- **Visual & Camera (English)**：Turning-point two-path animation (yellow dashed spec card plus live capture inset): left 'Old path' — delete photos to free space → App Store → download 300 MB → register → fill long form (red cross on friction); right 'Pre-defined foundation-event path' — scan poster QR → opens directly in mobile browser → enter phone number for short registration (animated progress bar 0% to 100%, big label 'Target: ~1 minute'). Top-right tag explicitly reads '預定義規格示意 · 免安裝獨立登記流程未見獨立現行路由'. Bottom inset of live /proto/matches (blue badge) shows current public activity browsing.
  - 鏡頭性質：**規格示意鏡頭（非獨立 Figma 已建全頁，絕不冒認已上線）**
  - Capacitor 實錄（HTTP 200 實測）：`/proto/matches` — https://aimeee.roadlogica.com/mobile/proto/matches
- **旁白 VO（香港廣東話）**：「預定義嘅公益流程 foundation-event 諗咗一條短好多嘅路：唔使裝 App，用手機瀏覽器直接掃海報 QR 入網頁，用手機號碼填好小朋友基本資料，目標一分鐘搞掂。呢個免安裝專屬流程仲係規格示意——但佢解決嘅，正正係 Mei 手機爆滿嘅真實處境。」
- **旁白英文對照 VO (English)**：The pre-defined foundation-event flow skips app installation: scan the poster QR into a mobile browser and register with a phone number, targeting one minute — shown here as a spec card because the standalone flow isn't live as its own route.
- **畫面大字字幕 Caption ZH**：**規格示意：掃 QR 瀏覽器免安裝登記（目標 1 分鐘）**
- **英文字幕 Caption EN**：Spec: browser sign-up via QR, no install (1-min goal)
- **音效／音樂 Sound**：手機相機掃描『嘟』聲

#### 鏡頭 3 · 00:47–01:10（23 秒）· 動畫字卡／規格示意

- **鏡頭性質／英文 Shot type**：動畫字卡／規格示意 / Motion card / spec illustration
- **畫面與動作 Visual & Camera (ZH)**：公益門票尊嚴設計（大字字卡引用原則原文 free and paid tickets look identical）：動畫將兩張電子票重疊——左邊一般活動電子票結構（用現行訂單／票券頁真實結構截屏縮細做視覺參照，明確加灰框標籤『現行票券出示結構參照 · 非公益專屬票頁』），右邊展開後同樣只有活動名、日期時間、地點同入場 QR／姓名，冇『慈善資助』『低收入』『免費票』字樣印喺票面顯眼處（入場工作人員按需要核對名單，外觀普通）。下方示範『出示模式』放大 QR 同離線預載圖示。
- **Visual & Camera (English)**：Dignity of the community pass design (large verbatim principle card 'free and paid tickets look identical'): animated overlap of two tickets — left the standard live order/voucher layout captured as a scaled reference inside a grey frame labelled '現行票券出示結構參照 · 非公益專屬票頁 (current pass layout reference, not a dedicated foundation ticket page)'; right opened ticket shows only event name, date/time, venue and entry QR/name, with NO 'charity sponsored' / 'low income' / 'free welfare' label stamped across the front (staff verify against roster as needed). Below it demonstrates '出示模式' enlarged QR and offline preloaded state.
  - 鏡頭性質：**規格示意鏡頭（非獨立 Figma 已建全頁，絕不冒認已上線）**
  - Capacitor 實錄（HTTP 200 實測）：`/proto/matches` — https://aimeee.roadlogica.com/mobile/proto/matches
- **旁白 VO（香港廣東話）**：「Mei 有句原話好戳心：『免費嘅嘢我最想要，但唔好搞到我好似乞人咁。』所以預定義規則寫死一句英文原則：free and paid tickets look identical——免費飛同付費飛出嚟嘅樣一模一樣。去到大門口，佢可以撳出示模式放大 QR，或者直接報個名核對，唔使喺人前掏出一張『施捨飛』。」
- **旁白英文對照 VO (English)**：Mei's pre-defined quote is unforgettable: 'I want free things most — just don't make me feel like a beggar.' The rule: free and paid tickets look identical, with a normal pass presentation view.
- **角色對白 Dialogue — 字卡引用（預定義原則）**：free and paid tickets look identical ／ EN: free and paid tickets look identical
- **畫面大字字幕 Caption ZH**：**免費同付費飛外觀一樣 · 唔貼貧窮標籤**
- **英文字幕 Caption EN**：Free and paid tickets look identical — dignity first
- **音效／音樂 Sound**：溫暖鋼琴單音

#### 鏡頭 4 · 01:10–01:34（24 秒）· 動畫字卡／規格示意

- **鏡頭性質／英文 Shot type**：動畫字卡／規格示意 / Motion card / spec illustration
- **畫面與動作 Visual & Camera (ZH)**：星期三場景：數據用盡（規格示意與現行能力分清）：日曆翻到星期三。動畫字卡顯示手機數據 5GB 用晒（0MB 剩）。上半部分係黃虛線『預定義 lite-mode 規格示意卡』——畫出設定入面『慳數據模式』概念：大圖同資源包改做 Wi-Fi 先下載、一撳清理本機快取、顯示『上次同步時間』同未能連線原因。卡上加粗紅褐色註腳：『現行 169 條 /proto 路由未見獨立 lite 頁 · 尚待接入』。下半部分錄製／列出現行真係用到嘅後備：離線票券本機已存、本機紀錄佇列，以及 T2-6 停課卡走 SMS 後備（held_quiet_hours 安靜時段唔影響停課 SMS）。
- **Visual & Camera (English)**：WEDNESDAY — DATA RUNS OUT (spec vs live capabilities kept strictly apart): calendar flips to Wednesday. Card shows 5GB mobile data exhausted (0 MB left). Top half is a yellow dashed 'Pre-defined lite-mode spec card': concept wireframe of Settings › Data-saver showing large images/resources set to Wi-Fi only, one-tap local cache clearing and 'last synced at' plus offline reason — stamped in bold red-brown footnote: '現行 169 條 /proto 路由未見獨立 lite 頁 · 尚待接入 (No standalone lite page among current 169 routes — pending integration)'. Bottom half shows what IS live today: locally saved offline passes, local record outbox queue and T2-6 closure SMS fallback during quiet hours.
  - 鏡頭性質：**規格示意鏡頭（非獨立 Figma 已建全頁，絕不冒認已上線）**
  - Capacitor 實錄（HTTP 200 實測）：`/proto/me/settings` — https://aimeee.roadlogica.com/mobile/proto/me/settings
- **旁白 VO（香港廣東話）**：「到咗星期三，五個 GB 數據真係用晒。手冊好坦白咁寫：預定義有個『慳數據模式』專頁，大圖留返 Wi-Fi 先下載、顯示上次同步時間——但呢個獨立頁而家仲未接入現行 169 條路由，所以我哋畫成示意圖。今日真係幫到 Mei 嘅，係已經存在嘅離線票券、本機紀錄佇列，同埋停課通知嘅 SMS 後備。」
- **旁白英文對照 VO (English)**：By Wednesday her data runs out. The manual states honestly that the standalone lite-mode page is not among the live routes — so it appears as a spec card, while offline passes, local queues and closure SMS fallbacks are real today.
- **畫面大字字幕 Caption ZH**：**慳數據專頁屬待接入規格 · 現行用離線票與 SMS 後備**
- **英文字幕 Caption EN**：Lite page is a spec gap · Offline passes and SMS work now
- **音效／音樂 Sound**：手機斷線提示音轉 SMS 短訊聲

#### 鏡頭 5 · 01:34–01:58（24 秒）· 實拍＋手機畫面分屏

- **鏡頭性質／英文 Shot type**：實拍＋手機畫面分屏 / Split screen: live action + phone UI
- **畫面與動作 Visual & Camera (ZH)**：星期日早上，外婆由天水圍幫手帶 Hei 去活動場館（實拍外婆牽住 8 歲男仔手行路入商場活動區，温馨自然）。左邊屏幕錄製外婆現行大字介面 /proto/grandparent（藍角標）展示活動時間、集合地點大字卡；右邊一張權限對照卡清楚列出外婆介面『睇到』同『睇唔到』：睇到活動時間地點注意事項；睇唔到媽媽後面記嘅 SEN 擔心同學校手冊留言（sen 權限矩陣隔離）。
- **Visual & Camera (English)**：Sunday morning grandma from Tin Shui Wai helps take Hei to the venue (live action: grandma holding an 8-year-old boy's hand walking into the community venue naturally). Left records grandma's live large-type shell /proto/grandparent (blue badge) showing big event time and meeting-point cards; right is a permission matrix card contrasting 'Grandma sees' (event time, location, notes) versus 'Grandma cannot see' (mum's SEN worry notes and school handbook concerns — isolated by the sen permission matrix).
  - Figma 畫面：**「03 Day 1 · 摸摸我的小臉」**（圖層名：03 Day 1 · 摸摸我的小臉 ｜ 英文：Day 1 · Touch My Face (Multi-state)） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/task-03-day1-face.html) · [原始頁](https://aimeee.roadlogica.com/figma/task-03-day1-face.html) · 縮圖 `screen-thumbs/task-03-day1-face.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/grandparent` — https://aimeee.roadlogica.com/mobile/proto/grandparent
- **旁白 VO（香港廣東話）**：「星期六媽媽返工或者輪咗晚更，星期日就輪到天水圍嘅外婆幫手帶佢去。外婆手機大字介面睇到幾點喺邊度集合，跟住就可以直接入場。但媽媽喺後面記低嘅『我對個仔有啲擔心』，外婆呢個介面係睇唔到嘅——私隱權限將『照顧』同『診斷』分開咗。」
- **旁白英文對照 VO (English)**：Grandma in Tin Shui Wai can bring Hei to the venue using a large-type screen showing time and meeting point — while the SEN worry notes stay invisible to that role.
- **角色對白 Dialogue — Mei（電話語音留言／旁白）**：媽，佢哋十點喺二樓大堂集合，你淨係睇個時間地點就得，麻煩你。 ／ EN: Mum, they meet at ten on the second floor lobby — you just need the time and place, thank you.
- **畫面大字字幕 Caption ZH**：**外婆幫手帶去 · 只睇集合資訊 · 唔見 SEN 私隱**
- **英文字幕 Caption EN**：Grandma helps with logistics · Never sees SEN notes
- **音效／音樂 Sound**：商場人流聲

#### 鏡頭 6 · 01:58–02:24（26 秒）· 動畫字卡／規格示意

- **鏡頭性質／英文 Shot type**：動畫字卡／規格示意 / Motion card / spec illustration
- **畫面與動作 Visual & Camera (ZH)**：SEN 擔心去標籤流程動畫（worry-to-support flow — 黃虛線規格示意框）：畫面分三步清楚動畫線框：① 媽媽見到老師手冊寫『坐唔定／字詞混淆』，影相入待確認收件匣（小窗插現行 /proto/calendar/inbox 真實錄屏 3 秒，強調未確認唔入曆 T2-5）→ ② 喺『我有啲擔心』勾選主題（示意晶片 專注 attention、讀寫 標籤，標明規格示意 UI）→ ③ 系統去標籤說明字卡（原則文字：『呢啲跡象可能有幾種成因，重點係下一步搵啱人評估同支援』），唔好顯示『你個仔患有…』確診式標題。卡底註明專屬手機頁尚待接入。
- **Visual & Camera (English)**：De-stigmatised SEN worry flow animation (worry-to-support flow — yellow dashed spec frame): three clear wireframe beats. 1) Mum reads 'fidgety / mixes up words' in teacher's handbook, photographs into Pending Inbox (3-second live inset of /proto/calendar/inbox with caption T2-5 unconfirmed items stay off calendar) → 2) '我有啲擔心' topic chips (wireframe chips labelled 專注 attention and 讀寫 literacy, tagged spec UI) → 3) De-stigmatising explainer card (principle wording: these signs can have several causes — the point is finding the right next assessment and support), NEVER an alarmist 'Your child has…' diagnosis headline. Footer notes dedicated mobile page pending integration.
  - 鏡頭性質：**規格示意鏡頭（非獨立 Figma 已建全頁，絕不冒認已上線）**
  - Capacitor 實錄（HTTP 200 實測）：`/proto/calendar/inbox` — https://aimeee.roadlogica.com/mobile/proto/calendar/inbox
- **旁白 VO（香港廣東話）**：「轉折點喺老師手冊嘅一句話：『坐唔定、字詞混淆』。Mei 先將相關資料影相放入待確認收件匣——跟規矩，未確認唔入曆——然後喺『我有啲擔心』入面揀『專注』同『讀寫』。系統第一句唔係幫佢個仔落診斷，而係去標籤咁講：呢啲表現可以有幾種原因，最重要嘅係下一步搵啱人評估。」
- **旁白英文對照 VO (English)**：A teacher's note about fidgeting and letter confusion starts a worry path — never an instant diagnosis. The wording explains that signs can have several causes and focuses on the next right assessment.
- **畫面大字字幕 Caption ZH**：**規格示意：「我有啲擔心」去標籤入路**
- **英文字幕 Caption EN**：Spec: de-stigmatised worry intake — causes first, not labels
- **音效／音樂 Sound**：沉靜而唔壓抑嘅環境音

#### 鏡頭 7 · 02:24–02:48（24 秒）· 動畫字卡／規格示意

- **鏡頭性質／英文 Shot type**：動畫字卡／規格示意 / Motion card / spec illustration
- **畫面與動作 Visual & Camera (ZH)**：轉介支援地圖資訊圖（後端實有 vs 手機畫面待接入分色標示）：地圖／流程網絡圖連出四個節點——① 學校 SENCO（校本支援約會面）② MCHC 母嬰健康院／家庭醫生／衛生署評估官方途徑 ③ NGO 免費支援名單 ④ 實用工具：向學校約會面嘅短書信範本＋今晚可試嘅『做功課切短段＋活動休息』微方法。左下角綠色標籤寫『後端已具備：Worries 加密 CRUD + sen 權限矩陣（姐姐／祖父母／司機睇唔到，永不攞做課程推廣）』；右下角琥珀標籤寫『待接入：專屬 /proto 手機轉介畫面（手冊明確標記 gap）』。
- **Visual & Camera (English)**：Referral support map infographic (green 'backend exists' vs amber 'UI pending' tags): network of four nodes — 1) school SENCO meeting support 2) MCHC / family doctor / DH assessment pathways 3) free NGO service list 4) practical tools: short letter template to request a teacher meeting plus tonight's 'split homework into short blocks + movement breaks' micro-method. Bottom-left green badge: 'Backend present: Worries encrypted CRUD + sen permission matrix (invisible to helper/grandparent/driver; never used for course ads)'; bottom-right amber badge: 'Pending integration: dedicated /proto mobile referral pages (gap explicitly noted in manual)'.
  - 鏡頭性質：**規格示意鏡頭（非獨立 Figma 已建全頁，絕不冒認已上線）**
- **旁白 VO（香港廣東話）**：「跟住嘅支援唔應該停喺一句『加油』。預定義路徑列清楚四條出路：學校 SENCO、健康院同家庭醫生評估途徑、NGO 免費服務名單，仲貼心到俾埋一封約老師見面嘅短書信範本。後端嘅加密擔心資料同權限保護已經喺度——姐姐同司機都睇唔到，更加唔會攞嚟推課程廣告——差嘅係手機專屬頁面仲要接埋落嚟。」
- **旁白英文對照 VO (English)**：The support map lists school SENCOs, clinical assessment routes, free NGO lists and a short letter template to book a teacher meeting. The encrypted backend and permission matrix exist; the dedicated mobile page is the gap.
- **畫面大字字幕 Caption ZH**：**SENCO · 醫療評估 · NGO 免費名單 · 書信範本（後端在，頁待接）**
- **英文字幕 Caption EN**：SENCO · clinical routes · free NGOs · letter templates (UI pending)
- **音效／音樂 Sound**：連線動畫輕柔提示音

#### 鏡頭 8 · 02:48–03:11（23 秒）· 實拍＋手機畫面分屏

- **鏡頭性質／英文 Shot type**：實拍＋手機畫面分屏 / Split screen: live action + phone UI
- **畫面與動作 Visual & Camera (ZH)**：夜晚 22:00 的温柔收尾：Mei 收工做完清潔返到屋企，Hei 仲未瞓。佢冇力教三十分鐘，打開現行 /proto/tasks（藍角標現行錄製）並插入 Figma task-03-day1-face（03 Day 1 · 摸摸我的小臉）設計稿對照，揀短步驟小活動（字幕標『預定義 T3-2 攰版概念方向』），玩三分鐘。小朋友玩到一半扭計唔玩，媽媽撳常駐 孩子還不想做？（D5），两人笑一笑收工。大字尾卡強調：安全與情緒支援功能保持免費，唔用付費牆鎖住。最後列出本集三項估算（全部加『估算』標）。
- **Visual & Camera (English)**：Tender 22:00 wind-down: Mei comes home after night cleaning work; Hei is still awake. Too tired for a thirty-minute lesson, she opens live /proto/tasks (blue capture) with Figma task-03-day1-face comparison inset, choosing short micro-steps (caption cites pre-defined T3-2 'tired version' concept direction). They play three minutes; when Hei refuses mid-way, mum taps the persistent '孩子還不想做？' (D5) and they laugh it off together. Large end card: 'Safety and emotional support stay free — never locked behind a paywall', followed by the episode's three estimates each tagged 估算.
  - Figma 畫面：**「03 Day 1 · 摸摸我的小臉」**（圖層名：03 Day 1 · 摸摸我的小臉 ｜ 英文：Day 1 · Touch My Face (Multi-state)） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/task-03-day1-face.html) · [原始頁](https://aimeee.roadlogica.com/figma/task-03-day1-face.html) · 縮圖 `screen-thumbs/task-03-day1-face.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/tasks` — https://aimeee.roadlogica.com/mobile/proto/tasks
- **旁白 VO（香港廣東話）**：「夜晚十點，Mei 返到屋企，冇力再做三十分鐘教材，佢就同 Hei 玩三分鐘短步驟小遊戲。Hei 唔配合，佢撳『孩子還不想做？』——冇連勝紀錄中斷嘅責備，冇『媽媽唔夠努力』嘅內疚文案。因為安全同情緒支援，喺呢度永遠免費，唔會用付費牆攔住最需要嘅人。」
- **旁白英文對照 VO (English)**：At ten at night she plays a three-minute micro-game with Hei. If he doesn't want to, the always-visible exit ramp helps them stop with dignity — because safety and emotional support stay free.
- **畫面大字字幕 Caption ZH**：**三分鐘有台階落 · 安全支援永不鎖付費牆**
- **英文字幕 Caption EN**：Three gentle minutes · Support never paywalled
- **音效／音樂 Sound**：輕柔哼唱般背景旋律收尾

---

<a id="ep14"></a>
## EP14 · 「許願池」：匿名提意見唔怕重複，親眼見到一句建議變成「已推出」
**The Wishing Well · Anonymous Ideas That Actually Ship** ｜ 所屬：第四輯：公平、被聽見與數據自主

- **片長 Runtime**：**03:03**（183 秒 · 8 個鏡頭，逐鏡秒數實加）
- **手冊角色 Personas**：P01 媽媽（[手冊](https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p1)）、P07 青少年（[手冊](https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p7)）、P13 平台後台（[手冊](https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p13)）
- **正典對照 Canon refs**：合約故事 T4-4 ｜ 預定義流程 — ｜ 規則／指示 PO-039, LISTEN-008, LISTEN-015, listening-loop.md
- **來源標籤 Source pills**：Capacitor、Figma、Owner/LISTEN、LivingOS

**本集故事主線 Premise**：有個媽媽用咗產品之後覺得某個掣好難撳，想提意見又驚畀人知係邊個、又驚得自己一個講冇用。呢集行入現行許願池，睇私隱保護、匿名去重、投票排序同後台狀態點樣將『聽客戶講』變成制度。

*English premise*: A parent spots a clumsy button and wants to suggest a fix without exposing herself or shouting into the void. A walk through the live Wishes board: privacy gates, dedupe, voting and visible build status.

### 省時估算 Time Saved（Heuristic Estimates — 全部為推論估算，非問卷實測）

- 推論估算：表單預設匿名＋本地草稿跨頁籤保留，家長由開網頁到寫完一條意見只需 2–3 分鐘，慳返因重填流失嘅 10 分鐘（估算）。
  - EN: Heuristic estimate: a default-anonymous form with cross-tab draft persistence lets a parent write a suggestion in 2–3 minutes and saves an estimated 10 minutes lost to abandoned re-typing (estimate).
- 推論估算：匿名安全去重合併相似提案，用戶唔使自己開多個帖追進度，每個熱門議題慳返社群成員各自重複解釋嘅幾十分鐘（估算）。
  - EN: Heuristic estimate: anonymous-safe deduplication merges similar proposals so users don't need to open multiple threads to chase progress — saving each member in a popular thread an estimated tens of minutes of repeated explaining (estimate).
- 推論估算：狀態公開由評估到已推出（`planned`/`building`/`live`），慳返用戶私訊客服追問『改咗未』嘅 15 分鐘往返（估算）。
  - EN: Heuristic estimate: public status progression from evaluating to shipped (planned / building / live) saves an estimated 15 minutes of DMing customer service to ask 'is it fixed yet?' per inquiry (estimate).

### 其他人點樣幫手 How Others Help

- 每一位家長／青少年用戶：提供真實使用卡點、為相似意見投票（投票反映集體優先次序），令產品方向由真實需要驅動。
  - EN: Every parent / teen user: supplies real friction points and votes on similar ideas so collective priority is visible rather than whoever shouts loudest.
- 後台營運與開發團隊：檢視意見去重結果、更新狀態與預計推出時間，將公開板面狀態同實際交付連結。
  - EN: Back-office operations and dev team: review deduplicated proposals, update statuses and expected release markers, and connect public board states to real delivery.
- 平台私隱機制：預設匿名、去重唔洩身份、明確格式限制——令怕尷尬嘅家長都敢開口。
  - EN: Platform privacy mechanics: anonymous by default, non-identifying dedupe and clear length limits let hesitant parents speak up safely.

### 現行實作、設計意圖與範圍邊界 Scope & Honesty Notes

> 許願池屬手冊 `j10` 標示為『**現行（PO-039 核實）**』功能——四張 Figma 畫面 `feedback-list-add` 大家的意見·新增功能、`feedback-list-improve` 改善現有功能、`feedback-list-editable` Editable v1、`feedback-submit-editable` 提意見 Editable v1 都已建審核頁，現行 `/proto/wishes` 實測 HTTP 200 可實錄。三種 Thanks 卡結果嘅**具體文案請拍攝時直接錄現行頁真實回傳文字**（劇本旁白只概括三種結果類型，唔自行寫死假文案）。`PO-039` 來源涉及評審者 Agnes 22 Dec #276 留言——按 `LISTEN-015` 原則，字幕與選角必須分清『提供產品意見嘅評審者／客戶』同『使用者 persona』，唔好將評審者私人身份當成用戶樣本。同時帶出 `LISTEN-008` 五步閉環精神：完整保留客戶原話、先確認意思先實作、已驗證項唔亂重開。
>
> **EN**: Wishes is live (manual j10 '現行（PO-039 核實）'): all four Figma screens (feedback-list-add, feedback-list-improve, feedback-list-editable, feedback-submit-editable) exist on /figma and /proto/wishes returns HTTP 200 for direct capture. For the three Thanks-card outcomes, film the live page's actual returned copy without editing words (VO describes outcome categories rather than hardcoding fake copy). PO-039 originates from reviewer Agnes's 22 Dec #276 comment — per LISTEN-015 captions and casting distinguish evaluators/client commenters from user personas. LISTEN-008's listening-loop spirit anchors the ending: preserve original words verbatim, confirm meaning before implementation, and do not reopen verified items without new customer instructions.

### 本集引用正典原文 Verbatim Canon Evidence（LivingOS／personas.json／flows.json／預定義域故事）

- **合約故事 T4-4：平台內容治理**（LivingOS／合約預定義）
  - User Story 原話：作為平台，我想內容有審核簽核先出版。
  - Accept 原話：signed_off 前不可 published；簽核帳戶仍為 placeholder（T1 §2 open risk）
  - 原檔畫面對照：t4-05「內容審核」 內容審核

### 逐鏡頭拍攝劇本 Scene-by-Scene Shooting Script

#### 鏡頭 1 · 00:00–00:22（22 秒）· 實拍情境

- **鏡頭性質／英文 Shot type**：實拍情境 / Live action
- **畫面與動作 Visual & Camera (ZH)**：晚上 21:15，屋企書枱前一位媽媽剛用完手機某個功能，皺住眉頭喺手機備忘錄打字：『點解呢個篩選冇得記低上次選擇……』佢想寫去官方群組，望住群組入面一堆真人頭像同家長姓名，手指停喺傳送掣上面，最後一句都冇發出就閂咗群組。鏡頭特寫『取消傳送』嘅猶豫。
- **Visual & Camera (English)**：21:15 at night at a study desk, a mum finishes using a feature on her phone and frowns while typing into her notes app ('why doesn't this filter remember my last choice…'). She considers posting it into a parents' group — camera close-up on a grid of real profile photos and full names — her thumb hovers over Send, then she closes the group without posting. Focus on the hesitation.
  - Figma 畫面：**「改善意見 · 提意見 · Editable v1」**（圖層名：改善意見 · 提意見 · Editable v1 ｜ 英文：Submit Feedback · Editable v1） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/feedback-submit-editable.html) · [原始頁](https://aimeee.roadlogica.com/figma/feedback-submit-editable.html) · 縮圖 `screen-thumbs/feedback-submit-editable.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/wishes` — https://aimeee.roadlogica.com/mobile/proto/wishes
- **旁白 VO（香港廣東話）**：「用產品嗰陣覺得有個掣唔就手，好多人都想講句說話。但一諗到要喺幾百人大群入面用自己真名開口，可能仲要同人爭論，好多人最後就係——算啦。」
- **旁白英文對照 VO (English)**：You spot something awkward in an app and think about mentioning it in a large parent group — then you see everyone's real names and decide not to bother.
- **畫面大字字幕 Caption ZH**：**想提意見 · 但唔想喺大群露名**
- **英文字幕 Caption EN**：Want to suggest · Don't want to speak up in a named group
- **音效／音樂 Sound**：鍵盤打字聲後突然停止

#### 鏡頭 2 · 00:22–00:45（23 秒）· 屏幕錄製（Capacitor 實錄）

- **鏡頭性質／英文 Shot type**：屏幕錄製（Capacitor 實錄） / Screen recording (live Capacitor)
- **畫面與動作 Visual & Camera (ZH)**：鏡頭轉入手機錄製現行 /proto/wishes（藍角標 Capacitor 實錄），並插入 Figma feedback-submit-editable（改善意見 · 提意見 · Editable v1）設計稿對照。展示頁面預設開喺 form 提意見表單，同頂部／上方 board 大家的意見頁籤切換。放大表單上嘅匿名預設狀態與表單下方米橙色提示框（背景色值 #FFF5E… 手冊記錄的提示框色調區域入鏡），旁白講私隱設計而不誇大細節。
- **Visual & Camera (English)**：Move to phone screen recording of live /proto/wishes (blue Capacitor badge) beside Figma feedback-submit-editable comparison. Show the page opening by default on the form tab with 'board' tab beside it. Zoom on the default anonymous state and the warm cream-orange privacy note box beneath the form (in manual's recorded warm tint family). Narration explains privacy defaults without inventing extra claims.
  - Figma 畫面：**「改善意見 · 提意見 · Editable v1」**（圖層名：改善意見 · 提意見 · Editable v1 ｜ 英文：Submit Feedback · Editable v1） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/feedback-submit-editable.html) · [原始頁](https://aimeee.roadlogica.com/figma/feedback-submit-editable.html) · 縮圖 `screen-thumbs/feedback-submit-editable.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/wishes` — https://aimeee.roadlogica.com/mobile/proto/wishes
- **旁白 VO（香港廣東話）**：「喺首頁第二頁工具入面撳『改善意見』，入到嚟就係許願池。佢預設開喺提意見表單，仲有個『大家的意見』板面。表單預設就係匿名——你唔使先改一輪私隱設定先敢寫第一句。」
- **旁白英文對照 VO (English)**：Inside Wishes, the form opens by default alongside a public board — and the form starts anonymous, so you don't have to hunt privacy toggles before speaking.
- **畫面大字字幕 Caption ZH**：**改善意見許願池 · 預設匿名表單**
- **英文字幕 Caption EN**：The Wishing Well · Anonymous by default
- **音效／音樂 Sound**：頁面滑動聲

#### 鏡頭 3 · 00:45–01:09（24 秒）· 實拍＋手機畫面分屏

- **鏡頭性質／英文 Shot type**：實拍＋手機畫面分屏 / Split screen: live action + phone UI
- **畫面與動作 Visual & Camera (ZH)**：細節特寫蒙太奇：左邊屏幕錄製現行表單輸入規則（標題輸入框打字，字數上限標示），右邊動畫字卡列出程式核實嘅規格數字：標題最少 2 字（上限 60 字）、詳情上限 500 字；詳情留空送交時送 detail: null；寫到一半切去其他頁籤再返嚟，草稿仍然喺度。鏡頭特寫切換分頁後草稿文字冇消失。
- **Visual & Camera (English)**：Micro-montage of form rules: left live form typing with character counter; right motion spec card listing verified code limits — title minimum 2 characters (max 60), detail maximum 500 characters, empty detail sent as detail: null; typing halfway, switching tabs and returning with draft intact. Close-up shows draft text surviving the tab switch.
  - Figma 畫面：**「改善意見 · 提意見 · Editable v1」**（圖層名：改善意見 · 提意見 · Editable v1 ｜ 英文：Submit Feedback · Editable v1） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/feedback-submit-editable.html) · [原始頁](https://aimeee.roadlogica.com/figma/feedback-submit-editable.html) · 縮圖 `screen-thumbs/feedback-submit-editable.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/wishes` — https://aimeee.roadlogica.com/mobile/proto/wishes
- **旁白 VO（香港廣東話）**：「寫嘅時候亦好人性化：標題兩個字起、最多六十個字，詳情最多五百個字，留空佢就照樣接受（後台收 null）。最實際嘅係——你寫到一半被小朋友叫走，或者切去第二個頁籤睇嘢，返嚟草稿仲喺度，唔使由頭寫過。」
- **旁白英文對照 VO (English)**：Titles run from two to sixty characters, details up to five hundred, and drafts stay intact if you switch tabs mid-thought.
- **畫面大字字幕 Caption ZH**：**60 字標題 · 500 字詳情 · 切頁唔丟草稿**
- **英文字幕 Caption EN**：60-char title · 500-char detail · Draft survives tab switch
- **音效／音樂 Sound**：鍵盤節奏聲

#### 鏡頭 4 · 01:09–01:33（24 秒）· 屏幕錄製（Capacitor 實錄）

- **鏡頭性質／英文 Shot type**：屏幕錄製（Capacitor 實錄） / Screen recording (live Capacitor)
- **畫面與動作 Visual & Camera (ZH)**：提交後結果：錄製提交按鈕按下後跳轉 board 板面同暖橙色 Thanks 卡（畫面特寫手冊記錄嘅背景 #ffeee5、邊框 #ffd2b8 外觀）。鏡頭停留喺真實回傳嘅結果文字上，字卡註明『畫面文字為現行頁面真實回傳，剪接不改字』；旁邊用三個簡潔圖標示意三種結果類別（新收錄／相似已存在歸併／其他如實回覆狀態，圖標下細字註明『概念分類，文案以實頁為準』），同時疊加『匿名安全去重＋私隱雙重守門』字卡。
- **Visual & Camera (English)**：Post-submit outcome: record live submit → jump to board with warm-orange Thanks card (frame close-up of manual's #ffeee5 background and #ffd2b8 border styling). Hold on the actual returned copy with a graphic note '文案為現行頁真實回傳 · 剪接不改字 (Real live response copy — do not alter in edit)'. Beside it three simple icons hint at outcome categories (newly logged / similar existing merged / other plain reply — sub-caption '概念分類 · 文案以實頁為準'), with 'anonymous-safe dedup + dual privacy gate' card overlaid.
  - Figma 畫面：**「改善意見 · 大家的意見 · Editable v1」**（圖層名：改善意見 · 大家的意見 · Editable v1 ｜ 英文：Wishes Board · Editable v1） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/feedback-list-editable.html) · [原始頁](https://aimeee.roadlogica.com/figma/feedback-list-editable.html) · 縮圖 `screen-thumbs/feedback-list-editable.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/wishes` — https://aimeee.roadlogica.com/mobile/proto/wishes
- **旁白 VO（香港廣東話）**：「撳提交之後，佢唔會俾一個冷冰冰嘅『提交成功』就打發咗——頁面跳去板面，出一張暖橙色嘅 Thanks 卡，用白話同你講清楚今次結果係點樣。背後系統會做匿名安全去重，如果已經有人提過類似嘅，就將你嘅聲音歸入一齊，而唔係開多個孤伶伶嘅帖。」
- **旁白英文對照 VO (English)**：After submitting, a warm orange Thanks card explains what happened in plain language — actual live copy on screen — while anonymous-safe deduplication links similar ideas together.
- **畫面大字字幕 Caption ZH**：**暖橙 Thanks 卡 · 三種結果白話講清（真字入鏡）**
- **英文字幕 Caption EN**：Warm Thanks card · Plain-language outcome
- **音效／音樂 Sound**：提交成功柔和提示音

#### 鏡頭 5 · 01:33–01:56（23 秒）· 實拍＋手機畫面分屏

- **鏡頭性質／英文 Shot type**：實拍＋手機畫面分屏 / Split screen: live action + phone UI
- **畫面與動作 Visual & Camera (ZH)**：板面瀏覽與投票：左邊現行 /proto/wishes 切去 board 頁籤錄製，右邊並排兩張 Figma 設計稿 feedback-list-add（大家的意見 · 新增功能）與 feedback-list-improve（改善現有功能）。鏡頭特寫板面頂部嘅 HK 月份意見概況甜甜圈圖（手冊記錄 viewBox 134×134、半徑 59 線粗 16 幾何卡小字可略），三個頁籤標籤『全部意見／新增功能／改善現有功能』（90/98/130 頁籤寬度規格），同排序選項：預設 最多支持（top）與 最新（new）。鏡頭示範撳一下投票／支持掣（以實頁投票互動為準）。
- **Visual & Camera (English)**：Board browsing and voting: left live /proto/wishes switched to board tab; right Figma feedback-list-add and feedback-list-improve side by side. Close-up on the top monthly HK feedback donut chart (graphic footnote cites viewBox 134×134 geometry) and the three tab labels 全部意見／新增功能／改善現有功能 (90/98/130 tab-width spec), plus sort options: default '最多支持' (top) vs '最新' (new). Demonstrate tapping support/vote per the live control.
  - Figma 畫面：**「改善意見 · 大家的意見 · 新增功能」**（圖層名：改善意見 · 大家的意見 · 新增功能 ｜ 英文：Wishes Board · New Feature Tab） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/feedback-list-add.html) · [原始頁](https://aimeee.roadlogica.com/figma/feedback-list-add.html) · 縮圖 `screen-thumbs/feedback-list-add.webp`
  - Figma 畫面：**「改善意見 · 大家的意見 · 改善現有功能」**（圖層名：改善意見 · 大家的意見 · 改善現有功能 ｜ 英文：Wishes Board · Improve Existing Tab） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/feedback-list-improve.html) · [原始頁](https://aimeee.roadlogica.com/figma/feedback-list-improve.html) · 縮圖 `screen-thumbs/feedback-list-improve.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/wishes` — https://aimeee.roadlogica.com/mobile/proto/wishes
- **旁白 VO（香港廣東話）**：「去到大眾板面，你唔係得自己一個。上面有一個月份意見嘅小圓環圖睇趨勢，下面分晒全部意見、新增功能、改善現有功能三頁。預設用『最多支持』排——大家覺得邊樣最痛，票數會話你知；想睇啱啱有人講嘅就切『最新』。」
- **旁白英文對照 VO (English)**：On the board, a monthly donut chart shows trends, three tabs split feature types, and 'most supported' sorting surfaces what hurts families most.
- **畫面大字字幕 Caption ZH**：**月份趨勢圖 · 最多支持 vs 最新排序**
- **英文字幕 Caption EN**：Monthly overview · Top-voted or newest
- **音效／音樂 Sound**：投票輕點聲

#### 鏡頭 6 · 01:56–02:20（24 秒）· 動畫字卡／規格示意

- **鏡頭性質／英文 Shot type**：動畫字卡／規格示意 / Motion card / spec illustration
- **畫面與動作 Visual & Camera (ZH)**：從意見到交付嘅後台流程動畫（PO-039 狀態字樣原樣出鏡）：三張不同顏色嘅狀態卡依次亮起並連成箭頭——藍色 building（決定做）／綠色 live（已推出）／以及前置狀態 planned（評估中）與『預計推出』日期欄位。順序按手冊邏輯排列：planned（評估中）→ building（決定做，藍色）→ live（已推出，綠色），旁邊分支小卡標『預計推出時間標示』。字卡補充一句：公開狀態由後台營運更新，對齊交付紀錄，而唔係紙上许愿。
- **Visual & Camera (English)**：Motion flow from idea to delivery (PO-039 status labels verbatim): three colour-coded status cards light up and connect — in sequence planned (評估中) → building (決定做, blue) → live (已推出, green), with a side card for '預計推出' expected-release label. Caption explains statuses are updated by back-office ops tied to actual delivery tracking rather than an unchecked suggestion box.
  - Capacitor 實錄（HTTP 200 實測）：`/proto/wishes` — https://aimeee.roadlogica.com/mobile/proto/wishes
- **旁白 VO（香港廣東話）**：「一個意見池有冇靈魂，睇佢改完之後講唔講返俾你聽。手冊核實咗後台會將狀態推進到 planned 評估中、building 決定做（藍色）同 live 已推出（綠色），仲有預計推出標示。你投票嗰個建議幾時做緊、幾時上咗線，你打開同一塊板就見到。」
- **旁白英文對照 VO (English)**：A wish pool only has a soul if you can see what happens next: public statuses move from planned to building in blue to live in green, with expected-release markers.
- **畫面大字字幕 Caption ZH**：**評估中 planned → 決定做 building → 已推出 live**
- **英文字幕 Caption EN**：Planned → Building → Live, in public
- **音效／音樂 Sound**：三聲逐級上升提示音

#### 鏡頭 7 · 02:20–02:42（22 秒）· 動畫字卡／規格示意

- **鏡頭性質／英文 Shot type**：動畫字卡／規格示意 / Motion card / spec illustration
- **畫面與動作 Visual & Camera (ZH)**：幕後知識文化卡（米橙底引用卡）：左邊放 LISTEN-008 五步循環圖（Hear 保留原話 → Confirm meaning 確認接受意思 → Implement 連結程式碼 → Verify 驗證 → 後續狀態治理），右邊引用客戶一句痛原話英譯／中文意譯：『The exact problem haunted me for weeks, customer feels never listened to』（客戶原話英文照抄，註明出處 LISTEN-008）。底部清晰小字提醒 LISTEN-015：Agnes、Edwin、Bernard 係評審者唔係用戶——佢哋嘅留言係產品意見來源之一，但手冊唔會將評審者私人帳戶當成用戶 persona。
- **Visual & Camera (English)**：Listening-loop culture card (cream-orange quote card): left a five-step cycle diagram (Hear — keep original words intact → Confirm meaning → Implement linked to code → Verify → lifecycle governance, plain ZH labels with verified English step labels); right quotes the client's verbatim English pain line 'The exact problem haunted me for weeks, customer feels never listened to' (labelled source LISTEN-008). Footer note cites LISTEN-015: Agnes, Edwin and Bernard are evaluators, not user personas.
- **旁白 VO（香港廣東話）**：「呢個功能背後有一段真歷史：客戶曾經痛陳一個問題困擾咗佢幾個星期，覺得『從來冇被聽見』。所以 Aimeee 寫低咗一套聽取循環：原話唔好俾 AI 改寫冚蓋、意思要雙方確認、實作連去程式碼同測試證據。同時我哋亦分清楚：俾意見嘅評審者同真正嘅用戶角色係兩回事——聽意見，但唔亂標人。」
- **旁白英文對照 VO (English)**：The listening loop exists because a client once said a problem haunted them for weeks and they felt never heard. Original words stay intact, meaning is confirmed, and delivery is verified.
- **畫面大字字幕 Caption ZH**：**LISTEN-008：原話保留 · 確認意思 · 驗證先算數**
- **英文字幕 Caption EN**：Keep the original words · Confirm meaning · Verify
- **音效／音樂 Sound**：溫暖弦樂

#### 鏡頭 8 · 02:42–03:03（21 秒）· 屏幕錄製（Capacitor 實錄）

- **鏡頭性質／英文 Shot type**：屏幕錄製（Capacitor 實錄） / Screen recording (live Capacitor)
- **畫面與動作 Visual & Camera (ZH)**：片尾回環到開頭嗰位媽媽：同一個書枱，同一晚晚少少（或者下一晚），佢重新打開手機入面嘅許願池板面（現行 /proto/wishes 錄製），見到自己之前投咗票嗰類建議狀態已更新。佢微微笑住將手機放低，攞返本書睇。片尾字卡列出本片四張 Figma 畫面名與現行路由連結標示，並附三項推論估算（加『估算』標）。
- **Visual & Camera (English)**：Bookend back to the mum at her desk on a later night: she reopens live /proto/wishes on her phone and sees the suggestion she supported now carrying a formal status. She smiles slightly, sets the phone face-down and picks up her book. End card lists this episode's four Figma screen names plus live route credit and the three heuristic-estimate items tagged 估算.
  - Figma 畫面：**「改善意見 · 大家的意見 · 改善現有功能」**（圖層名：改善意見 · 大家的意見 · 改善現有功能 ｜ 英文：Wishes Board · Improve Existing Tab） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/feedback-list-improve.html) · [原始頁](https://aimeee.roadlogica.com/figma/feedback-list-improve.html) · 縮圖 `screen-thumbs/feedback-list-improve.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/wishes` — https://aimeee.roadlogica.com/mobile/proto/wishes
- **旁白 VO（香港廣東話）**：「幾日後，當佢再開返許願池，見到當日嗰個建議已經有咗正式狀態——嗰種『我講過嘅嘢有人聽見』嘅感覺，先係一個產品同家庭之間最值錢嘅關係。慳返追問客服嘅時間，亦慳返嗰份無力感。」
- **旁白英文對照 VO (English)**：When she reopens the board days later and sees a formal status on the idea she supported, she knows someone listened — and that is worth more than minutes saved.
- **畫面大字字幕 Caption ZH**：**「我講嘅嘢有人聽」比慳幾分鐘更珍貴**
- **英文字幕 Caption EN**：Being heard beats minutes saved
- **音效／音樂 Sound**：主題音樂輕柔收尾

---

<a id="ep15"></a>
## EP15 · 你的資料你作主：角色白紙黑字、透明定價、隨時匯出註銷，同 New Scope 同意邊界
**Your Family, Your Data · Honest Pricing, Export, Delete & Consent** ｜ 所屬：第四輯：公平、被聽見與數據自主

- **片長 Runtime**：**03:42**（222 秒 · 9 個鏡頭，逐鏡秒數實加）
- **手冊角色 Personas**：P01 媽媽（[手冊](https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p1)）、P05 爸爸（[手冊](https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p5)）、P06 姐姐（[手冊](https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p6)）、P12 商戶（[手冊](https://aimeee.roadlogica.com/figma/derived-ux-manual.html#p12)）
- **正典對照 Canon refs**：合約故事 T2-1, T5-4, T5-5 ｜ 預定義流程 role-landing, sign-out-handover, onboarding-family ｜ 規則／指示 PO-037, D3, D6, D11, Rev E outOfScope, G-169/G-170
- **來源標籤 Source pills**：Capacitor、Owner/LISTEN、LivingOS、New Scope、Figma

**本集故事主線 Premise**：系列最後一集收喺最根本嘅信任問題：邊個睇到我家嘅資料？改角色會發生咩事？會員價錢邊度嚟？想攞走資料或者刪帳戶得唔得？同埋 New Scope 理財轉介／請姐姐嘅同意開關。

*English premise*: The finale answers the trust questions beneath every earlier story: role visibility, server-priced membership, real data export and account-deletion states, and consent under New Scope.

### 省時估算 Time Saved（Heuristic Estimates — 全部為推論估算，非問卷實測）

- 推論估算：一頁看懂四級會員與 server 統一價錢，慳返家長截圖對比不同頁面價錢同打去客服問嘅 15–30 分鐘（估算）。
  - EN: Heuristic estimate: a single page showing four membership tiers at one server-priced source saves parents an estimated 15–30 minutes of screenshot comparisons across pages and customer-service calls (estimate).
- 推論估算：成員改角色前即時預覽『改咗之後睇到乜／睇唔到乜』，慳返改錯權限後反覆試錯同擔心洩私嘅半小時核對（估算）。
  - EN: Heuristic estimate: previewing 'what this person will and won't see after the role change' before saving prevents permission mistakes — saving an estimated half-hour of trial-and-error and privacy worry per change (estimate).
- 推論估算：資料匯出與註銷狀態機用白話寫明可唔可以取消，慳返用戶因『撳咗唔知生效未』而重複提交或致電查詢嘅 20 分鐘（估算）。
  - EN: Heuristic estimate: export and account-deletion state labels stating plainly whether cancellation is still possible save an estimated 20 minutes of duplicate submissions or calls asking 'did my deletion work?' (estimate).

### 其他人點樣幫手 How Others Help

- 家人之間：角色清楚（`co_parent`／`helper`／`confinement_nanny`／`driver`／`grandparent`）令幫手範圍由一開始就講明，邀請頁面用白話展示權限。
  - EN: Family members: clear role scopes (co_parent / helper / confinement_nanny / driver / grandparent) set expectations from day one, with invitation screens spelling permissions in plain language.
- 平台與伺服器：方案價錢單一 server 資料源；資料匯出提供 JSON 檔；角色打唔開嘅頁面明確拒絕或導向（`role-landing`），唔做假選單呃用戶撳。
  - EN: Platform and servers: single server source for plan prices; JSON export when data copy is ready; role-unauthorised links land or deny cleanly (role-landing) instead of fake clickable menus.
- 合作持牌中介（請工人姐姐 New Scope）：負責實際配對服務，Aimeee 提供需求入口而同時受 EA 職業介紹所邊界約束；理財轉介必須取得獨立同意先轉介。
  - EN: Licensed partner agencies (helper-hiring New Scope): perform actual matching under EA licensing rules while Aimeee provides a needs-intake surface within contract limits; financial referrals only happen after separate opt-in consent.

### 現行實作、設計意圖與範圍邊界 Scope & Honesty Notes

> 本集所有現行頁錄製路由均實測 HTTP 200：`/proto/home/family-members`、`/proto/me/children`、`/proto/me/documents`、`/proto/vip`、`/proto/me/settings/privacy`。成員改角色詳情頁 `/proto/me/family/members/[id]` 屬參數頁——主畫面可用由現行成員列表點入後錄製，或用規格流程圖明確標示。會員頁現行 `simulate` 模擬開通唔真扣錢，**鏡頭必須保留『simulate／模擬』字樣唔好剪掉**。New Scope M1 部分（`T5-4` 理財轉介、`T5-5` 請工人姐姐）全部用琥珀 `New Scope` 角標＋黃虛線規格卡，並口播交代：① T5-4 喺 13/10 LivingOS 審核時線上 0 畫面（`fig12` 係 404 證明，G-169 冇轉介卡、G-170 延後、`cost_plans`／`cost_facts` 空表），只有規則原則清晰；② T5-5 `t5-09` 畫面清單自註未畫齊 Figma，配對必須由合作持牌中介提供（合約 `outOfScope` 禁止 Aimeee 以職業介紹所 EA 身分直接營運）。D6 家庭報告用強項觀察標籤而唔係人類圖定型。系列片尾呼籲去本站 `/figma` 畫面目錄、流程圖譜與手冊查閱原文證據。
>
> **EN**: All live capture routes here are verified HTTP 200: /proto/home/family-members, /proto/me/children, /proto/me/documents, /proto/vip, /proto/me/settings/privacy. Member role-edit detail (/proto/me/family/members/[id]) is a parameterised page — record by entering from the live member list or label the flow panel clearly. The live 'simulate' tag on membership activation does NOT charge real money — NEVER cut that word out. New Scope M1 items (T5-4 and T5-5) carry amber New Scope badges and yellow dashed spec cards throughout, and VO states honestly: 1) On 13 Oct LivingOS audit T5-4 had zero live screens (fig12 was a 404 proof shot, G-169 missing referral card, G-170 deferred, empty cost_plans / cost_facts tables); 2) T5-5's t5-09 notes no Figma flow yet, matching must be delivered by licensed partner agencies (Rev E outOfScope bars Aimeee operating as an employment agency). D6 family reports use strength observations. Finale directs viewers to /figma for screen-level and code evidence.

### 本集引用正典原文 Verbatim Canon Evidence（LivingOS／personas.json／flows.json／預定義域故事）

- **合約故事 T2-1：建立帳戶並加入家庭**（LivingOS／合約預定義）
  - User Story 原話：作為家長，我想用電話號碼登入並組成家庭，咁之後家人先有一個共同空間。
  - Accept 原話：非成員對任何 /families/{f}/* 得 404（不是 403，不洩露存在）
  - 原檔畫面對照：t2-09「家人與權限」 家人與權限, f011「我的 (未開通會員, 家庭信息完成度)」/f002「我的 (VIP, 3 個 BB)」 我的
- **合約故事 T5-4：理財轉介**（LivingOS／合約預定義）
  - User Story 原話：作為家長，我想喺明確同意之後先有人接觸我。
  - Accept 原話：lead 保留 30 日到期；marketing 與 referral 同意分離、預設關閉
  - 原檔畫面對照：t5-08「理財轉介」 理財轉介
- **合約故事 T5-5：請工人姐姐**（LivingOS／合約預定義）
  - User Story 原話：作為家長，我想講需求然後配對。
  - Accept 原話：（原檔此欄留空）
  - 原檔畫面對照：t5-09「需求表（配對由合作中介提供——畫面與流程未有 Figma，屬新需求 provisional）」 需求表（配對由合作中介提供——畫面與流程未有 Figma，屬新需求 provisional）
- **flows.json 預定義流程 `role-landing`（A link to a screen this role can't open）**：Goal 原話 = Nobody lands somewhere unexplained; links keep working for the role they were meant for.；Trigger = A deep link, a notification or a shared URL.
- **flows.json 預定義流程 `onboarding-family`（First run and family setup）**：Goal 原話 = A working family in under three minutes: at least one child, one invited co-carer, and consent she understands.；Trigger = Downloads after a mum KOL post, a KG parent group link, or because a Foundation event asks her to.
- **LivingOS 預定義域故事 §3.1（Family Management）**：As a Parent, I need to set up and manage my family structure with role-based access. ｜ 範例規則：Name, district, school net, locale, week start；Bedtime digest time, mood check-in preferences

### 逐鏡頭拍攝劇本 Scene-by-Scene Shooting Script

#### 鏡頭 1 · 00:00–00:23（23 秒）· 實拍情境

- **鏡頭性質／英文 Shot type**：實拍情境 / Live action
- **畫面與動作 Visual & Camera (ZH)**：一個安靜嘅星期日下晝，媽媽喺客廳幫屋企做『年度整理』：桌面上有身份證明文件夾、小朋友學校表格、電話帳單。佢喺手機『我的』入面見到三個名稱都有『檔案』或者『成員』嘅入口，有啲眼花花。畫面用三個色框將『人』『孩子資料卡』『紙本文件掃描』分開。
- **Visual & Camera (English)**：A quiet Sunday afternoon in the living room, mum doing an annual family-paperwork sort. On the table sit a passport/ID folder, school forms and bills. On her phone inside '我的' (Me) she spots three entries with similar names — family members, child profiles and documents — and looks puzzled. Three colour-coded frames group the words '人 people', '孩子資料卡 child data card', '紙本文件掃描 paper scans' apart.
  - Figma 畫面：**「我嘅 01」**（圖層名：我嘅 01 ｜ 英文：Me · Profile Overview A） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v73-mine-01.html) · [原始頁](https://aimeee.roadlogica.com/figma/v73-mine-01.html) · 縮圖 `screen-thumbs/v73-mine-01.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/home/family-members` — https://aimeee.roadlogica.com/mobile/proto/home/family-members
- **旁白 VO（香港廣東話）**：「屋企嘅資料越收越多，最亂嘅第一步就係三個名好似嘅入口：家庭成員、孩子檔案、我的文件。手冊嘅 PO-037 就係專登將呢三樣嘢分得清清楚楚。」
- **旁白英文對照 VO (English)**：Family records pile up, and three similarly named entry points confuse everyone — people, child profiles, and actual documents. Policy PO-037 separates them.
- **畫面大字字幕 Caption ZH**：**三個「檔案」名相似 · 其實管三樣嘢**
- **英文字幕 Caption EN**：Three similar names · Three different things
- **音效／音樂 Sound**：文件分類聲

#### 鏡頭 2 · 00:23–00:48（25 秒）· 屏幕錄製（Capacitor 實錄）

- **鏡頭性質／英文 Shot type**：屏幕錄製（Capacitor 實錄） / Screen recording (live Capacitor)
- **畫面與動作 Visual & Camera (ZH)**：三連畫面錄製現行三個入口（藍角標 Capacitor 實錄）：① 成員列表 /proto/home/family-members（屋企嘅『人』與角色；右邊小窗放 Figma v73-mine-11 档案列表作早期設計對照，標明早期 7.3）；② 孩子檔案列表 /proto/me/children（孩子基本資料供報名重用，並插 v73-mine-12 新增孩子 同 v73-mine-13 檔案詳情 縮圖對照）；③ 我的文件 /proto/me/documents（出世紙、證件、地址證明、收據等實際文件，展示 ?childId= 過濾概念字卡）。底部字卡補充權限：文件夾權限限 admin 同 co_parent，傳未知 childId 時 server 回 404。
- **Visual & Camera (English)**：Three-way live recording of the three entry routes (blue Capacitor badge): 1) member list /proto/home/family-members (people and roles — small inset Figma v73-mine-11 档案列表 labelled early 7.3 comparison); 2) child profiles list /proto/me/children (reusable application data — insets v73-mine-12 add child and v73-mine-13 profile detail); 3) document folder /proto/me/documents (birth certificate, IDs, address proof, receipts — card illustrates ?childId= filter). Footer caption notes folder permission restricted to admin and co_parent and unknown childId returns server 404.
  - Figma 畫面：**「玩樂-自選篩選（最初版）」**（圖層名：玩樂-自選篩選（最初版） ｜ 英文：Child Profile List） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v73-mine-11.html) · [原始頁](https://aimeee.roadlogica.com/figma/v73-mine-11.html) · 縮圖 `screen-thumbs/v73-mine-11.webp`
  - Figma 畫面：**「我嘅 12」**（圖層名：我嘅 12 ｜ 英文：Add Child Profile） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v73-mine-12.html) · [原始頁](https://aimeee.roadlogica.com/figma/v73-mine-12.html) · 縮圖 `screen-thumbs/v73-mine-12.webp`
  - Figma 畫面：**「玩樂-自選篩選（最初版）」**（圖層名：玩樂-自選篩選（最初版） ｜ 英文：Child Profile Detail A） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v73-mine-13.html) · [原始頁](https://aimeee.roadlogica.com/figma/v73-mine-13.html) · 縮圖 `screen-thumbs/v73-mine-13.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/home/family-members` — https://aimeee.roadlogica.com/mobile/proto/home/family-members
  - Capacitor 實錄（HTTP 200 實測）：`/proto/me/children` — https://aimeee.roadlogica.com/mobile/proto/me/children
  - Capacitor 實錄（HTTP 200 實測）：`/proto/me/documents` — https://aimeee.roadlogica.com/mobile/proto/me/documents
- **旁白 VO（香港廣東話）**：「第一個係『人』：屋企有邊個成員、佢係爸爸定姐姐。第二個係孩子嘅資料卡：姓名、出生資料呢啲填報名表要重用嘅欄位，出生日等敏感資料係加密存放（T2-2 Accept）。第三個先係實際文件：PDF、相、收據，仲可以按孩子篩選——呢個文件夾只有主帳號同共同家長有權睇。」
- **旁白英文對照 VO (English)**：Family members manage people and roles; child profiles hold reusable application details with sensitive birth fields encrypted; the document folder stores real files — restricted to admin and co-parents.
- **畫面大字字幕 Caption ZH**：**人 · 孩子資料卡 · 實際文件 — 權限各有分工**
- **英文字幕 Caption EN**：People · Child profiles · Files — distinct permissions
- **音效／音樂 Sound**：三段清亮切換音

#### 鏡頭 3 · 00:48–01:12（24 秒）· 實拍＋手機畫面分屏

- **鏡頭性質／英文 Shot type**：實拍＋手機畫面分屏 / Split screen: live action + phone UI
- **畫面與動作 Visual & Camera (ZH)**：角色變更預覽流程：現行頁由成員列表點入成員詳情錄製（或者左邊放現行列表頁錄製、右邊動畫 UI 面板演示 roleSees() 預覽卡——卡上標明『角色預覽規則以現行組件文字為準』）。面板列出可選角色 co_parent／helper／confinement_nanny／driver／grandparent，下方一欄綠勾『會睇到／做到』，一欄灰叉『睇唔到』（語言包 ROLE_LINES 原文字句）。再示範一個重要警告：如果新角色唔係合約制，保存前明確彈出警告——原本合約嘅 AccessFrom／AccessUntil 日期會被清除；若嘗試改主帳號或青少年等鎖定對象，畫面直接寫明鎖定原因，而唔係畫個撳落去先報錯嘅假下拉選單。
- **Visual & Camera (English)**：Role-change preview flow: left capture entering a member detail page from live member list (or live list on left with animated UI panel on right demonstrating the roleSees() preview card — labelled '角色預覽規則以現行組件文字為準'). Panel lists selectable roles co_parent / helper / confinement_nanny / driver / grandparent with green-check 'sees / can do' and grey-cross 'cannot see' columns (ROLE_LINES language pack). Demonstrate a critical warning: changing to a non-contract role explicitly warns before saving that AccessFrom / AccessUntil contract dates will be cleared. Trying to edit a locked account (e.g. main admin or teen) prints the lock reason directly rather than offering a dropdown that only errors on tap.
  - Figma 畫面：**「我嘅 05」**（圖層名：我嘅 05 ｜ 英文：Settings · Me 05） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v73-mine-05.html) · [原始頁](https://aimeee.roadlogica.com/figma/v73-mine-05.html) · 縮圖 `screen-thumbs/v73-mine-05.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/home/family-members` — https://aimeee.roadlogica.com/mobile/proto/home/family-members
- **旁白 VO（香港廣東話）**：「如果你幫姐姐改角色，頁面喺你撳保存之前就白紙黑字畀你睇：改咗之後佢睇到乜、睇唔到乜。仲有一個好多系統忽略嘅細節——如果佢原本係有合約期限嘅照顧者，改做另一類角色可能會清走原有合約日期，系統會喺保存前明確警告你。至於改唔到嘅帳戶，佢直接寫明點解鎖住，唔會呃你撳落去先彈錯。」
- **旁白英文對照 VO (English)**：Before you save a role change, roleSees shows exactly what that person will and won't see — with an explicit warning if an AccessFrom/AccessUntil contract period would be cleared. Locked accounts state why instead of faking a broken menu.
- **畫面大字字幕 Caption ZH**：**改角色前白紙黑字預覽 · 清合約日期先警告**
- **英文字幕 Caption EN**：Plain-language preview before saving · Contract-date warning
- **音效／音樂 Sound**：開關切換聲

#### 鏡頭 4 · 01:12–01:34（22 秒）· 動畫字卡／規格示意

- **鏡頭性質／英文 Shot type**：動畫字卡／規格示意 / Motion card / spec illustration
- **畫面與動作 Visual & Camera (ZH)**：非成員隔離與角色登陸規則字卡（安全私隱底線）：左邊引用 T2-1 預定義 Accept 原文『非成員對任何 /families/{f}/* 得 404（不是 403，不洩露存在）』；右邊圖解 role-landing 流程：外部連結分享俾姐姐開啟一個她無權進入嘅家長頁時，系統導向或拒絕到啱權限位置（連去正確落地點而唔係白畫面）。底部再貼一次 roleSees 反監控承諾短句（「我哋根本唔會記錄呢啲」——指姐姐上線時間）。
- **Visual & Camera (English)**：Non-member isolation and role-landing graphic (privacy baseline): left quotes T2-1 pre-defined Accept verbatim — '非成員對任何 /families/{f}/* 得 404（不是 403，不洩露存在）'; right diagrams flow role-landing: a shared link opened by a helper to a parent-only page redirects or denies cleanly back to a permitted landing instead of a blank screen. Bottom reprises the roleSees anti-surveillance promise ('我哋根本唔會記錄呢啲').
  - 鏡頭性質：**規格示意鏡頭（非獨立 Figma 已建全頁，絕不冒認已上線）**
  - Capacitor 實錄（HTTP 200 實測）：`/proto/helper` — https://aimeee.roadlogica.com/mobile/proto/helper
- **旁白 VO（香港廣東話）**：「角色權限唔止係為咗方便，亦係為咗保護屋企。唔係呢個家庭嘅成員，去碰家庭資料連結時 server 回嘅係 404——唔係話『權限不足』咁承認呢個家庭存在，而係當佢唔存在，唔洩露半點線索。一條畀錯咗人嘅連結打開，亦會被角色導向帶返去佢自己應該見嘅地方。」
- **旁白英文對照 VO (English)**：Non-members get a 404 rather than a 403 so the system's response doesn't even reveal the family's existence. And a link opened by the wrong role lands safely in the right place.
- **畫面大字字幕 Caption ZH**：**非成員 404 不洩存在 · 錯連結導向啱角色**
- **英文字幕 Caption EN**：404 for non-members · Role-aware link landing
- **音效／音樂 Sound**：穩重低弦音

#### 鏡頭 5 · 01:34–01:59（25 秒）· 屏幕錄製（Capacitor 實錄）

- **鏡頭性質／英文 Shot type**：屏幕錄製（Capacitor 實錄） / Screen recording (live Capacitor)
- **畫面與動作 Visual & Camera (ZH)**：會員定價透明：錄製現行 /proto/vip 頁面（藍角標），鏡頭來回切換月繳／年繳（手冊記錄四級 Free（API none）／VIP／SVIP／SSVIP）與四區塊權益對照（AI chatbot、教學資源、任務包、全方位親子資料庫）。右邊快速平鋪展示 8 張 Figma 會員卡設計稿縮圖（v1-vip-membership-monthly、v1-vip-membership-yearly、v1-svip-membership-monthly、v1-ssvip-membership-yearly 等四張代表，字幕標『Figma 8 張月年卡 → 現行一頁參數化』），說明為何設計稿畫 8 張但產品係一頁切換。鏡頭特寫現行頁『立即開通』旁邊嘅 simulate／模擬標註（原樣保留入鏡）同 /api/catalogue/membership-plans server 價錢來源字卡。
- **Visual & Camera (English)**：Membership pricing transparency: record live /proto/vip (blue badge), switching monthly/yearly (four tiers per manual Free (API none) / VIP / SVIP / SSVIP) and four benefit comparison blocks (AI chatbot, learning resources, task packs, full parenting library). Right side flashes a 2×2 thumbnail wall of four representative Figma tier cards (v1-vip-membership-monthly, v1-vip-membership-yearly, v1-svip-membership-monthly, v1-ssvip-membership-yearly) labelled 'Figma 8 張月年卡 → 現行一頁參數化 (8 Figma monthly/yearly frames → one parametric page today)'. Close-up keeps the live 'simulate' tag beside purchase visible on camera, with '/api/catalogue/membership-plans' server-source badge.
  - Figma 畫面：**「VIP會員月費」**（圖層名：VIP會員月費 ｜ 英文：Membership Benefits · VIP Monthly） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-vip-membership-monthly.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-vip-membership-monthly.html) · 縮圖 `screen-thumbs/v1-vip-membership-monthly.webp`
  - Figma 畫面：**「VIP会员年費」**（圖層名：VIP会员年費 ｜ 英文：Membership Benefits · VIP Yearly） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-vip-membership-yearly.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-vip-membership-yearly.html) · 縮圖 `screen-thumbs/v1-vip-membership-yearly.webp`
  - Figma 畫面：**「SVIP會員月費」**（圖層名：SVIP會員月費 ｜ 英文：Membership Benefits · SVIP Monthly） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-svip-membership-monthly.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-svip-membership-monthly.html) · 縮圖 `screen-thumbs/v1-svip-membership-monthly.webp`
  - Figma 畫面：**「SSVIP會員年費」**（圖層名：SSVIP會員年費 ｜ 英文：Membership Benefits · SSVIP Yearly） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-ssvip-membership-yearly.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-ssvip-membership-yearly.html) · 縮圖 `screen-thumbs/v1-ssvip-membership-yearly.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/vip` — https://aimeee.roadlogica.com/mobile/proto/vip
- **旁白 VO（香港廣東話）**：「家長最怕買會員嗰種不透明：呢頁寫呢個價，另一頁又寫另一個價。Figma 畫咗八張月卡年卡圖，其實產品應該做一頁參數化切換——價錢同禮品全部由伺服器方案表攞。而且你留意睇，現行頁『立即開通』旁邊寫明係模擬開通，唔會靜靜雞真扣你錢——呢句字我哋拍攝專登留喺鏡頭入面。」
- **旁白英文對照 VO (English)**：Eight Figma tier cards collapse into one parametric page with monthly and yearly toggles, priced by the server's membership-plans API — and the live 'simulate' label stays on camera because it doesn't charge real money.
- **畫面大字字幕 Caption ZH**：**四級月年一頁切換 · 價錢 server 為準 · simulate 唔真扣**
- **英文字幕 Caption EN**：One parametric page · Server prices · Honest simulate tag
- **音效／音樂 Sound**：價錢牌翻轉聲

#### 鏡頭 6 · 01:59–02:21（22 秒）· 實拍＋手機畫面分屏

- **鏡頭性質／英文 Shot type**：實拍＋手機畫面分屏 / Split screen: live action + phone UI
- **畫面與動作 Visual & Camera (ZH)**：會員明細與上限彈窗對照：左邊展示 v1-membership-records（會員紀錄）設計稿與現行頁內紀錄檢視；右邊展示三張會員檔案添加上限彈窗縮圖（v1-profile-limit-standard、v1-profile-limit-vip、v1-profile-limit-ssvip）同 v1-favourites-expired（收藏已失效標籤）／v73-mine-03（家庭報告封面設計稿）小圖。旁白講解三點誠實狀態：買過咩有明細可查；加檔案到上限時直接講明係邊個方案嘅上限（唔好話『系統繁忙』）；已失效收藏直接標『已失效』，家庭報告用 D6 強項觀察標籤唔將小朋友歸類。
- **Visual & Camera (English)**：Records, limits and expired states montage: left v1-membership-records beside the in-page membership records view; right a cluster of three profile-limit dialog thumbnails (v1-profile-limit-standard, v1-profile-limit-vip, v1-profile-limit-ssvip) plus v1-favourites-expired ('已失效' expired label) and v73-mine-03 family-report cover thumbnail. VO explains three honesty points: receipts are traceable; limit dialogs state which plan tier caused the limit; expired favourites are labelled expired and family reports use D6 strength observations, never human-chart types.
  - Figma 畫面：**「會員紀錄」**（圖層名：會員紀錄 ｜ 英文：Membership Records） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-membership-records.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-membership-records.html) · 縮圖 `screen-thumbs/v1-membership-records.webp`
  - Figma 畫面：**「档案数量上限-vip会员」**（圖層名：档案数量上限-vip会员 ｜ 英文：Member Profile Limit · VIP） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-profile-limit-vip.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-profile-limit-vip.html) · 縮圖 `screen-thumbs/v1-profile-limit-vip.webp`
  - Figma 畫面：**「我的收藏-內容失效狀態」**（圖層名：我的收藏-內容失效狀態 ｜ 英文：My Favourites · Expired Content） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-favourites-expired.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-favourites-expired.html) · 縮圖 `screen-thumbs/v1-favourites-expired.webp`
  - Figma 畫面：**「我嘅 03」**（圖層名：我嘅 03 ｜ 英文：My Family Reports A） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v73-mine-03.html) · [原始頁](https://aimeee.roadlogica.com/figma/v73-mine-03.html) · 縮圖 `screen-thumbs/v73-mine-03.webp`
- **旁白 VO（香港廣東話）**：「同埋一連串『誠實小狀態』：已購買嘅紀錄喺會員頁入面查得返；想加多個家庭成員檔案去到上限，彈窗直接話你係邊級方案限制，等你知點決定；收藏咗嘅舊活動落咗架，就標明『已失效』。連家庭報告都只用強項觀察語言，唔將你個仔歸類做某種人類圖型號。」
- **旁白英文對照 VO (English)**：Purchased records stay visible, profile-limit dialogs name the plan tier rather than blaming the network, expired favourites say expired, and family reports use strength observations instead of fixed types.
- **畫面大字字幕 Caption ZH**：**明細可查 · 上限講明方案 · 收藏失效直標**
- **英文字幕 Caption EN**：Clear receipts, limits and expired labels
- **音效／音樂 Sound**：柔和敲擊聲

#### 鏡頭 7 · 02:21–02:46（25 秒）· 屏幕錄製（Capacitor 實錄）

- **鏡頭性質／英文 Shot type**：屏幕錄製（Capacitor 實錄） / Screen recording (live Capacitor)
- **畫面與動作 Visual & Camera (ZH)**：私隱設定實錄：錄製現行 /proto/me/settings/privacy（藍角標 Capacitor 實錄）——呢個係全片最有說服力嘅真頁操作。分兩段操作並用動態標籤疊加：① 撳匯出資料（API kind: "export"）建立資料副本請求 → 下載 JSON 檔（畫面字卡指出程式規則：只有 kind === "export" && hasFile 嘅最新匯出先顯示下載掣，唔好俾個撳咗先發現未生成嘅空掣）。② 刪除／註銷（kind: "delete"）狀態機動畫疊加在頁面上：received（已收到，可以取消）→ verifying（核實中，唔可以取消——鏡頭特寫取消掣喺呢一刻即時收起消失！）→ in_progress（執行中）。旁白解釋本地代碼同畫面都攔住，唔會送無效取消請求。
- **Visual & Camera (English)**：Privacy settings live capture: record live /proto/me/settings/privacy (blue Capacitor badge) — the most convincing real interaction of the episode. Two clear sequences with overlaid state tags. 1) Tap export (kind: "export") to create a data-copy request → download JSON (caption notes rule: only the latest request with kind === "export" && hasFile shows its download button — never a dead button for a file not yet generated). 2) Delete (kind: "delete") state machine overlaid on the page: received (已收到, CAN cancel) → verifying (核實中, CANNOT cancel — close-up as the cancel button disappears from the screen at that exact moment!) → in_progress (執行中). VO explains both UI and local code block invalid cancel calls once verifying starts.
  - Capacitor 實錄（HTTP 200 實測）：`/proto/me/settings/privacy` — https://aimeee.roadlogica.com/mobile/proto/me/settings/privacy
- **旁白 VO（香港廣東話）**：「最後係所有人都有權知嘅嘢：你嘅資料你攞得返、帳戶你刪得甩。喺私隱設定撳匯出，系統準備好 JSON 檔先至出下載掣——唔會俾個掣你撳落去先話未好。撳刪除之後狀態會由『已收到』行去『核實中』：喺可以取消嗰段時間取消掣仲喺度，一入到核實中，取消掣即刻收起——因為後面已經開始執行，唔應該扮到仲取消得。」
- **旁白英文對照 VO (English)**：Data export only shows its download button when the file is ready. Deletion moves from cancellable 'received' into 'verifying' — and the cancel button disappears at that exact moment, matching what the server is doing.
- **畫面大字字幕 Caption ZH**：**匯出準備好先出掣 · 入核實即收起取消掣**
- **英文字幕 Caption EN**：Download when ready · Cancel hidden once verifying
- **音效／音樂 Sound**：明確而清脆嘅狀態切換音

#### 鏡頭 8 · 02:46–03:16（30 秒）· 動畫字卡／規格示意

- **鏡頭性質／英文 Shot type**：動畫字卡／規格示意 / Motion card / spec illustration
- **畫面與動作 Visual & Camera (ZH)**：New Scope M1 琥珀專節（右上琥珀 New Scope 角標＋黃虛線規格示意框）：左右兩張規格卡並排。左卡 T5-4 理財轉介（3 人天 M1 新範圍，對照規格代碼 t5-08）：動畫畫出兩個獨立開關——「marketing 推廣同意」同「referral 轉介同意」分開、預設關閉，下方標 lead 保留 30 日到期。小字框明確註明 13/10 LivingOS 審核實況：當時線上 0 個畫面（fig12 係 404 頁，G-169 冇轉介卡、G-170 延後、cost_plans／cost_facts 空表）——所以本鏡頭係規則與規格示意，唔係已上線頁實錄。右卡 T5-5 請工人姐姐（6 人天 M1 provisional）：規格代碼 t5-09 自註『畫面與流程未有 Figma』——畫出『家庭講需求 → 合作持牌中介配對』箭頭圖，並加粗紅框標 Aimeee 唔以職業介紹所（EA）身分直接營運（Rev E outOfScope）。
- **Visual & Camera (English)**：NEW SCOPE M1 AMBER SECTION (top-right amber 'New Scope' badge plus yellow dashed spec frame): two side-by-side spec cards. Left T5-4 Financial Referral (3 person-days M1 addition; code t5-08): animation draws two independent switches — 'marketing consent' vs 'referral consent' — separate and default OFF, labelled 'lead 保留 30 日到期 (lead expires after 30 days)'. Small box states the 13 Oct LivingOS audit reality: zero live standalone screens at the time (fig12 was a 404 evidence shot, G-169 missing referral card, G-170 deferred, empty cost_plans / cost_facts tables) — this is a rule/spec illustration, not a live capture. Right T5-5 Hire a Helper (6 person-days M1 provisional): t5-09 itself notes screens and flow have no Figma yet — draw arrow 'family states needs → licensed partner agency matches' with a bold red frame stating Aimeee is barred from operating directly as an Employment Agency (EA) under Rev E outOfScope.
  - 鏡頭性質：**規格示意鏡頭（非獨立 Figma 已建全頁，絕不冒認已上線）**
- **旁白 VO（香港廣東話）**：「最後兩樣要戴住 New Scope 眼鏡嚟睇：十月十三號新加入嘅理財轉介同請工人姐姐。理財轉介規矩係推廣同意同轉介同意分開、預設關閉、線索三十日到期，未經同意唔准攞你電話推銷；但十月十三號審核嗰日佢線上連一個畫面都未有。請姐姐就係畫面流程暫定，配對只可以經合作持牌中介，因為合約禁止 Aimeee 自己做職業介紹所。呢兩項用規格卡講方向，唔當現成產品賣」
- **旁白英文對照 VO (English)**：Two modules added on October 13 as New Scope: financial referral requires separate, default-off consent and a 30-day lead expiry, yet had zero standalone screens in the October 13 audit. Helper hiring goes through licensed partner agencies — Aimeee itself is contractually barred from operating as an employment agency.
- **畫面大字字幕 Caption ZH**：**New Scope M1：轉介同意預設關 · 請人只經合作持牌中介**
- **英文字幕 Caption EN**：New Scope: separate opt-in referral consent · Licensed agency matching only
- **音效／音樂 Sound**：沉穩清晰嘅敘述背景音

#### 鏡頭 9 · 03:16–03:42（26 秒）· 實拍＋手機畫面分屏

- **鏡頭性質／英文 Shot type**：實拍＋手機畫面分屏 / Split screen: live action + phone UI
- **畫面與動作 Visual & Camera (ZH)**：全系列大結局 Epilogue（溫馨蒙太奇回顧）：快速回閃系列經典畫面縮圖拼成 4×3 畫面牆（從 249 個 Figma 審核頁挑 12 個代表 slug 縮圖：首頁、姐姐日程、比賽詳情、學校目錄、任務包、產孕記錄、寶寶日誌、三帳本、許願池、獎勵兌換等——HTML 版直接嵌真實 screen-thumbs 圖），鏡頭拉遠見到佢哋連成一個有機嘅家庭網絡圖，中央寫系列名《媽媽嘅時間，全家一齊守》。最後一屏三行大字結語＋三個網站入口提示（畫面底部打出網址文字，後期做可撳連結畀剪接版尾板）：aimeee.roadlogica.com/figma/（審核總覽）、/figma/sitemap.html（全部畫面目錄）、/figma/ux-flows.html（流程圖譜）與 UX 手冊。
- **Visual & Camera (English)**：SERIES FINALE EPILOGUE (warm montage recap): rapid montage of 12 representative screen thumbnails forming a 4×3 grid (HTML version embeds real screen-thumbs images of home, helper schedule, competition detail, schools, task pack, pregnancy, baby log, three ledgers, wishes, reward exchange etc.) — camera pulls back as thumbnails connect into a living family network around the series title 《媽媽嘅時間，全家一齊守》. Final screen shows three bold closing lines and end-board URLs for the edit (text on screen): aimeee.roadlogica.com/figma/, /figma/sitemap.html, /figma/ux-flows.html and the UX manual.
  - Figma 畫面：**「首页」**（圖層名：首页 ｜ 英文：Home · Main） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-home.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-home.html) · 縮圖 `screen-thumbs/v1-home.webp`
  - Figma 畫面：**「姐姐日程 · 01 每週日程」**（圖層名：姐姐日程 · 01 每週日程 ｜ 英文：Helper Schedule · Weekly Overview） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/sis-week-01.html) · [原始頁](https://aimeee.roadlogica.com/figma/sis-week-01.html) · 縮圖 `screen-thumbs/sis-week-01.webp`
  - Figma 畫面：**「比赛详情-報名中」**（圖層名：比赛详情-報名中 ｜ 英文：Competition Detail · Registration Open） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-competition-detail-open.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-competition-detail-open.html) · 縮圖 `screen-thumbs/v1-competition-detail-open.webp`
  - Figma 畫面：**「學校」**（圖層名：學校 ｜ 英文：Schools · Main） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-school.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-school.html) · 縮圖 `screen-thumbs/v1-school.webp`
  - Figma 畫面：**「03 Day 1 · 摸摸我的小臉」**（圖層名：03 Day 1 · 摸摸我的小臉 ｜ 英文：Day 1 · Touch My Face (Multi-state)） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/task-03-day1-face.html) · [原始頁](https://aimeee.roadlogica.com/figma/task-03-day1-face.html) · 縮圖 `screen-thumbs/task-03-day1-face.webp`
  - Figma 畫面：**「孕吐記錄 · 唯一頁面實例」**（圖層名：孕吐記錄 · 唯一頁面實例 ｜ 英文：Morning Sickness / Nausea Log） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/yuer-pregnancy.html) · [原始頁](https://aimeee.roadlogica.com/figma/yuer-pregnancy.html) · 縮圖 `screen-thumbs/yuer-pregnancy.webp`
  - Figma 畫面：**「育嬰首頁 · 成長與個人記錄」**（圖層名：育嬰首頁 · 成長與個人記錄 ｜ 英文：Baby Home · Growth & Personal Log） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/yuer-babyhome.html) · [原始頁](https://aimeee.roadlogica.com/figma/yuer-babyhome.html) · 縮圖 `screen-thumbs/yuer-babyhome.webp`
  - Figma 畫面：**「小銀行 · 每月使錢概覽」**（圖層名：小銀行 · 每月使錢概覽 ｜ 英文：Pocket Bank · Monthly Overview） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/bank-monthly-overview.html) · [原始頁](https://aimeee.roadlogica.com/figma/bank-monthly-overview.html) · 縮圖 `screen-thumbs/bank-monthly-overview.webp`
  - Figma 畫面：**「改善意見 · 大家的意見 · 改善現有功能」**（圖層名：改善意見 · 大家的意見 · 改善現有功能 ｜ 英文：Wishes Board · Improve Existing Tab） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/feedback-list-improve.html) · [原始頁](https://aimeee.roadlogica.com/figma/feedback-list-improve.html) · 縮圖 `screen-thumbs/feedback-list-improve.webp`
  - Figma 畫面：**「獎勵 · 繽紛兌換 · 換到禮物」**（圖層名：獎勵 · 繽紛兌換 · 換到禮物 ｜ 英文：Star Exchange · Gift Redeemed） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/reward-exchange-gift-redeemed.html) · [原始頁](https://aimeee.roadlogica.com/figma/reward-exchange-gift-redeemed.html) · 縮圖 `screen-thumbs/reward-exchange-gift-redeemed.webp`
  - Figma 畫面：**「P09 預約與疫苗」**（圖層名：P09 預約與疫苗 ｜ 英文：P09 Appointments & Vaccines） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/yuer-p09.html) · [原始頁](https://aimeee.roadlogica.com/figma/yuer-p09.html) · 縮圖 `screen-thumbs/yuer-p09.webp`
  - Figma 畫面：**「全部日曆」**（圖層名：全部日曆 ｜ 英文：All Calendars） — [詳情頁](https://aimeee.roadlogica.com/figma/detail/v1-calendar-all.html) · [原始頁](https://aimeee.roadlogica.com/figma/v1-calendar-all.html) · 縮圖 `screen-thumbs/v1-calendar-all.webp`
  - Capacitor 實錄（HTTP 200 實測）：`/proto/home` — https://aimeee.roadlogica.com/mobile/proto/home
- **旁白 VO（香港廣東話）**：「十五集睇落，其實講嘅係同一件事：媽媽嘅時間唔應該靠佢一個人硬撐出嚟，而係靠家人、姐姐、照顧者、商戶同平台喺各自清楚嘅位置，幫得啱手。安全同私隱係底線，省時數字標明係估算，設計意圖同現行功能永遠老實分開。想睇每張畫面同代碼出處，歡迎上嚟我哋嘅審核站同手冊逐張對。」
- **旁白英文對照 VO (English)**：Fifteen feature episodes, one idea: mum's time shouldn't come from her own exhaustion, but from partners, helpers, grandparents, nannies, drivers, vendors and platform teams each doing their clear part — with safety, privacy and honesty at the core.
- **畫面大字字幕 Caption ZH**：**慳媽媽時間靠分工 · 私隱安全係底線 · 界線誠實分明**
- **英文字幕 Caption EN**：Save mum's time through teamwork · Safety & honesty first
- **音效／音樂 Sound**：全系列主題音樂完整再現並溫暖收束

---

<a id="production-appendix"></a>
## 三、拍攝執行附錄 Production Appendix（未來開拍用）

### 3.1 拍攝前三步清單 Pre-shoot Checklist

- [ ] **確認帳號同資料**：只用演示家庭帳號／LivingOS QC 種子帳號（檔案註明開發測試環境用，電話區段 `+852 9000 00xx`）；出鏡畫面唔好露出真人電話、住址、出世紙或孩子真實學校相片——必要時用像素化／遮罩，或事先喺演示檔案換成劇本虛構資料。
- [ ] **三種屏幕來源標示統一**：手機原生實錄 `/mobile/proto/...` 加藍色 `Capacitor` 角標；錄 `/figma/<slug>.html` 或 `detail/` 頁加紫色 `Figma` 角標並標『設計稿對照』；黃色虛線規格示意卡只放 motion 卡並寫明 `規格示意`，唔好用舊頁冒名。
- [ ] **預載畫面與狀態**：劇本每個 slug 已附本站迷你縮圖（`screen-thumbs/<slug>.webp`），導演同剪接師開拍前可以喺 HTML 版劇本頁對住縮圖排鏡頭次序；開拍前逐頁檢查 iframe／圖片已完全載入先開始錄屏，避免截圖有白框或破圖 icon。
- [ ] **字句原樣**：Figma 原文（包括簡體字如 `首页`、`登录A`）同系統原話（例如紅旗字句、衛生署原話）唔喺後期 P 圖改寫；要解釋時用畫面外字幕條補充。
- [ ] **慳時字幕標註**：任何慳時數字同時間統計角標加 `推論估算 · heuristic estimate` 細字，遵守手冊誠實原則。
- [ ] **D11 與 New Scope 紅綠燈**：拍攝場記表單獨列欄檢查：D11（P06 惡露詳細追蹤／P07 母乳庫存容量）只出現在延後說明卡；T5-4／T5-5 全程有 `New Scope` 琥珀角標；`simulate` 會員模擬字樣絕對保留；展覽／ECA Expo 當 Phase 2 泊車註明。
- [ ] **人名與選角檢查**：不要混淆商戶 Connie Yip 與被清走嘅假專家 `Miss Connie`（LISTEN-028）；不要將評審者 Agnes／Edwin／Bernard 標示為『真實用戶』persona（LISTEN-015）；亦注意各 persona 自己嘅家庭成員（Hoiyi 老公 Ken、Karen 老公 Marcus、Agnes 老公 Dennis、Raymond 太太 Winnie），唔好撈亂人名。

### 3.2 建議開拍順序 Suggested Shoot Order

1. **第一批：實錄路線全通嘅現行集數**（EP01 通告、EP02 姐姐雙語、EP06 初生 30 日、EP14 許願池、EP15 私隱與會員）——呢啲大部分鏡頭直接喺現行 `/mobile/proto/...` 錄到，最快出粗剪。
2. **第二批：設計稿對照＋實拍結合集數**（EP03 爸爸、EP04 凌晨發燒、EP07 任務包、EP09 三孩興趣班、EP11 三帳本）——拍演員實拍 B-roll，再用本站審核頁同 Figma 設計稿做左右對照。
3. **第三批：規格意圖同敏感場景集數**（EP05 孕期生產與哀傷、EP08 AI 安全、EP12 升學放榜、EP13 Mei 基層 SEN）——呢啲集數要特別小心旁白同字卡同『規格示意』標籤一致，哀傷／SEN 場景請專業顧問過目文案語氣先開拍。
4. **最後錄 EP00 預告片旁白**：等前面正片粗剪定咗先錄預告片旁白同尾板網址卡，保證預告同正片口徑一致。
