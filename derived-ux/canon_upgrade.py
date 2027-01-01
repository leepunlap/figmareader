"""Canonical persona/user-story, Capacitor shell, scope and customer-instruction upgrades.

Sources (read from /Users/blee/src/livingos [git pulled, main @3ca1383] and /Users/blee/src/aimeee
[Capacitor shell + docs] on 2027-01-01) are loaded by build.py from analysis/predefined-corpus.json;
this file holds curated persona chapters and editorial mappings onto those pre-defined corpora.
"""

CANON_NEW_PERSONAS = [
    {
        "id": "p2", "num": "02", "name": "孕晚期至初生媽媽（Karen 劉嘉欣原型）", "enName": "Karen Lau · First-time Mum, Pregnancy → Newborn",
        "accent": "lavender", "roleCode": "family_membership.role = 'admin' · mode = 'family' · 育兒階段：懷孕 → 生產 → 寶寶 0–36m",
        "status": "設計 Persona 原型＋現行路由＋部分預定義流程未接畫面",
        "tagline": "Karen 唔想每次有身體變化都只聽到「請諮詢醫生」——佢要知道咩係一般現象、咩要即刻打俾產房，而且凌晨單手抱 BB 都記到數。",
        "enSummary": "Karen Lau (劉嘉欣) is the canonical first-time mum persona from personas.json (karen): 38+ weeks pregnant, secondary-school English teacher, husband Marcus with 5 days' paternity leave and a 28-day confinement nanny booked after discharge. Her pre-defined design demands offline red-flag rules BEFORE AI text, a one-tap offline `我要生喇` labour card (hospital number, Chinese taxi route, bag checklist), and `我哋有變化` — a grief-aware switch that immediately stops pregnancy content, offers and celebration prompts across every family device if a pregnancy ends or a baby enters special care. She also needs opt-in EPDS with crisis-first support and a private postpartum diary.",
        "personaCanonIds": ["karen"], "qcPhones": ["+85290000005", "+85290000006", "+85290000007", "+85290000008"],
        "storyRefsT": ["T2-2", "T5-1"], "storyRefsB": ["3.2", "3.13", "3.4"], "flowIds": ["pregnancy-today", "birth-day", "pregnancy-change", "baby-log", "postpartum-mood", "advisor-safety", "helper-handoff"],
        "background": [
            "預定義 persona `karen`（`docs/design/personas.json`）設定嘅 Karen 31 歲，係中學英文科老師，住將軍澳日出康城，懷孕 38 週放緊產假；預產期設定喺 12 月 18 日（模擬週為 2026 年 12 月 7–13 日，38+3 週 → 分娩 → 回家湊初生 BB）。佢用 Google Pixel 8，平日睇 Baby-Kingdom 論壇同懷孕追蹤 App，產檢行公立母嬰健康院路線加一次 20 週私家超聲波。老公 Marcus（33 歲，IT 工作）得 5 日侍產假，屋企已經預約咗出院後 28 日嘅陪月。",
            "Karen 嘅核心張力好典型：佢做晒功課、上網查晒資料，但越查越唔安心。佢嘅金句（`personas.json` 原文）係：「我想知咩係正常，咩要即刻去醫院——唔好淨係同我講『請諮詢醫生』。」呢句話直接解釋咗 Aimeee 點解堅持用**明確紅旗規則（例如胎動減少、頭痛伴水腫、三個月以下發燒溫度門檻）喺 AI 文字之前彈出**，而唔係俾一句籠統「問醫生」或者叫 AI 即場作一大段安慰說話。",
            "呢個 persona 亦帶出一個一般育兒 App 極少處理、但 Aimeee 預定義流程特別重視嘅真實人生風險：**小產、死胎或者 BB 一出生就要入深切治療／特別護理**。如果媽媽已經遇到呢種打擊，App 仲每日推送「恭喜 BB 今週大過牛油果」或者奶粉廣告，係第二次傷害。所以呢度設計咗 `pregnancy-change`（「我哋有變化」）流程。",
        ],
        "painPoints": [
            "論壇資訊互相矛盾（一個 post 話正常、隔籬個 post 話好危險），凌晨三點睇完更加驚。",
            "刻板回答得一句「請諮詢醫生」，冇講明具體乜嘢症狀要即刻去醫院／打產房電話。",
            "陣痛喺凌晨 02:10 發作時，手機冇訊號或者唔知產房電話、搭的士路線點講、待產包放咗喺邊。",
            "餵奶、換片、黃疸觀察記喺碎紙或者腦入面；陪月同老公記咗，媽媽又要重新問一次。",
            "產後情緒低落好難啟齒——擔心老公或者陪月睇到自己嘅問卷答案會覺得佢「唔稱職」。",
            "萬一胎死腹中或者流產，App 繼續推孕期里程碑、買嬰兒用品優惠同「分享 BB 成長」提醒，造成持續創傷。",
        ],
        "stories": [
            "身為 38 週第一次懷孕嘅老師媽媽，我希望新出現嘅身體症狀喺 App 入面即刻有清楚界線（正常觀察定即刻聯絡產科），以便我唔使凌晨喺論壇爬幾十個 post。",
            "身為凌晨開始陣痛嘅產婦，我希望喺冇訊號嗰一刻撳一個掣就見到產房電話、中文講俾司機聽嘅路線同待產文件清單，以便我出門唔使慌亂執嘢。",
            "身為剛生完、每兩三個鐘餵一次奶嘅媽媽，我希望單手喺黑麻麻房間撳一撳「同上次一樣」就記到奶量，而且 Marcus 同陪月寫嘅紀錄我醒返就睇到，以便我唯一嘅清醒時間用嚟抱 BB。",
            "身為產後有情緒困擾嘅媽媽，我希望 EPDS 問卷係我自願做、只有我睇到答案，而且一答到自傷選項即刻彈出真人支援熱線，以便我敢面對自己唔好嘅狀態。",
            "身為不幸失去寶寶或 BB 要留院特殊護理嘅媽媽，我希望 App 即刻停止所有孕期推送、購物優惠同里程碑慶祝，並由我自己決定保留定刪除紀錄，以便呢段最難挨嘅日子唔再被機器提醒傷害。",
        ],
        "ux": [
            {
                "title": "紅旗規則跑喺 AI 生成之前，離線都彈得出（karen 設計含義第 1 條）",
                "body": "`personas.json` 對 Karen 嘅第一條設計含義寫明：`Red-flag rules (reduced movements; swelling with headache) run before any AI text and work offline`。即係話當媽媽喺對話或症狀頁提到胎動減少／停止，或者頭痛伴隨水腫等子癇前症相關警號時，系統**先**顯示本地已審核嘅紅旗行動卡（打產房電話／去急症／999），而唔係等模型答完先加一行細字免責聲明。同樣地，`flows.json` 入面 `advisor-safety` 嘅目標係「Put safety first, then practical help and a real referral — without diagnosing or alarming」。呢條紅旗離線原則亦同我哋在 Capacitor `baby.json` 見到嘅真實字串互相印證（例如三個月以下 BB 腋溫 >37.3°C／耳溫 >38°C 立即求醫）。",
                "routes": ["/proto/parenting/kicks", "/proto/parenting/checkin", "/proto/chat"],
                "figma": ["yuer-p04", "yuer-p03", "lion-11"],
            },
            {
                "title": "`我要生喇` 一撳生產卡（flow `birth-day` 預定義流程）",
                "body": "預定義流程 `birth-day` 由 38+6 週凌晨 02:10 陣痛觸發，目標（goal 原文）：`Everything needed in one place, working without signal: the hospital number, the route, the bag checklist and who to tell`。流程順序係：週數早啲喺 `/proto/parenting/prep` 設定好醫院、路線、待產包清單、文件同緊急聯絡人 → 臨產時有宮縮計時（宮縮間隔觀察）→ 撳「我要生喇」一張卡集齊產房電話、**中文寫好俾的士司機睇嘅路線**、待產包同文件清單、一撳發出俾老公／家人嘅通知（設計含義第 2 條）→ 生產階段 `Pushes pause`（全家推播停一停，唔喺產房外轟炸媽媽）→ 出世後爸爸或媽媽撳「寶寶出世喇」進入階段轉換 → 爸爸接手「BB 出世後要辦嘅事」核對出世紙（Karen routines 標明出生登記時限為 42 日）同健康院登記。",
                "routes": ["/proto/parenting/prep", "/proto/parenting/todo", "/proto/me/documents", "/proto/parenting"],
                "figma": ["yuer-p01", "yuer-p06", "yuer-p07"],
            },
            {
                "title": "「我哋有變化」哀傷與特殊護理保護開關（flow `pregnancy-change` 預定義流程）",
                "body": "呢個係成份預定義 UX 入面最體貼嘅設計之一（`flows.json` id `pregnancy-change`，title `「我哋有變化」: when a pregnancy ends or a baby needs special care`）。入口放喺育兒或設定入面（設計容許 Karen 自己撳，**亦容許 Marcus 幫佢撳**——因為媽媽嗰刻可能連電話都拎唔起；規格註明 `Either parent can trigger it`），並且同「寶寶出世喇」分得好開、要確認防誤觸，文案須經醫護簽核。確認後發生四件事：① **即時停止**——喺所有家庭成員裝置上同步停止孕期內容、每週推送、嬰兒用品優惠、里程碑慶祝同分享提示（原子式一齊停，唔會媽媽停咗但老公電話仲彈出賀卡）；② **支援**——顯示醫院及母嬰健康院後續跟進、哀傷輔導與圍產期情緒支援同 **18111** 熱線（電話號碼離線預先 cache，頁面**冇任何東西買**）；③ **之後由用戶決定**——選擇暫停（pause）、私下保留回憶紀錄（keep memories privately）或者刪除懷孕檔案；④ **刪除必確認、唔會無聲復活**——冇確認唔會刪資料，佢未要求之前相關提示唔會自己彈返出嚟；離線時亦可觸發，同步後生效。",
                "routes": ["/proto/parenting", "/proto/me/settings/privacy"],
                "figma": [],
                "specNote": "預定義流程規格註明畫面設計路徑 `/pregnancy/changes`（舊流程命名空間，未見於現行 169 條 /proto 路由清單）且 flow step 附註「Not exercised in any simulated week」。手冊將其列為預定義設計意圖／待實作核實項，唔當成已上線功能。",
            },
            {
                "title": "夜奶一隻手記錄、陪月同老公共同補位（T5-1 與現行共享日誌）",
                "body": "`baby-log` 預定義流程目標：`A log in two taps, in the dark, shared with everyone on the night shift, with gentle patterns rather than judgement`（兩撳記低、黑黑暗暗用到、夜班所有人共享、溫和規律唔評判）。現行 Capacitor 對應 `/proto/parenting/baby-log`（`TILES = feed/sleep/nappy/growth`）、姐姐 `/proto/helper/log` 8 類快速紀錄同陪月 `/proto/nanny` 紀錄全部寫入同一套 server `baby-logs`。`Karen` 設計含義第 3 條同現行 `babyLogs.ts` 完全吻合：`Marcus 和陪月以佢哋自己嘅名記錄`（server 強制寫入登入者名，冇人可以代簽名）、`night theme`（夜晚模式）、`同上次一樣` 一撳複製。Karen 入唔到訊號嘅診所地庫，紀錄照樣入離線隊列記低撳掣嗰刻 `startedAt`。",
                "routes": ["/proto/parenting/baby-log", "/proto/helper/log", "/proto/nanny"],
                "figma": ["yuer-babyhome", "sis-child-records"],
            },
            {
                "title": "自願 EPDS 同「今日屋企氣氛」私人情緒記錄：兩個層次分清楚",
                "body": "Karen 設計含義第 5 條：`Opt-in EPDS check-ins with the crisis card on any self-harm answer; the MCHC stays the main route`（自願性做 EPDS 產後抑鬱量表，只要有一條自傷相關答案觸及風險即彈危機支援卡，而母嬰健康院 MCHC 仍係主要醫療跟進路徑）。呢個同日常首頁嘅輕量心情打氣係兩回事：`3.13 Mood Check-in` 預定義日常「今日屋企氣氛係？」三選項係 `充滿能量／平靜安穩／有點緊繃`，標明 `只有你自己睇到`、唔會顯示俾其他成員或青少年嘅家長、保留期 **12 個月**；而懷孕版 5 情緒選擇器（愉快／平靜／疲倦／焦慮／低落）係孕期 quick-track 入口。三種設計層次目的各異：日常氣氛快記唔做診斷、孕期情緒關注身體狀態、EPDS 先做標準化臨床風險篩查。",
                "routes": ["/proto/parenting/mood", "/proto/parenting/checkin", "/proto/parenting/mum-log"],
                "figma": ["yuer-pregnancy"],
            },
        ],
        "timeSaved": [
            "紅旗界線直接寫清楚：比起 Karen 原本「論壇爬 20 個 post 再 PM 人問」慳返凌晨寶貴嘅 20–40 分鐘恐慌搜尋（推論估算），同時避免延誤真正需要即刻入院嘅情況。",
            "`我要生喇` 卡將產房電話、中文的士路線同待產文件放埋同一張離線卡：陣痛緊嗰 10 分鐘唔使全家分工翻 WhatsApp 搵地址，亦慳返忘帶文件白行一趟醫院嘅幾個鐘。",
            "`同上次一樣` ＋ 共享夜班日誌：Karen 凌晨唔使開燈打字，Marcus 同陪月記低嘅奶量同換片時間媽媽一睜眼就睇到，換更交接近乎零口頭對數。",
            "媽媽日誌（`mum-log`）只限本人可見：慳返因為擔心被家人睇見而壓抑紀錄、或者另開記事本 App 分散記錄嘅麻煩。",
        ],
        "howOthersHelp": [
            "老公 Marcus：佢有 5 日侍產假（之後要返 IT 工），可以預早幫手喺 `/proto/parenting/prep` 核對待產包、揸車路線圖預先設定入生產卡、產後幫手記樽餵／泵奶同「BB 出世後要辦嘅事」（Karen 流程明寫 Marcus 負責睇出世紙手續）；緊急或哀傷情況下佢亦有權觸發 `我哋有變化` 保護開關。",
            "陪月（陳姐／芳姐原型）：出院後 28 日喺 `/proto/nanny` 零底欄介面單手記錄 BB 餵食、瞓覺、體溫同媽媽照顧要點；紅旗卡離線預載＋44×44 朗讀圓碟令佢凌晨一手抱 BB 都聽到安全步驟。",
            "工人姐姐（若家庭之後請姐姐）：接手共享 baby-logs 同一條時間線，英文介面讓佢無縫銜接陪月離開後嘅照顧規律。",
            "母嬰健康院 MCHC 與公共支援網：設計明確定位 MCHC 為主要醫療路徑，App 只做協調、記錄同資訊轉介（免費母乳支援路徑先行、衛生署熱線），唔同公立醫療搶角色。",
        ],
        "boundaries": [
            "`mum-log`（媽媽日誌）同 EPDS 作答只限作答／記錄者本人可讀——`personas.json` 紅線明寫「Her health records shared with anyone outside the family」係 Karen 嘅禁忌，而代碼規則更嚴：連家庭之內嘅老公（`co_parent`）都收唔到 `mum-log` 嘅行。",
            "預定義合約故事 T5-1 `Accept` 寫明：`health` 類資料加密儲存、**私密內容永不進入 advisor AI 嘅上下文（context）**、並且該稿寫有 `helper 只見自己填過的`。注意呢個 `helper 只見自己填過的` 同現行共享日誌設計意圖（所有持 `baby_log.read` 嘅照顧者睇到全日紀錄以防重複餵藥）存在版本差異——本手冊喺後面「來源張力」明確列出，建議 Owner 確認最終權限細節；無論邊種版本，health 類加密同非授權者拒絕（祖父母只限今日）係一致底線。",
            "D11 延後範圍同樣適用於 Karen：Figma 嘅 P06 惡露詳細追蹤（`yuer-p06`）同 P07 母乳冷藏庫存 mL 容量管理（`yuer-p07`）因後端模型及醫護文案未齊，owner 已裁決延後，唔好當成現行功能向產婦推廣。",
            "孕期資料商業紅線：任何配方奶粉、奶瓶或嬰兒產品推銷都唔可以出現喺寶寶護理或產婦身體不適畫面（D5／Karen 設計含義第 7 條）。",
        ],
        "screenshots": [
            {"file": "parenting-vomit.png", "caption": "孕吐／孕期記錄介面結構參考（只呈現次數事實、唔做正常與否判斷；本地假資料參考原型）"},
            {"file": "sis-child-records.png", "caption": "共享寶寶日誌紀錄視圖：夜奶同用藥時間線多人同步（本地假資料參考原型）"},
        ],
    },
    {
        "id": "p3", "num": "03", "name": "三孩高密度課外活動媽媽（Agnes 何雅詩原型）", "enName": "Agnes Ho · Enrichment-heavy Mum of Three",
        "accent": "coral", "roleCode": "family_membership.role = 'admin' · mode = 'family' · 多子女檔案與活動負荷管理",
        "status": "設計 Persona 原型＋現行比賽／課程／日曆路由（負荷監測後端有、手機畫面未見獨立路由）",
        "tagline": "三個仔女、十一個興趣班，佢要嘅唔係更多推薦，而係一眼睇晒邊個幾點喺邊度、唔撞車、一次過報完名，同埋有人提佢唔好俾仔女太攰。",
        "enSummary": "Agnes Ho (何雅詩) in personas.json (`agnes`) is a fictional design persona (distinct from the human reviewer Agnes): 40, former lawyer, full-time mum of three in Kowloon Tong (P1 net 41; Chloe 10, Ethan 7, Mia 4), husband Dennis travelling weekly, Indonesian helper Siti, weekend driver, household income >HK$250k. Her canonical flows centre on multi-child clash detection, one-checkout multi-entry competition registration with age/event-date eligibility, transparent course comparisons (credentials, class size, trials, refund rules), weekly load monitoring with free-play protection, and certificates flowing into school portfolios. Expo/exhibition parts of her story belong to Phase 2 scope, not Rev E.",
        "personaCanonIds": ["agnes"], "qcPhones": ["+85290000009", "+85290000010", "+85290000011", "+85290000012"],
        "storyRefsT": ["T4-1", "T4-2", "T2-3"], "storyRefsB": ["3.3", "3.5", "3.9", "3.10", "3.2"], "flowIds": ["competition-register", "course-enrol", "weekend-ai", "typhoon-morning", "travel-plan", "exhibition-day"],
        "background": [
            "預定義 persona `agnes`（`personas.json`）係一位 40 歲前律師、全職照顧三個仔女嘅媽媽，住九龍塘（校網 41）：Chloe 10 歲讀直資小學 P5（下年要報中學）、Ethan 7 歲 P2（游水同機械人）、Mia 4 歲 K2（芭蕾舞同畫畫）。老公 Dennis（43 歲金融業）平均每月出差一個星期；屋企有做咗三年嘅印尼姐姐 Siti（對應 LivingOS 何家測試人物 Siti）同周末司機；家庭月入 >HK$250k，用 iPhone 16 Pro 同 iPad，習慣信用卡同 Apple Pay。",
            "佢嘅一句話（原文）：「三個仔女，十一個興趣班，我要一眼睇晒邊個幾點喺邊度。」佢將家庭當項目管，最嬲嘅係撞期（double booking）、課程貨不對辦、因為截止日散落 WhatsApp 而錯過比賽報名。但同時佢心底有個矛盾：**佢好有效率咁排滿晒仔女嘅時間表，私下卻擔心自己過度安排咗佢哋（quietly worried she is over-scheduling them）**。呢個心理矛盾直接推動咗 `負荷監測`（Load Management）同「自由玩」保護區嘅設計。",
            "先講清楚兩個範圍與命名事實：第一，`personas.json` 嘅 `agnes` 係**虛構設計角色**，同真人評審 Agnes 同 LivingOS 測試帳號何家 Agnes（電話 `+852 9000 0009`）要分開理解；第二，佢 `modules` 清單入面有 `Exhibition`（ECA 展會），但展覽模組已被排除喺 Rev E 報價之外（屬 Phase 2／待書面同意範圍），而課程、比賽、活動、日曆、旅遊合作對接等先係 Rev E 或現行 `/proto` 範圍——手冊下面會分開標明。",
        ],
        "painPoints": [
            "十一個興趣班散落喺九龍塘、尖沙咀、北角唔同場館，三個細路嘅時間表靠腦記一定撞車。",
            "每個機構比賽報名表格式都唔同，三個仔女逐一報要重複填十幾次；仲要驗證小朋友喺「比賽當日」嘅年齡資格（唔係報名當日幾歲！）。",
            "揀課程時難得真實比較師資、師生比例、試堂安排同退費規則，海報只會寫「名師授課」。",
            "比賽報名最怕付款嗰一刻名額俾人搶晒：如果扣咗錢先話冇位，追退款追到心累（預定義 T4-1 專門針對呢個風險）。",
            "Dennis 出差嗰個星期，Siti 同周末司機要睇到接送安排同票券，但唔應該見到家庭卡數同訂單金額。",
            "Chloe 升中需要作品集（portfolio），獎狀同證書散落各處；同時又怕操得佢太緊缺咗自由玩時間。",
        ],
        "stories": [
            "身為三個仔女有十一個興趣班嘅媽媽，我希望喺同一個家庭日曆用顏色分小朋友、圖示分類型，並且自動標出撞期（連車程時間），以便我安排新班之前就知道趕唔趕得切。",
            "身為一次過幫三個仔女報比賽嘅媽媽，我希望一次結帳報晒所有項目、系統按比賽當日年齡驗證參賽資格，而且收錢時再核實名額（搶唔到自動全退），以便我唔使逐個報又唔會被錯扣錢。",
            "身為要幫 Chloe 準備升中作品集嘅媽媽，我希望比賽證書領取後自動連結到小朋友成長檔案同升學作品集，並且保留課程比較嘅師資與退費資料，以便我報升中學嗰陣直接匯出而唔使掃返成堆實體獎狀。",
            "身為擔心仔女排得太密嘅媽媽，我希望 App 顯示每週課堂負荷同留空嘅「自由玩」時段，提醒超過建議上限，以便我有數據提醒自己唔好報多咗。",
            "身為老公經常出差嘅媽媽，我希望 Siti 同司機喺佢哋自己介面見到指派嘅接送同門票，但睇唔到付款金額，以便我放心分工而唔使分享支付密碼。",
        ],
        "ux": [
            {
                "title": "日曆撞車偵測連車程時間：預定義 3.3 嘅完整規格",
                "body": "`livingos` 預定義用戶故事 `3.3` 寫得非常具體：日程項目有類型（`event/class/pickup/deadline/todo/appointment`）、地點欄位包含**場館名、地址、港鐵出口同步行分鐘數（MTR exit / walk minutes）**、負責人（`owner member`，空值明確顯示 `「冇人負責」` 而唔係以為有人做緊）。撞車偵測（Clash Detection）檢查同一個小朋友或同一個負責人，**並且計入兩個場館之間嘅交通時間**；容許家長 override（手動確認保留），但兩個項目會雙雙標記為衝突（both marked as conflicting），唔會當冇事發生。`AGNES` 設計含義第 1 條補充視覺規則：`colour = child and icon = type, with conflicts flagged`。步驟層面仲有 `CarerCanTick`：家長專屬步驟（簽名 sign、付款 pay、同意書 consent）預設關閉照顧者剔完成權限——呢個解釋咗點解姐姐可以剔「準備手工材料」但唔應該代簽回條或代付款！（預定義規格標記；現行 `/proto/calendar` 重複規則 Rrule client payload 缺口見 PO-030 說明。）",
                "routes": ["/proto/calendar", "/proto/calendar/itinerary", "/proto/calendar/inbox"],
                "figma": ["v1-calendar-all", "v1-calendar-custom", "v1-calendar-detail-custom"],
            },
            {
                "title": "一次結帳報多項、比賽當日資格同「收款重查名額」（T4-1 合約故事）",
                "body": "預定義合約故事 `T4-1 由發現到報名` 嘅 `Accept` 條款係一整套防爭議機制：落單時位保留 **10 分鐘**；**收款時重查名額（re-check capacity at payment capture）**，如果因為並發搶購導致「扣款請求時已經額滿」，系統提供**自動全額退款路徑**；提交用 `Idempotency-Key` 防重複訂單；超過購買上限報 `order.too_many`（後端亦定義 `item_full`／`item_closed`／`ineligible` 年齡不符等明確錯誤碼）。`AGNES` 設計含義補充「一次 checkout 報多個參賽者，並按 event date 年齡檢查資格」。現行 Capacitor 對應 `/proto/matches/[id]/enroll` 同 `/proto/play/[id]/enroll` 重用孩子檔案＋`明細` 費用彈窗＋每位參賽者獨立票券，付款商業層面目前仍係示範 provider（見 Capacitor 商業邊界節）。",
                "routes": ["/proto/matches", "/proto/matches/[id]", "/proto/matches/[id]/enroll", "/proto/play/[id]/enroll", "/proto/matches/orders/[id]"],
                "figma": ["v1-competition-detail-open", "v73-competition2-03", "v1-order-normal"],
            },
            {
                "title": "課程比較同機構可信度標示：幫佢揀「值得報」嘅班",
                "body": "Agnes 嘅 JTBD 要求比較課程時睇到**師資資格、班級人數／師生比、試堂與補堂政策、真實評價同退費條款**。後端規格 `4.3 Course Detail` 列出嘅課程資料欄位正正對應呢啲：師資（teaching staff qualifications）、師生比例（class size and teacher-student ratio）、試堂／補堂政策（trial and makeup policies）、refund policy、EDB registration status、SCRC 狀態、SEN support availability、預期完成程度（Expected proficiency）同每堂／全程費用。機構目錄（`4.2`）只列出「已驗證機構＋最少一個已上架 listing」——未驗證機構直接回 404（保護申請中狀態私隱），並顯示 `Aimeee verified`、教育局註冊、社團註冊 SCRC 狀態（超過一年或冇資料時明確標示 `「未確認」` 而唔係假裝已認證）。現行路由亦有 `/proto/courses/compare` 課程比較同 `/proto/schools/compare` 學校比較（已核實在 169 條路由中）。",
                "routes": ["/proto/courses", "/proto/courses/course/[id]", "/proto/courses/org/[id]", "/proto/courses/compare"],
                "figma": ["v1-play-activity-detail", "lion-06", "lion-01"],
            },
            {
                "title": "負荷監測（負荷監測）與自由玩保護區：對沖過度安排焦慮（預定義 3.10）",
                "body": "Agnes 最獨特嘅心理需要就喺呢度。預定義 `3.10 Load Management（負荷監測）` 包含：① **自由玩區塊（Free Play Blocks）**——按星期幾設定唔可以被課程佔用嘅無結構玩耍時間（支援過夜時段），同一區塊更新會延長結束時間；② **負荷上限檢查**——`MaxClassHoursWeek`（每週最高課堂時數）、`MaxClassesSaturday`（星期六最多幾堂）、`MaxCompetitionsTerm`（每學期最多比賽數，**預設 3 個**），連同睡眠下限（AASM 年齡睡眠範圍 6–16 小時）、就寢／起床時間同必須留空嘅午睡窗口（`NapStarts/NapEnds`）；③ 系統喺觀察滿兩週後先提出建議（`ProposedByApp after 2 weeks`），並且**必須家長確認（`ConfirmedAt`）先算生效**。呢個係 D6「不製造家長焦慮」原則嘅正面體現：連一個好勝、有效率嘅媽媽，系統都保護佢有權「少報一個班」。誠實標示實作狀態：後端已有 `Families/Load/FreePlay/Create|Index|Delete` 端點，但喺現行 169 條 `/proto` 路由中未見獨立負荷監測頁路由（LivingOS 12 月 13 日審核亦將負荷表列為「冇畫面叫」），屬預定義規格已備後端、手機畫面待接入項目。",
                "routes": ["/proto/calendar", "/proto/home"],
                "figma": [],
            },
            {
                "title": "證書自動入成長檔案＋升學作品集 Portfolios（3.5 與 3.2）",
                "body": "預定義 `3.5` 證書規則寫明 `Claim certificates (files to child's growth file)`——領取證書時歸檔到小朋友嘅成長檔案；`3.2` 進一步定義升學用 **Portfolios** 分類：`P1 DSS/private`、`S1 DP`（直資中學派位）、`JUPAS OEA`（其他學習經歷）同 `other`，每個作品集設定包含上限（max items），放入證書或學習故事（learning stories）並支援匯出。現行 Capacitor 已有 `/proto/matches/mine/certs` 與 `/certs/[id]`（`已發放／待領取`、`領取證書` 與 `保存證書` 分開、未上傳圖像時誠實佔位——注意 LivingOS 12 月 13 日審核曾發現當時證書圖係 Aimeee 生成 placeholder 而要求修正，現行代碼規則明確改為主辦方原圖＋誠實佔位，呢個係審核推動改善嘅實例！）。",
                "routes": ["/proto/matches/mine/certs", "/proto/matches/mine/certs/[id]", "/proto/admissions"],
                "figma": ["v1-my-competition-certificate", "v1-my-competition-certificate-claimed", "v1-my-competition-certificate-pending"],
            },
            {
                "title": "Dennis 出差一週時嘅助手分工（Siti 同司機）",
                "body": "Agnes 設定入面 Siti 係印尼姐姐（同 LivingOS 何家 `Siti` `9000 0011` 對應），姐姐同司機喺 Agnes 家庭可以睇到接送同課堂並出示票券，但 `AGNES` 設計含義明確劃線：`Siti can show vouchers and see pick-ups without seeing payments`——同我哋喺 `RolePermissions` 驗證到嘅 `orders.read ○ vouchers shared with her`（只見分享俾佢嘅票）完全一致。當老公 Dennis 出差時，所有接送改動透過共享日曆同 `Talk` 直接到達 Siti，唔使 Agnes 一邊開會一邊當傳呼機。",
                "routes": ["/proto/helper", "/proto/helper/vouchers", "/proto/calendar/helper", "/proto/driver"],
                "figma": ["sis-week-01", "sis-child-records"],
            },
        ],
        "timeSaved": [
            "撞車連車程預警：喺報班階段就擋住「下學由九龍塘趕去尖沙咀 30 分鐘趕唔切」嘅失誤，慳返家長每週在車廂同的士之間奔走救火嘅幾個鐘（推論估算每次避免一場撞期至少慳 1–2 小時混亂）。",
            "多孩一次結帳＋檔案重用＋收款名額重查：三個細路報三項比賽由 3 份長表格縮成一次購物車流程；萬一滿額自動全額退款機制慳返家長打去商戶追錢、寫退款申請嘅 30–60 分鐘行政時間。",
            "課程比較欄位結構化（師資、班額、試堂、退費、EDB／SCRC）：唔使逐間機構 WhatsApp 問「師生比例幾多」「可唔可以試堂」，一次比較頁睇晒（推論估算每比較三間中心慳 30–60 分鐘查詢時間）。",
            "證書入成長檔案＋分類作品集：Chloe 下年交直資中學 OEA／Portfolio 時唔使由零掃描十幾張證書，篩選已存證書即可匯出。",
            "Siti／司機權限正好啱用：佢哋自己出示票券、確認接送，Dennis 出差嗰週 Agnes 唔使額外請假湊數。",
        ],
        "howOthersHelp": [
            "老公 Dennis：返到屋企喺共享日曆見到自己負責嘅項目（負責人欄不為空）；佢亦可以喺 `/proto/matches` 幫手揀比賽或喺 `courses/compare` 出意見——兩公婆睇同一份課程比較資料，減少「你點解又報多個班」嘅爭拗。",
            "姐姐 Siti：接手平日接送同出示門票，喺英文介面確認 `seen`；如果星期六撞期其中一個細路要姐姐帶、另一個要媽媽帶，日曆負責人欄寫清楚兩個負責人各自嘅路線。",
            "司機同周末幫手：周末多點接送由指派項目驅動（司機見到 `calendarAssigned`），唔需要知家庭課程使費。",
            "商戶 Connie（或機構）：提供真實班額、試堂、退費同師資欄位，以及按比賽當日年齡組別嘅資格規則——商戶資料越完整，Agnes 呢類高決策力客戶越敢一次報多班（同時 D5 要求唔好用硬性推銷促銷訊息轟炸佢）。",
        ],
        "boundaries": [
            "兒童 SEN／健康／擔心紀錄唔開放俾姐姐或司機；課程／活動推薦唔應該用 SEN 紀錄做定向廣告（預定義 `3.2` 明寫 `SEN Notes never used for recommendations`）。",
            "負荷監測嘅建議（`ProposedByApp`）唔會自動改寫家長日程——必須家長 `ConfirmedAt` 先確認；同樣地，撞車 override 由家長做主但保留衝突標記，系統唔會靜靜雞隱瞞。",
            "展覽（Exhibition／ECA Expo）相關展會行程、搶優惠、遙距排隊同展商 leads 工具屬 **Phase 2／Rev E 排除範圍**（`phase-2.md` 與 `nav-unreachable.json` 註明 `expo` 係 deferred 而非缺陷），唔應當成 M1 已交付承諾寫入商戶合約交付清單。",
            "家人資料唔可以未經同意賣俾保險或財務機構（同 Hoiyi 紅線一致；Agnes 家庭收入高，廣告或轉介推送亦受 D5 場景限制同明確同意約束）。",
        ],
        "screenshots": [
            {"file": "courses-central-western.png", "caption": "課程目錄與地區篩選（本地假資料參考原型；對照課程比較與地區代碼規則）"},
            {"file": "wishes-board-rows.png", "caption": "社群列表與排序結構參考（本地假資料參考原型）"},
        ],
    },
    {
        "id": "p4", "num": "04", "name": "基層單親 SEN 媽媽（Mei 黃美玲 · Foundation 公益原型）", "enName": "Mei Wong · Grassroots Single Mum with an SEN Child",
        "accent": "green", "roleCode": "family_membership.role = 'admin' · mode = 'family' · 低數據／舊機／免安裝公益情境（Lite mode）",
        "status": "設計 Persona 原型＋預定義流程（部分後端 API 已存在、專屬手機畫面未接入 /proto）",
        "tagline": "佢最想要免費嘅資源，但唔想被當成乞人；手機得 64GB 差唔多滿、5GB 預付數據每月第 20 日就用晒——產品如果唔為呢啲現實設計，佢根本就入唔嚟。",
        "enSummary": "Mei Wong (黃美玲) is the Foundation / grassroots pre-defined persona (`mei`): 34, single mum raising Hei (8, P3, ADHD and dyslexia) in a 100 sq ft Sham Shui Po subdivided flat on ≈HK$15k/month plus Working Family Allowance, working a supermarket shift rota plus 3 evening cleaning shifts while a neighbour watches Hei. Her Galaxy A05 has 64GB (almost full) and a prepaid 5GB plan that runs out around day 20. Her canonical design demands anti-stigma presentation (free and paid tickets look identical, no charity labels), Lite mode (Wi-Fi-only downloads, storage cleanup, SMS ticket/reminder fallbacks), install-free Foundation event registration by QR/short link, `我有啲擔心` SEN signposting (SENCO, assessment, NGOs — never labels, scores or tuition ads), read-aloud/Cantonese voice input for long school letters, and non-streak 3-minute task-pack versions.",
        "personaCanonIds": ["mei"], "qcPhones": ["+85290000017", "+85290000018"],
        "storyRefsT": ["T2-5", "T2-6", "T2-2", "T3-2"], "storyRefsB": ["3.2", "3.7", "3.8", "4.1"], "flowIds": ["foundation-event", "lite-mode", "worry-to-support", "notice-to-calendar", "typhoon-morning", "task-pack", "advisor-safety"],
        "background": [
            "喺七個預定義 persona 入面，Mei 係唯一代表基層／公益（`Foundation · grassroots single mum with an SEN child`）嘅角色。佢 34 歲，單親住深水埗 **100 平方呎劏房**，獨力湊讀資助小學 P3 嘅仔仔 Hei（8 歲，有 ADHD 專注力失調同 dyslexia 讀寫障礙，校內支援）。佢白天做超市收銀（輪班制 08:30–16:30），星期一、三、五晚上 20:00–23:00 仲要做寫字樓清潔賺多份收入——嗰三晚 Hei 暫時交俾鄰居照顧。佢月入約 HK$15,000 加工資補貼（Working Family Allowance）；住天水圍嘅媽媽間中周末幫手。",
            "Mei 嘅科技裝備同一般中產家庭設想完全唔同：佢用 **Samsung Galaxy A05（64GB 儲存差唔多滿）**，用 **預付卡每月 5GB 數據，大約第 20 日就用晒**，屋企共享大廈 Wi-Fi 時好時壞，真係冇網嗰陣要去圖書館用免費 `Wi-Fi.HK`。佢嘅金句（`personas.json` 原文）直接成為產品設計準則：「免費嘅嘢我最想要，但唔好搞到我好似乞人咁。」",
            "所以 Mei 嘅設計主題係**尊嚴（dignity）、低成本到達（low-bandwidth / no-install access）同去標籤化（no SEN labels or upsell）**。同樣重要嘅係誠實講清現狀：呢啲係預定義流程（`flows.json`）同預定義需求（`livingos` 規格）寫明嘅設計承諾；部分後端端點（如兒童擔心紀錄 `Worries` CRUD、公共免費篩選 `freeOrLowCost`）已存在於後端，但專屬手機畫面（`lite-mode` 頁、`我有啲擔心` 獨立流程頁）喺現行 169 條 `/proto` 路由盤點中**未見獨立路由**——按 LivingOS 嘅交付定義「有後端、冇畫面叫 ≠ 已交付」，手冊會逐項標明，唔會吹成已上線。",
        ],
        "painPoints": [
            "隱藏收費同付費推銷：寫住「免費」入到去先要收材料費，或者彈出佢負擔唔起嘅補習廣告（紅線：Hidden costs、Tuition ads she cannot afford）。",
            "手機冇位、App 太大、圖片影片太重：下載一次清單就食晒數據；數據第 20 日用盡後連學校通告都收唔到。",
            "被貼「貧窮／綜援家庭／問題兒童」標籤：免費公益票同收費票如果界面一眼睇得出「呢個係賑濟飛」，或者喺公開場合被叫「慈善名額」，佢寧願唔報（紅線：Being labelled poor in front of others）。",
            "學校通告長而多術語：佢識中文，但冗長公文術語難消化，放工攰到冇力睇完（JTBD：help me understand it and remember it — in Chinese）。",
            "Hei 做功課情緒爆發（meltdown）：佢晚晚返工或者煮飯，冇時間研究特殊教育理論，需要「今晚即刻試到一個方法」。",
            "SEN 求助被導向收費補習／評估銷售：佢需要學校 SENCO、評估輪候同 NGO 真實服務，唔係又要俾錢嘅課程連結（紅線亦包含擔心被標籤）。",
        ],
        "stories": [
            "身為手機剩返好少儲存空間嘅單親媽媽，我希望 App 提供細容量慳數據模式（Wi-Fi 先下載大檔、可清理本機快取），以便我唔會因為 64GB 爆滿而裝唔到或者收唔到日程。",
            "身為每月 5GB 預付數據嘅媽媽，我希望數據用完嗰幾日仲可以用 SMS 收到票券同停課提醒，而且 App 老實話俾我知「而家冇數據未能同步」，以便我唔會誤以為通告冇更新。",
            "身為想帶 Hei 去公益嘉年華嘅媽媽，我希望掃社工張海報 QR 碼喺網頁一分鐘報好名（唔使下載 App），入場張飛同其他收費飛一模一樣，以便我同 Hei 都冇「被施舍」嘅感覺。",
            "身為仔仔有專注同讀寫困難嘅媽媽，我希望撳「我有啲擔心」之後見到學校 SENCO、免費評估同 NGO 路線，仲有今晚陪做功課嘅一個小方法，而唔係收費補習班廣告，以便我搵到真正幫到佢嘅支援。",
            "身為睇長通告好費神嘅家長，我希望長篇學校信件可以撳朗讀或者用廣東話語音輸入問重點，以便我喺地鐵或者煮飯時都聽得明通知。",
        ],
        "ux": [
            {
                "title": "免安裝公益活動報名：掃 QR → 網頁一分鐘登記 → 離線出示飛（flow `foundation-event`）",
                "body": "預定義流程 `foundation-event`（觸發：社工分享週六兒童情緒嘉年華海報 QR）目標寫得好美：「Registered in a minute, with a ticket that works with no data, and no sense of being a charity case」（一分鐘登記好、冇數據都用得到張飛、完全冇「被當成慈善對象」嘅感覺）。流程步驟：社工海報 QR 或短連結（示例格式 `aimeee.hk/e/…`）→ 手機網頁版活動頁（**免安裝**，冇登入 App 嘅沉重門檻）→ 用手機號碼幫 Hei 報名 → 保存電子門票（網頁或 App「訂單及門票」都得）→ 星期五晚提醒 → 門口用「出示模式」亮票或者直接報名（`或 gives her name` 報名冊後備）→ 活動後佢喺圖書館 Wi-Fi 下載免費情緒資源包（Resources › 免費資源）。設計含義同樣強調 `free and paid tickets look identical` 同 `Foundation events need no install`。誠實狀態：呢個係預定義公共 Web 流程設計（`screens.yaml` 早期公共 `ticket-web`／`event-web` 無獨立 app 檔案註記亦印證佢屬 web 面）；現行 169 條 `/proto` 路由未見專屬 `foundation` 頁，公共報名可參照現行 `/proto/matches/claim` 或 `/proto/join/[token]` 以外之公開目錄邏輯——正式落地須核實公共 H5 發佈地址。",
                "routes": ["/proto/matches", "/proto/search"],
                "figma": ["v1-share-competition", "v1-order-normal"],
            },
            {
                "title": "慳數據模式 Lite mode：數據第 20 日用晒之後嘅生存設計（flow `lite-mode`）",
                "body": "Mei 同 Joy（prepaid SIM）都關聯到預定義流程 `lite-mode`（觸發：`A full phone, prepaid data, or a quota that runs out mid-week`），目標：`The app keeps working on what it has, says honestly why it can't sync, and costs little data`（手機淨靠本機已有資料繼續運作、誠實解釋點解未能同步、盡量少用數據）。設計含義包括：**Wi-Fi 下先下載細圖／資源包**、本機**儲存清理（storage cleanup）**、**SMS 票券同提醒後備**、喺設定提供「慳數據模式」開關並喺首次開機時主動提議。同步失敗唔會轉圈死等，而係明寫「數據已用完／未連上網絡，顯示 X 月 X 日已同步嘅版本」。同樣嘅「停課卡 SMS 後備」亦寫喺合約故事 `T2-6` 的 `Accept` 條款（`停課卡走 SMS 後備`）——證明 SMS 後備唔係一廂情願嘅外圍想法，而係寫入驗收條款嘅要求。實作現況標註：早期 walkthrough 記錄過 `devices.lite_mode` 欄位寫得入但冇讀取方（LM-1 筆記），而現行 169 條 `/proto` 路由中冇 `lite` 路由——故手冊將其列為**預定義驗收承諾、手機畫面連接待完成**項目。",
                "routes": ["/proto/me/settings", "/proto/me/settings/notifications"],
                "figma": ["v1-notifications-2"],
            },
            {
                "title": "「我有啲擔心」到真實免費支援：去標籤、去推銷（flow `worry-to-support`）",
                "body": "呢個流程同時連繫 Mei 同 Hoiyi（`personas: ['mei', 'hoiyi']`），因為好多中產媽媽同基層媽媽一樣驚學校手冊寫「坐唔定、字寫錯」但唔知下一步搵邊個。`worry-to-support` 目標原文：`Understand what the signs might mean, know the next step and where to go — free, without a label, without an upsell`。步驟非常具體：① 喺孩子檔案入「我有啲擔心」，揀關注主題（預定義 3.2 四個主題：言語 `speech`、專注 `attention`、社交 `social`、動作 `motor`，Hei 案例揀「專注」同「讀寫」）；② **下一步**——睇到真實轉介路線：學校 SENCO（特殊教育需要統籌主任）、醫院管理局／衛生署評估途徑（如母嬰健康院 MCHC、家庭醫生轉介、衛生署兒童評估服務 DH CAS——`3.2` 記錄嘅追蹤路線正係 `MCHC, family doctor, DH CAS, SENCO`）同社福 NGO 支援，並清楚分開「學校校本支援」同「醫療診斷輪候」；③ **同老師傾**——提供**短書信範本**俾家長向學校約見面傾支援（唔使單親媽媽深夜自己搜尋點寫正式英文／中文信俾老師）；④ **今晚試吓**——俾一個今晚做功課即刻用得嘅微方法（例如切短時段 short blocks、中間加活動休息 movement breaks）；⑤ **跟進**——如果家長自願選擇（opt in），兩星期後溫和問一句進展（唔自動纏住用戶）。",
                "routes": ["/proto/parenting", "/proto/me/children"],
                "figma": [],
                "specNote": "後端已存在 `Families/Children/Worries/Index|Save|Patch|Delete` 五個 CRUD 端點（加密與權限受 `sen.write`／相關規則約束），但現行 169 條 `/proto` 路由未見專屬「我有啲擔心」畫面路由。按 LivingOS「冇畫面叫 ≠ 已交付」定義，呢項列為預定義規格、後端就緒、手機畫面待接入。",
            },
            {
                "title": "SEN 紀錄、擔心紀錄與天賦卡嘅私隱防火牆（預定義 3.2 與 D2）",
                "body": "預定義 `3.2` 對敏感紀錄有三重保護，直接回應咗權限矩陣嘅 `neverSen` 同 `neverReports`：① **SEN Notes（特殊教育需要紀錄）**：最多 4000 字、**加密儲存**、需要 `sen.write` 權限；`Never visible to helpers/grandparents/drivers`（姐姐、祖父母、司機永遠睇唔到）同 **`Never used for recommendations`**（系統絕對唔會攞小朋友嘅 SEN 診斷去推課程或者定向廣告——呢條規則對 Mei 尤其重要，避免佢一搜尋「專注力」之後整個 App 都係昂貴專注力訓練班廣告）。② **Child Worries（擔心紀錄）**：標明 `private, encrypted`，主題包括言語／專注／社交／動作、評估狀態（`not_yet/waiting/assessed`）、SENCO 面談紀錄，每個主題一條紀錄（upsert 唔會越堆越亂）。③ **Child Strengths（強項卡）**：用 12 條觀察題（`o1-o12`：never / sometimes / often）加 5 歲以上可選兒童小遊戲（`g1-g6`）同家長具體例子（每段 240 字），生成**強項卡同貼士**——Mei 嘅設計含義特別強調要強項卡而**唔係**將 Hei 嘅 ADHD 標籤成「發脾氣／憤怒主題（anger theme）」（亦配合 D2／O-12 兒童唔做人類圖類型定型）。題目重測有 7 日冷卻（409）避免家長焦慮狂撳重測。",
                "routes": ["/proto/me/children", "/proto/me/family-report", "/proto/test"],
                "figma": ["v1-test-1"],
            },
            {
                "title": "免費資源篩選、長信朗讀／粵語語音同 3 分鐘攰版任務包",
                "body": "公共目錄 API 規格（`4.1`）已包含 **`freeOrLowCost` 免費或低收費篩選旗標**（以及 6 個價格區間由 `p0_100` 到 `p1000_up`、時間晶片 `today/tomorrow/this_weekend/next_weekend/holiday` 同搜尋中英標題與標籤）——Mei 可以主動篩走負擔唔起嘅課程。閱讀輔助方面，設計含義提出對長學校信件提供 **朗讀（read-aloud）同廣東話語音輸入**（嗰句對應到現行 `assistant.json` 已有嘅 `voiceInput` 欄位與對話語音能力）。任務包方面，預定義 `T3-2` 畫面 `t3-06` 名稱本身就係 **「任務包（停手線、攰版、兄弟姊妹版）」**——「攰版」（攰到冇力嗰日嘅短版本）正正對應 Mei 嘅設計含義「3-minute versions for exhausted nights」同流程目標「no guilt when a day is missed」；同時 `停手線`（玩到邊度應該停低嘅提示）保護情緒易崩潰嘅 SEN 小朋友唔被催逼過度，「兄弟姊妹版」方便鄰居或親戚幾個小朋友一齊玩。Mei 設計含義最後一條特別強調：**任何影響安全或身心健康嘅功能都唔可以被付費鎖住**（`nothing locked that affects safety or wellbeing`）。",
                "routes": ["/proto/tasks", "/proto/chat", "/proto/search"],
                "figma": ["task-03-day1-face", "list-023"],
            },
        ],
        "timeSaved": [
            "免安裝 QR 短連結報名：省去喺 64GB 已滿手機刪照片騰空間、去 App Store 下載幾百 MB App 嘅十幾分鐘掙扎——報名壓縮到圖書館 Wi-Fi 下一分鐘搞掂（對應 `foundation-event` 目標一分鐘登記）。",
            "WhatsApp 長通告影相 → 待確認建議日期（`T2-5` 未確認唔入曆）＋廣東話語音問重點：慳返喺昏暗燈光下逐行啃公文嘅時間；重要日子一經確認入共享日曆，唔會因為數據用完喺收銀台睇唔到群組而錯過回條死線。",
            "「我有啲擔心」直接俾路線圖＋家長信範本＋今晚微方法：慳返家長喺 Facebook 群組問「ADHD 讀寫障礙搵邊個醫生」之後收幾十個自相矛盾或賣課程私訊嘅幾個鐘（推論估算每次迷航搜尋慳 1–2 小時）。",
            "SMS 後備與離線票券（若落實慳數據模式）：數據用盡嗰十日唔使專程行圖書館只為咗收一個停課或門票訊息（預定義規格方向，實作狀態已如實標明）。",
        ],
        "howOthersHelp": [
            "外婆／婆婆（天水圍嘅婆婆）：Mei 媽媽周末幫手時，喺大字體祖父母介面睇到週六公益嘉年華時間同集合點（透過家庭共用日程），即使媽媽晚班清潔到 23:00 都唔使擔心交代唔到。",
            "鄰居（星期一三五 20:00–23:00 幫手睇住 Hei 三晚）：喺設計上鄰居未必係家庭帳戶成員——Mei 可以把相關接送／照顧時間以非家庭共享或單次交代方式處理（預定義權限唔鼓勵為短期鄰居開過闊帳戶權限；如授予正式角色必須由主帳號明確剔選最小權限，隨時可喺成員頁收回）。",
            "學校 SENCO、社工同 NGO（真人專業網絡幫手）：呢個 persona 嘅設計核心就係 App 將家長**連去真實人類專業支援**——社工分享嘅公益 QR 帶佢入嚟，App 反手再俾返學校 SENCO 會面信範本同免費服務名冊，形成「社工 → 家長 → 學校」嘅互助圈，而唔係將佢困喺 AI 對話入面自说自话。",
            "其他慈善公益家庭（匿名投票與許願池）：Mei 或社工可以透過 Wishes 匿名提出基層需要（預設匿名、強制 PII 保護，唔會公開佢嘅貧窮或家庭背景標籤——回應佢「唔想被標籤窮」嘅紅線）。",
        ],
        "boundaries": [
            "廣告同推銷絕緣帶：Mei 紅線「Tuition ads she cannot afford」同設計含義「nothing locked that affects safety or wellbeing」——免費核心功能、安全求助同 SEN 轉介資訊唔可以變成付費會員先睇到嘅內容（亦呼應 D5 照顧場景零廣告）。",
            "SEN 資料永不攞去做推薦、永不顯示俾姐姐／祖父母／司機（預定義 3.2）；轉介表格若要交俾外部機構（例如財務或評估轉介）必須將**市場推廣同意（marketing consent）同轉介同意（referral consent）分開並且預設關閉**（見合約故事 `T5-4` Accept 條款——呢個同意分離規則係跨轉介服務嘅通用私隱底線）。",
            "證件與文件夾限制：文件上傳僅限 `JPEG/PNG/WebP/PDF`、每檔上限 **10 MB**、加密儲存並且**永不俾 AI 讀取**（預定義 `3.7`：`Encrypted storage, never read by AI`）——對 Mei 嚟講，手機容量細，知道文件放喺加密文件夾唔使每次用手機相簿佔本地空間，亦放心收入證明呢類私隱文件唔會被 AI 掃描。",
            "公開可見與尊嚴保護：免費票同收費票外觀一致、不顯示「資助／慈善對象」字樣；統計或分析報表遵從 WA 消化紀錄入面嘅**小樣本群體抑制（cohort suppression below 20 people）**原則，避免少數人地區／特徵群組被反推識別個別家庭。",
        ],
        "screenshots": [
            {"file": "tasks-day.png", "caption": "任務包單日卡結構（台詞＋短步驟；「攰版／3 分鐘版」為預定義補充版本方向；本地假資料參考原型）"},
            {"file": "wishes-form.png", "caption": "匿名意見提交結構（保護家庭背景私隱；本地假資料參考原型）"},
        ],
    },
]

