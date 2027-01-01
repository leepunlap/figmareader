#!/usr/bin/env python3
"""Build DERIVED-UX-MANUAL.md and the static /figma Derived UX pages (zero <script>)."""
import html
import json
import pathlib
import re
import shutil
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))

from personas_1_5 import PERSONAS_1_5
from personas_6_10 import PERSONAS_6_10
from journeys import JOURNEYS
from styles import CSS
from tables import (
    TIME_LEAKS, PRINCIPLES, ROLE_SHELLS, ROLE_LINE_KEYS, ROLE_SEE_FALLBACK,
    LEDGERS, CHROME_RULES, DECISIONS, EXTRA_POLICY_NOTES, DOMAIN_BUCKETS,
    DOMAIN_EXTRA, GLOSSARY, HONEST_GAPS,
)

import canon_upgrade
import canon_render
import ui_kit

OLD_PERSONAS = {p["id"]: p for p in (PERSONAS_1_5 + PERSONAS_6_10)}
CORPUS = json.loads((ROOT / "analysis/predefined-corpus.json").read_text(encoding="utf-8"))
GAL_NAMES = json.loads((ROOT / "analysis/figma-screen-names.json").read_text(encoding="utf-8"))
MAC_MANIFESTS = json.loads((ROOT / "analysis/macmini-manifests-raw.json").read_text(encoding="utf-8"))
YUER_NAMES = json.loads((ROOT / "analysis/yuer-figma-names.json").read_text(encoding="utf-8"))
LIVE_STATUS = json.loads((ROOT / "analysis/live-mobile-route-status.json").read_text(encoding="utf-8"))
canon_render.set_live_status(LIVE_STATUS)


def assemble_personas():
    import copy
    mapping = [
        ("p1", "mum-hoiyi"), ("p2", "new"), ("p3", "new"), ("p4", "new"),
        ("p5", "dad-raymond"), ("p6", "helper-joy"), ("p7", "teen-daisy"),
        ("p8", "nanny-role"), ("p9", "grandparent-role"), ("p10", "driver-role"),
        ("p11", "staff-role"), ("p12", "vendor-connie"), ("p13", "admin-clinical"),
    ]
    new_by_num = {int(x["num"]): x for x in canon_upgrade.CANON_NEW_PERSONAS}
    out = []
    for num, key in mapping:
        nn = int(num[1:])
        if key == "new":
            src = copy.deepcopy(new_by_num[nn])
        else:
            src = copy.deepcopy(OLD_PERSONAS[canon_upgrade.PERSONA_ENRICH[key]["matchOldId"]])
            en = canon_upgrade.PERSONA_ENRICH[key]
            if en.get("titleZh"):
                src["name"] = en["titleZh"]
            if en.get("enName"):
                src["enName"] = en["enName"]
            src["background"].extend(en.get("backgroundAdd", []))
            src["ux"].extend(en.get("uxAdd", []))
            src["timeSaved"].extend(en.get("timeSavedAdd", []))
            src["howOthersHelp"].extend(en.get("howOthersHelpAdd", []))
            src["boundaries"].extend(en.get("boundariesAdd", []))
            for k in ("personaCanonIds", "qcPhones", "storyRefsT", "storyRefsB", "flowIds"):
                if k in en:
                    src[k] = en[k]
        src["id"] = f"p{nn}"
        src["num"] = f"{nn:02d}"
        for k in ("personaCanonIds", "qcPhones", "storyRefsT", "storyRefsB", "flowIds"):
            src.setdefault(k, [])
        out.append(src)
    return out


LIVE_META = json.loads((ROOT / "analysis/live-figma-titles.json").read_text(encoding="utf-8"))
LIVE_TITLES = LIVE_META["titles"]
LIVE_SLUGS = set(LIVE_TITLES.keys())
LIVE_FILES = {f"{s}.html" for s in LIVE_SLUGS} | set(LIVE_META.get("details", {}).keys()) | {"home.html"}
LIVE_FILES |= {f"detail/{s}.html" for s in LIVE_SLUGS}

RM = json.loads((ROOT / "native-bridge/from-figmareader/figma-route-map.json").read_text(encoding="utf-8"))
PROTO_ROUTES = set(RM["liveProtoRoutesInventory"])
BY_ROUTE = RM.get("byRoute", {})

SCREEN_INFO = canon_render.build_screen_info(LIVE_META, GAL_NAMES, MAC_MANIFESTS, YUER_NAMES)
PERSONAS = assemble_personas()
JOURNEYS = JOURNEYS + canon_upgrade.JOURNEYS_EXTRA
CORPUS["personasList"] = PERSONAS
CORPUS["personaTitles"] = {p["id"]: p["name"] for p in PERSONAS}

FAMILY_I18N_PATH = pathlib.Path("/Users/blee/src/aimeee/packages/i18n/zh-HK/family.json")
SEE_LABELS = dict(ROLE_SEE_FALLBACK)
if FAMILY_I18N_PATH.exists():
    fam = json.loads(FAMILY_I18N_PATH.read_text(encoding="utf-8"))
    lines = fam.get("roleSees", {}).get("lines", {})
    for k, v in lines.items():
        if isinstance(v, str):
            SEE_LABELS[k] = v

ACTOR_LABELS = {
    "mum": "媽媽／主帳號",
    "dad": "爸爸／伴侶",
    "helper": "工人姐姐",
    "nanny": "陪月",
    "grand": "祖父母",
    "driver": "司機",
    "teen": "青少年",
    "staff": "門市職員",
    "vendor": "商戶／主辦方",
    "admin": "後台／醫護審核",
    "system": "系統／安全規則",
}

J_SHORT = {
    "j1": "J1 清晨交接鏈", "j2": "J2 雙語翻譯", "j3": "J3 報名送賽核銷",
    "j4": "J4 凌晨發燒接力", "j5": "J5 5分鐘親子遊戲", "j6": "J6 三帳本理財",
    "j7": "J7 孕期安心週記", "j8": "J8 BB出世頭30日", "j9": "J9 AI顧問執行",
    "j10": "J10 許願池回饋", "j11": "J11 升學不操題", "j12": "J12 家庭行政私隱",
}
J_SHORT.update({"j13": "J13 公益數據與SEN", "j14": "J14 生產卡與變化開關"})

ROUTE_PURPOSE = {
    "/proto": "App 根入口（按登入角色分流）",
    "/proto/hub": "角色入口中樞頁",
    "/proto/sign-in": "登入／註冊驗證（平台能力判斷與同意勾選）",
    "/proto/account/profile": "註冊第一步：填寫自己顯示名稱",
    "/proto/join/[token]": "接受家庭成員邀請連結",
    "/proto/home": "首頁總控：兩頁五列入口、今日重要卡、本週計畫",
    "/proto/home/family-members": "家庭成員總覽（有帳號嘅家人）",
    "/proto/home/family-members/rest-day": "姐姐每週休息日設定",
    "/proto/notifications": "消息中心（按成員個人通知列表）",
    "/proto/courses": "發現目錄（機構／課程／活動，底欄「發現」落點）",
    "/proto/courses/course/[id]": "課程詳情（價錢 hero、課表、機構分頁）",
    "/proto/courses/org/[id]": "機構詳情頁",
    "/proto/play/activities": "活動列表與篩選（承接退役 /play 列表）",
    "/proto/play/[id]": "活動詳情（server 決定聯絡／報名／截止頁尾）",
    "/proto/play/[id]/enroll": "活動報名三步流程",
    "/proto/matches": "比賽列表與篩選（含節假日時間晶片）",
    "/proto/matches/[id]": "比賽詳情（open／closed／ended 由 server 窗口決定）",
    "/proto/matches/[id]/enroll": "比賽報名多步流程（參賽者、明細彈窗）",
    "/proto/matches/orders/[id]": "訂單詳情與每位參賽者簽名 QR 票券",
    "/proto/matches/orders/[id]/refund": "訂單退款／售後申請",
    "/proto/matches/mine": "我的活動和比賽（5 狀態頁籤）",
    "/proto/matches/mine/certs": "證書列表（已發放／待領取）",
    "/proto/matches/mine/certs/[id]": "領取證書與保存／分享證書圖像",
    "/proto/calendar": "家庭共享日曆（底欄高亮 none）",
    "/proto/calendar/helper": "家長視角姐姐日程（sis 四頁籤 D9）",
    "/proto/calendar/inbox": "待確認通告收件匣（影相核實先入曆）",
    "/proto/calendar/digest": "聽日要準備晚間摘要（按角色範圍）",
    "/proto/calendar/itinerary": "我的行程（本人／家庭篩選並記住選擇）",
    "/proto/calendar/suspension": "颱風／暴雨停課安排（按小朋友記錄）",
    "/proto/helper": "姐姐首頁 My schedule（英文 4 底欄）",
    "/proto/helper/log": "姐姐快速記錄 8 類 BabyLogPanel（離線佇列）",
    "/proto/helper/family": "姐姐照顧須知與家庭事實",
    "/proto/helper/leave": "姐姐請假申請與每週休息日",
    "/proto/helper/talk": "姐姐 Talk 對話（英文／翻譯輔助）",
    "/proto/helper/help": "安全求助（999 與角色須知，陪月亦可入）",
    "/proto/helper/vouchers": "分享俾姐姐嘅門票",
    "/proto/nanny": "陪月首頁 Nanny today（零底欄、朗讀與紅旗）",
    "/proto/grandparent": "祖父母首頁（大字＋三按鈕交托）",
    "/proto/grandparent/chat": "祖父母自己嘅私人 Aimeee 對話",
    "/proto/driver": "司機首頁（指派接送與已接／已到）",
    "/proto/teen": "青少年首頁",
    "/proto/teen/sharing": "青少年逐家長逐項分享設定",
    "/proto/teen/admissions": "青少年自己嘅 JUPAS／升學資料",
    "/proto/staff": "門市核銷工作台（商戶職員身份）",
    "/proto/parenting": "育兒中心樞紐（懷孕／寶寶階段自適應）",
    "/proto/parenting/baby-log": "家長寶寶日誌（四磁貼、快記、夜晚模式）",
    "/proto/parenting/vomit": "孕吐記錄（11 狀態 CRUD、只計數唔診斷）",
    "/proto/parenting/mood": "心情小問卷 EPDS（私密作答、危機優先）",
    "/proto/parenting/mum-log": "媽媽私密日誌（server 只回本人行）",
    "/proto/parenting/prep": "生產準備與家庭自寫 birth-plan",
    "/proto/parenting/vaccines": "衛生署疫苗時間表（不責怪用語）",
    "/proto/parenting/food": "副食資料庫（階段指引用語）",
    "/proto/parenting/timeline": "成長回憶時間線（不設常模目標）",
    "/proto/chat/pick": "選擇AI：四顧問選擇頁（eee 中間入口落點）",
    "/proto/chat": "AI 顧問對話（私隱同意、安全分流、推薦卡）",
    "/proto/talk": "家長 Talk 線程列表與對話",
    "/proto/wishes": "改善意見許願池（提意見／大家的意見）",
    "/proto/ai-tools": "AI 工具首頁（只有獎勵與小銀行兩卡）",
    "/proto/ai-tools/rewards": "兒童獎勵星星（不扣、不比較、家長確認）",
    "/proto/ai-tools/bank": "模擬小銀行（零用錢記帳與明確儲蓄分配）",
    "/proto/tasks": "任務首頁／市場（單一 L1 包指向）",
    "/proto/tasks/mine": "我的任務包（已開始包嘅固定入口）",
    "/proto/vip": "會員方案頁（一頁四級月／年繳，server 價錢）",
    "/proto/stars": "米星錢包首頁",
    "/proto/stars/records": "米星明細帳本",
    "/proto/stars/shop": "米星商城",
    "/proto/me": "「我的」家庭總控選單頁",
    "/proto/me/family/invite": "邀請家人（角色、語言、權限勾選、合約日期）",
    "/proto/me/family/members/[id]": "成員管理（改角色預覽、可見開關、大字體、移除）",
    "/proto/me/children": "孩子檔案列表（報名重用資料檔）",
    "/proto/me/documents": "我的文件夾（8 類證件文件、按小朋友過濾）",
    "/proto/me/reports": "我家庭嘅報告總索引",
    "/proto/me/settings/privacy": "私隱設定（資料匯出與註銷狀態機）",
    "/proto/me/favorites": "收藏夾（含已失效狀態）",
    "/proto/me/partner": "合作入駐 4步輕鬆入駐（WhatsApp CTA）",
    "/proto/partner/submit": "投稿及合作申請",
    "/proto/schools": "學校目錄與篩選（校網先選階段提示）",
    "/proto/schools/compare": "學校並排比較",
    "/proto/admissions": "升學中心",
    "/proto/admissions/pn/tree/result": "PN 選校決策樹三策略結果卡",
    "/proto/admissions/practice": "家長主導遊戲面試練習（限直資／私立／國際）",
}


