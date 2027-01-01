"""Domain grouping model, family labels, narrative order and visual storyboards for /figma."""

DOMAIN_GROUPS = [
    {"gid": "home", "title": "首頁、導航與系統框架", "en": "Home & Shell", "manual": "p1", "flow": "uxf-01",
     "brief": "首頁係全家總控樞紐：中央凸出 eee 吉祥物入「選擇AI」，16 個模組分兩頁五列（第 1 頁高頻家庭日常含姐姐日程，第 2 頁間歇性工具），下方「今日重要的事情」橫滑同本週計畫帶入日曆。商業邊界：Home 本身在 Rev E 原報價曾標為 Phase 2 teaser（O-45），現已實際承載主入口。"},
    {"gid": "auth", "title": "登入、註冊與家庭初始設定", "en": "Sign-in & Onboarding", "manual": "p1", "flow": None,
     "brief": "手機 OTP 登入 → 新帳號 needsProfile 先入基本資料與階段、孩子檔案、生活半徑、家庭畫像問卷 → 落首頁；照顧者與受邀人豁免家長問卷（`landingAfterSignIn`），邀請連結 `?next=/proto/join/{token}` 優先保留。"},
    {"gid": "calendar", "title": "家庭行事曆、通告收件匣與通知", "en": "Calendar & Notices", "manual": "j1", "flow": "uxf-02",
     "brief": "共享日曆（系統 vs 自訂項目）→ 當日行程與詳情（系統／自訂詳情分開）→ 月份選擇 Sheet。通告影相入待確認收件匣，家長核實先加入日程（`pending → accepted/edited/rejected`）；晚間摘要預覽與安靜時段配合 D6，通知中心按成員個人角色過濾。"},
    {"gid": "sis", "title": "姐姐日程與照顧者協作（家長視角）", "en": "Sis Schedule & Handover", "manual": "p6", "flow": "uxf-01",
     "brief": "D9 四頁籤結構（日程／放假／家務／小朋友紀錄）駁真實 server 數據。建議順序：每週日程 01 → 已加入狀態 → 上／下一週 → 放假頁（休息日與請假）→ 小朋友紀錄（姐姐 Log 寫入後家長即時見）。姐姐本人用英文 4 底欄 `/proto/helper`。"},
    {"gid": "discover", "title": "機構課程、活動發現、篩選與專家內容", "en": "Discover, Courses & Experts", "manual": "p12", "flow": "uxf-04",
     "brief": "「發現」底欄入課程／機構／活動目錄；玩樂列表已退役重定向到活動列表，但活動詳情保留（聯絡／可報名／截止三種頁尾由 server 決定）。篩選遵循先階段後校網同類邏輯，地區過濾兼容 `central_western`（PO-043 保住中西區 116 間機構）。專家影片另依 LISTEN-017/018/019/033 走 L1 寬卡最新一條 → L2 專家兩欄全部片 → L3 直向掃片播放器。"},
    {"gid": "competition", "title": "比賽目錄、詳情、篩選與分步報名", "en": "Competitions & Enrolment", "manual": "j3", "flow": "uxf-03",
     "brief": "比賽列表與篩選（分類／自選／節假日）→ 詳情三態（報名中顯示浮動致電·WhatsApp·報名條；已截止／已結束收起報名條，由 server 窗口決定）→ 分步報名（項目數量 → 參賽者檔案重用與非家庭成員 → 明細彈窗 → 支付 → 支付成功）。T4-1 規則：保留位 10 分鐘、收款重查名額、超額自動全退。"},
    {"gid": "orders", "title": "訂單、消費憑證、核銷與證書", "en": "Orders, QR Vouchers & Certificates", "manual": "p11", "flow": "uxf-03",
     "brief": "我的活動和比賽五狀態分頁（全部／待使用／已完成／已失效／售後中）→ 訂單詳情與每位參賽者獨立簽名 QR（正常待使用 → 已核銷灰階去飽和 → 已過期灰階；支援姐姐獲分享門票離線出示）→ 退款售後 → 證書列表與領取（主辦方圖像未上傳時誠實佔位）。掃碼端有 6 種 ScanResult（含 offline_pending）。"},
    {"gid": "schools", "title": "學校、升學與成長測試", "en": "Schools, Admissions & Tests", "manual": "j11", "flow": "uxf-12",
     "brief": "學校名錄 → 篩選正確次序（階段 → 地區 → 校網；未選階段揀校網顯示前置提示）→ 榜單／自選 → 學校詳情與比較。升學 PN 決策樹出三策略結果卡（PO-020），面試練習限直資／私立／國際遊戲式（D4），放榜日零廣告（D5）並設 18111。兒童不做人類圖／指紋定型標籤（D2）。"},
    {"gid": "ai-chat", "title": "AI 顧問選擇、私隱授權與對話流程", "en": "AI Advisor & Chat", "manual": "j9", "flow": "uxf-09",
     "brief": "中央 eee → 「選擇AI」（家教顧問／理財管家／健康師／心靈導師，另有直接問模式；商業上四顧問分流屬 Phase 2 未報價）→ 首次私隱政策未剔選閘門 → 思考與答案（安全分流先於 AI 生成）→ 推薦任務包等行動卡一撳執行 → 讚／踩反饋 Sheet → 配額用盡提示（數字以 server 20/40/120/無限為準）。LISTEN-037 補充收鍵盤掣與對話中收起建議。"},
    {"gid": "parenting", "title": "懷孕、生產與寶寶育兒模組", "en": "Pregnancy & Baby", "manual": "p2", "flow": "uxf-07",
     "brief": "P01 出生資料 → P02 BB 首頁（育嬰首頁）→ 飲奶／泵奶紀錄 → 媽媽產後與健康記錄 → 預約與疫苗（衛生署字眼不責怪遲咗）→ 身體成長與加固記錄 → 里程碑／第一次／每週一相回憶線（不用常模標籤）。P06 惡露詳細追蹤與 P07 母乳庫存屬 D11 已裁決延後，特別標示避免當成現行功能。另含早期孕吐 11 態狀態庫與待產清單。"},
    {"gid": "tasks", "title": "親子任務包（L1 7 天任務與進度梯）", "en": "L1 Task Packs", "manual": "j5", "flow": "uxf-10",
     "brief": "按 LISTEN-020/021 只有一個現行 L1 任務包（18–24 個月，Agnes 工作簿＋修訂版圖原地替換，唔用舊 Figma 圖）：任務清單 0/7（剛開始）→ 3/7（進行中）→ Day 1 任務頁（可以先這樣說台詞＋3–5 分鐘步驟＋孩子還不想做退路）→ 完成頁（動態開始第 n+1 天）→ 7/7 全部完成。冇百分比冇 streak。"},
    {"gid": "money-tools", "title": "兒童獎勵星星與模擬小銀行", "en": "Rewards & Pocket Bank", "manual": "j6", "flow": "uxf-11",
     "brief": "工具首頁只留 `獎勵` 與 `模擬小銀行` 兩卡（PO-042 刪除童夢繪成真與 CV）。獎勵星星：家長確認發放、未完成不扣、唔比較，兌換確認後顯示真實剩餘餘額。小銀行（2–10 歲記帳非真錢）：結餘 → 入錢 → 已記錄／扣錢／已扣錢 → 週期零用錢與補記漏月 → 儲蓄目標「明確撥款」（分配儲蓄 → 已分配，絕不自動劃走 D2）→ 每月使錢概覽與家長分類。"},
    {"gid": "vip-stars", "title": "會員方案、米星錢包商城與好友邀請", "en": "Membership & Star Shop", "manual": "j6", "flow": None,
     "brief": "會員一頁四級（Free／VIP／SVIP／SSVIP × 月／年繳），價錢與權益以 server `membership-plans` 為準（D3 不抄 Figma 舊算術）；檔案上限彈窗按 Free／VIP／SSVIP 分級。米星錢包（未開始顯示 `未開始`）→ 明細台帳 → 商城商品詳情五態（缺貨／上限／米星不足／下架等均有出路按鈕）→ 好友邀請賺米星（與家庭邀請 `/me/family/invite` 完全不同）。"},
    {"gid": "me", "title": "「我的」、家庭成員、孩子檔案、報告與收藏", "en": "Me, Family & Profiles", "manual": "j12", "flow": None,
     "brief": "「我的」總覽 → 家庭信息完成度卡（補充家庭信息與 AI 卡共用進度 hook）→ 孩子檔案（`檔案列表` 非家庭成員標示）→ 檔案詳情三狀態與報名關聯 → 家庭報告（D6 強項標籤）→ 收藏夾（含已失效標籤）→ 設定／語言／關於／聯絡。分清三個概念：孩子檔案（報名資料）、家庭成員（有角色嘅登入人）、文件夾（出世紙等文件）。"},
    {"gid": "wishes", "title": "改善意見許願池（Wishes）", "en": "Wishes & Co-creation", "manual": "j10", "flow": None,
     "brief": "提意見表單（新功能／改善現有功能晶片、預設匿名、PII 提示與草稿跨頁籤保留）↔ 大家的意見板（新增功能／改善現有功能篩選、最多支持排序、投票後鎖行序防誤觸）→ 提交後 Thanks 卡（added／merged 自動加票／held）。狀態透明：待整理 → 評估中 → 決定做（藍）→ 已推出（綠）。"},
    {"gid": "unshipped", "title": "未推出原型探索稿（未掛正式路由）", "en": "Unshipped Design Explorations", "manual": "p13", "flow": None,
     "brief": "例如「人生角色卡」三款探索畫面（`yuer-rolecard-*`）：檔案存在並建有審核頁，但依 PO-042 裁決唔係已推出產品功能，工具首頁或正式導航都唔會放入口。獨立成組方便檢視設計探索，同已上線流程分開。"},
    {"gid": "nonscreen", "title": "非獨立元件、系統外框與未建立圖層", "en": "Components & Non-screens", "manual": "p13", "flow": None,
     "brief": "呢一區放全部非獨立全頁畫面的審核卡：元件（例如今日任務空狀態元件）、iOS 系統狀態列 Chrome、設計師畫作零件嘅容器（`Container-1`、`一个BB` 等）同未建浮層參考（其中浮層卡附已建近似雙胞胎連結）。保留佢哋係為咗同 Figma 頂層圖層對帳 100% 完整；一般瀏覽流程可以直接略過本區。"},
]

