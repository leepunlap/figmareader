# -*- coding: utf-8 -*-
"""Shared UI components for Aimeee /figma pages: icons, reasoning-source pills,
non-shifting CSS tooltips, collapsible folds, and the graphical top navigation.

Tooltips and menus are pure CSS position:absolute/fixed overlays so hovering or
opening them NEVER moves surrounding page content (no bounce). The only script
loaded is the local lang-switch.js for persistent language preference.
"""

import html
import re

from ui_kit_css import UI_KIT_CSS  # re-exported for convenience


def esc(s):
    return html.escape(str(s), quote=True)


def strip_md(s):
    s = str(s).replace("`", "")
    return re.sub(r"\*\*([^*]+)\*\*", r"\1", s)


_ICON_PATHS = {
    "home": '<path d="M3 10.5 12 3l9 7.5"/><path d="M5.5 9.2V20h13V9.2"/><path d="M9.8 20v-5.2h4.4V20"/>',
    "phone": '<rect x="3" y="3" width="11" height="18" rx="2.2"/><path d="M17.5 7h1A1.5 1.5 0 0 1 20 8.5v11a1.5 1.5 0 0 1-1.5 1.5h-9"/><path d="M6.8 17.5h3.4"/>',
    "flow": '<circle cx="5" cy="6" r="2.5"/><circle cx="19" cy="6" r="2.5"/><circle cx="12" cy="18" r="2.5"/><path d="M7.5 6h9"/><path d="M6.3 8.1 10.7 16M17.7 8.1 13.3 16"/>',
    "grid": '<rect x="3.5" y="3.5" width="7" height="7" rx="1.5"/><rect x="13.5" y="3.5" width="7" height="7" rx="1.5"/><rect x="3.5" y="13.5" width="7" height="7" rx="1.5"/><rect x="13.5" y="13.5" width="7" height="7" rx="1.5"/>',
    "book": '<path d="M4 4.8A1.8 1.8 0 0 1 5.8 3H11v17H5.8A1.8 1.8 0 0 0 4 21.8z"/><path d="M20 4.8A1.8 1.8 0 0 0 18.2 3H13v17h5.2a1.8 1.8 0 0 1 1.8 1.8z"/>',
    "info": '<circle cx="12" cy="12" r="9"/><path d="M12 11v5.2"/><path d="M12 7.4h.01"/>',
    "chev": '<path d="m7 10 5 5 5-5"/>',
    "calendar": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M8 3v4M16 3v4M3 10h18"/>',
    "lock": '<rect x="5" y="10.5" width="14" height="10.5" rx="2"/><path d="M8 10.5V7.5a4 4 0 0 1 8 0v3"/>',
    "users": '<circle cx="9" cy="8" r="3.2"/><path d="M3.5 20c.5-3.5 2.7-5.5 5.5-5.5s5 2 5.5 5.5"/><path d="M16 5.2a3.1 3.1 0 0 1 0 5.6M18 14.8c1.8.8 2.6 2.4 2.8 5.2"/>',
    "compass": '<circle cx="12" cy="12" r="9"/><path d="m15.6 8.4-2 5.2-5.2 2 2-5.2z"/>',
    "trophy": '<path d="M8 4h8v5.2a4 4 0 0 1-8 0z"/><path d="M8 5.2H4.5V7A3.5 3.5 0 0 0 8 10.5M16 5.2h3.5V7A3.5 3.5 0 0 1 16 10.5"/><path d="M12 13.2V17M8.5 20h7M9.8 17h4.4"/>',
    "receipt": '<path d="M6 3h12v18l-3-2-3 2-3-2-3 2z"/><path d="M9 8h6M9 12h6"/>',
    "school": '<path d="M2.5 9 12 4l9.5 5L12 14z"/><path d="M6.5 11.4V17c0 1.6 11 1.6 11 0v-5.6"/><path d="M21.5 9v5.2"/>',
    "chat": '<path d="M4 4.5h16a1 1 0 0 1 1 1v10.5a1 1 0 0 1-1 1H8.5L4 20.5z"/><path d="M8 9h8M8 12.5h5"/>',
    "heart": '<path d="M12 20s-7.5-4.6-7.5-10A4.2 4.2 0 0 1 12 7.4 4.2 4.2 0 0 1 19.5 10c0 5.4-7.5 10-7.5 10z"/>',
    "task": '<rect x="4" y="4" width="16" height="16" rx="3"/><path d="m8 12 2.7 2.7L16 9.5"/>',
    "wallet": '<path d="M4 7.5A2.5 2.5 0 0 1 6.5 5H18v3"/><rect x="4" y="7.5" width="16.5" height="12" rx="2.2"/><path d="M15.5 13.5h2.2"/>',
    "star": '<path d="m12 3.5 2.6 5.4 5.9.8-4.3 4.1 1 5.9L12 16.8l-5.2 2.9 1-5.9-4.3-4.1 5.9-.8z"/>',
    "user": '<circle cx="12" cy="8" r="3.8"/><path d="M4.5 20.5c1-4.2 3.9-6.5 7.5-6.5s6.5 2.3 7.5 6.5"/>',
    "sparkle": '<path d="M12 3.5c.8 4 2.6 5.8 6.5 6.5-3.9.8-5.7 2.5-6.5 6.5-.8-4-2.6-5.7-6.5-6.5 3.9-.7 5.7-2.5 6.5-6.5z"/><path d="M18.5 15.5c.4 1.8 1.2 2.6 3 3-1.8.4-2.6 1.2-3 3-.4-1.8-1.2-2.6-3-3 1.8-.4 2.6-1.2 3-3z"/>',
    "layers": '<path d="m12 3 9 5-9 5-9-5z"/><path d="m3 13 9 5 9-5"/>',
    "shield": '<path d="M12 3 4.5 6v5.5c0 4.8 3.2 8 7.5 9.5 4.3-1.5 7.5-4.7 7.5-9.5V6z"/><path d="m9 12 2 2 4-4"/>',
    "arrow": '<path d="M5 12h14"/><path d="m13 6 6 6-6 6"/>',
    "back": '<path d="M19 12H5"/><path d="m11 6-6 6 6 6"/>',
    "link": '<path d="M10 14a4 4 0 0 0 5.7 0l3.3-3.3a4 4 0 0 0-5.7-5.7L12.5 5.8"/><path d="M14 10a4 4 0 0 0-5.7 0L5 13.3A4 4 0 0 0 10.7 19l.8-.8"/>',
    "download": '<path d="M12 3v11"/><path d="m7.5 10 4.5 4.5 4.5-4.5"/><path d="M5 20h14"/>',
    "palette": '<circle cx="12" cy="12" r="9"/><circle cx="9" cy="9.5" r="1" fill="currentColor"/><circle cx="14.5" cy="8.5" r="1" fill="currentColor"/><circle cx="15.5" cy="13.5" r="1" fill="currentColor"/><path d="M12 21c-1.5-2 0-4 2-4h3a2 2 0 0 0 2-2"/>',
}