STAGE_DIR = ROOT / "analysis/derived-ux-build"
ASSET_DIR = STAGE_DIR / "derived-ux-assets"
BASE_GALLERY_DIR = ROOT / "analysis/gallery-nav-base"
GALLERY_NAV_PAGES = [
    "index.html", "page-v73.html", "page-tasks.html", "page-v1.html",
    "page-lion.html", "page-yuer-module.html", "page-tools.html",
]
NEW_HTML_FILES = {"derived-ux.html", "derived-ux-manual.html", "sitemap.html", "ux-flows.html", "video-scripts.html"}

HUB_SHOTS = [
    ("home.png", "首頁總控、16 入口兩頁與固定五格底欄", "derived-ux-manual.html#p1"),
    ("chat.png", "AI 顧問對話與推薦行動卡參考", "derived-ux-manual.html#j9"),
    ("sis-schedule.png", "姐姐日程週視圖與跨頁籤底欄固定", "derived-ux-manual.html#p6"),
    ("helper-log.png", "姐姐 8 類照顧快速記錄", "derived-ux-manual.html#p6"),
    ("sis-child-records-after-helper.png", "照顧者寫入後共享嘅小朋友紀錄", "derived-ux-manual.html#j4"),
    ("tasks-day.png", "L1 任務包台詞卡與 3–5 分鐘步驟", "derived-ux-manual.html#j5"),
    ("parenting-vomit.png", "孕吐記錄與非診斷次數呈現", "derived-ux-manual.html#p2"),
    ("courses-central-western.png", "地區篩選兼容修正（PO-043）", "derived-ux-manual.html#p12"),
    ("wishes-form.png", "預設匿名意見表單", "derived-ux-manual.html#j10"),
    ("wishes-board.png", "大家的意見與狀態透明", "derived-ux-manual.html#j10"),
    ("vip.png", "會員方案與權益展示", "derived-ux-manual.html#j12"),
    ("me.png", "我的家庭與管理入口", "derived-ux-manual.html#p1"),
]


def walk_strings(obj):
    if isinstance(obj, str):
        yield obj
    elif isinstance(obj, dict):
        for v in obj.values():
            yield from walk_strings(v)
    elif isinstance(obj, (list, tuple)):
        for item in obj:
            yield from walk_strings(item)


def normalize_backticks(s):
    s = str(s).replace("\\`", "'")
    s = re.sub(r"`([A-Za-z0-9_/.=# -]{1,60})'", r"`\1`", s)
    s = re.sub(r"'([A-Za-z0-9_/.=# -]{1,60})`", r"`\1`", s)
    spans = []
    def keep(m):
        spans.append(m.group(0))
        return f"\x00BT{len(spans)-1}\x00"
    s = re.sub(r"`[^`\n]+`", keep, s)
    s = s.replace("`", "")
    for i, sp in enumerate(spans):
        s = s.replace(f"\x00BT{i}\x00", sp)
    return s


def sanitize_html_backticks(doc):
    parts = re.split(r'(<code>.*?</code>|<pre[^>]*>[\s\S]*?</pre>|<[^>]+>)', doc, flags=re.S)
    out = []
    for seg in parts:
        if not seg:
            continue
        if seg.startswith('<') or seg.startswith('<code>') or seg.startswith('<pre'):
            out.append(seg)
        else:
            t = normalize_backticks(seg)
            t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
            t = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", t)
            t = t.replace("**", "")
            out.append(t)
    return "".join(out)


def normalize_md_backticks(md):
    return "\n".join(normalize_backticks(line) for line in md.splitlines()) + "\n"


def esc(s):
    return html.escape(str(s), quote=True)


def fmt(s):
    """Escape prose and render `code` and **bold** inline markup safely."""
    s = normalize_backticks(s)
    parts = re.split(r"(`[^`]+`)", s)
    out = []
    for p in parts:
        if p.startswith("`") and p.endswith("`") and len(p) >= 2:
            out.append("<code>" + esc(p[1:-1]) + "</code>")
        else:
            seg = esc(p)
            seg = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", seg)
            out.append(seg)
    return "".join(out)


def render_routes_md(routes):
    uniq = list(dict.fromkeys(routes or []))
    return " ".join(f"`{r}`" for r in uniq)


def render_figma_md(slugs):
    return canon_render.figma_links_md(SCREEN_INFO, slugs)


def render_route_chips(routes):
    return canon_render.route_chips_html(LIVE_STATUS, routes)


def render_figma_links(slugs, limit=None):
    return canon_render.figma_links_html(SCREEN_INFO, slugs, limit)


def render_shots(shots):
    if not shots:
        return ""
    figs = []
    for sh in shots:
        src = f"derived-ux-assets/{sh['file']}"
        cap = sh["caption"]
        figs.append(f'<figure class="shot"><img src="{src}" loading="lazy" alt="{esc(cap.replace(chr(96), ""))}"><figcaption>{fmt(cap)}</figcaption></figure>')
    return '<div class="shots-grid">' + "".join(figs) + "</div>"


def render_mock_card(mc):
    if not mc:
        return ""
    lines = "".join(f'<div class="mc-line">{fmt(l)}</div>' for l in mc["lines"])
    btns = "".join(f'<span class="mc-btn">{fmt(b)}</span>' for b in mc["buttons"])
    return f'<div class="mock-card"><div class="mc-title">{esc(mc["title"])}</div>{lines}<div class="mc-btns">{btns}</div></div>'


def nav_html(active):
    amap = {"hub": "ux-hub", "manual": "ux-manual"}
    return ui_kit.global_nav(active=amap.get(active, active), prefix="")


def page_shell(title, body, wide=False, active="hub"):
    wrap_cls = "wrap-wide" if wide else "wrap"
    return f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<link rel="stylesheet" href="derived-ux.css">
</head>
<body>
<div class="{wrap_cls}" id="top">
{nav_html(active)}
{body}
<footer class="site-foot">
本頁為純靜態 HTML + CSS（0 個 &lt;script&gt;），可直接列印或另存 PDF。內容依據 Aimeee 現行 Capacitor 程式碼、Figma 畫面與審核頁、delivery-gate 規格及 Owner 已批准 All A 裁決（D1–D11）整理；涉及推論估算嘅省時數字均標明為估算而唔係問卷統計。<br>
<a href="index.html">返回 Figma 審核總覽</a> · <a href="derived-ux.html">Derived UX 地圖</a> · <a href="derived-ux-manual.html">完整 UX 用戶手冊</a> · <a href="derived-ux-manual.md">雙語 Markdown</a> · <a href="video-scripts.html">影片劇本 Video Scripts</a> · <a href="VIDEO-SERIES-SCRIPTS.md">劇本 Markdown</a>
</footer>
</div>
</body>
</html>
"""


def hero_html(kind):
    if kind == "hub":
        return """
<header class="hero">
  <span class="kicker">DERIVED UX · 設計意圖與協作模型</span>
  <h1>Derived UX：媽媽嘅家庭操作系統，同幫手嘅協作藍圖</h1>
  <p class="lead">Aimeee 唔係另一個「乜都有齊」嘅資訊 App。佢嘅設計主張係：<strong>將散落喺群組、通告、口頭交代同腦入面嘅家庭運作，變成一個冷靜、可信、人人各自睇得明嘅共享系統</strong>——令媽媽少啲重複交代同翻查，令老公、工人姐姐、陪月、祖父母、司機同商戶都可以喺合適權限下真係幫到手。</p>
  <div class="stat-row">
    <span class="stat-pill"><strong>7</strong> 角色模式</span>
    <span class="stat-pill"><strong>13</strong> 人物角色章節</span>
    <span class="stat-pill"><strong>14</strong> 跨角色故事旅程</span>
    <span class="stat-pill"><strong>12</strong> 媽媽時間流失源頭</span>
    <span class="stat-pill"><strong>169</strong> 條 /proto 路由全目錄</span>
    <span class="stat-pill"><strong>11</strong> 條 Owner D1–D11 裁決</span>
    <span class="stat-pill"><strong>0</strong> JavaScript</span>
  </div>
  <p class="meta">版本 2027-01-01 · 語言：繁體中文（香港）＋ 每個角色附英文摘要 · 狀態標籤區分「現行 Capacitor」、「設計意圖（已裁決方向）」與「延後（D11）」</p>
  <div class="btn-row">
    <a class="btn btn-primary" href="derived-ux-manual.html">打開完整 UX 用戶手冊</a>
    <a class="btn btn-outline" href="derived-ux-manual.html#p1">由媽媽角色章節開始讀</a>
    <a class="btn btn-ghost" href="derived-ux-manual.md">下載中英對照 Markdown 手冊</a>
    <a class="btn btn-ghost" href="#personas">直接睇 13 個角色卡</a>
    <a class="btn btn-ghost" href="video-scripts.html">影片劇本 Video Scripts</a>
  </div>
</header>
"""
    return """
<header class="hero">
  <span class="kicker">USER MANUAL · 完整用戶手冊</span>
  <h1>Aimeee 用戶手冊：由 Persona、User Story 到家庭協作</h1>
  <p class="lead">呢份手冊記錄成個推導（derived / reasoned）UX，已對照 <strong>Capacitor 原生外殼、LivingOS 預定義 Persona／User Story／Tranche 知識、New Scope（Rev E 與 Phase 2）同 47 條 LISTEN 客戶指示</strong>，全部 Figma 參照改用畫面名稱原文。每個角色章節都包齊：<strong>User Story 用戶故事</strong>、<strong>Background 背景與動機</strong>、<strong>Pain Points 痛點</strong>、<strong>User Experience 使用流程與體驗</strong>，以及最重要嘅兩節——<strong>省時關鍵 Saving Mother's Time</strong> 同 <strong>協作分工 How Others Help</strong>。</p>
  <div class="btn-row">
    <a class="btn btn-primary" href="#part-personas">開始讀 13 個角色章節</a>
    <a class="btn btn-outline" href="#part-journeys">睇 14 條跨角色旅程</a>
    <a class="btn btn-ghost" href="#part-permissions">權限矩陣</a>
    <a class="btn btn-ghost" href="#part-routes">169 條路由目錄</a>
    <a class="btn btn-ghost" href="derived-ux-manual.md">中英對照 Markdown 版</a>
    <a class="btn btn-ghost" href="video-scripts.html">影片劇本 Video Scripts</a>
  </div>
</header>
"""


def subnav_html(kind):
    if kind == "hub":
        links = [
            ("#thesis", "設計主張"), ("#canon-overview", "三源合證與7 Personas"), ("#time-leaks", "12 個時間黑洞"), ("#personas", "13 個角色卡"),
            ("#loops", "協作閉環圖"), ("#permission", "權限白話矩陣"), ("#shells", "7 種角色殼"),
            ("#ledgers", "三個帳本"), ("#principles", "D1–D11 原則"), ("#screens", "原型截圖"),
            ("#route-summary", "169 路由覆蓋"),
        ]
    else:
        links = [
            ("#part-guide", "導讀"), ("#sec-figma-guide", "Figma畫面名"), ("#sec-capacitor", "Capacitor"), ("#sec-scope", "New Scope範圍"),
            ("#part-leaks", "時間黑洞"), ("#part-personas", "角色章節"), ("#part-journeys", "跨角色旅程"), ("#part-permissions", "權限矩陣"),
            ("#part-routes", "169路由"), ("#sec-listen-ref", "47條客戶指示"), ("#sec-canon-tensions", "張力與差距"),
        ]
    return '<nav class="subnav">' + "".join(f'<a href="{h}">{esc(t)}</a>' for h, t in links) + "</nav>"


def tl_src_pills(tl):
    txt = tl["mechanism"] + " " + tl["helpers"]
    keys = [k for k in ui_kit.sources_from_text(txt) if k != "derived"][:3]
    keys.append("derived")
    ev = {"derived": "est-tag 分鐘數為推論估算（" + tl["estimate"] + "）"}
    return ui_kit.src_pills(keys, ev, max_n=4)


def render_hub():
    out = [hero_html("hub"), subnav_html("hub"), ui_kit.source_guide_bar()]

    out.append("""
