TIME_LEAKS = [
    {
        "leak": "① 群組訊息與紙本通告翻查",
        "pain": "WhatsApp、學校 eNotice、老師口頭交代散落十幾個地方，搵返一個日期要好幾分鐘。",
        "mechanism": "通告影相入「待確認收件匣」（`/proto/calendar/inbox`），相片喺上、日期建議喺下，一撳「加入日程」即時寫入全家共享日曆；晚間摘要以最多 12 行總結「聽日要準備」（`/proto/calendar/digest`）。",
        "helpers": "姐姐或爸爸影通告上傳 → 媽媽只負責最後確認；全家人共同睇到已入曆嘅日期，唔使互相轉發截圖。",
        "estimate": "推論估算：每份通告慳 5–10 分鐘翻查同轉述。",
    },
    {
        "leak": "② 每次報名重打小朋友資料",
        "pain": "每個課程或比賽平台都問一次姓名、出生日期、年齡同聯絡方法，兄弟姊妹多更倍數放大。",
        "mechanism": "報名參賽者步驟直接重用孩子檔案，並提示「補充後可復用於報名、報告與家庭任務」；支持 `已選 N 位` 真實人數、流程內 `新增檔案` 不丟失已揀數量，以及 `非家庭成員` 標記。",
        "helpers": "爸爸自己亦可以獨立完成報名——佢揀嘅係同一份孩子檔案，唔使打電話問媽媽小朋友出生日期。",
        "estimate": "推論估算：第二次報名慳 3–5 分鐘打字同核對。",
    },
    {
        "leak": "③ 做媽媽同姐姐之間嘅人肉翻譯",
        "pain": "媽媽廣東話寫、姐姐英文睇，每晚 WhatsApp 翻譯嚟回貼上；英文翻錯仲要互相解畫。",
        "mechanism": "姐姐全英文 4 底欄介面（Today／Log／Family／Leave）＋ `AutoBlock` 機器翻譯（只在 server 確認 `available && machine` 時顯示）＋ ≥44pt Show Original 對照掣。",
        "helpers": "姐姐用英文提問同回覆；爸爸英文好都可以接手回覆姐姐，媽媽唔再係唯一傳譯員。",
        "estimate": "推論估算：每日慳 5–10 分鐘複製貼上同重複解釋。",
    },
    {
        "leak": "④ 問「做完未？」「食藥未？」「接到未？」",
        "pain": "工作會議中被逐項追問進度電話打斷；放工先發現有人做重咗、有人以為對方做咗。",
        "mechanism": "共享日程 `calendar.tick` 即時可見；交托三態回覆（seen／question／decline）；寶寶日誌所有有 `baby_log.read` 嘅照顧者都見到全日餵食同用藥紀錄；司機有專屬「已接／已到」確認。",
        "helpers": "姐姐剔完成、司機撳已接／已到、祖父母一撳收到、爸爸幫手睇日程——全家用同一塊顯示屏代替電話會議。",
        "estimate": "推論估算：每日減少 5–10 次查詢微中斷，慳 10–25 分鐘專注恢復成本。",
    },
    {
        "leak": "⑤ 夜奶與港鐵／地庫離線寫入失敗",
        "pain": "深夜或訊號死角撳儲存轉圈失敗，媽媽要記住嗰個時間等出到地面再補寫。",
        "mechanism": "寶寶日誌離線佇列記錄撳掣當刻 `startedAt`（server 記名不可冒認）＋「同上次一樣」一撳重複＋夜晚模式；姐姐 tick／ack／note 走 `helper_outbox_v1` 補送。",
        "helpers": "姐姐喺地鐵買餸剔完成、陪月深夜記餵奶，資料自動飄到媽媽手機——唔使姐姐記住遲啲補報。",
        "estimate": "推論估算：每晚夜奶每次慳 1–2 分鐘清醒操作時間。",
    },
    {
        "leak": "⑥ 陪小朋友玩前嘅備課同焦慮",
        "pain": "想陪小朋友玩 5 分鐘，結果花 20 分鐘搵教案、準備道具，小朋友仲要唔肯跟住做。",
        "mechanism": "L1 單一任務包（18–24 個月，7 日 × 3 任務）、`約 3–5 分鐘` 時間預期、`不需道具` 標示、`可以先這樣說` 逐字台詞、真實反應晶片即時應對、`孩子還不想做？` 常駐退路（D5）。",
        "helpers": "爸爸或姐姐照住同一張台詞卡就可以接手一個晚上；任務進度家庭層級共享，接手唔使問進度。",
        "estimate": "推論估算：每次親子遊戲慳 15–20 分鐘備課搜尋。",
    },
    {
        "leak": "⑦ 課程比賽問價、問位、問截止嘅 WhatsApp 拉鋸",
        "pain": "PM 問一個價等幾個鐘，填完報名表先知名額滿或者過咗截止日。",
        "mechanism": "課程頁直接印 `HK$…/N節` 同每節單價＋server 課表（冇公佈時段明寫冇資料唔填假數）；活動卡印 `報名截止`；比賽報名窗口由 server 決定開關；明細 bottom sheet 原頁核對。",
        "helpers": "商戶上傳準確課表同名額一次，就幫幾百個家長慳返詢價私訊；家長自助查訂單、退款同證書狀態。",
        "estimate": "推論估算：每揀一個班慳 20–40 分鐘被動等待。",
    },
    {
        "leak": "⑧ 門口排隊搵飛、截圖轉發俾帶隊人",
        "pain": "姐姐或爸爸帶小朋友去上堂要問媽媽攞 QR 截圖；現場網絡差掃唔到；怕被人重複用。",
        "mechanism": "每位參加者獨立票券（`orders.read ○ vouchers shared with her` 分享俾姐姐）、離線可用 QR（D7）、簽名核銷負載防偽、已核銷／已過期灰階去飽和顯示。",
        "helpers": "姐姐喺自己手機出示獲分享嘅票券、門市職員（或同號碼嘅商戶老闆）掃碼核銷，媽媽唔使喺會議中傳截圖。",
        "estimate": "推論估算：每次送課慳 5–10 分鐘門口溝通同排隊。",
    },
    {
        "leak": "⑨ 深夜育兒焦慮與搜尋十個網站",
        "pain": "孕吐、胎動、BB 發燒、咳嗽，凌晨上網搜尋越睇越驚，資訊互相矛盾兼夾雜廣告。",
        "mechanism": "紅旗安全卡本地離線優先（三個月以下發燒閾值、胎動減少就醫提示、孕產紅旗）＋AI 安全分流先於模型生成（D3）＋孕週知識必須醫護簽核 `signed_off`＋護理畫面零廣告（D5）。",
        "helpers": "醫護審核者簽核內容、系統提供 999／母乳熱線等免費權威路徑（`免費嘅路徑先行`）、家人共享日誌減少孤立無援感。",
        "estimate": "推論估算：每次深夜不適搜尋慳 20–40 分鐘無效瀏覽。",
    },
    {
        "leak": "⑩ 零用錢、獎勵分數與積分混亂對數",
        "pain": "小朋友幾多粒星、值幾多錢、邊個俾咗零用錢，父母兩個人對唔到數；小孩更分唔清虛擬積分同真金白銀。",
        "mechanism": "三個獨立帳本：米星積分（server 餘額＋明細）、兒童獎勵星星（不扣、不比較、家長確認、禮物兌換顯示真實餘額）、小銀行（2–10 歲記帳，儲蓄明確分配非自動）。",
        "helpers": "爸爸喺晚上可以幫手確認獎勵星星同零用錢入帳，父母共用同一套帳目唔使對數。",
        "estimate": "推論估算：每月家庭理財對數慳 30–60 分鐘。",
    },
    {
        "leak": "⑪ 搵文件、學校證件同漏辦出生手續",
        "pain": "出世紙、地址證明、成績表散落電腦同手機；BB 出世後法定手續多，瞓唔夠記性更差。",
        "mechanism": "文件夾 `/proto/me/documents` 分類＋`?childId=` 過濾（出世紙、證件、地址證明、成績表等 8 類）；「BB 出世後要辦嘅事」行政清單；孩子檔案、家庭成員、文件夾三個入口清楚分開。",
        "helpers": "爸爸掃描文件入檔兼負責外勤遞交，媽媽隨時喺 App 按小朋友調出文件俾學校或保險。",
        "estimate": "推論估算：每次搵文件慳 5–10 分鐘；出生手續避免一次白走政府部門。",
    },
    {
        "leak": "⑫ 提產品意見後石沉大海、私隱外露",
        "pain": "想反映產品問題但冇時間寫長信；寫咗又怕留名被標籤，或者留言之後永遠唔知做咗未。",
        "mechanism": "Wishes 預設匿名＋草稿跨頁籤保留＋`submissionKey` 去重（唔帶記錄 user-id 嘅 `Idempotency-Key` header）＋server PII 阻擋＋三結果 Thanks 卡＋公開四階段狀態同 ETA。",
        "helpers": "社群其他媽媽投票表達共同需要（並且首次投票後鎖行序防誤觸）；後台 AI 合併相似建議並自動加票，產品團隊更新「決定做／已推出」。",
        "estimate": "推論估算：一次有效產品回饋由 15 分鐘寫信縮到 1–2 分鐘。",
    },
]

