# Figma 4× export queue — v1.0 + Tasks (prepared 2026-12-31)

> **2026-12-31 更正與進度更新**：Batch 1 的 12 張畫面已匯出並建成（`source/v1new-20261231/`、線上已驗證）；
> Batch 3 的 2 個全頁畫面（`C01`、`03 Day 1`）已匯出並建成，其餘 4 個是 318px 寬的內部「元件」圖層而非全頁畫面。
> Batch 2 原本列出的 10 個「2–8% 漂移」是**單位乘了 100 倍的計算錯誤**（`pct96_half` 本身已是百分數），已更正如下，**不需要重匯出**。
> 原始紀錄保留在下方各節並標註更正後數據。

Source of truth: `audit-sync/v1-manifest.json` (from macmini `~/src/figma/source/v1-20261229/`).
All exports: Figma desktop → select frame(s) → Export PNG **4×** → one save dialog
(multi-select exports every frame in a single pass).

## Batch 1 — v1.0 page, 12 new screens (no 4× exists anywhere)

姐姐日程 family (8 — one template, week-nav + state + data variants):

1. 姐姐日程 · 01 每週日程        (390×900)
2. 姐姐日程 · 03 已加入          (390×900)
3. 姐姐日程 · 上一週             (390×900)
4. 姐姐日程 · 下一週             (390×900)
5. 姐姐日程 · 小朋友紀錄         (390×900)
6. 姐姐日程 · 已加入 · 上一週    (390×900)
7. 姐姐日程 · 已加入 · 下一週    (390×900)
8. 姐姐日程 · 放假               (390×900)

改善意見 family (4 — list states + form):

9.  改善意見 · 大家的意見 · Editable v1     (390×900)
10. 改善意見 · 大家的意見 · 改善現有功能    (390×900)
11. 改善意見 · 大家的意見 · 新增功能        (390×900)
12. 改善意見 · 提意見 · Editable v1         (390×1125)

→ `source/v1new-20261231/screens/`

## Batch 2 — v1.0 page, 1× comparison vs old 4× (CORRECTED — no re-export needed for listed items)

原文誤把 `pct96_half` 乘以 100（2.565% 本來正確，但把 0.069% 寫成 6.9%、0.02% 寫成 2.0%）。
原列 10 項的 `pct96_half` **真值全部 < 0.07%**，且 `state` 全為 `same`（與舊圖相同）：

- 我的收藏-內容失效狀態 v1（**0.02%**）   - 搜索結果展示（**0.02%**）
- 系统创建的日程（**0.035%**）            - 首页-2（**0.057%**）
- 比賽-时间筛选（**0.022%**）             - 疑問（**0.069%**，manifest kind 為 component）
- 榜單（**0.048%**，section）             - 階段（**0.08%**）
- 年齡（**0.046%**，section）             - 自選 / 自选（section 的 `pct96_half` 為 **0.031%**，state 為 `same`）

→ 上述 10 項均**不需重匯出**。`Container-2`（390×838，`pct96_half` = **2.565%**，`state: edited`，`match: built`）目前是唯一在審核站標「待重驗」的圖層。

真正 `state == 'edited'` 的 15 個圖層組成（供需要時選擇性 4× 重匯出）：

1. `Container-2`（390×838，`kind: screen`）— 唯一完整畫面尺寸層，2.565%。
2. 4 條連線（`Connector line-5 / -7 / -11 / -21`，2.069–2.758%；manifest `kind` 誤標為 `component`）— 是畫布連線而非元件，**不需匯出**。
3. 10 個小型元件定義（5.17–6.43%）— 皆未建成獨立頁，屬元件庫範圍而非全頁畫面：
   - `零个BB` / `一个BB` / `两个BB` / `两个以上BB`（355×64，約 5.35%）
   - `个性化问候-已天赋测试` / `-未天赋测试`（353×43，6.277% / 5.168%）
   - `提示-圖片保存成功` / `提示-複製成功` / `點贊反饋` / `點踩反饋`（371×84 toast，6.435%）

## Batch 3 — Tasks page, Day 1 flow family (2 full screens DONE; 4 are inner components)

1. `C01 Day 1 · 每日完成` — 已匯出 4× 並建成（`source/tasks-20261231/screens/`，線上已驗證）。
2. `03 Day 1 · 摸摸我的小臉` — 已匯出 4× 並建成（390×2951.61 長狀態展示畫板，線上已驗證）。
3. 以下 4 個圖層是 **318px 寬的內部子元件**，位於 `03 Day 1` 長畫板內（x=36pt），**不是全頁手機畫面**，不需作為獨立頁匯出；若要做元件庫圖鑑才單獨匯出 SVG/PNG：
   - `Day 1 · 任務 2 · 孩子還不想做`（318×30，收起態手風琴條）
   - `Day 1 · 步驟 1 / 步驟 2 / 步驟 3 · 反應與回應`（各 318×112，反應 chip + 回應框）

## NOT needed

- 育兒模組: `section04-4x.png` + 18 segmented screens already on macmini
  (`source/yuer-module-20261230/`) — pull, don't export.
- 21 偏差 + v73 fixes: old 4× sources intact on macmini
  (`source/v1raw/screens/` 98, `source/v1raw73/screens/` 65).
- The 73 v1 "component" frames: decide separately whether component-level
  HTML is in scope for the audit counts.