def icon(name, cls="gn-ico"):
    body = _ICON_PATHS.get(name, _ICON_PATHS["sparkle"])
    return f'<svg class="{esc(cls)}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{body}</svg>'


CHEV_SVG = icon("chev", "gn-chev")


# ---------------- Reasoning-source definitions & pill builders ----------------

SOURCE_ORDER = ["livingos", "capacitor", "figma", "owner", "scope", "derived"]

SOURCE_DEFS = {
    "livingos": {
        "label": "LivingOS",
        "title": "來源：LivingOS 預定義知識庫",
        "desc": "出自 livingos 與 aimeee 預定義檔案（personas.json、flows.json、hosts/aimeee.yaml spec、T0–T6 手冊、預定義 User Story 與 Accept 原文）。代表預先寫低嘅產品意圖，不等於全部已在現行 App 落地。",
        "legend": "預定義 Persona／流程／用戶故事原典（personas.json、flows.json、spec）",
    },
    "capacitor": {
        "label": "Capacitor",
        "title": "來源：Capacitor 現行程式碼與實測",
        "desc": "出自 Aimeee 現行 Capacitor／Next 程式碼（TSX 頁面、/proto 路由、API、權限矩陣 hook、Swift／Java 原生外殼、Node 測試）或實測線上 /mobile 頁面。代表現行 App 程式真實行為。",
        "legend": "現行 App 程式碼／API／原生外殼，或實測 HTTP 200 的線上頁",
    },
    "figma": {
        "label": "Figma",
        "title": "來源：Figma 設計稿與 4x 匯出圖",
        "desc": "出自 Figma 檔案（Aimeee-2026-OCT 或 v1.0 原始稿）嘅圖層名稱、畫板尺寸同 4x 匯出圖，並經本站審核頁逐像素比對。代表設計稿樣貌與命名，唔等於功能已上線。",
        "legend": "設計稿圖層名稱、畫板尺寸與 4x 匯出像素對照",
    },
    "owner": {
        "label": "Owner／LISTEN",
        "title": "來源：Owner 裁決與客戶指示台帳",
        "desc": "出自 Owner「All A」批准嘅 D1–D11 產品裁決、PO 政策備註，以及 47 條 LISTEN 客戶指示台帳（customer-instructions.json／listening-loop.md）。多個來源衝突時以最新明確裁決為準。",
        "legend": "Owner 已批准 D1–D11 裁決與 47 條 LISTEN 客戶指示",
    },
    "scope": {
        "label": "New Scope",
        "title": "來源：Rev E 合約與 New Scope／Phase 2",
        "desc": "出自商業範圍文件：QT-AIMEEE-RL-2026-001 Rev E（17 模組、人天、三期收款）、13 Oct New Scope（理財轉介／請工人姐姐）與 Phase 2 泊車清單。決定「屬於哪期報價／驗收範圍」，唔決定畫面是否存在。",
        "legend": "商業合約收款範圍（Rev E、13 Oct 新範圍、Phase 2 排期）",
    },
    "derived": {
        "label": "推導估算",
        "title": "來源：推導 UX 分析與設計推論估算",
        "desc": "由我哋將 Figma、Capacitor、LivingOS 證據交叉比對後推導出嚟嘅解讀。慳時步數或分鐘數屬 heuristic 推論估算，用嚟比較方案優劣，並非實驗室計時或問卷統計。",
        "legend": "推導 UX 解讀／慳時推論估算（heuristic estimate，非問卷統計）",
    },
}