# Enrichment overlays for the other ten persona chapters (applied by build.py onto existing dicts)
PERSONA_ENRICH = {
    "mum-hoiyi": {
        "matchOldId": "p1",
        "personaCanonIds": ["hoiyi"],
        "qcPhones": ["+85290000001", "+85290000002", "+85290000003", "+85290000004"],
        "storyRefsT": ["T2-1", "T2-2", "T2-3", "T2-4", "T2-5", "T2-6", "T3-1", "T4-1"],
        "storyRefsB": ["3.1", "3.2", "3.3", "3.4", "3.5", "3.7", "3.8", "3.12"],
        "flowIds": ["onboarding-family", "home-today", "notice-to-calendar", "helper-handoff", "p1-plan", "typhoon-morning", "weekend-ai"],
        "titleZh": "媽媽／家庭主帳號（Hoiyi 陳凱怡原型）",
        "enName": "Mum · Hoiyi Chan (Core Working Mum)",
        "backgroundAdd": [
            "對齊預定義 Persona 檔案（`docs/design/personas.json` 第一個核心原型 `hoiyi`）：Hoiyi 陳凱怡 36 歲，喺中環銀行做市場經理（一星期兩日在家工作），住太古（東區校網 14）；老公 Ken 38 歲工程師工時長，姐姐 Joy 做咗五年，北角嘅婆婆（Po Po）星期二、四幫手接 Lucy；小朋友 Lucy 5 歲 3 個月讀本地幼稚園 K3、細仔 Jayden 2 歲 1 個月上 playgroup。佢每日嘅「行政時間（admin hour）」係夜晚 **21:30–23:00** 等兩個小朋友瞓咗之後喺床上用手機處理。",
            "Hoiyi 嘅原話（`personas.json` quote）：「我唔係要多一個 app 話我知仲有咩未做——我要有人幫我做埋佢。」呢句話係成份手冊嘅試金石：如果 Aimeee 只係將學校通告同群組訊息搬多一個地方俾媽媽自己再做一次，佢就失敗。佢嘅紅線（`red_lines`）亦直接定咗產品底線：**唔經同意將佢家庭資料賣俾保險或銀行；星期六 07:00 發推播；話 Lucy 某方面「弱（weak）」；或者出現錯誤日期（A wrong date）**。所以 `p1-plan` 規則寫明 ePOA 網上遞交期（9 月 17–25 日）同紙本交表期（9 月 21–25 日）必須拆成**獨立日程項目**（EDB POA 2027 官方日期），派位「一校直資派位鎖定（DP school lock — one-school）」要做**持續橫額警告＋硬性鎖定**，避免家長喺最昂貴嘅規則上犯一次無可挽回嘅錯。",
            "商業範圍註記（重要）：Rev E 報價 `phase-2.md` 曾將「Home 首頁本身」列為 Phase 2 泊車項（報價內 `帳戶基礎` 包登入、家庭設定、角色、孩子檔案、設定同私隱，Home 以明確標註嘅 teaser 形式建造 O-45）。而家 `/proto/home` 喺現行產品入面已經係實際首頁同所有家長裁決嘅中心，但讀者需要知道呢個「產品已上線 vs 合約未計價」嘅雙重狀態（詳見 New Scope 章節）。",
        ],
        "uxAdd": [
            {
                "title": "預定義 `home-today` 同「要處理」待辦箱：5 秒睇清今日邊件事、邊個負責",
                "body": "`flows.json` 的 `home-today` 目標原文：`The adult knows today's first item, who owns it and what needs her, in five seconds — from real data`（五秒內由真實數據知道今日第一件事、邊個負責、要佢處理乜）。規格入面 `今日 Today` 同姐姐模式讀**同一個日曆快照**（最多三項連負責人、三個小朋友時每個小朋友一行），仲會顯示手機同步就緒提示（例如 `「今日已準備好 ✓ · 22:33 已同步」`）；「要處理（To handle）」則集中放入：**7 日內到期死線（例如 Mei 嘅「星期四前交考試調適回條」）、未付款訂單、未核實通告匯入、今日要用嘅票券、以及所有「冇人負責」或者負責人當日放假嘅項目**！呢個設計直接回答咗點解「姐姐放假無人接放學」唔會到三點半先爆炸：佢喺「要處理」同提前提醒入面已經浮咗出嚟。頂部常用捷徑（`Stage shortcuts`）按孩子階段給最多 4 個快捷入口（現行 `/proto/home` 已演進為 2 頁 16 模組網格＋`今日重要的事情` 橫滑卡——兩者關係係視覺模組重排，核心目標一樣係慳首頁查找時間）。",
                "routes": ["/proto/home", "/proto/calendar/inbox", "/proto/notifications"],
                "figma": ["v1-home-2", "v1-home", "v1-notifications"],
            },
            {
                "title": "直小派位一校鎖定與「今晚早啲瞓」：預定義 P1 計劃嘅具體設計意圖（flow `p1-plan`）",
                "body": "`p1-plan` 嘅預定義目標係：`The one right DP school, a DSS/private plan if wanted, every deadline in the calendar and a checklist per school — understood, not gambled, and without drilling a five-year-old`。當中幾條規則直接嚟自 Hoiyi 嘅需要：決策樹以 Lucy 呢個小朋友為起點而唔係預算（同 D-1 否決 Canva 預算單判決一致），結果俾**三個策略**而非單一判決；`DP school lock (one-school)` 直資派位一校規則用持續橫額＋硬鎖提醒（避免誤填超過一間直資派位學校導致申請失效嘅「最貴錯誤」）；官立／資助學校頁面絕對唔出現面試操題連結（官津 P1 根本冇面試，見 `3.6`）；而喺直資面試前一晚，App 唔再塞練習題，只顯示 **`「今晚早啲瞓」`**——呢五個字就係 Aimeee「慳時間、唔造焦慮」哲學最生動嘅樣本。另外 `3.6` 預定義升學進度狀態包含 `Exploring → Applying → Submitted → Offered → Enrolled`，一旦已遞交顯示 **`「已遞交 · 唔好再交紙本」`**，防止家長喺網上遞交咗之後驚冇收到而重複交紙本申請！",
                "routes": ["/proto/admissions", "/proto/schools", "/proto/calendar", "/proto/calendar/admissions"],
                "figma": ["v1-school", "v1-school-network-filter", "v1-calendar-all"],
            },
        ],
        "boundariesAdd": [
            "非家庭成員私隱邊界（`T2-1` Accept 預定義規格）：非家庭成員存取 `/families/{f}/*` 預定為回 **404 而非 403**（唔向外人洩露呢個家庭 ID 存在）；同祖父母「已知係家庭成員但查其他日期寶寶日誌」回 403 `baby_log.out_of_scope` 係兩種唔同場景，設計用意唔同。",
            "孩子檔案敏感欄位加密裁定（`T2-2` Accept）：出生日期、出生時間、出生地同相片面屬 `sensitive`／STORE-RISK 資料——2026-10-09 裁定**照 Figma 建呢啲欄位，但加密存放**。而文件夾文件則明文規定加密、永不俾 AI 讀取（`3.7`）。",
        ],
    },
    "dad-raymond": {
        "matchOldId": "p2",
        "personaCanonIds": ["raymond"],
        "qcPhones": ["+85290000013", "+85290000014", "+85290000015"],
        "storyRefsT": ["T3-1", "T3-3", "T3-4", "T4-1"], "storyRefsB": ["3.4", "3.5", "3.6", "3.11", "3.3"],
        "flowIds": ["dse-results", "typhoon-morning", "course-enrol", "competition-register"],
        "titleZh": "爸爸／共同家長（Raymond 曾偉明原型 · DSE 家庭）",
        "enName": "Husband & Co-parent · Raymond Tsang",
        "backgroundAdd": [
            "預定義爸爸原型 `raymond` 將共同家長嘅情境講得更立體：Raymond 曾偉明 49 歲，喺政府工程部門做電機工程師，住馬鞍山，用 Samsung Galaxy S23，平時用 **Excel** 幫個女執 JUPAS 選項。佢老婆 Winnie（47 歲）係**註冊護士，每星期輪班唔同更次（rotating shifts）**；大女 Daisy 17 歲讀沙田資助中學 S6，2026 年考咗 HKDSE，細仔 Kelvin 13 歲 S2。模擬週係 **2026 年 7 月 13–19 日：DSE 放榜日星期三 7 月 15 日，Daisy 嘅 48 小時 JUPAS 改選時段喺 7 月 16–18 日期間**。",
            "佢嘅 quote 同上面幾個媽媽完全唔同，但同樣一針見血：「我想幫阿女，但佢唔想我睇晒佢啲嘢。」呢個爸爸想幫手，卻面對兩條紅線：唔可以未經同意分享 Daisy 嘅資料、亦唔可以俾海外升學中介或者貸款公司 hard sell（`red_lines`）。另外因為老婆 Winnie 做護士輪班（日夜更逆轉），家庭日程嘅 `負責人` 同 **輪班表（Roster）** 喺呢個家庭特別重要——佢嘅「幫手」唔單止係帶小朋友玩，而係喺老婆返夜班時接住屋企個轉盤，同時尊重已經 17 歲個女嘅自主空間。",
        ],
        "uxAdd": [
            {
                "title": "護士老婆輪班與過夜班次（預定義 Roster 規格 3.4 ＋ 後端端點現況）",
                "body": "Winnie 做護士代表咗香港好多輪班家庭（醫護、紀律部隊、零售三班制）。預定義 `3.4 Roster` 支援星期幾班次模式（0–6）、起訖時間（HH:mm）、**過夜班次（結束時間早過開始時間即跨午夜）**、生效起訖日期（`AccessFrom`／`active from/until` 類似機制），每個班次模式最多 60 個 shifts，規格註明專為 `shift workers, nurses, 陪月` 而設。後端代碼已有 `Families/Rosters/Update`、`Delete`、`Families/Members/Rosters/Create` 同 `Families/Rosters/RosterRules.cs` 規則檔案；但喺現行 169 條 `/proto` 手機路由中未見獨立 Roster 畫面路由（LivingOS T2 審核當時亦記錄 `Roster` 有 endpoint 但調度未讀）。手冊如實標示：後端規則已在，手機介面接入未完成——呢個就係「後端存在不等於用戶用得到」嘅實例。",
                "routes": ["/proto/calendar", "/proto/calendar/itinerary"],
                "figma": ["v1-calendar-day-schedule"],
            },
            {
                "title": "「幫手俾錢」（Pay Requests）：唔睇對方私隱都可以幫手俾錢（3.5 ＋ 後端端點）",
                "body": "預定義 `3.5` 同 Raymond `dse-results` 流程最後一個典型場景：`Daisy` 自己預約咗一位專家／顧問嘅服務，想爸爸幫手付錢但唔想爸爸睇到佢同顧問嘅對話內容。設計用 **Pay Request（幫手俾錢）**：發起人（Daisy 或者媽媽）指定一位家庭成員代付並附一句說明標籤（1–100 字），**付款人（爸爸）只見到呢句 label、商戶名同金額——睇唔到任何關於家庭嘅其他資料（nothing else about family）**；爸爸可以檢視、付款或者拒絕（`decline`）。查證後端代碼，`Families/Orders/Requests/Index`、`Pay`、`Get`、`Decline` 端點確實存在；但在現行 169 條 `/proto` 手機路由清單中未見專屬 pay-request 畫面路徑（預定義流程舊路徑為 Expo 命名空間）。所以呢個係又一個「權限隔離已喺後端實現、手機畫面入口仍待接通」嘅精準例子——一旦接通，爸爸幫手俾錢就真係「一撳搞掂而零窺探」。",
                "routes": ["/proto/matches/orders/[id]", "/proto/matches/mine"],
                "figma": ["v1-order-normal"],
            },
            {
                "title": "DSE 放榜週與 48 小時 JUPAS 改選窗：冷靜、離線同界線（flow `dse-results`）",
                "body": "預定義 `3.6` 同 `dse-results` 流程寫出放榜週設計：Daisy 嘅 48 小時改選時段以她為本，提醒只發俾佢本人（開放前同關閉前——規格提 48h／24h 前提醒），跨日顯示要寫清楚截止時間如 `「至 7月17日 09:00」`／`「(續)」`，**唔可以誤標成 `全日`**（`flows.json` 手機觀察註記 U-011 曾指出 Day 2 錯畫「全日」嘅 bug）；放榜模式提供預先下載好嘅志願清單、用歷年收生分數做**離線收生要求檢查器**（每個數字標明來源年份）、現實退路（自資學位、副學士、高級文憑 VTC、海外選項），畫面常設 **18111** 求助熱線並且**零商業推廣（D5 放榜日禁廣告）**。爸爸開自己嗰頁放榜頁，見到嘅係 `「今日點樣陪佢」`、18111 同無關女兒活動動向嘅資訊；如果爸爸撳入 Daisy 嘅青少年放榜頁連結，應見到溫和提示 `「呢頁係 Daisy 用嘅」` 並導去家長版（U-013 手機發現嘅修正規則）。提交志願前（`提交前核對`）Daisy 可以揀選只分享 shortlist 俾爸爸媽媽，規則檢查同步顯示——爸爸見到嘅**只有她剔選分享嘅清單**（且共享清單唔帶分數標記或時間戳）。",
                "routes": ["/proto/admissions", "/proto/calendar/admissions", "/proto/teen/admissions"],
                "figma": ["v1-school-detail", "v1-calendar-all"],
            },
            {
                "title": "海外升學使費與資助分析：透明計數、絕不硬銷貸款（`cost plan` 預定義設計）",
                "body": "Raymond 嘅其中一個 JTBD 係「比較海外讀書時，睇到完整費用同資助選項，而且冇銷售成分」。預定義流程入面 `理財管家 Cost planning`（四顧問之一）提供完整費用 breakdown 同資助選項——規則寫明**除非 Raymond 主動 opt in 去轉介，否則不會把任何資料交俾銀行或者放貸機構聯絡**；而詳細費用計劃（`cost plan`）逐行列出開支項目同假設（`every figure with its source`），並且**預設只限計劃擁有者本人睇到，佢分享俾共同家長先睇到，永不自動分享俾照顧者或青少年**（`G-169` 規則——同 LivingOS T5 審核記錄嘅 `cost_plans`／`cost_facts` 表結構對應；現行手機 `/proto` 路由未見 `/money` 頁，舊流程 `/money` 屬預定義舊命名空間）。呢個設計對爸爸好重要：佢想幫屋企計掂一筆幾十萬嘅海外學費帳，但唔想一撳計數器就換來三個月貸款推銷電話。",
                "routes": ["/proto/chat/pick", "/proto/chat"],
                "figma": ["v1-pick-ai-mum"],
            },
        ],
        "boundariesAdd": [
            "預定義 `3.1`／`User Roles` 為青少年訂下三級年齡界線：`12+ own account, 14+ own tests, 18+ export rights`（12 歲有自己帳戶、14 歲自己作答測試、18 歲數據匯出權）；同現行代碼核實嘅 `TEEN_MIN_AGE = 12` 邀請年齡門檻互相配合閱讀。",
        ],
    },
    "helper-joy": {
        "matchOldId": "p3",
        "personaCanonIds": ["joy"],
        "qcPhones": ["+85290000003", "+85290000011"],
        "storyRefsT": ["T2-4", "T2-3", "T2-6", "T2-1"], "storyRefsB": ["3.1", "3.3", "3.4", "3.12"],
        "flowIds": ["helper-handoff", "helper-rest-day", "notice-to-calendar", "baby-log", "typhoon-morning", "sign-out-handover", "lite-mode"],
        "titleZh": "工人姐姐（Joy Dela Cruz 原型 · 陳家 Joy／何家 Siti）",
        "enName": "Domestic Helper · Joy Dela Cruz (English-first)",
        "backgroundAdd": [
            "預定義姐姐原型 `joy`（`personas.json`）叫 Joy Dela Cruz，38 歲，嚟自菲律賓 Iloilo，喺香港做咗九年、喺陳家做咗五年（即 Hoiyi 家庭）；佢母語係 Tagalog（菲律賓語），工作同日常溝通用**英文**，識少少廣東話。佢用 Xiaomi Redmi Note 手機，屋企連 Wi-Fi、出街用預付 SIM；每朝 06:00 起身，07:45 帶 Lucy 去幼稚園巴士站，去街市買餸、帶 Jayden 去 playgroup、睇午睡，晚上 21:00 同自己喺菲律賓嘅家人視像通話。**星期日放假，佢會去中環同朋友一齊聚會同去教堂。**",
            "Joy 嘅原話（`personas.json` quote）：`Ma'am tells me on WhatsApp at 11 p.m. I need to know before she goes to sleep, not at 7 when Lucy is crying.`（原句 `before I sleep`）——呢句話將「通知時間」同「通知內容」嘅重要性講到最白：佢唔係唔想知聽日嘅安排，而係要**喺瞓覺之前**用英文一次過睇清，而唔係深夜 23:00 被 WhatsApp 炸醒、又或者朝早 7 點小朋友喊緊嗰陣先知道臨時改咗。佢嘅三條紅線（`red_lines`）係：**星期日收到工作訊息；因為 App「已經提醒過佢」而被責怪（Being blamed for what the app 'reminded' her of）；以及位置追蹤（Location tracking）**。所以 `personas.json` 設計含義白紙黑字寫：`No location tracking`——Aimeee 唔會用 GPS 追蹤姐姐喺街市定係公園。",
            "版本演變如實記錄：T1／早期規格（`3.1` 同 `personas.json`）將姐姐介面描述為 **3 畫面英文模式 `Today & Tomorrow, Log, Vouchers`**；而現行 Capacitor 代碼（native `014` 已核實）用 **4 個底欄分頁 `Today／Log／Family／Leave`**，並設獨立路由 `/proto/helper/vouchers` 同 `/proto/helper/coming-up`——Vouchers 入口保留咗，Family 同 Leave 提升做一級底欄，照顧到姐姐對屋企資訊同放假申請嘅日常需要。",
        ],
        "uxAdd": [
            {
                "title": "星期日放假保護圈：調動要雙方同意、無人負責項目交返主帳號（flow `helper-rest-day`）",
                "body": "`flows.json` 的 `helper-rest-day` 流程目標寫得極好：`Joy's day off is hers: nothing reaches her, nothing she owns is left hanging, and the family doesn't need to message her`（佢放假嗰日係佢嘅：冇工作訊息到達佢、佢名下嘅事唔會懸空冇人理、屋企人唔使再發訊息俾佢）。六個預定義步驟包括：① 主帳號想調動星期日休息，姐姐見到 **`「Agree」／「I can't this time」`** 接受或婉拒卡——Swap 調動**必須姐姐同意**並記錄補假日子（`substitute day`），法定假同已批假期一樣受保護；② 星期六晚姐姐可以留一條 `For Sunday note`（星期日留言），喺放假當日顯示喺家人畫面最頂；③ 如果仲有項目寫住姐姐負責（例如重複嘅 07:45 校巴），系統喺**前一日**將呢啲項目放入主帳號嘅「要處理」清單標示 **`「冇人負責」`**，**絕不靜靜雞當姐姐會做**（`nothing is reassigned silently`）；④ 姐姐星期日真係開一次 App，首頁顯示 **`Today is your rest day`**，家庭工作項目變灰或靜音（muted），仍掛喺佢名下嘅項目明確標示「今日唔係佢負責」，除咗安全警報外冇推播，仲有 `Help for you` 支援連結；⑤ 家長嗰邊嘗試指派嘢俾佢時，顯示 **`「Joy 今日放假」` 並阻擋指派（assignment blocked）**，頂部放佢嘅 `For Sunday note`；⑥ 對比規則：**住家陪月沒有預設每週固定休息日**（`陪月 has no default rest day`，芳姐／陳姐做 live-in 更次，由 `shift pattern` 更表決定推送，只有合約列明先有指定休息日——`flows.json` 手機註記指出早期 seed 數據錯將「芳姐今日放假」畫入 Karen 計劃）。\n\n誠實現況標註：上述係預定義設計規格與模擬手機發現（U-012、U-017 等曾記錄未完善點）；喺現行 `/proto/helper/leave/page.tsx` 代碼檢查中，表單提交的類型值只有 `'leave'`（未見 `'swap'` 或 statutory holiday 類型喺呢頁提交），家長側休息日設定入口則喺 `/proto/home/family-members/rest-day`。即係話完整「調動休息日雙方接受」手機流程屬預定義規格待接通項，而單純請假申請（`needStart → notPast → untilBeforeFrom → needReason`）同 60 日歷史係現行已建功能。",
                "routes": ["/proto/helper/leave", "/proto/home/family-members/rest-day", "/proto/helper"],
                "figma": ["sis-holiday", "sis-week-01"],
            },
            {
                "title": "預定義合約故事 T2-4 狀態機與「不顯示時間」嘅尊重設計",
                "body": "`reference-backend/docs/user-stories.md` 的 `Story T2-4 交接給照顧者`（*作為家長，我想把一件事交畀工人姐姐，並知道佢知唔知*）列出 `HandoffStatus` 狀態機：`sent → seen → accepted`，旁支 `question / cant_do / withdrawn`（撤回），而 Accept 條款特別規定：姐姐只見三個答案 **「✓ Seen／我有問題／我做唔到…」**，而且 **確認不寫入家庭負擔記錄、不顯示時間**。另 `3.3` 補充兩個細節：當項目喺姐姐確認之後被改過，版本號比對會令佢見到 **`「已更改」` 標記**（`member's version < item's version`）；以及助手回覆選項文字 `我有問題／我做唔到` 同現行 `seen／question／decline` 按鈕語義一一對應（`decline` 即規格嘅 `cant_do` 分支），並支援「做唔到嘅原因」回覆文字（`Reply for questions or \"I can't because...\"`）。佢亦可以喺共享項目上留語音／文字備註；`grandparent-pickup` 流程更設想過長輩錄廣東話語音後自動生成文字稿，並且為姐姐額外附英文翻譯（`voice note ... arrives with its transcript and, for Joy, an English translation`——語音轉文字＋跨語言對照嘅預定義流程方向，標明屬 flow 設計而非聲稱每項已上線）。",
                "routes": ["/proto/helper", "/proto/helper/handover", "/proto/helper/talk"],
                "figma": ["sis-week-01", "sis-child-records"],
            },
            {
                "title": "共用家庭電話交接班：登出要保護未同步寫入同語言（flow `sign-out-handover`）",
                "body": "姐姐同主婦／另一個工人共用屋企後備手機好常見。預定義 `sign-out-handover` 流程規定：任何角色模式都入得到「設定」同「登出」（姐姐首頁齒輪 icon）；登出時，**如果仲有本機離線佇列未送出嘅寫入（outbox），系統必須保留或先警告佢呢啲紀錄會丟失**（絕對唔可以靜靜雞清走姐姐未同步嘅奶量或藥物紀錄！），同時清除屬於佢個人快取卡；下一個人（例如 Hoiyi）拎起同一部手機登入，登入前歡迎畫面語言用**裝置語言或上次揀選嘅歡迎語言，而唔係沿用上一位姐姐留下嘅英文介面**（對應手機發現 `U-016`）。同時 Wishes 投票 localStorage 標記喺登出時清除亦係已喺現行代碼核實嘅隱私習慣。",
                "routes": ["/proto/me/settings", "/proto/me/language"],
                "figma": [],
            },
        ],
        "boundariesAdd": [
            "位置私隱紅線：`personas.json` 明寫姐姐拒絕 **Location tracking**——系統只用她主動記錄嘅時間、地點文字同她選擇確認嘅狀態，不做持續 GPS 位置追蹤。",
            "語言選擇權在姐姐本人：成員頁支援每位成員獨立語言（`langEn`／`langZh`）設定，預設英文但家長唔應強改佢熟習嘅工作語言而不商量的同時，佢亦可用 `/proto/me/language` 自行切換。",
        ],
        "timeSavedAdd": [
            "星期日休息保護令唔使姐姐周末「為咗心安每隔半個鐘睇一次工作群」——放鬆咗嘅姐姐星期一回嚟專注力同工作滿意度高好多；對媽媽而言，**減少姐姐因過勞／感覺不受尊重而辭職嘅機會，係全書最大筆嘅隱形慳時間投資**（換一個工人由中介費、機票宿舍、面試到重新磨合三個月常規，動輒耗費媽媽幾十個鐘行政時間）。",
        ],
        "howOthersHelpAdd": [
            "Joy 的教會／朋友社群同互助姐姐群（背景層）：佢喺公園同教堂嘅社交圈係佢學習點用新工具嘅信任來源（`trust` 欄位）；Aimeee 畀佢「幫朋友轉發公益或工具資訊」嘅空間同時，嚴守私隱唔會將佢僱主家庭資料帶出佢嘅私人社交圈。",
        ],
    },
    "teen-daisy": {
        "matchOldId": "p7",
        "personaCanonIds": [],
        "qcPhones": ["+85290000015", "+85290000016"],
        "storyRefsB": ["3.11", "3.6", "3.1", "3.5"],
        "flowIds": ["dse-results", "role-landing"],
        "titleZh": "青少年子女（Daisy · 12+ 獨立帳戶原型）",
        "enName": "Teen · Daisy (DSE Student, 12+ Role)",
        "backgroundAdd": [
            "雖然七個 `personas.json` 主角色入面冇獨立抽一個 teenager 檔案（Daisy 喺 `raymond` 嘅家庭 children 清單內），但 LivingOS 嘅排定測試人物將佢完整地落實咗：曾家 `Daisy`（`+852 9000 0015`，role `teen`，`as: 女兒`）同細仔 `Kelvin`（`+852 9000 0016`，role `teen`）——而曾家入面 **Winnie 係家庭 `admin`、Raymond 係 `co_parent`**（對應爸爸本身唔係家庭主帳號、媽媽做護士輪班做主帳號嘅現實組合）。另外 `3.1` 權限年齡細節預定義咗三級成長階梯：`12+ own account`（12 歲有獨立帳戶，對應代碼 `TEEN_MIN_AGE = 12`）、`14+ own tests`（14 歲先自己作答測試）、`18+ export rights`（18 歲先有個人資料匯出權）——14／18 歲細項為預定義規格層級，實作以 server `RolePermissions` 為準。",
        ],
        "uxAdd": [
            {
                "title": "JUPAS 學生自決：家長只見她選擇分享嘅清單（3.6／3.11 與代碼對照）",
                "body": "預定義 `3.6` 對大學聯招 JUPAS 有一條很強硬嘅邊界：`Teen-only (parents forbidden)`——**JUPAS 正式選科改動頁只限青少年本人操作，父母唔可以直接進入修改**（對應 `/proto/teen/admissions` 同青少年 `admissionsOwn` 權限）；父母可以喺家庭日程／升學公開日程見到官方 JUPAS 重要日期（放榜、改選窗口等帶來源日期），並且喺 `/proto/admissions` 家長視角睇家長可以睇嘅資料。Daisy 喺提交前核對頁排好次序後，自己決定 `shares the shortlist with her parents`——呢個時候父母見到嘅**只有分享出嚟嘅志願 shortlist，唔帶私人成績分數標記亦唔帶修改時間戳**（`shared lists carry no score marks or timestamps`）。另一條關鍵私隱規則寫喺 `3.11`：**收回分享係靜音嘅（Revoke sharing silently — parent not notified）**——如果 Daisy 覺得俾屋企人睇嘅嘢太多，她可以靜靜雞收回，系統唔會發一條「你個女取消咗分享 XX」嘅通知去告密！呢個細節同 `teenNote` 嘅「逐個家長逐樣揀」加埋一齊，先令青少年真正信任呢個 App。",
                "routes": ["/proto/teen/admissions", "/proto/teen/sharing", "/proto/admissions"],
                "figma": ["v1-school", "v1-school-detail"],
            },
            {
                "title": "開新角色帳號由 12 歲起，但青少年永遠保留個人空間",
                "body": "`flows.json` 的 `role-landing` 目標（`Nobody lands somewhere unexplained; links keep working for the role they were meant for`）同樣適用於 Daisy：佢撳開大人經 WhatsApp 轉發俾佢嘅家庭日程或邀請連結（`?next=`），如果嗰個頁面係佢角色准許嘅（例如 `/proto/teen/*` 或 `/proto/schools`），就直達目標；如果連結指向家長後台（例如 `/proto/home`），`landingFor` 會將佢帶去佢自己嘅 `/proto/teen` 首頁而唔會閃一閃家長畫面。",
                "routes": ["/proto/teen", "/proto/join/[token]", "/proto/teen/chat"],
                "figma": [],
            },
        ],
        "boundariesAdd": [
            "收回分享唔會被通知家長（預定義 `3.11` `Revoke sharing silently`）：呢個係保護青少年安全傾訴渠道嘅設計，避免佢因為怕收回後被父母質問而不敢設定界線。",
            "錯用其他人嘅角色名：LivingOS `曾家` seed 中 Winnie（媽媽）先係 `admin` 主帳號、Raymond（爸爸）係 `co_parent`——證明產品冇假設「爸爸一定係家庭主帳號」；誰擔任 `admin` 由實際建立家庭者決定。",
        ],
    },
    "nanny-role": {
        "matchOldId": "p4",
        "personaCanonIds": [],
        "qcPhones": ["+85290000007"],
        "storyRefsB": ["3.1", "3.4", "3.3"], "storyRefsT": ["T2-4"], "flowIds": ["baby-log", "helper-rest-day", "role-landing"],
        "titleZh": "陪月（陳姐／芳姐原型 · 合約制照顧者）",
        "backgroundAdd": [
            "預定義早期規格將陪月歸類做臨時 `Carer`（`3.1` 寫 `Invite: co-parent, carer (helper/陪月)` 同 `Carer - Temporary helper (陪月) with time-limited access`），現行代碼則用明確枚舉 `confinement_nanny` 同獨立 `mode = 'nanny'` 外殼，並同姐姐共用 `isTimeLimitedRole = true`（合約起訖日期 `accessFrom`／`accessUntil`）。LivingOS 排定人物入面有兩位可對照：**劉家 `陳姐`**（`+852 9000 0007`，`confinement_nanny`，服務 Karen 劉家），以及 `helper-rest-day` 流程入面 Karen 計劃提到嘅住家陪月例子 **`芳姐`**（`芳姐 works a live-in shift`）。",
        ],
        "uxAdd": [
            {
                "title": "合約邀請時效與「無預設每週休息日」規則（3.1 ＋ helper-rest-day 第 6 步）",
                "body": "預定義 `3.1` 寫明邀請連結一般有效期係 **7 天**，但對有開工日期嘅臨時照顧者（carer）規則係**開工日期後 3 天**（`7 days (3 days after carer start date)`）——避免一張開咗幾個月嘅舊邀請連結留喺網上俾陌生人撞入家庭戶口。假期方面，陪月同姐姐最大分別喺 `helper-rest-day` 最後一步明寫：**陪月沒有預設每週固定休息日（live-in shift 由更表決定）**——只有當合約條款列明先存在指定 rest day，系統唔可以預設星期日就靜音陪月嘅工作通知（因為初生嬰兒二十四小時都要人湊，陪月放假安排同星期幾無關）！呢個細節正正體現咗「點解我哋參考預定義規則再落手機規格，唔可以將姐姐邏輯直接 copy 俾陪月」。",
                "routes": ["/proto/nanny", "/proto/me/family/invite"],
                "figma": [],
            },
        ],
        "boundariesAdd": [
            "住家更表導向：陪月排更屬 shift pattern 規則（支援跨午夜過夜更），同姐姐每週固定 weekday rest day 邏輯唔同；家長喺邀請或成員設定填合約起訖日期，期滿權限自然受限。",
        ],
    },
    "grandparent-role": {
        "matchOldId": "p5",
        "personaCanonIds": [],
        "qcPhones": ["+85290000004", "+85290000008", "+85290000018"],
        "storyRefsB": ["3.1", "3.3"], "flowIds": ["grandparent-pickup", "typhoon-morning", "sign-out-handover"],
        "titleZh": "祖父母／長輩（婆婆 · Po Po 原型）",
        "backgroundAdd": [
            "LivingOS 排定人物將三戶人家嘅長輩都起咗實名方便對照測試：**陳家 `婆婆`**（`+852 9000 0004`，即 Hoiyi 家庭北角幫手接 Lucy 嗰位 Po Po）、**劉家 `嫲嫲`**（`+852 9000 0008`，Karen 家奶奶）、**黃家 `婆婆`**（`+852 9000 0018`，Mei 住天水圍間中周末幫手嘅媽媽）。佢哋亦出現喺預定義流程 `grandparent-pickup`（主角色 `personas: ['hoiyi','joy']` 等家庭網絡）入面。",
        ],
        "uxAdd": [
            {
                "title": "「婆婆接咗放學」全家同步同廣東話語音留言（flow `grandparent-pickup` 預定義設計）",
                "body": "`grandparent-pickup` 目標：`Everyone sees the pick-up happened, and a change from Po Po reaches the right person in words they can read`。四個具體畫面步驟：① 婆婆喺校門口打開大字版今日安排（`今日安排（大字） Today (large text)`）——上面用大字寫明今日邊個接邊個；② 佢撳一個超大 **`「已接」`** 掣，所有照顧者嘅 Today 同家長畫面即時見到 **`「15:30 接 Lucy · 婆婆 ✓」`**；③ 如果下星期四佢唔得閒或者遲到，撳 **`「我唔得／遲啲到」`** 並直接喺項目錄一段**廣東話語音備註**——預定義設計將語音自動轉成文字稿（`transcript`），**仲會幫姐姐 Joy 額外翻譯一份英文版本**送達，使長輩一句廣東話「我唔得」同時送達媽媽同英文姐姐，唔使媽媽再轉述一次（語音轉錄與翻譯聯動屬 flow 設計規格，實作狀態以 live voice/transcribe 能力為準）；④ 已遞交文件類項目則喺所有角色模式統一顯示 **`「已遞交 · 唔好再交紙本」`**，星期日飲茶婆婆問「張表交咗未？」全家人手機答案都一樣！",
                "routes": ["/proto/grandparent", "/proto/grandparent/child/[id]", "/proto/calendar"],
                "figma": ["v1-calendar-all"],
            },
        ],
    },
    "driver-role": {
        "matchOldId": "p6",
        "qcPhones": ["+85290000012"], "storyRefsB": ["3.1", "3.3"], "flowIds": ["typhoon-morning", "sign-out-handover"],
        "backgroundAdd": [
            "LivingOS 排定司機人物係何家 **`強哥`**（`+852 9000 0012`，role `driver`，`as: 司機`），對應預定義 `agnes` 家庭入面周末幫手嘅司機。佢屬於 `3.1` 權限表 `Driver: pickup/dropoff only` 嘅典型角色；喺打風停課朝（`typhoon-morning`）亦要及早知道今日學校停課唔使按舊路線出車。",
        ],
    },
    "staff-role": {
        "matchOldId": "p8",
        "personaCanonIds": [],
        "qcPhones": ["+85290000021"],
        "storyRefsT": ["T4-3"], "storyRefsB": [], "flowIds": ["staff-session", "merchant-ops"],
        "titleZh": "門市職員／驗票員（阿文 `scan_only` 原型）",
        "backgroundAdd": [
            "LivingOS 排定測試人物提供咗一位非常具體嘅前台職員：**流光芭蕾舞學院 `阿文`**（`+852 9000 0021`，`as: 前台`，LivingOS `review.personas` 檔寫 `role: 'org_scan'`，而後端正式權限角色代碼為 **`scan_only`**——前端演示角色標籤同後端列舉代碼對照如實註明）。預定義商戶權限表 `OrgAccess.cs` 註明機構員工四種角色 **`owner, admin, teacher, scan_only`**，其中 `scan_only` 嘅定義係：**只可以喺指定獲派場地（assigned venues）同有效時間窗口（valid window）內掃描核銷票券**——做完指定展會週末或者當日班次之後，佢連其他日子嘅票都唔可以亂掃！另外商戶新增員工時角色可選 `admin, teacher or scan_only — never owner`（絕對唔可以由「新增員工」表單製造出多一個機構擁有人）。",
        ],
        "uxAdd": [
            {
                "title": "後端 `ScanResult` 六種結果與「掃描五結果」介面規格對照",
                "body": "合約故事 `T4-3` 將畫面 `t4-03` 命名為 **「掃描核銷（五種結果）」**，而後端列舉 `CommerceEnums.cs` 的 `ScanResult` 實際有 **6 個枚舉值**（`stored as snake_case text`）：`ok`（核銷成功）、`already_used`（已核銷——回 **409 `voucher.already_used`** 並帶返首次 `usedAt` 核銷時間；代碼仲處理咗**雙機同時掃同一張飛嘅競爭（race）**：資料庫原子更新影響行數 `moved == 0` 即判 `AlreadyUsed`，第二部機同樣被拒絕！）、`not_valid_here`（呢度／呢個時間核銷唔到——包括票券狀態唔係 `ToUse`、或尚未到 `ValidFrom` 開始日期、或屬於其他機構／場館 `void` 狀態限制）、`expired`（已過期——回 422 `voucher.expired`）、`unknown`（無法識別嘅 QR／代碼）同 **`offline_pending`**（離線時掃描先記入待同步佇列，等有網先補送核銷確認）。介面畫面所稱「五種結果」可以理解為線上主結果五類加離線待同步狀態——手冊將後端真實 6 枚舉列出，並提醒 UI 文案要把 `offline_pending`（已暫存、未最終同步）同 `ok`（已即時確認）分開顯示，唔好喺離線嗰刻就話張飛已正式入帳！",
                "routes": ["/proto/staff"],
                "figma": ["v1-order-voucher-verified", "v1-order-voucher-verified-1", "v1-order-voucher-expired"],
            },
            {
                "title": "短期兼職員工一日工作節奏：入得嚟、離線做、走得甩（flow `staff-session`）",
                "body": "預定義流程 `staff-session` 目標：`Staff are in within a minute, work offline all day, and leave nothing behind`（員工一分鐘內入到系統、全日冇網都做到、離職／收工後唔留手尾）。流程設計步驟：Connie 喺商戶後台員工頁邀請兩個兼職，指派展會時間窗（例：星期六 09:00 至星期日 20:00，香港會展中心展位）；兼職喺門口開「員工模式」；電話全日離線都照樣核銷同記錄；打開「今堂名單 Session roster」見到出席同 `no-shows` 名單；**Hand over by PIN**（用密碼 PIN 將核銷枱交更俾第二部手機／下一位職員——呢個屬預定義 flow 設計步驟）；星期日晚 Connie 喺後台一撳移除兩位兼職（`revoke`）即時撤銷權限。後端亦有 `OrgAccess` 測試覆蓋 `scan_only` 指派範圍，證明「最小權限＋時段限制」唔係口號而係後端真實驗證規則。",
                "routes": ["/proto/staff"],
                "figma": ["v1-order-voucher-verified"],
            },
        ],
        "boundariesAdd": [
            "`scan_only` 前台阿文只見票券核銷所需資訊（如票券狀態、入場組別標籤），睇唔到學員家庭其他成員、SEN、付款同退款財務明細；商戶後台（`apps/partner` `/portal`）同家庭手機內 `/proto/staff` 工作台係兩個介面入口，權限同由 server `OrgAccess`／`mayWorkDesk` 裁定。",
        ],
    },
    "vendor-connie": {
        "matchOldId": "p9",
        "personaCanonIds": ["connie"],
        "qcPhones": ["+85290000019", "+85290000020", "+85290000021"],
        "storyRefsT": ["T4-3", "T4-4", "T3-2"], "storyRefsB": ["2.1", "2.2", "2.3", "2.4", "2.6", "2.7", "2.8", "4.1", "4.2"],
        "flowIds": ["merchant-ops", "competition-register", "exhibitor-day"],
        "titleZh": "商戶、機構與活動主辦方（Connie 葉詠詩原型）",
        "enName": "Merchant · Connie Yip (Course Provider & Organiser)",
        "backgroundAdd": [
            "七個預定義 persona 入面嘅商戶代表就係 `connie` —— **Connie Yip 葉詠詩**，35 歲，北角芭蕾舞學校共同創辦人（兩間分校：北角同太古，約 300 名學生同 6 位導師——`personas.json` 註明呢啲營運數字係參照 SOW `流光芭蕾舞學院` 樣本嘅虛構設定）；佢亦每年 10 月搞一個兒童芭蕾公開賽，兼且係 ECA Expo 嘅參展商。佢而家嘅辦公工具係 **Excel、WhatsApp Business、轉數快 FPS 同 Instagram**；平日喺 MacBook Air 做後台，喺舞蹈室地板就拎 iPhone 回覆。模擬週設定喺 2026 年 5 月 11–17 日（同 Agnes 嘅展會週同一個星期，但由商戶角度睇）。",
            "Connie 嘅 quote 直接點出商戶三大痛：`我要少啲 no-show、少啲對數，多啲真係啱我哋嘅家長`（少啲放飛機、少啲對數、多啲真係啱我哋嘅家長）。佢嘅紅線係：**蠶食利潤嘅手續費（Fees that eat her margin）、法律上唔用得嘅家長資料（Parent data she cannot legally use）、兼職員工覺得複雜嘅工具**。注意呢度嘅 Connie 商戶係課程供應商老闆，同 `LISTEN-028` 入面被移除嘅 Figma-only 專家「Miss Connie」**係兩個完全唔同嘅對象**（下面「人物同名釐清」會專門解釋）。而佢參展 ECA Expo 嗰部分（展位 leads、集印章、遙距排隊等）屬展覽模組 Phase 2 範圍；課程刊登、場次、比賽、核銷、結算先係 Rev E T4 嘅核心交付範圍。",
        ],
        "uxAdd": [
            {
                "title": "商戶權限四角色與結算四狀態：點樣真正減少對數（OrgAccess ＋ CommerceEnums）",
                "body": "預定義 `livingos` 商戶角色規格（Portal Users）分三級：`Owner`（完整機構存取——財務同員工管理）、`Admin`（內容同營運——刊登、場次、報名、評價）、`Teacher`（只限自己嘅場次同名冊——`Limited access to own sessions/roster`）；連同核銷用嘅 `scan_only`（阿文），構成代碼 `OrgAccess.cs` 同 `CatalogueEnums.cs` 嘅四種後端角色 **`owner, admin, teacher, scan_only`**。設置員工權限嗰陣系統唔准由員工表單指派 `owner`，亦唔會幫已有帳號嘅人靜靜雞改姓名（後端測試 `PortalStaffAddTests` 有專門案例驗證 `name: 唔應該改名`）。財務對數方面，`CommerceEnums.cs` 的 **`SettlementStatus` 四個結算狀態**為 `open → calculated → approved → paid`（開啟核對 → 已計算 → 已審批 → 已撥款），對應合約畫面 `t4-04 撥款結算` 同 Connie 設計含義 `Settlement reports that reconcile orders, refunds, fees and payouts`（對齊訂單、退款、平台費同實收撥款）。Connie 最在意嘅「少啲對數」就係靠呢條清晰狀態鏈，而唔係每月喺 Excel 對幾百條 FPS 轉數截圖（`flows.json` `merchant-ops` 同 `ux-story-audit` 引用 Connie 原話都指向同一目標；另 `O-111` 曾指出家庭「冇上到」狀態傳到商戶項目嘅連結問題於 11 月修復，證明跨角色狀態同步係持續打磨緊嘅範圍）。",
                "routes": ["/proto/me/partner", "/proto/partner/submit", "/proto/matches/mine"],
                "figma": ["v73-mine-09"],
            },
            {
                "title": "專家與影片內容的客戶定案 L1–L3：比 Figma 初期更準確嘅資訊架構（LISTEN-017/018/019/033）",
                "body": "呢個係過往客戶指示改寫設計嘅經典案例，商戶同內容夥伴一定要跟住呢套規則上架內容：① **L1 公共專家影片頁（`/proto/experts`）**——**寬橫幅推薦影片卡（wide landscape cards）**，排序由**後端算法**決定（`LISTEN-018`：好似 WeChat 公眾號主頁咁係算法推薦，**唔可以喺瀏覽器硬編碼排序**），而且 **`LISTEN-033`（12 月 8 日後續指示）明確收窄 L1：每位專家只顯示最新嗰一條影片，專家之間按最新日期由新到舊排**（後端 `recommendationExperts: 14` 對 `recommendationVideos: 14` 已核實）；② **L2 專家主頁／頻道（`/proto/experts/[id]`）**——**兩欄窄橫幅卡（narrow landscape cards in 2 columns）**，顯示**呢位專家全部影片**（`ALL that expert's videos`），按最新到最早倒序排（`LISTEN-017/018/033` 講明窄卡係放喺專家主頁入面，唔係放喺 L1 公眾 feed！呢個亦釐清咗點解「專家目錄 `/proto/expert-directory`」同「專家影片主頁 `/proto/experts`」係兩個唔同頁面）；③ **L3 全屏直向影片播放器（`/proto/experts/[id]/[videoId]`）**——全屏 vertical portrait player，**向上／向下掃切換影片**：由 L1 入嚟掃嘅隊列係 L1 推薦隊列（每專家一條最新片），由 L2 入嚟掃嘅隊列只係嗰位專家自己嘅影片隊列；**撳直向播放器上嘅專家頭像會入去 L2 專家主頁**；**撳返回（Back）保留原出發來源同隊列**（`Back preserves origin`——有專門測試 `expert-player.test.ts`、`nav-trail.test.ts` 驗證！）。",
                "routes": ["/proto/experts", "/proto/experts/[id]", "/proto/experts/[id]/[videoId]", "/proto/expert-directory"],
                "figma": ["lion-08"],
                "specNote": "Figma 畫廊中嘅專家卡片畫面未必完全表達呢套 L1/L2/L3 行為規則——呢套互動以已核實嘅 owner `LISTEN` 記錄同自動化測試為準，呢個正正係 LISTEN-012「明確後續指示先可以 supersede 原設計期望」嘅具體例證。",
            },
            {
                "title": "內容資產誠實規則：一個共用模板、冇白霧、缺文案標「待補」、刪除純設計假專家",
                "body": "商戶／專家上架影片同卡片仲有一系列具體客戶指示（`customer-instructions.json` 與 WhatsApp 消化檔案）：① `LISTEN-032` —— **所有影片只准用同一套模板系統**（一個共用直向 render path `PortraitHero` 加寬、窄兩個橫向渲染器；保留原 Canva 分層順序、遮罩同幾何比例，**唔係**將所有專家強行套入同一個死方框，來源特定圖像同量度變體屬模板入面嘅 data），並移除錯誤出現嘅模板分叉（例如 Vinic 卡畫風完全唔同嘅問題）；② `LISTEN-030`／`035`／`034` —— 徹底清除所有寬卡、窄卡、封面同作者相嘅**白色／杏仁色白霧（white haze）**（連 Gary Wong 卡角白霧都點名修正），保留真正分層素材、用抗鋸齒（antialiasing）處理邊緣唔模糊設計；③ `LISTEN-031`／`026` —— 專家形象相要揀乾淨客戶來源相或精選影片幀，唔好再用導致本人唔似樣嘅差相，並將已驗證嘅 Damas 原版分層處理推廣到 Fung Sir 等其他專家；④ **缺文案唔准作**——WhatsApp 消化檔案記錄當時全部 28 條已配對完成清單影片**仍然欠已批准專家描述文案**，規則係顯示細細個 **`待補`** 標籤並保持體驗可用，絕不虛構專家簡介；時間戳亦要誠實（`LISTEN-033`）：真實供應日期直接用，經 owner 批准估算嘅編輯時間要**標示 `約` 字**同唔覆寫審計時間戳（`generated dates display 「約」`）。⑤ `LISTEN-028` —— **純 Figma 出現過但冇客戶內容支撐嘅假專家身份要清走**：客戶點名移除 **Miss Connie**（其三條 CMS 影片記錄經審計 soft-delete 退役）同冇內容嘅後端示範檔 `黃嘉敏`，但**保留有真實內容嘅專家 `陳敏儀` 同 `陳思穎`**（即使佢哋個別冇標「Final」檔案都唔准誤刪），並且移除 seed 路徑確保重啟服務後唔會死灰復燃（`restartVerified: true`）。呢條指示直接避免咗媽媽喺專家頁撳到一位「假專家」空頭像嘅困惑！",
                "routes": ["/proto/experts", "/proto/expert-directory"],
                "figma": ["v1-play-activity-detail"],
            },
            {
                "title": "目錄篩選維度與打風改期對家長嘅通知責任",
                "body": "預定義公共目錄 `4.1` 畀咗商戶一個好實在嘅曝光框架：分類 `academic/sport/music/art/leisure` 五大 tab、**42 個子分類**（如 reading_speech、maths、fencing、piano、ballet、food 等）、**10 個年齡帶**（由嬰兒 `m1_3`…到青少年 `y15_18`，覆蓋 1–216 個月）、**6 個價格桶**（`p0_100` 至 `p1000_up`，連續篩選上限可到 HK$2000 同 `freeOrLowCost` 免費低費旗標）、比賽級別（`hk_open, district, school_sector, greater_bay_area, overseas`）、特色標籤（`summer_class, family_friendly`）、快速時間晶片（`today, tomorrow, this_weekend, next_weekend, holiday`）同 **8 個香港節日篩選**（農曆日期已按 2025–2030 計算，如清明、復活節、聖誕、新年等），排序支援 `newest`（預設）、`price_asc`、`price_desc`。商戶填好結構化分類同場次後，遇到紅雨或八號風球喺商戶後台「今日」標記課堂 `照常／暫停／改期`（`merchant-ops` flow 第 6 步）——呢個動作直接連去媽媽手機上嘅日程狀態（未接入 Aimeee 目錄嘅機構舊班則喺家長日曆顯示 `「請向機構確認」` 同 `「冇上到 / Did not attend」` 狀態，預定義 `typhoon-morning` flow 與 `3.3` `DidNotAttend` 狀態互相對應）。",
                "routes": ["/proto/courses", "/proto/matches", "/proto/play/activities"],
                "figma": ["v1-competition-category-filter", "v1-play-age-filter", "v1-play-district-filter"],
            },
        ],
        "howOthersHelpAdd": [
            "商戶導師（`org_teacher`，如 LivingOS 測試人物 `黃老師` `9000 0020`）：導師只需喺自己場次同名冊範圍工作，幫手記錄出席同學員學習故事，唔會誤入商戶財務結算頁搞亂數。",
        ],
        "boundariesAdd": [
            "私隱與轉介同意：`connie` 紅線 `Parent data she cannot legally use`（PDPO 私隱條例約束）——只有家長喺商戶頁面／活動登記時**明確剔選同意**先可以成為商戶可聯絡嘅名單（同意須註明指定商戶名稱），核銷成功本身不等於自動獲得無限市場營銷授權；`理財轉介` 類別更規定 marketing consent 與 referral consent 分開兼預設關閉（T5-4）。",
            "Figma-only 人物清理紀律（LISTEN-028）：設計師為演示畫出嚟嘅假名字（如 Miss Connie）若冇真實專業內容，唔應該上線俾媽媽誤信；但清理時必須經審計 soft-delete 並保留真實有作品嘅專家。",
        ],
    },
    "admin-clinical": {
        "matchOldId": "p10",
        "personaCanonIds": [],
        "qcPhones": ["+85290000101", "+85290000102", "+85290000103", "+85290000104", "+85290000105", "+85290000106", "+85290000107", "+85290000108"],
        "storyRefsT": ["T4-4", "T3-2"], "storyRefsB": ["1.1", "1.2", "1.4", "1.5", "1.6", "1.7", "1.9", "1.10", "1.11", "1.12", "1.15", "3.7", "4.2"],
        "flowIds": [],
        "titleZh": "平台後台 8 種角色、醫護審核與治理",
        "backgroundAdd": [
            "`livingos` 預定義後台權限明確定義咗 **8 個後台角色**（`User Roles → Platform Administrators (8 roles)`），而且 LivingOS `hosts/aimeee.yaml` 亦為呢 8 個角色各自準備咗一個排定測試帳號（`+852 9000 0101` 至 `0108`）——呢個對照令每一個後台崗位都可以獨立做權限正路同越權拒絕測試（例如 LivingOS T4 審核用 `Super Admin` 行正路、用 `Editor` 同普通「家庭 admin」做拒絕對照，證明**家庭 admin 唔會因為屋企職級高就入到平台後台**）。後台頁面入口喺獨立嘅 `apps/admin`（24 條路由，LivingOS 手冊 T4-frontend-admin 記錄 24 route 28 圖），唔喺家長手機 `/proto` 入面。",
        ],
        "uxAdd": [
            {
                "title": "後台 8 角色職能表（預定義崗位 × LivingOS 排定帳號 × 實際權責）",
                "body": "下表連接 `livingos` 規格嘅職能說明與 `hosts/aimeee.yaml` 嘅排定測試人物，方便產品、設計同測試同事對號入座：① **Editor**（測試帳號 `90000101` `editor`）：內容管理（`1.1`）、專家（`1.8`）、升學日期（`1.5`）、學校（`1.13`）、來源（`1.14`）、畫面審核（`1.3`），亦參與醫療簽核相關編輯協作（`1.6`）——負責日常內容上架，**無權批臨床安全卡**。② **ClinicalReviewer**（`90000102` `clinical_reviewer`）：安全卡（`1.4 Safety Cards`）、分流規則（`1.7 Triage Rules`）、求助熱線（`1.9 Hotlines`）、臨床簽核（`1.6 Signoffs`）——所有救命紅旗文案同熱線號碼嘅專業守門人。③ **CommerceAdmin**（`90000103` `commerce_admin`）：機構／課程上架審批（`1.2 Listings Approval`）、商業規則（`1.10 Commerce Rules`）、會員級別（membership tiers）——確定商戶收費同會員方案嘅商務執行者。④ **ComplianceOfficer**（`90000104` `compliance_officer`）：審計日誌（`1.11 Audit Log`）與**資料當事人請求（`1.12 Data Requests`，即 GDPR／PDPO 合規嘅匯出與刪除個案）**——媽媽喺 App 私隱設定撳「匯出／註銷」之後，後台對口處理嘅合規崗位就係呢個角色，而**唔係**叫一位普通 Editor 去睇晒人哋嘅私隱申請！⑤ **Support**（`90000105` `support`）：客服會員查詢（`1.15 Support Lookup`）——協助搵會員基本狀態回答家長求助，職權遠窄於 SuperAdmin。⑥ **SuperAdmin**（`90000106` `super_admin`）：全部後台權限。⑦ **ServiceOps**（`90000107` `service_ops`）同 ⑧ **PlatformFinance**（`90000108` `platform_finance`）：規格明確註明呢兩個屬 **`(Placeholder for operations)`／`(Placeholder for finance)` 預留崗位**——即係連後台角色設計都老實標明邊啲職能仲係預留位而唔係已細化職責，呢種誠實態度同 LivingOS 手冊原則一致。",
                "routes": ["/proto/me/settings/privacy", "/proto/wishes"],
                "figma": ["feedback-list-add"],
            },
            {
                "title": "簽核空白同「AI 答案唔係人類裁決」：手冊必須記錄嘅治理真相",
                "body": "WhatsApp 客戶證據消化檔案（`whatsapp-digest-20261206.md`，整理自 2026-07-07 至 12-05 嘅 `WhatsApp Chat with Bernard + Agnes aimeee.zip`）同 LivingOS T3／T4 合約故事揭露咗三個影響媽媽信任嘅關鍵治理事實：① **所有 11 張 founder 決策卡同 22 張 clinical 決策卡嘅簽核欄全部係空白（`WA-1378`）**——即係話呢批文件仍然係**提案（proposals）而唔係正式簽批規格**；當中 G-237／G-239／G-240 等缺口亦曾被引用或缺失。危機用語、分流閾值、熱線號碼、執照資格、醫院規則同年齡帶必須由具名合資格人士（named qualified reviewers）簽核。② **AI 嘅建議唔等於客戶裁決（`WA-1821`–`1822`）**：曾經出現過一個人類圖 `判定不做` 嘅 chip，後來確認嗰句「判定不做」其實係 AI 輸出、即刻被客戶推翻——所以任何設計決定必須追溯係人類客戶原話（quote＋日期）定 AI 代寫嘅提案，本手冊嚴格將「Owner／Agnes／Michael 已批准裁決」同「AI 推導／舊方案提案」分開標註。③ **臨床簽核帳戶 placeholder 風險**：合約故事 `T3-2` 同 `T4-4` 嘅 `Accept` 同時記錄 `signed_off` 前不可 `published`，但附註 **`簽核帳戶仍為 placeholder（T1 §2 open risk）`**；LivingOS 12 月 13 日審核亦見到 24 個後台路由入面部分寫入端點連接狀態不一（當時 `/admin/signals` 無 endpoint 等）。而家代碼入面確實已有 `Admin/Weeks/Submit|Update`、`Admin/PregnancyTexts/Review|Set` 等簽核端點——但上線前必須確認真正合資格嘅 `ClinicalReviewer` 帳戶已建立並實際執行簽核，唔可以長期靠 placeholder 帳號通過 `signed_off`！④ **群體數據私隱**：WA 開放決策紀錄明確提出 **`cohort suppression below 20 people`**（少於 20 人嘅細分群組統計要壓抑唔顯示），避免喺少數人地區或特殊需求群組入面反推出個別家庭身份。",
                "routes": ["/proto/parenting/pregnancy", "/proto/me/settings/privacy"],
                "figma": [],
            },
        ],
        "boundariesAdd": [
            "資料保留期矛盾要留神：WA 開放決策指出「有設計說回覆後即時刪除資料，會員設計卻宣傳 21／45／90 日或永久記憶（permanent memory）」，兩者並未收斂成單一資料保留政策——手冊將其列為產品同合規必須共同裁決嘅已知缺口，唔會向用戶單方面承諾「即時刪除」或者「永久記憶」。同樣 `HK-region hosting`（香港地區託管）同「唔用於模型訓練」只係兩條單項承諾，並唔能夠自動回答保留幾耐同邊個可以查閱嘅問題。",
        ],
    },
}