GROUP_BY_ID = {g["gid"]: g for g in DOMAIN_GROUPS}

FAMILY_LABELS = {
    "order-detail-voucher": "訂單詳情與票券三態（正常／已核銷／已過期）",
    "child-rewards": "兒童獎勵：設定任務 → 送星 → 禮物兌換流程",
    "my-competitions-list": "我的活動和比賽：五個狀態分頁",
    "competition-enroll-flow": "分步報名流程（早期 7.3 版本對照：項目→參加者→檔案→明細→支付）",
    "allowance-bookkeeping-prototype": "零用錢入帳、調整與補記流程（7.3 原型）",
    "pocket-bank-accounts": "小銀行帳戶結餘、月度概覽與儲蓄目標分配",
    "competition-list": "比賽／活動目錄與空狀態",
    "simulated-bank-prototype": "模擬小銀行五步入帳流程（結餘→入錢→已記錄→扣錢→已扣錢）",
    "activity-filter-sheet": "活動篩選浮層（分類／年齡／自選／地區／排序）",
    "chat-conversation": "AI 對話與推薦行動卡狀態",
    "sis-schedule": "姐姐日程週視圖與已加入狀態",
    "competition-detail": "比賽／活動詳情狀態（報名中 vs 已結束）",
    "school-filter-sheet": "學校篩選浮層（階段→地區→校網→榜單→自選）",
    "membership": "會員權益方案頁（VIP／SVIP／SSVIP × 月／年繳）",
    "competition-filter-sheet": "比賽篩選浮層（分類／年齡／自選／假日）",
    "stars-product-detail": "米星商城商品詳情與四種限制狀態",
    "activity-list": "活動列表與無數據空狀態",
    "certificate-claim-detail": "參加證書詳情與領取狀態",
    "notifications-center": "消息中心與三類通知分頁",
    "share-sheet": "分享海報與分享面板",
    "wishes-board": "改善意見板與分類篩選",
    "task-pack-days-ladder": "7 天任務進度梯級（0/7 → 3/7 → 7/7）",
    "home": "首頁變體（已登入首頁組合）",
    "play-activity-detail": "活動詳情參照稿",
    "profile-add-limit-dialog": "家庭成員檔案添加上限彈窗（按級別）",
    "ai-quota-exhausted-modal": "AI 提問次數用盡提示彈窗（按級別）",
    "child-profile-detail": "孩子檔案詳情與報名關聯檢視",
    "life-role-card-prototype-unshipped": "人生角色卡探索原型（未推出）",
    "course-org-directory": "機構名錄列表",
    "org-detail": "機構詳情頁",
    "org-activity-detail": "機構活動詳情頁",
    "calendar": "日曆總覽與當日行程列表",
    "calendar-event-detail": "日程詳情（自創 vs 系統項目）",
    "chat-feedback-icon-state": "AI 答案讚／踩反饋狀態",
    "competition-holiday-sheet": "節假日時間晶片篩選",
    "favourites": "我的收藏（含已失效狀態）",
    "friend-referral": "好友邀請與米星獎勵記錄",
    "certificates-list": "參加證書列表",
    "school-list": "學校列表",
    "search": "全站搜尋與結果",
    "order-breakdown-sheet": "費用明細彈窗",
    "activity-albums": "活動相冊列表與檢視",
    "me-hub": "「我的」頁面版本對照",
    "family-talent-report": "我家庭嘅報告（狀態對照）",
}

EXPLICIT_ORDER = [
    # sis schedule narrative
    "sis-week-01", "sis-week-03-joined", "sis-week-prev", "sis-week-next", "sis-joined-prev", "sis-joined-next",
    "sis-holiday", "sis-child-records",
    # competition discovery -> detail -> share
    "v1-competition", "v1-competition-1", "v73-activity-01", "v73-competition2-01",
    "v1-competition-category-filter", "v1-competition-holiday", "v73-competition2-09", "v1-competition-custom-filter",
    "v1-competition-empty-state", "v1-competition-detail-open", "v73-competition2-03", "v1-competition-detail-closed",
    "v1-competition-detail-ended", "v73-competition2-02", "v1-share-competition", "v73-competition2-13", "v1-share-poster",
    # my competitions statuses
    "v1-my-competition-all", "v1-my-competition-unused", "v1-my-competition-completed", "v1-my-competition-expired",
    "v1-my-competition-after-sales",
    # order / voucher states
    "v1-order-normal", "v1-order-voucher-verified", "v1-order-voucher-verified-1", "v1-order-voucher-expired",
    "v1-order-voucher-expired-1",
    # certificates
    "v1-my-competition-certificate", "v1-my-competition-certificate-pending", "v73-competition-06",
    "v1-my-competition-certificate-claimed", "v73-competition-07", "v73-competition-08",
    # schools flow: stage -> district -> network -> ranking -> custom -> detail
    "v1-school", "v1-school-1", "v1-school-stage-filter", "v1-school-district-filter", "v1-school-network-filter",
    "v1-school-network-filter-1", "v1-school-ranking-filter", "v1-school-custom-filter", "v1-school-detail",
    # chat narrative
    "v1-pick-ai-mum", "v1-ai-agreement-modal", "v1-chat-thinking", "lion-08", "lion-11", "v1-chat-answer-ready",
    "v1-chat-incomplete-profile", "v1-chat-recommended-task-pack", "v1-chat-like-feedback", "v1-chat-dislike-feedback",
    "v1-chat-dislike-feedback-1", "v1-quota-exhausted-free", "v1-quota-exhausted-vip", "v1-quota-exhausted-ssvip",
    # tasks ladder -> day -> done
    "list-020", "list-023", "task-03-day1-face", "task-c01-day1-done", "list-027",
    # membership tiers
    "v1-vip-membership-monthly", "v1-vip-membership-yearly", "v1-svip-membership-monthly", "v1-svip-membership-yearly",
    "v1-ssvip-membership-monthly", "v1-ssvip-membership-yearly", "v1-membership-records",
    "v1-profile-limit-standard", "v1-profile-limit-vip", "v1-profile-limit-ssvip",
    # stars wallet -> shop -> product states
    "v1-my-stars-1", "v1-points-mall", "v1-product-detail", "v1-product-error-not-enough-stars",
    "v1-product-error-limit-reached", "v1-product-error-out-of-stock", "v1-product-error-delisted",
    # rewards narrative
    "reward-add-task", "reward-settings-added", "reward-stars-sent", "reward-lucy-star-records",
    "reward-jayden-no-star-records", "reward-jayden-empty", "reward-add-gift", "reward-exchange-confirm",
    "reward-gift-exchanged", "reward-exchange-gift-redeemed", "yuer-reward-stars",
    # bank flow
    "yuer-bank-01-balance", "yuer-bank-02-deposit", "yuer-bank-03-recorded", "yuer-bank-04-deduct", "yuer-bank-05-deducted",
    "bank-monthly-overview", "bank-ethan-monthly-overview", "bank-mia-monthly-overview",
    "yuer-bank-ethan-balance", "yuer-bank-mia-balance", "bank-savings-goal", "bank-allocate-savings-goal",
    "bank-allocated-savings-goal", "bank-parent-categories",
    # wishes
    "feedback-submit-editable", "feedback-list-editable", "feedback-list-add", "feedback-list-improve",
    # home
    "v1-home", "v1-home-1", "v1-home-2",
    # calendar
    "v1-calendar-all", "v1-calendar-custom", "v1-calendar-day-schedule", "v1-calendar-detail-custom",
    "v1-calendar-detail-system", "v1-calendar-pick-month",
    # notifications
    "v1-notifications", "v1-notifications-1", "v1-notifications-2", "v1-notifications-3",
]

SLUG_ORDER_MAP = {s: i for i, s in enumerate(EXPLICIT_ORDER)}