SOURCE_EN_TEXT = {
    "livingos": ("Source: LivingOS pre-defined knowledge base — personas.json, flows.json, spec stories and delivery manuals. Pre-defined product intent, not proof all features are live.", "Personas, flows and pre-defined user stories"),
    "capacitor": ("Source: Current Aimeee Capacitor / Next.js code, routes, APIs, permission hooks, native Swift/Java shells and live /mobile checks. Shows how the app behaves today.", "Live app code, APIs and verified routes"),
    "figma": ("Source: Figma layer names, artboards and 4x exports in Aimeee-2026-OCT or the original v1.0 file. Shows design intent and visual baseline, not necessarily shipped features.", "Design drafts, layer names and 4x pixel baseline"),
    "owner": ("Source: Owner 'All A' rulings D1–D11, PO policy notes and the 47 LISTEN customer-instruction ledger. Latest explicit ruling wins when sources conflict.", "Owner D1–D11 rulings and 47 LISTEN instructions"),
    "scope": ("Source: Rev E contract QT-AIMEEE-RL-2026-001, 13 Oct New Scope and Phase 2 commercial documents. Defines paid scope, not whether screens exist.", "Commercial contract scope: Rev E, New Scope, Phase 2"),
    "derived": ("Source: Cross-source UX reasoning and heuristic estimates. Step and minute savings are heuristic estimates, not measured survey results.", "Derived reasoning & heuristic time estimates"),
}
for _k, (_d, _l) in SOURCE_EN_TEXT.items():
    SOURCE_DEFS[_k]["desc_en"] = _d
    SOURCE_DEFS[_k]["legend_en"] = _l
SOURCE_DEFS["derived"]["label"] = "推導 Est."
SOURCE_DEFS["owner"]["label"] = "Owner/LISTEN"


def src_pill(key, evidence="", align="left", with_tip=True):
    if key not in SOURCE_DEFS:
        return ""
    d = SOURCE_DEFS[key]
    cls = "sp sp-" + key + (" sp-right" if align == "right" else "")
    tab = ' tabindex="0"' if with_tip else ''
    base = f'<span class="{cls}"{tab}><span class="sp-dot"></span>{esc(d["label"])}'
    if not with_tip:
        return base + "</span>"
    ev_html = f'<span class="sp-ev">證據對照 Evidence: {esc(evidence)}</span>' if evidence else ""
    en_html = f'<span class="sp-en-b lang-en-only" lang="en"><strong>{esc(d["label"])}</strong> — {esc(d.get("desc_en", ""))}</span>' if d.get("desc_en") else ""
    return f'{base}<span class="sp-pop" role="tooltip"><span class="lang-zh-only"><strong>{esc(d["title"])}</strong>{esc(d["desc"])}</span>{en_html}{ev_html}</span></span>'


def src_pills(keys, evidence_map=None, max_n=5, label="", with_tip=True):
    ev_map = evidence_map or {}
    ordered = [k for k in SOURCE_ORDER if k in keys]
    if max_n:
        ordered = ordered[:max_n]
    if not ordered:
        return ""
    lead = f'<span class="sp-lead">{esc(label)}</span>' if label else ""
    pills = "".join(src_pill(k, ev_map.get(k, ""), with_tip=with_tip) for k in ordered)
    return f'<span class="sp-row">{lead}{pills}</span>'


def sources_from_text(text):
    """Conservative regex scan of prose to find which sources are explicitly cited."""
    t = str(text or "")
    found = set()
    if re.search(r"LivingOS|livingos|personas\.json|flows\.json|hosts/aimeee|spec/flows", t):
        found.add("livingos")
    if re.search(r"Capacitor|capacitor|/proto|/mobile|apps/prototype|TSX|\.tsx|WKWebView|WebView", t):
        found.add("capacitor")
    if re.search(r"Figma|figma|4x 匯出", t):
        found.add("figma")
    if re.search(r"LISTEN-\d+|LISTEN\b|\bD\d{1,2}\b|D-\d{2,3}|裁決|All A|Owner|PO-\d+|O-\d+", t):
        found.add("owner")
    if re.search(r"Rev E|Phase 2|New Scope|QT-AIMEEE|人天|合約|泊車|O-45", t):
        found.add("scope")
    return [k for k in SOURCE_ORDER if k in found]


def persona_sources(p):
    """Return (keys, evidence_map) for a manual persona dict from its actual fields."""
    keys, ev = [], {}
    canon_ids = p.get("personaCanonIds") or []
    flows = p.get("flowIds") or []
    st = p.get("storyRefsT") or []
    sb = p.get("storyRefsB") or []
    living_bits = []
    if canon_ids:
        living_bits.append("personas.json 原型：" + "、".join(canon_ids))
    if flows:
        living_bits.append("flows.json 流程 ×%d" % len(flows))
    if st:
        living_bits.append("Story T 系列 ×%d" % len(st))
    if sb:
        living_bits.append("後端域故事 ×%d" % len(sb))
    if living_bits:
        keys.append("livingos")
        ev["livingos"] = "；".join(living_bits)

    ux_list = p.get("ux") or []
    routes = [r for u in ux_list for r in (u.get("routes") or [])]
    figs = [s for u in ux_list for s in (u.get("figma") or [])]
    if routes:
        keys.append("capacitor")
        ev["capacitor"] = "本章 UX 對照現行 /proto 路由 ×%d（見藍色路由連結）" % len(routes)
    if figs:
        keys.append("figma")
        ev["figma"] = "本章引用已建 Figma 審核畫面 ×%d 個（以畫面名原文連結）" % len(set(figs))
    text_scan = " ".join([
        str(p.get("status", "")), str(p.get("tagline", "")),
        " ".join(str(x) for x in (p.get("boundaries") or [])),
    ])
    if "owner" in sources_from_text(text_scan):
        keys.append("owner")
        ev["owner"] = "本章引用 LISTEN 客戶指示或 D／PO 裁決規則（見權限邊界與狀態說明）"
    return keys, ev