JOURNEYS_EXTRA = [
    {
        "id": "j13", "title": "Mei 的一個星期日與星期三：冇數據都要入到公益活動，仔女有擔心有免費出路",
        "actors": ["mum", "grand", "vendor", "admin"], "status": "預定義流程為主（後端部分端點在、手機獨立畫面未齊，如實標示）",
        "userStory": "身為一個月得 5GB 預付數據、星期一要返收銀星期三晚要做清潔嘅單親媽媽，我希望社工張海報一掃就幫 Hei 報到免費嘉年華、張飛冇網都出示到，而當老師話佢坐唔定嗰陣有一條免費唔賣廣告嘅求助路，以便我唔使因為窮或者冇數據就被擋喺資源門外。",
        "background": "Mei 嘅兩個預定義觸發場景（`foundation-event` 同 `worry-to-support`）都發生喺同一個月：星期六係社工推薦嘅免費兒童情緒嘉年華，而星期三佢預付卡嘅 5GB 數據就會用盡；另一日老師喺學生手冊寫 Hei「坐唔定、混亂字詞（讀寫困難跡象）」。呢個故事將三條預定義流程（`foundation-event`、`lite-mode`、`worry-to-support`）同 `typhoon-morning` 嘅 SMS 後備串成一條完整人生故事。",
        "painPoints": [
            "舊手機 64GB 快滿，下載新 App 要先刪相刪片，令人未開始就想放棄。",
            "數據第 20 日用盡後，常見 App 一直轉圈唔話原因，媽媽以為冇通知其實只係冇網。",
            "公益活動如果張飛寫住「慈善贈票」，喺門口俾人打量會傷自尊。",
            "收到老師負面評語後，上網搜尋十居其九係收費評估中心或者補習廣告，越睇越無力。",
        ],
        "steps": [
            {"who": "mum", "title": "社工海報 QR → 手機網頁免安裝登記", "detail": "星期六社工俾一張兒童情緒嘉年華海報 QR（或短連結）。Mei 喺圖書館 Wi-Fi 用手機瀏覽器掃開，唔使下載 App，用手機號碼一分鐘填好 Hei 嘅基本資料完成登記（flow `foundation-event` 目標）。", "route": "/proto/matches"},
            {"who": "system", "title": "生成外觀普通嘅電子門票（零施捨標記）", "detail": "票券頁顯示活動名、日期時間、地點同入場 QR／姓名，與一般付費門票用同一個視覺模板（`free and paid tickets look identical`）；支援「出示模式」放大 QR／條碼俾門口掃，並且預載本機離線票券。現行 `/proto/matches/orders/[id]` 嘅離線票券規則即係呢個體驗嘅核心技術基礎。", "route": "/proto/matches/orders/[id]"},
            {"who": "mum", "title": "星期三數據用盡：切慳數據模式、靠本機快取與 SMS 後備", "detail": "預定義 `lite-mode` 設計入面，Mei 喺「設定 › 慳數據模式」開啟慳數據模式：大圖同資源包改為 Wi-Fi 先下載、提供本機快取清理；數據用盡後 App 顯示上次同步時間並誠實說明未能連線原因，停課卡按 T2-6 `Accept` 走 SMS 後備提醒。注意：呢個獨立慳數據手機頁目前屬預定義規格待接入（現行 169 路由未見 lite 頁），現行可先用嘅係離線票券與本機紀錄佇列。", "route": "/proto/me/settings"},
            {"who": "grand", "title": "星期日外婆幫手湊孫去活動門口", "detail": "媽媽早排輪咗更或者要加班時，將活動時間同地點放喺家庭共用日程；婆婆（黃家婆婆原型）喺自己大字體介面睇到地點同注意事項，到場直接出示電子飛或者報名冊核對姓名（`出示模式，or gives her name`）。", "route": "/proto/grandparent"},
            {"who": "mum", "title": "老師手冊留言後撳「我有啲擔心」", "detail": "手冊寫住坐唔定、字詞混淆，媽媽影相入待確認收件匣將相關評估日期記低（未確認唔入曆），並喺孩子檔案開啟「我有啲擔心」揀「專注」同「讀寫」（對應 `attention` 等主題）。系統展示去標籤化說明：呢啲跡象可能有幾種成因，重點係下一步搵啱人評估同支援。", "route": "/proto/calendar/inbox"},
            {"who": "admin", "title": "後端擔心紀錄與轉介路由 → 學校 SENCO 與 NGO 免費名單", "detail": "後端已具備 `Families/Children/Worries` 加密 CRUD 與 `sen` 權限矩陣保護（姐姐、祖父母、司機睇唔到，亦永不攞去做課程推薦）；預定義畫面流程接著俾出學校 SENCO、MCHC／家庭醫生／衛生署評估途徑與 NGO 名單、向學校約會面嘅短書信範本，以及「今晚試吓」做功課切短段＋活動休息嘅微方法。專屬 `/proto` 畫面尚待接入（本手冊明確標示呢個 gap）。", "route": "/proto/parenting"},
            {"who": "mum", "title": "今晚三分鐘「攰版」親子小遊戲收尾", "detail": "夜晚 22:00 做完清潔返到屋企，佢冇力做 30 分鐘教材，打開任務包揀短步驟／「攰版」方向（T3-2 預定義版本概念），玩 3 分鐘有台詞嘅小遊戲，小朋友唔配合就用「孩子還不想做？」溫和退路——唔會有打卡連勝中斷嘅責備。安全與情緒支援功能保持免費唔鎖。", "route": "/proto/tasks", "figma": ["task-03-day1-face"]},
        ],
        "timeSaved": [
            "免安裝一分鐘網頁報名慳返清手機記憶體裝 App 嘅 15–30 分鐘（推論估算），亦慳咗社工逐個家庭手把手教裝 App 嘅時間。",
            "SEN 轉介路線一次過列明（SENCO→評估→NGO）加埋老師約見信範本，省去家長自己喺網上搵格式寫信同逐間打電話問收唔收費嘅幾個鐘。",
            "慳數據模式下資源預先喺圖書館 Wi-Fi 下載：免卻數據超支後買額外數據包嘅開支（直接慳錢＝慳返搵錢補貼生活嘅壓力）。",
        ],
        "othersHelp": [
            "社工與 NGO：作為信任起點派發 QR 海報，並且因為產品唔會貼「慈善對象」標籤，社工推薦嘅資源家長更肯接受。",
            "學校 SENCO 與老師：收到格式清晰嘅會面請求信，並且家長已經試過兩星期具體小方法（`worry-to-support` 兩星期 opt-in 跟進），家校溝通質素高好多。",
            "祖父母：提供實質託管同交通協助，透過大字介面讀到已核實嘅日程而唔使媽媽晚班中打電話指揮。",
            "平台營運後台：上架 `待補` 標示嘅免費資源時保持內容真實，仲可以喺後台將免費低收費資源打上 `freeOrLowCost` 標籤方便基層篩選。",
        ],
        "fallback": [
            "完全冇網絡：已保存票券離線出示＋姓名名單核對雙保險；`lite-mode` 規格要求顯示本機資料日期同未能同步原因，唔轉無限圈圈。",
            "SEN 輸入錯誤或超出權限：後端 `Worries` 端點拒絕未授權寫入（如 `sen.write` 缺失）；頁面如實顯示權限說明而非假成功。",
            "公益活動名額滿：即時喺頁面話明額滿／報名已截止（server 名額狀態），並提供同類免費資源入口，唔好俾家長白跑一趟會場。",
        ],
    },
    {
        "id": "j14", "title": "凌晨 02:10 陣痛與不可預測嘅轉變：Karen 嘅離線生產卡同「我哋有變化」",
        "actors": ["mum", "dad", "nanny", "system"], "status": "部分現行路由＋預定義關鍵流程規格（誠實標示實作狀態）",
        "userStory": "身為第一次生 BB、凌晨開始陣痛又住將軍澳要去公立醫院嘅媽媽，我希望撳一個掣就有產房電話、司機睇得明嘅中文路線同執好嘅待產包；而如果人生最壞嘅情況發生，我希望 App 識得即刻靜落嚟陪住我、唔再彈賀卡同廣告。",
        "background": "呢條旅程將 Karen 最光輝嘅一天（`birth-day`）同最黑暗嘅可能性（`pregnancy-change`）並排寫——因為真正以媽媽為本嘅設計唔係只設想順利嘅劇本，而係為最脆弱嘅兩條分支都準備好出口。現行 Capacitor 已經有孕產準備 `/proto/parenting/prep`、checklist 與 server `birth-plan` 端點、階段轉換後嘅行政清單同共享寶寶日誌；而 `我要生喇` 單卡聚合與 `我哋有變化` 全家庭原子煞停開關喺預定義 `flows.json` 有明確互動規格，手機專屬流程頁仍待實作核實。",
        "painPoints": [
            "產房地址喺官方網站寫英文，臨急叫 Uber／的士嗰陣司機問中文地址，媽媽陣痛中答唔到。",
            "待產包喺房間衣櫃、證件喺文件袋、入院通知單喺訊息裏，三人各自執容易漏咗其中一樣。",
            "太太喺產房生緊 BB，屋企群組親戚不停問進度、發祝賀貼紙，爸爸喺中間被轟炸。",
            "若胎兒流產或早產入 NICU 特別護理，手機繼續收到「孕 39 週 BB 準備好出世喇」推送同母嬰店折扣，對父母係殘忍嘅二次打擊。",
        ],
        "steps": [
            {"who": "mum", "title": "產前三週預先填寫醫院、路線與清單（現行 prep 已可用）", "detail": "Karen 喺 `/proto/parenting/prep` 核對待產清單、出生計劃（birth-plan 家庭自寫清單）同入院文件；預定義生產卡要求喺呢個階段設定埋醫院產房電話、中文路線說明同緊急聯絡人，並將證件副本存喺 `/proto/me/documents`（10 MB 內 PDF/JPG，加密唔俾 AI 讀）。", "route": "/proto/parenting/prep"},
            {"who": "system", "title": "預產期與孕期狀態由 server 同醫護簽核支撐", "detail": "孕週與倒數由 server 按預產期（280 日）同香港日期計；孕期每週資訊必須 `weekContentStatus == 'signed_off'` 先顯示，未經醫護簽核寧願顯示「準備中」。紅旗規則（例如胎動明顯減少）喺 AI 文字前離線執行。", "route": "/proto/parenting/pregnancy"},
            {"who": "mum", "title": "02:10 陣痛：`我要生喇` 離線總卡與宮縮計時（預定義 flow `birth-day`）", "detail": "喺預定義生產卡 UX 入面，媽媽（或床邊嘅 Marcus）撳「我要生喇」：宮縮計時記低陣痛間隔；同一畫面一撳致電產房、顯示大字中文路線俾司機睇、列出「隨身手袋／證件袋／BB 衫」核對勾，並一撳向指定親人發出已出發通知——全部離線工作。現行 `/proto/parenting/prep` 提供清單基礎，聚合式生產卡屬預定義流程待接通設計。", "route": "/proto/parenting/prep"},
            {"who": "dad", "title": "Marcus 接手外勤同通訊靜音，媽媽專心生產", "detail": "`Pushes pause` 設計暫停一般孕期提醒轟炸；Marcus 喺共享日程改期未來三日工作，喺 Talk 線程統一報平安（親友只需睇一條線程更新，唔使媽媽逐個群組覆）。", "route": "/proto/talk"},
            {"who": "nanny", "title": "出院返屋企後：陪月同爸爸喺共享日誌接住夜更", "detail": "爸爸或媽媽撳「寶寶出世喇」（預定義轉換步驟），育兒中心轉入寶寶階段，原孕期紀錄保留唔刪（Figma 畫面 `yuer-p01` 概念同現行育兒階段切換）；28 日合約陪月喺零底欄 `/proto/nanny` 記奶量換片（44pt 朗讀圓碟幫手聽警號），Marcus 負責 42 日內出世紙登記清單（`BB 出世後要辦嘅事`），媽媽夜奶撳「同上次一樣」。", "route": "/proto/nanny", "figma": ["yuer-p01", "yuer-babyhome"]},
            {"who": "mum", "title": "另一條分支：如果撳下「我哋有變化」——即時靜音與哀傷支援", "detail": "若發生流產、死胎或 BB 需特殊護理，媽媽本人或者 Marcus 都可以觸發 `我哋有變化`（預定義路徑 `/pregnancy/changes`，確認彈窗同「寶寶出世喇」嚴格分隔並經醫護審詞，離線觸發同步生效）。系統原子式喺**全部家庭成員裝置**停止孕期內容、週推送、嬰兒產品優惠、里程碑慶祝同分享提示；頁面只顯示醫院／母嬰健康院跟進、哀傷及圍產期情緒支援與 **18111**（電話離線已 cache、冇任何推銷）；之後由媽媽決定暫停、私下保留回憶或刪除孕期檔案（刪除必確認、不復活）。", "route": "/proto/parenting"},
            {"who": "mum", "title": "之後情緒照顧：自願 EPDS 與媽媽私密日誌長期陪伴", "detail": "媽媽隨時可以自願進入 `/proto/parenting/mood` 做 EPDS（自傷相關答案觸發危機卡置頂，任何家長或陪月都睇唔到佢嘅個別答案）；日常亦可用媽媽日誌記低自己身體恢復（`/proto/parenting/mum-log`，server 只回本人行）。佢收返嘅係主動權同安靜。", "route": "/proto/parenting/mood"},
        ],
        "timeSaved": [
            "離線生產總卡慳返陣痛當刻上網搵產房電話、翻相簿搵入院文件同打字俾的士司機嘅混亂 10–15 分鐘（推論估算）——將「記住十件事」變成「撳一個掣」。",
            "一條家庭狀態線代替向十幾個親戚群組報平安：Marcus 喺一處更新狀態，大家各自睇到，媽媽產後唔使拎電話應付訊息轟炸。",
            "`我哋有變化` 一次過自動停晒所有相關推送同優惠：媽媽唔使喺最傷心嘅時候逐個 App 去撳「取消訂閱」、關通知權限、刪除購物車或封鎖推廣——**呢個係慳時間之外更重要嘅「免除痛苦成本」設計**。",
        ],
        "howOthersHelp": [
            "爸爸 Marcus：由產前一起設定生產卡、陣痛時攞住電話操作讓太太專心呼吸，到生產後負責外勤文件同陪月交接——每一步都喺預定義流程或現行角色權限入面有明確位置；若太太太難過唔想碰電話，佢有權代為觸發 `我哋有變化`。",
            "陪月（陳姐）：出院後 28 日內承擔初生夜更紀錄與基礎紅旗觀察，減少媽媽夜間要一直瞇眼留意嘅負擔。",
            "醫護審核人員（ClinicalReviewer）與社福熱線：產科危機用語同 `我哋有變化` 頁面文案**必須由具名臨床審核者簽批**（同我哋記錄嘅「簽核帳號不可長期 placeholder」風險直接相關），後續服務名單規格要求每季度核實（`Support directory verified quarterly`）。",
            "母嬰健康院與公共哀傷輔導服務：保持為專業主渠道，App 唔替代輔導員，只負責喺最安靜嘅時刻將正確電話號碼放到手邊。",
        ],
        "fallback": [
            "生產當刻手機完全無網：生產卡設計以本地 cache 存放醫院電話、路線文字同清單；核銷／日誌類寫入走離線佇列，同步前本機顯示準確記錄時間。",
            "`我哋有變化` 離線觸發時：本機即時停止該裝置推送與孕期視圖，其他家庭成員裝置於下次連網同步時一齊停止（規格原文 `Works offline; takes effect on sync`——手冊如實指出離線嗰刻其他裝置需待同步先收到停止指令呢個細節！）。",
            "刪除孕期檔案操作不可還原，畫面必須二次確認；若用戶選擇「私下保留回憶」，則資料保留但所有提醒與公開分享入口保持關閉，除非用戶日後主動要求重新開啟。",
        ],
    },
]