<section id="thesis">
  <h2 class="sec-title">設計主張 Product Thesis <span class="en">點解 Aimeee 咁樣設計</span></h2>
  __THESIS_PILLS__
  <p class="sec-sub">推導方法：將 249 個已建立 Figma 審核畫面（257 個畫廊 HTML 頁）同 169 條現行 /proto 路由交叉比對，加入程式碼註釋、權限矩陣、delivery-gate 規格同 Owner 已批准「All A」裁決。結論係：<strong>唔好用 261 個硬編座標畫面堆砌，而係 ~90–115 個畫面模板＋18–28 個覆層模板＋參數化數據，配 7 種角色殼</strong>。母親嘅時間，係由「資訊搵唔到、交代重複、幫手接唔上」三個黑洞流走嘅。</p>
  <div class="grid-4">
    <div class="card"><h4>1. 省媽媽嘅時間先係 KPI</h4><p class="small">每個功能都要回答：佢慳咗媽媽邊一步？少打咗幾多字、少等咗幾多次回覆、少做咗幾多次中間人？設計唔係為咗加功能，而係將 5 步變 1 步、將問人變成自動睇到。</p></div>
    <div class="card"><h4>2. 幫手要有「能幫到」嘅權限</h4><p class="small">請人幫手最驚兩樣：幫唔到（一撳就「沒有權限」）或者睇晒（連私人對話都曝光）。Aimeee 用逐角色殼、逐項 withheldPermissions、合約期限同邀請時預覽，令授權清楚、安全、唔使猜忌。</p></div>
    <div class="card"><h4>3. 安全與真相先於商業</h4><p class="small">AI 答嘢之前先做安全分流，紅旗熱線離線彈出；價錢、課表、名額、孕週內容以 server 同醫護簽核為準，冇資料就老實話冇資料。生病、情緒低落同放榜日零廣告。</p></div>
    <div class="card"><h4>4. 寧靜同私隱係基本人權</h4><p class="small">晚間摘要同安靜時段保護媽媽夜晚，亦保護姐姐放工時間；家長睇唔到姐姐幾點上線；連夫妻之間都互相睇唔到對方嘅 AI 私人對話、私人日程同媽媽日誌；青少年預設私人、逐項自選分享。</p></div>
  </div>
</section>
""")

    hub_raw = "".join(out).replace("__THESIS_PILLS__", '<div class="section-pills">' + ui_kit.src_pills(
        ["livingos", "capacitor", "figma", "owner", "derived"],
        {"livingos": "personas.json 7 角色、flows.json 34 流程、預定義故事",
         "capacitor": "169 條 /proto 路由、權限矩陣與伺服器實作",
         "figma": "249 個已建 Figma 審核畫面與 4x 匯出比對",
         "owner": "Owner All A 批准嘅 D1–D11 裁決",
         "derived": "畫面模板化數量與省時步數屬推導分析與估算"},
    ) + '</div>')
    out = [hub_raw]
    out.append(canon_render.hub_canon_html(CORPUS))
    out.append("""
<section id="time-leaks">
  <h2 class="sec-title">12 個媽媽時間黑洞 → 產品機制 → 幫手分工 <span class="en">The Mother's Time Leaks</span></h2>
  <p class="sec-sub">呢張總表係成份手冊嘅骨架：左邊係真實生活點樣偷走媽媽時間，中間係產品點樣接住，右邊係邊個人可以幫手分擔。</p>
  <div class="grid-3">
""")
    for tl in TIME_LEAKS:
        out.append(f"""
    <article class="leak-card">
      <h4>{esc(tl["leak"])}</h4>
      <div class="leak-src">{tl_src_pills(tl)}</div>
      <p><span class="lk-lbl">痛點</span>{esc(tl["pain"])}</p>
      <p><span class="lk-lbl">產品機制</span>{fmt(tl["mechanism"])}</p>
      <p><span class="lk-lbl">邊個點樣幫手</span>{fmt(tl["helpers"])}</p>
      <span class="est-tag">{esc(tl["estimate"])}</span>
    </article>""")
    out.append("</div>\n</section>")

    out.append("""
<section id="personas">
  <h2 class="sec-title">13 個角色總覽 <span class="en">Persona Cards · 撳入去睇完整章節</span></h2>
  <p class="sec-sub">13 個角色章節涵蓋全部 7 個預定義 personas.json 原型。每張卡抽出呢個角色最核心嘅痛點、省時機制、點樣幫媽媽分擔同私隱界線；撳底部按鈕直達手冊入面完整嘅 User Story、UX 步驟同路由對照。</p>
  <div class="grid-2">
""")
    for p in PERSONAS:
        thumb = ""
        if p.get("screenshots"):
            sh = p["screenshots"][0]
            thumb = f'<img class="mini-thumb" src="derived-ux-assets/{esc(sh["file"])}" loading="lazy" alt="{esc(sh["caption"].replace(chr(96), ""))}">'
        top_pains = "".join(f"<li>{fmt(x)}</li>" for x in p["painPoints"][:2])
        top_save = "".join(f"<li>{fmt(x)}</li>" for x in p["timeSaved"][:2])
        top_help = "".join(f"<li>{fmt(x)}</li>" for x in p["howOthersHelp"][:2])
        p_keys, p_ev = ui_kit.persona_sources(p)
        out.append(f"""
    <article class="p-card acc-{esc(p["accent"])}" id="card-{esc(p["id"])}">
      <div class="p-card-top">
        <span class="badge num">{esc(p["num"])}</span> <span class="badge status">{fmt(p["status"])}</span>
        <h3>{esc(p["name"])}</h3>
        <div class="en-name">{esc(p["enName"])}</div>
        <div class="tagline-box">{fmt(p["tagline"])}</div>
        <div class="pc-src-row">{ui_kit.src_pills(p_keys, p_ev, max_n=4)}</div>
      </div>
      <div class="p-card-body">
        {thumb}
        <div class="mini-block"><div class="mb-title">核心痛點</div><ul>{top_pains}</ul></div>
        <div class="mini-block"><div class="mb-title">點樣幫媽媽慳時間（節錄）</div><ul>{top_save}</ul></div>
        <div class="mini-block"><div class="mb-title">協作同幫手角色（節錄）</div><ul>{top_help}</ul></div>
        <div class="small muted">角色權限代碼：<code>{esc(p["roleCode"].replace(chr(96), ""))}</code></div>
        <div style="height:12px"></div>
        <a class="p-card-cta" href="derived-ux-manual.html#{esc(p["id"])}">完整 User Story、Background、UX 流程、省時與協作 →</a>
      </div>
    </article>""")
    out.append("</div>\n</section>")

    loops = [
        (
            "閉環一：雙語照顧交接圈（媽媽唔再做人肉翻譯同追數員）",
            [
                ("mum", "媽媽", "中文排程＋過敏寫一次入照顧須知"),
                ("system", "系統", "英文介面＋誠實機器翻譯（附原文對照）"),
                ("helper", "姐姐", "英文 Today 見到 → seen／question 回覆 → 離線 tick 同 Log"),
                ("mum", "媽媽／爸爸", "小朋友紀錄與日程即時同步（藥物時間防重複）"),
            ],
            "私隱鐵律：家長睇唔到姐姐幾時上線、幾時打開 App 或回覆快唔快（系統根本不記錄）；姐姐見唔到家長付款、健康、SEN 紀錄同私人對話。",
        ),
        (
            "閉環二：報名、送賽與核銷接力圈（一張飛唔使經五隻手截圖）",
            [
                ("dad", "爸爸", "報名重用孩子檔案＋明細彈窗＋完成付款"),
                ("mum", "媽媽", "訂單共享可見（待使用／已完成／售後中）"),
                ("helper", "姐姐", "獲分享嘅獨立參賽者 QR 喺佢自己手機（離線可用）"),
                ("staff", "門市職員", "掃簽名 staff-redemption QR → 灰階「憑證已核銷」防重用"),
                ("vendor", "商戶／主辦方", "後台上傳證書圖像與相冊 → 家長自助領取保存"),
            ],
            "冇人需要攞住媽媽部電話或者收媽媽嘅微信截圖；商戶亦收到標準化參賽者資料（連非家庭成員參賽者標示）。",
        ),
        (
            "閉環三：學校通告與晚間安心圈（由資訊噪音變成冷靜準備）",
            [
                ("helper", "姐姐／家長", "學校紙本通告影相傳入待確認收件匣"),
                ("mum", "媽媽／爸爸", "相片在上建議在下 → 核實撳「加入日程」（或唔關事略過）"),
                ("system", "系統", "共享日曆更新；打風停課決定寫入真資料表"),
                ("system", "晚間摘要", "按每位成員自己權限生成「聽日要準備」（最多 12 行、尊重安靜時段）"),
            ],
            "私隱鐵律：晚間摘要係按「呼叫者自己嘅角色範圍」生成，唔係將主帳號所有私人事項推送晒俾所有人。",
        ),
    ]
    out.append('<section id="loops"><h2 class="sec-title">跨角色協作閉環圖 <span class="en">How People Help Each Other</span></h2><p class="sec-sub">Aimeee 嘅設計唔係孤立單人頁面，而係一個個「交代 → 執行 → 回執 → 接手」嘅循環。以下三個核心閉環解釋咗全家點樣互相幫手。</p>')
    for title, nodes, note in loops:
        chain = []
        for idx, (cls, who, txt) in enumerate(nodes):
            if idx > 0:
                chain.append('<span class="loop-arrow">→</span>')
            chain.append(f'<div class="loop-node"><span class="ln-who actor-badge who-{esc(cls)}">{esc(who)}</span><div class="ln-txt">{esc(txt)}</div></div>')
        out.append(f'<div class="loop-card"><h4>{esc(title)}</h4><div class="loop-chain">{"".join(chain)}</div><p class="small muted" style="margin:0">{esc(note)}</p></div>')
    out.append("</section>")

    out.append(render_permission_section(compact=True))
    out.append(render_shells_section())
    out.append(render_ledgers_section())

    out.append('<section id="principles"><h2 class="sec-title">核心設計原則與 Owner 已裁決（All A） <span class="en">D1–D11</span></h2><p class="sec-sub">呢啲唔係模糊口號，而係已經喺程式碼、server 權限或裁決紀錄落實（或明確裁決排期）嘅產品規矩。</p><div class="d-grid">')
    for code, title, desc, status in PRINCIPLES:
        out.append(f'<div class="d-card"><div class="d-top"><span class="d-tag">{esc(code)}</span><h4>{esc(title)}</h4></div><p>{fmt(desc)}</p><span class="badge status">{esc(status)}</span> {ui_kit.src_pill("owner", "Owner All A 批准嘅產品裁決原則 " + code)}</div>')
    out.append('</div></section>')

    out.append("""
<section id="screens">
  <h2 class="sec-title">結構示範截圖（本地參考原型） <span class="en">Reference Prototype Renders</span></h2>
  <p class="sec-sub">以下圖片全部來自我哋製作嘅本地假資料參考原型（<code>reference-ui</code>），用嚟展示固定五格底欄、Dynamic Island 安全區、頁面 master 結構與流程狀態——<strong>唔係 Figma 原稿像素，亦唔係生產伺服器真實資料</strong>。想逐像素對照 Figma 設計，請撳每頁附上嘅 `/figma` 審核頁連結（完整手冊每節都有）。</p>
  <div class="grid-4">
""")
    for fn, label, href in HUB_SHOTS:
        out.append(f'<figure class="shot"><a href="{esc(href)}"><img src="derived-ux-assets/{esc(fn)}" loading="lazy" alt="{esc(label.replace(chr(96), ""))}"></a><figcaption>{esc(label)}<br><a href="{esc(href)}">去對應手冊章節 →</a></figcaption></figure>')
    out.append("</div>\n</section>")

    by_count = sum(len(v) for v in BY_ROUTE.values())
    no_fig_count = len(RM.get("routesWithoutMappedFigmaFrames", []))
    out.append(f"""
<section id="route-summary">
  <h2 class="sec-title">169 條路由點樣分佈與查閱</h2>
  <p class="sec-sub">現行盤點共有 <strong>{len(PROTO_ROUTES)}</strong> 條真實 <code>/proto</code> 路由：其中 <strong>{len(BY_ROUTE)}</strong> 條喺路線圖中有對應 Figma 畫面，<strong>{no_fig_count}</strong> 條冇獨立 Figma 畫板（以現行 Capacitor 程式碼為規格）。完整分域目錄（連每條路由對應邊幾個 `/figma/` 審核頁）收錄喺手冊第 <a href="derived-ux-manual.html#part-routes">Part 4 路由目錄</a>。</p>
  <div class="card">
    <h4>Figma 審核畫廊六大分頁快速直達</h4>
    <p class="small">審核畫面本身係純 HTML/CSS（同樣零 JavaScript），每張卡下方有「已驗證」誤差百分比同「開啟」連結：</p>
    <div class="gallery-strip">
      <a href="page-v73.html">v1.0 迭代一（7.3）畫廊</a>
      <a href="page-tasks.html">Tasks 畫廊</a>
      <a href="page-v1.html">v1.0 Ready for dev 畫廊</a>
      <a href="page-lion.html">Lion + Sun 畫廊</a>
      <a href="page-yuer-module.html">育兒模組畫廊</a>
      <a href="page-tools.html">工具畫廊</a>
    </div>
  </div>