def fold(summary_html, body_html, cls="", open_=False):
    op = " open" if open_ else ""
    return (
        f'<details class="uf {esc(cls)}"{op}><summary><span class="uf-stitle">{summary_html}</span>'
        f'<span class="uf-chev">▾</span></summary><div class="uf-body">{body_html}</div></details>'
    )


def tip_icon(pop_html, align="left", label="說明"):
    cls = "ut right" if align == "right" else "ut"
    return (
        f'<span class="{cls}" tabindex="0"><span class="ut-b" role="button" aria-label="{esc(label)}">'
        f'<span class="ut-i">i</span></span><span class="ut-pop" role="tooltip">{pop_html}</span></span>'
    )


def fold_tables(html_str, min_rows=8, label_prefix="展開完整對照表"):
    """Wrap data tables with >= min_rows rows (plus optional .table-wrap div) in <details>."""
    pattern = re.compile(r'(?:<div class="table-wrap"[^>]*>\s*)?<table\b[\s\S]*?</table>(?:\s*</div>)?')

    def repl(m):
        block = m.group(0)
        n_tr = block.count("<tr") - 1  # minus header row
        n_data = max(0, block.count("<tr"))
        rows_label = max(0, n_data - block.count("<th"))
        count_txt = n_tr if n_tr > 0 else n_data
        summary = f'<span>{esc(label_prefix)} · {count_txt} 行</span>'
        return fold(summary, block, cls="tbl-fold")

    # Decide per match inside repl
    def repl_guarded(m):
        block = m.group(0)
        if block.count("<tr") < min_rows:
            return block
        return repl(m)

    return pattern.sub(repl_guarded, html_str)


def fold_pre_blocks(html_str):
    pat = re.compile(r'<pre class="code-proof">[\s\S]*?</pre>')
    return pat.sub(lambda m: fold("查看源碼證據片段（點擊展開原文）", m.group(0), cls="code-fold"), html_str)


# ---------------- Domain presentation metadata ----------------

DOMAIN_UI = {
    "home": {"short": "首頁導航", "icon": "home", "color": "#D9542B"},
    "auth": {"short": "登入設定", "icon": "lock", "color": "#5B6B7F"},
    "calendar": {"short": "行事曆通知", "icon": "calendar", "color": "#3E6BB5"},
    "sis": {"short": "姐姐日程", "icon": "users", "color": "#0E9255"},
    "discover": {"short": "課程與專家", "icon": "compass", "color": "#7B4BA6"},
    "competition": {"short": "比賽與報名", "icon": "trophy", "color": "#B45309"},
    "orders": {"short": "訂單與證書", "icon": "receipt", "color": "#0F766E"},
    "schools": {"short": "學校與升學", "icon": "school", "color": "#365FAD"},
    "ai-chat": {"short": "AI 顧問對話", "icon": "chat", "color": "#7C3AED"},
    "parenting": {"short": "孕產與育兒", "icon": "heart", "color": "#DB2777"},
    "tasks": {"short": "任務包", "icon": "task", "color": "#EA580C"},
    "money-tools": {"short": "獎勵小銀行", "icon": "wallet", "color": "#059669"},
    "vip-stars": {"short": "會員米星", "icon": "star", "color": "#C98A12"},
    "me": {"short": "我的與檔案", "icon": "user", "color": "#475569"},
    "wishes": {"short": "改善意見", "icon": "sparkle", "color": "#8B5CF6"},
    "unshipped": {"short": "未推出原型", "icon": "layers", "color": "#895AB7"},
    "nonscreen": {"short": "元件／未建", "icon": "layers", "color": "#6B7280"},
}


def domain_ui(gid):
    return DOMAIN_UI.get(gid, {"short": gid, "icon": "layers", "color": "#D9542B"})


# ---------------- Gallery & top navigation metadata ----------------

GAL_ITEMS = [
    {"file": "page-v73.html", "short": "7.3 早期迭代", "lbl": "7.3 迭代", "full": "v1.0 迭代一（7.3）", "color": "#7C3AED"},
    {"file": "page-tasks.html", "short": "Tasks 任務包", "lbl": "Tasks", "full": "Tasks", "color": "#EA580C"},
    {"file": "page-v1.html", "short": "v1.0 主開發稿", "lbl": "主開發稿", "full": "v1.0 Ready for dev", "color": "#D9542B"},
    {"file": "page-lion.html", "short": "Lion 機構頁", "lbl": "Lion", "full": "Lion + Sun", "color": "#365FAD"},
    {"file": "page-yuer-module.html", "short": "育兒模組", "lbl": "育兒", "full": "育兒模組", "color": "#DB2777"},
    {"file": "page-tools.html", "short": "獎勵與小工具", "lbl": "工具", "full": "工具", "color": "#059669"},
]