# Disambiguation & scope datasets used in build.py
TRANCHE_MODULES = [
    ("T2", "帳戶基礎 Account foundation", 10, "T2-frontend-account · T2-backend-account", "家長與姐姐核心帳戶、檔案、權限與登入"),
    ("T2", "AI 家庭行事曆及交接 Family calendar & hand-offs", 16, "T2-frontend-calendar · T2-backend-calendar", "共享日程、交托、摘要、停課與通知"),
    ("T2", "照顧者模式 Carer modes", 6, "T2-frontend-carers · T2-backend-carers", "姐姐／陪月／祖父母／司機／青少年角色殼"),
    ("T2", "平台服務 Platform services", 9, "T2-frontend-platform · T2-backend-platform", "版本、健康檢查、更新與系統服務"),
    ("T3", "AI Chatbot、專家資源、任務包 Chatbot, expert resources, task packs", 16, "T3-frontend-chatbot · T3-backend-chatbot", "Aimeee 助理、安全分流、專家與 L1 任務包"),
    ("T3", "天賦報告（Human Design）Talent report", 5, "T3-frontend-talent · T3-backend-talent", "成人報告（D2 兒童不做人類圖定型紅線）"),
    ("T3", "學校 Schools", 6, "T3-frontend-schools · T3-backend-schools", "學校名錄、篩選、詳情與比較"),
    ("T3", "升學 Admissions", 10, "T3-frontend-admissions · T3-backend-admissions", "PN／P1／升學決策與日程"),
    ("T4", "玩樂／機構／課程 Activities, institutions & courses", 13, "T4-frontend-activities · T4-backend-activities", "發現目錄、課程活動詳情與報名"),
    ("T4", "比賽 / Competitions", 6, "T4-frontend-competitions · T4-backend-competitions", "比賽詳情、多孩報名、票券與證書"),
    ("T4", "商家模組＋後台 Merchant module & back office", 12, "T4-frontend-merchant · T4-backend-merchant · T4-frontend-admin · T4-backend-admin", "商戶 `apps/partner`（14 頁）＋平台後台 `apps/admin`（24 頁）"),
    ("T5", "育兒模組 / Parenting (pregnancy & baby)", 6, "T5-frontend-parenting · T5-backend-parenting", "懷孕、寶寶紀錄與健康篩查"),
    ("T5", "AI 旅遊（Globaleur）/ AI travel", 4, "T5-frontend-travel · T5-backend-travel", "只限 Globaleur 單一旅遊夥伴（現行頁顯示準備中）"),
    ("T5", "邀請及獎勵（米星）/ Invitations & rewards", 4, "T5-frontend-invites · T5-backend-invites", "米星帳本、商城與好友邀請（非家庭邀請）"),
    ("T5", "理財轉介 / Financial-planning referrals", 3, "T5-frontend-finance · T5-backend-finance", "13 Oct Rev E 新增 provisional 模組（只做轉介、冇理財建議）"),
    ("T5", "請工人姐姐 / Hire a domestic helper", 6, "T5-frontend-helper · T5-backend-helper", "13 Oct Rev E 新增 provisional 模組（持牌中介名單轉介）"),
    ("T6", "上線準備及商店提交 / Production readiness & launch", 20, "T6-frontend-launch · T6-backend-launch", "商店提交、私隱／條款 URL、簽署與 TestFlight／Play"),
]