PRINCIPLES = [
    ("D1", "三個價值系統嚴格分開，獎勵唔扣、唔比較、家長確認", "米星積分、兒童獎勵星星同小銀行零用錢各自獨立結算；獎勵未完成唔扣已賺星星、冇兄弟姐妹排名、由家長確認發放；禮物兌換顯示真實剩餘餘額。", "現行＋裁決落實"),
    ("D2", "兒童唔做定型標籤；小銀行只記帳、儲蓄明確分配", "兒童唔做人類圖／MBTI／指紋『精確分析』宣稱（成人 `/proto/talent` 僅帳戶本人非臨床報告）；小銀行係 2–10 歲理財記帳本唔係真銀行，儲蓄目標要明確撥款而唔係自動扣入。", "現行＋裁決落實"),
    ("D3", "安全同真實數據先於一切：AI 安全分流先於回答，價錢以伺服器為準", "AI 對話先跑 `_safety.ts` 安全級別檢測，紅旗熱線離線可彈；孕週內容要醫護 `signed_off`；會員價錢讀 `/api/catalogue/membership-plans`，唔抄 Figma 錯數（672 對 504），橫額用中性非數字文案；三個月以下發燒明確就醫門檻。", "現行＋裁決落實"),
    ("D4", "遊戲式學習與成長，拒絕操題同單一判決", "升學面試遊戲式練習只限直資／私立／國際方向，官津 P1 唔操題；PN 選校用決策樹三策略結果卡（PO-020），否決 Canva 預算優先單一結論草稿（D-1）；任務包唔設百分比同連續打卡罪疚。", "設計意圖＋部分現行"),
    ("D5", "安靜與有界線嘅商業場景：照顧同放榜零廣告", "生病護理、身體不適、情緒低落同放榜日零商業廣告；`Aimeee精選`（編輯免費）與 `贊助`（付費）標籤清楚分開；AI 工具首頁只留 `獎勵` 同 `模擬小銀行` 兩卡；`孩子還不想做？` 晶片常駐可見（D5 A）。", "現行＋裁決落實"),
    ("D6", "Calm-by-default：寧靜預設、通知預算與安靜時段", "晚間摘要「聽日要準備」（最多 12 行、顯示今日推送預算用量與當前安靜時段）取代全日轟炸；每位家庭成員（包括姐姐）有自己嘅通知偏好與安靜時段；家庭報告用強項觀察標籤而唔係定型標籤。", "現行"),
    ("D7", "離線必備能力：票券、今日安排、熱線與寶寶日誌離線先記", "票券 QR 支援離線出示；今日日程與紅旗警號離線睇到；寶寶日誌同姐姐 outbox（tick、ack、note）記真實動作時間排隊補送，4xx 拒絕時誠實回滾。", "現行"),
    ("D8", "語言與人稱有溫度、有分寸", "家長介面用繁體書面標籤、親切自然廣東話提示與 AI 對話，人稱一律 `你` 絕唔用生硬客套嘅 `您`（聯絡卡舊 `您` 已修正）；姐姐預設全英文介面；機器翻譯誠實顯示原文與供應商，失敗不外連 Google 翻譯（Michael 21 Dec）。", "現行"),
    ("D9", "姐姐日程採用較新 `sis` 四頁籤結構駁真實後端", "`日程／放假／家務／小朋友紀錄` 四頁籤整合新設計與 live API：家務重用現有 `calendar.tick`（唔另開資料表）、紀錄讀真實 `baby-logs`、`joined` 狀態跨週保留、CTA 文字與實際動作一致，家長五格底欄喺四頁籤間完全固定。", "審核頁已重建＋現行意圖"),
    ("D10", "危險動作單一危險紅、唔重複混亂", "刪除確認類彈窗嘅確認掣統一 `danger #C83F55` 單一危險色樣式，移除雙紅或近紅混亂樣式，配合「刪除後不能還原」明確後果說明。", "設計意圖落實"),
    ("D11", "未成熟功能誠實延後，唔做半桶水假醫療", "P06 惡露詳細追蹤同 P07 母乳冷藏庫存容量因後端模型同臨床文案未齊先延後開發；現行成長回顧採時間線記憶列表（`timeline`），唔用 Figma P10 蜿蜒成長地圖當正式主版式。", "Owner 裁決延後（All A）"),
]