GALLERY_FALLBACK_COUNTS = {
    "page-v73.html": {"built": 65, "verified": 63, "drift": 2, "recheck": 0, "missing": 0},
    "page-tasks.html": {"built": 6, "verified": 6, "drift": 0, "recheck": 0, "missing": 4},
    "page-v1.html": {"built": 110, "verified": 98, "drift": 11, "recheck": 1, "missing": 15},
    "page-lion.html": {"built": 23, "verified": 18, "drift": 5, "recheck": 0, "missing": 0},
    "page-yuer-module.html": {"built": 18, "verified": 18, "drift": 0, "recheck": 0, "missing": 5},
    "page-tools.html": {"built": 39, "verified": 39, "drift": 0, "recheck": 0, "missing": 0},
}

PERSONA_NAV_LINKS = [
    ("p1", "媽媽"), ("p2", "孕產媽"), ("p3", "三孩媽"), ("p4", "單親SEN"),
    ("p5", "爸爸"), ("p6", "姐姐"), ("p7", "青少年"), ("p8", "陪月"),
    ("p9", "祖父母"), ("p10", "司機"), ("p11", "驗票"), ("p12", "商戶"), ("p13", "後台"),
]

FLOW_PREVIEW_ITEMS = [
    "夜晚睡前一次過交托：Hoiyi → Joy",
    "學校通告一分鐘入曆核實",
    "比賽報名 → 送賽 QR → 核銷",
    "發現課程與活動篩選報名",
    "Joy 星期日放假與界限",
    "夜奶、體溫與用藥防重複",
]

DOMAIN_PREVIEW_ITEMS = [
    "首頁導航 · 行事曆 · 姐姐日程",
    "課程專家 · 比賽報名 · 訂單",
    "學校升學 · AI 對話 · 孕產育兒",
    "任務包 · 獎勵小銀行 · 會員米星",
    "我的檔案 · 改善意見 · 元件區",
]


def _nav_lbl(full, short=None):
    if short and short != full:
        return f'<span class="gn-zh-lbl gn-lbl-full">{esc(full)}</span><span class="gn-zh-lbl gn-lbl-sm">{esc(short)}</span>'
    return f'<span class="gn-zh-lbl">{esc(full)}</span>'


def check_only_lang_scripts(html_text):
    txt = str(html_text)
    all_open = re.findall(r"<script\b", txt, flags=re.I)
    if not all_open:
        return True
    paired = re.findall(r'<script\s+src="(?:\.\./)?lang-switch\.js"\s*>\s*</script\s*>', txt, flags=re.I)
    return len(all_open) == len(paired)


_LANG_GLOBE_SVG = (
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
    'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.7 3.8 5.7 3.8 9s-1.3 6.3-3.8 9c-2.5-2.7-3.8-5.7-3.8-9S9.5 5.7 12 3z"/></svg>'
)


def lang_bar_html():
    return (
        '<div class="gn-langbar" role="group" aria-label="語言切換 Language switcher">'
        f'<span class="gn-lang-cap">{_LANG_GLOBE_SVG}<span>語言 Language</span></span>'
        '<div class="gn-lang-seg">'
        '<button type="button" class="gn-lang-btn" data-setlang="zh" aria-pressed="false">中文</button>'
        '<button type="button" class="gn-lang-btn" data-setlang="en" aria-pressed="false">English</button>'
        '<button type="button" class="gn-lang-btn" data-setlang="both" aria-pressed="true">中英對照</button>'
        '</div>'
        '<span class="gn-lang-status" aria-live="polite"></span>'
        '</div>'
    )