PHASE2_PARKED = [
    ("展覽模組 Exhibition（ECA Expo 行程／地圖／搶優惠／集印章／遙距排隊／展商 leads）", "design doc §10.12、§18.13、`schema/12-exhibition.yaml`；`nav-unreachable.json` 明確記錄 `expo` 等不可達「not a defect — deferred from M1」", "已排除喺 Rev E；但係佢喺 Aimeee 23/9 SOW 入面出現過，排除需要 **Aimeee 書面同意**（`phase-2.md` 同 `feature-inventory.md:172` 均特別標紅呢個法律邊界）。同現行 `/proto/gala` 盛會入口分開理解。"),
    ("首頁 Home 本身（今日／要處理／模組網格）", "`design-doc.md` §10.1、§5.3；`home-page-record.md` §5 與 `O-45`", "Rev E 嘅 `帳戶基礎` 包含登入、家庭設定、角色、孩子檔案、設定同私隱，**Home 本身當時標註 `not quoted`**，以明確標示嘅 teaser 建置（O-45 要求喺 hub 標明 teaser）。現行 `/proto/home` 已實際運作並承載大量 Agnes 新裁決，故需喺第二階段報價或合約變更中正式計價確認。"),
    ("「我的」收藏 Favourites 與相冊 Albums（逐相簿同意）", "`design-doc.md` §10.15、`schema/13-me.yaml`", "Rev E `邀請及獎勵` 只包米星積分、明細台帳、兌換同會員等級。現行 `/proto/me/favorites` 同活動相冊 `/proto/play/[id]/album` 已見於程式碼路由，商業計價同樣屬未列入原報價嘅項目。"),
    ("四顧問分流 Four-advisor routing（家教顧問／理財管家／健康師／心靈導師）", "`design-doc.md` §7.3、§7.4、§10.2", "Rev E 原本只包**一個 AI Chatbot（Aimeee 助理）**連安全分流、專家資源與任務包；將對話分流至四位顧問角色屬未報價 Phase 2 項目。現行代碼 `assistant.json` 已內建呢四位顧問名稱＋`直接問`（justAsk）模式，Agnes 亦裁決 `eee` 先落 `選擇AI` 頁——即係**技術與設計已做、商業歸屬為 Phase 2**嘅典型例。"),
    ("角色世界 Character world、角色 Cast 與 Rig Lab", "`docs/characters/`（cast、world brief、rig spec、rigs）", "報價完全冇提及（not mentioned in the quote）；屬品牌角色資產工作，唔應混入 M1 軟件功能交付帳。"),
    ("章程 Charter 與其未決條款", "`docs/design/charter.md`、`charter.en.md`（O-3、O-4）", "報價冇提及；章程 §4.3 與 §5.7 仍屬 open decisions，設計手冊引用佢做精神原則時須註明未簽核。"),
]