ROLE_SHELLS = [
    ("family", "家庭主帳號 `admin` 與共同家長 `co_parent`（兩者 `mode` 都係 `family`）；同時具備家庭 `membership` 時以家庭角色為準", "`/proto/home`（新帳號 `needsProfile` 先去 `/proto/account/profile`）", "5 格全局底欄：首頁／發現／中央凸出 `eee`（選擇AI）／任務／我的；專注頁收起＋`HomeCorner` 或自有 `DetailFooter`", "`/proto/home` 與所有非其他角色專屬目錄嘅 `/proto/*`", "一屋之主嘅總控介面；家庭成員（如老公）共享主要家庭功能，但主帳號獨有權限管理。"),
    ("helper", "工人姐姐 `helper`（`membership.role == 'helper'`）", "`/proto/helper`（標題 `My schedule`）", "4 格角色底欄（各 80pt 寬）：`Today`→`/proto/helper`、`Log`→`/proto/helper/log`、`Family`→`/proto/helper/family`、`Leave`→`/proto/helper/leave`", "自己的 `/proto/helper*` 加上所有角色通用頁：`/proto/notifications`、`/proto/me/settings`、`/proto/me/settings/notifications`、`/proto/me/language`、`/proto/me/contact`、`/proto/me/about`、`/proto/join/[token]` 及 `/proto/helper/help`", "預設英文介面；Agnes 20 Dec／km119 明確唔俾家長底欄，免得姐姐一撳只見「沒有權限」。"),
    ("confinement_nanny", "陪月 `confinement_nanny`", "`/proto/nanny`（`Nanny today`）", "0 底欄（`tabs=[]`），子頁如 `/proto/nanny/talk` 用 `homeLink` 圓碟返首頁", "`/proto/nanny*`、`/proto/helper/help`（特別共用 999 求助頁）及所有角色通用設定頁", "短約高強度照顧：極簡首頁＋44×44 `softPurple`（`#E8D9FF`）純圖示朗讀圓碟＋離線紅旗卡。"),
    ("grandparent", "祖父母／長輩 `grandparent`", "`/proto/grandparent`", "0 底欄；子女詳情 `/proto/grandparent/child/[id]` 與 Talk 用 `homeLink` 圓碟", "`/proto/grandparent*`（含 `/proto/grandparent/chat` 私人 AI 助理）及通用設定頁", "大字體、三個大答案掣（seen／question／decline）免打字，減少長輩迷失與誤觸。"),
    ("driver", "司機 `driver`", "`/proto/driver`", "0 底欄，Talk `/proto/driver/talk` 用 `homeLink` 圓碟", "`/proto/driver*` 及通用設定頁", "只有指派接送同「已接／已到」兩個狀態動作，開車前幾秒就睇完。"),
    ("teen", "青少年子女 `teen`（綁定 ≥12 歲子女檔案）", "`/proto/teen`", "0 底欄，分享頁 `/proto/teen/sharing` 用 `homeLink` 圓碟", "`/proto/teen*`（JUPAS、私人 AI、分享、對話、測試）＋特別豁免嘅 `/proto/schools*` 同 `/proto/resources*`＋通用設定頁", "自主探索空間；佢嘅資料預設私人，逐個家長逐項剔選先分享。"),
    ("staff", "門市核銷員（`orgStaffRoles.activeNow` 或後台 `adminRoles`）", "`/proto/staff`（由工作入口或 `/proto/staff` 直接進入）", "0 底欄角色工作台（`ModeShell`）", "`/proto/staff`（受 `mayWorkDesk` 保護：只要 `staff !== null` 即使在屋企係媽媽亦開得）＋通用頁", "核銷是商戶枱唔係家庭角色（Agnes km185）：工作身份同家庭身份乾淨隔離。"),
]

# Verbatim key lists from invite/_rules.ts ROLE_LINES; labels verified against packages/i18n/zh-HK/family.json roleSees.lines
ROLE_LINE_KEYS = {
    "admin": {
        "label": "媽媽／主帳號 `admin`",
        "sees": ["everything", "payments", "calendarWrite"],
        "never": ["neverOthersChats", "neverOthersCalendars"],
        "switchable": "主帳號本身冇可見開關（server 拒絕改自己）；佢係唯一可以開關其他人權限嘅角色。",
        "scopeNotes": "家庭資料、日程與訂單全面可見，但仍受 `owner_only`／`partner_only` 私人項目規則與其他成年人私隱約束。",
    },
    "co_parent": {
        "label": "爸爸／共同家長 `co_parent`",
        "sees": ["everything", "payments", "calendarWrite"],
        "never": ["neverOthersChats", "neverOthersCalendars"],
        "switchable": "主帳號可為佢開關 6 個區塊：`talent`（talent_reports.read）、`docs`（admissions）、`baby`（baby_log.read/write）、`health`（health.read/write）、`calendar`（calendar.read/write/tick）、`orders`（orders.read/pay）。",
        "scopeNotes": "權限矩陣標明 `co_parent` 各主要資源係 `All`，但私人 AI 對話、私人日程與媽媽日誌（`mum-log` 只回本人行）依然睇唔到。",
    },
    "helper": {
        "label": "工人姐姐 `helper`",
        "sees": ["children", "careNotesShared", "calendarHelper", "tick", "handoffRespond", "babyLog", "babyLogWrite", "ordersShared", "growthFileOwn", "householdFacts", "householdSuggest"],
        "never": ["neverPayments", "neverHealth", "neverSen", "neverReports", "neverOthersChats", "neverOthersCalendars"],
        "switchable": "主帳號可為佢開關 6 個區塊：`children`、`careNotes`、`calendar`（read＋tick）、`baby`（read＋write）、`household`（read＋write/suggest）、`orders`（只 orders.read）。",
        "scopeNotes": "`calendar.read` 限今明兩日＋指派事項＋未來 14 日預告；`orders.read` 只限分享咗俾佢嘅門票；冇 `calendar.write` 同 `assistant.use`。",
    },
    "confinement_nanny": {
        "label": "陪月 `confinement_nanny`",
        "sees": ["children", "careNotesShared", "calendarToday", "tick", "handoffRespond", "babyLog", "babyLogWrite", "growthFileOwn", "householdFacts", "householdSuggest"],
        "never": ["neverPayments", "neverHealth", "neverSen", "neverReports", "neverOthersChats", "neverOthersCalendars"],
        "switchable": "主帳號可為佢開關 5 個區塊：`children`、`careNotes`、`calendar`（read＋tick）、`baby`、`household`（陪月冇 `orders` 區塊）。",
        "scopeNotes": "`calendar.read` 同 `calendar.tick` 只限今日（今日嘅安排）；合約日期 `accessFrom`／`accessUntil` 限定存取期。",
    },
    "driver": {
        "label": "司機 `driver`",
        "sees": ["calendarAssigned", "tickPickUp", "handoffRespond"],
        "never": ["neverPayments", "neverHealth", "neverSen", "neverReports", "neverOthersChats", "neverOthersCalendars"],
        "switchable": "主帳號可為佢開關 1 個區塊：`calendar`（calendar.read＋calendar.tick）。",
        "scopeNotes": "只見交俾佢嘅接送同確認「已接／已到」；連小朋友檔案 `children.read` 都冇（矩陣註釋明言）。",
    },
    "grandparent": {
        "label": "祖父母 `grandparent`",
        "sees": ["children", "careNotesShared", "calendarShared", "tick", "handoffRespond", "babyLogToday", "growthFileOwn", "householdFacts", "assistant"],
        "never": ["neverPayments", "neverHealth", "neverSen", "neverReports", "neverOthersChats", "neverOthersCalendars"],
        "switchable": "主帳號可為佢開關 6 個區塊：`children`、`careNotes`、`calendar`、`baby`（只 baby_log.read）、`household`（只 household_facts.read）、`growth`（growth_file）。",
        "scopeNotes": "`baby_log.read` 只限今日（其他日期 server 回 403 `baby_log.out_of_scope`）；`calendarShared` 唔包括私人項目；佢有自己私人 AI 助理對話（`assistant`）。",
    },
    "teen": {
        "label": "青少年 `teen`",
        "sees": ["childrenOwn", "calendarTeen", "calendarWriteOwn", "tick", "assistant", "admissionsOwn", "growthFileOwn"],
        "never": ["neverPayments", "neverHealth", "neverSen", "neverReports", "neverOthersChats", "neverOthersCalendars"],
        "switchable": "青少年角色本身唔可改；佢嘅資料預設私人，由佢喺 `/proto/teen/sharing` **逐個家長、逐項剔選**分享。",
        "scopeNotes": "JUPAS 資料（`admissionsOwn`）、自己日程寫入、私人 AI 對話；佢自己嘅健康與 SEN 紀錄屬佢自己，唔喺家長可管理清單入面。",
    },
}