def global_nav(active="", prefix="", gallery_page=None, page_counts=None):
    """Graphical top nav used on ALL /figma wrapper, gallery, derived and detail pages."""
    p = prefix
    counts = dict(GALLERY_FALLBACK_COUNTS)
    if page_counts:
        for k, v in page_counts.items():
            if isinstance(v, dict) and "built" in v:
                counts[k] = v

    tot_built = sum(counts[c["file"]]["built"] for c in GAL_ITEMS)
    tot_ver = sum(counts[c["file"]].get("verified", 0) for c in GAL_ITEMS)
    tot_miss = sum(counts[c["file"]].get("missing", 0) for c in GAL_ITEMS)

    on_overview = ' on' if active == "overview" else ""
    on_gal = ' on' if (active == "gallery" or gallery_page) else ""
    on_flows = ' on' if active == "flows" else ""
    on_sm = ' on' if active == "sitemap" else ""
    on_ux = ' on' if active in ("ux-hub", "ux-manual", "ux", "ux-video") else ""

    # Figma gallery dropdown cards
    gal_cards = []
    for c in GAL_ITEMS:
        st = counts[c["file"]]
        b, v, d, m = st["built"], st.get("verified", 0), st.get("drift", 0), st.get("missing", 0)
        cur_cls = " cur" if (gallery_page == c["file"] or (active == "gallery" and gallery_page == c["file"])) else ""
        vpct = round(100.0 * v / max(1, b), 1)
        dpct = round(100.0 * d / max(1, b), 1)
        gal_cards.append(
            f'<a class="gal-m-card{cur_cls}" href="{p}{c["file"]}">'
            f'<div class="gm-top"><span class="gm-dot" style="background:{c["color"]}"></span><span class="gm-title">{esc(c["short"])}</span></div>'
            f'<div class="gm-full">Figma 原頁名：{esc(c["full"])}</div>'
            f'<div class="gm-stats"><span>已建 <b>{b}</b></span><span style="color:#137546">驗證 <b>{v}</b></span>'
            + (f'<span style="color:#9A6215">偏差 <b>{d}</b></span>' if d else "")
            + (f'<span style="color:#7A6C60">未建 <b>{m}</b></span>' if m else "")
            + f'</div><div class="gm-bar"><i class="mb-ok" style="width:{vpct}%"></i><i class="mb-drift" style="width:{dpct}%"></i></div></a>'
        )
    gal_menu = (
        '<div class="gnm-head"><strong>6 個 Figma 審核畫廊</strong><span>共 261 張已建卡 · 滑鼠停留預覽</span></div>'
        f'<div class="gal-menu-grid">{"".join(gal_cards)}</div>'
        f'<div class="gnm-hint">撳上面卡直達該畫廊；用 <a href="{p}index.html">總覽頁</a> 睇審核總表或 <a href="{p}sitemap.html">跨頁全部畫面目錄</a> 按功能域瀏覽。</div>'
    )
    gal_cur = ""
    if gallery_page:
        gi = next((x for x in GAL_ITEMS if x["file"] == gallery_page), None)
        if gi:
            gal_cur = f'<span class="gn-cur-tag">{esc(gi["lbl"])}</span>'

    flow_lis = "".join(f"<li>{esc(x)}</li>" for x in FLOW_PREVIEW_ITEMS)
    flows_float = (
        f'<strong>12 條跨角色視覺故事板</strong><ul>{flow_lis}</ul>'
        '<div style="margin-top:6px;color:#8C7D71;font-size:11px">附實際渲染 WebP 預覽圖、規格示意卡與 LivingOS／Capacitor 證據 · 撳「流程圖譜」進入</div>'
    )
    dom_spans = "".join(f'<span class="chain-chip" style="margin:2px">{esc(x)}</span>' for x in DOMAIN_PREVIEW_ITEMS)
    sm_float = (
        f'<strong>249 個已建畫面 · 17 個 UX 功能域</strong><div>{dom_spans}</div>'
        '<div style="margin-top:6px;color:#8C7D71;font-size:11px">跨六個 Figma 畫廊統一索引，含 Persona Lens · 撳「全部畫面」進入</div>'
    )

    plinks = "".join(f'<a href="{p}derived-ux-manual.html#{aid}">{esc(lbl)}</a>' for aid, lbl in PERSONA_NAV_LINKS)
    ux_menu = (
        '<div class="ux-menu-lead">'
        f'<a class="ux-m-lead-card" href="{p}derived-ux.html"><b>Derived UX 地圖</b><span>設計主張、12 個時間黑洞、13 角色卡、協作閉環圖與原型截圖</span></a>'
        f'<a class="ux-m-lead-card" href="{p}derived-ux-manual.html"><b>完整 UX 用戶手冊</b><span>13 個角色章節、14 條跨角色旅程、權限矩陣與省時／協作分析</span></a>'
        '</div>'
        '<div class="gnm-sub">直達手冊角色章節（滑鼠停留可睇下載選項）</div>'
        f'<div class="p-links">{plinks}</div>'
        f'<div class="ux-m-foot"><a href="{p}derived-ux-manual.html#part-journeys">14 條跨角色旅程</a>'
        f'<a href="{p}derived-ux-manual.html#part-permissions">權限矩陣</a>'
        f'<a href="{p}derived-ux-manual.html#part-routes">169 條路由目錄</a>'
        f'<a href="{p}video-scripts.html">影片劇本 Video Scripts</a>'
        f'<a href="{p}derived-ux-manual.md"><span>雙語 Markdown</span></a></div>'
    )

    # Legend popover content (pills inside menu are non-tooltip plain badges + text)
    leg_rows = []
    for k in SOURCE_ORDER:
        d = SOURCE_DEFS[k]
        leg_rows.append(
            f'<div class="leg-row">{src_pill(k, with_tip=False)}<div class="leg-row-txt"><b>{esc(d["label"])}</b><span>{esc(d["legend"])}</span><span class="leg-en">{esc(d.get("legend_en", ""))}</span></div></div>'
        )
    status_leg = (
        '<span class="chip chip--verified">已驗證 Verified</span><span style="font-size:11px;color:#6B5E54">≤6%</span>'
        '<span class="chip chip--drift">偏差 Drift</span><span style="font-size:11px;color:#6B5E54">&gt;6%</span>'
        '<span class="chip chip--pending">待重驗 Recheck</span>'
        '<span class="chip chip--missing">未建立 Missing</span>'
    )
    legend_menu = (
        '<div class="gnm-head"><strong>推導來源圖例 · Source Legend</strong><span>根據邊份證據？</span></div>'
        + "".join(leg_rows)
        + '<div class="gnm-sub" style="margin-top:10px">審核狀態色票 · Audit status (vs 4x Figma)</div>'
        + f'<div class="gn-status-legend">{status_leg}</div>'
        + f'<div class="gnm-hint">純 CSS 滑鼠停留預覽 Hover to preview / 點擊固定 Click to pin（語言切換器用本地儲存記住偏好）。全部已驗證 Verified {tot_ver}/{tot_built} · 未建 Missing {tot_miss}（多數係元件 mostly components）。</div>'
    )

    return (
        f'<script src="{p}lang-switch.js"></script>'
        f'<nav class="gnav" aria-label="全站主導航">{lang_bar_html()}<div class="gn-bar">'
        f'<a class="gn-brand" href="{p}index.html" aria-label="返回 Aimeee Figma 審核總覽"><span class="gn-brand-dot"></span><span class="gn-brand-txt">Aimeee</span></a>'
        '<div class="gn-links">'
        f'<a class="gn-btn{on_overview}" href="{p}index.html"><span class="gn-l1">{icon("home")}{_nav_lbl("總覽")}</span><span class="gn-en">Overview</span></a>'
        f'<div class="gn-dd gn-gallery-dd"><div class="gn-btn{on_gal}" tabindex="0" role="button" aria-haspopup="true"><span class="gn-l1">{icon("phone")}{_nav_lbl("Figma 畫廊", "畫廊")}{gal_cur}{CHEV_SVG}</span><span class="gn-en">Galleries</span></div>'
        f'<div class="gn-menu gn-menu-gal">{gal_menu}</div></div>'
        f'<div class="gn-hover-host"><a class="gn-btn{on_flows}" href="{p}ux-flows.html"><span class="gn-l1">{icon("flow")}{_nav_lbl("流程圖譜", "流程")}<span class="gn-num">12</span></span><span class="gn-en">Flows</span></a>'
        f'<div class="gn-float-card">{flows_float}</div></div>'
        f'<div class="gn-hover-host"><a class="gn-btn{on_sm}" href="{p}sitemap.html"><span class="gn-l1">{icon("grid")}{_nav_lbl("全部畫面", "畫面")}<span class="gn-num">249</span></span><span class="gn-en">Screens</span></a>'
        f'<div class="gn-float-card">{sm_float}</div></div>'
        f'<div class="gn-dd gn-right"><div class="gn-btn{on_ux}" tabindex="0" role="button" aria-haspopup="true"><span class="gn-l1">{icon("book")}{_nav_lbl("UX 手冊", "手冊")}{CHEV_SVG}</span><span class="gn-en">Manual</span></div>'
        f'<div class="gn-menu gn-menu-ux">{ux_menu}</div></div>'
        '</div>'
        '<div class="gn-tail">'
        f'<div class="gn-dd gn-right"><div class="gn-btn gn-btn-subtle" tabindex="0" role="button" aria-haspopup="true"><span class="gn-l1">{icon("palette")}{_nav_lbl("圖例")}{CHEV_SVG}</span><span class="gn-en">Legend</span></div>'
        f'<div class="gn-menu gn-menu-legend">{legend_menu}</div></div>'
        '</div></div></nav>'
    )