OUT_OF_SCOPE_AND_DEFERRED = [
    "合約 `schedule.json` `outOfScope` 列明：展覽模組；**Globaleur 以外嘅旅遊夥伴**同 App 內旅遊付款；**任何財務建議**或以職業介紹所（EA）身分直接營運；第 2 階段後台延伸（紅隊測試、資料請求隊列自動化、傷害訊號報告）；第 2 階段本地化（**馬來西亞、印尼文／他加祿文（Bahasa Indonesia / Tagalog）工人介面、WhatsApp OTP**）。最後一點特別有意思：雖然印尼／Tagalog 介面屬 Phase 2 本地化範圍，現行姐姐介面已支援英文，而印尼姐姐（如 Siti）未來要印尼文版就屬 Phase 2 本地化合約範圍！",
    "`design-doc.md` 明寫 **Deferred beyond M1（M1 之後才做）**：展覽模組；「一按提交」升學代理（B-zh p16，升學文件自動代交代理）；**Aimeee Club** 同 **KOL 工具**；以及 **DNA／指紋／TQC 夥伴測試**（呢個正正呼應 D2 同現行 `/proto/test/fingerprint` 受保護／退役嘅裁決方向！）。",
    "LivingOS 13 日審核記錄 `理財轉介` 當時線上係 0 個畫面（`fig12` 係用嚟證明「冇」嘅 404 頁，只有 `cost_plans`／`cost_facts` 空表，並註 G-169 冇轉介卡／G-170 延後）——同 Rev E 報價將佢列為 T5 3 人天 provisional 模組之間存在執行與合約口徑差距，手冊將其如實標為 provisional／需 Owner 確認商業與產品狀態。",
    "同樣 `請工人姐姐` 13 日審核記錄家庭 App 半邊冇專屬中介配對端點（畫面資源只 1 圖）——合約畫面清單 `t5-09` 亦自己註明「畫面與流程未有 Figma，屬新需求 provisional」，意指呢兩個 10 月 13 日先加嘅 M1 模組連 Figma 原稿都未曾畫齊，產品規格係新建立嘅需求文件而唔係現成 Figma 圖。",
]