ROLE_SEE_FALLBACK = {
    "everything": "屋企所有嘢：日程、小朋友資料、健康同 SEN 紀錄、訂單",
    "payments": "付款、同意書同所有設定",
    "calendarWrite": "新增同修改日程",
    "children": "小朋友嘅基本資料",
    "childrenOwn": "自己嘅個人資料",
    "careNotesShared": "過敏、藥物、緊急聯絡，同你揀咗俾照顧者睇嘅照顧須知",
    "calendarHelper": "今日同聽日嘅安排、交俾佢嘅事，同未來 14 日預告",
    "calendarToday": "今日嘅安排",
    "calendarAssigned": "只有交俾佢嘅接送",
    "calendarShared": "家庭共用日程（唔包括私人項目）",
    "calendarTeen": "自己嘅日程同家庭共用日程",
    "calendarWriteOwn": "新增同修改自己嘅日程",
    "tick": "剔完成、寫備註",
    "tickPickUp": "確認「已接」同「已到」",
    "handoffRespond": "回覆交俾佢嘅事",
    "babyLog": "寶寶日誌",
    "babyLogWrite": "睇同記錄寶寶日誌（餵奶、瞓覺、換片）",
    "babyLogToday": "今日嘅寶寶日誌",
    "ordersShared": "分享咗俾佢嘅門票",
    "growthFileOwn": "佢自己加嘅成長紀錄",
    "householdFacts": "屋企資料（例如今晚幾多位食飯）",
    "householdSuggest": "建議修改屋企資料，等家長確認",
    "assistant": "用 Aimeee 助理（對話係私人嘅）",
    "admissionsOwn": "自己嘅 JUPAS 資料",
    "neverPayments": "付款同訂單",
    "neverHealth": "健康紀錄",
    "neverSen": "SEN 紀錄",
    "neverReports": "擔心紀錄同報告",
    "neverOthersChats": "其他大人同 Aimeee 嘅私人對話",
    "neverOthersCalendars": "其他大人嘅私人日程",
}

LEDGERS = [
    ("米星（平台積分）", "用戶／家庭喺平台嘅忠誠積分獎賞", "會員方案定期贈送、每日簽到（`useCheckIn`）、好友邀請活動（`/proto/invite`、`/proto/invite/records`）", "喺米星商城兌換禮券／禮物（`/proto/stars/shop`），唔係真金現金", "唔使逐筆家長確認（server 餘額與扣減為準）", "`/proto/stars`、`/proto/stars/records`（明細帳本）、`/proto/stars/shop`、`/proto/stars/shop/[id]`（5 種庫存狀態）、`/proto/stars/member-records`", "餘額 `null` 顯示 `未開始` 而非 `0`；Figma「積分商城」標題畫明細頁嘅陷阱已拆正；商品缺貨／上限／米星不足有出路按鈕。"),
    ("獎勵星星（兒童習慣獎勵）", "鼓勵 2–10 歲或學齡小朋友好習慣嘅家庭獎賞", "小朋友完成家長設定嘅任務（如執玩具、刷牙），**經家長確認**先發星星", "兌換家長自訂嘅禮物或特權（`/proto/ai-tools/rewards` 禮物清單與 `reward-exchange-*` 流程）", "必須家長確認任務完成；任何家長（媽媽或爸爸）都可以確認", "`/proto/ai-tools/rewards`（及 `/proto/ai-tools` 工具首頁其中一張卡）", "**未完成唔扣星星**（D1／D4）；唔做子女之間比較排名；兌換後顯示真實剩餘星星餘額。"),
    ("小銀行（零用錢模擬記帳）", "2–10 歲財商教育：學識收入、支出、分類同儲蓄目標", "家長記錄或確認零用錢、利是等收入；支出按分類記帳（可家長管理分類）", "記錄實際支出同明確撥款去儲蓄目標（由使錢結餘轉去目標帳）", "家長確認制，記錄歸屬指定小朋友（Ethan／Mia 等各自帳本）", "`/proto/ai-tools/bank`（月度概覽、儲蓄目標、家長分類管理等）", "**記帳唔係真銀行**：唔綁卡、唔轉真錢；儲蓄**明確分配**非自動劃走（D2 A）；支持補記漏月同單次調整。"),
]