def replace_top_nav(doc_html, nav_html_str):
    """Replace the first site <nav class='nav'> (or existing .gnav) with new nav."""
    m = re.search(r'<nav class="gnav"[\s\S]*?</nav>', doc_html)
    if m:
        return doc_html[:m.start()] + nav_html_str + doc_html[m.end():]
    m = re.search(r'<nav[^>]*class="[^"]*\bnav\b[^"]*"[^>]*>[\s\S]*?</nav>', doc_html)
    if m:
        return doc_html[:m.start()] + nav_html_str + doc_html[m.end():]
    # Fallback: insert right after <body ...>
    mb = re.search(r'<body[^>]*>', doc_html)
    if mb:
        return doc_html[:mb.end()] + nav_html_str + doc_html[mb.end():]
    return nav_html_str + doc_html


def stat_strip_html(counts, anchor_nonscreen="#grp-nonscreen", anchor_groups="#page-groups"):
    b = counts.get("built", 0)
    v = counts.get("verified", 0)
    d = counts.get("drift", 0)
    r = counts.get("recheck", 0)
    m = counts.get("missing", 0)
    tiles = [
        ("st-built", b, "已建立 Built", "已全部建立 HTML 審核頁的卡片數（含狀態變體與同源卡）", anchor_groups),
        ("st-ok", v, "已驗證 Verified", "與 Figma 4x 匯出圖像素比對差異 ≤6%，審核通過", anchor_groups),
        ("st-drift", d, "偏差 Drift >6%", "已建頁但像素差異 >6%，需要調整 CSS／內容或核對 Figma 改稿", anchor_groups),
        ("st-recheck", r, "待重驗 Recheck", "差異介乎 2–8%，需要重新匯出 4x 原圖核對", anchor_groups),
        ("st-miss", m, "未建 Missing", "未出獨立審核頁的圖層卡 —— 目前全部為元件、浮層或匯出無檔案層，點擊去底部元件區", anchor_nonscreen),
    ]
    out = []
    for cls, num, lbl, tip, href in tiles:
        out.append(
            f'<a class="stat-tile {cls}" href="{esc(href)}"><div class="stat-num">{num}</div>'
            f'<div class="stat-lbl"><span>{esc(lbl)}</span></div></a>'
        )
    return '<div class="stat-strip">' + "".join(out) + "</div>"


