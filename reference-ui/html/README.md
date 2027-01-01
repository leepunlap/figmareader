# Aimeee Reference UI (HTML / CSS / Vanilla JS)

純本地、零網絡請求、非硬編碼嘅 Aimeee 可點擊參考介面。所有資料來自預先生成嘅 `data.js`（`window.FAKE_DATA`），所有狀態變動只儲存喺記憶體，重新整理頁面或撳「重置示範資料」即可還原。

## 如何開啟

### 1) 直接用 `file://` 開（唔使伺服器）
雙擊 `index.html`，或者喺終端執行：

```bash
open /Users/blee/src/FigmaReader/reference-ui/html/index.html
# 或直接指定頁面 hash：
open "file:///Users/blee/src/FigmaReader/reference-ui/html/index.html#/proto/home"
```

所有 JS 都用普通 `<script src="...">`（非 ES module），`data.js` 直接定義全域資料，唔用 `fetch()`、唔用外部字體或 CDN，所以 `file://` 完全離線可用。

### 2) 用本地 HTTP 伺服器開

```bash
cd /Users/blee/src/FigmaReader/reference-ui/html
python3 -m http.server 8765 --bind 127.0.0.1
# 然後瀏覽 http://127.0.0.1:8765/index.html#/proto/home
```

## 頂部預覽控制列（手機框外）

- `手機框預覽 390`：置中 390×844 圓角手機框，頂部 48px 狀態條（9:41、120×32 黑色 Dynamic Island、訊號電量圖示），底部白色 TabBar 貼齊手機底邊並延伸至 home indicator 區域。
- `全頁寬度`：100% 寬度、高度 100dvh（扣起外圍工具列），隱藏 Dynamic Island，內容與固定底欄維持 flex 佈局，主區域獨立捲動。
- `目錄 Hub` / `首頁`：快速進入路由目錄或首頁。

## 檔案架構

- `index.html` — 手機外框、狀態條、header、`.scroll-area`、bottom-region、overlay 與 toast 容器，依序載入 CSS 與 classic scripts。
- `theme.css` — **唯一存放所有 hex 色碼嘅檔案**（`:root` CSS custom properties，包括 AA CTA 漸層 `linear-gradient(100deg,#E0533A 0%,#D9542B 85%)`、Wishes 4 狀態語義色、Me 漸層 token、圓角、間距、`11/12/13/14/16/18/20/22/28/30/34px` 字級 token）。
- `styles.css` — 只引用 `var(--…)` token 嘅排版與元件樣式，無內聯 hex。
- `js/i18n.js` — `t(key)` / `pick(zh, en)` 雙語字典、Wishes `STATUS_META`、通用廣東話鼓勵文案。
- `js/store.js` — 單一記憶體 store、hash router（path 參數與 `?id=`、`?child=`、`?tab=`、`?state=`、`?product=`、`?step=` query 解析）、內部 `navStack`（支援 push / replace / back）、`activeFor` 與 `shouldShowGlobalTabBar` 純函式、所有領域動作（投票、提意見、babyLogs、訂單、星星三帳、重置）。
- `js/components.js` — 線性 SVG 圖示庫、header / 5-slot TabBar（88×88 `eee_fab.png` 突出 32px、56px 白 bar）/ DetailFooter、chips、segmented、QR 方塊圖、bottom sheet / dialog 渲染（`position:absolute; inset:0` 喺 `.phone-stage` 內，scrim `rgba(0,0,0,0.45)`，支援 scrim 點擊、關閉鈕與 `Escape` 關閉）。
- `js/views-home.js` — Home、搜尋、目錄 Hub、通知、額外 Home 模組頁、補充家庭信息、合作與夥伴。
- `js/views-discovery.js` — 課程/機構/課程比較、活動 4 篩選 sheet、比賽詳情、共用四步報名（items → participants → pay → done）、訂單 QR 票券、我的比賽、證書、學校（含校網前置條件提示）。
- `js/views-me.js` — Me 主頁、設定、通知、私隱（本地 JSON 匯出 + 註銷申請/撤回狀態機）、語言、收藏、家庭成員與邀請、好友邀請、文件夾、孩子 CRUD 與 3-tab 檔案、家庭報告、聯繫/關於、登入頁。
- `js/views-tools.js` — Wishes 兩模式 hub（含甜甜圈 SVG、凍結投票排序、草稿保留）、VIP、米星錢包/明細/商城/商品 5 狀態、AI 工具 2 卡（獎勵 + 小銀行獨立帳）、Tasks 市場/詳情/Day 步驟與完成狀態機、AI 顧問選擇與對話（首次私隱同意、點讚點踩、配額 upsell modal）。
- `js/views-parenting.js` — 全部日曆（2027 年 1 月週一起 offset=4）、姐姐日程 `sis` 4 tabs、育兒 Hub 階段切換、孕期日誌、孕吐完整 CRUD（增/改/刪確認）、BB TrackSheet、成長時間線、疫苗/胎動等簡潔互動子頁，以及姐姐、陪月、長輩、司機、門市職員五個非家長角色外殼。
- `js/app.js` — 路由表（靜態優先於 `:id` 動態段）、渲染循環、統一事件委派（`data-action`、`data-go`、`a[href^="#/"]`、`data-input`、change、鍵盤）、手機框/全頁切換、Home 模組滑動手勢。