CHROME_RULES = [
    ("5 格底欄固定槽位", "首頁 `/proto/home` · 發現 `/proto/courses` · 中央 `eee` → `/proto/chat/pick`（4 顧問選擇頁）· 任務 `/proto/tasks` · 我的 `/proto/me`。中央吉祥物 88×88 凸出 56pt 白欄頂 32pt；欄陰影 `0px -1px 4px #0000000A`、無頂部實線、白色延伸入底部 Home Indicator 安全區。"),
    ("底欄高亮 `activeFor`", "`/me`、`/stars`、`/vip` → `me`；`/tasks` → `task`；`/courses`、`/play`、`/matches`、`/search` → `discover`；`/calendar` 同 `/notifications` → `none`（日曆從首頁本週計畫入，唔佔底欄一格）；`/wishes` → `home`；其餘預設 `home`。"),
    ("幾時收起全局底欄（EXCLUDED）", "① 前綴排除：`/sign-in`、`/account`、`/join`、`/invite`（好友邀請頁除外規則以 layout 為準）、`/chat`（**連 `/chat/pick` 都因前綴規則冇全局底欄**）、`/talk`、`/report-long`、`/idcard`、`/legal`、`/staff`、`/driver`、`/helper`、`/nanny`、`/grandparent`、`/teen`、`/hub`、`/test`；② 段落正則 `/(enroll|enter|checkout|pay|done)(/|$)`（報名、結帳、支付、成功專注流程）；③ 頁面自帶 `data-proto-bottom-bar`（例如詳情頁自己的 `DetailFooter` 固定購買列，原生 `014` 已核實呢個規則）；④ 非家庭角色 `mode !== 'family'`（姐姐／陪月等用自己殼）。"),
    ("收起底欄後嘅逃生口 `HomeCorner`", "對已登入家庭帳戶喺指定排除頁，右上角顯示 **40×40 圓碟 `HomeCorner`**，`top = safe-top + 16/31/24/12`（Agnes km174 各頁對齊安全區同頂欄高度）。用意係：畀你一撳返屋企嘅退路，但唔會一唔小心撳到底欄「我的」而放棄咗填到一半嘅報名表。呢個亦解釋咗點解部分頁面冇底欄、有圓碟——**係刻意 UX 決定，唔係畫面跳動 bug**。"),
    ("頂部 Dynamic Island 安全區", "手機殼狀態列同 Dynamic Island（瀏海黑丸）區域唔准放正文按鈕或標題：標題列統一從安全區下方開始（審核頁 CSS 亦已按此修正，彩色漸變背景可以延伸到安全區背後但文字唔會被黑丸遮擋）。Talk、AI 對話同評論頁嘅輸入框固定喺滾動區外底部，鍵盤升起時貼住鍵盤頂，唔會將成頁頂起或遮住最後一句。"),
    ("覆層（Overlay／Sheet／Modal）規則（PO-036）", "Figma 好多「彈窗稿」將背景畫成一塊不透明灰紫色（`#B8B6BB`）或者直接畫成獨立灰色畫板——呢個係設計工具畫圖方便嘅做法，**唔係產品意圖**。正確 UX 係：**半透明遮罩（scrim）蓋喺仍然活住嘅宿主頁面上方**，宿主內容位置完全唔郁（唔會背景頁重新捲動或跳位），底部 Sheet 圓角升起；按取消或背景遮罩關閉後原頁保持原狀。呢條規則同樣解決咗用戶之前投訴嘅「彈窗一開成頁背景走樣」問題。"),
    ("滾動與框架穩定（對應早前修復）", "頁面框架高度鎖定在手機視窗內（`390×900` 或實機安全區視窗），內容喺內部主滾動容器捲動，固定頂欄同固定底欄唔跟住內容捲走；唔會用截圖式絕對定位逐頁手調座標令切頁時元素上下彈（bounce）。新設計以 master 模板＋參數（約 90–115 個畫面模板＋18–28 個覆層模板）實作，而非為每張截圖硬編碼一次。"),
]

DECISIONS = [
    ("D1", "All A（採納建議 A 方案）", "三帳本分離；獎勵星星未完成唔扣、唔比較、家長確認；禮物兌換顯示真實餘額；米星與零用錢獨立。"),
    ("D2", "All A", "小銀行 2–10 歲記帳、儲蓄明確分配非自動；兒童禁人類圖／MBTI／指紋精確標籤分析；成人 talent 只限本人。"),
    ("D3", "All A", "會員方案／價錢／配額全以 server 同 admin entitlements 為準；VIP 橫額改中性非數字文案；AI 安全分流先於回答。"),
    ("D4", "All A（另 D-1 否決 Canva 草稿）", "PN 採決策樹三策略結果卡；面試練習只限直資／私立／國際家長主導遊戲，官津 P1 不操題。"),
    ("D5", "All A", "護理／生病、情緒低落同放榜日零商業推廣；精選與贊助標示分離；`孩子還不想做？` 常駐；任務內容只用 L1 指定工作簿。"),
    ("D6", "All A", "安靜預設、晚間摘要與安靜時段；家庭報告採強項觀察標籤而唔係給孩子定型。"),
    ("D7", "All A", "離線票券、今日安排、紅旗熱線與照顧日誌離線排隊記真實時間。"),
    ("D8", "All A", "繁體標籤＋自然廣東話語感、`你` 不用 `您`；姐姐預設英文；誠實翻譯不外連第三方。"),
    ("D9", "All A", "姐姐日程採用 `sis` 四頁籤結構駁真實 server 數據（家務用現有 tick API、紀錄用真實 baby-logs）。"),
    ("D10", "All A", "危險／刪除確認主按鈕統一 `danger #C83F55` 單一紅色樣式。"),
    ("D11", "All A", "P06 惡露詳細追蹤與 P07 母乳庫存容量延後至後端欄位及醫護文案獲批；timeline 採現行列表版式。"),
]

EXTRA_POLICY_NOTES = [
    ("PO-010", "「我的」選單與現行 Capacitor 覆寫優先：單行 `＋ 邀請家人` 圓 pill 入家庭邀請、`會員權益` 面板、`核銷` 喺未接工作台時觸發 `roundTwo` toast；Me 共享 `useFamilyInfoProgress` 家庭資料完成度 hook——未滿 100% 顯示 `補充家庭信息`（撳入第一個未完成項 `infoNext`）並與 AI 對話入面嘅資料完成卡（Figma `94:4546`）共用同一進度數字，完成 100% 後顯示 `我的家庭信息`。呢個設計慳返媽媽喺聊天同「我的」之間對唔上進度嘅混亂，仲避免 AI 問佢已經填過嘅家庭事實！"),
    ("PO-020 / D-1", "升學 PN 分析採用已批准 P1 決策樹框架與三策略結果卡（`delivery-gate.json` `pn-tree`、`pn-result`），拒絕 Canva p07「預算先行＋單一判決」草稿。"),
    ("PO-025 / #89", "比賽／報名主 CTA 採 AA 對比橙紅漸變（`#E0533A→#D9542B`），開放報名頁浮動 `致電 · WhatsApp · 報名` 條，結束後收起（唔留假報名掣）。"),
    ("PO-029", "`選擇AI` 顧問選擇頁用現行 `60:12179` 版本結構；中央 `eee` 與首頁 AI 入口先落顧問選擇頁。"),
    ("PO-030", "日曆重複規則 UI 與 AA 儲存掣已對齊，但如實記錄一個技術差距：live web client 未將 Rrule 重複規則字串放入提交 payload（server 本身支援）。手冊記載呢項現況，避免家長以為設咗重複而實際只建立咗單次日程——正式推廣重複功能前須先補齊 payload。"),
    ("PO-036", "所有彈窗與底部 Sheet 用半透明遮罩疊喺 live 宿主上方，嚴禁將 Figma 畫圖用嘅不透明 `#B8B6BB` 灰底當真 UI 實作。"),
    ("PO-037 / PO-040", "釐清孩子檔案 vs 家庭成員 vs 文件夾（出世紙等 8 類證件文件）；獨立玩樂列表退役並重定向到 `/proto/play/activities` 活動頁，保留 `/proto/play/[id]` 詳情。"),
    ("PO-042", "AI 工具首頁只有 `獎勵` 與 `模擬小銀行` 兩張卡；`童夢繪成真`／CV 已按 Agnes 12 月 23 日移除；`yuer-rolecard-*` 等角色卡屬未推出原型，冇正式 `/proto` 路由（手冊唔將佢當已上線功能）。"),
    ("PO-043", "中西區地區代碼包容性修復：API 回 `central_western`（116 個機構）而學校／地區靜態資料用 `central_and_western`，必須兼容匹配兩個代碼，唔好令港島中上環 116 間機構喺篩選中消失。"),
    ("PO-044", "任務包成果徽章（`outcomesHeading`）按 server 欄位條件顯示：L1 工作簿冇呢個欄位就唔畫徽章，其他有提供嘅包先顯示。"),
]