</section>
""")

    hub_final = ui_kit.add_section_pills_and_folds("".join(out), {
        "shells": (["capacitor", "owner"], {"capacitor": "membership.role → mode → tabs 對應來自現行代碼", "owner": "O-89 一人跨家庭身份切換規則"}, 0, ""),
        "ledgers": (["capacitor"], {"capacitor": "米星、獎勵星星、小銀行三帳本對應現行路由與扣費規則"}, 0, ""),
        "part-permissions": (["capacitor"], {"capacitor": "ROLE_LINES 語言包與 RolePermissions 後端矩陣"}, 0, ""),
    })
    return page_shell("Derived UX · Aimeee 設計意圖與角色協作地圖", hub_final, wide=True, active="hub")


def render_permission_section(compact=False):
    out = []
    sid = ' id="permission"' if compact else ' id="part-permissions"'
    out.append(f"""
<section{sid}>
  <h2 class="sec-title">權限與私隱白話矩陣 <span class="en">Verbatim from roleSees</span></h2>
  __PERM_PILLS__
  <p class="sec-sub">以下「佢會睇到同做到」同「佢睇唔到」文字直接來自系統權限矩陣（<code>ROLE_LINES</code> 對應 <code>family.roleSees.lines</code> 語言包原文），係邀請同改角色頁面實際畀用戶睇嘅句子，並且由後端 <code>RolePermissions</code> 強制執行。</p>
  <div class="quote-band"><strong>對照顧者嘅反監控承諾（helper／陪月／司機頁面白紙黑字）</strong>「你唔會見到佢幾時上線、幾時打開 Aimeee 或者回覆得幾快，我哋根本唔會記錄呢啲。」</div>
  <div class="quote-band"><strong>對青少年嘅私隱預設（teenNote 原文）</strong>「佢加入之後，佢嘅嘢預設係私人嘅。要佢自己剔咗先會分享俾你，而且可以逐個家長、逐樣揀。」</div>
""".replace("__PERM_PILLS__", '<div class="section-pills">' + ui_kit.src_pills(["capacitor"], {"capacitor": "language pack ROLE_LINES（family.roleSees.lines）原文 + 後端 RolePermissions 強制檢查"}) + '</div>'))
    for key, info in ROLE_LINE_KEYS.items():
        yes_items = "".join(f"<li>{esc(SEE_LABELS.get(k, k))}</li>" for k in info["sees"])
        no_items = "".join(f"<li>{esc(SEE_LABELS.get(k, k))}</li>" for k in info["never"])
        out.append(f"""
  <div class="perm-card">
    <div class="perm-head">{fmt(info["label"])}</div>
    <div class="perm-cols">
      <div class="perm-yes"><div class="perm-col-title">佢會睇到同做到（sees）</div><ul class="perm-list">{yes_items}</ul></div>
      <div class="perm-no"><div class="perm-col-title">佢睇唔到（never）</div><ul class="perm-list">{no_items}</ul></div>
    </div>
    <div class="perm-foot"><strong>家長可開關區塊：</strong>{fmt(info["switchable"])}<br><strong>範圍補充：</strong>{fmt(info["scopeNotes"])}</div>
  </div>""")
    out.append("</section>")
    return "\n".join(out)


def render_shells_section():
    rows = []
    for mode, who, home, tabs, allowed, why in ROLE_SHELLS:
        rows.append(f"<tr><td><code>{esc(mode)}</code></td><td>{fmt(who)}</td><td>{fmt(home)}</td><td>{fmt(tabs)}</td><td>{fmt(allowed)}</td><td>{esc(why)}</td></tr>")
    return f"""
<section id="shells">
  <h2 class="sec-title">7 種角色殼與登入落點 <span class="en">Role Mode & Shell Rules</span></h2>
  <p class="sec-sub">後端回傳嘅 `membership.role`（或商戶職員身份）決定 `mode`，`mode` 決定首頁同底欄。一個人可以同時屬於兩個家庭（例如陪月自己屋企係媽媽），切換家庭時 `membership` 同 `mode` 一齊換，所以佢喺自己屋企見到家長首頁、喺僱主屋企見到陪月首頁（O-89）。</p>
  <div class="table-wrap"><table class="tbl"><thead><tr><th>RoleMode</th><th>邊啲人</th><th>登入落點</th><th>底欄／導航</th><th>可進入路由範圍</th><th>設計原因</th></tr></thead><tbody>{"".join(rows)}</tbody></table></div>
</section>"""


def render_ledgers_section():
    rows = []
    for name, purpose, earn, spend, confirm, routes, rule in LEDGERS:
        rows.append(f"<tr><td><strong>{esc(name)}</strong><br><span class='muted small'>{esc(purpose)}</span></td><td>{fmt(earn)}</td><td>{fmt(spend)}</td><td>{fmt(confirm)}</td><td>{fmt(routes)}</td><td>{fmt(rule)}</td></tr>")
    return f"""
<section id="ledgers">
  <h2 class="sec-title">三個帳本永不混亂 <span class="en">米星 vs 獎勵星星 vs 小銀行</span></h2>
  <div class="table-wrap"><table class="tbl"><thead><tr><th>帳本名稱與定位</th><th>點樣賺／入帳</th><th>點樣用／出帳</th><th>確認機制</th><th>主要路由</th><th>關鍵安全規則</th></tr></thead><tbody>{"".join(rows)}</tbody></table></div>
</section>"""


def domain_for(path):
    if path in ("/proto", "/proto/hub"):
        return "root-hub"
    for b in DOMAIN_BUCKETS:
        slug = b[0]
        roots = [f"/proto/{slug}"] + DOMAIN_EXTRA.get(slug, [])
        if slug == "root-hub":
            continue
        for root in roots:
            if path == root or path.startswith(root + "/"):
                return slug
    return None


def route_purpose(r, b):
    if r in ROUTE_PURPOSE:
        return ROUTE_PURPOSE[r]
    # dynamic or less common route: clean domain label + last segment hint
    seg = r.split('/')[-1]
    return f"{b[1]}模組相關頁面（`{r}`）"


def build_domain_groups():
    groups = {b[0]: [] for b in DOMAIN_BUCKETS}
    for r in sorted(PROTO_ROUTES):
        b = domain_for(r)
        if b is None:
            raise ValueError(f"Route {r} not assigned to any domain bucket")
        groups[b].append(r)
    assert sum(len(v) for v in groups.values()) == len(PROTO_ROUTES)
    return groups


def render_routes_markdown(groups, bucket_meta):
    lines = []
    for b in DOMAIN_BUCKETS:
        slug = b[0]
        routes = groups[slug]
        if not routes:
            continue
        lines.append(f"### {b[1]}（`{slug}` · {len(routes)} 條路由）\n")
        lines.append(f"{b[2]}\n")
        lines.append(f"**主要使用者**：{esc(', '.join(ACTOR_LABELS.get(a, a) for a in b[3]))} · **UX 規格重點**：{b[4]}\n")
        lines.append("| `/proto` 路由 | 對照說明 | Figma 審核畫面 |")
        lines.append("|---|---|---|")
        for r in routes:
            slugs = [s for s in BY_ROUTE.get(r, []) if s in LIVE_SLUGS]
            fig_cell = render_figma_md(slugs) if slugs else "—（無獨立 Figma 畫板，以現行 Capacitor 為規格）"
            note = route_purpose(r, b).replace("|", "／")
            lines.append(f"| `{r}` | {note} | {fig_cell} |")
        lines.append("")
    return "\n".join(lines)


def render_routes_html(groups):
    out = ['<section id="part-routes"><h2 class="sec-title">Part 4 · 169 條 /proto 路由分域目錄 <span class="en">Full Route Reference</span></h2><p class="sec-sub">以下收錄盤點嘅全部 169 條現行 <code>/proto</code> 路由，按功能域分組，並列出每條路由喺路線圖對應嘅真實 `/figma/` 審核頁（撳連結直接開該畫面）。標示「無獨立 Figma 畫板」嘅路由代表佢嘅設計規格來自現行 Capacitor 程式碼同 Owner 裁決，而非 Figma 圖稿。</p>']
    for b in DOMAIN_BUCKETS:
        slug = b[0]
        routes = groups[slug]
        if not routes:
            continue
        who = "、".join(ACTOR_LABELS.get(a, a) for a in b[3])
        rows = []
        dom_has_fig = False
        for r in routes:
            slugs = [s for s in BY_ROUTE.get(r, []) if s in LIVE_SLUGS]
            if slugs:
                dom_has_fig = True
            fig_html = "".join(f'<a class="figma-link" href="detail/{s}.html" title="Figma 畫面：{esc(SCREEN_INFO[s]["label"])}">「{esc(SCREEN_INFO[s]["label"])}」</a>' for s in slugs[:3])
            if len(slugs) > 3:
                fig_html += f' <span class="muted small">＋{len(slugs) - 3}</span>'
            if not fig_html:
                fig_html = '<span class="muted small">無獨立 Figma 畫板（Capacitor 規格）</span>'
            r_cell = f'<a class="route-live-link" href="https://aimeee.roadlogica.com/mobile{esc(r)}" target="_blank" rel="noopener" title="開啟線上 Capacitor 頁">{esc(r)} ↗</a>' if "[" not in r and LIVE_STATUS.get(r, {}).get("status") == 200 else f'<code>{esc(r)}</code>'
            rows.append(f"<tr><td>{r_cell}</td><td>{fmt(route_purpose(r, b))}</td><td><div style='display:flex;flex-wrap:wrap;gap:4px'>{fig_html}</div></td></tr>")
        d_keys = ["capacitor"] + (["figma"] if dom_has_fig else [])
        d_pills = ui_kit.src_pills(d_keys, {"capacitor": f"本域 {len(routes)} 條現行 /proto 路由來自程式碼盤點", "figma": "本域部分路由在路線圖有對應 Figma 畫面"}, max_n=2)
        summary = f'<span>{esc(b[1])} · 展開 {len(routes)} 條路由明細</span>{ui_kit.src_pills(d_keys, with_tip=False)}'
        tbl_fold = ui_kit.fold(summary, f'<div class="table-wrap"><table class="tbl"><thead><tr><th>路由</th><th>域說明</th><th>Figma 畫面對照</th></tr></thead><tbody>{"".join(rows)}</tbody></table></div>', cls="tbl-fold")
        out.append(f"""
<div class="dom-card" id="dom-{esc(slug)}">
  <h3>{esc(b[1])} <span class="badge">{len(routes)} 條路由</span></h3>
  <div class="dom-src">{d_pills}</div>
  <div class="dom-meta"><strong>主要使用者：</strong>{esc(who)} · <strong>UX 規格重點：</strong>{fmt(b[4])}</div>
  {tbl_fold}
</div>""")
    out.append("</section>")
    return "".join(out)


def render_manual_html(groups):
    out = [hero_html("manual"), ui_kit.source_guide_bar()]
    # Manual body inside layout grid with sticky sidebar TOC
    toc_items = [
        ("#part-guide", "導讀與狀態標籤", False),
        ("#sec-figma-guide", "Figma 畫面命名與 f/t 代碼", False),
        ("#sec-capacitor", "Capacitor 外殼與離線邊界", False),
        ("#sec-scope", "New Scope 與 Rev E 範圍", False),
        ("#sec-canon-guide", "三種人物對照與同名釐清", False),
        ("#part-leaks", "12 個媽媽時間黑洞", False),
        ("#part-personas", "Part 1 · 角色全書（13 個角色）", True),
    ]
    for p in PERSONAS:
        toc_items.append((f"#{p['id']}", f"{p['num']} {p['name'].split('（')[0]}", True))
    toc_items.append(("#part-journeys", "Part 2 · 14 條跨角色旅程", True))
    for j in JOURNEYS:
        short_title = j["title"].split("：")[0]
        toc_items.append((f"#{j['id']}", J_SHORT.get(j["id"], j["title"][:10]), True))
    toc_items += [
        ("#part-permissions", "Part 3 · 權限矩陣與角色", False),
        ("#shells", "7 種角色殼", True),
        ("#ledgers", "三帳本／導航殼規則", False),
        ("#part-principles", "原則 D1–D11 與 PO 裁決", False),
        ("#part-routes", "Part 4 · 169 路由目錄", False),
        ("#sec-flows-ref", "預定義 34 流程總表", False),
        ("#sec-listen-ref", "47 條 LISTEN 與 WA 消化", False),
        ("#sec-stories-ref", "60 條預定義故事總索引", False),
        ("#sec-canon-tensions", "跨來源張力與待確認", False),
        ("#part-glossary", "名詞釐清與已知差距", False),
    ]
    toc_html = '<aside class="toc-box"><div class="toc-h">手冊目錄 Contents</div><div class="toc-cols">'
    for href, label, sub in toc_items:
        cls = ' class="toc-sub"' if sub else ""
        toc_html += f'<a href="{href}"{cls}>{esc(label)}</a>'
    toc_html += "</div></aside>"

    out.append('<div class="manual-layout">')
    out.append(toc_html)
    out.append('<main class="manual-content">')

    out.append("""