def source_guide_bar():
    return (
        '<div class="source-guide-bar"><span class="sp-lead">推導來源 Source：</span>'
        + src_pills(["livingos", "capacitor", "figma", "owner", "scope", "derived"], max_n=6)
        + '<span class="sg-hint" style="margin-left:auto">Hover 彩色藥丸睇證據 · hover any pill to see its evidence & limits</span></div>'
    )



def add_section_pills_and_folds(html_str, rules):
    """For each <section id="..."> in rules: (keys, evidence_map, fold_min_rows, fold_label),
    insert a source-pill row right after its <h2> and fold large tables inside it."""
    out = html_str
    for sid, (keys, ev_map, min_rows, fold_label) in rules.items():
        pat = re.compile(r'(<section\b[^>]*\bid="' + re.escape(sid) + r'"[^>]*>)([\s\S]*?)(</section>)')

        def repl(m):
            inner = m.group(2)
            pills = src_pills(keys, ev_map or {}, max_n=4)
            pill_html = f'<div class="section-pills"><span class="sp-lead">推導來源：</span>{pills}</div>' if pills else ""
            hm = re.search(r'(<h2\b[^>]*>[\s\S]*?</h2>)', inner)
            if hm and pill_html:
                inner = inner[:hm.end(1)] + pill_html + inner[hm.end(1):]
            if min_rows:
                inner = fold_tables(inner, min_rows=min_rows, label_prefix=fold_label or "展開完整對照表")
            return m.group(1) + inner + m.group(3)

        out = pat.sub(repl, out, count=1)
    return out



_VOID_TAGS = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}


def anchorize_popovers(doc_html):
    """Pair .sp/.ut triggers and .jb-pop anchors with their child popovers via --anc custom
    property for CSS Anchor Positioning (auto-flips inside viewport). Surgical open-tag edits only."""
    pat = re.compile(r'<(/?)([a-zA-Z][a-zA-Z0-9-]*)((?:"[^"]*"|\'[^\']*\'|[^>])*)>')
    stack = []
    name_map = {}  # start_pos -> (end_pos, anchor_name)
    seq = [0]

    def alloc():
        seq[0] += 1
        return f"--ua{seq[0]}"

    for m in pat.finditer(doc_html):
        closing, tag, attrs = m.group(1), m.group(2).lower(), m.group(3)
        if tag in ("script", "style"):
            # still push/pop so stack stays balanced
            pass
        if closing:
            for i in range(len(stack) - 1, -1, -1):
                if stack[i]["tag"] == tag:
                    del stack[i:]
                    break
            continue
        cm = re.search(r'\bclass="([^"]*)"', attrs)
        toks = set((cm.group(1) if cm else "").split())

        entry = {"tag": tag, "start": m.start(), "end": m.end(), "toks": toks}
        stack.append(entry)

        is_pop = None
        if "sp-pop" in toks:
            is_pop = "sp"
        elif "ut-pop" in toks:
            is_pop = "ut"
        elif "jb-pop" in toks:
            is_pop = "jb"

        if is_pop:
            for i in range(len(stack) - 2, -1, -1):
                cand = stack[i]
                if is_pop == "sp" and "sp" in cand["toks"] and "sp-pop" not in cand["toks"]:
                    anc = cand.get("anc")
                    if not anc:
                        anc = alloc()
                        cand["anc"] = anc
                        name_map[cand["start"]] = (cand["end"], anc)
                    name_map[m.start()] = (m.end(), anc)
                    break
                if is_pop == "ut" and "ut" in cand["toks"] and "ut-pop" not in cand["toks"]:
                    anc = cand.get("anc")
                    if not anc:
                        anc = alloc()
                        cand["anc"] = anc
                        name_map[cand["start"]] = (cand["end"], anc)
                    name_map[m.start()] = (m.end(), anc)
                    break
                if is_pop == "jb" and cand["tag"] == "a":
                    anc = cand.get("anc")
                    if not anc:
                        anc = alloc()
                        cand["anc"] = anc
                        name_map[cand["start"]] = (cand["end"], anc)
                    name_map[m.start()] = (m.end(), anc)
                    break

        if tag not in _VOID_TAGS and attrs.rstrip().endswith("/"):
            stack.pop()

    # Apply replacements backwards by position
    items = sorted(name_map.items(), key=lambda kv: kv[0], reverse=True)
    out = doc_html
    pop_positions = {endpos for _, (endpos, _) in items}
    for pos, (endpos, anc) in items:
        raw_tag = out[pos:endpos]
        is_pop = endpos in pop_positions
        prop = f"position-anchor:{anc}" if is_pop else f"anchor-name:{anc}"
        sm = re.search(r'\sstyle="([^"]*)"', raw_tag)
        if sm:
            new_tag = raw_tag[:sm.start(1)] + sm.group(1).rstrip(";") + f";{prop}" + raw_tag[sm.end(1):]
        else:
            new_tag = raw_tag[:-1] + f' style="{prop}">'
        out = out[:pos] + new_tag + out[endpos:]
    return out
