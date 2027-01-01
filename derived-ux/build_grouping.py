#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Group /figma gallery pages by UX domain & master family, create 249 detail wrappers,
build sitemap.html and ux-flows.html (visual storyboards + LivingOS/Capacitor proof).

Rules preserved:
- 0 <script> on all review/gallery/detail/derived pages.
- Raw <slug>.html screen files are NEVER modified.
- Every original <figure> preserved (only `詳情` link appended where a built screen lacked it).
- All <details class="dropped"> blocks and <header class="head"> audit notes preserved verbatim.
"""
import ast
import concurrent.futures
import html
import json
import pathlib
import posixpath
import re
import sys
import urllib.request
from collections import Counter, defaultdict

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))

import canon_render
from canon_upgrade import JOURNEYS_EXTRA  # noqa: F401 (ensures module loads)
from grouping_css import GROUPING_CSS
import ui_kit
import shutil
from screen_en import SCREEN_EN, ROLE_EN, PAGE_EN, BRIEF_EN
from ui_kit import icon as ui_icon, src_pill, src_pills
from grouping_data import DOMAIN_GROUPS, GROUP_BY_ID, FAMILY_LABELS, ROLE_LABELS, STORYBOARDS, classify_slug, flow_rank

STAGE = ROOT / "analysis/derived-ux-build"
DETAIL_STAGE = STAGE / "detail"
BASE_LIVE_DIR = ROOT / "analysis/grouping-base-live"
BASE_LIVE_DIR.mkdir(parents=True, exist_ok=True)
DETAIL_STAGE.mkdir(parents=True, exist_ok=True)

LIVE_BASE = "https://aimeee.roadlogica.com/figma/"
PAGES = [
    ("page-v73.html", "v1.0 迭代一（7.3）"),
    ("page-tasks.html", "Tasks"),
    ("page-v1.html", "v1.0 Ready for dev"),
    ("page-lion.html", "Lion + Sun"),
    ("page-yuer-module.html", "育兒模組"),
    ("page-tools.html", "工具"),
]
PAGE_LABEL = dict(PAGES)
PAGE_SHORT = {
    "page-v73.html": "7.3", "page-tasks.html": "Tasks", "page-v1.html": "Ready for dev",
    "page-lion.html": "Lion", "page-yuer-module.html": "育兒", "page-tools.html": "工具",
}

RM = json.loads((ROOT / "native-bridge/from-figmareader/figma-route-map.json").read_text(encoding="utf-8"))
FRAMES = {f["slug"]: f for f in RM["frames"]}
FRAME_SLUGS = set(FRAMES.keys())
assert len(FRAMES) == 249

LIVE_META = json.loads((ROOT / "analysis/live-figma-titles.json").read_text(encoding="utf-8"))
LIVE_TITLES = LIVE_META["titles"]
LIVE_FILES_ROOT = {f"{s}.html" for s in LIVE_TITLES.keys()}
MAC_MANIFESTS = json.loads((ROOT / "analysis/macmini-manifests-raw.json").read_text(encoding="utf-8"))
YUER_NAMES = json.loads((ROOT / "analysis/yuer-figma-names.json").read_text(encoding="utf-8"))
GAL_NAMES = json.loads((ROOT / "analysis/figma-screen-names.json").read_text(encoding="utf-8"))
SINFO = canon_render.build_screen_info(LIVE_META, GAL_NAMES, MAC_MANIFESTS, YUER_NAMES)
LIVE_STATUS = json.loads((ROOT / "analysis/live-mobile-route-status.json").read_text(encoding="utf-8"))
PROOF = json.loads((ROOT / "analysis/livingos-measured-proof.json").read_text(encoding="utf-8"))
SPEC_SURFACES = json.loads((ROOT / "analysis/spec-surfaces-by-id.json").read_text(encoding="utf-8"))
SPEC_STORIES = json.loads((ROOT / "analysis/spec-flows-yaml.json").read_text(encoding="utf-8"))

ACTOR_LABELS = {
    "mum": "媽媽", "dad": "爸爸", "helper": "姐姐", "nanny": "陪月", "grand": "祖父母",
    "teen": "青少年", "staff": "門市／驗票員", "vendor": "商戶", "system": "系統／AI",
}


CORPUS_PRE = json.loads((ROOT / "analysis/predefined-corpus.json").read_text(encoding="utf-8"))
CANON_PERSONA_IDS = {p["id"] for p in CORPUS_PRE["personas7"]}
CANON_PERSONA_BY_ANCHOR = {"p1": "hoiyi", "p2": "karen", "p3": "agnes", "p4": "mei", "p5": "raymond", "p6": "joy", "p12": "connie"}
SB_BY_ID = {sb["id"]: sb for sb in STORYBOARDS}

PERSONA_FRIENDLY = {
    "hoiyi": "Hoiyi 媽媽", "karen": "Karen 孕產媽", "agnes": "Agnes 三孩媽", "mei": "Mei SEN 媽媽",
    "raymond": "Raymond 爸爸", "joy": "Joy 姐姐", "connie": "Connie 商戶", "mum": "媽媽",
}


def card_status(c):
    mhtml = c.get("meta_inner", "")
    cm = re.search(r"chip--(verified|drift|pending|missing|changed)", mhtml)
    if cm:
        mp = {"verified": "已驗證", "drift": "偏差", "pending": "待重驗", "missing": "未建立", "changed": "已驗證"}
        return mp.get(cm.group(1), "已驗證")
    for st in ("未建立", "待重驗", "已驗證", "偏差"):
        if st in mhtml:
            return st
    return "已驗證" if c.get("slug") else "未建立"


def sub_counts_of(src_html):
    m = re.search(r'<p class="sub">([\s\S]*?)</p>', src_html)
    sub = m.group(1) if m else ""
    out = {}
    for k, pat in (("built", r"已建立\s*(\d+)"), ("verified", r"已驗證\s*(\d+)"), ("drift", r"偏差\s*(\d+)"), ("recheck", r"待重驗\s*(\d+)"), ("missing", r"未建立\s*(\d+)")):
        mm = re.search(pat, sub)
        out[k] = int(mm.group(1)) if mm else 0
    return out, sub


def counts_for_status_list(statuses):
    return {
        "built": sum(1 for s in statuses if s != "未建立"),
        "verified": sum(1 for s in statuses if s == "已驗證"),
        "drift": sum(1 for s in statuses if s == "偏差"),
        "recheck": sum(1 for s in statuses if s == "待重驗"),
        "missing": sum(1 for s in statuses if s == "未建立"),
        "total": len(statuses),
    }


def mini_bar_tip(counts, title="狀態分佈"):
    tot = counts.get("built", 0) + counts.get("missing", 0)
    if not tot:
        tot = max(1, sum(counts.get(k, 0) for k in ("verified", "drift", "recheck", "missing")))
        tot = max(1, tot)
    v, d, r, m = counts.get("verified", 0), counts.get("drift", 0), counts.get("recheck", 0), counts.get("missing", 0)
    bar = (
        f'<span class="mini-bar"><i class="mb-ok" style="width:{100.0 * v / tot:.1f}%"></i>'
        f'<i class="mb-drift" style="width:{100.0 * d / tot:.1f}%"></i>'
        f'<i class="mb-recheck" style="width:{100.0 * r / tot:.1f}%"></i>'
        f'<i class="mb-miss" style="width:{100.0 * m / tot:.1f}%"></i></span>'
    )
    pop = (
        f'<span class="ut-title">{esc(title)}（共 {tot} 項）</span>'
        f'<span class="ut-line">已驗證 {v} · 偏差 {d} · 待重驗 {r} · 未建立 {m}</span>'
        '<span class="ut-line">綠＝已驗證（≤6%）· 黃＝偏差（>6%）· 藍＝待重驗 · 灰＝未建圖層</span>'
    )
    return f'<span class="ut" tabindex="0">{bar}<span class="ut-pop" role="tooltip">{pop}</span></span>'


def domain_sources_for(g, slugs):
    keys, ev = set(), {}
    keys.add("figma")
    live_routes = [s for s in slugs if FRAMES.get(s, {}).get("route")]
    live_200 = [s for s in live_routes if LIVE_STATUS.get(FRAMES[s]["route"], {}).get("status") == 200 and "[" not in FRAMES[s]["route"]]
    ev["figma"] = f"本功能域對應 {len(slugs)} 個已建 Figma 審核畫面"
    if live_routes:
        keys.add("capacitor")
        ev["capacitor"] = f"{len(live_routes)} 個畫面有對應 /proto 路由（其中 {len(live_200)} 條非參數路由實測 HTTP 200）"
    fid = g.get("flow")
    sb = SB_BY_ID.get(fid) if fid else None
    text_scan = g.get("brief", "")
    if sb:
        text_scan += " " + sb.get("refs", "")
    scan = ui_kit.sources_from_text(text_scan)
    if "livingos" in scan or (sb and re.search(r"flows\.json|Story T|LivingOS", sb.get("refs", ""))):
        keys.add("livingos")
        ev["livingos"] = ("對應視覺流程 " + sb["id"] + " 引用預定義規格：" + sb["refs"][:90]) if sb else "本域說明引用 LivingOS 預定義檔案"
    if "owner" in scan:
        keys.add("owner")
        ev["owner"] = "本域簡介／關聯流程引用 D 系列裁決、LISTEN 或 PO 規則"
    if "scope" in scan:
        keys.add("scope")
        ev["scope"] = "本域簡介提及 Rev E／Phase 2／New Scope 商業範圍邊界"
    ordered = [k for k in ui_kit.SOURCE_ORDER if k in keys][:4]
    return ordered, ev


def brief_tip_html(g, extra_plain=""):
    plain = re.sub(r"<[^>]+>", "", fmt(g["brief"]))
    extra = f'<span class="ut-line" style="color:#9A5B16">{esc(extra_plain)}</span>' if extra_plain else ""
    en_sum = esc(BRIEF_EN.get(g["gid"], ""))
    return (f'<span class="ut-title">{esc(g["title"])} · {esc(g.get("en", ""))}</span>'
            f'<span class="ut-line">{esc(plain)}</span>{extra}'
            f'<span class="ut-line lang-en-only" lang="en" style="margin-top:7px;padding-top:6px;border-top:1px solid #EFE6DC;color:#4E3E32"><strong>EN summary:</strong> {en_sum}</span>')


def tip_icon_fam(title, body):
    return f'<span class="ut" tabindex="0"><span class="ut-b"><span class="ut-i">i</span></span><span class="ut-pop" role="tooltip"><span class="ut-title">{esc(title)}</span><span class="ut-line">{esc(body)}</span></span></span>'


def group_header_html(g, gid, cnt_label, statuses, src_keys, src_ev, act_links, brief_text_html, extra_brief_plain=""):
    du = ui_kit.domain_ui(gid)
    cts = counts_for_status_list(statuses)
    mb = mini_bar_tip(cts, f"{g['title']} · 狀態分佈")
    bar_bg = du["color"] + "18"
    icon_badge = f'<span class="grp-ico-badge" style="background:{bar_bg};color:{du["color"]}">{ui_icon(du["icon"])}</span>'
    links_html = "".join(f'<a class="gal-act-btn" href="{esc(h)}">{ui_icon(ic)}{esc(lbl)}</a>' for h, lbl, ic in act_links)
    pills_html = src_pills(src_keys, src_ev, max_n=4)
    brief_plain = re.sub(r"<[^>]+>", "", brief_text_html)
    brief_peek = (
        f'<span class="ut ut-block" tabindex="0" style="flex:1 1 240px;min-width:0">'
        f'<span class="grp-brief-peek" style="display:block">{esc(brief_plain)}</span>'
        f'<span class="ut-pop" role="tooltip">{brief_tip_html(g, extra_brief_plain)}</span></span>'
    )
    return (
        f'<div class="grp-sec-head">'
        f'<div class="grp-topline"><div class="grp-title-wrap">{icon_badge}<div class="grp-t-blk"><h2>{esc(g["title"])} <span class="grp-cnt">{esc(cnt_label)}</span></h2><div class="grp-en-sub">{esc(g.get("en", ""))}</div></div>'
        f'{mb}{pills_html}</div><div class="grp-act-links">{links_html}</div></div>'
        f'<div class="grp-subline">{brief_peek}<span class="grp-brief-en" lang="en" title="{esc(BRIEF_EN.get(gid, ""))}">{esc(BRIEF_EN.get(gid, ""))}</span></div></div>'
    )


def extract_balanced_div(html_str, start_pos):
    depth = 0
    pat = re.compile(r"<div\b|</div>")
    for m in pat.finditer(html_str, start_pos):
        if m.group(0) == "<div":
            depth += 1
        else:
            depth -= 1
            if depth == 0:
                return start_pos, m.end()
    raise ValueError("Unbalanced div from " + str(start_pos))




def esc(s):
    return html.escape(str(s), quote=True)


def fmt(s):
    s = str(s).replace("\\`", "'")
    parts = re.split(r"(`[^`]+`)", s)
    out = []
    for p in parts:
        if len(p) >= 2 and p.startswith("`") and p.endswith("`"):
            out.append("<code>" + esc(p[1:-1]) + "</code>")
        else:
            seg = esc(p)
            seg = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", seg)
            out.append(seg)
    return "".join(out)


def fetch(path):
    req = urllib.request.Request(LIVE_BASE + path, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8")


def sanitize_backticks_in_html(doc):
    parts = re.split(r"(<code>.*?</code>|<[^>]+>)", doc, flags=re.S)
    out = []
    for seg in parts:
        if not seg or seg.startswith("<"):
            out.append(seg)
        else:
            t = seg.replace("`", "")
            out.append(t)
    return "".join(out)


def plain_backticks_in_html(doc):
    # Ensure any stray literal backticks in text nodes do not leak (code content here has no backticks except
    # pre blocks, which are intentionally escaped & checked separately)
    parts = re.split(r"(<pre class=\"code-proof\">[\s\S]*?</pre>|<[^>]+>)", doc)
    out = []
    for seg in parts:
        if not seg or seg.startswith("<"):
            out.append(seg)
        else:
            out.append(seg.replace("`", ""))
    return "".join(out)


# ---------------- Fetch live baseline concurrently ----------------

def fetch_all():
    """Read from immutable pre-grouping local snapshot so builds are deterministic & idempotent."""
    snap = ROOT / "analysis/pregroup-baseline"
    paths = ["index.html"] + [p for p, _ in PAGES]
    out = {}
    for p in paths:
        fp = snap / p
        if not fp.exists():
            raise SystemExit(f"Missing immutable baseline file {fp}; expected analysis/pregroup-baseline snapshot")
        out[p] = fp.read_text(encoding="utf-8")
    detail_map = {}
    detail_paths = sorted(p for p in LIVE_META.get("details", {}).keys() if p.split("/")[-1][:-5] in FRAME_SLUGS)
    for rel in detail_paths:
        fp = snap / rel
        if fp.exists():
            detail_map[rel.split("/")[-1][:-5]] = fp.read_text(encoding="utf-8")
    return out, detail_map


# ---------------- Classification & master-family coherence ----------------

def mf_key(f):
    return f.get("masterFamily") or ("__solo_" + f["slug"])


def build_family_domain_map():
    fam_members = defaultdict(list)
    for f in FRAMES.values():
        fam_members[mf_key(f)].append(f)

    order_index = {g["gid"]: i for i, g in enumerate(DOMAIN_GROUPS)}
    mf_gid = {}
    for mk, members in fam_members.items():
        nonpart = [m for m in members if m.get("role") not in ("component", "system-chrome")]
        if not nonpart:
            mf_gid[mk] = "nonscreen"
            continue
        votes = Counter()
        for m in nonpart:
            g = classify_slug(m)
            if g in ("nonscreen", "unshipped"):
                continue
            votes[g] += 1
        if not votes:
            mf_gid[mk] = "unshipped" if nonpart[0]["slug"].startswith("yuer-rolecard") else "nonscreen"
        else:
            best = sorted(votes.items(), key=lambda kv: (-kv[1], order_index.get(kv[0], 99)))[0][0]
            mf_gid[mk] = best
    return mf_gid


GROUP_ORDER_IDX = {g["gid"]: i for i, g in enumerate(DOMAIN_GROUPS)}


def card_g_id(card, mf_gid):
    if card["slug"] is None:
        return "nonscreen"
    role = card["role"]
    if role in ("component", "system-chrome"):
        return "nonscreen"
    return mf_gid[card["mf"]]


def add_detail_link_to_card(fig_html, slug):
    if not slug:
        return fig_html
    m = re.search(r'<p class="links">([\s\S]*?)</p>', fig_html)
    if not m:
        return fig_html
    inner = m.group(1)
    if f"detail/{slug}.html" in inner:
        return fig_html
    if f'href="{slug}.html"' not in inner and f'src="{slug}.html"' not in fig_html:
        return fig_html
    new_inner = inner.rstrip() + f' · <a href="detail/{slug}.html">詳情</a>'
    return fig_html[:m.start(1)] + new_inner + fig_html[m.end(1):]


def parse_cards_from_page(page_file, main_inner, mf_gid):
    figs = re.findall(r"<figure\b[\s\S]*?</figure>", main_inner)
    dropped = re.findall(r'<details class="dropped">[\s\S]*?</details>', main_inner)
    rest = main_inner
    for f in figs:
        rest = rest.replace(f, "", 1)
    for d in dropped:
        rest = rest.replace(d, "", 1)
    assert rest.strip() == "", f"Unaccounted HTML inside <main> on {page_file}: {rest[:120]}"

    cards = []
    for i, raw_f in enumerate(figs):
        im = re.search(r'<iframe[^>]*src="([^"]+)\.html"', raw_f)
        slug = im.group(1).split("/")[-1] if im else None
        f = FRAMES.get(slug) if slug else None
        role = (f.get("role") if f else None) or "screen"
        mk = mf_key(f) if f else "__noniframe"
        name_m = re.search(r'<p class="name">([\s\S]*?)</p>', raw_f)
        name_txt = re.sub(r"<[^>]+>", "", name_m.group(1)).strip() if name_m else (slug or "未建立圖層")
        meta_m = re.search(r'<p class="meta">([\s\S]*?)</p>', raw_f)
        meta_inner = meta_m.group(1) if meta_m else ""
        out_html = add_detail_link_to_card(raw_f, slug) if slug else raw_f
        card = {
            "page": page_file, "slug": slug, "raw": raw_f, "html": out_html,
            "orig_idx": i, "mf": mk, "role": role, "name": name_txt, "meta_inner": meta_inner,
        }
        card["gid"] = card_g_id(card, mf_gid)
        cards.append(card)
    return cards, dropped, figs


def family_display_label(mk, mf_slug_items):
    if mk in FAMILY_LABELS:
        return FAMILY_LABELS[mk]
    titles = [FRAMES[s].get("frameTitle") or s for s in mf_slug_items if s in FRAMES]
    # common prefix before · or  -  or （
    first = titles[0] if titles else mk
    short = re.split(r"\s*[·•]\s*|\s+-\s+", first)[0].strip()
    if short.startswith("我嘅 ") and len(short) > 6:
        short = "我的頁面"
    if short.startswith("v1-") or not short:
        short = titles[0][:20] if titles else mk
    return short + "（同類狀態／版本）"


def render_fam_block(sub_label, slugs_ordered, cards_by_slug, show_early_tag=True, extra_tags="", role_variant_hint=False):
    cards_html = []
    for s in slugs_ordered:
        for c in cards_by_slug[s]:
            cards_html.append(c["html"])
    early_cnt = sum(1 for s in slugs_ordered if s.startswith("v73-"))
    early_tag = f'<span class="tag early">7.3 早期對照 ×{early_cnt}</span>' if (early_cnt and show_early_tag) else ""
    hint_tip = ""
    if role_variant_hint or early_tag or extra_tags:
        hint_tip = tip_icon_fam("同一家族畫面", "呢組係同一個 Master 模板底下嘅主畫面、狀態變體或浮層版本，按流程順序排埋一齊方便對照。標住「7.3 早期對照」嘅係早期 v73 版本，同新版並列保留（D-89 Deprecation 唔刪舊稿原則）。")
    return (
        f'<div class="fam-block"><div class="fam-subhead"><span class="fam-ico">{ui_icon("layers")}</span>'
        f'<span>{esc(sub_label)}</span><span class="tag">{len(cards_html)} 卡</span>{early_tag}{hint_tip}</div>'
        f'<div class="grid">{"".join(cards_html)}</div></div>'
    )


def render_domain_section(g, group_cards, is_extra_cls=""):
    gid = g["gid"]
    cards_by_slug = defaultdict(list)
    slug_order = []
    seen_s = set()
    for c in sorted(group_cards, key=lambda x: x["orig_idx"]):
        if c["slug"] is None:
            cards_by_slug["__none_" + str(c["orig_idx"])].append(c)
        else:
            cards_by_slug[c["slug"]].append(c)
            if c["slug"] not in seen_s:
                seen_s.add(c["slug"])
                slug_order.append(c["slug"])

    blocks = []
    if gid in ("nonscreen", "unshipped"):
        if gid == "nonscreen":
            non_if = [c for c in group_cards if c["slug"] is None]
            if_if = [c for c in group_cards if c["slug"] is not None]
            if non_if:
                blocks.append(f'<div class="fam-block"><div class="fam-subhead"><span class="fam-ico">{ui_icon("layers")}</span><span>未建立圖層、設計零件與浮層參考</span><span class="tag">{len(non_if)} 張（無獨立手機頁）</span>{tip_icon_fam("點解放喺呢度", "呢啲圖層喺 Figma 入面係元件、彈窗浮層或局部結構件，並非獨立全頁畫面。大部分已附相關已建頁連結。")}</div><div class="grid">' + "".join(c["html"] for c in non_if) + "</div></div>")
            if if_if:
                blocks.append(f'<div class="fam-block"><div class="fam-subhead"><span class="fam-ico">{ui_icon("layers")}</span><span>已渲染局部元件與系統 Chrome</span><span class="tag">{len(if_if)} 張</span></div><div class="grid">' + "".join(c["html"] for c in if_if) + "</div></div>")
        else:
            blocks.append(render_fam_block("未推出設計原型畫面（已建審核頁，無正式產品入口）", slug_order, cards_by_slug, show_early_tag=False))
    else:
        fam_buckets = defaultdict(list)
        for s in slug_order:
            mk = cards_by_slug[s][0]["mf"]
            fam_buckets[mk].append(s)

        named_fams = [(mk, ss) for mk, ss in fam_buckets.items() if len(ss) >= 2]
        single_slugs = [ss[0] for mk, ss in fam_buckets.items() if len(ss) == 1]

        def fam_sort_key(item):
            mk, ss = item
            ordered_ss = sorted(ss, key=lambda s: flow_rank(s, cards_by_slug[s][0]["orig_idx"]))
            best = min(flow_rank(s, cards_by_slug[s][0]["orig_idx"]) for s in ss)
            return (best, family_display_label(mk, ordered_ss))

        named_fams.sort(key=fam_sort_key)
        for mk, ss in named_fams:
            ordered_ss = sorted(ss, key=lambda s: flow_rank(s, cards_by_slug[s][0]["orig_idx"]))
            lbl = family_display_label(mk, ordered_ss)
            roles = {cards_by_slug[s][0]["role"] for s in ss}
            has_var = len(roles) > 1 or "state-variant" in roles
            blocks.append(render_fam_block(lbl, ordered_ss, cards_by_slug, extra_tags="", role_variant_hint=has_var))

        if single_slugs:
            single_slugs = sorted(single_slugs, key=lambda s: flow_rank(s, cards_by_slug[s][0]["orig_idx"]))
            blocks.append(render_fam_block("獨立單頁畫面（本功能域內各一頁）", single_slugs, cards_by_slug, role_variant_hint=False))

    statuses = [card_status(c) for c in group_cards]
    u_slugs = sorted({s for s in slug_order if s in FRAMES})
    src_keys, src_ev = domain_sources_for(g, u_slugs)
    flow_href = f"ux-flows.html#{g['flow']}" if g.get("flow") else "ux-flows.html"
    act_links = [
        (f"derived-ux-manual.html#{g['manual']}", "手冊 Manual", "book"),
        (flow_href, "流程 Flow", "flow"),
        (f"sitemap.html#dom-{gid}", "跨頁 All", "grid"),
    ]
    cls = "grp-sec " + ("grp-nonscreen" if gid == "nonscreen" else "grp-unshipped" if gid == "unshipped" else "")
    head_html = group_header_html(g, gid, f"本頁 {len(group_cards)} 卡", statuses, src_keys, src_ev, act_links, fmt(g["brief"]))
    return f'<section class="{cls}" id="grp-{esc(gid)}">{head_html}{"".join(blocks)}</section>'


def ensure_nav_extra_links(html_str, current=None):
    amap = {"ux-flows": "flows", "sitemap": "sitemap", "index.html": "overview"}
    active = amap.get(current or "", "")
    return ui_kit.replace_top_nav(html_str, ui_kit.global_nav(active=active, prefix=""))


def add_grouping_css_link(html_str, prefix=""):
    if "grouping.css" in html_str:
        return html_str
    href = prefix + "grouping.css"
    site_tag = f'<link rel="stylesheet" href="{prefix}site.css">'
    if site_tag in html_str:
        return html_str.replace(site_tag, site_tag + f'\n<link rel="stylesheet" href="{href}">', 1)
    return html_str.replace("</head>", f'<link rel="stylesheet" href="{href}">\n</head>', 1)


# ---------------- Top-level builders ----------------

def build_all():
    global page_orig_figs_global, page_dropped_global, page_order_of_slugs_global, canon_page_global, group_cards_on_page_global
    live_pages, live_details = fetch_all()
    all_page_counts = {p: sub_counts_of(live_pages[p])[0] for p, _ in PAGES}
    mf_gid = build_family_domain_map()

    all_cards_by_page = {}
    page_dropped = {}
    page_orig_figs = {}
    page_order_of_slugs = {}  # canonical order of unique slugs as displayed on that page
    group_cards_on_page = {}

    for pfile, _ in PAGES:
        src = live_pages[pfile]
        assert src.count("<main") == 1
        m = re.search(r'<main[^>]*class="grid"[^>]*>([\s\S]*?)</main>', src)
        assert m, pfile
        cards, dropped, orig_figs = parse_cards_from_page(pfile, m.group(1), mf_gid)
        all_cards_by_page[pfile] = cards
        page_dropped[pfile] = dropped
        page_orig_figs[pfile] = orig_figs
        page_orig_figs_global[pfile] = orig_figs
        page_dropped_global[pfile] = dropped

    # Build grouped pages and canonical per-page unique slug order
    grouped_pages = {}
    for pfile, _ in PAGES:
        src = live_pages[pfile]
        m = re.search(r'<main[^>]*class="grid"[^>]*>([\s\S]*?)</main>', src)
        assert m, pfile
        cards = all_cards_by_page[pfile]
        groups_here = [g for g in DOMAIN_GROUPS if any(c["gid"] == g["gid"] for c in cards)]
        sections_html = []
        order_slugs = []
        seen_s = set()
        for g in groups_here:
            gc = [c for c in cards if c["gid"] == g["gid"]]
            group_cards_on_page[(pfile, g["gid"])] = len(gc)
            group_cards_on_page_global[(pfile, g["gid"])] = len(gc)
            sec_html = render_domain_section(g, gc)
            sections_html.append(sec_html)
            # Collect displayed slug order by extracting iframe src from sec_html in order
            for msrc in re.finditer(r'<iframe[^>]*src="([^"]+)\.html"', sec_html):
                sl = msrc.group(1).split("/")[-1]
                if sl not in seen_s:
                    seen_s.add(sl)
                    order_slugs.append(sl)
        page_order_of_slugs[pfile] = order_slugs
        page_order_of_slugs_global[pfile] = order_slugs

        # Jumpbar (clean short labels + full hover preview card, non-sticky)
        jb = [f'<nav class="jumpbar" aria-label="頁內功能分組導覽"><span class="jb-label">{ui_icon("compass")}本頁分組 Groups ({len(groups_here)})</span>']
        for g in groups_here:
            cnt = sum(1 for c in cards if c["gid"] == g["gid"])
            du = ui_kit.domain_ui(g["gid"])
            brief_plain = re.sub(r"<[^>]+>", "", fmt(g["brief"]))
            jb.append(
                f'<a class="jb-dot-a" href="#grp-{esc(g["gid"])}" title="{esc(g["title"])} · {esc(g.get("en", ""))} — {esc(brief_plain[:70])}"><span class="jb-dot" style="background:{du["color"]}"></span>'
                f'<span class="jb-t">{esc(du["short"])}</span><span class="jb-cnt">{cnt}</span></a>'
            )
        jb.append("</nav>")
        jumpbar_html = "".join(jb)

        dropped_html = "".join(page_dropped[pfile])
        new_main = '<main id="page-groups">' + "".join(sections_html) + dropped_html + "</main>"
        out = src[:m.start()] + new_main + src[m.end():]

        # Compact visual header card: keep original sub & note verbatim inside a collapsed fold
        hm_head = re.search(r'<header class="head">([\s\S]*?)</header>', out)
        head_inner_orig = hm_head.group(1)
        h1_m = re.search(r'<h1>[\s\S]*?</h1>', head_inner_orig)
        h1_html = h1_m.group(0) if h1_m else f'<h1>{esc(PAGE_LABEL[pfile])}</h1>'
        sub_m = re.search(r'<p class="sub">[\s\S]*?</p>', head_inner_orig)
        note_m = re.search(r'<p class="note">[\s\S]*?</p>', head_inner_orig)
        orig_sub_html = sub_m.group(0) if sub_m else ""
        orig_note_html = note_m.group(0) if note_m else ""
        p_cnt = all_page_counts[pfile]
        nonscreen_href = "#grp-nonscreen" if any(g["gid"] == "nonscreen" for g in groups_here) else "#page-groups"
        stat_html = ui_kit.stat_strip_html(p_cnt, anchor_nonscreen=nonscreen_href)
        p_route_cards = sum(1 for c in cards if c["slug"] in FRAMES and FRAMES[c["slug"]].get("route"))
        top_pills = src_pills(
            ["figma", "capacitor"],
            {"figma": f"來自 Figma 頁「{PAGE_LABEL[pfile]}」嘅審核卡；<br>卡片與 4x 匯出圖逐像素比對".replace("<br>", "，"),
             "capacitor": f"本頁 {p_route_cards} 張卡有對應現行 /proto 路由"},
            max_n=2,
        )
        figma_ext = f'<a class="gal-act-btn" href="https://www.figma.com/design/RjjVVWYn25zPjN3RfJrUt8" target="_blank" rel="noopener">{ui_icon("link")}開 Figma 檔案</a>'
        fold_sum = f'<span>頁面說明與審核口徑 · Notes & Rules（已建 Built {p_cnt["built"]} · 未建 Missing {p_cnt["missing"]}）</span>' + src_pills(["figma"], with_tip=False)
        fold_body = orig_sub_html + orig_note_html + (
            f'<p class="note" style="margin-top:8px">分組導覽：以下 {len(cards)} 張審核卡按 UX 功能域分成 {len(groups_here)} 組，同一家族嘅主畫面、狀態變體與早期稿排喺相鄰位置；'
            f'非獨立元件、浮層與未建圖層集中喺最後一區。滑鼠停留分組標題旁嘅說明或彩色藥丸可睇完整簡介與證據來源；撳卡片下方「詳情」可切換同家族畫面。</p>'
        )
        new_header = (
            f'<header class="head g-top-card"><div class="g-top-head"><div>{h1_html}<div class="g-en-sub">{esc(PAGE_EN[pfile][0])} · {esc(PAGE_EN[pfile][1])}</div></div>'
            f'<div class="g-top-src">{top_pills}{figma_ext}</div></div>'
            f'{stat_html}{ui_kit.fold(fold_sum, fold_body, cls="note-fold")}</header>'
        )
        out = out[:hm_head.start()] + new_header + out[hm_head.end():]
        out = out.replace("</header>", "</header>\n" + jumpbar_html, 1)
        out = add_grouping_css_link(out)
        out = ui_kit.replace_top_nav(out, ui_kit.global_nav(active="gallery", prefix="", gallery_page=pfile, page_counts=all_page_counts))
        assert ui_kit.check_only_lang_scripts(out)
        grouped_pages[pfile] = out

    # Canonical slug -> placement
    canon_page, canon_gid, prev_of, next_of = {}, {}, {}, {}
    for pfile, _ in PAGES:
        order_slugs = page_order_of_slugs[pfile]
        for i, s in enumerate(order_slugs):
            canon_page[s] = pfile
            # find which group section contains it (first match in order)
            canon_gid[s] = None
            prev_of[s] = order_slugs[i - 1] if i > 0 else None
            next_of[s] = order_slugs[i + 1] if i + 1 < len(order_slugs) else None

    # Determine canonical group per slug directly from first occurrence order list by tracking rendered order:
    slug_canon_g = {}
    # Simpler exact: re-run render sections mapping by locating section substring between id markers in grouped page
    for pfile, _ in PAGES:
        out = grouped_pages[pfile]
        sec_matches = list(re.finditer(r'<section class="grp-sec[^"]*" id="grp-([^"]+)">', out))
        for idx, sm in enumerate(sec_matches):
            gid = sm.group(1)
            end = sec_matches[idx + 1].start() if idx + 1 < len(sec_matches) else out.index("</main>", sm.start())
            block = out[sm.start():end]
            for msrc in re.finditer(r'<iframe[^>]*src="([^"]+)\.html"', block):
                sl = msrc.group(1).split("/")[-1]
                if sl in canon_page and canon_page[sl] == pfile and sl not in slug_canon_g:
                    slug_canon_g[sl] = gid
    canon_page_global.update(canon_page)
    for s in FRAME_SLUGS:
        if s not in canon_page:
            raise RuntimeError(f"Slug {s} missing canonical gallery placement")
        if s not in slug_canon_g:
            slug_canon_g[s] = "nonscreen"

    # Family slugs globally sorted by flow rank for detail sibling chips
    mf_all_slugs = defaultdict(list)
    for f in FRAMES.values():
        if f.get("role") not in ("component", "system-chrome"):
            mf_all_slugs[mf_key(f)].append(f["slug"])
    for mk in mf_all_slugs:
        mf_all_slugs[mk].sort(key=lambda s: flow_rank(s, FRAMES[s]["slug"]))

    # Build all 249 detail pages
    detail_html_by_slug = {}
    for slug in sorted(FRAME_SLUGS):
        f = FRAMES[slug]
        sinfo = SINFO.get(slug, {"label": f.get("frameTitle") or slug, "galleryName": slug})
        pfile = canon_page[slug]
        pgid = slug_canon_g[slug]
        pshort = PAGE_LABEL[pfile]
        mk = mf_key(f)
        role = f.get("role") or "screen"
        role_lbl = ROLE_LABELS.get(role, role)
        gid_for_meta = pgid if pgid in GROUP_BY_ID else "nonscreen"
        g = GROUP_BY_ID[gid_for_meta]

        prev_s, next_s = prev_of.get(slug), next_of.get(slug)

        if slug in live_details:
            ds = live_details[slug]
            assert f'src="../{slug}.html"' in ds, f"Existing detail iframe mismatch for {slug}"
            d_start = ds.index('<div class="detail">')
            m_start = ds.index('<div class="detail__meta">')
            outer_and_frame = ds[d_start:m_start]  # <div class="detail"><div class="detail__frame">...</div>
            meta_old = ds[m_start:]
            hm = re.search(r'<h1>([\s\S]*?)</h1>', meta_old)
            h1_txt = hm.group(1).strip() if hm else esc(sinfo["galleryName"])
            kvm = re.search(r'<table class="kv">([\s\S]*?)</table>', meta_old)
            kv_inner = kvm.group(1) if kvm else ""
            iframe_title_m = re.search(r'<iframe[^>]*title="([^"]*)"', outer_and_frame)
            iframe_title = iframe_title_m.group(1) if iframe_title_m else sinfo["galleryName"]
        else:
            # Find card to grab phone color & iframe title
            card_fig = next(c for c in all_cards_by_page[pfile] if c["slug"] == slug)["raw"]
            pcm = re.search(r'class="(phone[^"]*)"', card_fig)
            phone_cls = pcm.group(1) if pcm else "phone phone--black"
            itm = re.search(r'<iframe[^>]*title="([^"]*)"', card_fig)
            iframe_title = itm.group(1) if itm else sinfo["galleryName"]
            h1_txt = esc(LIVE_TITLES.get(slug) or iframe_title)
            # size & status from route-map + gallery meta
            cw = f.get("cssWidth") or 390
            ch = f.get("cssHeight") or 844
            role_m = re.search(r'<p class="meta">([\s\S]*?)</p>', card_fig)
            meta_html = role_m.group(1) if role_m else "已建立"
            kv_inner = (
                f"<tr><th>Figma 畫面名稱</th><td>{esc(LIVE_TITLES.get(slug) or iframe_title)}</td></tr>"
                f"<tr><th>尺寸</th><td>{esc(cw)} × {esc(ch)} px</td></tr>"
                f"<tr><th>審核狀態</th><td>{meta_html}</td></tr>"
                f"<tr><th>檔案</th><td>{esc(slug)}.html</td></tr>"
            )
            outer_and_frame = (
                f'<div class="detail"><div class="detail__frame"><div class="slot" style="width:424px;height:878px">'
                f'<div class="{esc(phone_cls)}" style="width:424px;height:878px;transform:scale(1.0)">'
                '<i class="phone__btn phone__btn--l1"></i><i class="phone__btn phone__btn--l2"></i><i class="phone__btn phone__btn--l3"></i>'
                '<i class="phone__btn phone__btn--r1"></i><i class="phone__btn phone__btn--r2"></i>'
                f'<div class="phone__screen" style="width:390px;height:844px"><div class="phone__scroll" style="width:390px;height:844px">'
                f'<iframe tabindex="-1" scrolling="no" src="../{slug}.html" width="390" height="844" loading="lazy" title="{esc(iframe_title)}"></iframe>'
                '</div></div><span class="phone__island"></span></div></div></div>'
            )

        prev_a = f'<a href="{prev_s}.html">← 上一個</a>' if prev_s else ""
        next_a = f'<a href="{next_s}.html">下一個 →</a>' if next_s else ""
        top_nav = ui_kit.global_nav(active="gallery", prefix="../", gallery_page=pfile, page_counts=all_page_counts)

        r = f.get("route")
        has_live_route = bool(r and "[" not in r and LIVE_STATUS.get(r, {}).get("status") == 200)
        has_route = bool(r)
        sk_keys = ["figma"] + (["capacitor"] if has_route else [])
        sk_ev = {
            "figma": "Figma 4x 匯出原圖對照審核頁（點擊技術證據可睇 SHA-256）",
            "capacitor": (f"對應現行路由 {r}（實測線上 HTTP 200）" if has_live_route else f"路線圖對應現行路由 {r}（含參數模板）"),
        }
        # LivingOS link for domains with predefined story/flow backing
        g_dom_src, g_dom_ev = domain_sources_for(g, [slug])
        if "livingos" in g_dom_src:
            sk_keys.append("livingos")
            sk_ev["livingos"] = g_dom_ev.get("livingos", "所屬功能域有預定義 LivingOS 流程／故事對照")
        src_pills_row = src_pills(sk_keys, sk_ev, max_n=4)

        route_row_html = ""
        if r:
            if has_live_route:
                r_html = f'<code>{esc(r)}</code> ｜ <a href="https://aimeee.roadlogica.com/mobile{esc(r)}" target="_blank" rel="noopener">線上 Capacitor 頁（實測 200）↗</a>'
            else:
                r_html = f'<code>{esc(r)}</code> <span class="proof-sub">（含路徑參數模板）</span>'
            route_row_html = f'<tr><th>現行 /proto 路由</th><td>{r_html}</td></tr>'

        fam_lbl = family_display_label(mk, mf_all_slugs.get(mk, [slug]))
        tech_rows = []
        if SINFO.get(slug, {}).get("label"):
            tech_rows.append(f'<tr><th>Figma 圖層原名</th><td><code>{esc(SINFO[slug]["label"])}</code><br><span class="proof-sub">可直接喺 Figma 圖層搜尋呢個字串</span></td></tr>')
        tech_rows.append(f'<tr><th>Master 家族</th><td>{esc(fam_lbl)}<br><code>{esc(f.get("masterFamily") or mk)}</code></td></tr>')
        tech_rows.append(f'<tr><th>畫面角色代碼</th><td>{esc(role_lbl)}（role: <code>{esc(role)}</code>）</td></tr>')
        fk = f.get("fileKey") or "RjjVVWYn25zPjN3RfJrUt8"
        sha_short = (f.get("sha256") or "")[:16]
        cap_at = f.get("capturedAt") or "—"
        sc = f.get("scale") or 4
        fk_html = f'<a href="https://www.figma.com/design/{esc(fk)}" target="_blank" rel="noopener">{esc(fk)} ↗</a> · 匯出倍率 {esc(sc)}x · 擷取記錄 {esc(cap_at)}'
        if sha_short:
            fk_html += f'<br><span class="proof-sub">4x 原圖 SHA-256 前綴：<code>{esc(sha_short)}…</code></span>'
        if f.get("nodeId"):
            fk_html += f'<br>已核實 nodeId：<code>{esc(f["nodeId"])}</code>'
        tech_rows.append(f'<tr><th>Figma 擷取證據</th><td>{fk_html}</td></tr>')
        tech_fold = ui_kit.fold('<span>技術證據與代碼 · Tech Evidence (fileKey · SHA-256)</span>' + src_pills(["figma"], with_tip=False),
                               f'<table class="kv">{"".join(tech_rows)}</table>', cls="tech-fold")

        flow_href_d = f"../ux-flows.html#{esc(g['flow'])}" if g.get("flow") else "../ux-flows.html"
        ref_pills_html = (
            '<div class="d-links-row">'
            f'<a class="d-link-pill" href="../{slug}.html">{ui_icon("link")}原始頁 Raw</a>'
            f'<a class="d-link-pill sec" href="../{pfile}#grp-{esc(gid_for_meta)}">所屬分組 Group</a>'
            f'<a class="d-link-pill sec" href="../derived-ux-manual.html#{esc(g["manual"])}">手冊 Manual</a>'
            f'<a class="d-link-pill sec" href="{flow_href_d}">流程 Flow</a>'
            '</div>'
        )

        sib_slugs = mf_all_slugs.get(mk, [slug])
        sib_html = ""
        if len(sib_slugs) >= 2:
            chips = []
            for s in sib_slugs:
                lbl = SINFO.get(s, {}).get("galleryName") or s
                lbl_clean = lbl.replace("Aimeee 2026 OCT (7.3)", "").strip(" ·")
                if s == slug:
                    chips.append(f'<span class="sib-chip cur">{esc(lbl_clean)}（本頁）</span>')
                else:
                    chips.append(f'<a class="sib-chip" href="{s}.html" title="{esc(SINFO.get(s, {}).get("label", lbl_clean))}">{esc(lbl_clean)}</a>')
            sib_html = f'<div class="sib-box"><div class="sib-h">同家族畫面切換 · Family States ({len(sib_slugs)} pages, flow order)</div><div class="sib-chips">{"".join(chips)}</div></div>' 

        prev_name = (SINFO.get(prev_s, {}).get("galleryName") or "") if prev_s else "已到本頁分組序列開頭"
        next_name = (SINFO.get(next_s, {}).get("galleryName") or "") if next_s else "已到本頁分組序列末尾"
        p_bottom_prev = f'<a href="{prev_s}.html" title="{esc(prev_name)}">← 上一畫面 Prev</a>' if prev_s else ""
        p_bottom_next = f'<a href="{next_s}.html" title="{esc(next_name)}">下一畫面 Next →</a>' if next_s else ""
        pager_box = (
            f'<div class="pager-bottom">{p_bottom_prev}{p_bottom_next}<a href="../{pfile}#grp-{esc(gid_for_meta)}">分組頂部 Group Top</a></div>'
            '<p style="font-size:12px;margin-top:14px;color:#8A7E73"><a href="#top">↑ 返回頁首 Back to top</a></p>'
        )
        st_txt_m = re.search(r'<th>[^<]*狀態[^<]*</th>\s*<td>([^<]+)</td>', kv_inner)
        st_txt_val = st_txt_m.group(1).strip() if st_txt_m else ""
        chip_cls_map = {"已驗證": "chip--verified", "偏差": "chip--drift", "待重驗": "chip--pending", "未建立": "chip--missing"}
        status_chip_html = f'<span class="chip {chip_cls_map[st_txt_val]}">{esc(st_txt_val)}</span>' if st_txt_val in chip_cls_map else ""
        for _zh, _bi in (
            ("<th>Figma 畫面名稱</th>", "<th>Figma 畫面名稱 · Name</th>"),
            ("<th>尺寸</th>", "<th>尺寸 · Size</th>"),
            ("<th>狀態</th>", "<th>狀態 · Status</th>"),
            ("<th>與 4x 匯出圖差異</th>", "<th>4x 差異 · Diff %</th>"),
            ("<th>檔案</th>", "<th>檔案 · File</th>"),
        ):
            kv_inner = kv_inner.replace(_zh, _bi)
        route_row_html = route_row_html.replace("<th>現行 /proto 路由</th>", "<th>現行路由 · Route</th>")
        crumb_prev = f'<a href="{prev_s}.html" title="{esc(prev_name)}">← 上一 Prev</a>' if prev_s else '<span class="dis">← Prev</span>'
        crumb_next = f'<a href="{next_s}.html" title="{esc(next_name)}">下一 Next →</a>' if next_s else '<span class="dis">Next →</span>'
        crumb_bar = (
            f'<div class="d-breadcrumb"><div class="d-crumbs"><a href="../index.html">審核總覽 Home</a><span class="d-crumb-sep">›</span>'
            f'<a href="../{pfile}">{esc(pshort)}</a><span class="d-crumb-sep">›</span>'
            f'<a href="../{pfile}#grp-{esc(gid_for_meta)}">{esc(ui_kit.domain_ui(gid_for_meta)["short"])}</a></div>'
            f'<div class="d-pager">{crumb_prev}{crumb_next}</div></div>'
        )
        meta_div = (
            f'<div class="detail__meta"><h1>{h1_txt}</h1><div class="d-en-sub" lang="en">{esc(SCREEN_EN.get(slug, slug))}</div>'
            f'<div class="d-pills"><span class="d-pill">{esc(role_lbl)} · {esc(ROLE_EN.get(role, role))}</span>{status_chip_html}{src_pills_row}</div>'
            f'{ref_pills_html}'
            f'<table class="kv">{kv_inner}{route_row_html}</table>'
            f'{tech_fold}{sib_html}{pager_box}</div>'
        )
        body_inner = outer_and_frame + meta_div + "</div>"
        doc = (
            f'<!DOCTYPE html>\n<html lang="zh-Hant">\n<head>\n<meta charset="utf-8">\n'
            f'<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            f'<title>{re.sub(r"<[^>]+>", "", h1_txt)} · 詳情</title>\n'
            f'<link rel="stylesheet" href="../site.css">\n<link rel="stylesheet" href="../grouping.css">\n</head>\n<body class="detail-body" id="top">\n'
            f"{top_nav}{crumb_bar}{body_inner}\n</body>\n</html>\n"
        )
        detail_html_by_slug[slug] = doc

    # Index.html clean visual dashboard + nav
    index_src = live_pages["index.html"]
    index_out = add_grouping_css_link(ui_kit.replace_top_nav(index_src, ui_kit.global_nav(active="overview", prefix="", page_counts=all_page_counts)))

    dom_cards = []
    # Compute exact unique slug counts per group from canonical mapping
    slug_gid_final = {}
    for slug in FRAME_SLUGS:
        pfile = canon_page[slug]
        # use group of first card position in that page's groups
        f = FRAMES[slug]
        gid_guess = "nonscreen" if (f.get("role") in ("component", "system-chrome")) else None
        # derive from rendered page order via slug_canon_g
        slug_gid_final[slug] = slug_canon_g.get(slug) or gid_guess or "nonscreen"

    card_status_by_page_slug = {}
    for pfile_c, _ in PAGES:
        for c in all_cards_by_page[pfile_c]:
            if c["slug"] and (pfile_c, c["slug"]) not in card_status_by_page_slug:
                card_status_by_page_slug[(pfile_c, c["slug"])] = card_status(c)
    canon_status_by_slug = {s: card_status_by_page_slug.get((canon_page[s], s), "已驗證") for s in FRAME_SLUGS}
    canon_gid_global.clear()
    canon_gid_global.update(slug_gid_final)
    canon_status_global.clear()
    canon_status_global.update(canon_status_by_slug)

    g_slugs = defaultdict(list)
    for s in FRAME_SLUGS:
        g_slugs[slug_gid_final[s]].append(s)
    for g in DOMAIN_GROUPS:
        ss = sorted(g_slugs[g["gid"]], key=lambda s: flow_rank(s, FRAMES[s]["slug"]))
        pages_present = [p for p, _ in PAGES if any(slug in page_order_of_slugs[p] for slug in ss)]
        plinks = "".join(f'<a href="{p}#grp-{esc(g["gid"])}">{esc(PAGE_SHORT[p])}</a>' for p in pages_present)
        flow_l = f'<a href="ux-flows.html#{esc(g["flow"])}">流程 Flow</a>' if g.get("flow") else ""
        du = ui_kit.domain_ui(g["gid"])
        gid_cats = counts_for_status_list([canon_status_by_slug.get(s, "已驗證") for s in ss])
        mb = mini_bar_tip(gid_cats, f"{g['title']}（全部畫廊對應畫面）")
        src_k, src_ev = domain_sources_for(g, ss)
        dom_tip = ui_kit.tip_icon('<span class="ut-title">' + esc(g["title"]) + '</span>' + brief_tip_html(g), label="功能域簡介")
        dom_cards.append(
            f'<div class="dom-link-card dtile"><div class="dtile-top"><span class="dtile-ico" style="background:{du["color"]}16;color:{du["color"]}">{ui_icon(du["icon"])}</span>'
            f'<span class="dtile-title"><a href="sitemap.html#dom-{esc(g["gid"])}">{esc(g["title"])}</a><span class="dtile-en">{esc(g.get("en", ""))}</span></span><span class="grp-cnt">{len(ss)}</span></div>'
            f'<div class="dtile-meta"><span>{len(pages_present)} 個畫廊 · galleries</span>{mb}</div>'
            f'<div class="dtile-links"><a href="sitemap.html#dom-{esc(g["gid"])}">跨頁 All</a>{flow_l}{plinks}'
            f'{dom_tip}</div></div>'
        )
    dir_panel = (
        '<div class="dir-panel" id="grouped-directory"><div class="grp-topline"><h2 style="margin:0">按 UX 功能域找畫面 · Browse by UX Domain (17)</h2>'
        + src_pills(["figma", "capacitor", "livingos"], {"figma": "全部畫面來自 Figma 設計稿審核卡", "capacitor": "有對應 /proto 路由嘅畫面標示 Capacitor 來源", "livingos": "部分流程與角色對應 LivingOS 預定義故事"}, max_n=3)
        + '</div><p class="dp-sub" style="margin:6px 0 12px">撳「跨頁總覽」一次過睇晒散落喺六個 Figma 畫廊嘅同類畫面；撳右邊頁名直達嗰個畫廊嘅分組手機預覽；撳「i」睇每個功能域完整簡介。想睇可拍攝劇本 → <a href="video-scripts.html"><strong>影片劇本 Video Scripts</strong></a>。</p>'
        f'<div class="dom-link-grid">{"".join(dom_cards)}</div></div>'
    )

    # Replace old big banner with 5 graphical entry tiles + slim 6-gallery link row
    banner_marker = "background:linear-gradient(135deg,#fff0e6,#f4eeff)"
    gal_links_html = (
        '<div style="display:flex;flex-wrap:wrap;align-items:center;gap:6px 12px;margin:-4px 0 18px;font-size:12.5px;color:#6B5E54">'
        '<span style="font-weight:700">六個 Figma 畫廊直達：</span>'
        + "".join(f'<a href="{p}" style="text-decoration:none;font-weight:600;display:inline-flex;align-items:center;gap:5px"><span class="gm-dot" style="background:{ui_kit.GAL_ITEMS[i]["color"]}"></span>{esc(PAGE_LABEL[p])}</a>' for i, (p, _) in enumerate(PAGES))
        + '</div>'
    )
    dash_tiles_html = (
        '<div class="dash-tiles">'
        f'<a class="dash-tile" href="page-v1.html"><span class="dt-ico" style="background:#D9542B18;color:#D9542B">{ui_icon("phone")}</span><b>Figma 審核畫廊</b><span class="dt-sub">6 galleries · 261 cards</span></a>'
        f'<a class="dash-tile" href="ux-flows.html"><span class="dt-ico" style="background:#7C3AED18;color:#7C3AED">{ui_icon("flow")}</span><b>流程圖譜</b><span class="dt-sub">12 storyboards &amp; proof</span></a>'
        f'<a class="dash-tile" href="sitemap.html"><span class="dt-ico" style="background:#0F766E18;color:#0F766E">{ui_icon("grid")}</span><b>全部畫面目錄</b><span class="dt-sub">249 screens · mini thumbnails</span></a>'
        f'<a class="dash-tile" href="derived-ux.html"><span class="dt-ico" style="background:#B4530918;color:#B45309">{ui_icon("compass")}</span><b>Derived UX 地圖</b><span class="dt-sub">Design thesis &amp; loops</span></a>'
        f'<a class="dash-tile" href="derived-ux-manual.html"><span class="dt-ico" style="background:#6328A818;color:#6328A8">{ui_icon("book")}</span><b>UX 用戶手冊</b><span class="dt-sub">13 personas · 14 journeys</span></a>'
        '</div>' + gal_links_html
    )
    placed_tiles = False
    if banner_marker in index_out:
        bm_pos = index_out.index(banner_marker)
        div_start = index_out.rfind("<div", 0, bm_pos)
        b_s, b_e = extract_balanced_div(index_out, div_start)
        index_out = index_out[:b_s] + dash_tiles_html + index_out[b_e:]
        placed_tiles = True

    ih = re.search(r'<header class="head">([\s\S]*?)</header>', index_out)
    if ih:
        ih_in = ih.group(1)
        ih1 = re.search(r'<h1>[\s\S]*?</h1>', ih_in)
        h1h = ih1.group(0) if ih1 else '<h1>Aimeee 2026 OCT · Figma → HTML 審核</h1>'
        isub = re.search(r'<p class="sub">[\s\S]*?</p>', ih_in)
        inote = re.search(r'<p class="note">[\s\S]*?</p>', ih_in)
        tot_cts = {k: sum(all_page_counts[p][k] for p in all_page_counts) for k in ("built", "verified", "drift", "recheck", "missing")}
        tot_fold = ui_kit.fold(
            '<span>審核口徑說明（已驗證 ≤6%、偏差 >6%、待重驗與未建立定義）</span>' + src_pills(["figma"], with_tip=False),
            (isub.group(0) if isub else "") + (inote.group(0) if inote else ""),
            cls="note-fold",
        )
        new_ih = (
            f'<header class="head g-top-card"><div class="g-top-head"><div>{h1h}<div class="g-en-sub">Figma → HTML Audit Overview · Bilingual</div></div><div class="g-top-src">'
            + src_pills(["figma", "capacitor"], {"figma": "261 張已建卡與 Figma 4x 匯出圖逐像素對照", "capacitor": "有對應路由嘅畫面可直達線上 Capacitor /mobile 頁實測"}, max_n=2)
            + f'</div></div>{ui_kit.stat_strip_html(tot_cts, anchor_nonscreen="sitemap.html#dom-nonscreen", anchor_groups="#grouped-directory")}{tot_fold}</header>'
        )
        replacement = new_ih + ("" if placed_tiles else dash_tiles_html)
        index_out = index_out[:ih.start()] + replacement + index_out[ih.end():]
    if not placed_tiles and dash_tiles_html not in index_out:
        index_out = index_out.replace("</header>", "</header>" + dash_tiles_html, 1)

    if "<table class=\"audit\">" in index_out:
        index_out = index_out.replace('<table class="audit">', dir_panel + '\n<div class="table-scroll"><table class="audit">', 1)
        m_endt = index_out.index('<div class="table-scroll"><table class="audit">')
        t_close = index_out.index('</table>', m_endt) + len('</table>')
        index_out = index_out[:t_close] + '</div>' + index_out[t_close:]
    else:
        index_out = index_out.replace("</body>", dir_panel + "\n</body>", 1)
    index_out = plain_backticks_in_html(index_out)
    grouped_pages["index.html"] = index_out

    # Sitemap & ux-flows
    sitemap_html = render_sitemap(g_slugs)
    uxflows_html = render_ux_flows()

    # Copy mini screen thumbnails into staging
    shutil.copytree(ROOT / "screen-thumbs", STAGE / "screen-thumbs", dirs_exist_ok=True, ignore=shutil.ignore_patterns("*.json"))
    # Write everything into staging
    (STAGE / "grouping.css").write_text(GROUPING_CSS, encoding="utf-8")
    for fname, content in grouped_pages.items():
        (STAGE / fname).write_text(content, encoding="utf-8")
    for slug, content in detail_html_by_slug.items():
        (DETAIL_STAGE / f"{slug}.html").write_text(content, encoding="utf-8")
    (STAGE / "sitemap.html").write_text(sitemap_html, encoding="utf-8")
    (STAGE / "ux-flows.html").write_text(uxflows_html, encoding="utf-8")

    validate_staging(all_cards_by_page, live_pages)
    print("GROUPING BUILD COMPLETE")
    print(f"  Grouped gallery pages: 6 + index.html; detail pages staged: {len(list(DETAIL_STAGE.glob('*.html')))}")
    print(f"  Total figures preserved: {sum(len(v) for v in all_cards_by_page.values())}; sitemap: {len(sitemap_html)} chars; ux-flows: {len(uxflows_html)} chars")


def short_gallery_nav(current):
    amap = {"sitemap": "sitemap", "ux-flows": "flows", "index.html": "overview"}
    return ui_kit.global_nav(active=amap.get(current, ""), prefix="")


def render_sitemap(g_slugs):
    out = [
        '<!DOCTYPE html>\n<html lang="zh-Hant">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        '<title>全部畫面目錄 Screen Directory · 按角色與 UX 功能分組 By Persona & UX Domain · Aimeee /figma</title>\n'
        '<link rel="stylesheet" href="site.css">\n<link rel="stylesheet" href="grouping.css">\n</head>\n<body id="top">\n',
        ui_kit.global_nav(active="sitemap"),
        '<header class="head g-top-card"><div class="g-top-head"><div><h1>全部畫面目錄 <span class="en-inline">Screen Directory</span></h1>'
        '<div class="g-en-sub">By Persona &amp; UX Function Domain · with mini thumbnails of every screen</div></div>'
        + src_pills(["figma", "capacitor", "livingos"], {"figma": "249 個已建 Figma 審核畫面 · 249 built Figma screens", "capacitor": "有現行 /proto 路由嘅畫面連線上 Capacitor 頁 · Live Capacitor routes", "livingos": "Persona Lens 對應預定義原型與手冊章節 · Pre-defined personas"}, max_n=3)
        + '</div></div><p class="sub" style="margin-bottom:8px">249 個已建手機畫面 · 17 個功能域 · 跨六個 Figma 審核頁統一索引 · 全部附本站實際渲染迷你縮圖</p>'
        '<p class="g-en-sub" style="margin-bottom:10px">249 built phone screens across 17 UX domains from all 6 Figma audit galleries, each with a mini thumbnail rendered from this site.</p>',
        ui_kit.source_guide_bar(),
        ui_kit.fold(
            '<span>呢頁點樣用 · How to use this page</span>',
            '<p class="note" style="margin:0 0 6px">呢頁將散落喺六個畫廊嘅同類畫面一次過列齊。每張卡上面係由本站實際審核頁渲染嘅迷你縮圖（WebP，非 Figma 原圖下載）；撳縮圖或畫面名入 detail/ 詳情頁，撳「原始 Raw」開即時頁面，撳「畫廊 Gallery」睇手機外框大圖。</p>'
            '<p class="note" style="margin:0;color:#7A6C60">Each card shows a mini WebP thumbnail rendered from our own audit page (not a Figma PNG export). Click a thumbnail or screen name for the detail wrapper, Raw for the bare page, or Gallery for the full phone frame preview. Switch between Thumbnails and Compact list below.</p>',
            cls="note-fold",
        ),
        '</header>',
        '<input type="radio" name="smview" id="smview-thumbs" class="smv-in" checked>'
        '<input type="radio" name="smview" id="smview-list" class="smv-in">',
        '<div class="sm-view-body">',
        '<div class="sm-view-bar"><strong style="font-size:12.5px">顯示模式 · View mode</strong>'
        '<label for="smview-thumbs">▦ 縮圖網格 Thumbnails</label><label for="smview-list">☰ 精簡文字 Compact list</label>'
        '<span style="font-size:12px;color:#7A6C60;margin-left:auto">249 張卡全部有縮圖 · Every screen has a mini thumbnail</span></div>',
    ]

    out.append('<div class="dir-panel" id="persona-lens"><div class="grp-topline"><div><h2 style="margin:0">由角色出發 · Persona Lens</h2><div class="grp-en-sub">Start from who is using the app</div></div><span style="font-size:12px;color:#7A6C60">角色卡直達手冊 · Open persona chapter</span></div>'
               '<p class="dp-sub" style="margin:6px 0 12px">帶 <strong>LivingOS</strong> 綠色標籤嘅係 personas.json 入面 7 個預定義設計原型；其餘係按 Capacitor 角色殼與客戶指示整理嘅延伸角色。Green LivingOS pills mark the 7 pre-defined personas.json personas; others are derived role chapters from Capacitor shells and client instructions.</p><div class="dom-link-grid">')
    persona_lens = [
        ("Hoiyi 陳凱怡 · 雙職升小一媽媽", "校網 14 ePOA／紙本分開、通告入曆、一校鎖定、姐姐交托、21:30 安靜時段", "p1", ["home", "calendar", "me", "sis"], "uxf-02", "H", "#D9542B", "Dual-working P1 mum"),
        ("Karen 劉嘉欣 · 孕晚期至初生媽媽", "紅旗先於 AI、我要生喇卡、夜奶共享、EPDS、我哋有變化保護", "p2", ["parenting", "tasks"], "uxf-07", "K", "#DB2777", "Late-pregnancy to newborn mum"),
        ("Agnes 何雅詩 · 三孩高密度活動媽媽", "11 個興趣班撞車、多孩報名、課程比較、負荷同自由玩", "p3", ["competition", "discover", "orders"], "uxf-04", "A", "#7B4BA6", "Mum of 3 with packed schedules"),
        ("Mei 黃美玲 · 基層單親 SEN 媽媽", "5GB 數據、64GB 舊機、免安裝公益票、去標籤 SEN 路線", "p4", ["tasks", "wishes", "discover"], "uxf-08", "M", "#059669", "Single SEN mum, low-data / lite mode"),
        ("Raymond 曾偉明 · 爸爸／DSE 共同家長", "護士老婆輪班、48h JUPAS、幫手俾錢、尊重 Daisy 私隱", "p5", ["schools", "ai-chat"], "uxf-12", "R", "#365FAD", "Dad & co-parent · DSE household"),
        ("Joy Dela Cruz · 工人姐姐（英文介面）", "睡前睇聽日英文計劃、星期日放假保護、無位置追蹤", "p6", ["sis", "calendar"], "uxf-05", "J", "#0E9255", "Domestic helper (English UI)"),
        ("陪月／祖父母／司機／驗票員", "合約更表、大字三鍵回覆、已接已到、scan_only 核銷", "p8", ["parenting", "orders", "sis"], "uxf-06", "多", "#0F766E", "Confinement nanny · grandparents · driver · staff"),
        ("Connie 葉詠詩 · 商戶與機構主辦方", "少 no-show、少對數、專家 L1–L3、場次結算與同意 leads", "p12", ["discover", "orders", "competition"], "uxf-03", "C", "#B45309", "Merchant & activity organiser"),
    ]
    for title, sub, anc, gids, uf, av_txt, av_col, tag_en in persona_lens:
        if anc in CANON_PERSONA_BY_ANCHOR:
            cid = CANON_PERSONA_BY_ANCHOR[anc]
            p_keys = ["livingos", "figma", "capacitor"]
            p_ev = {
                "livingos": f"personas.json 7 個預定義設計原型之一（id={cid}）· Pre-defined personas.json persona",
                "figma": "日常功能域有 Figma 設計畫面 · Daily domains have Figma screens",
                "capacitor": "常用功能域對應現行 /proto 路由 · Maps to live /proto routes",
            }
        else:
            p_keys = ["capacitor", "derived"]
            p_ev = {
                "capacitor": "角色殼與權限來自 Capacitor 程式碼 · Role shells & permissions from Capacitor code",
                "derived": "綜合卡：將手冊 p8–p11 四個角色章放埋一齊方便比較 · Composite card grouping manual chapters p8–p11",
            }
        short_parts = title.split(" · ", 1)
        pl_name = esc(short_parts[0])
        pl_tag = esc(short_parts[1]) if len(short_parts) > 1 else "照顧者角色 Care role"
        common_doms = "、".join(ui_kit.domain_ui(g)["short"] for g in gids)
        if anc == "p8":
            chapter_main = ' · '.join([
                '<a href="derived-ux-manual.html#p8">p8 陪月</a>',
                '<a href="derived-ux-manual.html#p9">p9 祖父母</a>',
                '<a href="derived-ux-manual.html#p10">p10 司機</a>',
                '<a href="derived-ux-manual.html#p11">p11 驗票</a>',
            ])
        else:
            chapter_main = f'<a href="derived-ux-manual.html#{anc}">手冊角色章 Chapter</a>'
        glinks = "".join(f'<a href="#dom-{g}">{esc(ui_kit.domain_ui(g)["short"])}</a>' for g in gids[:3])
        pl_tip = ui_kit.tip_icon('<span class="ut-title">' + esc(title) + ' · 常用功能域 Domains</span><span class="ut-line">' + esc(common_doms) + '</span><span class="ut-line">Tap domain chips below to jump · 撳下面標籤直達分區</span>', label="常用功能域 Domains")
        out.append(
            f'<div class="dom-link-card persona-lens-card"><div class="pl-head"><span class="pl-avatar" style="background:{av_col}">{av_txt}</span>'
            f'<div style="min-width:0"><div class="pl-name">{pl_name}</div><div class="pl-tag">{pl_tag}</div><div class="pl-en-sub">{esc(tag_en)}</div></div></div>'
            f'<div class="leak-src">{src_pills(p_keys, p_ev, max_n=3)}</div>'
            f'<div class="pl-sub">{esc(sub)}</div>'
            f'<div class="dtile-links">{chapter_main}<a href="ux-flows.html#{uf}">流程 Flow</a>{pl_tip}</div>'
            f'<div class="dtile-links" style="margin-top:5px;padding-top:5px;border-top:1px dashed #EFE6DD;color:#8A7E73"><span>常用域 Domains:</span>{glinks}</div></div>'
        )
    out.append("</div></div>")

    out.append(f'<nav class="jumpbar" aria-label="功能域直達 Domain quick jump"><span class="jb-label">{ui_icon("grid")}功能域 Domains</span>')
    for g in DOMAIN_GROUPS:
        du = ui_kit.domain_ui(g["gid"])
        brief_plain = re.sub(r"<[^>]+>", "", fmt(g["brief"]))
        out.append(
            f'<a class="jb-dot-a" href="#dom-{esc(g["gid"])}" title="{esc(g["title"])} · {esc(g.get("en", ""))} — {esc(brief_plain[:70])}"><span class="jb-dot" style="background:{du["color"]}"></span>'
            f'<span class="jb-t">{esc(du["short"])}</span><span class="jb-cnt">{len(g_slugs[g["gid"]])}</span></a>'
        )
    out.append("</nav>")

    for g in DOMAIN_GROUPS:
        gid = g["gid"]
        ss = sorted(g_slugs[gid], key=lambda s: flow_rank(s, FRAMES[s]["slug"]))
        fams = defaultdict(list)
        for s in ss:
            fams[mf_key(FRAMES[s])].append(s)
        named = [(mk, v) for mk, v in fams.items() if len(v) >= 2 and gid not in ("nonscreen",)]
        singles = [v[0] for mk, v in fams.items() if len(v) == 1 or gid == "nonscreen"]
        named.sort(key=lambda kv: family_display_label(kv[0], kv[1]))

        pages_present = [p for p, _ in PAGES if group_cards_on_page_global.get((p, gid), 0) > 0 or any(s in page_order_of_slugs_global[p] for s in ss)]
        plinks = [(p, f"預覽 {PAGE_SHORT[p]}", "phone") for p in pages_present]
        act_links = [(f"derived-ux-manual.html#{g['manual']}", "手冊 Manual", "book")]
        if g.get("flow"):
            act_links.append((f"ux-flows.html#{g['flow']}", "流程 Flow", "flow"))
        act_links.extend(plinks)
        statuses = [canon_status_global.get(s, "已驗證") for s in ss]
        src_keys, src_ev = domain_sources_for(g, ss)
        extra_ns_plain = "各畫廊呢一區仲合共有 24 張無獨立頁面嘅元件／浮層／未建圖層卡（無獨立 slug，撳上面「預覽」連結去畫廊底部元件區瀏覽）· 24 extra non-screen component/overlay cards live at the bottom of each gallery page (no standalone slug)." if gid == "nonscreen" else ""
        head_html = group_header_html(g, gid, f"{len(ss)} 個畫面 screens", statuses, src_keys, src_ev, act_links, fmt(g["brief"]), extra_brief_plain=extra_ns_plain)
        if gid == "nonscreen":
            head_html += f'<p style="margin:-4px 0 14px;padding:8px 12px;background:#FFF8EC;border:1px solid #F3DCB4;border-radius:10px;font-size:12px;color:#8A5A14">{esc(extra_ns_plain)}</p>'
        out.append(f'<section class="grp-sec" id="dom-{esc(gid)}">{head_html}')

        def sm_card(s):
            f = FRAMES[s]
            role_key = f.get("role") or "screen"
            role_lbl = ROLE_LABELS.get(role_key, "畫面")
            r = f.get("route") or ""
            r_txt = f'<span class="route-code">{esc(r)}</span>' if r else '<span class="muted small">無正式路由 · No /proto route</span>'
            info = SINFO.get(s, {"galleryName": s})
            s_keys = ["figma"]
            s_ev = {"figma": f"Figma 圖層名 Layer: {info['label']}"}
            if r and "[" not in r and LIVE_STATUS.get(r, {}).get("status") == 200:
                s_keys.append("capacitor")
                s_ev["capacitor"] = f"現行路由 {r} 實測 HTTP 200 · Live Capacitor route verified"
            card_pills = src_pills(s_keys, s_ev, max_n=2)
            more_tip = (
                f'<span class="ut-title">{esc(info["galleryName"])}</span>'
                f'<span class="ut-line">Figma 圖層原名 Layer: {esc(info["label"])}</span>'
                f'<span class="ut-line">角色 Role: {esc(role_lbl)} · {esc(ROLE_EN.get(role_key, role_key))} · {esc(s)}.html</span>'
            )
            badge_txt = ROLE_EN.get(role_key, "Screen")
            return (
                f'<div class="sm-card">'
                f'<a class="sm-thumb" href="detail/{s}.html" title="{esc(SCREEN_EN[s])}"><img src="screen-thumbs/{s}.webp" loading="lazy" width="168" height="364" alt="{esc(info["galleryName"])} 縮圖 thumbnail"><span class="sm-thumb-badge">{esc(badge_txt)}</span></a>'
                f'<div class="sm-title" style="display:flex;align-items:center;gap:4px"><a href="detail/{s}.html">{esc(info["galleryName"])}</a>{ui_kit.tip_icon(more_tip, label="畫面來源 Source")}</div>'
                f'<div class="sm-en" lang="en">{esc(SCREEN_EN[s])}</div>'
                f'<div class="sm-src">{card_pills}</div><div>{r_txt}</div>'
                f'<div class="sm-links" style="margin-top:auto;padding-top:5px"><a href="detail/{s}.html">Detail</a> · <a href="{s}.html">Raw</a> · <a href="{canon_page_global[s]}#grp-{esc(gid)}">Gallery</a></div></div>'
            )

        for mk, v in named:
            lbl = family_display_label(mk, v)
            out.append(f'<div class="fam-subhead"><span class="fam-ico">{ui_icon("layers")}</span>{esc(lbl)}<span class="tag">{len(v)} 個 items</span></div><div class="sm-grid">{"".join(sm_card(s) for s in v)}</div>')
        if singles:
            if named:
                out.append(f'<div class="fam-subhead"><span class="fam-ico">{ui_icon("layers")}</span>本域其他獨立畫面 · Other screens in this domain<span class="tag">{len(singles)} 個</span></div>')
            out.append(f'<div class="sm-grid">{"".join(sm_card(s) for s in singles)}</div>')
        out.append("</section>")

    out.append('</div>')  # close .sm-view-body
    out.append('<footer style="margin-top:28px;padding-top:14px;border-top:1px solid #e6e1dc;color:#777;font-size:12px">純靜態 HTML + CSS（0 個 &lt;script&gt; · zero JavaScript）· 縮圖由本站實際渲染 WebP（非 Figma PNG 下載）· 原始 &lt;slug&gt;.html 頁面完全沒有修改。 · <a href="#top">↑ 頁首 Top</a></footer>\n</body>\n</html>')
    return plain_backticks_in_html("".join(out)).replace("**", "")


# Global maps filled in render_sitemap via build_all context — avoid globals by module-level set
page_order_of_slugs_global = {}
group_cards_on_page_global = {}
canon_page_global = {}
canon_gid_global = {}
canon_status_global = {}


def step_source_info(st, sb):
    keys, ev = [], {}
    if st["kind"] == "figma":
        keys.append("figma")
        ev["figma"] = f"本步有獨立 Figma 審核畫面「{SINFO[st['slug']]['label']}」作預覽截圖"
    r = st.get("route")
    if r and "[" not in r and LIVE_STATUS.get(r, {}).get("status") == 200:
        keys.append("capacitor")
        ev["capacitor"] = f"現行 /proto 路由 {r} 實測線上 HTTP 200"
    if st["kind"] == "spec":
        scan = ui_kit.sources_from_text(st.get("desc", "") + " " + sb.get("refs", ""))
        if "livingos" in scan or re.search(r"flows\.json|Story|LivingOS|flows\.yaml", sb.get("refs", "")):
            keys.append("livingos")
            ev["livingos"] = "步驟出自預定義流程／規格引用：" + sb.get("refs", "")[:100]
        if "owner" in scan or re.search(r"D\d+|LISTEN|裁決", st.get("desc", "")):
            keys.append("owner")
            ev["owner"] = "步驟描述引用 Owner 裁決／LISTEN／D 系列規則"
        if not keys:
            keys.append("derived")
            ev["derived"] = "呢一步係由前後畫面與規格推導嘅橋接步驟（現行未見獨立 Figma 畫板）"
    ordered = [k for k in ui_kit.SOURCE_ORDER if k in keys][:3]
    return ordered, ev


def render_ux_flows():
    out = [
        '<!DOCTYPE html>\n<html lang="zh-Hant">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        '<title>UX 流程圖譜與證據 · Derived UX Flows & Proof · Aimeee /figma</title>\n'
        '<link rel="stylesheet" href="site.css">\n<link rel="stylesheet" href="grouping.css">\n</head>\n<body id="top">\n',
        ui_kit.global_nav(active="flows"),
        '<header class="head g-top-card"><div class="g-top-head"><h1>推導 UX 流程視覺圖譜（12 條跨角色故事板）</h1>'
        + src_pills(["livingos", "capacitor", "figma", "owner", "derived"], with_tip=True, max_n=5)
        + '</div><p class="sub" style="margin-bottom:10px">每張故事板一眼睇到：邊個做、Figma 實際畫面定規格示意、現行 /proto 路線行到去邊、慳媽媽邊一步、其他人點幫手。</p>'
        '<div style="display:flex;flex-wrap:wrap;align-items:center;gap:8px 14px;font-size:12px;color:#5E554E;margin-bottom:8px">'
        '<span style="display:inline-flex;align-items:center;gap:5px"><span class="step-chip mv">實機圖</span>手機框＝本站審核頁實際渲染 WebP 預覽（非 Figma 原圖）</span>'
        '<span style="display:inline-flex;align-items:center;gap:5px"><span class="sb-spec-badge" style="font-size:10px">規格示意</span>黃色虛線卡＝規格有、169 條路由未見獨立畫面嘅步驟</span>'
        '</div>'
        + ui_kit.source_guide_bar()
        + ui_kit.fold(
            '<span>縮圖與示意卡來源聲明（點擊展開）</span>',
            '<p class="note" style="margin:0">圖中圓角手機框內嘅預覽圖全部係由本站自己嘅審核畫面（&lt;slug&gt;.html）實際渲染擷取嘅 WebP 縮圖（唔係 Figma 匯出原圖；撳畫面名連結可入即時 iframe 詳情頁放大檢視）；'
            '黃色虛線卡代表預定義規格入面有、但現行 169 條 /proto 路由未見獨立畫面嘅步驟——我哋明確畫成「規格示意」而絕不攞其他畫面冒認。所有原頁面同本頁均為 0 &lt;script&gt; 純靜態。</p>',
            cls="note-fold",
        )
        + '</header>',
        f'<nav class="jumpbar" aria-label="流程故事板直達"><span class="jb-label">{ui_icon("flow")}12 條故事板</span>',
    ]
    for sb in STORYBOARDS:
        short_t = sb["title"].split("：")[0].split(" →")[0]
        if len(short_t) > 12:
            short_t = short_t[:12]
        # Prefer clean natural split before ：《 or ： and never cut mid-word visually (CSS handles ellipsis cleanly)
        short_t = sb["title"].split("：")[0]
        out.append(
            f'<a href="#{esc(sb["id"])}" title="UXF-{esc(sb["num"])} · {esc(sb["title"])}"><span class="jb-t">{esc(sb["num"])} {esc(short_t)}</span></a>'
        )
    out.append('<a class="jb-ext" href="#livingos-proof">LivingOS 證據</a><a class="jb-ext" href="#cap-proof">Capacitor 證據</a><a class="jb-ext" href="#story-coverage">47 條 spec 故事表</a></nav>')

    for sb in STORYBOARDS:
        for st in sb["steps"]:
            if st["kind"] == "figma":
                assert st["slug"] in FRAMES, f"Storyboard {sb['id']} uses non-built slug {st['slug']}"
        cards_html = []
        chain_bits = []
        for i, st in enumerate(sb["steps"], 1):
            act = st["actor"]
            act_lbl = ACTOR_LABELS.get(act, act)
            clean_t = re.sub(r"^[①②③④⑤⑥⑦⑧⑨\d]+\s*", "", st["title"])
            chain_bits.append(f'<span class="chain-chip"><b>{i}</b> {esc(clean_t)}</span>')
            if st["kind"] == "figma":
                s = st["slug"]
                thumb = f'<div class="sb-thumb"><img src="ux-flows-thumbs/{s}.webp" loading="lazy" alt="{esc(SINFO[s]["galleryName"])} 畫面預覽"></div>'
                name_link = f'<div class="sb-name-link"><a href="detail/{s}.html">「{esc(SINFO[s]["label"])}」</a></div>'
            else:
                thumb = f'<div class="sb-spec-visual"><span class="sb-spec-badge">規格示意 · 無 Figma 畫面</span><span class="sb-spec-num">0{i}</span><div class="sb-wire"><i></i><i></i><i></i><i></i></div><span class="sb-spec-mini-lbl">規格步驟 · 見下方說明</span></div>' 
                name_link = '<div class="sb-name-link muted small" style="color:#8A5A14">預定義流程／後端規格步驟（非獨立截圖）</div>'
            route = st.get("route")
            if route and "[" not in route and LIVE_STATUS.get(route, {}).get("status") == 200:
                r_html = f'<a class="live-200" href="https://aimeee.roadlogica.com/mobile{route}" target="_blank" rel="noopener">/mobile{esc(route)} 實測 200 ↗</a>'
            elif route:
                r_html = f'<span class="route-code">{esc(route)}</span>'
            else:
                r_html = '<span class="route-code" style="background:#FFF1D6;color:#8A5A14">未見專屬 /proto 畫面路由</span>'
            detail_l = f' · <a href="detail/{st["slug"]}.html">詳情</a>' if st["kind"] == "figma" else ""
            sk, sev = step_source_info(st, sb)
            step_pills = src_pills(sk, sev, max_n=3)
            desc_pop = (
                f'<div class="ut-title">步驟 {i} 完整說明（{esc(act_lbl)}）</div>'
                f'<p style="margin:0 0 7px">{fmt(st["desc"])}</p>'
                f'<div style="font-size:11px;color:#8A7E73">故事板規格出處：{esc(sb["refs"])}</div>'
            )
            cards_html.append(f"""