<section id="part-guide">
  <h2 class="sec-title">導讀：呢份手冊點樣用 <span class="en">How to Read & Status Tags</span></h2>
  <div class="card">
    <p><strong>邊個應該睇：</strong>產品設計師、Android／iOS／React Native 工程師、測試同 QA、營運同事、家長用戶研究員，以及想理解「Aimeee 到底想幫一個香港家庭解決乜問題」嘅決策者。</p>
    <p><strong>點樣組織：</strong>先睇 Part 0／導讀嘅「時間黑洞地圖」，再按角色（Part 1）深入某一類人，或者按生活場景（Part 2）睇跨角色嘅完整故事旅程。每個角色都有固定欄目：預定義 Persona 檔案與 QC 帳號對照、Background、Pain Points、User Story（推導＋預定義含 Accept 原文）、User Experience（現行 UX＋預定義 flows）、省時關鍵、協作分工同權限邊界。</p>
    <p><strong>三種狀態標籤（誠實標示現實與目標）：</strong><br>
    <span class="badge status">現行</span> <span class="sp-row" style="margin:0 4px"><span class="sp sp-capacitor"><span class="sp-dot"></span>Capacitor<span class="sp-pop" role="tooltip"><strong>來源：Capacitor 現行程式碼與實測</strong>出自 Aimeee 現行 Capacitor／Next 程式碼（TSX 頁面、/proto 路由、API、權限矩陣 hook、Swift／Java 原生外殼、Node 測試）或實測線上 /mobile 頁面。代表現行 App 程式真實行為。<span class="sp-ev">證據對照：「現行」標籤＝已喺 Capacitor 程式碼或 server API 核實</span></span></span></span> 喺而家 Capacitor 程式碼、後端 API 或 server 權限矩陣已經核實嘅行為；<br>
    <span class="badge">設計意圖</span> <span class="sp-row" style="margin:0 4px"><span class="sp sp-livingos"><span class="sp-dot"></span>LivingOS<span class="sp-pop" role="tooltip"><strong>來源：LivingOS 預定義知識庫</strong>出自 livingos 與 aimeee 預定義檔案（personas.json、flows.json、hosts/aimeee.yaml spec、T0–T6 手冊、預定義 User Story 與 Accept 原文）。代表預先寫低嘅產品意圖，不等於全部已在現行 App 落地。<span class="sp-ev">證據對照：亦包括 LivingOS 預定義 flows／故事方向</span></span></span><span class="sp sp-figma"><span class="sp-dot"></span>Figma<span class="sp-pop" role="tooltip"><strong>來源：Figma 設計稿與 4x 匯出圖</strong>出自 Figma 檔案（Aimeee-2026-OCT 或 v1.0 原始稿）嘅圖層名稱、畫板尺寸同 4x 匯出圖，並經本站審核頁逐像素比對。代表設計稿樣貌與命名，唔等於功能已上線。<span class="sp-ev">證據對照：「設計意圖」常來自 Figma 圖稿與 Section-02 元件庫</span></span></span></span> 由 Figma 稿、Section-02 元件庫同 Owner 已批准裁決推導出嚟嘅目標方向（部分喺現行 App 仲推進緊）；<br>
    <span class="badge">延後</span> <span class="sp-row" style="margin:0 4px"><span class="sp sp-owner"><span class="sp-dot"></span>Owner／LISTEN<span class="sp-pop" role="tooltip"><strong>來源：Owner 裁決與客戶指示台帳</strong>出自 Owner「All A」批准嘅 D1–D11 產品裁決、PO 政策備註，以及 47 條 LISTEN 客戶指示台帳（customer-instructions.json／listening-loop.md）。多個來源衝突時以最新明確裁決為準。<span class="sp-ev">證據對照：「延後」＝Owner 明確裁決暫緩（例如 D11）</span></span></span></span> Owner 明確裁決暫緩（例如 D11 嘅 P06 惡露詳細追蹤同 P07 母乳庫存容量），手冊會講明點解延後而唔當成已推出功能。</p>
    <p><strong>省時數字點樣睇：</strong>所有步驟數目同分鐘數估算都係<strong>設計推論估算（heuristic estimates）</strong>，用嚟比較方案優劣，<strong>唔係</strong>實驗室計時或問卷統計結果。至於醫療、私隱同權限規則，全部引用自真實程式碼註釋、API 註釋或語言包原文。</p>
    <p><strong>語言同字體排版：</strong>手冊用香港繁體中文書寫，保留自然廣東話表達（同 Aimeee D8 語氣原則一致），專有名詞同程式碼用英文 code 標示；每個角色章節附英文摘要（English Summary）方便外籍同事理解。手機審核頁連結直接連去本站對應畫面，方便一邊讀手冊一邊睇原圖。</p>
  </div>
</section>
""")

    front_html = canon_render.manual_front_sections_html(CORPUS, LIVE_STATUS)
    front_html = ui_kit.add_section_pills_and_folds(front_html, {
        "sec-figma-guide": (["figma"], {"figma": "兩個 Figma 檔案 fileKey 與 71 個 f001–f071、33 個 t*-** 畫面名對照"}, 10, "展開畫面代碼對照表"),
        "sec-capacitor": (["capacitor", "owner"], {"capacitor": "capacitor/README.md、ios-swift、android-java 源檔與即時 HTTP 探測", "owner": "Owner 30 Nov 原生體驗指示與 Dynamic Island／防彈要求"}, 12, "展開探測與對照表"),
        "sec-scope": (["scope", "livingos"], {"scope": "QT-AIMEEE-RL-2026-001 Rev E 合約與 phase-2.md", "livingos": "LivingOS 交付證明手冊與 T0-T6-reaudit.md"}, 10, "展開合約／範圍對照表"),
        "sec-canon-guide": (["livingos", "owner"], {"livingos": "personas.json 7 個原型與 hosts/aimeee.yaml review.personas", "owner": "LISTEN-015：評審者（Edwin／Agnes／Bernard）唔等於用戶角色"}, 10, "展開人物對照表"),
    })
    out.append(front_html)
    out.append('<section id="part-leaks"><h2 class="sec-title">Part 0 · 媽媽嘅時間流失地圖 <span class="en">Time Leaks Overview</span></h2>')
    out.append(render_hub_leak_table_md_like())
    out.append("</section>")

    out.append('<h2 class="sec-title" id="part-personas" style="margin-top:46px">Part 1 · 角色全書：13 個 Persona 深度拆解 <span class="en">Personas & Collaboration</span></h2><p class="sec-sub">由核心嘅媽媽開始，依次涵蓋伴侶、各種照顧者、青少年、核銷員、商戶同幕後審核者。重點永遠係：<strong>呢個人點樣慳返媽媽時間，同埋佢點樣同其他人互相幫手。</strong></p>')

    for p in PERSONAS:
        bgs = "".join(f"<p>{fmt(x)}</p>" for x in p["background"])
        pains = "".join(f"<li>{fmt(x)}</li>" for x in p["painPoints"])
        stories = "".join(f'<blockquote class="story-quote">{fmt(s)}</blockquote>' for s in p["stories"])
        uxs = []
        for u in p["ux"]:
            spec_html = f'<div class="callout-fallback" style="margin:4px 0 0;padding:8px 12px"><p class="small" style="margin:0">{fmt(u["specNote"])}</p></div>' if u.get("specNote") else ""
            if spec_html:
                spec_html = ui_kit.fold('<span>規格／實作狀態說明（點擊展開）</span>', spec_html, cls="uf-mini")
            u_routes = u.get("routes", [])
            u_figs = u.get("figma", [])
            u_keys = (["capacitor"] if u_routes else []) + (["figma"] if u_figs else [])
            extra_src = [k for k in ui_kit.sources_from_text(u.get("body", "") + " " + u.get("specNote", "")) if k in ("livingos", "owner", "scope")]
            u_keys += [k for k in extra_src if k not in u_keys]
            u_ev = {}
            if u_routes:
                u_ev["capacitor"] = "本節對照現行 /proto 路由 ×%d" % len(u_routes)
            if u_figs:
                u_ev["figma"] = "本節對照已建 Figma 審核畫面 ×%d（畫面名原文）" % len(u_figs)
            if "livingos" in u_keys:
                u_ev["livingos"] = "本節文字明確引用 LivingOS／personas.json／flows.json"
            if "owner" in u_keys:
                u_ev["owner"] = "本節文字引用 LISTEN 指示或 D／O／PO 裁決"
            if "scope" in u_keys:
                u_ev["scope"] = "本節文字提及 Rev E／Phase 2／合約範圍"
            u_pills_html = '<div class="ux-src-row">' + ui_kit.src_pills(u_keys, u_ev, max_n=4) + '</div>'
            if len(u_routes) > 6:
                route_block = ui_kit.fold(f'<span>對照 /proto 路由（{len(u_routes)} 條 · 點擊展開）</span>' + ui_kit.src_pills(["capacitor"], with_tip=False), render_route_chips(u_routes), cls="uf-mini")
            else:
                route_block = render_route_chips(u_routes)
            uxs.append(
                '<article class="ux-block">'
                f'<h4>{fmt(u["title"])}</h4>'
                f'{u_pills_html}'
                f'<p>{fmt(u["body"])}</p>'
                f'{route_block}'
                f'{render_figma_links(u_figs)}'
                f'{spec_html}'
                '</article>'
            )
        canon_pre_html = canon_render.persona_pre_canon_html(p, CORPUS)
        canon_stories_html = canon_render.persona_stories_extra_html(p, CORPUS)
        canon_flows_html = canon_render.persona_flows_html(p, CORPUS)
        saves = "".join(f"<li>{fmt(x)}</li>" for x in p["timeSaved"])
        helps = "".join(f"<li>{fmt(x)}</li>" for x in p["howOthersHelp"])
        bounds = "".join(f"<li>{fmt(x)}</li>" for x in p["boundaries"])
        shots = render_shots(p.get("screenshots", []))
        mock = render_mock_card(p.get("mockCard"))
        p_keys, p_ev = ui_kit.persona_sources(p)
        en_fold = ui_kit.fold('<span lang="en">English Summary · 英文摘要</span>', f'<div class="en-summary" lang="en"><span class="es-lbl">English Summary</span>{fmt(p["enSummary"])}</div>', cls="en-fold")
        save_pill = ui_kit.src_pill("derived", "本節慳時步數與分鐘數屬設計推論估算（heuristic estimate），唔係實測問卷數據")
        out.append(f"""
<section class="persona-card acc-{esc(p["accent"])}" id="{esc(p["id"])}">
  <div class="pc-head">
    <span class="badge num">P{esc(p["num"])}</span> <span class="badge status">{fmt(p["status"])}</span>
    <h2>{esc(p["name"])} <span class="en-name">{esc(p["enName"])}</span></h2>
    <div class="pc-code"><code>{esc(p["roleCode"].replace(chr(96), ""))}</code></div>
    <div class="tagline-box">{fmt(p["tagline"])}</div>
    <div class="pc-src-row"><span class="sp-lead">推導來源：</span>{ui_kit.src_pills(p_keys, p_ev, max_n=5)}</div>
    {en_fold}
  </div>
  <div class="pc-body">
    <h3>Background 背景與動機（點解需要呢個功能）</h3>
    {bgs}
    {canon_pre_html}
    <h3>Pain Points 痛點</h3>
    <ul class="clean">{pains}</ul>
    <h3>User Story 用戶故事</h3>
    <div class="story-list">{stories}</div>
    {canon_stories_html}
    <h3>User Experience 使用流程與體驗</h3>
    {shots}
    {mock}
    {"".join(uxs)}
    {canon_flows_html}
    <div class="callout-save">
      <h3>省時關鍵 Saving Mother's Time（點樣幫媽媽慳時間） {save_pill}</h3>
      <ul class="clean">{saves}</ul>
    </div>
    <div class="callout-help">
      <h3>協作分工 How Others Help（點樣讓別人幫手）</h3>
      <ul class="clean">{helps}</ul>
    </div>
    <div class="callout-bound">
      <h3>權限與私隱邊界 Permissions &amp; Boundaries</h3>
      <ul class="clean">{bounds}</ul>
    </div>
    <div class="back-links"><a href="#top">↑ 返回頁首目錄</a><a href="derived-ux.html#card-{esc(p["id"])}">睇角色總卡</a><a href="#part-personas">下一位角色：向下繼續</a></div>
  </div>
</section>""")

    out.append("""
<section id="part-journeys">
  <h2 class="sec-title">Part 2 · 14 條跨角色用戶故事旅程 <span class="en">Cross-Persona Journeys</span></h2>
  <p class="sec-sub">真實家庭生活唔會停喺一個畫面。呢 14 個故事展示一個功能點樣跨越好幾個角色互相接力，每個步驟標明「邊個做」、具體動作、行哪條路由同對應嘅 Figma 畫面。</p>