# Domain grouping for the full 169-route directory appendix
DOMAIN_BUCKETS = [
    ("home", "首頁與家庭入口", "首頁 `/proto/home`、家庭成員總覽與休息日入口——全家嘅總控儀表板。", ["mum", "dad"], "首頁兩頁五列、凸出吉祥物、今日重要卡與本週計畫；成員總覽區分「有帳號嘅家人」與孩子檔案。"),
    ("account", "登入、註冊與個人帳戶資料", "登入驗證、首次註冊 11 畫面引導、個人檔案與紀錄。", ["mum", "dad"], "`landingAfterSignIn` 對照顧者豁免家長問卷；新家庭用戶 `needsProfile` 先入基本資料、階段、孩子同生活半徑。"),
    ("me", "「我的」、家庭人事權限、文件夾與報告", "「我的」選單樞紐、邀請家人、成員角色與權限開關、屋企資料、孩子檔案、文件夾、家庭報告、收藏、聯絡與私隱設定。", ["mum", "dad"], "`isFamilyAdmin` 專屬人事管理；`withheldPermissions` server 強制；文件夾 8 類文件與 `?childId=` 過濾；私隱匯出／註銷狀態機。"),
    ("calendar", "日曆、姐姐日程、晚間摘要與停課", "共享日曆、自訂與系統項目、月份選擇、行程篩選、待確認通告收件匣、聽日要準備摘要、姐姐日程四頁籤、颱風／暴雨停課決定與升學日程。", ["mum", "dad", "helper"], "底欄 `activeFor = none`；`inbox` 家長確認先入曆；`suspension` 寫入 `suspension_decisions` 真表；`digest` 按角色範圍生成。"),
    ("helper", "姐姐工作介面（英文預設）", "Today 日程、Log 8 類照顧紀錄、Family 照顧須知與屋企資料、Leave 請假與每週休息日、Handover、未來預告、分享門票、Talk 與安全求助。", ["helper"], "4 格底欄；`helper_outbox_v1` 離線補送；伺服器記錄者名；英文介面與誠實翻譯；`carerPrivacy` 不監控在線。"),
    ("nanny", "陪月專注介面", "陪月今日總覽與對話，離線新生兒／產婦紅旗與 44×44 朗讀圓碟。", ["nanny"], "0 底欄；紅旗離線；筆記保持原文；可共用 `/proto/helper/help` 999 求助頁。"),
    ("grandparent", "祖父母長輩介面", "大字問候、孫仔檢視、三按鈕交托回覆、長輩私人 AI 對話與大字 Talk。", ["grand"], "只看今日寶寶日誌（403 `baby_log.out_of_scope`）；0 底欄＋`homeLink` 圓碟。"),
    ("driver", "司機接送介面", "指派接送清單、「已接／已到」確認與後勤對話。", ["driver"], "無 `children.read`；0 底欄；反監控承諾同樣適用。"),
    ("teen", "青少年專屬空間", "青少年首頁、JUPAS 升學、私人 AI、逐家長逐項分享設定、家庭對話與自我探索測試。", ["teen"], "≥12 歲綁定孩子檔案；角色永不更改；預設私人 opt-in 分享；另豁免開放 `/proto/schools` 與 `/proto/resources`。"),
    ("staff", "門市核銷工作台", "商戶／機構前線票券核銷工作台。", ["staff"], "按 `orgStaffRoles.activeNow` 判權（`mayWorkDesk`），同家庭角色解耦；掃簽名 QR。"),
    ("courses", "機構、課程與活動目錄", "「發現」主目錄（機構／課程／活動）、課程詳情、機構詳情、課程內活動／機構內課程、活動詳情與課程比較。", ["mum", "dad"], "價錢先決 hero、真實課表與誠實空位；PO-043 地區代碼兼容；詳情頁自帶 `DetailFooter` 底列隱藏全局欄。"),
    ("play", "活動列表、報名、訂單與相冊", "活動分類／篩選列表（承接退役 `/proto/play`）、活動詳情、分步報名與報名參加者檔案、活動相冊。", ["mum", "dad"], "`/proto/play` 重定向至 `/proto/play/activities`；server 決定頁尾聯絡／報名／截止狀態；報名步驟重用檔案。"),
    ("matches", "比賽目錄、報名、訂單、證書與售後", "比賽列表與篩選、比賽詳情（開放／截止／結束）、報名步驟、訂單與票券 QR、退款售後、我的活動和比賽、證書領取與保存、分享與照片。", ["mum", "dad"], "報名窗口由 server 決定；每位參加者獨立簽名 QR；明細 bottom sheet；證書未上傳圖像時顯示誠實佔位。"),
    ("search", "全站搜尋與分享海報", "目錄搜尋輸入與結果。", ["mum", "dad"], "底欄高亮 `discover`。"),
    ("schools", "學校目錄、篩選、詳情與比較", "學校列表、階段／地區／校網／自選篩選、學校詳情、學校並排比較。", ["mum", "dad", "teen"], "校網前置條件：未揀階段提示 `請先選擇階段後，才能查看相應校網`；青少年獲准查閱。"),
    ("admissions", "升學規劃、PN 決策樹與面試練習", "升學中心、PN／P1 選校決策樹、三策略結果卡、家長主導遊戲練習與卡片。", ["mum", "dad"], "D4 不操題界線；PO-020 決策樹三策略取代 D-1 單一判決草稿；放榜日零廣告。"),
    ("parenting", "育兒中心：懷孕、寶寶紀錄、健康、心情與準備", "育兒樞紐、孕週日記、孕吐 11 態 CRUD、胎動、心情打卡與 EPDS 問卷、媽媽私密日誌、寶寶日誌、副食、疫苗、孕期日曆、里程碑、待產計劃、備忘與通知。", ["mum", "dad"], "server 計孕週；`weekContentStatus == signed_off` 醫護閘門；`mum-log` 只限本人；EPDS 危機優先；疫苗不責怪；D11 P06／P07 延後。"),
    ("chat", "AI 顧問對話與選擇顧問", "四顧問選擇頁與 AI 對話（私隱同意閘門、安全分流、推薦行動卡、讚踩反饋、配額）。", ["mum", "dad", "grand"], "`/chat` 前綴隱藏全局底欄（連 `/chat/pick`）；輸入框 pinned；D3 安全先於回答；配額 server 驅動。"),
    ("talk", "家庭與照顧者文字對話（Talk）", "家長 Talk 與各角色 Talk 線程（跨語言交代、交托同請假相連）。", ["mum", "dad", "helper"], "pinned composer、500 字上限、`Idempotency-Key` 防重發、20 秒輪詢、`answering` 引用三態、km177 `TalkLink` 計數規則。"),
    ("wishes", "改善意見與許願池", "提意見表單與大家的意見板（月概覽、篩選排序、投票、Thanks 卡）。", ["mum", "teen"], "預設匿名、草稿跨頁籤保留、PII 阻擋、`submissionKey` 匿名安全去重、投票後鎖行序、決定做藍色動態圖例。"),
    ("ai-tools", "AI 工具首頁與兒童獎勵／小銀行", "只含 `獎勵` 與 `模擬小銀行` 兩卡嘅工具樞紐，以及各自完整記錄流程（含繪畫等歷史未掛連結路由）。", ["mum", "dad"], "家長確認、不扣不排名、三帳本分離；部分 `/proto/ai-tools/draw` 路由檔案存在但已按 Agnes 23 Dec 從首頁移除入口，標註「未掛連結」。"),
    ("tasks", "任務包（L1 7 天親子任務）", "任務市場（現行指向單一 L1 包）、我的任務包、包詳情、進度梯級與 Day 任務詳情。", ["mum", "dad", "helper"], "工作簿 18–24 月內容為準（LISTEN-020/021）；無百分比無 streak；反應晶片與常駐拒絕退路；PO-044 成果徽章條件顯示。"),
    ("vip", "會員方案頁", "單一會員頁（Free／VIP／SVIP／SSVIP × 月／年繳），綁 server 方案價格同權益。", ["mum", "dad"], "底欄高亮 `me`；中性非數字橫額；`simulate` 開通階段如實標明唔真扣錢。"),
    ("stars", "米星錢包、明細、商城與成員紀錄", "米星餘額、明細帳本、商城列表與商品詳情五態、成員積分紀錄。", ["mum", "dad"], "餘額 `null` 顯示「未開始」；底欄高亮 `me`；與兒童獎勵星星完全分開。"),
    ("test", "成長／自我探索測試與指紋邊界", "測試中心與各測試流程（包括指紋入口受保護限制）。", ["mum", "teen"], "`/test` 前綴隱藏底欄；D2 兒童禁指紋定型分析。"),
    ("legal", "法律、條款與私隱文件頁", "服務條款、私隱政策與相關法律文件頁。", ["mum", "helper"], "隱藏全局底欄嘅文件閱讀頁，頁頂提供返回路徑。"),
]

