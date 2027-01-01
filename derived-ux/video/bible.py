# -*- coding: utf-8 -*-
"""Series bible for the Aimeee user-story video script series (scripts only)."""

BIBLE = {
    "series_title_zh": "《媽媽嘅時間，全家一齊守》",
    "series_title_en": "Aimeee: Giving Mum Her Time Back",
    "tagline_zh": "Aimeee 唔係叫媽媽再多做一樣功課，而係令老公、姐姐、祖父母、陪月、司機同商戶，各自喺啱嘅位置幫到手。",
    "tagline_en": "Aimeee is not one more chore for mum — it is how partners, helpers, grandparents, nannies, drivers and vendors each take a real share.",
    "logline_zh": "用 15 集正片（對應全部 14 條推導用戶旅程）加 1 條預告片，展示同一個設計主張：將散落喺 WhatsApp、紙本通告、腦入面同手抄簿嘅家庭資訊，變成媽媽睇得明、幫手做得來、商戶接得住嘅共享系統。每集先演「以前點樣消耗媽媽時間」，再演「邊個角色用邊個功能接手」，最後講明現行 App 做到邊、Figma 設計意圖同 Owner 裁決到邊、邊啲屬 New Scope 或 D11 延後。",
    "logline_en": "Fifteen feature episodes spanning all fourteen derived journeys — plus a series trailer — built on one thesis: turning scattered notices, WhatsApp messages and mental load into a shared system mum understands, helpers can act on, and vendors can fulfil. Every episode contrasts the old time-drain with who takes over which step — and honestly labels what is live in Capacitor, designed in Figma, ruled by Owner, parked for Phase 2, or deferred under D11.",
    "format_plan": {
        "episodes_count": 16,
        "trailer": "EP00 系列預告片（由鏡頭秒數實加計算，約 1 分半）— 用 8 個快速對照場景串起全系列主張，適合喺介紹頁頂部或簡報開場播放。",
        "feature_length": "EP01–EP15 共 15 集正片：每集由 8–9 個鏡頭組成，長度由逐個鏡頭秒數實加計算（一般約 2 分 35 秒至 3 分 35 秒），分四輯編排，完整覆蓋手冊全部 14 條推導旅程（j1–j14）與全部 19 條預定義合約故事（T2-1–T5-5）。",
        "chapters": [
            {"id": "ch1", "title_zh": "第一輯：交接與分工 — 媽媽唔使再做唯一傳話人", "title_en": "Chapter 1 · Handoff & Shared Load", "eps": ["ep00", "ep01", "ep02", "ep03"], "desc_zh": "處理通告、姐姐交接、雙語理解、爸爸接手與司機／長者回執，減少 WhatsApp 來回同查問電話。"},
            {"id": "ch2", "title_zh": "第二輯：安全、孕產與成長 — 護理時刻唔賣嘢、唔嚇人", "title_en": "Chapter 2 · Safety, Pregnancy & Growth", "eps": ["ep04", "ep05", "ep06", "ep07", "ep08"], "desc_zh": "凌晨發燒、孕晚期陣痛、初生 30 日、攰透嘅夜晚任務包，加埋 AI 顧問安全分流——安全規則先於 AI、離線可用、D11 未成熟功能誠實延後。"},
            {"id": "ch3", "title_zh": "第三輯：課外、金錢與商戶 — 由報名到核銷一條龍協作", "title_en": "Chapter 3 · Activities, Money & Vendors", "eps": ["ep09", "ep10", "ep11", "ep12"], "desc_zh": "Agnes 三孩撞期、Connie 商戶同掃碼員工同導師內容、三帳本同青少年私隱、升學選校唔操題。"},
            {"id": "ch4", "title_zh": "第四輯：公平、被聽見與數據自主", "title_en": "Chapter 4 · Equity, Voice & Data Autonomy", "eps": ["ep13", "ep14", "ep15"], "desc_zh": "Mei 基層 SEN 家庭、改善意見許願池、會員透明定價與資料匯出／註銷——科技唔應該篩走最需要幫忙嘅家庭。"},
        ],
    },
    "audiences": [
        {"who_zh": "產品、設計、Android／iOS 原生工程團隊", "who_en": "Product, design & native Android/iOS engineers", "why_zh": "對白同旁白全部對應 Figma 畫面名、現行 /proto 路由、LivingOS flows／Story Accept 原文同 Owner D1–D11 裁決，拍攝剪接時知道邊個狀態係真代碼、邊個係設計意圖，唔會把規格示意當成已上線功能。", "why_en": "Every scene maps to named Figma screens, /proto routes, LivingOS flow/Accept canon and Owner D1–D11 rulings so teams see what is live code versus design intent."},
        {"who_zh": "客戶決策者、投資者、機構與學校／商戶合作夥伴", "who_en": "Client stakeholders, partners, schools & merchant organisers", "why_zh": "用香港真實家庭情境講清楚點解 Aimeee 慳到媽媽時間，同時清楚展示商戶點樣減少 no-show、減少對數同自助核銷，同埋 New Scope／Phase 2 嘅商業邊界。", "why_en": "Shows concrete value for families and vendors (fewer no-shows, less reconciliation, self-serve check-in) without overstating commercial scope."},
        {"who_zh": "香港家庭觀眾（媽媽、爸爸、照顧者）與外籍照顧者社群", "who_en": "Hong Kong families and domestic-helper communities", "why_zh": "旁白用自然廣東話（D8：用「你」唔用「您」），Joy 同英文介面場景保留英文對白同英文字幕，令姐姐聽得明、覺得受尊重，唔覺得被監控。", "why_en": "Natural Hong Kong Cantonese narration (D8: 你 not 您) plus authentic English lines for helper Joy and English subtitles."},
    ],
    "language_plan": {
        "vo_primary": "主聲道：香港廣東話旁白（貼近手冊 D8 語氣：親切、白話、用「你」，唔用公文式「您」；醫療同私隱用白話講清楚限制，唔包裝成奇蹟）。",
        "character_vo": "角色對白跟角色真實語言：媽媽／爸爸／祖父母講廣東話；工人姐姐 Joy 講英文（例如 “Seen — I can do it.”／“I have a question about this.”）並配繁中字幕；商戶前線講廣東話夾英文術語（QR、scan）。",
        "subtitles": "每個鏡頭劇本表同時列出 `cap_zh`（畫面大字字幕，≤32 字，適合手機短片安全框）同 `cap_en`（英文字幕）。旁白備 `vo_en` 英文翻譯稿，後期可剪一條全廣東話版同一條全英文／雙語字幕版，唔使重拍。",
        "screen_text": "Figma 畫面內嘅原文（例如 `姐姐日程`、`首页`、`選擇AI`、簡體原文 `一个BB` 或英文 `" + '"My schedule"' + "`）保持原樣出鏡，唔喺後期改字掩飾設計稿現狀。",
    },
    "tone_rules": [
        "先演痛點嘅「時間黑洞」，唔一開頭賣功能：例如 23:05 WhatsApp 長語音、凌晨論壇爬 20 個 post、三個興趣班撞車趕的士。",
        "安全與醫療場景零嚇人手法：唔用血腥、紅色警報音效或虛構死亡統計；照抄系統紅旗字句同衛生署原文（Karen 紅線：唔好嚇人、唔好凌晨推奶粉廣告）。",
        "誠實標示推導估算：所有「慳 X 分鐘／慳幾步」字幕角落必加 `估算 · heuristic` 細字，旁白亦講明係設計估算而非實測調查。",
        "尊重照顧者與弱勢家庭：姐姐唔被監控（無位置追蹤、星期日免打擾）、Mei 攞免費票外觀同付費票一樣（`free and paid tickets look identical`），唔拍成施捨。",
        "小朋友唔被定型：唔講「你個仔係邊種人類圖／MBTI」；D2 禁止兒童定型標籤，報告用強項觀察語言（D6）。",
    ],
    "visual_grammar": {
        "palette": "延續審核站與 Aimeee 視覺：暖米白 `#FAF7F4`、珊瑚橙 `#D9542B`、紫 `#7B4BA6`、薄荷綠 `#0E9255`；字卡背景用 `#FFFDFB`，危險確認色只用 `#C83F55`（D10）。",
        "source_badge_bug": "畫面右上角放細小來源角標（同審核站彩色藥丸一致）：紫色 `Figma`＝設計稿／HTML 重建畫面；藍色 `Capacitor`＝現行 App 實錄；綠色 `LivingOS`＝預定義故事／流程正典；紅色 `Owner/LISTEN`＝Owner 裁決或客戶指示；琥珀 `New Scope`＝合約新範圍；珊瑚 `推導 Est.`＝推論估算。觀眾一眼分辦「畫面從哪來」。",
        "three_screen_sources": [
            "來源 A（藍角標 Capacitor 實錄）：用劇本列明已實測 HTTP 200 嘅 `https://aimeee.roadlogica.com/mobile/proto/...` 連結錄屏。拍前用演示家庭帳號登入，唔好用真人客戶資料。",
            "來源 B（紫角標 Figma 設計稿）：用 `/figma/<slug>.html` 或 `/figma/detail/<slug>.html` 錄製。呢啲係本站審核頁／HTML 重建，代表 Figma 設計方向；字幕標「設計稿對照」，唔好剪接成「已上線功能」。",
            "來源 C（黃色虛線卡 規格示意）：預定義流程（例如離線生產卡某個分支、慳數據模式專頁）未見獨立 Figma 畫面／現行路由時，用動畫線框卡＋旁白文字交代，明寫 `規格示意 · 未獨立出稿`——絕不攞其他頁冒認（參照 ux-flows 同樣規矩）。",
        ],
        "caption_safe_area": "字幕放喺畫面下 18%–26% 位置，避開手機底欄同 Dynamic Island；直向 9:16 主剪版（Reels／Shorts／WhatsApp 分享）＋橫向 16:9 簡報版共用同一套鏡頭表。",
    },
    "hard_boundaries": [
        {"title_zh": "D11 醫療與產後成熟功能延後", "pills": ["owner", "scope"], "text_zh": "Owner 已批准 All A 嘅 D11 明確將 **P06 惡露詳細追蹤** 同 **P07 母乳庫存容量** 延後至後端欄位及醫護文案獲批。拍攝時呢兩項只可以喺「誠實邊界／說明卡」提及延後原因，**絕對唔好當成已推出功能演示**；P07 畫面縮圖只可作設計稿參考展示並加 `D11 延後` 字樣。"},
        {"title_zh": "New Scope M1 暫定範圍：理財轉介 T5-4 同請工人姐姐 T5-5", "pills": ["scope", "owner"], "text_zh": "T5-4（理財轉介，3 人天）同 T5-5（請工人姐姐，6 人天）係 10 月 13 日先加入 Rev E 嘅 M1 新範圍，原稿與端點未齊（`t5-09` 自註畫面與流程未有 Figma、屬 provisional）。T5-4 核心規則係 `lead 保留 30 日到期；marketing 與 referral 同意分離、預設關閉`；合約 `outOfScope` 亦禁止 Aimeee 以職業介紹所（EA）身分直接營運配對——請工人姐姐只能講「由合作持牌中介提供」。另外 **T5-4 喺 13/10 審核時線上 0 畫面**（只見 `cost_plans` 空表同 G-169／G-170 缺口），拍攝必須用規格示意並標 New Scope。"},
        {"title_zh": "Phase 2 泊車與合約外項目", "pills": ["scope"], "text_zh": "Rev E 排除或泊車項目包括：**展覽模組 Exhibition／ECA Expo**（`exhibitor-day` 只可作預定義故事參照，字幕必須標 Phase 2／不在 Rev E）、**首頁 Home 本身嘅合約計價爭議（O-45）**、收藏與相簿、四顧問分流嘅完整收費範圍爭議、Aimeee Club／KOL 工具、DNA／指紋／TQC 夥伴測試（呼應 D2）、Globaleur 以外旅遊夥伴同 App 內旅遊付款、任何財務建議、馬來西亞本地化等。"},
        {"title_zh": "私隱、角色權限與反監控承諾", "pills": ["capacitor", "livingos"], "text_zh": "非成員對家庭資源得 404 唔係 403（T2-1，唔洩露存在）；姐姐只見今日＋聽日／被指派或 `carers` 項目（T2-3），確認用三態而系統承諾「你唔會見到佢幾時上線、幾時打開 Aimeee 或者回覆得幾快」；祖父母只睇到「今日」寶寶日誌（翻舊數據 server 回 403 `baby_log.out_of_scope`）；SEN `Worries` 同 `health` 類加密，姐姐、祖父母、司機睇唔到，永不攞去做課程推薦；EPDS 答案只屬媽媽本人，自傷訊號觸發離線可見危機熱線卡置頂。"},
        {"title_zh": "內容簽核與「唔好假專家」誠實規則", "pills": ["owner", "capacitor"], "text_zh": "T3-2 Accept 明寫「未簽核內容不得出版」，同時註明臨床負責人帳戶當時仍為 placeholder（open risk）——拍攝時字幕用「醫護簽核機制（臨床負責人帳戶待落實）」而唔好吹成「全部已由醫生審批」。`LISTEN-028` 要求移除純設計假專家 `Miss Connie`、保留真實作者；`LISTEN-015` 提醒 Agnes／Edwin／Bernard 係評審者唔係用戶 persona——拍片選角同署名要分清。"},
        {"title_zh": "金錢、收費與會員模擬", "pills": ["capacitor", "owner"], "text_zh": "D3 會員價錢／權益／配額以 server `/api/catalogue/membership-plans` 為準；現行 `/proto/vip` 嘅「立即開通」標明 `simulate` 模擬開通唔真扣錢，拍攝時要出呢個標籤。三帳本（D1）分開：米星積分（比率 provisional、VIP 1.2× 加權、缺貨或餘額不足 409）、獎勵星星（家長確認、未完成唔扣唔比較）、小銀行（2–10 歲記帳本唔係真銀行、儲蓄明確分配非自動）。"},
    ],
}

# Episode roster: authoritative order & chapter grouping; each episode module supplies full scenes.
ROSTER = [
    {"id": "ep00", "num": "00", "chapter": "ch1"},
    {"id": "ep01", "num": "01", "chapter": "ch1"},
    {"id": "ep02", "num": "02", "chapter": "ch1"},
    {"id": "ep03", "num": "03", "chapter": "ch1"},
    {"id": "ep04", "num": "04", "chapter": "ch2"},
    {"id": "ep05", "num": "05", "chapter": "ch2"},
    {"id": "ep06", "num": "06", "chapter": "ch2"},
    {"id": "ep07", "num": "07", "chapter": "ch2"},
    {"id": "ep08", "num": "08", "chapter": "ch2"},
    {"id": "ep09", "num": "09", "chapter": "ch3"},
    {"id": "ep10", "num": "10", "chapter": "ch3"},
    {"id": "ep11", "num": "11", "chapter": "ch3"},
    {"id": "ep12", "num": "12", "chapter": "ch3"},
    {"id": "ep13", "num": "13", "chapter": "ch4"},
    {"id": "ep14", "num": "14", "chapter": "ch4"},
    {"id": "ep15", "num": "15", "chapter": "ch4"},
]