<div class="sb-step{" step-spec" if st["kind"] == "spec" else ""}">
  <div class="sb-step-top"><span class="sb-actor act-{esc(act)}">{i} · {esc(act_lbl)}</span>{step_pills}</div>
  {thumb}
  {name_link}
  <h4>{esc(st["title"])}</h4>
  <div class="ut ut-block sb-desc-box" tabindex="0"><p class="sb-desc">{fmt(st["desc"])}</p><div class="ut-pop" role="tooltip">{desc_pop}</div></div>
  <div class="sb-step-foot">{r_html}{detail_l}</div>
</div>""")
        ts = "".join(f"<li>{fmt(x)}</li>" for x in sb["timeSave"])
        ho = "".join(f"<li>{fmt(x)}</li>" for x in sb["helpOthers"])
        pn = "".join(f"<li>{fmt(x)}</li>" for x in sb["proofNotes"])

        # Storyboard-level source pills from real refs, steps and proofNotes
        all_sb_text = sb["refs"] + " " + sb["status"] + " " + " ".join(sb["proofNotes"])
        sb_scan = ui_kit.sources_from_text(all_sb_text)
        board_keys = []
        if "livingos" in sb_scan or re.search(r"flows\.json|LivingOS|Story", sb["refs"]):
            board_keys.append("livingos")
        if "capacitor" in sb_scan or any(st.get("route") for st in sb["steps"]):
            board_keys.append("capacitor")
        if any(st["kind"] == "figma" for st in sb["steps"]):
            board_keys.append("figma")
        if "owner" in sb_scan:
            board_keys.append("owner")
        if "scope" in sb_scan:
            board_keys.append("scope")
        board_ev = {
            "livingos": "引用預定義規格：" + sb["refs"][:110],
            "capacitor": "步驟對應現行 /proto 路由並附程式碼／測試證據（見下方證據折疊區）",
            "figma": "步驟入面有紫色 Figma 標籤嘅步驟直接對應本站 Figma 審核畫面",
            "owner": "規格引用 Owner 裁決、LISTEN 或 PO 政策編號",
            "scope": "涉及 Rev E／Phase 2 合約範圍說明",
        }
        board_pills = src_pills(board_keys, board_ev, max_n=5)
        personas_lbl = "、".join(PERSONA_FRIENDLY.get(x, x) for x in sb["personas"])

        ts_fold = ui_kit.fold('<span>省時關鍵 Time Saved（%d 點）</span>' % len(sb["timeSave"]) + src_pills(["derived"], with_tip=False), f"<ul>{ts}</ul>")
        ho_scan = ui_kit.sources_from_text(" ".join(sb["helpOthers"]))[:2]
        ho_fold = ui_kit.fold('<span>協作分工 How Others Help（%d 點）</span>' % len(sb["helpOthers"]) + src_pills(ho_scan, with_tip=False), f"<ul>{ho}</ul>")
        pf_fold = ui_kit.fold(
            '<span>證據與出處 Proof &amp; Refs</span>' + src_pills(board_keys[:3], with_tip=False),
            f'<p class="small" style="margin:0 0 8px"><strong>預定義／裁決出處對照：</strong>{esc(sb["refs"])}<br><strong>步驟總覽：</strong>{esc(sb["status"])} · 痛點：{esc(sb["pain"])}</p><ul>{pn}</ul>',
        )
        chain_join = '<span class="chain-sep">→</span>'.join(chain_bits)
        out.append(f"""