GLOSSARY = [
    ("孩子檔案 vs 家庭成員 vs 文件夾", "**孩子檔案**（`/proto/me/children`）：小朋友嘅姓名、出生日期等資料檔，報名時重用，入面可以有未開帳戶嘅幼兒或 `非家庭成員` 參賽者；**家庭成員**（`/proto/home/family-members`）：真係登入咗 Aimeee、有角色同權限嘅人（媽媽、爸爸、姐姐等）；**文件夾**（`/proto/me/documents`）：出世紙、證件、地址證明等實際文件相片／PDF。記法：**人入成員、資料入檔案、紙本入文件夾**。"),
    ("邀請家人 vs 邀請好友賺米星", "`/proto/me/family/invite` 係將人拉入你屋企做共同家長／姐姐／長輩等（會產生家庭成員權限）；`/proto/invite` 同 `/proto/invite/records` 係邀請朋友註冊 Aimeee 賺米星積分嘅推薦獎勵，**絕對唔會**俾你朋友睇到你屋企日程！"),
    ("米星 vs 獎勵星星 vs 零用錢", "米星＝平台畀你嘅積分（換商城禮券）；獎勵星星＝爸媽畀小朋友嘅習慣獎勵（家長確認、唔扣唔比較）；小銀行零用錢＝教理財嘅記帳數字（唔係真錢）。三個數字永遠唔互通加減。"),
    ("「我的家庭成員」strip 與「檔案列表」", "Me 頁面家庭成員橫條喺現行覆寫入面標題係 `我的家庭成員`，撳入家庭成員頁；Figma 早期寫「檔案列表」嘅入口喺手冊同設計討論中統一指向孩子檔案 `/proto/me/children`，避免兩個頁面搶一個名。"),
    ("姐姐日程 `/proto/calendar/helper` vs `/proto/helper`", "`/proto/calendar/helper` 係**家長（媽媽／爸爸）睇同排姐姐日程**嘅頁面（有家長五格底欄、`日程／放假／家務／小朋友紀錄` 四頁籤）；`/proto/helper` 係**姐姐本人登入自己手機**見到嘅英文工作首頁（`My schedule`，4 個英文底欄）。兩者數據同源但視角同語言唔同。"),
    ("家庭 `admin` vs 平台後台 `adminRoles`", "家庭 `admin`（`isFamilyAdmin`）只係一個家庭入面嘅主帳號；平台後台 `adminRoles` 係 Aimeee 公司營運人員權限（仲會觸發 `mode = 'staff'` 相關工作台判斷）。一個媽媽永遠唔會因為係屋企主帳號就有權改全平台價錢。"),
    ("標籤書面語 vs 提示廣東話（`你` vs `您`）", "Aimeee 嘅語氣規範（D8）：按鈕與分頁標籤用簡潔繁體書面語（如「新增參賽者」「明細」「報名截止」），但解釋、提示同 AI 說話用香港家庭最自然嘅廣東話（「唔想玩唔緊要」「跟住我哋一齊做」），人稱統一用親切嘅 `你`，唔用有距離感嘅 `您`。"),
    ("`mode: 'family'` vs `role = 'admin'`", "`mode` 係決定 UI 外殼（有冇家長底欄、去邊個首頁）嘅分類；`role`（`admin`／`co_parent`）係家庭成員喺 server 嘅權限職級。媽媽同爸爸 `mode` 一樣係 `family`（都見家長底欄同家庭頁），但 `admin` 喺人事權限上先係唯一可以做主嘅人。"),
]