PROOF_OF_DELIVERY_RULES = [
    ("規則 1：用戶到得到、做到嘢先算交付", "Server 做齊、React Query hook 寫好、字串翻譯齊，但**冇任何畫面呼叫到**＝**未交付**。後端 endpoint 以「邊個畫面叫佢」定交付——冇 caller 記未交付；caller 屬另一章節記「未核實（另一章節負責）」，絕不隨便當已完成。呢條規則正正解釋咗本手冊點解將「有後端 Roster／Worries／Pay Requests／Load 端點但冇 /proto 手機頁」嘅項目如實標成「後端在、手機畫面待接入」。"),
    ("規則 2：由行緊嘅 App 生成證據，唔係由 source 寫故事", "手冊截圖必須真機登入行一次流程擷取（家庭 App 430×820 @2、兩個後台 console 1280×800 @1，長畫面標明實際像素高度），API request／response 由行緊嘅 server stack 擷取，唔准由 handler source 抄個假回應貼上去。擷取前要清空持久化 React Query cache（`aimeee.query-cache.v2`），因為 cache 供應會令 sidecar 誤以為「冇 API 呼叫」。"),
    ("規則 3：只有 merged + deployed + pushed 先上帳（ledger）", "未合併、未部署或未 push 嘅分支代碼一律唔寫入交付手冊當作已交付；同時要警惕「線上由未合併 checkout 服務」嘅狀態（12 月 13 日曾發生線上由 `expert-cards-srcRect` 分支服務而唔係 `main`，手冊當時逐章註明咗呢點）。"),
    ("規則 4：证明交付，唔係证明做過（Proof of delivery vs proof of work）", "原話：「截圖證明『做過』（proof of work）；手冊證明『交付』（proof of delivery）。合約要的是後者。」因為合約 **P2 30%（HKD 159,480）** 喺 T2／T3 驗收、**P3 30%（HKD 159,480）** 喺 T4–T6 驗收同商店提交先支付，所以逐 Tranche、逐功能附測試案例 ID（TC／AT-）同真實回應嘅手冊直接關係到項目收款！"),
]