</section>
""")
    for j in JOURNEYS:
        pains = "".join(f"<li>{fmt(x)}</li>" for x in j["painPoints"])
        steps_html = []
        for st in j["steps"]:
            who_lbl = ACTOR_LABELS.get(st["who"], st["who"])
            route_html = f'<span class="route-chip">{esc(st["route"])}</span>' if st.get("route") else ""
            fig_html = render_figma_links(st.get("figma", []))
            st_keys = (["livingos"] if "livingos" in ui_kit.sources_from_text(st["detail"]) else [])
            if st.get("figma"):
                st_keys.append("figma")
            if st.get("route"):
                st_keys.append("capacitor")
            st_keys += [k for k in ui_kit.sources_from_text(st["detail"]) if k in ("owner", "scope") and k not in st_keys]
            st_ev = {}
            if st.get("figma"):
                st_ev["figma"] = "本步對應 Figma 畫面：%d 個（見下方連結）" % len(st["figma"])
            if st.get("route"):
                st_ev["capacitor"] = "本步行經現行路由 " + st["route"]
            st_pills = '<span class="sp-row" style="margin-left:2px">' + "".join(ui_kit.src_pill(k, st_ev.get(k, "")) for k in ui_kit.SOURCE_ORDER if k in st_keys[:3]) + '</span>' if st_keys else ""
            steps_html.append(f"""
        <li class="flow-step">
          <div class="flow-head"><span class="actor-badge who-{esc(st["who"])}">{esc(who_lbl)}</span><span class="flow-title">{esc(st["title"])}</span>{st_pills}</div>
          <p style="margin:4px 0 2px">{fmt(st["detail"])}</p>
          <div class="route-chips">{route_html}</div>
          {fig_html}
        </li>""")
        saves = "".join(f"<li>{fmt(x)}</li>" for x in j["timeSaved"])
        helps = "".join(f"<li>{fmt(x)}</li>" for x in (j.get("othersHelp") or j.get("howOthersHelp", [])))
        fbs = "".join(f"<li>{fmt(x)}</li>" for x in j["fallback"])
        actor_badges = "".join(f'<span class="actor-badge who-{esc(a)}">{esc(ACTOR_LABELS.get(a, a))}</span>' for a in j["actors"])
        all_j_text = j["status"] + " " + j["background"] + " " + " ".join(st["detail"] for st in j["steps"])
        j_scan = ui_kit.sources_from_text(all_j_text)
        j_keys = [k for k in ("livingos", "capacitor", "figma", "owner", "scope") if (k in j_scan or (k == "capacitor" and any(st.get("route") for st in j["steps"])) or (k == "figma" and any(st.get("figma") for st in j["steps"])))][:5]
        j_ev = {
            "livingos": "旅程文字引用 LivingOS 預定義流程／故事或 knowledge 庫",
            "capacitor": "旅程步驟行經現行 /proto 路由（藍色路由標籤）",
            "figma": "旅程步驟對應已建 Figma 審核畫面（畫面名連結）",
            "owner": "旅程文字引用 D 系列／LISTEN／Owner 裁決（status 或步驟註明）",
            "scope": "旅程涉及 Rev E／Phase 2 範圍邊界",
        }
        fb_keys = ui_kit.sources_from_text(" ".join(j["fallback"]))
        fb_fold = ui_kit.fold(
            '<span>離線、失敗與極端情況兜底（Fallbacks · %d 點）</span>' % len(j["fallback"]) + ui_kit.src_pills(fb_keys[:2], with_tip=False),
            f'<div class="callout-fallback" style="margin:0"><ul class="clean">{fbs}</ul></div>',
        )
        j_save_pill = ui_kit.src_pill("derived", "省時步數與分鐘數屬推論估算，非實測統計")
        out.append(f"""
<section class="journey-card" id="{esc(j["id"])}">
  <div class="actor-pills">{actor_badges} <span class="badge status">{esc(j["status"])}</span></div>
  <h2>{esc(j["title"])}</h2>
  <div class="section-pills"><span class="sp-lead">推導來源：</span>{ui_kit.src_pills(j_keys, j_ev, max_n=5)}</div>
  <blockquote class="story-quote">{esc(j["userStory"])}</blockquote>
  <h3>Background 背景與動機</h3>
  <p>{esc(j["background"])}</p>
  <h3>Pain Points 痛點</h3>
  <ul class="clean">{pains}</ul>
  <h3>User Experience 分步流程（跨角色接力）</h3>
  <ol class="flow">{"".join(steps_html)}</ol>
  <div class="callout-save"><h3>省時關鍵 Saving Mother's Time {j_save_pill}</h3><ul class="clean">{saves}</ul></div>
  <div class="callout-help"><h3>協作分工 How Others Help</h3><ul class="clean">{helps}</ul></div>
  {fb_fold}
  <div class="back-links"><a href="#top">↑ 返回頁首目錄</a><a href="#part-journeys">返回旅程清單</a></div>