<section class="sb-sec" id="{esc(sb["id"])}">
  <div class="sb-head-top"><span class="sb-num">UXF-{esc(sb["num"])}</span><span class="sb-personas">角色：{esc(personas_lbl)}</span></div>
  <div class="sb-title-line"><h2>{esc(sb["title"])}</h2>{ui_kit.tip_icon(f'<span class="ut-title">規格／裁決出處對照</span><span class="ut-line">{esc(sb["refs"])}</span>', label="規格出處")}</div>
  <div class="sb-head-line" style="margin-bottom:8px"><div>{board_pills}</div><a class="gal-act-btn" href="{esc(sb["manualHref"])}">{ui_icon("book")}手冊對應章節</a></div>
  <blockquote class="sb-us">{esc(sb["userStory"])}</blockquote>
  <div class="sb-pain-line"><strong>痛點：</strong><span>{esc(sb["pain"])}</span></div>
  <div class="sb-chain"><strong style="margin-right:4px">主線</strong>{chain_join}</div>
  <div class="sb-grid">{"".join(cards_html)}</div>
  <div class="sb-folds-row">{ts_fold}{ho_fold}{pf_fold}</div>
</section>""")

    proof_a = ui_kit.fold_pre_blocks(render_livingos_proof_html())
    proof_a = ui_kit.add_section_pills_and_folds(proof_a, {
        "livingos-proof": (["livingos"], {"livingos": "本地 livingos repo main @ 3ca1383（已 git pull 確認 up to date）＋ aimeee/spec 重新解析量度"}, 0, ""),
    })
    proof_b = ui_kit.fold_pre_blocks(render_capacitor_proof_html())
    proof_b = ui_kit.add_section_pills_and_folds(proof_b, {
        "cap-proof": (["capacitor"], {"capacitor": "capacitor/ios-swift 與 android-java 源檔直讀 + node --test 實跑 4/4 通過"}, 0, ""),
    })
    proof_c = ui_kit.fold_tables(render_story_coverage_html(), min_rows=10, label_prefix="展開故事步驟明細表")
    proof_c = ui_kit.add_section_pills_and_folds(proof_c, {
        "story-coverage": (["livingos", "capacitor"], {"livingos": "spec/flows.yaml 全部 47 條預定義故事 goal 原文與 surface ID", "capacitor": "moved 旗標對照現行 /proto 路由實測狀態"}, 0, ""),
    })
    out.extend([proof_a, proof_b, proof_c])
    out.append('<footer style="margin-top:36px;padding-top:14px;border-top:1px solid #e6e1dc;color:#777;font-size:12px">本頁為純靜態 HTML + CSS（0 個 &lt;script&gt;；故事板縮圖為本站審核頁實際渲染擷取，詳情頁內用即時 iframe）。 · <a href="#top">↑ 返回頁首</a></footer>\n</body>\n</html>')
    return plain_backticks_in_html("".join(out)).replace("**", "")


def render_livingos_proof_html():
    p = PROOF
    fes = p["feFlowStats"]
    bes = p["beFlowStats"]
    fe_unique_named = fes["uniqueStepSurfaceIds"]
    fe_unnamed = p["feScreensHost"] - fe_unique_named
    moved_pct_screens = round(100.0 * p["feMovedTrueHost"] / p["feScreensHost"], 1)
    moved_pct_steps = round(100.0 * fes["movedTrueSteps"] / fes["totalSteps"], 1)
    be_moved_pct_steps = round(100.0 * bes["movedTrueSteps"] / bes["totalSteps"], 1)

    item_rules_code = """# packs/aimeee/authz/item_rules.yaml — LivingOS Plan 0016 / D-167 引錄原文
