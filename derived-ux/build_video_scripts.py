#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Validate and build the Aimeee video script series (Markdown + HTML).

Outputs:
  VIDEO-SERIES-SCRIPTS.md                              (repo root)
  analysis/derived-ux-build/VIDEO-SERIES-SCRIPTS.md    (staging copy)
  analysis/derived-ux-build/video-scripts.html         (staging page)

Scripts only — this tool never films or renders video.
"""

import html
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))

import canon_render
import ui_kit
import build as manual_build
from screen_en import SCREEN_EN
from video.bible import BIBLE, ROSTER
from video.common import SHOT_KINDS, mmss, timecode_ranges
from video.ep00_04 import EP00_04
from video.ep08_ai import EP08_AI
from video.ep05_09 import EP05_09
from video.ep10_14 import EP10_14
from video.en_meta import (
    SCOPE_NOTE_EN, TIME_SAVED_EN, HELP_EN, CHAPTER_DESC_EN, LANGUAGE_PLAN_EN,
    TONE_RULES_EN, VISUAL_GRAMMAR_EN, HARD_BOUNDARIES_EN,
)
from video.en_vis_00_04 import VIS_00_04
from video.en_vis_05_09 import VIS_05_08
from video.en_vis_09_12 import VIS_09_12
from video.en_vis_13_15 import VIS_13_15

ALL_VIS_EN = {}
for _d in (VIS_00_04, VIS_05_08, VIS_09_12, VIS_13_15):
    for _k, _v in _d.items():
        assert _k not in ALL_VIS_EN, f"Duplicate visual_en episode key {_k}"
        ALL_VIS_EN[_k] = _v

STAGE = ROOT / "analysis/derived-ux-build"
MD_OUT = ROOT / "VIDEO-SERIES-SCRIPTS.md"
HTML_OUT = STAGE / "video-scripts.html"

CORPUS = manual_build.CORPUS
PERSONAS = manual_build.PERSONAS
JOURNEYS = manual_build.JOURNEYS
LIVE_STATUS = manual_build.LIVE_STATUS

RM = json.loads((ROOT / "native-bridge/from-figmareader/figma-route-map.json").read_text(encoding="utf-8"))
FRAMES = {f["slug"]: f for f in RM["frames"]}
LIVE_META = json.loads((ROOT / "analysis/live-figma-titles.json").read_text(encoding="utf-8"))
LIVE_SLUGS = set(LIVE_META["titles"].keys())
GAL_NAMES = json.loads((ROOT / "analysis/figma-screen-names.json").read_text(encoding="utf-8"))
MAC_MANIFESTS = json.loads((ROOT / "analysis/macmini-manifests-raw.json").read_text(encoding="utf-8"))
YUER_NAMES = json.loads((ROOT / "analysis/yuer-figma-names.json").read_text(encoding="utf-8"))
SINFO = canon_render.build_screen_info(LIVE_META, GAL_NAMES, MAC_MANIFESTS, YUER_NAMES)

STORY_BY_ID = {s["id"]: s for s in CORPUS["stories19"]}
FLOW_BY_ID = {f["id"]: f for f in CORPUS["flows34"]}
P7_BY_ID = {c["id"]: c for c in CORPUS["personas7"]}
BACKEND_BY_NUM = {str(b["num"]): b for b in CORPUS["backendStories"]}
P_BY_ID = {p["id"]: p for p in PERSONAS}
J_BY_ID = {j["id"]: j for j in JOURNEYS}
CHAPTER_BY_ID = {c["id"]: c for c in BIBLE["format_plan"]["chapters"]}

FEATURED_QUOTES = {
    "ep00": ["hoiyi"],
    "ep02": ["joy"],
    "ep03": ["raymond"],
    "ep05": ["karen"],
    "ep09": ["agnes"],
    "ep10": ["connie"],
    "ep13": ["mei"],
}

MANUAL_SHORT_NAMES = {
    "p1": "P01 媽媽", "p2": "P02 孕產媽", "p3": "P03 三孩媽", "p4": "P04 SEN 媽媽",
    "p5": "P05 爸爸", "p6": "P06 姐姐", "p7": "P07 青少年", "p8": "P08 陪月",
    "p9": "P09 祖父母", "p10": "P10 司機", "p11": "P11 核銷員", "p12": "P12 商戶", "p13": "P13 平台後台",
}

VERIFIED_LITERALS = [
    "redFlag.fever.body", "腋下體溫高過 37.3°C 或耳溫高過 38°C", "免費嘅路徑先行",
    "用衛生署原話、永不話小朋友「遲咗」", "free and paid tickets look identical",
    "你唔會見到佢幾時上線、幾時打開 Aimeee 或者回覆得幾快，我哋根本唔會記錄呢啲。",
    "改咗角色，佢睇到嘅嘢會即刻跟住改", "baby_log.out_of_scope", "weekContentStatus",
    "大小為趣味類比，並非個人胎兒量度", "BB 出世後要辦嘅事", "Sent 22:05 · reached you 06:30",
    "held_quiet_hours", "kind: \"export\"", "孩子還不想做？",
]

VERIFIED_STRINGS_ASSERT = [
    "chat UX needs to be significantly improved. Right now there is no way to hide keyboard and the chat window is littered with suggestions",
    "Edwin Agnes Bernard are only evaluators not users at Aimeee",
]


def esc(s):
    return html.escape(str(s), quote=True)


def fmt(s):
    s = str(s).replace("\\`", "'")
    parts = re.split(r"(`[^`]+`|\*\*[^*]+\*\*)", s)
    out = []
    for p in parts:
        if not p:
            continue
        if len(p) >= 2 and p.startswith("`") and p.endswith("`"):
            out.append("<code>" + esc(p[1:-1]) + "</code>")
        elif len(p) >= 4 and p.startswith("**") and p.endswith("**"):
            inner = p[2:-2].replace("`", "")
            out.append("<strong>" + esc(inner) + "</strong>")
        else:
            out.append(esc(p))
    return "".join(out)


def md_clean(s):
    return str(s).replace("`", "").replace("**", "")


def is_english_text(t):
    t = str(t or "").strip()
    if len(t) < 20:
        return False
    letters = sum(1 for c in t if c.isalpha())
    ascii_letters = sum(1 for c in t if c.isascii() and c.isalpha())
    if ascii_letters < 25:
        return False
    return (ascii_letters / max(1, letters)) >= 0.80


def get_episodes():
    raw = EP00_04 + EP08_AI + EP05_09 + EP10_14
    by_id = {}
    for e in raw:
        if e["id"] in by_id:
            raise AssertionError(f"Duplicate episode id {e['id']}")
        by_id[e["id"]] = e
    roster_ids = [r["id"] for r in ROSTER]
    if set(by_id) != set(roster_ids):
        raise AssertionError(f"Episode ids mismatch roster: extra={sorted(set(by_id)-set(roster_ids))}, missing={sorted(set(roster_ids)-set(by_id))}")
    ordered = []
    for r in ROSTER:
        e = by_id[r["id"]]
        assert e["num"] == r["num"] and e["chapter"] == r["chapter"], f"num/chapter mismatch on {e['id']}"
        ordered.append(e)
    for e in ordered:
        eid = e["id"]
        assert eid in ALL_VIS_EN, f"Missing visual_en dict for {eid}"
        assert len(ALL_VIS_EN[eid]) == len(e["shots"]), f"visual_en length mismatch on {eid}: {len(ALL_VIS_EN[eid])} vs {len(e['shots'])}"
        for i, sc in enumerate(e["shots"]):
            sc["visual_en"] = ALL_VIS_EN[eid][i]
        e["scope_note_en"] = SCOPE_NOTE_EN[eid]
        e["time_saved_en"] = TIME_SAVED_EN[eid]
        e["how_others_help_en"] = HELP_EN[eid]
    return ordered


def validate(episodes):
    errors = []
    manual_md = (ROOT / "DERIVED-UX-MANUAL.md").read_text(encoding="utf-8")
    for s in VERIFIED_LITERALS:
        if s not in manual_md:
            errors.append(f"Reference literal not found verbatim in manual: {s}")
    for lit in VERIFIED_STRINGS_ASSERT:
        corpus_txt = json.dumps(CORPUS, ensure_ascii=False)
        if lit not in corpus_txt and lit not in manual_md:
            errors.append(f"Quote literal not found in canon corpus or manual: {lit[:60]}")

    story_union = set()
    persona_union = set()
    canon_p_union = set()
    journey_union = set()
    role_tag_union = set()
    story_ep_map = {}
    journey_ep_map = {}
    flow_ep_map = {}

    for ep in episodes:
        eid = ep["id"]
        if not ep.get("shots") or len(ep["shots"]) < 6:
            errors.append(f"{eid}: fewer than 6 shots")
        total = sum(s["sec"] for s in ep["shots"])
        ep["runtime_sec"] = total
        if not (60 <= total <= 300):
            errors.append(f"{eid}: runtime {total}s outside 60–300s")

        if len(ep.get("time_saved_en", [])) != len(ep["time_saved"]) or not all(is_english_text(x) for x in ep.get("time_saved_en", [])):
            errors.append(f"{eid}: time_saved_en missing, wrong length or not pure English")
        if len(ep.get("how_others_help_en", [])) != len(ep["how_others_help"]) or not all(is_english_text(x) for x in ep.get("how_others_help_en", [])):
            errors.append(f"{eid}: how_others_help_en missing, wrong length or not pure English")
        if len(str(ep.get("scope_note_en", "")).strip()) < 150 or not is_english_text(ep.get("scope_note_en", "")):
            errors.append(f"{eid}: scope_note_en missing, too short or contains untranslated Chinese")

        for k in ("title_zh", "title_en", "hook_zh", "hook_en", "scope_note_zh", "pills"):
            if not ep.get(k):
                errors.append(f"{eid}: missing {k}")

        for k in ("story_refs", "flow_refs", "canon_personas", "personas", "journeys"):
            ep.setdefault(k, [])
        ep.setdefault("backend_refs", [])
        for k in ("time_saved", "how_others_help"):
            if not ep.get(k):
                errors.append(f"{eid}: empty {k}")
            elif k == "time_saved":
                for item in ep[k]:
                    if "估算" not in item:
                        errors.append(f"{eid}: time_saved item without 估算 label: {item[:50]}")

        for t in ep["story_refs"]:
            if t not in STORY_BY_ID:
                errors.append(f"{eid}: unknown story_ref {t}")
            if t in story_union:
                errors.append(f"{eid}: duplicate story_ref across episodes {t}")
            story_union.add(t)
            story_ep_map[t] = eid
        for f in ep["flow_refs"]:
            if f not in FLOW_BY_ID:
                errors.append(f"{eid}: unknown flow_ref {f}")
            flow_ep_map.setdefault(f, eid)
        for c in ep["canon_personas"]:
            if c not in P7_BY_ID:
                errors.append(f"{eid}: unknown canon_persona {c}")
            canon_p_union.add(c)
        for bnum in ep["backend_refs"]:
            if str(bnum) not in BACKEND_BY_NUM:
                errors.append(f"{eid}: unknown backend_ref {bnum}")
        for p in ep["personas"]:
            if p not in P_BY_ID:
                errors.append(f"{eid}: unknown manual persona {p}")
            persona_union.add(p)
        for j in ep["journeys"]:
            if j not in J_BY_ID:
                errors.append(f"{eid}: unknown journey {j}")
            journey_union.add(j)
            journey_ep_map[j] = eid
        role_tag_union.update(ep.get("role_tags", []))

        for p in ep["pills"]:
            if p not in ui_kit.SOURCE_DEFS:
                errors.append(f"{eid}: bad pill key {p}")

        ser = json.dumps(ep, ensure_ascii=False)
        if ("惡露" in ser or "母乳庫存" in ser) and ("D11" not in ser or "延後" not in ser):
            errors.append(f"{eid}: mentions D11 deferred items without D11 and 延後 wording")

        for idx, sc in enumerate(ep["shots"], 1):
            sid = f"{eid} scene {idx}"
            if sc["kind"] not in SHOT_KINDS:
                errors.append(f"{sid}: unknown kind {sc['kind']}")
            if not (8 <= sc["sec"] <= 45):
                errors.append(f"{sid}: sec {sc['sec']} outside 8–45")
            for f in ("visual", "vo_zh", "cap_zh", "cap_en"):
                if not str(sc.get(f, "")).strip():
                    errors.append(f"{sid}: empty {f}")
            if not is_english_text(sc.get("visual_en", "")) or len(sc.get("visual_en", "")) < 45:
                errors.append(f"{sid}: visual_en missing, too short or contains untranslated Chinese")
            if len(sc["cap_zh"]) > 40:
                errors.append(f"{sid}: cap_zh too long for mobile super ({len(sc['cap_zh'])} chars)")
            if not sc["slugs"] and not sc["routes"] and sc["kind"] not in ("motion", "live-action") and not sc["spec_only"]:
                errors.append(f"{sid}: no slugs/routes on non-motion non-spec shot")
            if sc["kind"] == "figma-compare" and not sc["slugs"]:
                errors.append(f"{sid}: figma-compare shot has no slugs")
            for sl in sc["slugs"]:
                if sl not in FRAMES:
                    errors.append(f"{sid}: slug {sl} not in 249 built frames")
                if not (STAGE / "detail" / f"{sl}.html").is_file():
                    errors.append(f"{sid}: staged detail page missing detail/{sl}.html (run build_grouping/build.py first)")
                if not (ROOT / "screen-thumbs" / f"{sl}.webp").is_file():
                    errors.append(f"{sid}: missing master thumbnail screen-thumbs/{sl}.webp")
            for r in sc["routes"]:
                if "[" in r or LIVE_STATUS.get(r, {}).get("status") != 200:
                    errors.append(f"{sid}: route {r} not verified HTTP 200 non-param")
            zh_chars = len(sc["vo_zh"]) + sum(len(d["zh"]) for d in sc["dialogue"])
            if zh_chars > sc["sec"] * 8.2:
                errors.append(f"{sid}: VO/dialogue too long for {sc['sec']}s ({zh_chars} chars = {zh_chars/sc['sec']:.1f} ch/s)")
            if sc["spec_only"] and not any(w in (sc["visual"] + sc["vo_zh"] + sc["cap_zh"] + ep["scope_note_zh"]) for w in ("規格", "預定義", "設計意圖")):
                errors.append(f"{sid}: spec_only shot lacks 規格／預定義／設計意圖 label wording")

    # All 19 pre-defined contract stories exactly once (disjoint) and all 14 journeys / 13 personas / 7 canon quotes
    if story_union != set(STORY_BY_ID.keys()):
        errors.append(f"19 contract story coverage mismatch: missing={sorted(set(STORY_BY_ID)-story_union)}, extra={sorted(story_union-set(STORY_BY_ID))}")
    if persona_union != set(P_BY_ID.keys()):
        errors.append(f"13 manual persona coverage mismatch: missing={sorted(set(P_BY_ID)-persona_union)}")
    if journey_union != set(J_BY_ID.keys()):
        errors.append(f"14 derived journey coverage mismatch: missing={sorted(set(J_BY_ID)-journey_union)}, extra={sorted(journey_union-set(J_BY_ID))}")

    fq_personas = []
    for eid, cids in FEATURED_QUOTES.items():
        ep = next(e for e in episodes if e["id"] == eid)
        for c in cids:
            if c not in ep["canon_personas"]:
                errors.append(f"FEATURED_QUOTES {eid}:{c} not listed in episode canon_personas")
            fq_personas.append(c)
    if set(fq_personas) != set(P7_BY_ID.keys()) or len(fq_personas) != 7:
        errors.append(f"Featured canon quotes must cover all 7 personas7 exactly once (got {fq_personas})")

    required_tags = {"mum", "dad", "helper", "grandparents", "nanny", "driver", "teen", "vendor", "organisers", "schools", "tutors", "staff", "admin"}
    if not required_tags.issubset(role_tag_union):
        errors.append(f"Role tag coverage missing: {sorted(required_tags - role_tag_union)}")

    if len(TONE_RULES_EN) != len(BIBLE["tone_rules"]) or not all(is_english_text(x) for x in TONE_RULES_EN):
        errors.append("TONE_RULES_EN incomplete or not pure English")
    if set(LANGUAGE_PLAN_EN.keys()) != set(BIBLE["language_plan"].keys()) or not all(is_english_text(v) for v in LANGUAGE_PLAN_EN.values()):
        errors.append("LANGUAGE_PLAN_EN incomplete or not pure English")
    if len(VISUAL_GRAMMAR_EN.get("three_screen_sources", [])) != 3 or not is_english_text(VISUAL_GRAMMAR_EN.get("source_badge_bug", "")) or not is_english_text(VISUAL_GRAMMAR_EN.get("caption_safe_area", "")):
        errors.append("VISUAL_GRAMMAR_EN incomplete")
    if not all(is_english_text(v) for v in VISUAL_GRAMMAR_EN.get("three_screen_sources", [])):
        errors.append("VISUAL_GRAMMAR_EN source descriptions not pure English")
    if len(HARD_BOUNDARIES_EN) != len(BIBLE["hard_boundaries"]) or not all(len(x) > 200 and is_english_text(x) for x in HARD_BOUNDARIES_EN):
        errors.append("HARD_BOUNDARIES_EN incomplete, too short or not pure English")
    for cid in ("ch1", "ch2", "ch3", "ch4"):
        if not is_english_text(CHAPTER_DESC_EN.get(cid, "")):
            errors.append(f"CHAPTER_DESC_EN missing {cid}")

    if errors:
        print(f"VIDEO SCRIPT VALIDATION FAILED ({len(errors)} errors):")
        for e in errors[:60]:
            print("  -", e)
        raise SystemExit(1)

    return {
        "story_ep_map": story_ep_map,
        "journey_ep_map": journey_ep_map,
        "flow_ep_map": flow_ep_map,
        "total_shots": sum(len(e["shots"]) for e in episodes),
        "total_sec": sum(e["runtime_sec"] for e in episodes),
        "unique_slugs": sorted({sl for e in episodes for sc in e["shots"] for sl in sc["slugs"]}),
    }


def slug_display(sl):
    info = SINFO.get(sl, {})
    label = info.get("label") or FRAMES[sl].get("frameTitle") or sl
    gal = info.get("galleryName") or label
    return gal, label


def render_canon_data(ep):
    """Build deduplicated canon block data for an episode (returns html pieces and md lines)."""
    seen_flows = getattr(render_canon_data, "_seen_flows", None)
    if seen_flows is None:
        seen_flows = set()
        render_canon_data._seen_flows = seen_flows
    seen_back = getattr(render_canon_data, "_seen_backend", None)
    if seen_back is None:
        seen_back = set()
        render_canon_data._seen_backend = seen_back

    html_blocks = []
    md_lines = []

    # Featured persona quotes (exact verbatim from personas.json)
    for cid in FEATURED_QUOTES.get(ep["id"], []):
        c = P7_BY_ID[cid]
        rl = c.get("red_lines", [])[:3]
        pid_link = {"hoiyi": "p1", "karen": "p2", "agnes": "p3", "mei": "p4", "raymond": "p5", "joy": "p6", "connie": "p12"}[cid]
        card_h = (
            f'<div class="vs-canon-card"><div class="vs-canon-head"><span class="vs-code">personas.json · {esc(cid)}</span>'
            + ui_kit.src_pills(["livingos"], {"livingos": f"docs/design/personas.json 預定義原型 {cid} 原文字段（quote／red_lines）原文照抄"})
            + '</div>'
            f'<div class="vs-quote">「{fmt(c["quote"])}」</div>'
            f'<div class="vs-sub">{esc(c.get("name", ""))} · {fmt(c.get("tagline", ""))}</div>'
            f'<div class="vs-small"><strong>Red Lines 紅線原話：</strong>{"；".join(fmt(x) for x in rl)}</div>'
            f'<div class="vs-links"><a href="derived-ux-manual.html#{pid_link}">手冊對應角色章 Manual chapter →</a></div></div>'
        )
        html_blocks.append(card_h)
        md_lines += [
            f"- **預定義原型原話（`personas.json` id `{cid}` · LivingOS）**：「{md_clean(c['quote'])}」",
            f"  - 角色：{md_clean(c.get('name', ''))} ｜ 紅線（原文）：{'; '.join(md_clean(x) for x in rl)}",
            f"  - 手冊章節：https://aimeee.roadlogica.com/figma/derived-ux-manual.html#{pid_link}",
        ]

    # Story T verbatim cards (disjoint across series — always full card)
    for tid in ep["story_refs"]:
        st = STORY_BY_ID[tid]
        scr = canon_render.resolve_screen_codes(CORPUS["fcodeNames"], CORPUS["tcodeNames"], st.get("screens", ""))
        extra_pills = []
        extra_ev = {}
        if tid in ("T5-4", "T5-5"):
            extra_pills.append("scope")
            extra_ev["scope"] = "New Scope M1（10 月 13 日加入 Rev E）暫定範圍模組"
        p_keys = ["livingos", "scope"] if tid in ("T5-4", "T5-5", "T2-*") else ["livingos"]
        if tid.startswith("T"):
            p_keys = ["livingos"] + (["scope"] if tid in ("T5-4", "T5-5") else [])
        acc_txt = fmt(st["accept"]) if st.get("accept") else '<span class="vs-muted">（原檔 Accept 欄留空）</span>'
        card_h = (
            f'<div class="vs-canon-card" id="st-{esc(tid)}"><div class="vs-canon-head"><span class="vs-code">{esc(tid)} · {esc(st.get("tranche", "").split("·")[0].strip())}</span>'
            + ui_kit.src_pills(p_keys, {"livingos": f"合約／預定義用戶故事庫 Story {tid} userStory 與 Accept 原文", "scope": "Tranche T 商業合約／New Scope 範圍標籤"}, max_n=2)
            + '</div>'
            f'<div class="vs-title-sm"><strong>{esc(st["title"])}</strong></div>'
            f'<div class="vs-us"><strong>User Story 原話：</strong>{fmt(st["userStory"])}</div>'
            f'<div class="vs-acc"><strong>Accept 驗收條款原話：</strong>{acc_txt}</div>'
            f'<div class="vs-small"><strong>畫面對照：</strong>{fmt(scr)}</div>'
            + ('<div class="vs-caution">D2 邊界提醒：兒童禁人類圖／MBTI／指紋精確標籤，成人 talent 只限本人——呢張預定義故事卡只作正典原文參照，拍攝時必須遵守手冊 D2 限制。</div>' if tid == "T3-3" else "")
            + '</div>'
        )
        html_blocks.append(card_h)
        md_lines += [
            f"- **合約故事 {tid}：{md_clean(st['title'])}**（LivingOS／合約預定義）",
            f"  - User Story 原話：{md_clean(st['userStory'])}",
            f"  - Accept 原話：{md_clean(st['accept']) if st.get('accept') else '（原檔此欄留空）'}",
            f"  - 原檔畫面對照：{md_clean(scr)}",
        ]

    # Flow goals (verbatim goal; dedupe repeated flows into compact chip line)
    flow_cards_html = []
    flow_repeat_names = []
    for fid in ep["flow_refs"]:
        fl = FLOW_BY_ID[fid]
        if fid not in seen_flows:
            seen_flows.add(fid)
            flow_cards_html.append(
                f'<div class="vs-canon-card vs-flow-card"><div class="vs-canon-head"><span class="vs-code">flows.json · {esc(fid)}</span>'
                + ui_kit.src_pills(["livingos"], {"livingos": f"docs/design/flows.json 預定義流程 {fid} 嘅 goal 與 trigger 原文"})
                + '</div>'
                f'<div class="vs-title-sm"><strong>{esc(fl.get("title", fid))}</strong></div>'
                f'<div class="vs-small"><strong>Goal 原文：</strong>{fmt(fl.get("goal", ""))}</div>'
                f'<div class="vs-small vs-muted"><strong>Trigger 原文：</strong>{fmt(fl.get("trigger", ""))}</div></div>'
            )
            md_lines.append(f"- **flows.json 預定義流程 `{fid}`（{md_clean(fl.get('title', fid))}）**：Goal 原話 = {md_clean(fl.get('goal', ''))}；Trigger = {md_clean(fl.get('trigger', ''))}")
        else:
            flow_repeat_names.append(f"{fid}（{fl.get('title', fid)}）")
    if flow_repeat_names:
        flow_cards_html.append(f'<div class="vs-flow-chips"><span class="vs-small">相關預定義流程 flows.json（正典卡見首次引用集數）：</span>{"、".join(f"<code>{esc(x.split(chr(0))[0] if chr(0) in x else x)}</code>" for x in flow_repeat_names)}</div>')
    html_blocks.extend(flow_cards_html)

    # Backend domain stories (verbatim userStory; dedupe repeats)
    back_repeat = []
    for bnum in ep["backend_refs"]:
        bnum_s = str(bnum)
        b = BACKEND_BY_NUM[bnum_s]
        if bnum_s not in seen_back:
            seen_back.add(bnum_s)
            rules = b.get("sampleRules") or []
            rule_li = "".join(f"<li>{fmt(r)}</li>" for r in rules[:3]) if rules else ""
            html_blocks.append(
                f'<div class="vs-canon-card"><div class="vs-canon-head"><span class="vs-code">LivingOS 域故事 §{esc(bnum_s)}</span>'
                + ui_kit.src_pills(["livingos"], {"livingos": "livingos/docs/requirements/aimeee-backend-user-stories.md 預定義 User Story 英文原文"})
                + '</div>'
                f'<div class="vs-title-sm"><strong>{esc(b.get("title", ""))}</strong></div>'
                f'<div class="vs-us" lang="en">{fmt(b.get("userStory", ""))}</div>'
                + (f'<ul class="vs-rules">{rule_li}</ul>' if rule_li else "")
                + '</div>'
            )
            md_lines.append(f"- **LivingOS 預定義域故事 §{bnum_s}（{md_clean(b.get('title', ''))}）**：{md_clean(b.get('userStory', ''))}" + (f" ｜ 範例規則：{'；'.join(md_clean(r) for r in rules[:2])}" if rules else ""))
        else:
            back_repeat.append(f"§{bnum_s}")
    if back_repeat:
        html_blocks.append('<div class="vs-flow-chips"><span class="vs-small">亦參照已引述 LivingOS 域故事：</span>' + "、".join(f"<code>{esc(x)}</code>" for x in back_repeat) + "</div>")

    return "".join(html_blocks), md_lines


def shot_ref_html(sc):
    parts = []
    if sc["spec_only"]:
        parts.append('<span class="vs-spec-badge">規格示意鏡頭 · Spec illustration（非獨立 Figma 已建全頁）</span>')
    for sl in sc["slugs"]:
        gal, label = slug_display(sl)
        en = SCREEN_EN.get(sl, sl)
        prefix = '<span class="vs-ref-note">相關對照頁（非本規格專屬畫面）：</span>' if (sc["spec_only"] and sc["kind"] == "motion") else ""
        parts.append(
            f'{prefix}<div class="vs-slug-card">'
            f'<a class="vs-thumb" href="detail/{esc(sl)}.html"><img src="screen-thumbs/{esc(sl)}.webp" loading="lazy" width="168" height="364" alt="{esc(gal)} thumbnail"></a>'
            f'<div class="vs-slug-meta"><div class="vs-slug-name"><a href="detail/{esc(sl)}.html">「{esc(gal)}」</a></div>'
            f'<div class="vs-slug-orig">Figma 圖層名：{esc(label)}</div>'
            f'<div class="vs-slug-en" lang="en">{esc(en)}</div>'
            f'<div class="vs-slug-links"><a href="detail/{esc(sl)}.html">詳情 Detail</a> · <a href="{esc(sl)}.html">原始 Raw</a> · <a href="sitemap.html">Index</a></div></div></div>'
        )
    for r in sc["routes"]:
        parts.append(
            f'<div class="vs-route-ref"><span class="live-200">HTTP 200</span> <code>{esc(r)}</code> '
            f'<a href="https://aimeee.roadlogica.com/mobile{esc(r)}" target="_blank" rel="noopener">現行 Capacitor 實錄地址 ↗</a></div>'
        )
    return "".join(parts)


def shot_ref_md(sc):
    lines = []
    if sc["spec_only"]:
        lines.append("  - 鏡頭性質：**規格示意鏡頭（非獨立 Figma 已建全頁，絕不冒認已上線）**")
    for sl in sc["slugs"]:
        gal, label = slug_display(sl)
        en = SCREEN_EN.get(sl, sl)
        tag = "（相關對照頁，非規格專屬畫面）" if (sc["spec_only"] and sc["kind"] == "motion") else ""
        lines.append(
            f"  - Figma 畫面{tag}：**「{md_clean(gal)}」**（圖層名：{md_clean(label)} ｜ 英文：{en}） — "
            f"[詳情頁](https://aimeee.roadlogica.com/figma/detail/{sl}.html) · [原始頁](https://aimeee.roadlogica.com/figma/{sl}.html) · 縮圖 `screen-thumbs/{sl}.webp`"
        )
    for r in sc["routes"]:
        lines.append(f"  - Capacitor 實錄（HTTP 200 實測）：`{r}` — https://aimeee.roadlogica.com/mobile{r}")
    return lines


def shot_source_pills(ep, sc):
    keys, ev = [], {}
    if sc["slugs"]:
        keys.append("figma")
        ev["figma"] = "本鏡頭引用咗下列 Figma 審核頁／設計稿頁面作對照（紫角標或設計稿字卡）"
    if sc["routes"]:
        keys.append("capacitor")
        ev["capacitor"] = "本鏡頭列出已實測 HTTP 200 嘅現行 Capacitor /mobile 路由供實錄"
    if sc["spec_only"]:
        keys.append("livingos" if ("flow" in json.dumps(sc, ensure_ascii=False) or "T" in json.dumps(sc, ensure_ascii=False)) else "derived")
        ev["livingos"] = "步驟來自預定義流程／規格，未見獨立已建全頁"
        ev["derived"] = "步驟屬設計推導呈現，以規格卡明確標示"
    return ui_kit.src_pills(keys[:3], ev, max_n=3)


def build_md(episodes, stats):
    L = []
    L.append(f"# {BIBLE['series_title_zh']} {BIBLE['series_title_en']}")
    L.append("")
    L.append("> **狀態：劇本階段（Scripts only）— 未開拍、未剪接、未渲染任何影片。** 呢份文件係完整拍攝腳本同後期規格，拍攝留待稍後執行。")
    L.append(">")
    L.append(f"> **網上瀏覽版：** https://aimeee.roadlogica.com/figma/video-scripts.html ｜ **UX 用戶手冊：** https://aimeee.roadlogica.com/figma/derived-ux-manual.html ｜ **全部畫面目錄：** https://aimeee.roadlogica.com/figma/sitemap.html")
    L.append("")
    L.append(f"- **系列定位**：{md_clean(BIBLE['tagline_zh'])}")
    L.append(f"- **English tagline**：{BIBLE['tagline_en']}")
    L.append(f"- **規模**：1 條預告片（EP00）＋ 15 集正片（EP01–EP15），合共 **{stats['total_shots']} 個鏡頭**，總片長估算剪輯基準約 **{mmss(stats['total_sec'])}**（{stats['total_sec']} 秒，由逐個鏡頭秒數實加；實際節奏可按剪接微調）。引用 **{len(stats['unique_slugs'])} 個不重複 Figma 已建審核畫面**（全部有本站 `screen-thumbs/` 迷你縮圖）。")
    L.append(f"- **內容摘要**：{md_clean(BIBLE['logline_zh'])}")
    L.append("")
    L.append("---")
    L.append("")

    # TOC
    L.append("## 目錄 Contents")
    L.append("")
    L.append("- [系列聖經 Series Bible](#series-bible)")
    L.append("- [正典覆蓋總表 Canon Coverage（7 Personas / 19 合約故事 / 14 推導旅程）](#canon-coverage)")
    for e in episodes:
        L.append(f"- [EP{e['num']} · {e['title_zh']}（{mmss(e['runtime_sec'])}）](#{e['id']})")
    L.append("- [拍攝執行附錄 Production Appendix](#production-appendix)")
    L.append("")

    L.append('<a id="series-bible"></a>')
    L.append("## 一、系列聖經 Series Bible")
    L.append("")
    L.append("### 1.1 目標觀眾與用途 Audiences")
    L.append("")
    L.append("| 觀眾 Audience | 點解要拍呢條片 Why |")
    L.append("|---|---|")
    for a in BIBLE["audiences"]:
        L.append(f"| **{a['who_zh']}**<br>{a['who_en']} | {a['why_zh']}<br><sub>{a['why_en']}</sub> |")
    L.append("")
    L.append("### 1.2 節目格式與四輯分章 Format & Chapters")
    L.append("")
    L.append(f"- {BIBLE['format_plan']['trailer']}")
    L.append(f"- {BIBLE['format_plan']['feature_length']}")
    L.append("")
    L.append("| 輯數 Chapter | 主題 Theme | 劇集 Episodes | 說明 Description |")
    L.append("|---|---|---|---|")
    for c in BIBLE["format_plan"]["chapters"]:
        eps_str = "、".join(f"[EP{next(e for e in episodes if e['id']==x)['num']}](#{x})" for x in c["eps"])
        L.append(f"| {c['title_zh']}<br>{c['title_en']} | — | {eps_str} | {c['desc_zh']}<br><sub>{CHAPTER_DESC_EN[c['id']]}</sub> |")
    L.append("")
    L.append("### 1.3 劇集總表 Episode List & Runtimes（由鏡頭秒數實加）")
    L.append("")
    L.append("| 編號 | 劇名（中／英） | 預計片長 Runtime | 鏡頭數 | 主角／覆蓋角色 Personas | 對應推導旅程 | 主要預定義故事 |")
    L.append("|---|---|---|---|---|---|---|")
    for e in episodes:
        ps = "、".join(MANUAL_SHORT_NAMES[p] for p in e["personas"])
        js = "、".join(e["journeys"]) if e["journeys"] else "（流程正典主導）"
        ts = "、".join(e["story_refs"]) if e["story_refs"] else "（personas／flows／LISTEN 正典）"
        L.append(f"| [{e['num']}](#{e['id']}) | **{e['title_zh']}**<br>{e['title_en']} | **{mmss(e['runtime_sec'])}**（{e['runtime_sec']}s） | {len(e['shots'])} | {ps} | {js} | {ts} |")
    L.append("")
    L.append("### 1.4 語言與字幕計劃 ZH-HK / English Language Plan")
    L.append("")
    for k, v in BIBLE["language_plan"].items():
        L.append(f"- {v}")
        L.append(f"  - EN: {LANGUAGE_PLAN_EN[k]}")
    L.append("")
    L.append("### 1.5 語氣與價值規則 Tone Rules（跟 D8 語感與 Aimeee 紅線）")
    L.append("")
    for t, te in zip(BIBLE["tone_rules"], TONE_RULES_EN):
        L.append(f"- {t}")
        L.append(f"  - EN: {te}")
    L.append("")
    L.append("### 1.6 視覺文法與來源角標 Visual Grammar & Source Badges")
    L.append("")
    vg = BIBLE["visual_grammar"]
    L.append(f"- **色票 Palette**：{vg['palette']}")
    L.append(f"  - EN: {VISUAL_GRAMMAR_EN['palette']}")
    L.append(f"- **來源角標 Source badge bug**：{vg['source_badge_bug']}")
    L.append(f"  - EN: {VISUAL_GRAMMAR_EN['source_badge_bug']}")
    L.append("- **三種屏幕錄製來源 Three screen sources**：")
    for s_txt, s_en in zip(vg["three_screen_sources"], VISUAL_GRAMMAR_EN["three_screen_sources"]):
        L.append(f"  - {s_txt}")
        L.append(f"    - EN: {s_en}")
    L.append(f"- **字幕安全區**：{vg['caption_safe_area']}")
    L.append(f"  - EN: {VISUAL_GRAMMAR_EN['caption_safe_area']}")
    L.append("")
    L.append("### 1.7 硬邊界：D11、New Scope、Phase 2、私隱與假專家 Hard Scope & Honesty Boundaries")
    L.append("")
    for b, be in zip(BIBLE["hard_boundaries"], HARD_BOUNDARIES_EN):
        L.append(f"- **{b['title_zh']}**：{md_clean(b['text_zh'])}")
        L.append(f"  - EN: {be}")
    L.append("")

    # Canon coverage
    L.append('<a id="canon-coverage"></a>')
    L.append("## 二、正典覆蓋證明 Canon Coverage Matrices")
    L.append("")
    L.append("### 2.1 7 個預定義 personas.json 角色原話覆蓋（全部 verbatim quote 各展示一次）")
    L.append("")
    L.append("| personas.json ID | 姓名 | 原話 Quote（一字不改） | 展示集數 |")
    L.append("|---|---|---|---|")
    for c in CORPUS["personas7"]:
        eid = next(k for k, v in FEATURED_QUOTES.items() if c["id"] in v)
        L.append(f"| `{c['id']}` | {c['name']} | 「{c['quote']}」 | [EP{next(e for e in episodes if e['id']==eid)['num']}](#{eid}) |")
    L.append("")
    L.append("### 2.2 19 條預定義合約故事（T2-1–T5-5）覆蓋（全部 userStory 與 Accept 原文）")
    L.append("")
    L.append("| 故事 ID | 標題 | User Story 原話 | 劇集連結 |")
    L.append("|---|---|---|---|")
    for s in CORPUS["stories19"]:
        eid = stats["story_ep_map"][s["id"]]
        L.append(f"| `{s['id']}` | {s['title']} | {s['userStory']} | [EP{next(e for e in episodes if e['id']==eid)['num']}](#{eid}) |")
    L.append("")
    L.append("### 2.3 14 條推導旅程（j1–j14）覆蓋")
    L.append("")
    L.append("| 旅程 ID | 手冊旅程名稱 | 劇集連結 |")
    L.append("|---|---|---|")
    for j in JOURNEYS:
        eid = stats["journey_ep_map"][j["id"]]
        L.append(f"| `{j['id']}` | {j['title']} | [EP{next(e for e in episodes if e['id']==eid)['num']}](#{eid}) |")
    L.append("")

    # Episodes
    for ep in episodes:
        ch = CHAPTER_BY_ID[ep["chapter"]]
        L.append("---")
        L.append("")
        L.append(f'<a id="{ep["id"]}"></a>')
        L.append(f"## EP{ep['num']} · {ep['title_zh']}")
        L.append(f"**{ep['title_en']}** ｜ 所屬：{ch['title_zh']}")
        L.append("")
        L.append(f"- **片長 Runtime**：**{mmss(ep['runtime_sec'])}**（{ep['runtime_sec']} 秒 · {len(ep['shots'])} 個鏡頭，逐鏡秒數實加）")
        L.append(f"- **手冊角色 Personas**：{'、'.join(f'{MANUAL_SHORT_NAMES[p]}（[手冊](https://aimeee.roadlogica.com/figma/derived-ux-manual.html#{p})）' for p in ep['personas'])}")
        L.append(f"- **正典對照 Canon refs**：合約故事 {', '.join(ep['story_refs']) or '—'} ｜ 預定義流程 {', '.join(ep['flow_refs']) or '—'} ｜ 規則／指示 {', '.join(ep['listen_refs'])}")
        L.append(f"- **來源標籤 Source pills**：{'、'.join(ui_kit.SOURCE_DEFS[k]['label'] for k in ep['pills'])}")
        L.append("")
        L.append(f"**本集故事主線 Premise**：{ep['hook_zh']}")
        L.append("")
        L.append(f"*English premise*: {ep['hook_en']}")
        L.append("")

        L.append("### 省時估算 Time Saved（Heuristic Estimates — 全部為推論估算，非問卷實測）")
        L.append("")
        for t, te in zip(ep["time_saved"], ep["time_saved_en"]):
            L.append(f"- {t}")
            L.append(f"  - EN: {te}")
        L.append("")
        L.append("### 其他人點樣幫手 How Others Help")
        L.append("")
        for h, he in zip(ep["how_others_help"], ep["how_others_help_en"]):
            L.append(f"- {h}")
            L.append(f"  - EN: {he}")
        L.append("")
        L.append("### 現行實作、設計意圖與範圍邊界 Scope & Honesty Notes")
        L.append("")
        L.append(f"> {ep['scope_note_zh']}")
        L.append(">")
        L.append(f"> **EN**: {ep['scope_note_en']}")
        L.append("")

        canon_html_unused, canon_md = render_canon_data(ep)
        L.append("### 本集引用正典原文 Verbatim Canon Evidence（LivingOS／personas.json／flows.json／預定義域故事）")
        L.append("")
        L.extend(canon_md)
        L.append("")

        L.append("### 逐鏡頭拍攝劇本 Scene-by-Scene Shooting Script")
        L.append("")
        ranges, _ = timecode_ranges(ep)
        for (i, a, b, ta, tb), sc in zip(ranges, ep["shots"]):
            kind_zh, kind_en = SHOT_KINDS[sc["kind"]]
            L.append(f"#### 鏡頭 {i} · {ta}–{tb}（{sc['sec']} 秒）· {kind_zh}")
            L.append("")
            L.append(f"- **鏡頭性質／英文 Shot type**：{kind_zh} / {kind_en}")
            L.append(f"- **畫面與動作 Visual & Camera (ZH)**：{md_clean(sc['visual'])}")
            L.append(f"- **Visual & Camera (English)**：{sc['visual_en']}")
            L.extend(shot_ref_md(sc))
            L.append(f"- **旁白 VO（香港廣東話）**：「{md_clean(sc['vo_zh'])}」")
            if sc.get("vo_en"):
                L.append(f"- **旁白英文對照 VO (English)**：{sc['vo_en']}")
            for d in sc["dialogue"]:
                L.append(f"- **角色對白 Dialogue — {d['who']}**：{md_clean(d['zh'])} ／ EN: {d['en']}")
            L.append(f"- **畫面大字字幕 Caption ZH**：**{md_clean(sc['cap_zh'])}**")
            L.append(f"- **英文字幕 Caption EN**：{sc['cap_en']}")
            if sc.get("sound"):
                L.append(f"- **音效／音樂 Sound**：{md_clean(sc['sound'])}")
            L.append("")

    # Production appendix
    L.append("---")
    L.append("")
    L.append('<a id="production-appendix"></a>')
    L.append("## 三、拍攝執行附錄 Production Appendix（未來開拍用）")
    L.append("")
    L.append("### 3.1 拍攝前三步清單 Pre-shoot Checklist")
    L.append("")
    for item in [
        "**確認帳號同資料**：只用演示家庭帳號／LivingOS QC 種子帳號（檔案註明開發測試環境用，電話區段 `+852 9000 00xx`）；出鏡畫面唔好露出真人電話、住址、出世紙或孩子真實學校相片——必要時用像素化／遮罩，或事先喺演示檔案換成劇本虛構資料。",
        "**三種屏幕來源標示統一**：手機原生實錄 `/mobile/proto/...` 加藍色 `Capacitor` 角標；錄 `/figma/<slug>.html` 或 `detail/` 頁加紫色 `Figma` 角標並標『設計稿對照』；黃色虛線規格示意卡只放 motion 卡並寫明 `規格示意`，唔好用舊頁冒名。",
        "**預載畫面與狀態**：劇本每個 slug 已附本站迷你縮圖（`screen-thumbs/<slug>.webp`），導演同剪接師開拍前可以喺 HTML 版劇本頁對住縮圖排鏡頭次序；開拍前逐頁檢查 iframe／圖片已完全載入先開始錄屏，避免截圖有白框或破圖 icon。",
        "**字句原樣**：Figma 原文（包括簡體字如 `首页`、`登录A`）同系統原話（例如紅旗字句、衛生署原話）唔喺後期 P 圖改寫；要解釋時用畫面外字幕條補充。",
        "**慳時字幕標註**：任何慳時數字同時間統計角標加 `推論估算 · heuristic estimate` 細字，遵守手冊誠實原則。",
        "**D11 與 New Scope 紅綠燈**：拍攝場記表單獨列欄檢查：D11（P06 惡露詳細追蹤／P07 母乳庫存容量）只出現在延後說明卡；T5-4／T5-5 全程有 `New Scope` 琥珀角標；`simulate` 會員模擬字樣絕對保留；展覽／ECA Expo 當 Phase 2 泊車註明。",
        "**人名與選角檢查**：不要混淆商戶 Connie Yip 與被清走嘅假專家 `Miss Connie`（LISTEN-028）；不要將評審者 Agnes／Edwin／Bernard 標示為『真實用戶』persona（LISTEN-015）；亦注意各 persona 自己嘅家庭成員（Hoiyi 老公 Ken、Karen 老公 Marcus、Agnes 老公 Dennis、Raymond 太太 Winnie），唔好撈亂人名。",
    ]:
        L.append(f"- [ ] {item}")
    L.append("")
    L.append("### 3.2 建議開拍順序 Suggested Shoot Order")
    L.append("")
    L.append("1. **第一批：實錄路線全通嘅現行集數**（EP01 通告、EP02 姐姐雙語、EP06 初生 30 日、EP14 許願池、EP15 私隱與會員）——呢啲大部分鏡頭直接喺現行 `/mobile/proto/...` 錄到，最快出粗剪。")
    L.append("2. **第二批：設計稿對照＋實拍結合集數**（EP03 爸爸、EP04 凌晨發燒、EP07 任務包、EP09 三孩興趣班、EP11 三帳本）——拍演員實拍 B-roll，再用本站審核頁同 Figma 設計稿做左右對照。")
    L.append("3. **第三批：規格意圖同敏感場景集數**（EP05 孕期生產與哀傷、EP08 AI 安全、EP12 升學放榜、EP13→14 調整為 EP13 Mei SEN／EP14 許願池——按 ROSTER 實際編號 EP13 Mei、EP14 Wishes）——呢啲集數要特別小心旁白同字卡同『規格示意』標籤一致，哀傷／SEN 場景請專業顧問過目文案語氣先開拍。")
    L.append("4. **最後錄 EP00 預告片旁白**：等前面正片粗剪定咗先錄預告片旁白同尾板網址卡，保證預告同正片口徑一致。")
    L.append("")
    md = "\n".join(L)
    # Clean accidental duplicate note in batch list wording (rewrite batch 3 cleanly below)
    md = md.replace("（EP05 孕期生產與哀傷、EP08 AI 安全、EP12 升學放榜、EP13→14 調整為 EP13 Mei SEN／EP14 許願池——按 ROSTER 實際編號 EP13 Mei、EP14 Wishes）",
                    "（EP05 孕期生產與哀傷、EP08 AI 安全、EP12 升學放榜、EP13 Mei 基層 SEN）")
    return md


VS_CSS = r"""
.vs-hero { background: linear-gradient(135deg, #FFF1E6, #F4ECFF); border: 1px solid #F2D5C3; border-radius: 22px; padding: 26px 30px; margin-bottom: 22px; }
.vs-hero h1 { margin: 4px 0 6px; font-size: 30px; line-height: 1.3; }
.vs-hero .vs-sub-en { font-size: 16px; font-weight: 600; color: #6A4E5E; margin-bottom: 12px; }
.vs-hero .vs-lead { font-size: 15px; line-height: 1.75; color: #3A2F28; margin: 8px 0; max-width: none; }
.vs-stats-row { display: flex; flex-wrap: wrap; gap: 8px; margin: 14px 0; }
.vs-stat-chip { background: #fff; border: 1px solid #F0D8C8; border-radius: 11px; padding: 6px 11px; font-size: 12.5px; color: #4B3C32; }
.vs-stat-chip b { color: #B5411D; font-size: 15px; margin-right: 3px; }
.vs-ep-jump { display: grid; grid-template-columns: repeat(auto-fill, minmax(220px, 1fr)); gap: 10px; margin-bottom: 24px; }
.vs-jump-card { display: block; background: #fff; border: 1px solid #ECE2D8; border-radius: 13px; padding: 11px 12px; text-decoration: none !important; color: #2A2420 !important; }
.vs-jump-card:hover { border-color: #F0BFA6; background: #FFF8F2; text-decoration: none !important; }
.vs-jump-num { display: inline-block; background: #D9542B; color: #fff; font-weight: 800; font-size: 11px; border-radius: 7px; padding: 1px 7px; margin-right: 5px; }
.vs-jump-rt { font-size: 11px; color: #8A7E73; font-weight: 600; }
.vs-jump-t { font-weight: 700; font-size: 13px; margin-top: 5px; line-height: 1.4; }
.vs-jump-en { font-size: 11px; color: #8A7E73; margin-top: 2px; line-height: 1.35; }
.vs-ep-card { background: #fff; border: 1px solid #E7DDD3; border-radius: 20px; padding: 22px 24px; margin: 0 0 28px; scroll-margin-top: 96px; }
.vs-ep-top { display: flex; flex-wrap: wrap; align-items: center; gap: 8px; margin-bottom: 6px; }
.vs-ep-badge { background: #D9542B; color: #fff; font-weight: 800; font-size: 13px; border-radius: 8px; padding: 3px 10px; }
.vs-ch-badge { background: #F2EBFF; color: #5E3A8C; font-weight: 700; font-size: 12px; border-radius: 999px; padding: 3px 10px; }
.vs-rt-badge { background: #EEF8F2; color: #137546; font-weight: 700; font-size: 12px; border-radius: 999px; padding: 3px 10px; }
.vs-ep-card > h2 { font-size: 23px; margin: 8px 0 4px; line-height: 1.35; }
.vs-ep-en-title { font-size: 15px; font-weight: 600; color: #6E5E54; margin-bottom: 10px; }
.vs-hook { background: #FFFBF7; border-left: 4px solid #D9542B; border-radius: 0 12px 12px 0; padding: 10px 14px; margin: 10px 0; font-size: 13.5px; line-height: 1.7; }
.vs-hook p { margin: 0 0 5px; }
.vs-ref-row { display: flex; flex-wrap: wrap; align-items: center; gap: 5px; font-size: 11.5px; color: #5E554E; margin: 6px 0; }
.vs-ref-chip { background: #F5EFE8; border-radius: 6px; padding: 1px 7px; color: #5A4638; font-size: 11.5px; text-decoration: none; }
.vs-ref-chip:hover { background: #FFE7D6; color: #B5411D; }
.vs-twocol { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px; margin: 12px 0; }
.vs-save, .vs-help { border-radius: 14px; padding: 13px 16px; border: 1px solid; }
.vs-save { background: #FFF6EC; border-color: #FAD7BD; }
.vs-help { background: #F0FAF4; border-color: #C7EBD5; }
.vs-save h4, .vs-help h4 { margin: 0 0 6px; font-size: 14px; display: flex; flex-wrap: wrap; align-items: center; gap: 6px; }
.vs-save ul, .vs-help ul { margin: 0; padding-left: 18px; font-size: 12.5px; line-height: 1.7; }
.vs-scope { background: #FFF9ED; border: 1px solid #F3DCA8; border-radius: 13px; padding: 11px 14px; font-size: 12.5px; line-height: 1.7; color: #5C4313; margin: 10px 0; }
.vs-canon-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(340px, 1fr)); gap: 10px; margin: 10px 0 16px; }
.vs-canon-card { background: #FAF8F6; border: 1px solid #EAE1D7; border-radius: 13px; padding: 11px 13px; min-width: 0; scroll-margin-top: 100px; }
.vs-canon-head { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 5px; margin-bottom: 5px; }
.vs-code { font-size: 11px; font-weight: 800; color: #5E3A8C; background: #F1EAFC; border-radius: 6px; padding: 2px 7px; }
.vs-quote { font-size: 14px; font-weight: 700; color: #2F2620; line-height: 1.6; margin: 5px 0; }
.vs-sub { font-size: 12px; color: #5E554E; margin-bottom: 4px; }
.vs-title-sm { font-size: 13px; margin-bottom: 5px; }
.vs-us { font-size: 12.5px; line-height: 1.65; color: #2F2722; margin-bottom: 4px; }
.vs-acc { font-size: 12px; line-height: 1.65; color: #6A3D20; background: #FFF3E8; border-radius: 8px; padding: 6px 8px; margin-bottom: 5px; }
.vs-small { font-size: 11.5px; line-height: 1.6; color: #5E554E; }
.vs-muted { color: #8A7E73; }
.vs-links { font-size: 12px; margin-top: 6px; }
.vs-rules { margin: 6px 0 0; padding-left: 17px; font-size: 11.5px; line-height: 1.55; color: #5E554E; }
.vs-caution { margin-top: 6px; font-size: 11.5px; background: #FFF4D9; color: #84570C; border-radius: 8px; padding: 6px 8px; line-height: 1.5; }
.vs-flow-chips { grid-column: 1 / -1; font-size: 12px; color: #5E554E; padding: 4px 2px; }
.vs-scene { display: grid; grid-template-columns: 118px minmax(0, 1fr); gap: 14px; background: #FFFFFF; border: 1px solid #ECE3DA; border-radius: 15px; padding: 14px 16px; margin-bottom: 12px; }
.vs-timecol { border-right: 1px dashed #E9DED2; padding-right: 10px; text-align: center; }
.vs-tc-num { font-size: 20px; font-weight: 800; color: #D9542B; line-height: 1.1; }
.vs-tc-time { font-size: 11.5px; font-weight: 700; color: #4B3E35; margin-top: 5px; font-variant-numeric: tabular-nums; }
.vs-tc-sec { font-size: 11px; color: #8A7E73; margin-top: 2px; }
.vs-sc-kind { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 6px; margin-bottom: 6px; }
.vs-kind-pill { font-size: 11.5px; font-weight: 700; background: #F4EFEA; color: #4B3E35; border-radius: 999px; padding: 3px 9px; }
.vs-visual { font-size: 13px; line-height: 1.7; color: #2C251F; margin: 4px 0 8px; }
.vs-visual b { color: #B5411D; }
.vs-refs { display: flex; flex-wrap: wrap; gap: 8px; margin: 8px 0; }
.vs-slug-card { display: flex; align-items: center; gap: 9px; width: 258px; max-width: 100%; background: #FAF7F4; border: 1px solid #EBE2D8; border-radius: 12px; padding: 7px; }
.vs-thumb { width: 48px; height: 104px; flex: 0 0 auto; border-radius: 7px; overflow: hidden; border: 1.5px solid #2C2422; background: #fff; display: block; }
.vs-thumb img { width: 100%; height: 100%; object-fit: cover; display: block; }
.vs-slug-meta { min-width: 0; flex: 1; font-size: 11px; line-height: 1.4; }
.vs-slug-name a { font-weight: 700; font-size: 12px; color: #B5411D; text-decoration: none; }
.vs-slug-name a:hover { text-decoration: underline; }
.vs-slug-orig { color: #7A6C60; font-size: 10.5px; margin-top: 1px; word-break: break-word; }
.vs-slug-en { color: #5E554E; font-size: 10.5px; font-weight: 600; }
.vs-slug-links { font-size: 10.5px; margin-top: 3px; }
.vs-slug-links a { text-decoration: none; font-weight: 600; }
.vs-ref-note { font-size: 10.5px; color: #8A5A14; flex-basis: 100%; }
.vs-route-ref { font-size: 12px; background: #F2FBF6; border: 1px solid #D2EEDF; border-radius: 10px; padding: 7px 10px; flex: 1 1 280px; }
.vs-route-ref a { font-weight: 700; text-decoration: none; color: #137546; }
.vs-spec-badge { flex-basis: 100%; display: inline-block; font-size: 11px; font-weight: 700; color: #7A5510; background: #FFF3D6; border: 1.5px dashed #D8B46A; border-radius: 9px; padding: 5px 9px; }
.vs-en-sub { font-size: 11.5px; color: #6E6258; margin-top: 4px; line-height: 1.62; font-weight: 400; }
.vs-en-p { font-size: 12px; color: #6E6258; line-height: 1.7; margin: 6px 0 0; }
.vs-visual-en { font-size: 12px; line-height: 1.68; color: #5E554E; background: #F8F5F1; border-radius: 8px; padding: 7px 10px; margin-bottom: 8px; }
.vs-dlg-lbl { font-size: 10.5px; font-weight: 700; color: #6A4C8A; margin-bottom: 2px; }
.vs-vo { background: #FFF8F1; border-radius: 10px; padding: 8px 11px; margin-top: 6px; font-size: 13px; line-height: 1.7; color: #33261E; }
.vs-vo-en { font-size: 11.5px; color: #6E6258; margin-top: 4px; line-height: 1.55; }
.vs-dlg { margin-top: 6px; background: #F5F1FC; border-radius: 10px; padding: 7px 11px; font-size: 12.5px; line-height: 1.65; }
.vs-dlg-en { font-size: 11.5px; color: #635673; }
.vs-caps { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px; margin-top: 8px; }
.vs-cap { background: #2B2522; color: #fff; border-radius: 10px; padding: 7px 10px; font-size: 12.5px; line-height: 1.5; font-weight: 700; }
.vs-cap span { display: block; font-size: 10.5px; font-weight: 500; color: #D9CEC6; margin-top: 2px; }
.vs-sound { font-size: 11.5px; color: #7A6C60; margin-top: 6px; }
.vs-tbl a { text-decoration: none; font-weight: 700; }
.vs-sec-h { margin-top: 34px; margin-bottom: 12px; font-size: 23px; }
.vs-sub-h { font-size: 17px; margin: 18px 0 8px; }
@media (max-width: 860px) {
  .vs-twocol { grid-template-columns: minmax(0, 1fr); }
  .vs-scene { grid-template-columns: minmax(0, 1fr); gap: 8px; padding: 12px; }
  .vs-timecol { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; border-right: none; border-bottom: 1px dashed #E9DED2; padding: 0 0 7px; text-align: left; }
  .vs-hero { padding: 20px 16px; }
  .vs-hero h1 { font-size: 23px; }
  .vs-ep-card { padding: 15px 12px; }
  .vs-caps { grid-template-columns: minmax(0, 1fr); }
  .vs-slug-card { width: 100%; }
  .vs-thumb { width: 62px; height: 134px; }
}
@media print {
  .gnav { position: static !important; }
  .vs-ep-card, .vs-scene { break-inside: avoid; }
}
"""


def build_html(episodes, stats):
    n_slugs_evidence = "共引用 " + str(len(stats["unique_slugs"])) + " 個已建 Figma 審核畫面，全部連去 detail 頁並附本站渲染縮圖"
    L = [
        '<!DOCTYPE html>\n<html lang="zh-Hant">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        f'<title>{esc(BIBLE["series_title_zh"])} {esc(BIBLE["series_title_en"])} · 影片劇本 Video Scripts · Aimeee</title>\n'
        '<link rel="stylesheet" href="derived-ux.css">\n<style>' + VS_CSS + '</style>\n</head>\n<body>\n',
        '<div class="wrap-wide" id="top">',
        ui_kit.global_nav(active="ux-video"),
        '<header class="vs-hero"><span class="kicker">VIDEO SCRIPTS SERIES · 劇本階段 SCRIPTS ONLY（未開拍）</span>'
        f'<h1>{esc(BIBLE["series_title_zh"])}</h1><div class="vs-sub-en">{esc(BIBLE["series_title_en"])}</div>'
        f'<p class="vs-lead"><strong>{esc(BIBLE["tagline_zh"])}</strong><br>{esc(BIBLE["tagline_en"])}</p>'
        f'<p class="vs-lead">{esc(BIBLE["logline_zh"])}</p>'
        '<div class="vs-stats-row">'
        '<span class="vs-stat-chip"><b>16</b> 劇本（1 預告＋15 正片）</span>'
        f'<span class="vs-stat-chip"><b>{stats["total_shots"]}</b> 個逐鏡劇本</span>'
        f'<span class="vs-stat-chip"><b>{mmss(stats["total_sec"])}</b> 鏡頭秒數總和</span>'
        '<span class="vs-stat-chip"><b>19/19</b> 合約故事 T 原文</span>'
        '<span class="vs-stat-chip"><b>14/14</b> 推導旅程 j1–j14</span>'
        '<span class="vs-stat-chip"><b>13/13</b> 手冊角色 Personas</span>'
        f'<span class="vs-stat-chip"><b>{len(stats["unique_slugs"])}</b> 個 Figma 畫面引用（附縮圖）</span>'
        '</div>'
        f'<div class="section-pills">{ui_kit.src_pills(["livingos", "capacitor", "figma", "owner", "scope", "derived"], {"livingos": "personas.json、flows.json、預定義 T 故事同 LivingOS 域故事原文全部機器讀檔插入", "capacitor": "所有實錄路由均通過本機記錄 HTTP 200 驗證後先寫入劇本", "figma": n_slugs_evidence, "owner": "Owner D1–D11 All A 裁決與 47 條 LISTEN 指示界定紅線", "scope": "New Scope（T5-4／T5-5）與 Phase 2 泊車範圍單獨標色，唔當已交付", "derived": "所有慳時分鐘數字標明推論估算（heuristic estimate）"})}</div>'
        '<div class="btn-row" style="margin-top:14px">'
        '<a class="btn btn-primary" href="#episodes-start">開始讀逐集劇本</a>'
        '<a class="btn btn-outline" href="#canon-coverage">正典覆蓋證明</a>'
        '<a class="btn btn-outline" href="#production-appendix">拍攝執行清單</a>'
        '<a class="btn btn-ghost" href="VIDEO-SERIES-SCRIPTS.md">下載 Markdown 劇本</a>'
        '<a class="btn btn-ghost" href="derived-ux-manual.html">打開 UX 手冊</a>'
        '</div></header>',
    ]

    # Episode jump cards
    L.append('<div class="vs-ep-jump">')
    for e in episodes:
        L.append(
            f'<a class="vs-jump-card" href="#{e["id"]}"><div><span class="vs-jump-num">EP{e["num"]}</span><span class="vs-jump-rt">{mmss(e["runtime_sec"])} · {len(e["shots"])} 鏡</span></div>'
            f'<div class="vs-jump-t">{esc(e["title_zh"])}</div><div class="vs-jump-en">{esc(e["title_en"])}</div></a>'
        )
    L.append('</div>')

    # Series bible HTML
    L.append('<section id="series-bible" style="scroll-margin-top:96px"><h2 class="vs-sec-h">一、系列聖經 · Series Bible</h2>')
    L.append('<h3 class="vs-sub-h">1.1 目標觀眾與用途 · Audiences</h3><div class="vs-canon-grid">')
    for a in BIBLE["audiences"]:
        L.append(f'<div class="vs-canon-card"><div class="vs-title-sm"><strong>{esc(a["who_zh"])}</strong></div><div class="vs-small" lang="en">{esc(a["who_en"])}</div><p class="vs-us" style="margin-top:6px">{fmt(a["why_zh"])}</p><p class="vs-small vs-muted">{fmt(a["why_en"])}</p></div>')
    L.append('</div>')

    L.append('<h3 class="vs-sub-h">1.2 格式與四輯分章 · Format & Chapters</h3><div class="vs-hook"><p>' + esc(BIBLE["format_plan"]["trailer"]) + '</p><p>' + esc(BIBLE["format_plan"]["feature_length"]) + '</p></div>')
    L.append('<div class="table-wrap"><table class="tbl vs-tbl"><thead><tr><th>輯數 Chapter</th><th>劇集 Episodes（點擊直達）</th><th>說明</th></tr></thead><tbody>')
    for c in BIBLE["format_plan"]["chapters"]:
        links = "、".join(f'<a href="#{x}">EP{next(e for e in episodes if e["id"] == x)["num"]}</a>' for x in c["eps"])
        L.append(f'<tr><td><strong>{esc(c["title_zh"])}</strong><br><span class="vs-small">{esc(c["title_en"])}</span></td><td>{links}</td><td><span class="lang-zh-only">{esc(c["desc_zh"])}</span><div class="vs-en-sub" lang="en">{esc(CHAPTER_DESC_EN[c["id"]])}</div></td></tr>')
    L.append('</tbody></table></div>')

    L.append('<h3 class="vs-sub-h">1.3 劇集總表與實加片長 · Episode Roster</h3><div class="table-wrap"><table class="tbl vs-tbl"><thead><tr><th>集 Ep.</th><th>劇名 Title（中／EN）</th><th>片長 Runtime</th><th>鏡頭數 Scenes</th><th>角色覆蓋 Personas</th><th>推導旅程 Journeys</th><th>合約故事 Stories</th></tr></thead><tbody>')
    for e in episodes:
        ps = "、".join(MANUAL_SHORT_NAMES[p] for p in e["personas"])
        L.append(f'<tr><td><a href="#{e["id"]}">EP{e["num"]}</a></td><td><strong>{esc(e["title_zh"])}</strong><br><span class="vs-small">{esc(e["title_en"])}</span></td><td><strong>{mmss(e["runtime_sec"])}</strong> ({e["runtime_sec"]}s)</td><td>{len(e["shots"])}</td><td>{esc(ps)}</td><td>{"、".join(e["journeys"]) or "流程正典"}</td><td>{"、".join(e["story_refs"]) or "—"}</td></tr>')
    L.append('</tbody></table></div>')

    L.append('<h3 class="vs-sub-h">1.4 語言與字幕計劃 · ZH-HK / English Plan</h3><div class="vs-canon-card"><ul style="margin:0;padding-left:18px;font-size:13px;line-height:1.8">')
    for k, v in BIBLE["language_plan"].items():
        L.append(f'<li><span class="lang-zh-only">{fmt(v)}</span><div class="vs-en-sub" lang="en">{esc(LANGUAGE_PLAN_EN[k])}</div></li>')
    L.append('</ul></div>')

    L.append('<div class="vs-twocol"><div class="vs-help"><h4>語氣與價值規則 · Tone Rules</h4><ul>')
    for idx, t in enumerate(BIBLE["tone_rules"]):
        L.append(f'<li><span class="lang-zh-only">{fmt(t)}</span><div class="vs-en-sub" lang="en">{esc(TONE_RULES_EN[idx])}</div></li>')
    L.append('</ul></div><div class="vs-save"><h4>視覺文法 · Visual Grammar</h4><ul>'
             f'<li><span class="lang-zh-only"><strong>色票 Palette：</strong>{fmt(BIBLE["visual_grammar"]["palette"])}</span><div class="vs-en-sub" lang="en">{esc(VISUAL_GRAMMAR_EN["palette"])}</div></li>'
             f'<li><span class="lang-zh-only"><strong>來源角標 Badge bug：</strong>{fmt(BIBLE["visual_grammar"]["source_badge_bug"])}</span><div class="vs-en-sub" lang="en">{esc(VISUAL_GRAMMAR_EN["source_badge_bug"])}</div></li>'
             f'<li><span class="lang-zh-only"><strong>字幕安全區 Safe area：</strong>{fmt(BIBLE["visual_grammar"]["caption_safe_area"])}</span><div class="vs-en-sub" lang="en">{esc(VISUAL_GRAMMAR_EN["caption_safe_area"])}</div></li></ul></div></div>')
    L.append('<h3 class="vs-sub-h" style="font-size:15px">三種屏幕錄製來源標準 · Three Screen Sources</h3><div class="vs-canon-grid">')
    for i, s in enumerate(BIBLE["visual_grammar"]["three_screen_sources"], 1):
        pill = ["capacitor", "figma", "derived"][i - 1]
        L.append(f'<div class="vs-canon-card">{ui_kit.src_pills([pill])}<p class="vs-small lang-zh-only" style="margin-top:6px">{fmt(s)}</p><div class="vs-en-sub" lang="en">{fmt(VISUAL_GRAMMAR_EN["three_screen_sources"][i - 1])}</div></div>')
    L.append('</div>')

    L.append('<h3 class="vs-sub-h">1.5 硬邊界：D11、New Scope、Phase 2、私隱與假專家（點擊展開細節）· Hard Boundaries</h3>')
    for idx_hb, b in enumerate(BIBLE["hard_boundaries"]):
        L.append(
            f'<details class="uf" style="background:#fff"><summary><span class="uf-stitle">{esc(b["title_zh"])}</span><span style="display:inline-flex;align-items:center;gap:6px">'
            + ui_kit.src_pills(b.get("pills", ["owner"]), with_tip=False)
            + '<span class="uf-chev">▾</span></span></summary><div class="uf-body" style="font-size:13px;line-height:1.75"><p class="lang-zh-only" style="margin:0 0 8px">' + fmt(b["text_zh"]) + '</p><p class="vs-en-p" lang="en" style="margin:0">' + fmt(HARD_BOUNDARIES_EN[idx_hb]) + '</p></div></details>'
        )
    L.append('</section>')

    # Canon coverage
    L.append('<section id="canon-coverage" style="scroll-margin-top:96px"><h2 class="vs-sec-h">二、正典覆蓋證明 · Canon Coverage Proof</h2>')
    L.append('<div class="section-pills">' + ui_kit.src_pills(["livingos", "scope"], {"livingos": "以下引文直接由 corpus／personas.json／flows.json 資料檔讀出渲染，建構器聲明絕不手抄改字", "scope": "19 條合約 T 故事同 New Scope 範圍標籤一一對應"}) + '</div>')

    L.append('<h3 class="vs-sub-h">2.1 7 個預定義 personas.json 原型原話（verbatim quote 各一次）</h3><div class="table-wrap"><table class="tbl vs-tbl"><thead><tr><th>ID</th><th>原型姓名</th><th>原話 Quote（一字不改）</th><th>展示集數</th></tr></thead><tbody>')
    for c in CORPUS["personas7"]:
        eid = next(k for k, v in FEATURED_QUOTES.items() if c["id"] in v)
        ep_num = next(e["num"] for e in episodes if e["id"] == eid)
        L.append(f'<tr><td><code>{esc(c["id"])}</code></td><td>{esc(c["name"])}</td><td>「{fmt(c["quote"])}」</td><td><a href="#{eid}">EP{ep_num}</a></td></tr>')
    L.append('</tbody></table></div>')

    L.append('<h3 class="vs-sub-h">2.2 全部 19 條預定義合約故事 T2-1–T5-5（userStory ＋ Accept 原文）</h3><div class="table-wrap"><table class="tbl vs-tbl"><thead><tr><th>故事</th><th>標題</th><th>User Story 原話</th><th>劇集／卡位</th></tr></thead><tbody>')
    for s in CORPUS["stories19"]:
        eid = stats["story_ep_map"][s["id"]]
        ep_num = next(e["num"] for e in episodes if e["id"] == eid)
        L.append(f'<tr><td><code>{esc(s["id"])}</code></td><td>{esc(s["title"])}</td><td>{esc(s["userStory"])}</td><td><a href="#st-{esc(s["id"])}">EP{ep_num} 正典卡</a></td></tr>')
    L.append('</tbody></table></div>')

    L.append('<h3 class="vs-sub-h">2.3 全部 14 條推導旅程（j1–j14）</h3><div class="table-wrap"><table class="tbl vs-tbl"><thead><tr><th>旅程 ID</th><th>手冊旅程名稱</th><th>劇集連結</th></tr></thead><tbody>')
    for j in JOURNEYS:
        eid = stats["journey_ep_map"][j["id"]]
        ep_num = next(e["num"] for e in episodes if e["id"] == eid)
        L.append(f'<tr><td><code>{esc(j["id"])}</code></td><td>{esc(j["title"])}</td><td><a href="#{eid}">EP{ep_num}</a></td></tr>')
    L.append('</tbody></table></div></section>')

    # Reset dedupe state for canon render (fresh for HTML independent of MD call)
    render_canon_data._seen_flows = set()
    render_canon_data._seen_backend = set()

    L.append('<section id="episodes-start" style="scroll-margin-top:96px"><h2 class="vs-sec-h" style="margin-bottom:6px">三、逐集逐鏡拍攝劇本 · Full Episode Scripts</h2><p class="sec-sub">每個鏡頭都列出：鏡頭秒數同時間碼、實拍／錄屏畫面指示、Figma 原畫面名與縮圖連結（相關對照頁會特別標明）、現行 Capacitor 實錄連結、香港廣東話旁白＋英文對照、角色對白、中英大字字幕同音效提示。</p></section>')

    for ep in episodes:
        ch = CHAPTER_BY_ID[ep["chapter"]]
        canon_html, _ = render_canon_data(ep)
        ps_links = "".join(f'<a class="vs-ref-chip" href="derived-ux-manual.html#{p}">{esc(MANUAL_SHORT_NAMES[p])}</a>' for p in ep["personas"])
        ts_links = "".join(f'<a class="vs-ref-chip" href="#st-{esc(t)}">{esc(t)} 正典卡</a>' for t in ep["story_refs"])
        fl_chips = "".join(f'<span class="vs-ref-chip">flow: {esc(f)}</span>' for f in ep["flow_refs"])
        tsr_chips = "".join(f'<span class="vs-ref-chip">{esc(t)}</span>' for t in ep["listen_refs"])
        j_links = "".join(f'<span class="vs-ref-chip">旅程 {esc(j)}</span>' for j in ep["journeys"])

        L.append(f'<section class="vs-ep-card" id="{ep["id"]}">')
        L.append(
            f'<div class="vs-ep-top"><span class="vs-ep-badge">EP{ep["num"]}</span><span class="vs-ch-badge">{esc(ch["title_zh"].split("：")[0])}</span>'
            f'<span class="vs-rt-badge">片長 {mmss(ep["runtime_sec"])}（{ep["runtime_sec"]}s）</span><span class="vs-ch-badge" style="background:#F4F0EC;color:#5E554E">{len(ep["shots"])} 個鏡頭</span></div>'
            f'<h2>{esc(ep["title_zh"])}</h2><div class="vs-ep-en-title" lang="en">{esc(ep["title_en"])}</div>'
            f'<div class="vs-ref-row"><strong>手冊角色 Personas：</strong>{ps_links}</div>'
            f'<div class="vs-ref-row"><strong>正典與規則 Canon &amp; Rules：</strong>{ts_links}{fl_chips}{tsr_chips}{j_links}</div>'
            f'<div class="section-pills" style="margin:8px 0">{ui_kit.src_pills(ep["pills"])}</div>'
            f'<div class="vs-hook"><p class="lang-zh-only"><strong>本集故事主線 Premise：</strong>{esc(ep["hook_zh"])}</p><p class="vs-muted" style="font-size:12.5px;margin:0" lang="en">{esc(ep["hook_en"])}</p></div>'
            '<div class="vs-twocol">'
            f'<div class="vs-save"><h4>省時估算 Time Saved ' + ui_kit.src_pills(["derived"], with_tip=False) + '</h4><ul>' + "".join('<li><span class="lang-zh-only">' + fmt(t) + '</span><div class="vs-en-sub" lang="en">' + fmt(te) + '</div></li>' for t, te in zip(ep["time_saved"], ep["time_saved_en"])) + '</ul></div>'
            f'<div class="vs-help"><h4>其他人點樣幫手 How Others Help</h4><ul>' + "".join('<li><span class="lang-zh-only">' + fmt(h) + '</span><div class="vs-en-sub" lang="en">' + fmt(he) + '</div></li>' for h, he in zip(ep["how_others_help"], ep["how_others_help_en"])) + '</ul></div></div>'
            f'<div class="vs-scope"><strong>實作、設計意圖與範圍邊界 · Scope &amp; Honesty Notes：</strong><p class="lang-zh-only" style="margin:6px 0 0">' + fmt(ep["scope_note_zh"]) + '</p><p class="vs-en-p" lang="en">' + fmt(ep["scope_note_en"]) + '</p></div>'
            '<h3 class="vs-sub-h">本集引用正典原文 · Verbatim Canon Evidence</h3>'
            f'<div class="vs-canon-grid">{canon_html}</div>'
            '<h3 class="vs-sub-h">逐鏡頭拍攝劇本 · Scene-by-Scene Script</h3>'
        )

        ranges, _ = timecode_ranges(ep)
        for (i, a, b, ta, tb), sc in zip(ranges, ep["shots"]):
            kind_zh, kind_en = SHOT_KINDS[sc["kind"]]
            dlg_html = "".join(
                f'<div class="vs-dlg"><span class="lang-zh-only"><span class="vs-dlg-lbl">對白 Dialogue · </span><strong>{esc(d["who"])}</strong>：{fmt(d["zh"])}</span><div class="vs-dlg-en" lang="en">EN: {fmt(d["en"])}</div></div>'
                for d in sc["dialogue"]
            )
            vo_en_html = f'<div class="vs-vo-en" lang="en"><strong>EN VO:</strong> {esc(sc["vo_en"])}</div>' if sc.get("vo_en") else ""
            sound_html = f'<div class="vs-sound"><strong>音效／音樂 Sound：</strong>{esc(sc["sound"])}</div>' if sc.get("sound") else ""
            L.append(
                f'<div class="vs-scene"><div class="vs-timecol"><div class="vs-tc-num">#{i:02d}</div><div class="vs-tc-time">{ta}–{tb}</div><div class="vs-tc-sec">{sc["sec"]} 秒 sec</div></div>'
                '<div class="vs-body">'
                f'<div class="vs-sc-kind"><span class="vs-kind-pill">{esc(kind_zh)} · {esc(kind_en)}</span>{shot_source_pills(ep, sc)}</div>'
                f'<div class="vs-visual"><b>畫面與鏡頭 Visual &amp; Action (ZH)：</b>{fmt(sc["visual"])}</div>'
                f'<div class="vs-visual-en" lang="en"><strong>Visual &amp; Camera (EN)：</strong>{fmt(sc["visual_en"])}</div>'
                f'<div class="vs-refs">{shot_ref_html(sc)}</div>'
                f'<div class="vs-vo"><span class="lang-zh-only"><strong>旁白 VO（廣東話）：</strong>「{fmt(sc["vo_zh"])}」</span>{vo_en_html}</div>'
                f'{dlg_html}'
                f'<div class="vs-caps"><div class="vs-cap vs-cap-zh">{esc(md_clean(sc["cap_zh"]))}<span>畫面字幕 ZH-HK</span></div><div class="vs-cap vs-cap-en" lang="en">{esc(md_clean(sc["cap_en"]))}<span>Caption EN</span></div></div>'
                f'{sound_html}</div></div>'
            )
        L.append('</section>')

    # Production appendix HTML
    L.append('<section id="production-appendix" style="scroll-margin-top:96px"><div class="dir-panel" style="max-width:none">'
             '<h2 style="margin-top:0">四、拍攝執行清單（未來開拍用）· Production Appendix</h2>'
             '<p class="dp-sub">提醒：呢套文件只係劇本與拍攝規格，未拍攝任何影片。開拍前逐項打勾：</p>'
             '<ul style="font-size:13.5px;line-height:1.85">'
             '<li><strong>帳號同資料：</strong>只用演示家庭帳號／LivingOS QC 種子帳號（開發測試環境專用，電話區段 <code>+852 9000 00xx</code>）；出鏡畫面遮罩真人電話、住址、出世紙或真實孩子學校資料。</li>'
             '<li><strong>三種來源角標唔好撈亂：</strong>現行 <code>/mobile/proto/...</code> 實錄用藍色 Capacitor；本站 <code>&lt;slug&gt;.html</code> 或 <code>detail/</code> 頁用紫色 Figma 並標「設計稿對照」；黃虛線卡只作規格示意並明寫「規格示意」。</li>'
             '<li><strong>載入先開錄：</strong>劇本內每張縮圖已連去對應 <code>detail/</code> 頁，導演可預先檢視；錄屏前確認 iframe／圖片完全載入，避免白屏或破圖 icon 入鏡。</li>'
             '<li><strong>原字保留：</strong>Figma 原字（包括簡體原文 <code>首页</code>、<code>登录A</code>）與系統安全／衛生署原字後期不改寫；要解釋就加外置字幕條。</li>'
             '<li><strong>估算標示：</strong>所有慳時分鐘／步數數字嘅畫面角標加 <code>推論估算 heuristic estimate</code> 細字。</li>'
             '<li><strong>範圍紅綠燈：</strong>D11（P06 惡露詳細追蹤／P07 母乳庫存容量）只出喺延後說明卡；T5-4／T5-5 全程琥珀 New Scope 標；<code>simulate</code> 會員模擬字樣保留；展覽／ECA Expo 標 Phase 2 泊車。</li>'
             '<li><strong>選角與人名檢查：</strong>商戶 Connie Yip ≠ 已清假專家 Miss Connie（LISTEN-028）；評審者 Agnes／Edwin／Bernard 唔係用戶 persona（LISTEN-015）；各人配偶與子女跟足 canon（Hoiyi↔Ken、Karen↔Marcus、Agnes↔Dennis、Raymond↔Winnie）。</li>'
             '</ul>'
             '<h3 class="vs-sub-h" style="font-size:15px">建議開拍批次 · Suggested Shoot Batches</h3>'
             '<ol style="font-size:13px;line-height:1.8;margin-bottom:0">'
             '<li><strong>第一批（現行路由佔比最高）：</strong>EP01 通告安靜時段、EP02 姐姐雙語、EP06 初生 30 日、EP14 許願池、EP15 私隱與會員——主要喺 <code>/mobile/proto</code> 實錄，最快出粗剪。</li>'
             '<li><strong>第二批（實拍＋設計稿對照）：</strong>EP03 爸爸接手、EP04 凌晨發燒、EP07 任務包、EP09 三孩興趣班、EP11 三帳本——演員 B-roll 配合 Figma 審核頁分屏。</li>'
             '<li><strong>第三批（規格與敏感場景嚴審）：</strong>EP05 孕期生產／哀傷／D11、EP08 AI 安全與 Chat UX、EP12 升學放榜、EP13 Mei SEN——開拍前請產品與臨床文案負責人核對規格卡標籤同敏感措辭。</li>'
             '<li><strong>最後錄 EP00 預告旁白：</strong>待前面粗剪完成先錄旁白同尾板網址，確保口徑一致。</li>'
             '</ol></div></section>')

    L.append('<footer style="margin:28px 0 10px;padding-top:14px;border-top:1px solid #E7E0DA;color:#7A6E63;font-size:12.5px;line-height:1.7">'
             '本頁工具提示、選單與語言顯示切換全部用純 CSS 完成；只有本地 <code>lang-switch.js</code> 負責用瀏覽器 localStorage 記住你嘅語言偏好（唔會外傳資料、無第三方腳本）。劇本引用 Figma 畫面全部使用畫面名稱並連去 <code>detail/</code> 頁；慳時數字均為推論估算；New Scope／D11／Phase 2 與預定義未上線步驟均已明確標示。 · '
             '<a href="#top">↑ 返回頁首 Top</a> · <a href="derived-ux.html">Derived UX 地圖</a> · <a href="ux-flows.html">流程圖譜</a></footer>')
    L.append('</div>\n</body>\n</html>\n')
    return "".join(L)


def validate_html_and_md(html_text, md_text, episodes):
    errors = []
    if not ui_kit.check_only_lang_scripts(html_text):
        errors.append("unexpected script tag found in video-scripts.html")
    if chr(96) in html_text:
        i = html_text.index(chr(96))
        errors.append(f"raw backtick leaked in HTML near: {html_text[i-30:i+30]!r}")
    c_no_code = re.sub(r"<code>[\s\S]*?</code>", "", html_text)
    if "**" in c_no_code:
        errors.append("literal ** outside code in video-scripts.html")

    ids = re.findall(r'\sid="([^"]+)"', html_text)
    if len(ids) != len(set(ids)):
        dup = sorted({x for x in ids if ids.count(x) > 1})
        errors.append(f"Duplicate HTML ids: {dup[:10]}")
    id_set = set(ids)
    for m in re.finditer(r'href="#([^"]+)"', html_text):
        if m.group(1) not in id_set:
            errors.append(f"Broken self anchor #{m.group(1)}")

    manual_ids = set(re.findall(r'\sid="([^"]+)"', (STAGE / "derived-ux-manual.html").read_text(encoding="utf-8"))) if (STAGE / "derived-ux-manual.html").exists() else set()
    known_root_html = set(LIVE_META["titles"].keys()) | {p.name for p in STAGE.glob("*.html")} | {f"{s}.html" for s in FRAMES} | {"video-scripts.html"}
    checked_links = 0
    for m in re.finditer(r'href="([^"]+)"', html_text):
        href = m.group(1)
        if href.startswith(("http://", "https://", "mailto:")):
            mm = re.match(r"https://aimeee\.roadlogica\.com/mobile(/proto/[^\s?#]+)$", href)
            if mm and LIVE_STATUS.get(mm.group(1), {}).get("status") != 200:
                errors.append(f"Unverified /mobile href: {href}")
            continue
        if href.startswith("#"):
            continue
        path, _, frag = href.partition("#")
        if not path.endswith(".html"):
            continue
        norm = path
        if norm.startswith("detail/"):
            sl = norm.split("/", 1)[1][:-5]
            if sl not in FRAMES or not (STAGE / norm).is_file():
                errors.append(f"Bad detail link {href}")
        elif norm not in known_root_html:
            errors.append(f"Unknown internal html link {href}")
        if frag and norm == "derived-ux-manual.html" and manual_ids and frag not in manual_ids:
            errors.append(f"Broken manual fragment {href}")
        checked_links += 1

    # Verify every markdown episode anchor and canon anchor exists in MD
    for e in episodes:
        if f'<a id="{e["id"]}"></a>' not in md_text:
            errors.append(f"Markdown missing episode anchor {e['id']}")
    for m in re.finditer(r'\]\(#([^)]+)\)', md_text):
        if f'<a id="{m.group(1)}"></a>' not in md_text:
            errors.append(f"Broken Markdown TOC anchor #{m.group(1)}")

    exp_scenes = sum(len(e["shots"]) for e in episodes)
    vis_en_md_count = md_text.count("**Visual & Camera (English)**")
    vis_en_html_count = html_text.count('class="vs-visual-en"')
    if vis_en_md_count != exp_scenes or vis_en_html_count != exp_scenes:
        errors.append(f"Bilingual visual_en count mismatch: expected {exp_scenes}, md={vis_en_md_count}, html={vis_en_html_count}")
    for e in episodes:
        if e["scope_note_en"][:40] not in md_text or fmt(e["scope_note_en"][:40]) not in html_text:
            errors.append(f"scope_note_en missing in rendered output for {e['id']}")
        for te in e["time_saved_en"]:
            if te not in md_text or fmt(te) not in html_text:
                errors.append(f"time_saved_en not fully rendered for {e['id']}")
                break
    for se_txt in HARD_BOUNDARIES_EN:
        if se_txt not in md_text or fmt(se_txt) not in html_text:
            errors.append("HARD_BOUNDARIES_EN missing from output")

    # Required persona names in coverage strings
    required_strings = ["Hoiyi", "Karen", "Agnes", "Mei", "Raymond", "Joy", "Connie", "D11", "New Scope", "LivingOS", "Capacitor", "Figma", "推論估算"]
    for s in required_strings:
        if s not in md_text or s not in html_text:
            errors.append(f"Required string {s} missing from output")

    if errors:
        print(f"OUTPUT VALIDATION FAILED ({len(errors)} errors):")
        for e in errors[:40]:
            print("  -", e)
        raise SystemExit(1)
    print(f"Output HTML validation PASSED: only local lang-switch.js (0 inline/external scripts), unique IDs, {checked_links} internal .html links checked, self & manual anchors valid, /mobile links all verified 200.")


def main():
    import shutil
    STAGE.mkdir(parents=True, exist_ok=True)
    shutil.copytree(ROOT / "screen-thumbs", STAGE / "screen-thumbs", dirs_exist_ok=True, ignore=shutil.ignore_patterns("*.json"))
    # Build markdown first (dedupe state fresh)
    render_canon_data._seen_flows = set()
    render_canon_data._seen_backend = set()
    episodes = get_episodes()
    stats = validate(episodes)
    md = build_md(episodes, stats)
    html_text = build_html(episodes, stats)
    validate_html_and_md(html_text, md, episodes)

    MD_OUT.write_text(md, encoding="utf-8")
    (STAGE / "VIDEO-SERIES-SCRIPTS.md").write_text(md, encoding="utf-8")
    HTML_OUT.write_text(html_text, encoding="utf-8")
    print(f"WROTE {MD_OUT} ({len(md):,} chars)")
    print(f"WROTE {HTML_OUT} ({len(html_text):,} chars)")
    print(f"Summary: {len(episodes)} episodes (EP00 trailer + EP01–EP15 features), {stats['total_shots']} scenes, total runtime {mmss(stats['total_sec'])} ({stats['total_sec']}s), {len(stats['unique_slugs'])} distinct Figma slugs referenced with thumbnails.")


if __name__ == "__main__":
    main()