def classify_slug(f):
    slug = f["slug"]
    r = f.get("route") or ""
    mf = f.get("masterFamily") or ""
    role = f.get("role") or "screen"

    if role in ("component", "system-chrome") or mf == "home-today-empty-component" or slug == "v1-status-bar-iphone":
        return "nonscreen"
    if mf == "life-role-card-prototype-unshipped" or slug.startswith("yuer-rolecard"):
        return "unshipped"
    if slug.startswith("sis-") or r == "/proto/calendar/helper":
        return "sis"
    if slug.startswith("feedback-") or r == "/proto/wishes":
        return "wishes"
    if slug.startswith(("task-", "taskday", "taskstep", "list-")) or r.startswith("/proto/tasks"):
        return "tasks"
    if slug.startswith(("bank-", "reward-")) or r.startswith("/proto/ai-tools"):
        return "money-tools"
    if (r == "/proto/vip" or r.startswith("/proto/stars") or r.startswith("/proto/invite")
            or slug.startswith(("v1-vip", "v1-svip", "v1-ssvip")) or "membership" in slug or "my-stars" in slug
            or "points-mall" in slug or "product-" in slug or "profile-limit" in slug or slug.startswith("v1-invite")):
        return "vip-stars"
    if slug.startswith("v1-login") or r == "/proto/sign-in" or r.startswith("/proto/account"):
        # yuer-p01 is /proto/account/child (birth record transition) -> parenting below
        if slug == "yuer-p01":
            return "parenting"
        return "auth"
    if (slug.startswith(("v1-chat", "v1-ai-agreement", "v1-pick-ai", "v1-quota-exhausted")) or r.startswith("/proto/chat") or r == "/proto/talk"):
        return "ai-chat"
    if slug in ("v1-container", "v1-container-2", "v1-frame-1618870151") or slug.startswith(("v1-calendar", "v1-notifications")) or r.startswith("/proto/calendar") or r == "/proto/notifications":
        return "calendar"
    if slug.startswith(("v1-school", "v1-test")) or r.startswith(("/proto/schools", "/proto/admissions", "/proto/test")):
        return "schools"
    if slug.startswith("yuer-") or r.startswith("/proto/parenting"):
        return "parenting"
    if r.startswith("/proto/matches/orders") or r.startswith("/proto/matches/mine") or slug.startswith(("v1-order", "v1-my-competition")):
        return "orders"
    if slug.startswith("v1-competition") or r.startswith("/proto/matches") or slug == "v1-share-competition" or slug == "v1-share-poster":
        return "competition"
    if slug.startswith("v1-play") or slug in ("v1-search", "v1-search-results", "v1-share-play") or r.startswith(("/proto/play", "/proto/courses", "/proto/expert")):
        return "discover"
    if slug.startswith("lion-") or r.startswith("/proto/play") or r.startswith("/proto/courses"):
        return "discover"
    if slug.startswith("v1-home") or slug == "v1-home" or r == "/proto/home":
        return "home"
    if slug.startswith("v73-mine") or r == "/proto/me" or r.startswith(("/proto/me/", "/proto/partner")):
        return "me"
    if "收藏" in (f.get("frameTitle") or "") or "favourites" in slug:
        return "me"
    # v73-activity and v73-competition2 families without above match: use route or masterFamily
    if mf.startswith("competition") or slug.startswith("v73-competition"):
        return "competition"
    if slug.startswith("v73-activity"):
        return "discover"
    return "me"


def flow_rank(slug, orig_idx):
    if slug in SLUG_ORDER_MAP:
        return (0, SLUG_ORDER_MAP[slug], 0, slug, orig_idx)
    # natural numeric order fallback (e.g. v73-activity-03..15, yuer-p02..15, yuer-pocket custom)
    import re
    m = re.search(r"(\d+)(?!.*\d)", slug)
    num = int(m.group(1)) if m else 999
    if slug.startswith("yuer-pocket"):
        po = {"yuer-pocket-overview": 1, "yuer-pocket-monthly-auto": 2, "yuer-pocket-monthly-saved": 3, "yuer-pocket-once": 4,
              "yuer-pocket-recorded-once": 5, "yuer-pocket-added": 6, "yuer-pocket-backfilled": 7, "yuer-pocket-adjust": 8,
              "yuer-pocket-adjust-add": 9, "yuer-pocket-deducted": 10, "yuer-pocket-missing-months": 11}
        return (1, po.get(slug, 99), num, slug, orig_idx)
    return (1, num, 0, slug, orig_idx)


ROLE_LABELS = {
    "screen": "主畫面",
    "state-variant": "狀態變體",
    "overlay-sheet": "彈窗／Sheet",
    "dialog-modal": "彈窗／Dialog",
    "partial-fragment": "局部區塊",
    "component": "元件",
    "system-chrome": "系統 Chrome",
}