LISTEN_HIGHLIGHTS = [
    ("LISTEN-012", "設計偏差係拒絕關卡（reject gate）", "已交付設計係規格（delivered design is the spec）；除咗有明確後續推翻指示（superseding instruction），否則永遠改 build 遷就設計而唔係改低期望。呢條建立咗 `delivery-gate.json` 與每次畫面審核嘅邏輯；同時解釋咗點解當 Agnes 後續話「任務包用我份新工作簿」嗰陣，舊 Figma 畫面就被合法取代。"),
    ("LISTEN-008 ＋ listening-loop.md", "客戶感到「從來冇被聽見」嘅根治機制（五步閉環）", "五步：1 **Hear**（原話、日期、來源完整保留，唔俾 AI 改寫摘要代替原話）→ 2 **Confirm meaning**（記錄雙方接受嘅意思，唔清就問）→ 3 **Implement**（連結程式碼與生成物）→ 4 **Verify**（有測試同真實 UI 證據先標 `verified`）→ 5 **Remember & review**（`verified` 嘅指示唔可以被代理靜靜雞重新打開；只有新客戶明確指示先可以重開，並記錄 `reopenedBy` 同 `reopenedQuote`）。呢個機制就係防止「AI 無記憶、重做已否決方案」嘅制度答案。"),
    ("LISTEN-015", "Agnes、Edwin、Bernard 係評審者唔係用戶", "原話 `Edwin Agnes Bernard are only evaluators not users at Aimeee` → 座位（Seat）代表工作職能（jobs），唔係評審者私人帳戶。手冊將呢啲人放喺「真實評審者與反饋來源」章節，而唔會將佢哋直接當成普通媽媽用戶 persona 畫入產品假設。"),
    ("LISTEN-017 / 018 / 019 / 033", "專家影片 L1–L3 結構同時間排序定案", "從「誤將 Canva 當完整規格」到「公共 L1 寬卡後端算法 feed → L2 專家主頁兩欄窄卡全部影片 → L3 直向全屏上下掃播放器」，再由 LISTEN-033 補充「L1 每位專家只顯示最新一條片、專家按最新片時間新到舊排；L2 全部片新到舊；估算時間加『約』標記」——完整展示左邊原始 Canva、中間客戶逐步澄清、右邊現行代碼測試鎖定嘅演化。"),
    ("LISTEN-020 / 021", "只有一個任務包：全部取代、唔好合併舊圖", "原話 `直接replace之前所有內容` 同 `there is only one. 任務 … ignore all figma images, and only use these`——L1（18–24 個月）任務包以 Agnes 指定工作簿文字同 `L1 修訂版` 29 張圖原地替換（replace in place）所有舊任務包，絕唔將 Figma 3–4 歲圖混合入去。"),
    ("LISTEN-028", "清除純 Figma 演示假人物，保留真實內容作者", "移除 Miss Connie（3 條 CMS 影片 soft-delete 退役）同無內容 demo 檔 `黃嘉敏`，保留有真實作品嘅 `陳敏儀` 同 `陳思穎`；移除 seed 使重啟後唔復發（`restartVerified: true`）。顯示客戶對「假內容充數」零容忍，但對真實作者保護亦好細緻。"),
    ("LISTEN-025 / 030 / 031 / 032 / 034 / 035 / 036", "視覺資產還原分層、拒絕白霧與單一渲染路徑", "客戶對卡片質感極敏感：拒絕 raster PDF 扁平化破壞分層（`LISTEN-023`）、拒絕拉伸人像（`LISTEN-023/036`）、拒絕白霧（連角落白霧都要清乾淨 `035`）、要求沿原曲線延伸線條而唔係直線硬拉（`024`）、全部影片一套模板系統保留原始分層幾何（`032`）、抗鋸齒（`034`）——呢啲都係設計師同 AI 工程師必須理解嘅設計意圖。"),
    ("LISTEN-037", "Chat 介面改良：鍵盤要收得起、建議要收埋", "客戶原話 `chat UX needs to be significantly improved. Right now there is no way to hide keyboard and the chat window is littered with suggestions` → 加明確收鍵盤掣（原生 `@capacitor/keyboard 8.0.6` `Keyboard.hide`＋瀏覽器 blur 後備，Escape／撳外邊／送出後都收起），並喺對話開始後**自動收起腳本問題、行動磁貼同目錄建議**（留明確 toggle 掣重開），保留安全卡同答案。驗證記錄載明 browser 驗證通過但實體機鍵盤動畫當時 `physicalKeyboardVerified: False`——如實記錄驗證範圍嘅好榜樣。"),
    ("LISTEN-016 / 022 / 001 / 002 / 003", "完整保存客戶交付、重用現有封存檔、唔重新下載、唔入 Git", "對工程同審核工作嘅硬規矩（本手冊全程遵守）：所有客戶交付完整存檔對帳（`016`）；WhatsApp 完整封存解壓去重用 hash 去重（`022`）；已經下載過嘅不要重複下載浪費（`001`）；Figma／Canva 係持續更新嘅 live source，**PNG 快照唔 commit 入 Git 避免 repo 膨脹**（`002`）；連結註冊表與更新暫留喺 Aimeee／Kimi 流程而唔係 LivingOS（`003`）。"),
]

CANON_TENSIONS = [
    ("陪月／姐姐見到幾多寶寶日誌", "合約故事 `T5-1` Accept 寫 `helper 只見自己填過的`（12 月初稿狀態）", "`babyLogs.ts` 現行代碼註釋強調跨照顧者共享當日日誌以確保藥物到達下一更，並只明寫祖父母 `baby_log.read ○ today` 限制；而 LivingOS `3.1` 權限表又寫 `Helper: limited visibility ... see only assigned items`（針對日程）。", "呢個屬照顧安全（防重複餵藥）同早期私隱初稿之間嘅真實取捨。本手冊以現行代碼共享全日日誌為主敘述，同時標出 T5-1 原文差異，**建議 Owner 書面確認姐姐 baby_log.read 範圍（全日共享 vs 自己填寫＋指派項目）**。"),
    ("四顧問入口 vs 單一 AI 合約範圍", "`phase-2.md`：Rev E 只包一個 Aimeee 助理 Chatbot，四位顧問（家教／理財／健康／心靈）分流屬 Phase 2 未報價", "現行 `assistant.json` 已備四位顧問完整文案、`直接問` 模式、`picker` 選擇頁字串，Agnes 亦裁決中央 `eee` 先落 `選擇AI`（PO-029）。", "產品功能按 Agnes 最新裁決落實喺 UX；商務上需喺下一期報價或變更單正式確認四顧問分流計價，避免團隊做咗 Phase 2 範圍但合約收唔到錢。"),
    ("Home 首頁、收藏、相冊與活動相冊", "`phase-2.md`：Home 本身未報價（以 teaser 標示 O-45）、收藏與相冊未報價", "現行 `/proto/home` 為實際首頁核心，`/proto/me/favorites` 與 `/proto/play/[id]/album` 均喺 169 條現行路由中並回 HTTP 200（/mobile 已核實）。", "同樣係「已建已上線 vs 原合約計價缺口」：手冊標明商業邊界，提醒喺 Phase 2 quotation 正式入帳而非當免費贈品沉沒。"),
    ("展覽模組 SOW 有、Rev E 冇", "`schedule.json` `outOfScope` 與 Rev E 排除展覽；`nav-unreachable.json` 註明 `expo` 不可達「not a defect」", "`phase-2.md` 同 `feature-inventory.md` 指出展覽喺 Aimeee 23/9 SOW 入面係有嘅，所以排除必須取得 **Aimeee 書面同意**；同時 Agnes 嘅 persona 同 Connie 嘅 persona 模擬週都圍繞 ECA Expo 16–17 May 設計。", "呢個係商業合約同產品故事之間最大嘅張力之一：設計角色仍然保留展會週以展示產品願景，但 M1 合約暫不做；必須取得客戶書面確認排除或排入 Phase 2 報價。"),
    ("AI 配額數字多版本並存", "早期提案有「每月 50 條問題（50 per month）」、`ai_allowances` 每月扣減（T3-1 初稿），另有「每日 50 個 configurable check-in tokens」同會員廣告 21/45/90／永久記憶", "Owner D3 `All A` 與現行代碼採 server／admin entitlements 每日配額預設 `20/40/120/無限`（`/admin/ai-entitlements`），WA 消化檔案亦明言「舊未簽署每月 50 提案唔應該靜靜雞推翻明確按角色要求」。", "正式產品以 server entitlement 配置為準；本手冊在背景中保留舊數字由來，方便審核人員睇舊 Figma 或舊提案時明白點解數字唔同，而唔會當係 bug。"),
    ("姐姐請假頁只有 leave、休息日 Swap 未接表單", "預定義 `3.4` 三種 Rest Day Changes：`Swap`（雙方同意）、`Leave`（家長批准）、`Statutory holiday`（即時記錄）；flow `helper-rest-day` 有完整 Swap 步驟", "現行 `/proto/helper/leave/page.tsx` 表單提交類型只有 `'leave'`，無 `'swap'`；另有家長端 `/proto/home/family-members/rest-day` 設定頁。", "標明為現行實作與預定義差異：請假已可用，調動休息日雙方接受流程喺姐姐嗰頁未接通，不應喺用戶手冊當成撳得到嘅掣。"),
    ("紀錄保留期與群組抑制", "WA 開放決策：一設計話回覆後即刪 vs 會員宣傳 21/45/90/永久記憶；SEN 加密唔入 AI 上下文（T5-1）", "`3.13` 日常心情氣氛記錄訂明保留 12 個月；文件夾文件永不俾 AI 讀（3.7）；Mum-log 只回本人行。", "文件夾同媽媽日誌私隱明確；但 AI 對話記憶長度未定案——手冊提醒在用戶介面顯示明確保留期限選項，唔好用含糊字眼。"),
]