HONEST_GAPS = [
    "111 條現行 `/proto` 路由冇獨立 Figma 畫板：根據 `figma-route-map.json` 169 條真實 `/proto` 路由盤點，58 條有對應畫面記錄、111 條冇 Figma 畫板（例如姐姐、陪月、祖父母、司機、青少年大部分角色殼頁）。呢類畫面嘅 UX 規格來自**現行 Capacitor 程式碼同 Agnes／Michael 裁決**，唔係 Figma 像素。手冊涉及呢啲頁面時會標明「現行 Capacitor 規格」。",
    "只有部分畫面具已驗證 Figma nodeId 綁定：`figma-route-map.json` 中只有 9 個畫面條目具已驗證 nodeId，其他畫面綁定嚟自檔名／歷史節點或畫廊映射。因此手冊引用 Figma 頁面時連結去本站 `/figma/<slug>.html` 可核對嘅畫廊頁，而唔係空口報唔可靠嘅 node 編號。",
    "`v73`（7.3 迭代草稿）畫面只可作早期意圖參考，唔可盲抄內容：審核發現佢包含重複類別標籤（例如重複 `運動`）、字面值 `X 位參賽者`（正確要插值 `已選 N 位`）、舊價錢數字同過時文案。涉及呢啲元素時以 server 資料與修正規則為準。",
    "會員價錢算術錯誤已剔除：Figma 會員頁曾出現月費年費換算矛盾（例如 HK$672 對 504 及 `24 項教養法寶` 寫死數字）。Owner D3 裁決一律以 server `/api/catalogue/membership-plans` 為準，首頁橫額改中性文案。",
    "SSVIP 配額畫面與無限額度規則衝突：Figma 有 `v1-quota-exhausted-ssvip` 配額耗盡畫面，但 D3／server 權益預設 SSVIP 為「無限」（`無限`）。實作同用戶手冊以 server entitlements 為準，SSVIP 唔設假配額牆。",
    "日曆重複規則（Rrule）client payload 缺口（PO-030）：介面有重複選項，但 live web 未將 Rrule 放入提交 payload；在補齊前，使用者應留意重複項目可能只建立單次事件。",
    "地區代碼不一致（PO-043）：API 回 `central_western`（116 機構），部分靜態字典寫 `central_and_western`；任何目錄篩選實作必須同時接受兩者。",
    "Section-02 本地儲存文案與伺服器同步語義差異：Figma 孕吐新增彈窗底部寫有 `記錄只儲存在本機`，反映早期離線設計假設；而 live 寶寶／孕期資料以 server 儲存為主（支援多人授權檢視）。上線文案必須同真實儲存地點一致，唔好令媽媽誤會紀錄冇雲端備份或相反誤會私人資料會被共享。",
    "翻譯 provider 未配置時嘅真實表現：native `013` 喺 staging 實測證實，當機器翻譯未配置時，系統會顯示原文＋`Translation unavailable`／誠實提示，而唔係假譯文。呢個「寧願坦誠唔好用假貨」係刻意產品取捨。",
    "Figma 畫板高度唔統一與覆層灰底：Figma 畫面有 390×844、390×900、390×1659 甚至超長頁面，且有覆層畫成 `#B8B6BB` 實色灰底；呢啲係設計工具表達方式，產品 UX 應按安全區自適應視窗、內部滾動、固定底欄與半透明遮罩實作（亦係早前 framing／bounce 修復嘅設計根據）。",
    "商戶管理後台與手機 `/proto` 係兩個面：上架課程、改價錢、審批退款等後台職能喺 `apps/partner`（14 條商戶路由）與 `apps/admin`（24 條後台路由）範圍，手機 `/proto` 入面只有入駐合作頁、目錄瀏覽、報名、訂單、核銷枱同證書頁；手冊絕不虛構手機後台管理路由。",
    "本地參考原型截圖僅作結構示範：本頁附嘅手機截圖來自我哋製作嘅本地假資料參考原型（`reference-ui`），用嚟展示 master 佈局、固定底欄與安全區處理；正式 Capacitor 個別像素細節（例如姐姐介面預設全英文、陪月無底欄、44×44 朗讀圓碟）仍以本手冊引用嘅程式碼規格為準，圖片說明已逐一註明。",
]

DOMAIN_EXTRA = {
    "account": ["/proto/sign-in", "/proto/join"],
    "me": ["/proto/idcard", "/proto/report-long", "/proto/talent"],
    "home": ["/proto/notifications"],
    "lifestyle": ["/proto/employment", "/proto/travel", "/proto/gala"],
    "experts": ["/proto/expert-directory"],
}

DOMAIN_BUCKETS.extend([
    ("root-hub", "入口分流與角色中樞", "`/proto` 根入口與 `/proto/hub`：已登入按實際持有角色導向對應首頁（O-141／O-89），未登入導向登入。", ["mum", "helper"], "`selectRoleAccount` 支援一個人同時屬於多個家庭（例如陪月自己喺屋企係媽媽），切換家庭會連 `mode` 同首頁一齊轉換。"),
    ("invite", "好友邀請與米星推薦獎勵", "邀請朋友註冊 Aimeee 賺米星嘅分享頁與邀請紀錄（**唔係**邀請家人入家庭戶口）。", ["mum", "dad"], "`/invite` 屬全局底欄排除前綴之一；好友關係同家庭成員關係完全分開。"),
    ("partner", "合作投稿與商戶合作申請", "投稿及合作申請表（含多選 Chip 與 WhatsApp 合作按鈕）。", ["mum", "vendor"], "與 `/proto/me/partner` 4 步入駐頁互補；綠色 WhatsApp CTA 連去真人商務渠道。"),
    ("resources", "資源庫（CMS 內容）", "資源庫列表與單篇資源內容（學校／升學／育兒參考文件）。", ["mum", "dad", "teen"], "青少年獲特別豁免查閱；`routeDecision` 對未登入非家庭角色默認收緊。"),
    ("experts", "專家目錄與專家教學影片", "專家名錄、專家詳情與教學影片頁（專家團隊內容供家庭學習）。", ["mum", "dad"], "首頁第 1 頁 `專家`（`/proto/expert-directory`）與 `專家教學`（`/proto/experts`）兩個入口分開但互相關聯；影片頁隱藏全局底欄。"),
    ("lifestyle", "僱傭、旅遊與親子盛會", "首頁第 2 頁延伸生活服務：僱傭資訊（僱傭相關服務入口）、旅遊與親子盛會（Gala）活動頁。", ["mum", "dad"], "放喺首頁第 2 頁反映佢哋屬低頻但高價值規劃項目；盛會詳情 `/proto/gala/[id]` 走 server 資料。"),
])