# 12 visual storyboards for ux-flows.html — every `figma` slug verified against 249 built slugs at build time
STORYBOARDS = [
    {
        "id": "uxf-01", "num": "01", "title": "夜晚睡前一次過交托：Hoiyi → Joy 英文 Today → 離線買餸 → 媽媽放工接手",
        "personas": ["hoiyi", "joy"], "refs": "flows.json: helper-handoff ｜ spec/flows.yaml: helper-handoff ｜ Story T2-4, T2-6 ｜ LivingOS T2-calendar",
        "status": "核心流程已見現行路由；離線佇列喺代碼層核實",
        "userStory": "身為晚上 21:30 已經攰透嘅媽媽，我希望用中文一次過寫清聽日安排交俾姐姐，而姐姐喺瞓覺前喺英文介面睇到並確認收到，咁我哋兩個都唔使深夜或朝早 7 點喺門口互相追問。",
        "pain": "WhatsApp 深夜訊息被沖走、英文翻譯靠複製貼上、買餸時喺港鐵冇訊號記唔到完成狀態。",
        "steps": [
            {"kind": "figma", "slug": "sis-week-01", "actor": "mum", "title": "① 媽媽排入每週日程", "desc": "家長喺「姐姐日程」每週檢視新增或交托項目（`交俾…` 指定負責人），底部家長底欄固定不跳。對應 `/proto/calendar/helper`（已實測 200）。", "route": "/proto/calendar/helper"},
            {"kind": "figma", "slug": "sis-week-03-joined", "actor": "mum", "title": "② 加入狀態跨週保持", "desc": "`已加入` 狀態喺切換星期時保留，CTA 文案同實際動作一致（D9 修正）；姐姐喺自己英文 Today 見到今明安排＋14 日預告。", "route": "/proto/helper"},
            {"kind": "spec", "actor": "helper", "title": "③ 姐姐三態回覆＋離線佇列", "desc": "姐姐英文介面撳「✓ Seen／我有問題／我做唔到…」（對應 `seen/question/decline`，規格 T2-4 Accept 寫明確認不顯示時間）。地鐵冇網時 tick `PATCH`／ack／note 入本機 `helper_outbox_v1`，出站有網先 flush；4xx 拒絕 rollback。此離線傳輸發生喺系統底層，唔係一張獨立 Figma 畫面。", "route": "/proto/helper"},
            {"kind": "figma", "slug": "sis-child-records", "actor": "mum", "title": "④ 家長睇照顧結果", "desc": "姐姐寫入嘅餵食／睡眠／用藥紀錄喺「小朋友紀錄」同步出現；媽媽放工一眼睇晒，唔使再盤問。", "route": "/proto/calendar/helper"},
        ],
        "timeSave": ["中文一次寫入取代每晚打字／錄音翻譯往返（推論估算每日慳 5–10 分鐘）", "離線 outbox 令媽媽唔使問「點解你而家先寫低」——`startedAt` 記真實撳掣時間"],
        "helpOthers": ["姐姐用英文表達疑問（question）同婉拒（decline），爸爸或媽媽任何一人都可以喺 Talk 回覆，媽媽唔使永遠做唯一接口"],
        "proofNotes": [
            "程式碼證據：`apps/prototype` helper outbox 常數 `helper_outbox_v1` 與 `NetworkException` 佇列（native bridge `012`／`014` 已對照）；`packages/api/src/modules/babyLogs.ts` 註釋「a log is the most MTR-shaped write in the app… `startedAt` is the moment she tapped」。",
            "合約證據：`reference-backend/docs/user-stories.md` Story T2-4 狀態機 `HandoffStatus sent → seen → accepted`（旁支 `question / cant_do / withdrawn`）及 Accept「✓ Seen／我有問題／我做唔到…，確認不寫入家庭記錄、不顯示時間」。",
        ],
        "manualHref": "derived-ux-manual.html#j1",
    },
    {
        "id": "uxf-02", "num": "02", "title": "學校通告一分鐘入曆：影相 → 待確認核實 → 全家共享日曆 → 當日行程",
        "personas": ["hoiyi", "joy", "mei"], "refs": "flows.json: notice-to-calendar ｜ spec/flows.yaml: notice-to-calendar ｜ Story T2-3, T2-5",
        "status": "現行路由在線（已實測 HTTP 200）",
        "userStory": "身為書包日日塞通告嘅媽媽（或者幫手執書包嘅姐姐），我希望影張相就有日期建議、由我核實先入共享日曆，以便我唔使擔心 AI 亂寫日期，亦唔使喺 WhatsApp 相簿搵返通告。",
        "pain": "Hoiyi 紅線之一係「A wrong date（錯日期）」；未經確認自動入曆嘅 AI 好容易出事。",
        "steps": [
            {"kind": "spec", "actor": "helper", "title": "① 姐姐影通告上傳", "desc": "Joy 喺書包見到中文通告即影相傳入；姐姐冇 `calendar.write` 權限（預定義 LINE_PERMISSION `importsSend` 概念），只能交俾家長確認，所以權限界線同流程一致。相片本身會喺頁面最上方顯示。", "route": "/proto/calendar/inbox"},
            {"kind": "figma", "slug": "v1-calendar-custom", "actor": "mum", "title": "② 家長核實並補自訂項目（頁面流程入口）", "desc": "Figma 自訂日曆新增畫面展示手動排程介面；而「待確認收件匣」按 `/proto/calendar/inbox` 註釋將相片放上面、建議欄位放下面（因相片日期唔會被當成自動讀取結果），家長撳「加入日程」或「唔關事」。", "route": "/proto/calendar/inbox"},
            {"kind": "figma", "slug": "v1-calendar-all", "actor": "system", "title": "③ 入共享日曆（系統 vs 自訂標示）", "desc": "確認後日期寫入家庭共享日曆，`calendar` 底欄高亮為 `none`（日曆從首頁「本週計畫」或姐姐日程進入，保持五格底欄穩定）。", "route": "/proto/calendar"},
            {"kind": "figma", "slug": "v1-calendar-day-schedule", "actor": "mum", "title": "④ 當日行程逐項睇負責人", "desc": "當日視圖列出項目負責人與時間；預定義 3.3 設計仲包含港鐵出口與步行分鐘、`CarerCanTick`（簽名／付款／同意書預設唔俾姐姐代剔）同撞車偵測（連車程）。", "route": "/proto/calendar/itinerary"},
        ],
        "timeSave": ["目標「under a minute, with nothing added that she did not check」——一分鐘由紙本變可交接日程，同時守住零未核實項目"],
        "helpOthers": ["姐姐負責第一線發現與拍照，爸爸同媽媽任何一人都可確認加入；祖父母喺 `calendarShared` 睇到共用項目但睇唔到私人項目"],
        "proofNotes": [
            "程式碼註釋：`apps/prototype/src/app/proto/calendar/inbox/page.tsx`「each reading a suggestion until a parent answers (Agnes km102)… 相片喺上面，因為相片的日期不會被自動讀取」。",
            "合約證據：`Story T2-5` 狀態機 `ProposalDecision pending → accepted | edited | rejected`，並註明「未確認不入曆」、畫面含信心條 `t2-07 待確認隊列（信心條）`。",
        ],
        "manualHref": "derived-ux-manual.html#p1",
    },
    {
        "id": "uxf-03", "num": "03", "title": "比賽全鏈路接力：揀比賽 → 爸爸報名 → 姐姐送賽出示 QR → 門市核銷 → 證書",
        "personas": ["agnes", "hoiyi", "joy", "connie"], "refs": "flows.json: competition-register ｜ Story T4-1, T4-2, T4-3 ｜ VoucherService.cs",
        "status": "Figma 與現行頁面覆蓋度高；真實扣款仍為模擬",
        "userStory": "身為想俾爸爸報名、姐姐帶小朋友去比賽嘅媽媽，我希望每一步都喺手機留低正式紀錄，張票可以直接到姐姐手機出示，門口掃完全家見到已核銷，證書之後喺同一個地方領。",
        "pain": "報名、付款人同帶隊人唔係同一個，傳統要喺門口截圖轉發 QR，仲怕重複使用或過期票混亂。",
        "steps": [
            {"kind": "figma", "slug": "v1-competition", "actor": "dad", "title": "① 比賽目錄與篩選", "desc": "爸爸由「發現／比賽」入列表，時間篩選含 `節假日` 晶片面板；卡片印 `報名截止`。", "route": "/proto/matches"},
            {"kind": "figma", "slug": "v1-competition-detail-open", "actor": "dad", "title": "② 報名中詳情（開放窗口）", "desc": "server 窗口 open 時底部浮動「致電 · WhatsApp · 報名」條，主 CTA AA 橙紅漸變；對照 closed／ended 畫面收咗報名條，唔會白填表。", "route": "/proto/matches/[id]"},
            {"kind": "figma", "slug": "v1-competition-detail-ended", "actor": "system", "title": "②b 狀態分支：已結束頁唔再賣飛", "desc": "並排展示 closed／ended 狀態家族，證明詳情頁係參數化模板而唔係兩張獨立硬編頁面；T4-1 另規定收款時重查名額、超額自動全額退款。", "route": "/proto/matches/[id]"},
            {"kind": "figma", "slug": "v1-order-normal", "actor": "helper", "title": "③ 獨立票券 QR（可分享俾姐姐）", "desc": "每位參賽者一張消費憑證（編號行＋QR＋`A 組 · 10:30 · 12 號` 入場標籤）；姐姐 `orders.read ○ vouchers shared with her` 只睇到分享俾佢嘅票，D7 支援離線亮碼。", "route": "/proto/matches/orders/[id]"},
            {"kind": "figma", "slug": "v1-order-voucher-verified", "actor": "staff", "title": "④ 門市掃簽名 QR → 已核銷灰階", "desc": "核銷後 QR 去飽和、編號行改灰字 `憑證已核銷`（Figma 36:4615）；門市用簽名 payload 驗證，第二次掃描 server 回 409 `voucher.already_used`。", "route": "/proto/staff"},
            {"kind": "figma", "slug": "v1-my-competition-certificate", "actor": "vendor", "title": "⑤ 賽後證書領取", "desc": "主辦方後台上傳後，家長喺證書列表見 `待領取／已發放`；領取記錄 server claim，保存原圖另計；未上傳圖像時誠實佔位（修正 LivingOS 曾批評嘅假 placeholder art）。", "route": "/proto/matches/mine/certs"},
        ],
        "timeSave": ["跨四角色接力零截圖轉發；姐姐唔使攞媽媽電話，門市核銷快過手對名冊"],
        "helpOthers": ["爸爸付款（orders.pay）、姐姐持分享票帶隊（獲分享門票離線出示）、門市阿文 `scan_only` 掃碼（限指派場地同時間窗）、主辦方 Connie 發證"],
        "proofNotes": [
            "後端列舉證據（`CommerceEnums.cs`）：`ScanResult` = `Ok, AlreadyUsed, NotValidHere, Expired, Unknown, OfflinePending`；`VoucherService.cs` 註明「a second scan is 409 voucher.already_used」，競爭輸家 `moved == 0` 亦判 `AlreadyUsed`；`NotValidHere` 涵蓋訂單狀態唔係 `ToUse` 或未到 `ValidFrom`。",
            "票券狀態列舉：`VoucherStatus = Valid, Used, Void, Expired`；結算狀態 `SettlementStatus = Open, Calculated, Approved, Paid`（`open → calculated → approved → paid`）——對應 Connie 要求「少啲對數」。",
            "商業邊界聲明：LivingOS T4 核實支付 provider 為 `SimulatorPaymentProvider`（production `503 payment.unavailable`），故「支付成功」在現行環境屬示範模擬，手冊唔當成真收款。",
        ],
        "manualHref": "derived-ux-manual.html#j3",
    },
    {
        "id": "uxf-04", "num": "04", "title": "發現課程與活動：地區／年齡／時間篩選 → 詳情透明收費 → 機構背景",
        "personas": ["agnes", "hoiyi"], "refs": "Story T4-1 ｜ livingos 4.1–4.3 ｜ PO-040 / PO-043",
        "status": "現行目錄與詳情路由在線（非參數路由實測 200）",
        "userStory": "身為想一次幫兩個小朋友搵啱活動嘅媽媽，我希望地區、年齡同時間篩選夠準、課程價錢同課表明碼實價，而唔使逐間機構 PM 問價。",
        "pain": "假價錢海報、已截止海報繼續流傳、以及地區代碼打錯令成區 116 間機構無聲消失。",
        "steps": [
            {"kind": "figma", "slug": "v1-play", "actor": "mum", "title": "① 活動列表（承接退役玩樂列表）", "desc": "獨立「玩樂列表」已退役（PO-040），入口統一至 `/proto/play/activities` 活動列表；卡片印 `報名截止` 避免浪費點擊。", "route": "/proto/play/activities"},
            {"kind": "figma", "slug": "v1-play-district-filter", "actor": "mum", "title": "② 地區篩選（PO-043 代碼兼容）", "desc": "篩選必須同時匹配 API 嘅 `central_western`（116 機構）同靜態字典 `central_and_western`，否則港島中上環成批機構喺畫面消失——呢個係審核發現嘅真實商戶與家長雙輸案例。", "route": "/proto/courses"},
            {"kind": "figma", "slug": "v1-play-age-filter", "actor": "mum", "title": "③ 年齡同分類篩選", "desc": "預定義公共 API `4.1` 提供 42 個子分類、10 個年齡帶（1–216 個月）、6 個價格桶與 `freeOrLowCost` 旗標、8 個香港節日時間晶片（2025–2030 農曆計算）——Mei 揀免費活動亦靠呢個篩選維度。", "route": "/proto/courses"},
            {"kind": "figma", "slug": "v1-play-activity-detail", "actor": "mum", "title": "④ 活動詳情與參加須知", "desc": "活動詳情分頁／收費／日程表／參加須知，頁尾由 server 決定聯絡、可報名或已截止；課程詳情（`course/[id]`）另用價錢先決 hero（`HK$…/N節`＋每節單價＋原價刪除線），課表來自 `GET /api/catalogue/courses/{id}`，空位誠實留空唔編數字。", "route": "/proto/play/[id]"},
            {"kind": "figma", "slug": "lion-06", "actor": "mum", "title": "⑤ 機構背景與驗證狀態", "desc": "機構目錄只列出已驗證且最少一個已上架課程嘅機構（`4.2`），詳情展示教育局註冊、SCRC 狀態（缺資料或過一年標 `未確認`），未驗證機構回 404 保護申請私隱。", "route": "/proto/courses/org/[id]"},
        ],
        "timeSave": ["篩選＋明碼實價取代逐間 WhatsApp 問價與等回覆（推論估算每比較一間慳 20–40 分鐘等待）"],
        "helpOthers": ["商戶喺後台準確維護場次、班額、課表與截止窗口一次，幫幾百個家長慳查詢，同時避免自己收「仲有位嗎」私訊轟炸"],
        "proofNotes": [
            "資料核實：`figma-route-map.json` 記錄 58 條路由有 Figma 映射、111 條無獨立 Figma 畫板以 Capacitor 為準；活動列表退役規則喺 `/proto/play` 現行頁面代碼註釋與 PO-040 確認。",
            "專家影片另走 L1–L3 定案（LISTEN-017/018/019/033），同課程目錄唔同：`/proto/experts` 用後端排序寬卡且每位專家只顯示最新一條片，`約` 字標記估算時間。",
        ],
        "manualHref": "derived-ux-manual.html#p12",
    },
    {
        "id": "uxf-05", "num": "05", "title": "Joy 嘅星期日：請假已可用、Swap 調動要雙方同意、安靜時段唔打擾",
        "personas": ["joy", "hoiyi"], "refs": "flows.json: helper-rest-day ｜ livingos 3.4 ｜ Story T2-6 ｜ LISTEN-037（通知安靜）",
        "status": "部分現行（Leave 已建；Swap 與全日休息阻擋屬規格待接）",
        "userStory": "身為星期日喺中環同朋友聚會嘅姐姐，我希望放假嗰日冇工作訊息轟炸我，如果媽媽想調動星期日，由我自己揀 Agree 定 I can't，而唔係預設我會應承。",
        "pain": "雇主當固定休息日「可以商量」變成「一定要換」，或者深夜 22:05 仲發工作通知。",
        "steps": [
            {"kind": "figma", "slug": "sis-holiday", "actor": "mum", "title": "① 家長視角放假分頁", "desc": "`放假` 分頁睇到姐姐休息日與假期安排（绿色狀態標示），家長喺同一個 `sis` 殼內切換頁籤底欄完全唔郁（Stage 3 模板化重建結果）。", "route": "/proto/calendar/helper"},
            {"kind": "spec", "actor": "helper", "title": "② 姐姐 Leave 頁：每週休息日＋請假表單", "desc": "現行 `/proto/helper/leave` 有每週休息日卡與 `leave` 申請（驗證次序 `needStart → notPast → untilBeforeFrom → needReason`、approved/declined/pending 三態、60 日歷史）。**代碼核實**：呢頁目前表單只提交 `kind: 'leave'`，未包含 `'swap'` 或法定假日類型。", "route": "/proto/helper/leave"},
            {"kind": "spec", "actor": "helper", "title": "③ 預定義 Swap 三態守則（畫面未接通）", "desc": "規格 `3.4` 定義三種 Rest Day Change：`Swap`（須雙方同意，記錄補假 substitute day）、`Leave`（須家長批准）、`Statutory holiday`（即時記錄）；`helper-rest-day` flow 規定姐姐見 `「Agree」／「I can't this time」`，星期日仍掛喺姐姐名下嘅項目提前一日轉入主帳號「要處理」標示 `「冇人負責」`，家長指派時見 `「Joy 今日放假」` 阻擋。對比：**住家陪月冇預設每週休息日**（`芳姐 works a live-in shift`，由更表決定）。", "route": None},
            {"kind": "figma", "slug": "v1-notifications-2", "actor": "system", "title": "④ 安靜時段延遲送達（T2-6）", "desc": "通知設定頁（Figma 通知分頁）對應每位成員獨立通知偏好；T2-6 規定 `DeliveryStatus held_quiet_hours`，摘要卡顯示 **`Sent 22:05 · reached you 06:30`**——媽媽夜晚寫低交代唔會吵醒姐姐，而姐姐瞓醒就見到完整交代！（停課卡按規格走 SMS 後備或特殊安全通知例外。）", "route": "/proto/me/settings/notifications"},
        ],
        "timeSave": ["安靜時段令媽媽夜晚自由寫留言而唔使忍住到朝早先打，亦保護姐姐睡眠；Swap 規則避免無謂爭拗"],
        "helpOthers": ["Joy 留 `For Sunday note` 俾屋企人一次過睇清注意事項，週日晚上全家唔使發訊息問佢"],
        "proofNotes": [
            "真實文案證據：`Story T2-6` 畫面 `t2-08 通知摘要（「Sent 22:05 · reached you 06:30」）` 與 Accept `DeliveryStatus held_quiet_hours`；`flows.json` `helper-rest-day` 各 step 的 `phone` 欄如實記錄咗模擬時曾見到嘅 bug（U-012 星期日仍列全家計劃、U-017 seed 將 07:45 巴士掛喺放假嘅 Joy 名下）——呢啲正正係規格點樣被真機測試打磨嘅證據。",
        ],
        "manualHref": "derived-ux-manual.html#p6",
    },
    {
        "id": "uxf-06", "num": "06", "title": "夜奶、體溫用藥與疫苗：夜班共享一本帳、紅旗唔等 AI",
        "personas": ["karen", "joy"], "refs": "flows.json: baby-log ｜ Story T5-1 ｜ babyLogs.ts ｜ redFlag.fever",
        "status": "現行 baby-logs 與疫苗頁在線；部分 Figma 子卡為設計參照",
        "userStory": "身為凌晨三點抱 BB 嘅媽媽，我希望一撳「同上次一樣」就記到餵奶，而姐姐或陪月記咗體溫同藥物，我同下一更接手嘅人即刻睇到時間同劑量，唔使半夜打電話問。",
        "pain": "地庫診所冇網、換更口頭轉述錯藥、多手機各記各；Karen 明言拒絕只有一句「請諮詢醫生」。",
        "steps": [
            {"kind": "figma", "slug": "yuer-babyhome", "actor": "mum", "title": "① 育嬰首頁與今日摘要", "desc": "育兒中心寶寶側（0–36 個月）顯示今日摘要同快記入口；現行 `/proto/parenting/baby-log` 用 feed／sleep／nappy／growth 四磁貼顯示距離上次紀錄幾耐，配夜晚模式、早產「矯正年齡」同 `同上次一樣` 快記。", "route": "/proto/parenting/baby-log"},
            {"kind": "figma", "slug": "yuer-p03", "actor": "helper", "title": "② 飲奶記錄（Figma 參照）與姐姐 8 類 Log", "desc": "Figma P03 飲奶記錄展示奶量項目結構；現行姐姐 `/proto/helper/log` 用統一 `BabyLogPanel` 支援 8 類快速記錄（埋身餵、樽餵、泵奶、睡眠、尿片、體溫、藥物、生長），server 強制寫入登入者名，client 傳唔到假名。", "route": "/proto/helper/log"},
            {"kind": "figma", "slug": "yuer-p14", "actor": "helper", "title": "③ 健康與體溫記錄＋紅旗離線提示", "desc": "體溫支援五種部位（腋／耳／額／口／肛溫），因為唔同部位臨界值唔同；三個月以下嬰兒腋下 >37.3°C 或耳溫 >38°C 顯示明確立即就醫警號（`redFlag.fever.body` 字串），離線可用、唔等 LLM 生成。不合理數值（未來時間、0 ml）server 回 422 `baby_log.invalid`。", "route": "/proto/helper/log"},
            {"kind": "figma", "slug": "yuer-p09", "actor": "mum", "title": "④ 預約與疫苗（衛生署時間表）", "desc": "記錄已打同下一針預約日期，用衛生署原話、**永不話小朋友「遲咗」**；與家庭日曆預約互相對應，爸爸或陪月帶去健康院前睇同一個時間。", "route": "/proto/parenting/vaccines"},
        ],
        "timeSave": ["夜奶「同上次一樣」1–2 撳完成（推論估算每次慳 1–2 分鐘清醒時間）；共享日誌取代換更口頭對數"],
        "helpOthers": ["陪月（0 底欄＋44×44 朗讀圓碟）與姐姐寫入、爸爸媽媽接手睇；祖父母可睇今日紀錄但查其他日期 server 回 403 `baby_log.out_of_scope`"],
        "proofNotes": [
            "程式碼註釋原文（`packages/api/src/modules/babyLogs.ts`）：1) 寫入唔帶名或 member id，名由 server 寫；2) `startedAt` 喺入佇列前設定（撳掣嗰刻）；3) 祖父母 `baby_log.read ○ today`，跨日 403 `baby_log.out_of_scope`。",
            "來源張力標記：合約故事 `T5-1` Accept 曾寫「helper 只見自己填過的」，同現行跨照顧者共享全日日誌（防重複餵藥）唔一致——手冊已喺「跨來源張力」列明建議 Owner 書面確認。`T5-1` 亦規定 `health` 類加密同「私密內容永不進 advisor context」。",
        ],
        "manualHref": "derived-ux-manual.html#j4",
    },
    {
        "id": "uxf-07", "num": "07", "title": "Karen 嘅關鍵時刻：離線 `我要生喇` 卡同「我哋有變化」哀傷保護",
        "personas": ["karen"], "refs": "flows.json: birth-day, pregnancy-change ｜ design doc D11 ｜ Karen personas.json",
        "status": "prep 現行可用；生產總卡聚合與「我哋有變化」屬預定義待實作",
        "userStory": "我希望生孩子嗰刻一撳就攞齊產房電話、中文路線同清單；而如果我哋遇到失去 BB 嘅打擊，App 唔好再日日彈賀卡同嬰兒用品廣告傷害我。",
        "pain": "緊急陣痛時分散資訊搵唔切；絕大多數育兒 App 只為「順利懷孕生產」一條劇本設計，遇到小產／NICU 時繼續慶祝推送造成二次傷害。",
        "steps": [
            {"kind": "figma", "slug": "yuer-p06", "actor": "mum", "title": "① 產前準備參照（注意 D11 範圍）", "desc": "圖示 Figma P06 原為惡露記錄頁——呢頁同 P07 母乳庫存已被 owner 裁決 **D11 延後**（後端模型與醫護文案未齊），所以本流程明確以紅色標記佢「未推出／延後」而唔係當成可用功能；真正現行可用嘅產前準備頁係 `/proto/parenting/prep`（家庭自寫 birth-plan 與待產清單）。", "route": "/proto/parenting/prep"},
            {"kind": "spec", "actor": "mum", "title": "② 預定義 `我要生喇` 離線總卡（flow `birth-day`）", "desc": "目標原文：`Everything needed in one place, working without signal: the hospital number, the route, the bag checklist and who to tell`。預設醫院電話、**中文寫俾的士司機嘅路線**、宮縮計時同待產清單一卡集齊 → 撳後 `Pushes pause` 推播暫停 → 出世後父母任一人撳「寶寶出世喇」（保留孕期紀錄）→ 爸爸接手 42 日內出世紙登記。現行已具備清單部分，一卡聚合畫面屬待接入規格。", "route": None},
            {"kind": "spec", "actor": "mum", "title": "③ `我哋有變化` 觸發（可由爸爸代撳）", "desc": "入口放育兒或設定（`Either parent can trigger it`），同「寶寶出世喇」嚴格分開並二次確認，文案須醫護簽核；離線可觸發（本機即時生效，其他家庭裝置於 sync 時生效）。規格原註：手機路徑 `/pregnancy/changes` 未見於現行 169 條 `/proto` 路由，模擬檔案亦註明「Not exercised in any simulated week」。", "route": None},
            {"kind": "spec", "actor": "system", "title": "④ 原子煞停 → 支援 → 用戶自決保留", "desc": "四步狀態機（本卡用純 CSS 流程圖呈現）：`即時停止`（所有家庭成員裝置停晒孕期內容、週推送、嬰兒用品優惠、里程碑慶祝同分享提示）→ `支援`（醫院／MCHC 後續、哀傷與圍產期情緒支援、**18111**，號碼離線 cache、零購物）→ `之後`（選擇暫停、私下保留回憶或刪除孕期檔案）→ `永不無聲復活`（無確認唔刪、用戶冇要求唔再彈返）。", "route": None},
        ],
        "timeSave": ["生產卡慳返陣痛中翻訊息搵地址電話嘅 10–15 分鐘；保護開關慳返媽媽喺最脆弱時逐個平台取消訂閱同封鎖廣告嘅痛苦勞動"],
        "helpOthers": ["Marcus 喺預定義設計入面可以幫手預設路線、喺產房外管理推播，亦可以喺太太唔想碰電話時代觸發保護；MCHC 同公立支援保持為主醫療路徑"],
        "proofNotes": [
            "純文字原文證據（`flows.json` `pregnancy-change` step `system` 欄）：「Stops pregnancy content, weekly pushes, baby-product offers, milestone celebrations and share prompts at once, on every family member's device」；支援步驟「Hospital and MCHC follow-up, bereavement and perinatal mental-health support, 18111; nothing to buy」；`req` 欄「All pregnancy-linked content and commerce halted atomically」。",
            "D11 延期證據：owner `All A` D11 明確裁決 P06 惡露詳細追蹤與 P07 母乳庫存延後至後端欄位與醫護文案獲批——所以呢兩張 Figma 畫面喺故事板顯示為「延後參照」而非「已交付」。",
        ],
        "manualHref": "derived-ux-manual.html#j14",
    },
    {
        "id": "uxf-08", "num": "08", "title": "Mei 嘅現實約束：5GB 數據第 20 日用完、免安裝公益飛與免標籤 SEN 路線",
        "personas": ["mei"], "refs": "flows.json: foundation-event, lite-mode, worry-to-support ｜ livingos 3.2, 4.1 ｜ Worries 後端",
        "status": "預定義規格為主（Worries 與 freeOrLowCost 後端在，手機獨立頁未接）",
        "userStory": "我想要免費資源，但唔想被當乞丐；手機得 64GB 快滿、數據成日用盡——最好唔使下載 App 就報到名、冇網都入到場，而小朋友嘅擔心有真正免費嘅社工同學校出路，唔係補習廣告。",
        "pain": "貧窮標籤羞恥感、舊機儲存爆滿、預付數據中斷、SEN 搜尋被付費廣告霸佔。",
        "steps": [
            {"kind": "spec", "actor": "mum", "title": "① 掃社工海報 QR → 免安裝 H5 登記", "desc": "短連結（格式例 `aimeee.hk/e/…`）開手機網頁，唔使裝 App，用手機號碼一分鐘幫 Hei 報名；目標原文：`Registered in a minute, with a ticket that works with no data, and no sense of being a charity case`。", "route": None},
            {"kind": "spec", "actor": "system", "title": "② 免費與收費票一模一樣＋出示模式", "desc": "純 CSS 示意（非產品截圖）：門票卡淨係印活動名、日期地點、QR 同姓名，無「慈善／贈票」字樣，支援離線出示模式或現場報姓名；符合 `free and paid tickets look identical`。可參考右邊現行玩樂自選篩選 Figma 頁嘅結構設計語言，但注明呢張係 Figma 現行篩選頁而非公益票頁。", "route": None},
            {"kind": "figma", "slug": "v1-play-custom-filter", "actor": "mum", "title": "③ 現行篩選介面參照（對應 `freeOrLowCost` 後端旗標）", "desc": "呢張係現行 Figma 自選篩選畫面，用嚟展示篩選 UI 家族；後端公共目錄 `4.1` 已有 `freeOrLowCost` 旗標同 `p0_100` 價格區間可支援 Mei 主動篩走負擔唔起嘅班。注意：呢張唔係 Mei 專屬「慳數據模式」頁——`lite-mode` 專頁喺 169 條 `/proto` 路由中未見（後端早期有 `lite_mode` 欄位但 LM-1 記錄當時無讀取方）。", "route": "/proto/courses"},
            {"kind": "spec", "actor": "mum", "title": "④ 「我有啲擔心」SEN 五步路線圖（規格卡）", "desc": "純 CSS 步驟示意：`揀主題（專注／讀寫／言語／社交）` → `睇免費路線（學校 SENCO → 家庭醫生／MCHC／衛生署 DH CAS 評估 → NGO 社工）` → `拎給老師約見信短範本` → `今晚試吓（功課切短段 short blocks＋活動休息 movement breaks）` → `自願 opt-in 兩星期後跟進`。全程無評分標籤、無補習推銷（D5／D2）。", "route": None},
        ],
        "timeSave": ["免安裝網頁報名慳返清手機空間裝 App 嘅 15–30 分鐘；路線圖＋約見信範本慳返網上盲搜同寫信嘅幾個鐘"],
        "helpOthers": ["社工派發 QR 作信任入口；學校 SENCO 收到清晰約見信；外婆（黃家婆婆）喺大字日程睇到活動安排幫手湊孫；安全與情緒功能永不付費上鎖"],
        "proofNotes": [
            "後端端點核實（`backend/Server/Endpoints/Families/Children/Worries/`）：`Index`、`Save`、`Patch`、`Delete` 端點檔案存在；預定義 `3.2` 規定 SEN Notes 最多 4000 字加密、`Never visible to helpers/grandparents/drivers` 與 `Never used for recommendations`；Child Worries 追蹤路線列明 `MCHC, family doctor, DH CAS, SENCO`。",
            "紅線原文（`personas.json` Mei）：「免費嘅嘢我最想要，但唔好搞到我好似乞人咁。」設計含義列明 `Lite mode: small downloads on Wi-Fi only, SMS tickets and reminders, storage cleanup` 同 `nothing locked that affects safety or wellbeing`；`Story T2-6` Accept 亦寫明「停課卡走 SMS 後備」。",
        ],
        "manualHref": "derived-ux-manual.html#p4",
    },
    {
        "id": "uxf-09", "num": "09", "title": "AI 顧問由揀人、授權、安全分流到一撳執行（兼顧 LISTEN-037 鍵盤與收起建議）",
        "personas": ["hoiyi", "raymond"], "refs": "flows.json: weekend-ai, advisor-safety ｜ Story T3-1 ｜ LISTEN-037 ｜ D3",
        "status": "現行路由完整（已實測相關頁 200）",
        "userStory": "我希望問廣東話就攞到有根據嘅答案，仲可以一撳將建議變成日程或者打開任務包；遇到危機佢即刻彈求助資訊，同埋打字時鍵盤同建議晶片唔好霸晒個畫面。",
        "pain": "每次向 AI 自我介紹屋企背景好嘥時間；AI 講完一大篇家長仲要自己開五個 App 執行；舊 Chat 介面冇收鍵盤掣兼堆滿建議晶片。",
        "steps": [
            {"kind": "figma", "slug": "v1-pick-ai-mum", "actor": "mum", "title": "① 選擇AI（中央 eee 入口）", "desc": "Figma `20选择ai-妈妈`（Figma 圖層原名）對應 `選擇AI` 頁。現行 i18n 四位顧問名：家教顧問（education）、理財管家（finance）、健康師（health）、心靈導師（wellbeing），另有 `直接問`（justAsk，連參考連結但冇顧問設定）。Agnes 19 Dec 裁決 eee 先入呢頁（PO-029）；商業上四顧問分流屬 Phase 2 未報價。", "route": "/proto/chat/pick"},
            {"kind": "figma", "slug": "v1-ai-agreement-modal", "actor": "mum", "title": "② 私隱政策閘門（預設未剔選）", "desc": "首次入 chat 出阻擋式政策 bottom sheet（`data-gate`），checkbox 唔預設剔選；`listener` 規則要求用戶主動授權先送資料去 AI。注意正確覆層係半透明遮罩疊喺 live 宿主上，唔係 Figma 畫圖用嘅實色 `#B8B6BB` 灰底（PO-036）。", "route": "/proto/chat"},
            {"kind": "figma", "slug": "v1-chat-thinking", "actor": "system", "title": "③ 安全分流先於模型生成", "desc": "訊息先經 `_safety.ts`（由 server 安全配置生成 `safety.gen.json`）分級 `general → crisis/emergency`；危機語句即刻回安全卡唔生成長文（Story T3-1 Accept）。離線時紅旗熱線卡都彈到。回答標明來源／證據等級（`t3-02` 設計）同「唔係醫療意見」。", "route": "/proto/chat"},
            {"kind": "figma", "slug": "v1-chat-recommended-task-pack", "actor": "mum", "title": "④ 推薦卡一撳入任務包／日程", "desc": "答案下方附行動卡（`_rec-card` 任務包、活動卡；`_bank-card`；`_calendar-card`），將「睇完建議再自己搵頁面」變成一撳直達。成人對話對該成人保密（`neverOthersChats`，連老公都睇唔到）——T3-1 Accept 明寫。", "route": "/proto/chat"},
            {"kind": "figma", "slug": "task-03-day1-face", "actor": "mum", "title": "⑤ 落地親子任務", "desc": "撳推薦卡直接進入 L1 任務頁，即刻有台詞同 3–5 分鐘步驟，完成 AI 建議到行動嘅最後一公里。", "route": "/proto/tasks"},
        ],
        "timeSave": ["家庭背景（孩子檔案年齡等）做 context chips 減少重複自我介紹；行動卡將「讀完 → 開另一頁 → 重打資料」4–6 步縮成 1–2 步"],
        "helpOthers": ["爸爸有自己嘅私人 AI 對話（可以問海外開支或教養而唔被老婆翻記錄）；祖父母都有自己嘅私人 Aimeee 助理入口（`assistant`）；青少年 Daisy 有自己私密 AI 對話"],
        "proofNotes": [
            "LISTEN-037 驗證檔案紀錄（2026-12-11）：原生插件 `@capacitor/keyboard 8.0.6`，鍵盤收起支援 `Keyboard.hide`＋瀏覽器 blur fallback、Escape／外點／送出收起；對話進行中收起腳本問題、行動磁貼與目錄建議（留明確 toggle 重開）。量得 `composerHeightPx: 64`、`sendButtonPx: 52`、390×844 與 430×932 無橫向溢出；紀錄誠實標明 `physicalKeyboardVerified: False`（未喺實體機測鍵盤動畫）——本手冊照引呢個誠實標界。",
            "配額版本史：T3-1 初稿寫 `ai_allowances` 每月扣減、舊提案有「每月 50 條」，現行 D3 `All A` 與代碼以 server／admin entitlements 每日預設 `20/40/120/無限` 為準，SSVIP 無限唔設假配額牆。",
        ],
        "manualHref": "derived-ux-manual.html#j9",
    },
    {
        "id": "uxf-10", "num": "10", "title": "任務包冇罪疚感閉環：0/7 開始 → 台詞卡 → 唔肯玩退路 → 完成 → 7/7",
        "personas": ["hoiyi", "mei", "agnes"], "refs": "flows.json: task-pack ｜ LISTEN-020 / 021 ｜ D5 ｜ packs.ts",
        "status": "現行頁面與 API 核實（L1 單包）",
        "userStory": "我想每晚同仔女有一小段唔使諗嘅親子時光，就算佢今日唔肯玩都唔會覺得自己失敗或者斷咗紀錄。",
        "pain": "任務包太多選擇、Figma 舊圖（3–4 歲）同真實包（18–24 個月）唔對；連勝 streak 令父母更焦慮。",
        "steps": [
            {"kind": "figma", "slug": "list-020", "actor": "mum", "title": "① 進度 0/7 剛開始", "desc": "任務進度梯首頁狀態（0/7）。`packs.ts` 明定規則：**no percentage and no streak**，只有完成次數對目標（`doneCount/target`）——冇連續打卡罪疚感。", "route": "/proto/tasks"},
            {"kind": "figma", "slug": "list-023", "actor": "mum", "title": "② 進度 3/7 進行中", "desc": "梯級卡顯示進度軌（`#E9DFF2` h6）與 `3/7` 紫字（`#895AB7`）；進度為家庭層級（API `/api/families/{familyId}/packs/{packId}`），爸爸接手睇到同一條梯。", "route": "/proto/tasks"},
            {"kind": "figma", "slug": "task-03-day1-face", "actor": "mum", "title": "③ Day 1 台詞卡與 3–5 分鐘步驟", "desc": "畫面有 `可以先這樣說` 紫色台詞框、`不需道具`、編號圓章步驟；內容只用 Agnes 指定 L1 工作簿文字與 `L1 修訂版` 圖（`LISTEN-021` 原話：ignore all figma images and use only Agnes's linked workbook）。", "route": "/proto/tasks/[id]"},
            {"kind": "figma", "slug": "task-c01-day1-done", "actor": "mum", "title": "④ 完成後動態引導下一天", "desc": "`✓ 第1天完成` 與 `1/7` 漸變進度條，主 CTA 動態 `開始第 2 天`、次按鈕 `返回 7 天任務包`；完成畫面收起全局底欄令注意力聚焦下一步。", "route": "/proto/tasks/[id]"},
            {"kind": "figma", "slug": "list-027", "actor": "dad", "title": "⑤ 7/7 全部完成（爸爸接手都得）", "desc": "完成後冇「失敗／斷線」標示；L1 冇 `outcomesHeadingZh` 就隱藏成果徽章（PO-044 有 server 欄位先顯示），白色年齡 holder r8 標正確 18–24 月而唔係舊稿 3–4 歲。", "route": "/proto/tasks/mine"},
        ],
        "timeSave": ["「照住台詞讀就得」慳返每晚 15–20 分鐘備課諗遊戲時間（推論估算）；爸爸或姐姐可直接接手帶玩"],
        "helpOthers": ["預定義 T3-2 `t3-06` 補充「停手線、攰版、兄弟姊妹版」版本概念，正正對應 Mei 嘅 3 分鐘攰版需求同多孩家庭一齊玩嘅彈性"],
        "proofNotes": [
            "內容裁決證據：`customer-instructions.json` `LISTEN-020`（`直接replace之前所有內容`）與 `LISTEN-021`（`there is only one. 任務 … ignore all figma images`）皆狀態 `verified`；原稿包名陷阱（`list-020` 等圖檔名 Aimeee 任務清單）與現行 18–24 個月包分開標示。",
            "`packs.ts` 註釋：`no row is summed, and 任務 draws no number`（清單頁不亂加總），並明寫冇百分比冇 streak——呢啲係代碼層寫死嘅反焦慮設計。",
        ],
        "manualHref": "derived-ux-manual.html#j5",
    },
    {
        "id": "uxf-11", "num": "11", "title": "三個帳本視覺分流：獎勵星星、小銀行零用錢、米星積分永唔溝亂",
        "personas": ["hoiyi", "agnes", "mei"], "refs": "Owner D1 / D2 All A ｜ PO-042 ｜ CommerceEnums",
        "status": "現行路由在線（規則有明確代碼／裁決依據）",
        "userStory": "小朋友做家務賺嘅星星、我每週俾佢嘅零用錢同 App 送嘅米星積分要分開三本數，爸爸幫手確認嗰陣兩公婆都睇到同一個帳，唔會搞到小朋友以為星星可以直接當錢使。",
        "pain": "三種虛擬數字加埋一個總數；未完成被扣星、兄弟姐妹比分數、存款自動劃走令小朋友唔明儲蓄決定。",
        "steps": [
            {"kind": "figma", "slug": "yuer-reward-stars", "actor": "dad", "title": "帳本 B①：獎勵星星總覽", "desc": "孩子各自嘅獎勵星星（獨立餘額、唔同兄弟姐妹比較）；家長可自訂獎勵任務同禮物。", "route": "/proto/ai-tools/rewards"},
            {"kind": "figma", "slug": "reward-exchange-confirm", "actor": "dad", "title": "帳本 B②：兌換確認彈窗", "desc": "用星星換禮物前先彈確認，避免小朋友誤觸；禮物來自家長自訂清單（D1 規則）。", "route": "/proto/ai-tools/rewards"},
            {"kind": "figma", "slug": "reward-gift-exchanged", "actor": "mum", "title": "帳本 B③：已換禮物顯示真實餘額", "desc": "完成兌換後展示**扣除禮物成本後嘅真實剩餘餘額**（D1 A 修正咗舊稿數字唔啱嘅錯誤）；未完成任務絕唔扣已賺嘅星星。", "route": "/proto/ai-tools/rewards"},
            {"kind": "figma", "slug": "yuer-bank-01-balance", "actor": "mum", "title": "帳本 C①：小銀行結餘（記帳非真錢）", "desc": "2–10 歲財商記帳本，唔綁銀行卡唔轉真錢；收入（零用錢／利是）與支出按分類記錄，家長確認先入帳。", "route": "/proto/ai-tools/bank"},
            {"kind": "figma", "slug": "bank-allocate-savings-goal", "actor": "mum", "title": "帳本 C②：明確分配儲蓄目標", "desc": "小朋友同家長一齊決定撥幾多入儲蓄目標（D2 A：儲蓄只喺明確分配動作先變，**絕唔喺每次入錢時自動劃走**）。", "route": "/proto/ai-tools/bank"},
            {"kind": "figma", "slug": "bank-allocated-savings-goal", "actor": "mum", "title": "帳本 C③：已分配至儲蓄目標", "desc": "確認後結餘同儲蓄目標進度清楚分開呈現；每月使錢概覽（`bank-monthly-overview` 等）自動分類統計，親子 5 分鐘理財傾偈唔使 Excel。", "route": "/proto/ai-tools/bank"},
            {"kind": "figma", "slug": "v1-my-stars-1", "actor": "mum", "title": "帳本 A：平台米星錢包", "desc": "米星係平台忠誠積分（會員贈送、簽到、好友邀請），喺米星商城換禮券——同上面兩個兒童帳本完全獨立結算。餘額 `null` 顯示 `未開始` 而非誤導嘅 `0`。", "route": "/proto/stars"},
        ],
        "timeSave": ["爸爸晚上幫手確認星星同零用錢，媽媽唔使親自對數；自動分類月結慳返抄收據時間"],
        "helpOthers": ["父母雙方均具確認權；家長自訂獎勵禮物將消費導向體驗同特權，並透過小銀行教理財概念"],
        "proofNotes": [
            "架構分界：`/proto/ai-tools` hub 只有 `獎勵` 與 `模擬小銀行` 兩卡（PO-042，`童夢繪成真`／CV 已按 Agnes 23 Dec 刪除；`draw` 等檔案保留但無連結入口）。",
            "米星合約規則標示 provisional：`Story T5-3` Accept 記錄賺／換比率屬 provisional（D-3 裁定）及 tier 加權 VIP 1.2×、餘額不足或斷貨回 409——呢啲舊提案數字同現行 server 設定需分開睇，手冊如實引錄並標 provisional。",
        ],
        "manualHref": "derived-ux-manual.html#j6",
    },
    {
        "id": "uxf-12", "num": "12", "title": "DSE 放榜 48 小時與私隱：Raymond 想幫 Daisy，但 Daisy 話事",
        "personas": ["raymond"], "refs": "flows.json: dse-results ｜ livingos 3.6, 3.11 ｜ U-011 / U-013 手機紀錄",
        "status": "部分規格（升學／學校頁在；專屬放榜離線 checker 屬流程規格）",
        "userStory": "Daisy 希望自己掌握改選決定同時間；爸爸 Raymond 想喺 48 小時窗口入面俾到實際支援，但唔想偷睇個女未同意分享嘅資料。",
        "pain": "放榜日節奏以「小時」計、外圍中介貸款硬銷圍剿、父母越緊張越容易過界令子女收埋自己。",
        "steps": [
            {"kind": "figma", "slug": "v1-school", "actor": "teen", "title": "① 學校與升學資訊基礎（共用公開資訊）", "desc": "`teen` 角色特別豁免開放 `/proto/schools` 同 `/proto/resources`——全 App 只有家庭角色同青少年可以入呢兩個目錄，方便中學生自己做功課。", "route": "/proto/schools"},
            {"kind": "figma", "slug": "v1-school-network-filter", "actor": "mum", "title": "② 篩選次序清晰（校網先揀階段）", "desc": "雖然校網主要關乎小一，同樣嘅「唔好俾無效篩選組合出現」原則用喺升學目錄：未選階段點校網顯示 `請先選擇階段後，才能查看相應校網` 而非錯誤空表。", "route": "/proto/schools"},
            {"kind": "spec", "actor": "teen", "title": "③ 48 小時改選窗與私人成績（預定義 flow `dse-results`）", "desc": "純 CSS 規格示意：Daisy 嘅 48 小時 slot 私人預設、提醒只發俾佢，跨日顯示 `至 7月17日 09:00`／`（續）` 而非「全日」（`flows.json` 手機註記 U-011 曾發現 Day 2 誤標「全日」嘅 bug）；入分可選、離線歷年收分檢查器標明來源年份；畫面常設 **18111** 同冷靜退路（自資／副學位／VTC／海外），**零商業廣告（D5）**。", "route": None},
            {"kind": "spec", "actor": "dad", "title": "④ 家長版頁面：「今日點樣陪佢」而非監控", "desc": "爸爸開自己嗰頁只見陪伴建議、18111 同公開日期；若撳入 Daisy 嘅青少年頁連結，頁面應講明 `「呢頁係 Daisy 用嘅」` 並提供家長版入口（U-013 規則）；爸爸只見到 Daisy 主動分享嘅 shortlist（不帶分數標記或修改時間戳），Daisy 收回分享時**靜音處理、唔通知家長**（`3.11` `Revoke sharing silently`）。", "route": "/proto/admissions"},
        ],
        "timeSave": ["離線預下載清單與收分檢查喺放榜現場網絡擠塞都用到；共享 shortlist 取代爸爸成日問「你改咗未」"],
        "helpOthers": ["Daisy 自主決定分享邊幾項俾爸爸定媽媽；Winnie（輪班護士媽媽，喺 LivingOS 曾家 seed 係 admin）同 Raymond（co_parent）分工接更；`幫手俾錢`（Pay Request）規則讓 Daisy 約專家時爸爸只見金額標籤而睇唔到對話（後端 Requests 端點在，手機畫面待接）"],
        "proofNotes": [
            "預定義規格矛盾如實並列：`3.6` 寫 JUPAS 正式改動 `Teen-only (parents forbidden)`，而家長有權睇官方公開日程同 Daisy 主動分享嘅 shortlist——現行代碼 `co_parent` 區塊亦列有 `admissions` 可開關項（針對非 JUPAS 改動嘅一般升學資料／track 管理需按細項權限區分）。",
            "D5 場景禁廣告鐵證：`flows.json` 放榜 step `system` 原文「Results-day mode… 18111 on screen, no promotions」，配合預定義 3.3 `NoCommerce flag (results days, pregnancy, health)`。",
        ],
        "manualHref": "derived-ux-manual.html#p7",
    },
]