</section>""")

    out.append('<h2 class="sec-title" id="part-3-anchor" style="margin-top:44px">Part 3 · 權限、角色殼、帳本與設計規則 <span class="en">System-Wide Rules</span></h2>')
    out.append(render_permission_section(compact=False))
    # shell & ledger ids match hub but live on manual page (self-contained anchors verified per page)
    out.append(render_shells_section())
    out.append(render_ledgers_section())

    out.append('<section id="part-principles"><h2 class="sec-title">原則 D1–D11 與重要裁決細節 <span class="en">Owner Rulings & Policy Overrides</span></h2><div class="d-grid">')
    for code, title, desc, status in PRINCIPLES:
        out.append(f'<div class="d-card"><div class="d-top"><span class="d-tag">{esc(code)}</span><h4>{esc(title)}</h4></div><p>{fmt(desc)}</p><span class="badge status">{esc(status)}</span> {ui_kit.src_pill("owner", "Owner All A 裁決原則 " + code)}</div>')
    out.append('</div>')
    drows = "".join(f"<tr><td><strong>{esc(c)}</strong></td><td>{esc(r)}</td><td>{esc(desc)}</td></tr>" for c, r, desc in DECISIONS)
    out.append(f'<h3>Owner「All A」裁決總表（已確認批准） {ui_kit.src_pill("owner", "Owner 已明確回覆 All A 批准 D1–D11 全部建議選項")}</h3><div class="table-wrap"><table class="tbl"><thead><tr><th>編號</th><th>決定方式</th><th>裁決內容重點</th></tr></thead><tbody>{drows}</tbody></table></div>')
    out.append('<h3>關鍵產品決策備註（PO / Policy Overrides）</h3>')
    for code, txt in EXTRA_POLICY_NOTES:
        out.append(f'<div class="card" style="margin-bottom:10px"><strong>{esc(code)}</strong><p style="margin:4px 0 0" class="small">{fmt(txt)}</p></div>')
    out.append("</section>")

    out.append('<section id="part-chrome"><h2 class="sec-title">全局導航殼與畫面穩定規則 <span class="en">Chrome & Framing Rules</span></h2><p class="sec-sub">好多時家長覺得「個 App 彈嚟彈去」或者「點解呢頁冇底欄嗰頁有」，其實背後有一套明確規則。呢節講清楚設計意圖，等閱讀原型同實作原生 App 時都知道乜係預期行為。</p>')
    crows = "".join(f"<tr><td><strong>{esc(t)}</strong></td><td>{fmt(d)}</td></tr>" for t, d in CHROME_RULES)
    out.append(f'<div class="table-wrap"><table class="tbl"><thead><tr><th>規則主題</th><th>具體規格與原因</th></tr></thead><tbody>{crows}</tbody></table></div></section>')

    out.append(render_routes_html(groups))

    out.append(canon_render.manual_appendix_canon_html(CORPUS))
    out.append('<section id="part-glossary"><h2 class="sec-title">易混淆名詞釐清與已知差距 <span class="en">Glossary & Honest Gaps</span></h2>')
    out.append('<h3>八組最常混淆嘅概念（釐清本身就慳時間）</h3><dl class="glossary">')
    for term, desc in GLOSSARY:
        out.append(f'<div class="g-item"><dt>{esc(term)}</dt><dd>{fmt(desc)}</dd></div>')
    out.append('</dl><h3>已知差距、延後範圍與設計稿陷阱（如實聲明）</h3><ol class="gap-list">')
    for g in HONEST_GAPS:
        out.append(f"<li>{fmt(g)}</li>")
    out.append('</ol></section>')

    out.append("</main></div>")
    manual_joined = "".join(out)
    manual_joined = ui_kit.add_section_pills_and_folds(manual_joined, {
        "part-principles": (["owner"], {"owner": "D1–D11 與 D 系列 Owner 裁決、47 條 LISTEN 台帳交叉整理"}, 0, ""),
        "part-chrome": (["capacitor", "owner"], {"capacitor": "SafeArea／scroll lock／bottom tab 實作規則", "owner": "Owner 多次要求底欄固定、頂部遷就 Dynamic Island 嘅指示"}, 0, ""),
        "shells": (["capacitor"], {"capacitor": "membership.role → mode → 首頁與底欄對應來自現行代碼"}, 0, ""),
        "ledgers": (["capacitor", "owner"], {"capacitor": "三帳本路由與確認機制對照現行程式碼"}, 0, ""),
        "part-glossary": (ui_kit.sources_from_text(" ".join(HONEST_GAPS))[:4], {}, 0, ""),
    })
    return page_shell("Aimeee Derived UX 用戶手冊 · 完整版", manual_joined, wide=True, active="manual")


def render_hub_leak_table_md_like():
    rows = "".join(
        f"<tr><td><strong>{esc(t['leak'])}</strong></td><td>{esc(t['pain'])}</td><td>{fmt(t['mechanism'])}</td><td>{fmt(t['helpers'])}</td><td>{esc(t['estimate'])}</td></tr>"
        for t in TIME_LEAKS
    )
    return f'<div class="table-wrap"><table class="tbl"><thead><tr><th>時間黑洞</th><th>現實痛點</th><th>產品機制</th><th>邊個點樣幫手</th><th>省時估算</th></tr></thead><tbody>{rows}</tbody></table></div>'


def render_markdown(groups):
    L = []
    L.append("# Aimeee Derived UX 用戶手冊（完整推導與協作版）\n")
    L.append("- **版本**：2027-01-01")
    L.append("- **線上 Derived UX 地圖**：https://aimeee.roadlogica.com/figma/derived-ux.html")
    L.append("- **線上圖文手冊版**：https://aimeee.roadlogica.com/figma/derived-ux-manual.html")
    L.append("- **Figma 審核總覽**：https://aimeee.roadlogica.com/figma/index.html")
    L.append("- **依據**：Aimeee 現行 Capacitor 程式碼與 API 註釋、Figma 審核頁與畫廊映射、Section-02 互動狀態庫分析、`delivery-gate.json` 規格、native-bridge 已驗證路線圖，以及 Owner 已批准 **All A（D1–D11）** 裁決。")
    L.append("- **語言**：香港繁體中文（自然廣東話語感，稱呼用 `你` 不用 `您`）；每個角色附 English Summary。\n")

    L.append("## 狀態標籤與誠實聲明（閱讀前必看）\n")
    L.append("- **`現行`**：喺 Capacitor 程式碼、後端 API 或 server `RolePermissions` 權限矩陣已核實嘅行為。")
    L.append("- **`設計意圖`**：由 Figma 畫面、Section-02 元件狀態庫同 Owner 裁決推導嘅目標方向（部分仍在原生／Capacitor 落實中）。")
    L.append("- **`延後`**：Owner 明確裁決暫緩（例如 D11 嘅 P06 惡露詳細追蹤同 P07 母乳庫存容量），手冊如實列為未推出。")
    L.append("- **省時估算聲明**：文中所有步驟減少數目與分鐘估算均為**設計推論估算（heuristic estimates）**，用嚟比較設計機制慳咗邊幾步，唔係實驗室計時或問卷統計。權限同安全文字則引用真實代碼／語言包原文。")
    L.append("- **零內聯／第三方腳本承諾**：工具提示、選單與語言顯示切換全部用純 CSS 完成；唯一加載嘅本地 `lang-switch.js` 只用嚟喺瀏覽器 `localStorage` 記住你揀嘅語言（中文／English／中英對照），唔會上傳資料。關閉 JS 時頁面自動顯示完整中英對照版，可直接列印或存 PDF。\n")

    L.append("## 目錄 Contents\n")
    L.append("- [導讀：設計主張與產品核心](#part-guide)")
    L.append("- [Part 0 · 媽媽嘅 12 個時間黑洞](#part-0)")
    L.append("- [Part 1 · 角色全書（10 個 Persona）](#part-1)")
    for p in PERSONAS:
        L.append(f"  - [P{p['num']} {p['name']}](#{p['id']})")
    L.append("- [Part 2 · 14 條跨角色用戶故事旅程](#part-2)")
    for j in JOURNEYS:
        L.append(f"  - [{J_SHORT[j['id']]} {j['title'].split('：',1)[-1][:20]}](#{j['id']})")
    L.append("- [Part 3 · 權限矩陣、角色殼、帳本與導航規則](#part-3)")
    L.append("前置專章：[Figma 畫面名指南](#sec-figma-guide) ｜ [Capacitor 外殼](#sec-capacitor) ｜ [New Scope 範圍](#sec-scope) ｜ [人物對照釐清](#sec-canon-guide)")
    L.append("- [Part 4 · 全部 169 條 /proto 路由分域目錄](#part-4)")
    L.append("  - [預定義 34 流程總表](#sec-flows-ref) ｜ [47 條 LISTEN 與 WA 消化](#sec-listen-ref) ｜ [預定義故事索引](#sec-stories-ref) ｜ [跨來源張力](#sec-canon-tensions)")
    L.append("- [附錄 · 易混淆名詞與已知差距](#part-appendix)\n")

    L.append("---\n")
    L.append('<a id="part-guide"></a>\n\n## 導讀：設計主張與產品核心\n')
    L.append("**Aimeee 嘅產品主張**：將散落喺 WhatsApp／群組、學校通告、口頭交代同媽媽腦入面嘅家庭運作，變成一個冷靜、可信、人人各自睇得明嘅共享系統——**令媽媽少啲重複交代同翻查（省時），同時令老公、工人姐姐、陪月、祖父母、司機、青少年、門市職員同商戶都可以喺合適權限下真係幫到手（協作）**。\n")
    L.append("四大設計承諾：\n")
    L.append("1. **省媽媽時間係核心指標**：每個功能必須回答「慳咗邊一步、少打咗幾多字、少問咗幾次人」。實作上採 master 模板＋參數（約 90–115 個畫面模板＋18–28 個覆層模板）而非 261 份硬編座標複製。")
    L.append("2. **幫手要真係幫到**：預設按角色畀啱嘅殼同權限（姐姐有自己英文 4 底欄而唔係彈「沒有權限」嘅家長欄），家長邀請時可逐項勾選開關 `withheldPermissions`，並由 server 強制執行。")
    L.append("3. **安全與真實先於商業**：AI 答前先做安全分流、紅旗熱線離線可用、孕週內容醫護簽核先顯示、會員價錢課表名額全由 server 驅動（冇資料就明講冇資料）；生病護理、情緒低落同放榜日零廣告。")
    L.append("4. **寧靜與私隱有界線**：晚間摘要同安靜時段；唔記錄亦唔顯示照顧者在線時間或回覆速度；連夫妻之間都互相睇唔到對方嘅 AI 私人對話、私人日程同媽媽日誌；青少年預設私人、逐項自選分享。\n")

    L.append('<a id="part-0"></a>\n\n## Part 0 · 媽媽嘅 12 個時間黑洞\n')
    L.append("| 時間黑洞 | 現實痛點 | 產品機制 | 邊個點樣幫手 | 省時估算 |")
    L.append("|---|---|---|---|---|")
    for t in TIME_LEAKS:
        clean = lambda s: s.replace("|", "／")
        L.append(f"| {clean(t['leak'])} | {clean(t['pain'])} | {clean(t['mechanism'])} | {clean(t['helpers'])} | {clean(t['estimate'])} |")
    L.append("")

    L.append("---\n")
    L.append(canon_render.manual_front_sections_md(CORPUS, LIVE_STATUS))

    L.append('<a id="part-1"></a>\n\n## Part 1 · 角色全書（13 個 Persona）\n')
    L.append("13 個角色章節完整覆蓋 7 個預定義 `personas.json` Persona（Hoiyi、Karen、Agnes、Mei、Raymond、Joy、Connie）＋ 6 個角色權限矩陣／LivingOS 排定角色（陪月、祖父母、Daisy 青少年、司機、驗票員、後台 8 崗位）。每章包含：預定義 Persona 檔案、QC 帳號、Background、Pain Points、User Story（推導＋預定義含 Accept 原文）、User Experience（現行 UX＋預定義 flows）、省時關鍵 Saving Mother’s Time、協作分工 How Others Help 同權限私隱邊界。\n")

    for p in PERSONAS:
        L.append(f'<a id="{p["id"]}"></a>\n')
        L.append(f'### P{p["num"]} {p["name"]}（{p["enName"]}）\n')
        L.append(f"- **角色與模式**：`{p['roleCode']}`")
        L.append(f"- **狀態標籤**：{p['status']}")
        L.append(f"- **一句話定位**：{p['tagline']}\n")
        L.append(f"> **English Summary**: {p['enSummary']}\n")

        L.append(f"#### Background 背景與動機（點解需要呢個功能）\n")
        for b in p["background"]:
            L.append(b + "\n")
        L.append(canon_render.persona_pre_canon_md(p, CORPUS))
        L.append("#### Pain Points 痛點\n")
        for x in p["painPoints"]:
            L.append(f"- {x}")
        L.append("\n#### User Story 用戶故事\n")
        for s in p["stories"]:
            L.append(f"> {s}\n")
        L.append(canon_render.persona_stories_extra_md(p, CORPUS))
        L.append("#### User Experience 使用流程與體驗\n")
        for sh in p.get("screenshots", []):
            url = f"https://aimeee.roadlogica.com/figma/derived-ux-assets/{sh['file']}"
            L.append(f"![{sh['caption']}]({url})\n")
            L.append(f"*圖：{sh['caption']}*\n")
        if p.get("mockCard"):
            mc = p["mockCard"]
            L.append(f"**{mc['title']}**：\n")
            for l in mc["lines"]:
                L.append(f"- {l}")
            L.append("- 按鈕：" + " ｜ ".join(mc["buttons"]) + "\n")
        for u in p["ux"]:
            L.append(f"**{u['title']}**\n")
            L.append(u["body"] + "\n")
            if u.get("routes"):
                uniq = list(dict.fromkeys(u["routes"]))
                L.append("- 涉及路由：" + render_routes_md(uniq))
            if u.get("specNote"):
                L.append("- 規格／實作狀態說明：" + u["specNote"])
            fm = render_figma_md(u.get("figma", []))
            if fm:
                L.append("- Figma 畫面對照（按畫面名稱）：" + fm)
            L.append("")
        L.append(canon_render.persona_flows_md(p, CORPUS))
        L.append("#### 省時關鍵 Saving Mother's Time（點樣幫媽媽慳時間）\n")
        for x in p["timeSaved"]:
            L.append(f"- {x}")
        L.append("\n#### 協作分工 How Others Help（點樣讓別人幫手）\n")
        for x in p["howOthersHelp"]:
            L.append(f"- {x}")
        L.append("\n#### 權限與私隱邊界 Permissions & Boundaries\n")
        for x in p["boundaries"]:
            L.append(f"- {x}")
        L.append("\n---\n")

    L.append('<a id="part-2"></a>\n\n## Part 2 · 14 條跨角色用戶故事旅程\n')
    for j in JOURNEYS:
        L.append(f'<a id="{j["id"]}"></a>\n')
        L.append(f"### {j['id'].upper()} {j['title']}\n")
        L.append(f"- **涉及角色**：{'、'.join(ACTOR_LABELS.get(a, a) for a in j['actors'])}")
        L.append(f"- **狀態**：{j['status']}")
        L.append(f"- **User Story**：{j['userStory']}\n")
        L.append(f"**Background 背景**：{j['background']}\n")
        L.append("**Pain Points 痛點**：")
        for x in j["painPoints"]:
            L.append(f"- {x}")
        L.append("\n**User Experience 分步流程（跨角色接力）**：\n")
        for idx, st in enumerate(j["steps"], 1):
            who_lbl = ACTOR_LABELS.get(st["who"], st["who"])
            L.append(f"{idx}. **【{who_lbl}】{st['title']}** — {st['detail']}")
            sub = []
            if st.get("route"):
                sub.append(f"路由：`{st['route']}`")
            fm = render_figma_md(st.get("figma", []))
            if fm:
                sub.append("Figma 畫面（按畫面名稱）：" + fm)
            if sub:
                L.append("   - " + " · ".join(sub))
        L.append("\n**省時關鍵 Saving Mother's Time**：")
        for x in j["timeSaved"]:
            L.append(f"- {x}")
        L.append("\n**協作分工 How Others Help**：")
        for x in (j.get("othersHelp") or j.get("howOthersHelp", [])):
            L.append(f"- {x}")
        L.append("\n**離線、失敗與極端情況兜底 Fallbacks**：")
        for x in j["fallback"]:
            L.append(f"- {x}")
        L.append("\n---\n")

    L.append('<a id="part-3"></a>\n\n## Part 3 · 權限矩陣、角色殼、帳本與導航規則\n')
    L.append("### 3.1 權限白話矩陣（引用 `family.roleSees` 原文）\n")
    L.append("> **照顧者反監控承諾（原文）**：「你唔會見到佢幾時上線、幾時打開 Aimeee 或者回覆得幾快，我哋根本唔會記錄呢啲。」\n")
    L.append("> **青少年私隱預設（原文）**：「佢加入之後，佢嘅嘢預設係私人嘅。要佢自己剔咗先會分享俾你，而且可以逐個家長、逐樣揀。」\n")
    for k, info in ROLE_LINE_KEYS.items():
        L.append(f"#### {info['label']}\n")
        L.append("- **佢會睇到同做到（sees）**：" + "；".join(SEE_LABELS.get(x, x) for x in info["sees"]))
        L.append("- **佢睇唔到（never）**：" + "；".join(SEE_LABELS.get(x, x) for x in info["never"]))
        L.append(f"- **可開關區塊**：{info['switchable']}")
        L.append(f"- **範圍補充**：{info['scopeNotes']}\n")

    L.append("### 3.2 7 種角色殼與登入落點\n")
    L.append("| RoleMode | 邊啲人 | 登入落點 | 底欄／導航 | 可進入路由範圍 | 設計原因 |")
    L.append("|---|---|---|---|---|---|")
    for r in ROLE_SHELLS:
        L.append("| " + " | ".join(str(c).replace("|", "／") for c in r) + " |")
    L.append("\n一個人可以同時屬於多個家庭（例如陪月自己喺屋企係媽媽），切換家庭時 `membership` 同 `mode` 一齊轉換（O-89），所以佢喺自己屋企見到家長首頁、喺僱主屋企見到陪月首頁。`landingAfterSignIn` 對照顧者角色豁免家長註冊問卷。\n")

    L.append("### 3.3 三個帳本對照\n")
    L.append("| 帳本 | 定位 | 賺／入帳 | 用／出帳 | 確認機制 | 主要路由 | 關鍵規則 |")
    L.append("|---|---|---|---|---|---|---|")
    for r in LEDGERS:
        L.append("| " + " | ".join(str(c).replace("|", "／") for c in r) + " |")
    L.append("")

    L.append("### 3.4 全局導航、底欄與覆層規則（解釋畫面點解咁樣變）\n")
    for t, d in CHROME_RULES:
        L.append(f"- **{t}**：{d}")
    L.append("")

    L.append("### 3.5 核心原則 D1–D11 與 Owner 裁決\n")
    L.append("| 編號 | 原則 | 具體規則 | 狀態 |")
    L.append("|---|---|---|---|")
    for code, title, desc, status in PRINCIPLES:
        L.append(f"| {code} | {title} | {desc.replace('|', '／')} | {status} |")
    L.append("\n#### 裁決附錄（PO / Policy Overrides 對用戶體驗嘅意義）\n")
    for code, txt in EXTRA_POLICY_NOTES:
        L.append(f"- **{code}**：{txt}")
    L.append("\n---\n")

    L.append('<a id="part-4"></a>\n\n## Part 4 · 全部 169 條 /proto 路由分域目錄\n')
    L.append(f"現行盤點共 **{len(PROTO_ROUTES)}** 條真實 `/proto` 路由，其中 **{len(BY_ROUTE)}** 條喺路線圖有對應 Figma 畫面記錄，**{len(RM.get('routesWithoutMappedFigmaFrames', []))}** 條冇獨立 Figma 畫板（以現行 Capacitor 程式碼為規格）。以下每一條路由都歸入且只歸入一個功能域。\n")
    L.append(render_routes_markdown(groups, None))
    L.append("---\n")

    L.append(canon_render.manual_appendix_canon_md(CORPUS, LIVE_STATUS))
    L.append('<a id="part-appendix"></a>\n\n## 附錄 · 易混淆名詞與已知差距\n')
    L.append("### 易混淆概念對照\n")
    for term, desc in GLOSSARY:
        L.append(f"- **{term}**：{desc}")
    L.append("\n### 已知差距、延後範圍與設計稿陷阱（如實聲明）\n")
    for i, g in enumerate(HONEST_GAPS, 1):
        L.append(f"{i}. {g}")
    L.append("")
    return "\n".join(L)


def validate_all(staged_html):
    errors = []

    # 1. Persona completeness & strict route / slug / inline backtick checks
    required_keys = ["background", "painPoints", "stories", "ux", "timeSaved", "howOthersHelp", "boundaries"]
    assert len(PERSONAS) == 13 and len({p["id"] for p in PERSONAS}) == 13, "Expected 13 unique personas"
    assert len(JOURNEYS) == 14, "Expected 14 journeys"
    p7ids = {c["id"] for c in CORPUS["personas7"]}
    tids = {t["id"] for t in CORPUS["stories19"]}
    bids = {s["num"] for s in CORPUS["backendStories"] if s.get("userStory")}
    fids34 = {f["id"] for f in CORPUS["flows34"]}
    for f in CORPUS["flows34"]:
        if f["id"] not in canon_render.FLOW_CURRENT:
            errors.append(f"Flow {f['id']} missing FLOW_CURRENT mapping")
    for p in PERSONAS:
        for pid in p.get("personaCanonIds", []):
            if pid not in p7ids: errors.append(f"Bad personaCanonId {pid} on {p['id']}")
        for t in p.get("storyRefsT", []):
            if t not in tids: errors.append(f"Bad storyRefT {t} on {p['id']}")
        for s in p.get("storyRefsB", []):
            if s not in bids: errors.append(f"Bad storyRefB {s} on {p['id']}")
        for f in p.get("flowIds", []):
            if f not in fids34: errors.append(f"Bad flowId {f} on {p['id']}")
    for p in PERSONAS:
        for k in required_keys:
            if not p.get(k):
                errors.append(f"Persona {p['id']} missing non-empty {k}")
        for u in p["ux"]:
            for r in u.get("routes", []):
                if r not in PROTO_ROUTES:
                    errors.append(f"Non-inventory route chip {r} in {p['id']}")
            for s in u.get("figma", []):
                if s not in LIVE_SLUGS:
                    errors.append(f"Non-live Figma slug {s} in {p['id']}")

    for j in JOURNEYS:
        for st in j["steps"]:
            if st.get("route") and st["route"] not in PROTO_ROUTES:
                errors.append(f"Non-inventory journey route {st['route']} in {j['id']}")
            for s in st.get("figma", []):
                if s not in LIVE_SLUGS:
                    errors.append(f"Non-live journey slug {s} in {j['id']}")

    # Inline backticked /proto/... references across all content files
    all_prose = list(walk_strings(PERSONAS)) + list(walk_strings(JOURNEYS)) + list(walk_strings(PRINCIPLES)) + list(walk_strings(ROLE_SHELLS)) + list(walk_strings(LEDGERS)) + list(walk_strings(CHROME_RULES)) + list(walk_strings(EXTRA_POLICY_NOTES)) + list(walk_strings(GLOSSARY)) + list(walk_strings(HONEST_GAPS)) + list(walk_strings(DOMAIN_BUCKETS))
    backtick_routes = set()
    for text in all_prose:
        for m in re.finditer(r"`(/proto/[a-zA-Z0-9_/\[\]]+)`", text):
            backtick_routes.add(m.group(1))
    missing_bt = sorted(r for r in backtick_routes if r not in PROTO_ROUTES)
    if missing_bt:
        print("NOTE: inline backticked /proto tokens not exact inventory strings:", missing_bt)

    # 2. HTML checks: zero scripts, anchor targets, internal .html links, image existence, 7 required subheadings in HTML
    id_pat = re.compile(r'\sid="([^"]+)"')
    for name, content in staged_html.items():
        if not ui_kit.check_only_lang_scripts(content):
            errors.append(f"Unexpected script found in {name}")
        for mlink in re.finditer(r'<a class="figma-link"[^>]*>(.*?)</a>', content, re.S):
            if not mlink.group(1).startswith("「"):
                errors.append(f"figma-link not labelled by screen name in {name}: {mlink.group(1)[:60]}")
        if chr(96) in content:
            errors.append(f"Literal backtick leaked in {name} (sample: {content[max(0, content.index(chr(96))-40):content.index(chr(96))+40]})")
        id_list = id_pat.findall(content)
        ids = set(id_list)
        if len(id_list) != len(ids):
            dupes = sorted({x for x in id_list if id_list.count(x) > 1})
            errors.append(f"Duplicate ids in {name}: {dupes}")
        for m in re.finditer(r'href="#([^"]+)"', content):
            if m.group(1) not in ids:
                errors.append(f"Broken anchor #{m.group(1)} in {name}")
        for m in re.finditer(r'href="([^"]+\.html)(#[^"]*)?"', content):
            target = m.group(1)
            if target not in LIVE_FILES and target not in NEW_HTML_FILES:
                errors.append(f"Broken internal html link {target} in {name}")
            if m.group(2):
                # cross-page anchor checked post-deploy or skipped for gallery pages
                frag = m.group(2)[1:]
                if target == "derived-ux-manual.html" and frag not in ids_of_manual_cache[0]:
                    errors.append(f"Broken cross-page fragment {m.group(0)} in {name}")
        for m in re.finditer(r'src="(derived-ux-assets/[^"]+)"', content):
            fn = m.group(1).split("/", 1)[1]
            if not (ASSET_DIR / fn).exists():
                errors.append(f"Missing staged image {fn}")

    for pid in [p["id"] for p in PERSONAS]:
        block = re.search(rf'id="{pid}"[\s\S]*?(?=<section class="persona-card|<section id="part-journeys")', staged_html["derived-ux-manual.html"])
        if not block:
            errors.append(f"Cannot isolate persona block {pid}")
        else:
            b = block.group(0)
            for sub in ["Background 背景與動機", "Pain Points 痛點", "User Story 用戶故事", "User Experience 使用流程與體驗", "省時關鍵 Saving Mother's Time", "協作分工 How Others Help"]:
                if sub not in b:
                    errors.append(f"Persona {pid} HTML missing required subheading {sub}")

    if errors:
        print("VALIDATION ERRORS:")
        for e in errors:
            print(" -", e)
        raise SystemExit(1)
    print("ALL PRE-FLIGHT VALIDATIONS PASSED (only local lang-switch.js, 0 inline/external scripts, anchors, html links, slugs, routes, persona structure).")


ids_of_manual_cache = [set()]


def main():
    groups = build_domain_groups()
    STAGE_DIR.mkdir(parents=True, exist_ok=True)
    ASSET_DIR.mkdir(parents=True, exist_ok=True)

    # CSS
    (STAGE_DIR / "derived-ux.css").write_text(CSS, encoding="utf-8")

    # Screenshots
    shots_needed = {sh["file"] for p in PERSONAS for sh in p.get("screenshots", [])} | {fn for fn, _, _ in HUB_SHOTS}
    src_dir = ROOT / "reference-ui/html/screenshots"
    for fn in sorted(shots_needed):
        s = src_dir / fn
        if not s.exists():
            raise SystemExit(f"Missing source screenshot {s}")
        shutil.copy2(s, ASSET_DIR / fn)

    # Build HTML & Markdown
    hub_html = sanitize_html_backticks(render_hub())
    man_html = sanitize_html_backticks(render_manual_html(groups))
    ids_of_manual_cache[0] = set(re.findall(r'\sid="([^"]+)"', man_html))

    md = render_markdown(groups)
    md = normalize_md_backticks(md)
    md_ids = set(re.findall(r'<a id="([^"]+)"></a>', md))
    for m in re.finditer(r'\]\(#([^)]+)\)', md):
        if m.group(1) not in md_ids:
            raise SystemExit(f"Broken Markdown TOC anchor: #{m.group(1)}")

    for m in re.finditer(r"\[([^\]]+)\]\(https://aimeee\.roadlogica\.com/figma/(?:detail/)?[a-z0-9-]+\.html\)", md):
        if m.group(1).startswith("v1-") or m.group(1).startswith("sis-") or m.group(1).startswith("yuer-p"):
            raise SystemExit(f"Markdown Figma link label uses slug instead of screen name: {m.group(1)}")
    (ROOT / "DERIVED-UX-MANUAL.md").write_text(md, encoding="utf-8")
    (STAGE_DIR / "derived-ux-manual.md").write_text(md, encoding="utf-8")

    (STAGE_DIR / "derived-ux.html").write_text(hub_html, encoding="utf-8")
    (STAGE_DIR / "derived-ux-manual.html").write_text(man_html, encoding="utf-8")

    # Patch 7 gallery pages (site-level nav only — NOT lion phone bottom bars)
    g_out = STAGE_DIR / "gallery"
    g_out.mkdir(exist_ok=True)
    patched = {}
    for fname in GALLERY_NAV_PAGES:
        src = (BASE_GALLERY_DIR / fname).read_text(encoding="utf-8")
        if src.lower().count("<script") != 0:
            raise SystemExit(f"Unexpected script in base gallery {fname}")
        # Insert Derived UX link inside the top site nav (which starts with <a href="index.html")
        def add_nav(m):
            inner = m.group(1)
            if 'href="derived-ux.html"' in inner:
                return m.group(0)
            return f'<nav class="nav">{inner}<a href="derived-ux.html">Derived UX</a></nav>'
        patched_src, n_sub = re.subn(r'<nav class="nav">(<a href="index\.html".*?)</nav>', add_nav, src, count=1, flags=re.S)
        if n_sub != 1:
            raise SystemExit(f"Could not locate site top nav on {fname}")

        if fname == "index.html":
            banner = (
                '<div style="margin:0 0 20px;padding:18px 22px;border-radius:14px;background:linear-gradient(135deg,#fff0e6,#f4eeff);border:1px solid #f3d3c1;font:14px/1.6 -apple-system,sans-serif">'
                '<div style="font-size:18px;font-weight:700;color:#24201d;margin-bottom:4px">Derived UX 與完整用戶手冊（新增）</div>'
                '<div style="color:#5e554e;margin-bottom:10px">對齊 Capacitor 現行代碼、LivingOS 預定義 Persona／User Story、Rev E／Phase 2 New Scope 同 47 條客戶指示：13 個角色章節（完整覆蓋 7 個預定義原型 Hoiyi／Karen／Agnes／Mei／Raymond／Joy／Connie）、14 條跨角色旅程，重點拆解「點樣幫媽媽慳時間」同「點樣讓別人幫手」。Figma 引用按畫面名稱原文連結，藍色路由晶片直達線上 Capacitor 頁。純 HTML/CSS 零 JavaScript。</div>'
                '<a href="derived-ux.html" style="display:inline-block;margin:0 8px 6px 0;padding:8px 16px;border-radius:999px;background:#d9542b;color:#fff;text-decoration:none;font-weight:700">Derived UX 地圖</a>'
                '<a href="derived-ux-manual.html" style="display:inline-block;margin:0 8px 6px 0;padding:8px 16px;border-radius:999px;background:#fff;color:#b5411d;border:1px solid #f0bfa9;text-decoration:none;font-weight:700">完整用戶手冊</a>'
                '<a href="derived-ux-manual.md" style="display:inline-block;margin:0 0 6px 0;padding:8px 16px;border-radius:999px;background:#fff;color:#5e554e;border:1px solid #e7e0da;text-decoration:none">Markdown 下載</a>'
                '</div>'
            )
            if 'href="derived-ux.html"' not in patched_src.split("</nav>", 1)[1]:
                patched_src = patched_src.replace("</header>", "</header>" + banner, 1)

        assert patched_src.lower().count("<script") == 0
        (g_out / fname).write_text(patched_src, encoding="utf-8")
        patched[f"gallery/{fname}"] = patched_src

    lang_js_src = HERE / "lang-switch.js"
    (STAGE_DIR / "lang-switch.js").write_bytes(lang_js_src.read_bytes())
    all_html = {"derived-ux.html": hub_html, "derived-ux-manual.html": man_html, **patched}
    validate_all(all_html)

    # Verify patched gallery nav links: each nav link href exists on live or is derived-ux.html
    for fname in GALLERY_NAV_PAGES:
        content = patched[f"gallery/{fname}"]
        nav = re.search(r'<nav class="nav">(<a href="index\.html".*?)</nav>', content, re.S).group(0)
        for m in re.finditer(r'href="([^"]+)"', nav):
            href = m.group(1)
            assert href == "derived-ux.html" or href in LIVE_FILES, f"Bad nav href {href} in {fname}"

    print(f"Staged files written to {STAGE_DIR}")
    print(f"Markdown manual: {ROOT / 'DERIVED-UX-MANUAL.md'} ({len(md):,} chars)")
    print(f"Hub HTML: {len(hub_html):,} chars | Manual HTML: {len(man_html):,} chars | CSS: {len(CSS):,} chars")
    print(f"Assets copied: {len(list(ASSET_DIR.glob('*.png')))} PNGs")


if __name__ == "__main__":
    main()