## 路由目錄說明

入面最完整嘅互動路由目錄喺 **`#/proto/hub`**（任何頁面右上角 `目錄` pill 或首頁 `目錄` 按鈕均可進入），按 6 大領域分組列出約 90 條實際路由連結，每條都寫明支援嘅參數。重點路由包括：

- **Shell / TabBar**：`/proto/home`、`/proto/courses`、`/proto/tasks`、`/proto/me`、`/proto/chat/pick`（中心吉祥物 eee 專屬目的地）。`activeFor` 規則與 `EXCLUDED` 前綴、非家長角色、`enroll/checkout/pay/done` 段及自帶 DetailFooter 畫面自動隱藏全局 TabBar。
- **Wishes**：`#/proto/wishes`（預設提意見，草稿切換保留）、`#/proto/wishes?tab=board`（大家的意見，`最多支持` 預設排序、首票凍結排序、無限重複投票唔會退讚、`決定做` 藍色段條件顯示同 `顯示決定做示範` 開關、提交後 Thanks 卡）。
- **課程 / 活動 / 比賽 / 訂單 / 學校**：支援 `/proto/courses/course/cs1`、`/proto/courses/org/org0`、`/proto/courses/compare?a=cs1&b=cs2`、`/proto/play/activities`（含 `?empty=1` 空狀態預覽）、`/proto/play/ac1`、`/proto/matches/m1?state=open|ended`、`/proto/matches/m1/enroll`、`/proto/matches/orders/ord1`（核銷碼 `4821`）、`/proto/schools` 等。
- **Me 系列**：`/proto/me/children`、`/proto/me/child`（或 `?child=c1` 編輯）、`/proto/me/children/c1?tab=basic|activities|certificates`、`/proto/me/settings/privacy`、`/proto/me/family/invite` 等。
- **姐姐日程與跨角色記錄**：
  1. 喺 Hub 撳 `姐姐模式`（切去英文介面，進入 `/proto/helper`），或者直接喺姐姐日程頂部撳 `切換去姐姐視角`。
  2. 撳 `Log` 卡進入 `/proto/helper/log`（8 個快速 tiles，預設小朋友 `晴晴 c3`），撳 `Save` 寫入共用 `babyLogs`。
  3. 撳 `睇家長視角（切去家長姐姐日程）` 一鍵切返家長模式並打開 `/proto/calendar/helper?tab=child-records&child=c3`，啱啱記低嘅 summary 即時顯示喺家長 `小朋友紀錄` 列表。
- **門市核銷**：`#/proto/staff` 預設核銷碼 `4821`（對應 `ord1`），撳 `查詢票券` → `確認核銷` 會將該訂單 `voucherState` 改為 `used`，顯示 `已核銷` 印章；家長 Me 選單嘅 `核銷` 行則按 live 規則彈出 round-two toast。
- **三個獨立經濟體**：家長 `米星`（`/proto/stars`）與小朋友 `獎勵星星`（`/proto/ai-tools/rewards`）及 `小銀行零用錢`（`/proto/ai-tools/bank`）完全獨立計算。

## 自動化驗證

`verify.mjs` 使用 Node v26 內建 `WebSocket` 連接 Chrome DevTools Protocol（唔使 npm install），會自行啟動並在 `finally` 中強制終止 `python3 -m http.server 8765` 同 headless Chrome（`--user-data-dir=/tmp/refui-html-chrome-profile`）。

```bash
/Users/blee/.nvm/versions/node/v26.13.1/bin/node verify.mjs
```

驗證內容（同時喺 `file://` 與 `http://127.0.0.1:8765` 執行核心檢查）：
- 7 個指定路由底欄貼底（`<2px`）、捲動 `scrollTop=400` 底欄零位移、header 標題唔重疊 Dynamic Island、無水平溢出。
- 掃描 Hub 全部目錄連結與 16 個 Home 模組路由，確認全部正常渲染且圖片載入成功。
- 真實 DOM 點擊流程：首頁模組入 Wishes → 切換 `大家的意見` → 投票兩次加 2 兼顯示 `✓ 已支持`（再投一次仍加 1、排序凍結）→ 切回 `提意見` 草稿完整保留；Hub 切 `姐姐模式` 入英文 `/proto/helper` → 開 `/proto/helper/log` 加紀錄 → 一鍵 `睇家長視角` 喺 `小朋友紀錄` 見到新紀錄。
- 孕吐 CRUD、姐姐日程跨週已加入狀態、任務完成狀態機、VIP 贈送條件與模擬開通、AI 同意與配額規則、米星兌換、小銀行家長確認、門市 4821 核銷、報名四步流程、私隱匯出與註銷狀態機等。
- 全程收集 `Runtime.exceptionThrown` 與 `console.error`，要求 **0 errors**；完成後檢查 8765 與 9333 端口無殘留監聽。

截圖輸出喺 `screenshots/*.png`（手機框截圖、全頁寬度截圖、跨角色記錄後截圖等共 18 張）。