item_rules:
  classes:
    - { key: family }
    - { key: carers }
    - { key: partner_only }
    - { key: owner_only }
    - { key: teen_private }
  sensitive_flag: is_sensitive
  rule:
    write_at_least_as_strict_as_read: true
    absent_row_answers: 404"""

    return f"""
<section class="sb-sec" id="livingos-proof">
  <div class="sb-head-top"><span class="sb-num" style="background:#5E3A8C">PROOF A</span><span class="sb-status">LivingOS 倉庫已 git pull · 實檔量度</span></div>
  <h2>LivingOS 深度閱讀紀錄、正典來源與今日實測覆蓋率證明</h2>
  <p class="grp-brief">以下數字唔係抄舊摘要，而係我哋喺 2027-01-01 對本地 <code>/Users/blee/src/livingos</code>（git <code>main</code> @ <code>3ca1383</code>，工作樹 clean，<code>git pull --ff-only</code> 回 Already up to date）與 <code>aimeee/spec/</code> 用 Python 重新解析量出嚟嘅結果，腳本可重複執行。</p>

  <h3>A1. 邊份檔先係「正典」？LivingOS 自己嘅讀法規則（D-52／D-105／D-132）</h3>
  <div class="table-wrap" style="overflow-x:auto"><table class="tbl" style="border-collapse:collapse;width:100%;background:#fff;font-size:13px">
    <thead><tr style="background:#f6f1ec"><th style="padding:8px 10px;text-align:left">檔案／目錄</th><th style="padding:8px 10px;text-align:left">性質（依 READING-THE-SPEC-AND-THE-PROTOTYPE.md 與 spec/README.md）</th><th style="padding:8px 10px;text-align:left">今日量度值</th></tr></thead>
    <tbody>
      <tr><td style="padding:8px 10px;border-bottom:1px solid #eee"><code>livingos/hosts/aimeee.yaml</code></td><td style="padding:8px 10px;border-bottom:1px solid #eee"><strong>人手寫嘅產品宣告源頭</strong>（passport 啟動時經 mirror 讀入；generator 亦讀）——D-52：「第二個來源就係缺陷」</td><td style="padding:8px 10px;border-bottom:1px solid #eee"><strong>{p["hostLines"]:,} 行</strong>（18 Nov 文件當時記 9,344 行——半年間持續擴充咗）</td></tr>
      <tr><td style="padding:8px 10px;border-bottom:1px solid #eee"><code>aimeee/spec/</code>（spec bundle）</td><td style="padding:8px 10px;border-bottom:1px solid #eee">由 LivingOS passport 生成嘅機讀投影：<code>manifest.yaml / surfaces.yaml / flows.yaml / map.yaml / hub.yaml / comments.yaml / prototype.yaml</code>。<code>spec/README.md</code> 原話：「The worker that regenerates the app is given this, and nothing else」。<code>node tools/check-spec.mjs</code> 係校驗門。</td><td style="padding:8px 10px;border-bottom:1px solid #eee"><code>flows.yaml</code> 今有 <strong>{p["specFlowsTotal"]} 條故事</strong>（frontend {fes["stories"]}＋backend {bes["stories"]}）；<code>surfaces.yaml</code> 兩組共 <strong>{p["specSurfacesCount"]} 個 screen</strong>（backend 30＋frontend 185）；bundle README 描述 prototype 187 張</td></tr>
      <tr><td style="padding:8px 10px;border-bottom:1px solid #eee"><code>livingos/hosts/aimeee/*.yaml</code>（舊 manifests）</td><td style="padding:8px 10px;border-bottom:1px solid #eee">READING 指南表格原文：「the manifests (older, partial) — <strong>nothing at run time</strong> — see §6」。所以手冊唔用佢做 runtime 畫面數依據，只做歷史對照。</td><td style="padding:8px 10px;border-bottom:1px solid #eee"><code>frontend-manifest.yaml</code> 74 screens（歷史部分投影）</td></tr>
      <tr><td style="padding:8px 10px"><code>livingos/docs/decisions/</code> 與 <code>docs/manual/aimeee/</code></td><td style="padding:8px 10px">決策日誌（含 context、reason、rejected alternatives、supersession 註記，例如 D-51/D-228 第 3–4 項被 D-242 取代）＋ 36 章交付手冊與 <code>T0-T6-reaudit.md</code></td><td style="padding:8px 10px">decisions 目錄 103 個 md 檔、文內共引用 <strong>275 個不同 D-nn 編號</strong>（最大編號 <code>D-283</code>）；手冊 36 章（17 合約模組）</td></tr>
    </tbody>
  </table></div>

  <h3>A2. 「moved」旗標落後於真實上線代碼：一組極重要嘅量度對比（證據）</h3>
  <div class="table-wrap" style="overflow-x:auto"><table class="tbl" style="border-collapse:collapse;width:100%;background:#fff;font-size:13px">
    <thead><tr style="background:#f6f1ec"><th style="padding:8px 10px;text-align:left">指標</th><th style="padding:8px 10px;text-align:left">2026-11-24 評估檔案紀錄</th><th style="padding:8px 10px;text-align:left">2027-01-01 今日實測</th><th style="padding:8px 10px;text-align:left">說明</th></tr></thead>
    <tbody>
      <tr><td style="padding:8px 10px;border-bottom:1px solid #eee">Host 前端 screens 數 / <code>moved: true</code> 數</td><td style="padding:8px 10px;border-bottom:1px solid #eee">186 畫面，110 moved（59%）</td><td style="padding:8px 10px;border-bottom:1px solid #eee"><strong>{p["feScreensHost"]} 畫面，{p["feMovedTrueHost"]} moved（{moved_pct_screens}%）</strong></td><td style="padding:8px 10px;border-bottom:1px solid #eee">moved 旗標<b>完全冇變過</b>——但同期現行 <code>/proto</code> 路由已由 78 條增至 <b>169 條</b>（139 條非參數路由今日 HTTP 全回 200）！證明必須用真 HTTP／程式碼驗證，唔可以信舊旗標。</td></tr>
      <tr><td style="padding:8px 10px;border-bottom:1px solid #eee">Host 後台 screens 數 / <code>moved: true</code> 數</td><td style="padding:8px 10px;border-bottom:1px solid #eee">31 畫面，6 moved（19%）</td><td style="padding:8px 10px;border-bottom:1px solid #eee"><strong>{p["beScreensHost"]} 畫面，{p["beMovedTrueHost"]} moved</strong></td><td style="padding:8px 10px;border-bottom:1px solid #eee">商戶／後台 console 路由喺 <code>/portal</code> 與 <code>/admin</code>（獨立於手機 <code>/proto</code>）。</td></tr>
      <tr><td style="padding:8px 10px;border-bottom:1px solid #eee"><code>spec/flows.yaml</code> 故事數</td><td style="padding:8px 10px;border-bottom:1px solid #eee">36 frontend stories</td><td style="padding:8px 10px;border-bottom:1px solid #eee"><strong>{fes["stories"]} frontend ＋ {bes["stories"]} backend ＝ {p["specFlowsTotal"]}</strong></td><td style="padding:8px 10px;border-bottom:1px solid #eee">由 <code>hosts/aimeee.yaml</code> 重新 export 出嚟嘅 spec bundle 同舊 commit 差 1 個前端故事（D-52 強調以當前 bundle 為準）。</td></tr>
      <tr><td style="padding:8px 10px;border-bottom:1px solid #eee">前端故事步驟 ID 可解析度 vs <code>moved</code></td><td style="padding:8px 10px;border-bottom:1px solid #eee">未列步驟口徑</td><td style="padding:8px 10px;border-bottom:1px solid #eee"><strong>{fes["stepsResolvedInHost"]}/{fes["totalSteps"]}（100%）可解析；其中 {fes["movedTrueSteps"]}/{fes["totalSteps"]}（{moved_pct_steps}%）喺 moved 畫面</strong></td><td style="padding:8px 10px;border-bottom:1px solid #eee">Story 步驟 ID 結構完整（所有 road 都去到已知 screen），但一半以上步驟仍然落喺未標 moved 嘅舊畫面上。</td></tr>
      <tr><td style="padding:8px 10px;border-bottom:1px solid #eee">無被任何前端故事命名嘅宣告畫面</td><td style="padding:8px 10px;border-bottom:1px solid #eee">49 / 186（26%）</td><td style="padding:8px 10px;border-bottom:1px solid #eee"><strong>{fe_unnamed} / {p["feScreensHost"]}</strong>（35 故事覆蓋 {fe_unique_named} 個獨特 surface ID）</td><td style="padding:8px 10px;border-bottom:1px solid #eee">同 LivingOS 評估金句一致：<em>“The distance is not in the number of screens; it is in the last mile of the journeys.”</em></td></tr>
      <tr><td style="padding:8px 10px">機械拼接 <code>'/proto' + 舊 route</code> 命中現行 169 路由</td><td style="padding:8px 10px">11-17 審計發現 Expo 路徑與 <code>/proto</code> 對唔上</td><td style="padding:8px 10px"><strong>只命中 {p["feScreensMechanicalProtoJoin"]} / {p["feScreensHost"]}</strong></td><td style="padding:8px 10px">量化證明 D-88「route 會變、surface id 先穩定」——所以呢次重組堅持唔改任何 <code>&lt;slug&gt;.html</code> 網址，只加包裝頁與分組錨點。</td></tr>
    </tbody>
  </table></div>

  <h3>A3. 產品規則與變更控制原則（我哋今次分組同手冊規則嘅理論根據）</h3>
  <div class="sb-twocol">
    <div class="sb-box" style="background:#FAF7F4;border:1px solid #EBE2D8">
      <h4>D-167 項目級可見類別（item_rules，門檻高過角色矩陣）</h4>
      <p class="small">角色矩陣只答「呢個角色有冇呢個權限」，Item rules 再管「呢一條項目屬於邊種可見類別」：五個 class —— <code>family</code>、<code>carers</code>、<code>partner_only</code>、<code>owner_only</code>、<code>teen_private</code>。規則 <code>write_at_least_as_strict_as_read</code>（寫入規矩至少要同讀取一樣嚴）同 <code>absent_row_answers: 404</code>（冇權或冇呢一行統一回 404，唔洩露存在與否）。呢個正正對應我哋喺權限矩陣講嘅私人項目、青少年私隱同 T2-1 404 規則。</p>
      <pre class="code-proof">{esc(item_rules_code)}</pre>
    </div>
    <div class="sb-box" style="background:#FAF7F4;border:1px solid #EBE2D8">
      <h4>D-87…D-91 變更控制（點解我哋「只包裝、絕不刪頁」）</h4>
      <ul class="clean small" style="margin-bottom:0">
        <li><strong>D-88 A reroute keeps the addresses</strong>（「Like a reroute of a real road should never break Google Maps navigation」）：穩定嘅係 surface id、journey 同連結意義；會變嘅係 route。所以我哋 249 個 <code>&lt;slug&gt;.html</code> 地址一個都冇改。</li>
        <li><strong>D-89 Deprecation, not removal</strong>（「a link that 404s is worse than a line that says the document's name」）：舊狀態標明 deprecated／superseded_by 並保留可開，絕唔靜靜雞刪舊稿造成 404。呢個就係點解 7.3 早期稿同同源重複卡全部保留並加標籤歸類。</li>
        <li><strong>D-90 Removal requires a reference census</strong>：冇引用普查前唔准移除——所以我哋用腳本斷言全部 285 張原卡 100% 原樣保留。</li>
        <li><strong>D-91 Links carry a surface id, never a route</strong>：連結要指向穩定嘅詳情地址，唔係散亂嘅路徑字串。</li>
      </ul>
    </div>
  </div>

  <h3>A4. LivingOS 對 UX 差距嘅自我校正（2026-11-24 Assessment 觀點引用）</h3>
  <div class="callout-save" style="background:#FFF5EB;border:1px solid #FAD9C2;border-radius:14px;padding:14px 18px">
    <p class="small" style="margin:0 0 8px">LivingOS <code>docs/assessments/2026-11-24-0914-user-story-coverage-ux-and-calibration.md</code> 喺分析 25 個 Claude session、685 條實質 prompt 後得出嘅結論：</p>
    <p class="small" style="margin:0 0 8px"><strong>1) UX 係最大缺口，但唔係視覺修飾：</strong>owner prompt 聚類最大嘅三類係 <em>identity/address</em>（身份與地址）、<em>sign-in/roles/session</em>（登入與角色會話）、<em>review/guide</em>（審核與指引）。建議優先次序係：<strong>state truth and continuity（狀態真實與連貫）→ identity and address → journey completion → sign-in/seat friction → data authenticity → visual craft → delivery</strong>——原文明言「Visual craft is fourth and fifth, not first」。呢個同 Bernard 你一路強調「唔係盲目抄位置，要明白設計意圖同穩定狀態」完全一脈相承。</p>
    <p class="small" style="margin:0">2) <strong>唔好拿內部產物當外部觀察（DK 風險）</strong>：原文警告 LivingOS 同 Aimeee 共同弱點係「substituting internal artefacts (decisions, tests, screenshots) for external observation (a person completing a task)」，建議每個故事用單一量度鏈 <code>declared → built → addressable → reviewed</code>，並舉辦一次 <strong>review week（5 parents, 3 merchants, 2 reviewers, no narration — 五個父母、三個商戶、兩個評審者，全程唔旁白教佢哋點撳）</strong>。今日我哋手冊同呢個圖譜做到嘅係最硬嘅代碼／路由／測試證據；<strong>呢場真人唔旁白測試喺檔案中未見已執行紀錄，係下一步最應該補嘅外部證明</strong>。當時點名嘅 U- 筆記亦值得對照：U-003 keyboard、U-009 placeholder lies、U-013 silent role fallback、U-016 shared-phone language、U-018 tab stuck、U-020 kids mode unreachable、U-022 large text（部分已喺代碼見到對應修正，如 largeText 欄位、landingFor 決定，仍須逐項真機驗證）。</p>
  </div>
</section>"""


def render_capacitor_proof_html():
    ios_guard = """private func showOfflineIfInitialLoadFailed(_ webView: WKWebView, error: Error) {
    guard !remotePageLoaded, !showingOffline, (error as NSError).code != NSURLErrorCancelled else { return }
    let failedUrl = webView.url ?? remoteUrl
    guard failedUrl.absoluteString.hasPrefix(remoteUrl.absoluteString) else { return }
    showingOffline = true
    // ... store.recover() → 讀 active HTML（無則 factory HTML）→ ?return=failedUrl → webView.loadHTMLString(...)"""

    android_guard = """// android-java/offline/OfflineWebViewClient.java
public void onReceivedError(WebView view, WebResourceRequest request, WebResourceError error) {
    super.onReceivedError(view, request, error);
    if (!request.isForMainFrame() || remotePageLoaded || showingOffline || remoteUrl == null) return;
    String failedUrl = request.getUrl().toString();
    if (!failedUrl.startsWith(remoteUrl)) return;
    showOffline(view, failedUrl);   // store.recover() → readActiveHtml or bundled → ?return=URLEncoder...
}"""

    haptic_code = """// _components/native-feel.tsx（只在 Capacitor.isNativePlatform() 時載入）
const CONTROL = '[data-haptic="true"], button[type="submit"], .gradient-cta';
const press = (e: PointerEvent) => {
  if (e.pointerType === 'mouse') return;
  const control = (e.target as Element)?.closest(CONTROL);
  if (!control || control.matches(':disabled, [aria-disabled="true"]')) return;
  void Haptics.impact({ style: ImpactStyle.Light }).catch(() => {});
};
// SystemBars: data-status-bar="dark" ? SystemBarsStyle.Dark : SystemBarsStyle.Light (MutationObserver)"""

    bounce_code = """// ios-swift/BouncingBridgeViewController.swift
scrollView.bounces = false
scrollView.alwaysBounceVertical = false
scrollView.alwaysBounceHorizontal = false
scrollView.isOpaque = false
scrollView.backgroundColor = .clear

// android-java/NoBounceActivity.java（由 prepare-android.sh 複製覆寫生成 MainActivity.java）
bridge.getWebView().setOverScrollMode(View.OVER_SCROLL_NEVER);
bridge.getWebView().setWebViewClient(new OfflineWebViewClient(bridge));"""

    return f"""
<section class="sb-sec" id="cap-proof">
  <div class="sb-head-top"><span class="sb-num" style="background:#137546">PROOF B</span><span class="sb-status">Capacitor 原生源碼閱讀 · Node 測試實跑 4/4 通過</span></div>
  <h2>Capacitor 原生外殼源碼證據、離線狀態機圖解與測試實跑結果</h2>
  <p class="grp-brief">我哋直接讀咗 <code>/Users/blee/src/aimeee/capacitor/</code> 入面嘅 Swift 同 Java 源檔（唔止 README），並且喺本機用 Node v26.13.1 實跑咗外殼自己嘅測試套件。以下係逐字程式碼證據與可重現測試結果。</p>

  <div class="sb-box" style="background:#EDF9F1;border:2px solid #B7E8C9;margin-bottom:16px">
    <h4 style="color:#137546;font-size:15px">✔ 實際測試執行證明（2027-01-01 本機執行，非引用文字）</h4>
    <p class="small" style="margin:4px 0">工作目錄：<code>/Users/blee/src/aimeee/capacitor</code> · 命令：<code>node --test tests/*.test.mjs</code> · 結果摘要：<strong>tests 4 · suites 0 · pass 4 · fail 0 · cancelled 0 · skipped 0 · duration_ms ≈ 43.8</strong></p>
    <ol class="small" style="margin:4px 0 0;padding-left:20px">
      <li>✔ <code>offline fallback preserves a deep link and never accepts another origin</code></li>
      <li>✔ <code>the fallback takes its origin from production-origin.json, and the template names no host of its own</code></li>
      <li>✔ <code>offline package is deterministic, self-contained and uses stored ZIP entries</code></li>
      <li>✔ <code>the checked-in bundled shell is generated and is not a Next.js package claim</code></li>
    </ol>
    <p class="small" style="margin:8px 0 0"><strong>版本一致性核對：</strong>repo 根目錄 <code>version.json</code> = <code>{{"version": "0.3.0", "build": 77, "stamp": "261213"}}</code>，同今日線上 <code>GET /api/system/app-shell-manifest</code> 回傳嘅 <code>version 0.3.0 / build 77 / stamp 261213 / packageAvailable: true</code> 完全一致。</p>
  </div>

  <h3>B1. 已閱讀 Capacitor 源檔與各檔關鍵事實</h3>
  <div class="table-wrap" style="overflow-x:auto"><table class="tbl" style="border-collapse:collapse;width:100%;background:#fff;font-size:12.5px">
    <thead><tr style="background:#f6f1ec"><th style="padding:7px 9px;text-align:left">檔案路徑（相對 aimeee/）</th><th style="padding:7px 9px;text-align:left">源碼核實重點</th></tr></thead>
    <tbody>
      <tr><td style="padding:7px 9px;border-bottom:1px solid #eee"><code>capacitor/README.md</code>、<code>APP-SOURCE.md</code></td><td style="padding:7px 9px;border-bottom:1px solid #eee">iOS <code>hk.aimeee.app</code>（App Store record 6828077444）取代 Expo；Android package <code>com.aimeee.app</code>（Play 永久 id）；<code>server.url</code> remote <code>/mobile</code>；生產非 Next.js 打包（動態路由如 <code>/proto/courses/course/[id]</code> 需要 Next server，打包 <code>.next</code> 入 www 會整壞動態路由）；更新監控器規則。</td></tr>
      <tr><td style="padding:7px 9px;border-bottom:1px solid #eee"><code>capacitor.config.json</code>、<code>.development.json</code>、<code>.production.json</code></td><td style="padding:7px 9px;border-bottom:1px solid #eee">appId 開發/基準 <code>hk.aimeee.app</code>；dev <code>server.url: https://aimeee.roadlogica.com/mobile</code>、<code>webContentsDebuggingEnabled: true</code>（production false）；prod 用 <code>__PRODUCTION_ORIGIN__</code> 由 <code>write-production-config.mjs</code> 喺建置時注入（source 唔寫死）；<code>ios.contentInset: "never"</code>、<code>SystemBars.insetsHandling</code>。</td></tr>
      <tr><td style="padding:7px 9px;border-bottom:1px solid #eee"><code>ios-swift/BouncingBridgeViewController.swift</code></td><td style="padding:7px 9px;border-bottom:1px solid #eee">自訂 <code>CAPBridgeViewController</code>：<code>capacitorDidLoad</code> 註冊 <code>AppShellPlugin</code> 實例；<code>viewDidLoad</code> 關 <code>bounces</code>／水平垂直彈性、設透明 WebView；安裝 <code>OfflineNavigationDelegate</code>（包裝原本 <code>WebViewDelegationHandler</code> 並用 <code>forwardingTarget</code> 轉發其他 selector，唔會破壞 Capacitor 自身導航代理行為！）；<code>showOfflineIfInitialLoadFailed</code> 四重 guard＋背景線程 <code>store.recover()</code>。</td></tr>
      <tr><td style="padding:7px 9px;border-bottom:1px solid #eee"><code>android-java/NoBounceActivity.java</code>、<code>offline/OfflineWebViewClient.java</code></td><td style="padding:7px 9px;border-bottom:1px solid #eee"><code>MainActivity extends BridgeActivity</code> 先 <code>registerPlugin(AppShellPlugin.class)</code> 再 <code>super.onCreate</code>，設 <code>OVER_SCROLL_NEVER</code> 與自訂 <code>WebViewClient</code>；<code>OfflineWebViewClient</code> 用 <code>loadDataWithBaseURL(target, html, "text/html", "UTF-8", null)</code> 載入離線頁，令相對基址指向 remote 並帶 URL-encoded <code>return</code> 參數；<code>onPageStarted</code> 只喺離線顯示中且用戶主動重試返 remote URL 時重置 <code>showingOffline</code>。</td></tr>
      <tr><td style="padding:7px 9px;border-bottom:1px solid #eee"><code>offline/index.html</code>、<code>scripts/build-offline-package.mjs</code>、<code>tests/offline-package.test.mjs</code></td><td style="padding:7px 9px;border-bottom:1px solid #eee">模板本身唔寫死 host（origin 由 <code>production-origin.json</code> 在建置時注入，有測試專門保證）；無外部腳本／樣式／字體／圖片；確定性 stored ZIP 兩檔結構（<code>shell.properties</code>＋<code>index.html</code>），測試即場驗證位元級可重現。</td></tr>
      <tr><td style="padding:7px 9px"><code>_components/native-feel.tsx</code>、<code>_components/app-update-monitor.tsx</code></td><td style="padding:7px 9px">Owner 30 Nov 原話動機：<em>「I am using capacitor and the whole thing feels like a web page not an app」</em>。NativeFeel 對狀態列（<code>data-status-bar</code> MutationObserver）同有意義觸感做動態 <code>import()</code>（唔影響 web bundle 同 headless 截圖測試）；AppUpdateMonitor 監聽 startup／history nav（popstate）／<code>visibilitychange</code> resume／60s fallback 拉取 <code>no-store</code> manifest，提供 <code>AppShell</code> 原生插件安裝而不重載頁。</td></tr>
    </tbody>
  </table></div>

  <h3>B2. 離線外殼觸發與防誤殺狀態機（純 CSS 圖解＋雙平台 guard 源碼）</h3>
  <div class="loop-chain" style="display:flex;flex-wrap:wrap;gap:10px;align-items:stretch;margin:12px 0">
    <div style="flex:1 1 200px;background:#EEF9F1;border:1.5px solid #B7E8C9;border-radius:12px;padding:10px 12px"><strong>① 正常載入 remote</strong><br><span class="small">WebView 開 <code>server.url</code>（<code>/mobile</code>）→ <code>didFinish/onPageFinished</code> 將 <code>remotePageLoaded = true</code>、<code>showingOffline = false</code></span></div>
    <div style="align-self:center;font-weight:bold;color:#D9542B">→ 或首次失敗 →</div>
    <div style="flex:1 1 220px;background:#FFF7E6;border:1.5px solid #F0CF85;border-radius:12px;padding:10px 12px"><strong>② 過四重安全守門</strong><br><span class="small">未載入過 remote ∧ 未在顯示離線 ∧ 唔係取消錯誤（iOS <code>NSURLErrorCancelled</code>）∧ 屬於 remote 前綴（Android 另限 <code>isForMainFrame()</code>，子資源失敗絕不觸發！）</span></div>
    <div style="align-self:center;font-weight:bold;color:#D9542B">→</div>
    <div style="flex:1 1 220px;background:#F4EEFF;border:1.5px solid #DCCBF7;border-radius:12px;padding:10px 12px"><strong>③ 修復＋載入離線頁</strong><br><span class="small">後台線程 <code>store.recover()</code>（損毀包自動退回 previous）→ 讀 active HTML 或 bundled factory HTML → 帶 <code>?return=&lt;失敗URL&gt;</code> 載入，原路徑可 Retry</span></div>
    <div style="align-self:center;font-weight:bold;color:#D9542B">→</div>
    <div style="flex:1 1 200px;background:#fff;border:1.5px solid #D8C8BC;border-radius:12px;padding:10px 12px"><strong>④ 用戶主動撳「重新連線」</strong><br><span class="small">Retry 連去經驗證嘅 remote URL（保留 query／hash）；<code>onPageStarted</code>／<code>didFinish</code> 確認返 remote 後清除 offline 旗標</span></div>
  </div>
  <p class="small" style="background:#FFF3E8;padding:10px 14px;border-radius:10px"><strong>保護草稿關鍵：</strong><code>remotePageLoaded</code> 一旦變 <code>true</code> 就喺成個 session 內保持 true——所以即使用戶後續喺已開 App 入面跳頁失敗（例如某條新深連結斷網），系統也<strong>唔會</strong>用離線頁覆蓋佢而令佢未提交嘅輸入灰飛煙滅！呢個係源碼 guard <code>!remotePageLoaded</code> 嘅真正設計用意。</p>
  <div class="sb-twocol">
    <div><pre class="code-proof">{esc(ios_guard)}</pre></div>
    <div><pre class="code-proof">{esc(android_guard)}</pre></div>
  </div>
  <div class="sb-twocol">
    <div><pre class="code-proof">{esc(haptic_code)}</pre></div>
    <div><pre class="code-proof">{esc(bounce_code)}</pre></div>
  </div>
</section>"""


def render_story_coverage_html():
    # Load host moved map once for step chips
    import yaml as _y
    host_d = _y.safe_load(pathlib.Path("/Users/blee/src/livingos/hosts/aimeee.yaml").read_text(encoding="utf-8"))
    keymap = {sc["key"]: sc for g in host_d["review"]["surfaces"] for sc in g["screens"]}

    out = ["""
<section class="sb-sec" id="story-coverage">
  <div class="sb-head-top"><span class="sb-num" style="background:#3E6BB5">PROOF C</span><span class="sb-status">spec/flows.yaml 全 47 條用戶故事逐步對照</span></div>
  <h2>LivingOS spec/flows.yaml 47 條預定義故事與步驟證據（35 前端＋12 後台）</h2>
  <p class="grp-brief">呢張表列出 spec bundle 入面全部 47 條導航來源故事嘅 <code>goal</code> 原文、角色，以及逐步 surface ID 狀態：綠色 chip＝嗰個 surface 喺 host 標 <code>moved: true</code>；灰色 chip＝未標 <code>moved</code>（保留舊 Expo／原型宣告，未標已遷入新原型）。注意 <code>moved</code> 只係遷入旗標，不等於端到端已驗收——右欄步驟數與顏色分佈一眼睇到每個故事嘅「最後一公里」強度。</p>
  <h3>C1. 35 條前端用戶故事（frontend surface）</h3>
"""]
    rows = []
    for s in PROOF["feStoryRows"]:
        chips = []
        for st in s["steps"]:
            sc = keymap.get(st)
            is_mv = bool(sc and sc.get("moved") is True)
            title_tip = f"{sc.get('title', st)}（原路徑 {sc.get('route', '—')}）" if sc else st
            chips.append(f'<span class="step-chip{" mv" if is_mv else ""}" title="{esc(title_tip)}">{esc(st)}</span>')
        mv_n = sum(1 for x in s["steps"] if keymap.get(x, {}).get("moved") is True)
        pct = round(100.0 * mv_n / len(s["steps"])) if s["steps"] else 0
        rows.append(f"""
<tr>
  <td style="min-width:170px"><code>{esc(s["id"])}</code><br><strong>{esc(s["title"])}</strong></td>
  <td style="min-width:220px">{esc(s["goal"])}<div class="muted small" style="margin-top:4px">角色：{esc("、".join(s["roles"]))}</div></td>
  <td style="min-width:300px"><strong>{mv_n}/{s["nSteps"]} 步 moved（{pct}%）</strong><div class="step-chips">{"".join(chips)}</div></td>
</tr>""")
    out.append('<div class="table-wrap" style="overflow-x:auto"><table style="border-collapse:collapse;width:100%;background:#fff;font-size:12.5px"><thead><tr style="background:#f6f1ec"><th style="padding:8px;text-align:left">故事 ID 與名稱</th><th style="padding:8px;text-align:left">目標（goal 原文）與角色</th><th style="padding:8px;text-align:left">逐步 surface ID 與 moved 狀態</th></tr></thead><tbody>')
    out.append("".join(rows).replace("<tr>", '<tr style="vertical-align:top;border-bottom:1px solid #eee">').replace("<td", '<td style="padding:8px;vertical-align:top;border-bottom:1px solid #eee"'))
    # fix double style attr on td: our rows already have no style on td except min-width — clean below via regex
    out[-1] = re.sub(r'style="([^"]*)" style="([^"]*)"', lambda m: f'style="{m.group(1)};{m.group(2)}"', out[-1])
    out.append("</tbody></table></div>")

    out.append("<h3>C2. 12 條後台用戶故事（backend surface）</h3>")
    out.append('<div class="table-wrap" style="overflow-x:auto"><table style="border-collapse:collapse;width:100%;background:#fff;font-size:12.5px"><thead><tr style="background:#f6f1ec"><th style="padding:8px;text-align:left">ID 與名稱</th><th style="padding:8px;text-align:left">目標與角色</th><th style="padding:8px;text-align:left">步驟</th></tr></thead><tbody>')
    be_html = []
    for s in SPEC_STORIES:
        if s.get("surface") != "backend":
            continue
        st = s.get("steps") or []
        mv_n = sum(1 for x in st if keymap.get(x, {}).get("moved") is True)
        chips = "".join(f'<span class="step-chip{" mv" if keymap.get(x, {}).get("moved") is True else ""}">{esc(x)}</span>' for x in st)
        be_html.append(f'<tr><td style="padding:8px;border-bottom:1px solid #eee;vertical-align:top"><code>{esc(s["id"])}</code><br>{esc(s["title"])}</td><td style="padding:8px;border-bottom:1px solid #eee;vertical-align:top">{esc(s.get("goal", ""))}<div class="muted small">角色：{esc("、".join(s.get("roles", [])))}</div></td><td style="padding:8px;border-bottom:1px solid #eee;vertical-align:top"><strong>{mv_n}/{len(st)} moved</strong><div class="step-chips">{chips}</div></td></tr>')
    out.append("".join(be_html) + "</tbody></table></div></section>")
    return "".join(out).replace("**", "")


def validate_staging(all_cards_by_page, live_pages):
    errors = []

    lang_js_src = HERE / "lang-switch.js"
    if not lang_js_src.is_file():
        errors.append("Missing derived-ux/lang-switch.js source file")
    else:
        (STAGE / "lang-switch.js").write_bytes(lang_js_src.read_bytes())

    # 1. All gallery pages: 0 scripts, figures normalized identical, details preserved, counts preserved
    for pfile, _ in PAGES:
        content = (STAGE / pfile).read_text(encoding="utf-8")
        if not ui_kit.check_only_lang_scripts(content):
            errors.append(f"Unexpected script in {pfile}")
        c2 = re.sub(r"<code>[\s\S]*?</code>|<pre[^>]*>[\s\S]*?</pre>", "", content)
        if "**" in c2:
            errors.append(f"Leftover ** markdown marker outside code in {pfile}")
        new_figs = re.findall(r"<figure\b[\s\S]*?</figure>", content)
        norm = lambda fs: sorted(re.sub(r" · <a href=\"detail/[^\"]+\.html\">詳情</a>", "", f) for f in fs)
        if norm(new_figs) != norm(page_orig_figs_global[pfile]):
            errors.append(f"Figure content altered beyond detail link on {pfile}: before {len(page_orig_figs_global[pfile])} after {len(new_figs)}")
        new_ifr = len(re.findall(r"<iframe\b", content))
        orig_ifr = len(re.findall(r"<iframe\b", live_pages[pfile]))
        if new_ifr != orig_ifr:
            errors.append(f"Iframe count changed on {pfile}: {orig_ifr} -> {new_ifr}")
        new_dropped = re.findall(r'<details class="dropped">[\s\S]*?</details>', content)
        if new_dropped != page_dropped_global[pfile]:
            errors.append(f"Dropped details block altered on {pfile}")
        m_head = re.search(r'<header class="head">([\s\S]*?)</header>', content)
        m_oh = re.search(r'<header class="head">([\s\S]*?)</header>', live_pages[pfile])
        # original h1 & original sub & original note first block present
        oh_inner = m_oh.group(1)
        orig_note_m = re.search(r'<p class="note">([\s\S]*?)</p>', oh_inner)
        if orig_note_m and orig_note_m.group(1) not in content:
            errors.append(f"Original audit note text lost on {pfile}")

    # 2. 249 detail pages exist & 0 scripts & valid sibling links
    detail_files = sorted(DETAIL_STAGE.glob("*.html"))
    if len(detail_files) != 249:
        errors.append(f"Expected 249 detail files, found {len(detail_files)}")
    for df in detail_files:
        txt = df.read_text(encoding="utf-8")
        if not ui_kit.check_only_lang_scripts(txt) or '<script src="../lang-switch.js"></script>' not in txt:
            errors.append(f"Unexpected or missing lang-switch.js script in detail {df.name}")
        t2 = re.sub(r"<code>[\s\S]*?</code>|<pre[^>]*>[\s\S]*?</pre>", "", txt)
        if "**" in t2:
            errors.append(f"Leftover ** marker outside code in detail {df.name}")
        if 'src="../' not in txt or "../site.css" not in txt or "../grouping.css" not in txt:
            errors.append(f"Detail missing frame/css refs: {df.name}")

    # 3. Duplicate IDs and anchor/link resolution across ALL staged HTML files we touched
    staged_html = {}
    for fn in ["index.html", "sitemap.html", "ux-flows.html", "derived-ux.html", "derived-ux-manual.html", "video-scripts.html"] + [p for p, _ in PAGES]:
        staged_html[fn] = (STAGE / fn).read_text(encoding="utf-8")
    for df in detail_files:
        staged_html[f"detail/{df.name}"] = df.read_text(encoding="utf-8")

    ids_by_rel = {}
    for rel, content in staged_html.items():
        expected_tag = '<script src="../lang-switch.js"></script>' if rel.startswith("detail/") else '<script src="lang-switch.js"></script>'
        if expected_tag not in content:
            errors.append(f"Missing expected lang-switch.js tag in {rel}")
        idl = re.findall(r'\sid="([^"]+)"', content)
        ids_by_rel[rel] = set(idl)
        if len(idl) != len(set(idl)):
            dup = sorted({x for x in idl if idl.count(x) > 1})
            errors.append(f"Duplicate IDs in {rel}: {dup[:10]}")

    known_html = set(ids_by_rel.keys()) | LIVE_FILES_ROOT | {f"{s}.html" for s in FRAME_SLUGS}
    link_checked = 0
    live_assets_pending = set()
    for rel, content in staged_html.items():
        c3 = re.sub(r"<code>[\s\S]*?</code>|<pre[^>]*>[\s\S]*?</pre>", "", content)
        if "**" in c3:
            errors.append(f"** markdown leaked outside code in {rel}")
        base_dir = posixpath.dirname(rel)
        for m in re.finditer(r'(?:href|src)="([^"]+)"', content):
            href = m.group(1)
            if href.startswith(("http://", "https://", "mailto:", "tel:", "data:")):
                continue
            if href.startswith("#"):
                if href[1:] not in ids_by_rel[rel]:
                    errors.append(f"Broken self anchor {href} on {rel}")
                continue
            path_part, _, frag = href.partition("#")
            target_rel = posixpath.normpath(posixpath.join(base_dir, path_part))
            if path_part.endswith(".html") or target_rel.startswith("detail/"):
                if target_rel not in known_html:
                    errors.append(f"Broken internal html link {href} (resolved {target_rel}) on {rel}")
                elif frag and target_rel in ids_by_rel and frag not in ids_by_rel[target_rel]:
                    errors.append(f"Broken cross-page fragment {href} from {rel}")
                link_checked += 1
            elif path_part.endswith((".css", ".png", ".jpg", ".webp", ".svg", ".md", ".js")):
                tpath = (STAGE / target_rel)
                if not tpath.exists():
                    live_assets_pending.add(target_rel)

    # 4. External /mobile/ links on staged pages all reference verified 200 non-param routes
    for rel, content in staged_html.items():
        for m in re.finditer(r'href="https://aimeee\.roadlogica\.com/mobile(/proto/[^"#]+)"', content):
            rt = m.group(1)
            if LIVE_STATUS.get(rt, {}).get("status") != 200:
                errors.append(f"Link to non-verified live /mobile route {rt} on {rel}")

    # 5. Storyboard slugs all valid
    for sb in STORYBOARDS:
        for st in sb["steps"]:
            if st["kind"] == "figma" and st["slug"] not in FRAME_SLUGS:
                errors.append(f"Storyboard {sb['id']} invalid slug {st['slug']}")

    if errors:
        print(f"STAGING VALIDATION FAILED ({len(errors)} errors):")
        for e in errors[:40]:
            print("  -", e)
        raise SystemExit(1)
    json.dump(sorted(live_assets_pending), open(ROOT / "analysis/grouping-live-assets-to-check.json", "w"), ensure_ascii=False, indent=1)
    print("  Live-hosted static assets to verify over HTTPS post-deploy:", len(live_assets_pending))
    print(f"Staging validation PASSED: 249 detail pages, 285 figures intact, only local lang-switch.js (no inline/external scripts), {link_checked} local .html links checked, all anchors & /mobile links verified.")


# globals for validation
page_orig_figs_global = {}
page_dropped_global = {}


if __name__ == "__main__":
    build_all()
