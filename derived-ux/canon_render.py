"""Render canonical persona/story/flow, Figma screen-name, Capacitor, scope and LISTEN sections (HTML & Markdown)."""
import html
import re

from canon_upgrade import (
    TRANCHE_MODULES, PHASE2_PARKED, OUT_OF_SCOPE_AND_DEFERRED, PROOF_OF_DELIVERY_RULES,
    LISTEN_HIGHLIGHTS, CANON_TENSIONS,
)
import ui_kit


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


def md_inline_plain(s):
    return str(s).replace("|", "／")


def build_screen_info(live_meta, gal_names, manifests_raw, yuer_names):
    slugs = [k for k in live_meta["titles"] if not k.startswith("page-") and k not in ("index",)]
    layer_by_slug = {}
    for m in manifests_raw.get("manifests", []):
        mn = m["manifest"]
        for it in m["items"]:
            key = it.get("key") or it.get("slug") or ""
            if isinstance(key, str) and key.endswith(".html"):
                key = key[:-5]
            nm = it.get("name") or it.get("figma_name")
            if key and nm and mn != "source/v1raw/manifest.json":
                layer_by_slug.setdefault(key, nm)
    # yuer figma_name prefix mapping (yuer-<slug>)
    for it in yuer_names:
        sg = it.get("slug")
        if sg:
            layer_by_slug.setdefault("yuer-" + sg, it.get("figma_name") or sg)
    # yuer-20261229 P01 mapping
    for m in manifests_raw.get("manifests", []):
        if "yuer-20261229" in m["manifest"]:
            for it in m["items"]:
                mm = re.search(r"P(\d+)\.png$", it.get("file", ""))
                if mm:
                    layer_by_slug.setdefault(f"yuer-p{mm.group(1)}", it["name"])

    sinfo = {}
    for slug, entries in gal_names.items():
        if slug not in live_meta["titles"]:
            continue
        gal_name = entries[0]["name"] or live_meta["titles"][slug] or slug
        page_label = entries[0].get("pageLabel") or "Figma 畫廊"
        layer_name = layer_by_slug.get(slug) or gal_name
        # avoid short ambiguous raw 'home' mapping mismatch
        if slug == "home":
            layer_name = gal_name
        sinfo[slug] = {
            "label": layer_name,
            "galleryName": gal_name,
            "pageLabel": page_label,
            "slug": slug,
        }
    # ensure every live built screen slug has an entry even if gallery regex missed it
    for slug in slugs:
        if slug not in sinfo:
            sinfo[slug] = {"label": live_meta["titles"].get(slug) or slug, "galleryName": live_meta["titles"].get(slug) or slug, "pageLabel": "Figma 畫廊", "slug": slug}
    return sinfo


def figma_links_html(sinfo, slugs, limit=None):
    uniq = []
    for s in slugs or []:
        if s in sinfo and s not in uniq:
            uniq.append(s)
    if not uniq:
        return ""
    shown = uniq[:limit] if limit else uniq
    parts = []
    for s in shown:
        info = sinfo[s]
        tooltip = f"Figma 畫面名稱：{info['label']}｜Figma 頁／審核分頁：{info['pageLabel']}"
        if info["galleryName"] != info["label"]:
            tooltip += f"｜審核畫廊標題：{info['galleryName']}"
        tooltip += f"｜檔案：{s}.html"
        parts.append(
            f'<span style="display:inline-flex;flex-wrap:wrap;align-items:center;gap:2px">'
            f'<a class="figma-link" href="detail/{esc(s)}.html" title="{esc(tooltip)}｜審核詳情頁">「{esc(info["label"])}」</a>'
            f'<code class="f-slug">{esc(s)}</code></span>'
        )
    extra = f'<span class="muted small">另 {len(uniq) - len(shown)} 頁見對應畫廊</span>' if limit and len(uniq) > limit else ""
    return '<div class="figma-links"><span class="lbl">Figma 畫面（按畫面名稱）：</span>' + "".join(parts) + extra + "</div>"


def figma_links_md(sinfo, slugs):
    uniq = []
    for s in slugs or []:
        if s in sinfo and s not in uniq:
            uniq.append(s)
    return " ".join(
        f"[Figma「{sinfo[s]['label']}」](https://aimeee.roadlogica.com/figma/detail/{s}.html)"
        for s in uniq
    )


def route_chips_html(live_status, routes):
    uniq = list(dict.fromkeys(routes or []))
    if not uniq:
        return ""
    chips = []
    for r in uniq:
        st = live_status.get(r, {})
        if "[" not in r and st.get("status") == 200:
            url = f"https://aimeee.roadlogica.com/mobile{r}"
            chips.append(f'<a class="route-chip route-live" href="{esc(url)}" target="_blank" rel="noopener" title="開啟線上 Capacitor 頁面（已核實 HTTP 200）：{esc(url)}">{esc(r)} ↗</a>')
        else:
            chips.append(f'<span class="route-chip" title="參數化或待代換參數路由，請以實際 ID 代入">{esc(r)}</span>')
    return '<div class="route-chips">' + "".join(chips) + "</div>"


def route_chips_md(live_status, routes):
    out = []
    for r in dict.fromkeys(routes or []):
        st = live_status.get(r, {})
        if "[" not in r and st.get("status") == 200:
            out.append(f"[`{r}` ↗](https://aimeee.roadlogica.com/mobile{r})")
        else:
            out.append(f"`{r}`")
    return " ".join(out)


def resolve_screen_codes(fnames, tnames, text):
    def repl(m):
        code = m.group(1) or m.group(2)
        nm = fnames.get(code) if code.startswith("f") else tnames.get(code)
        if nm:
            return f"{code}「{nm}」"
        return code
    return re.sub(r"`(f\d{3}|t\d-\d{2})`|(?<![A-Za-z0-9-])(f\d{3}|t\d-\d{2})(?![A-Za-z0-9-])", repl, text or "")


# ---------------- Persona-level canon blocks ----------------

def build_qc_lookup(qc_groups):
    lookup = {}
    for g in qc_groups:
        for p in g.get("people", []):
            lookup[p["phone"]] = {**p, "group": g["group"], "kind": g.get("kind", "")}
    return lookup


def persona_pre_canon_html(p, data):
    out = []
    pids = p.get("personaCanonIds") or []
    if pids:
        out.append('<div class="canon-block"><h3>Pre-defined Persona 預定義角色原型檔案 <span class="muted small">（出自 `docs/design/personas.json`）</span></h3>')
        for pid in pids:
            c = next((x for x in data["personas7"] if x["id"] == pid), None)
            if not c:
                continue
            facts = c.get("facts", {})
            fact_keys = ["Age", "Home", "Work", "Household", "Income", "Phone", "From", "Languages", "Day off", "Care", "Business", "Tools today", "Role in the app"]
            fhtml = "".join(f"<div><strong>{esc(k)}：</strong>{fmt(facts[k])}</div>" for k in fact_keys if facts.get(k))
            jtbd = "".join(f"<li>{fmt(x)}</li>" for x in c.get("jtbd", []))
            goals = "".join(f"<li>{fmt(x)}</li>" for x in c.get("goals", []))
            rls = "".join(f'<span class="redline-pill">✕ {esc(r)}</span>' for r in c.get("red_lines", []))
            imps = "".join(f"<li>{fmt(x)}</li>" for x in c.get("design_implications", []))
            mods = "、".join(f"`{m}`" for m in c.get("modules", []))
            out.append(f"""
<div class="canon-card">
  <h4>預定義 ID <code>{esc(c["id"])}</code> · {esc(c["name"])} <span class="status-mini">monster 圖案碼 {esc(c.get("monster", "—"))}</span></h4>
  <div class="small muted">{esc(c.get("segment", ""))} · {fmt(c.get("tagline", ""))}</div>
  <div class="canon-quote">「{esc(c.get("quote", ""))}」</div>
  <div class="canon-facts">{fhtml}</div>
  <p class="small" style="margin:6px 0"><strong>背景故事（檔案原文）：</strong>{fmt(c.get("story", ""))}</p>
  <p class="small" style="margin:6px 0"><strong>模擬週設定：</strong>{fmt(c.get("simulation_week", facts.get("Simulated week", "")))} · <strong>關聯模組：</strong>{fmt(mods)}</p>
  <div class="two-col">
    <div><h5>Goals 目標（原文）</h5><ul class="clean small">{goals}</ul></div>
    <div><h5>JTBD 工作要項（原文）</h5><ul class="clean small">{jtbd}</ul></div>
  </div>
  <div style="margin:10px 0 6px"><strong class="small">Red Lines 不可觸碰紅線（原文）：</strong><br>{rls}</div>
  <div><h5 class="small" style="margin-bottom:4px">Design Implications 預定義設計含義（原文，直接對應 UX 規格）：</h5><ul class="clean small">{imps}</ul></div>
</div>""")
        out.append("</div>")

    # QC fixtures strip
    qc_lookup = build_qc_lookup(data["livingosReviewPersonas"])
    qph = p.get("qcPhones") or []
    found_q = [qc_lookup[q] for q in qph if q in qc_lookup]
    if found_q:
        pills = "".join(
            f'<span class="qc-pill"><strong>{esc(q["name"])}</strong>（{esc(q["as"])} · role <code>{esc(q["role"])}</code>）<br><code>{esc(q["phone"])}</code></span>'
            for q in found_q
        )
        grp_names = "、".join(sorted({q["group"] for q in found_q}))
        out.append(f"""
<div class="qc-strip">
  <strong>LivingOS 排定 QC／測試人物對照（組別：{esc(grp_names)}）：</strong>以下係 `livingos/hosts/aimeee.yaml` 的 <code>review.personas</code> 種子測試帳號（開發／測試環境用，<strong>唔係真實客戶個人資料</strong>；開發環境無 SMS gateway 時嘅登入方式見 LivingOS 手冊記錄，正式環境唔適用）：<br>{pills}
</div>""")
    body = "".join(out)
    if not body:
        return ""
    ev_bits = []
    if pids:
        ev_bits.append("personas.json 原型 id=" + "、".join(pids))
    if found_q:
        ev_bits.append("livingos/hosts/aimeee.yaml review.personas 測試帳號 ×%d" % len(found_q))
    ev = "；".join(ev_bits)
    summary = '<span>預定義原型與 QC 測試人物檔案</span>' + ui_kit.src_pills(["livingos"], with_tip=False)
    pill_row = '<div class="section-pills">' + ui_kit.src_pills(["livingos"], {"livingos": ev}) + '</div>'
    return ui_kit.fold(summary, pill_row + body, cls="canon-fold")


def persona_pre_canon_md(p, data):
    L = []
    for pid in p.get("personaCanonIds") or []:
        c = next((x for x in data["personas7"] if x["id"] == pid), None)
        if not c:
            continue
        L.append(f"**預定義 Persona 原型檔案（`docs/design/personas.json` · `{c['id']}` · monster `{c.get('monster','—')}`）**\n")
        L.append(f"- 名稱：**{c['name']}** ｜ 類別：{c.get('segment','')} ｜ 一句話：{c.get('tagline','')}")
        L.append(f"- 原話 quote：「{c['quote']}」")
        facts = c.get("facts", {})
        for k in ["Age", "Home", "Work", "Household", "Income", "Phone", "From", "Languages", "Day off", "Care", "Business", "Role in the app"]:
            if facts.get(k):
                L.append(f"- {k}：{facts[k]}")
        L.append(f"- 模擬週：{c.get('simulation_week', facts.get('Simulated week', ''))}")
        L.append("- Goals（原文）：" + "；".join(c.get("goals", [])))
        L.append("- JTBD（原文）：")
        for j in c.get("jtbd", []):
            L.append(f"  - {j}")
        L.append("- **Red Lines（原文紅線）**：" + "；".join(c.get("red_lines", [])))
        L.append("- **Design Implications（預定義設計含義原文）**：")
        for imp in c.get("design_implications", []):
            L.append(f"  - {imp}")
        L.append("")

    qc_lookup = build_qc_lookup(data["livingosReviewPersonas"])
    found_q = [qc_lookup[q] for q in (p.get("qcPhones") or []) if q in qc_lookup]
    if found_q:
        L.append("**LivingOS 排定 QC／測試人物對照**（`livingos/hosts/aimeee.yaml` `review.personas`；開發／測試種子帳號，非真實客戶個人資料）：")
        for q in found_q:
            L.append(f"- 組別 `{q['group']}`：{q['name']}（{q['as']}）· role `{q['role']}` · `{q['phone']}`")
        L.append("")
    return "\n".join(L)


def persona_stories_extra_html(p, data):
    fmap = data["fcodeNames"]
    tmap = data["tcodeNames"]
    t_refs = [s for s in data["stories19"] if s["id"] in (p.get("storyRefsT") or [])]
    b_map = {b["num"]: b for b in data["backendStories"]}
    b_refs = [b_map[n] for n in (p.get("storyRefsB") or []) if n in b_map and b_map[n].get("userStory")]
    if not t_refs and not b_refs:
        return ""
    out = ['<h4 style="margin-top:18px">預定義用戶故事與驗收條款（Pre-defined User Stories &amp; Accept Clauses）</h4><p class="small muted" style="margin:0 0 8px">以下 <code>Story T…</code> 出自 <code>reference-backend/docs/user-stories.md</code>（附 Figma 畫面代碼、畫面名稱與 Accept 驗收條款）；<code>§x.y</code> 出自 <code>livingos/docs/requirements/aimeee-backend-user-stories.md</code> 預定義需求原文。狀態與數字以各來源撰寫當時為準，同現行版本有差異嘅地方已喺正文標明。</p>']
    for st in t_refs:
        scr = resolve_screen_codes(fmap, tmap, st.get("screens", ""))
        states_html = f'<div class="sp-line"><strong>States 狀態機：</strong>{fmt(st["states"])}</div>' if st.get("states") else ""
        acc_html = f'<div class="story-accept"><strong>Accept 驗收條款：</strong>{fmt(st["accept"])}</div>' if st.get("accept") else ""
        api_html = f'<div class="sp-line"><strong>API：</strong>{fmt(st["api"])}</div>' if st.get("api") else ""
        out.append(f"""
<div class="story-pre">
  <div class="sp-head"><span class="sp-id">{esc(st["id"])}</span><strong>{esc(st["title"])}</strong><span class="status-mini">{esc(st["tranche"].split("·")[0].strip())}</span></div>
  <div class="sp-story">{esc(st["userStory"])}</div>
  <div class="sp-line"><strong>Screens 畫面（代碼＋畫面名稱）：</strong>{fmt(scr)}</div>
  {api_html}
  {states_html}
  {acc_html}
</div>""")
    for b in b_refs:
        rules = "".join(f"<li>{esc(r)}</li>" for r in b.get("sampleRules", [])[:5])
        out.append(f"""
<div class="story-pre" lang="en">
  <div class="sp-head"><span class="sp-id" style="background:#6D4AA8">§{esc(b["num"])}</span><strong>{esc(b["title"])}</strong><span class="status-mini">{esc(b["domain"])}</span></div>
  <div class="sp-story">{esc(b["userStory"])}</div>
  <ul class="clean small">{rules}</ul>
</div>""")
    ev = "Story T 系列合約故事 ×%d；LivingOS § 預定義後端域故事 ×%d" % (len(t_refs), len(b_refs))
    summary = (f'<span>預定義用戶故事與 Accept 驗收條款（Story T ×{len(t_refs)} · § 域故事 ×{len(b_refs)}）</span>'
               + ui_kit.src_pills(["livingos", "scope"], with_tip=False))
    pill_row = '<div class="section-pills">' + ui_kit.src_pills(["livingos", "scope"], {"livingos": ev, "scope": "Story T 附 Tranche T2–T5 合約分期標籤"}) + '</div>'
    return ui_kit.fold(summary, pill_row + "".join(out), cls="canon-fold")


def persona_stories_extra_md(p, data):
    fmap, tmap = data["fcodeNames"], data["tcodeNames"]
    t_refs = [s for s in data["stories19"] if s["id"] in (p.get("storyRefsT") or [])]
    b_map = {b["num"]: b for b in data["backendStories"]}
    b_refs = [b_map[n] for n in (p.get("storyRefsB") or []) if n in b_map and b_map[n].get("userStory")]
    if not t_refs and not b_refs:
        return ""
    L = ["**預定義用戶故事與驗收條款（Pre-defined User Stories & Accept Clauses）**\n"]
    for st in t_refs:
        scr = resolve_screen_codes(fmap, tmap, st.get("screens", ""))
        L.append(f"- **Story {st['id']} · {st['title']}**（{st['tranche']}）")
        L.append(f"  - 故事原文：*{st['userStory']}*")
        L.append(f"  - Screens（代碼＋畫面名稱）：{scr}")
        if st.get("api"):
            L.append(f"  - API：`{st['api']}`")
        if st.get("states"):
            L.append(f"  - States：{st['states']}")
        if st.get("accept"):
            L.append(f"  - **Accept 驗收條款**：{st['accept']}")
    for b in b_refs:
        L.append(f"- **§{b['num']} {b['title']}**（LivingOS 後端需求原文，{b['domain']}）")
        L.append(f"  - Story：*{b['userStory']}*")
        for r in b.get("sampleRules", [])[:5]:
            L.append(f"  - {r}")
    L.append("")
    return "\n".join(L)


def flow_step_text(st):
    scr = st.get("screen") or ""
    parts = []
    for k in ("action", "system", "offline", "phone"):
        v = st.get(k)
        if v and v != "—":
            parts.append(str(v))
    return scr, " ".join(parts)


def flow_status_pill(st):
    b = st.get("built")
    return f'<span class="status-mini">{esc(b)}</span>' if b else ""


def persona_flows_html(p, data):
    fids = p.get("flowIds") or []
    flows = [f for f in data["flows34"] if f["id"] in fids]
    if not flows:
        return ""
    pmap = {c["id"]: c["name"] for c in data["personas7"]}
    out = ['<h3>預定義目標流程對照（flows.json） <span class="en muted small">預定義 Flow Goals &amp; Triggers</span></h3><p class="small muted" style="margin:0 0 8px">以下流程目標（goal）同觸發（trigger）來自 <code>docs/design/flows.json</code> 嘅 34 條預定義目標流程。注意：每步旁邊嘅 <code>built</code> 標記係該模擬檔案撰寫當時（多數對應 2026 年中模擬週）嘅模擬評估狀態，<strong>並不等於 2027 年 1 月 Capacitor 嘅即時交付狀態</strong>；現行路由可達性請看步驟內 `/proto` 連結同後面「34 流程總表」。</p><div class="flow-spec-list">']
    for f in flows:
        pnames = "、".join(pmap.get(x, x) for x in f.get("personas", []))
        steps_lis = []
        for st in f.get("steps", []):
            scr, txt = flow_step_text(st)
            pill = flow_status_pill(st)
            steps_lis.append(f"<li><strong>{esc(scr)}</strong> {pill} {fmt(txt)}</li>")
        out.append(f"""
<div class="flow-spec-item">
  <div><span class="badge">{esc(f["id"])}</span> <strong>{esc(f["title"])}</strong></div>
  <div class="small" style="margin-top:5px"><strong>預定義目標 Goal（原文）：</strong>{esc(f.get("goal", ""))}</div>
  <div class="small muted"><strong>觸發 Trigger：</strong>{esc(f.get("trigger", ""))}</div>
  <div class="small muted">涉及人物：{esc(pnames)} · 模組：{esc("、".join(f.get("modules", [])))}</div>
  <ol>{"".join(steps_lis)}</ol>
</div>""")
    out.append("</div>")
    ev = "flows.json 34 條預定義流程入面本章引用 %d 條；內附 /proto 路由對照" % len(flows)
    summary = (f'<span>預定義目標流程對照 flows.json（本章引用 {len(flows)} 條）</span>'
               + ui_kit.src_pills(["livingos", "capacitor"], with_tip=False))
    pill_row = ('<div class="section-pills">' + ui_kit.src_pills(["livingos", "capacitor"], {"livingos": ev, "capacitor": "流程步驟內連結現行 /proto 路由；即時交付狀態以藍色路由連結與下方總表為準"}) + '</div>')
    return ui_kit.fold(summary, pill_row + "".join(out), cls="canon-fold")


def persona_flows_md(p, data):
    fids = p.get("flowIds") or []
    flows = [f for f in data["flows34"] if f["id"] in fids]
    if not flows:
        return ""
    pmap = {c["id"]: c["name"] for c in data["personas7"]}
    L = ["**預定義目標流程對照（`docs/design/flows.json`）**\n", "*註：`built` 狀態標記為該模擬流程檔撰寫當時之模擬評估紀錄，非當下線上實時狀態保證。*\n"]
    for f in flows:
        pnames = "、".join(pmap.get(x, x) for x in f.get("personas", []))
        L.append(f"- **Flow `{f['id']}` · {f['title']}**")
        L.append(f"  - 預定義目標 Goal：*{f.get('goal', '')}*")
        L.append(f"  - 觸發 Trigger：{f.get('trigger', '')}")
        L.append(f"  - 涉及人物：{pnames} ｜ 模組：{'、'.join(f.get('modules', []))}")
        for st in f.get("steps", []):
            scr, txt = flow_step_text(st)
            b = f" `[檔案 built={st['built']}]`" if st.get("built") else ""
            L.append(f"  - **{scr}**{b}：{txt}")
    L.append("")
    return "\n".join(L)


# ---------------- Curated current route reachability for 34 flows ----------------

FLOW_CURRENT = {
    "onboarding-family": (["/proto/account/profile", "/proto/sign-in", "/proto/join/[token]"], "部分可用", "登入、填檔案與家庭邀請流程喺現行路由存在；舊流程三句話 goal（3 分鐘成屋）為設計目標，完整清單見 T2 審核。"),
    "helper-handoff": (["/proto/helper/handover", "/proto/calendar/helper", "/proto/talk"], "現行路由存在", "交托／回覆與共享日程已有路由；三態 seen/question/decline（對應 spec question/cant_do）。"),
    "notice-to-calendar": (["/proto/calendar/inbox", "/proto/calendar"], "現行路由存在", "待確認收件匣（相片在上、建議日期在下、未確認唔入曆）喺現行 `/proto/calendar/inbox`。"),
    "p1-plan": (["/proto/admissions", "/proto/schools"], "部分可用／流程細節對照", "學校同升學中心路由存在；ePOA／紙本分開兩項同 DP 一校硬鎖為預定義規則需逐項核實 UI 強制程度。"),
    "interview-practice": (["/proto/admissions/practice"], "現行路由存在", "D4 界線（限直資／私立／國際家長主導遊戲）。"),
    "weekend-ai": (["/proto/chat", "/proto/play/activities"], "現行路由存在", "AI 對話與活動列表均存在，推薦卡可跳入流程。"),
    "course-enrol": (["/proto/courses/course/[id]", "/proto/play/[id]/enroll"], "現行路由存在（付款為模擬）", "課程詳情與報名步驟存在；實際收款目前為模擬機制（見 Capacitor 商業邊界）。"),
    "competition-register": (["/proto/matches/[id]/enroll", "/proto/matches/orders/[id]", "/proto/matches/mine/certs"], "現行路由存在（付款為模擬）", "多位參賽者一次報名、獨立票券、證書頁均存在。"),
    "task-pack": (["/proto/tasks", "/proto/tasks/[id]"], "現行路由存在", "L1 單一任務包；無 streak 無百分比；攰版／兄弟姊妹版屬 T3-2 預定義增強。"),
    "talent-profile": (["/proto/me/family-report"], "現行路由存在（強項觀察方向）", "D6 強項標籤方向；兒童人類圖定型標籤受 D2／O-12 限制。"),
    "pregnancy-today": (["/proto/parenting/pregnancy", "/proto/parenting/checkin"], "現行路由存在", "孕週頁與心情孕況打卡存在；週內容受 `signed_off` 醫護閘門限制。"),
    "birth-day": (["/proto/parenting/prep"], "部分可用（單卡聚合待補）", "待產清單與 birth-plan 已可用；`我要生喇` 離線一卡聚合電話／中文路線／宮縮計時屬預定義流程待接入設計。"),
    "baby-log": (["/proto/parenting/baby-log", "/proto/helper/log"], "現行路由存在", "寶寶日誌與姐姐 8 類 Log 已接通 `baby-logs`（含離線隊列）。"),
    "postpartum-mood": (["/proto/parenting/mood", "/proto/parenting/mum-log"], "現行路由存在", "EPDS 與媽媽私密日誌路由存在；臨床簽核帳戶真實性需確認。"),
    "advisor-safety": (["/proto/chat"], "現行路由存在", "安全分流先於回答規則已喺代碼 `_safety.ts` 確認。"),
    "exhibition-day": ([], "Phase 2 排除（Rev E 外）", "展覽模組 excluded from Rev E；`nav-unreachable.json` 明確註明 `expo` 不可達唔係缺陷；SOW 排除需書面同意。"),
    "merchant-ops": (["/proto/me/partner"], "商戶手機觸點有限（主體喺後台）", "商戶核心管理喺 `apps/partner` `/portal`（14 頁）；手機 `/proto` 只有入駐／投稿、目錄、訂單同 `/proto/staff` 核銷。"),
    "dse-results": (["/proto/teen/admissions", "/proto/admissions"], "部分可用／放榜專頁屬規格", "青少年 JUPAS 頁與家長升學頁存在；預定義專屬離線放榜 checker 同 48h 倒數卡多數屬流程規格細節。"),
    "foundation-event": ([], "預定義公共 Web 流程（未見專屬路由）", "免安裝海報 QR 短連結 H5 流程；現行公共目錄頁可瀏覽，但專屬公益 H5 短鏈格式需核實部署。"),
    "travel-plan": (["/proto/travel"], "現行路由存在（整合準備中）", "14 Dec F-12 修正後只顯示 Globaleur 單一夥伴 `準備中` 誠實卡，冇價錢冇外部連結；對接未建成。"),
    "typhoon-morning": (["/proto/calendar/suspension", "/proto/calendar/digest"], "現行路由存在（部分自動化待接）", "停課決定寫入真表；但 EDB 通告完整自動帶入、SMS 後備與醒覺時間推播屬預定義／需實測項目。"),
    "worry-to-support": (["/proto/me/children"], "手機專頁未接入（後端 Worries 端點在）", "後端 `Families/Children/Worries` CRUD 存在；169 條 `/proto` 路由無獨立 worry 頁（按 LivingOS 規則未算已交付）。"),
    "pregnancy-change": (["/proto/parenting"], "預定義流程規格（未見手機專頁）", "`/pregnancy/changes` 屬預定義命名空間，未見於現行 169 路由；`我哋有變化` 開關列為重要待實作需求。"),
    "home-today": (["/proto/home"], "現行路由存在（版式已更新）", "現行首頁為兩頁五列 16 模組＋今日重要卡＋本週計畫；商業上 Home 曾標為 Phase 2 teaser（O-45）。"),
    "helper-rest-day": (["/proto/helper/leave", "/proto/home/family-members/rest-day"], "部分可用（Swap 未接表單）", "Leave 頁現行只提交 `leave` 類型；完整 Swap 雙方同意同星期日指派阻擋 UI 屬預定義規格待接通。"),
    "overnight-items": (["/proto/calendar"], "部分可用／細節需實測", "跨午夜過夜項目（`end < start`）規則見預定義 `3.3`／`3.4`；UI 避免跨日誤標全日需實測。"),
    "role-landing": (["/proto/sign-in", "/proto/hub"], "現行代碼邏輯在", "`landingFor` 同 `routeDecision` 喺 `_roles/model.ts` 明確執行角色落點同深連結保留。"),
    "sign-out-handover": (["/proto/me/settings"], "部分可用／流程守則", "各角色設定頁可達；登出時未送 outbox 警告與共享手機歡迎語言規則為預定義守則。"),
    "staff-session": (["/proto/staff"], "核銷入口在（PIN 交更屬規格）", "`/proto/staff` 工作台在；`scan_only` 後端權限與 6 種 ScanResult 在，PIN 交更屬 flow 規格細節。"),
    "exhibitor-day": ([], "Phase 2 排除（展覽模組）", "展商 leads 掃碼與離線集客屬展覽／展會範圍，Rev E 排除。"),
    "lite-mode": (["/proto/me/settings"], "預定義規格（專屬畫面未見路由）", "後端早期有 `lite_mode` 欄位註記但手機頁未見；SMS 後備喺 T2-6 Accept 有列。"),
    "evening-digest": (["/proto/calendar/digest"], "預覽頁在（自動排程未接）", "`/proto/calendar/digest` 回傳真實按角色過濾摘要；LivingOS T2 審核指出 `DigestAsync` 無 scheduler、畫面註明「自動發送仲未接上」。"),
    "grandparent-pickup": (["/proto/grandparent"], "部分可用（語音轉錄屬規格）", "祖父母大字殼與回覆在；語音備註自動轉文字＋英文譯文聯動屬 flow 預定義設計。"),
    "talent-test": (["/proto/test"], "現行路由存在（限成人娛樂標籤）", "D2／D6 邊界：成人測試娛樂性標示，兒童不做人類圖／指紋定型報告。"),
}


def manual_front_sections_html(data, live_status):
    # Figma naming guide + f/t tables
    out = []
    out.append("""
<section id="sec-figma-guide">
  <h2 class="sec-title">Figma 畫面命名與代碼對照指南 <span class="en">Reference Figma by Screen Names</span></h2>
  <p class="sec-sub">本手冊所有對 Figma 嘅引用，<strong>連結文字一律用畫面／圖層名稱（原文保留，連簡繁字形都照抄，例如「首页-2」「20选择ai-妈妈」），而唔係網址 slug</strong>。撳連結會開啟本站 `/figma/&lt;slug&gt;.html` 審核頁；名稱旁邊細細粒嘅 monospace 字先係檔案 slug，方便工程師對返代碼目錄。想喺 Figma 原生檔案搵返個 frame，可以<b>直接複製引號內嘅名稱貼入 Figma 圖層搜尋（Cmd/Ctrl + F）</b>。</p>
  <div class="grid-2">
    <div class="card"><h4>Figma 檔案一：October 2026 redesign（現行工作稿）</h4>
      <p class="small">File key <code>RjjVVWYn25zPjN3RfJrUt8</code>；本站 <code>figma-route-map.json</code> 內建嘅 249 張審核畫面主要來自此檔案同最新功能匯出。檔案入面常見頁面包括 <code>v1.0 迭代一（7.3）</code>（node <code>2008:5347</code>，top-level 7）同 <code>v1.0</code>（node <code>0:1</code>，top-level 189、frames 111）——呢兩個頁名來自 <code>docs/build/figma.md</code>。</p>
      <p class="small">審核畫廊對應六大分頁：v1.0 Ready for dev（最多）、v1.0 迭代一（7.3）、Lion + Sun、育兒模組、Tasks、工具。</p></div>
    <div class="card"><h4>Figma 檔案二：Aimee v1.0原型 - 对外 (Copy)（8 月原始參考稿）</h4>
      <p class="small">File key <code>Zccqb2chXMrnCb6JzsqWVn</code>；版本見 <code>2393848675819693664</code>（last modified <code>2026-08-31T11:11:41Z</code>）。Home 原始參考 <code>4:2931</code> 同部分 <code>f0xx</code> 概念源自呢類早期基線。</p>
      <p class="small"><strong>三種客戶自家命名習慣並存</strong>（<code>figma.md</code> 原話 "Three naming habits live in one file — that is the customer's, not ours"）：<code>f001–f071</code>（原始 71 張主流程圖，例：<code>f001</code>＝「會員卡 (未開通 / VIP / SVIP / SSVIP)」）、<code>t2-xx…t5-xx</code>（33 個分 tranche 代碼，例：<code>t4-03</code>＝「掃描核銷（五種結果）」）、<code>bo-t2-xx…bo-t5-xx</code>（23 張後台畫面代碼）。</p></div>
  </div>
  <div class="callout-fallback"><p class="small" style="margin:4px 0"><strong>代碼來源小差異如實講：</strong><code>figma.md</code> 將 <code>t*-**</code> 描述為 Figma 檔案內新增嘅 33 個分 tranche 畫面，而 <code>reference-backend/docs/user-stories.md</code> 引言則寫「<code>tX-NN</code> = newly designed prototype screen where the Figma file had no frame」。兩份文件描述角度有出入；手冊下面統一列出代碼同對應畫面名稱（以 <code>frames.yaml</code>／合約故事 Screens 欄為準），畀設計同工程同事直接按名搵圖。</p></div>
  <h3>33 個分 Tranche 畫面代碼（t2-01 … t5-09）與畫面名稱對照</h3>
""")

    trows = []
    for code in sorted(data["tcodeNames"]):
        nm = data["tcodeNames"][code]
        tranche = code.split("-")[0].upper()
        trows.append(f"<tr><td><code>{esc(code)}</code></td><td><strong>{esc(nm)}</strong></td><td>{esc(tranche)}</td></tr>")
    out.append(f'<div class="table-wrap"><table class="tbl"><thead><tr><th>代碼</th><th>Figma／設計畫面名稱</th><th>Tranche</th></tr></thead><tbody>{"".join(trows)}</tbody></table></div>')
    out.append('<h3>71 個主流程 Figma 代碼（f001–f071）畫面名稱總表</h3>')
    frows = []
    for code in sorted(data["fcodeNames"]):
        nm = data["fcodeNames"][code]
        frows.append(f"<tr><td><code>{esc(code)}</code></td><td>{esc(nm)}</td></tr>")
    # split fcodes into 2-col pair table for compactness
    half = (len(frows) + 1) // 2
    paired = []
    for i in range(half):
        a = frows[i]
        b = frows[i + half] if i + half < len(frows) else "<td></td><td></td>"
        a_inner = a[len("<tr>"):-len("</tr>")]
        b_inner = b[len("<tr>"):-len("</tr>")]
        paired.append(f"<tr>{a_inner}{b_inner}</tr>")
    out.append(f'<div class="table-wrap"><table class="tbl"><thead><tr><th>代碼</th><th>畫面名稱（frames.yaml）</th><th>代碼</th><th>畫面名稱（frames.yaml）</th></tr></thead><tbody>{"".join(paired)}</tbody></table></div></section>')

    # Capacitor shell section
    lp = data["liveProbes"]
    out.append(f"""
<section id="sec-capacitor">
  <h2 class="sec-title">Capacitor 原生外殼、線上 <code>/mobile</code> 與離線邊界 <span class="en">Capacitor Shell &amp; Delivery Reality</span></h2>
  <p class="sec-sub">參考來源：<code>/Users/blee/src/aimeee/capacitor/README.md</code>、<code>APP-SOURCE.md</code>、<code>capacitor.config.*.json</code>、<code>offline/</code> 與原生 <code>ios-swift</code>／<code>android-java</code> 檔案，以及即時對 <code>https://aimeee.roadlogica.com</code> 做嘅 HTTP 探測。</p>
  <div class="grid-2">
    <div class="card"><h4>1. 呢個外殼係唯一官方原生路線（Expo 已退役）</h4>
      <p class="small">Owner 喺 <strong>2026-11-16</strong> 裁決：Expo／React Native 屬 legacy，呢個 Capacitor shell 先係原生 App，網頁應用先係產品本身（"The site is the product; the app is the wrapper"）；舊 Expo 家庭 App 源碼 <code>apps/mobile</code> 已喺 <strong>2026-11-17</strong> 從 repo 刪除。舊 LivingOS／audit 文件引用 <code>/me/…</code>、<code>/discover/…</code> 等 Expo 路由或 <code>apps/mobile</code> 審計（<code>t2-walkthrough</code> 等）一律視為歷史資料，本手冊只引用現行 <code>/proto</code>。</p>
      <p class="small"><strong>兩個商店 ID 唔同係刻意嘅：</strong>iOS bundle id 係 <code>hk.aimeee.app</code>（沿用 App Store Connect 記錄 <code>6828077444</code> 同簽名 profile，直接取代舊 Expo App，唔使開新商店條目）；Android package name 則係 <code>com.aimeee.app</code>（Play 商店一經上傳唔改得，<code>scripts/prepare-android.sh</code> 負責將佢 patch 入生成嘅 Android project，而 <code>capacitor.config.json</code> 保留 iOS id）。顯示名稱同圖示統一 Aimeee。</p></div>
    <div class="card"><h4>2. 載入 remote <code>/mobile</code>：網頁更新唔使過商店審批</h4>
      <p class="small"><code>server.url</code> 指向 <code>https://aimeee.roadlogica.com/mobile</code>（<code>appSource: "remote"</code>），而 Next.js <code>apps/prototype</code> 設咗 <code>basePath: '/mobile'</code>——所以代碼入面寫嘅 <code>/proto/home</code>，喺瀏覽器同 Capacitor WebView 入面實際完整網址係 <strong><code>https://aimeee.roadlogica.com/mobile/proto/home</code></strong>！呢個就係點解本手冊藍色帶 ↗ 嘅路由晶片會連去 <code>/mobile/proto/…</code>（全部 139 條非參數路由已逐一實測 HTTP 200 並且無轉址）。</p>
      <p class="small">Capacitor 版本係 <strong>Capacitor 8</strong>（<code>@capacitor/core ^8.6.2</code> 等）；用到嘅原生外掛包括 <code>@capacitor/app</code>、<code>@capacitor/haptics</code> 同對話鍵盤控制嘅 <code>@capacitor/keyboard 8.0.6</code>（LISTEN-037 記錄）。原生 project（<code>ios/</code>、<code>android/</code>）由 <code>prepare-ios.sh</code>／<code>prepare-android.sh</code> 生成，手改生成目錄會被覆寫。</p></div>
    <div class="card"><h4>3. Dynamic Island 安全區：點解由網頁處理而唔係外殼</h4>
      <p class="small"><code>ios.contentInset: "never"</code> 令 WebView 由螢幕最頂一直延伸到最底（edge-to-edge，喺狀態列同 Dynamic Island 底下穿過）；外殼配合 <code>viewport-fit=cover</code>（喺 <code>apps/prototype/src/app/layout.tsx</code> export），將裝置安全區經 <code>env(safe-area-inset-*)</code> 發放俾網頁 CSS，所有畫面喺 <code>globals.css</code>「THE PHONE'S OWN INSETS」自己留出 padding。</p>
      <p class="small"><strong>設計原因：</strong>首頁等畫面嘅珊瑚橙紫漸變帶必須延伸喺 Dynamic Island 後面（band 係設計一部分）；如果外殼將成個 WebView 推落嚟，黑丸上面就會留一條突兀嘅純色帶。底部手勢條則加 <code>env(safe-area-inset-bottom)</code>，令最後一行同 pinned CTA／底欄唔會貼住手勢線。Pinch zoom 關閉（<code>maximumScale: 1</code>、<code>userScalable: false</code>）；狀態列文字預設白色，單頁可標 <code>data-status-bar="dark"</code> 轉深色（<code>_components/native-feel.tsx</code>）。</p></div>
    <div class="card"><h4>4. 「底欄翹高／彈跳」嘅真正元凶與雙重防彈鎖</h4>
      <p class="small"><code>capacitor/README.md</code> 直接解釋咗你之前截圖見到嘅 bottom bar 「hiking up」現象：iOS WebView 橡皮筋拉伸（rubber-band）發生喺 <code>UIScrollView</code> 上，會將成個內容層<strong>連同裏面所有 <code>position: fixed</code> 嘅 bar 一齊拉長移位</strong>；而 CSS 嘅 <code>overscroll-behavior: none</code> 要 WKWebView 16+ 先食，單靠 CSS 唔夠穩。</p>
      <p class="small">所以外殼喺原生層雙重落鎖：iOS 用 <code>ios-swift/BouncingBridgeViewController.swift</code> 將 scroll view <code>bounces = false</code>；Android 用 <code>android-java/NoBounceActivity.java</code> 設 <code>OVER_SCROLL_NEVER</code>，配合網頁 <code>overscroll-behavior: none</code>。Android 檔案註釋仲保留咗 owner 喺 2026-11-30 嘅原話：<code>「when I scroll up or down to the end and swipe again, the screen turns to jello」</code>——Android API 24–32 有邊緣 stretch glow、API 33+ 拉伸成個內容層，而 <code>overscroll-behavior: none</code> 要 WebView 140+ 先支援，app 嘅 <code>minSdk</code> 卻係 24，所以必須喺原生 <code>MainActivity</code> 設 <code>OVER_SCROLL_NEVER</code>。iOS 個 ViewController 亦將 WebView 設成透明（<code>isOpaque = false</code>、背景 <code>.clear</code>），並喺 <code>OfflineNavigationDelegate</code> 忽略 <code>NSURLErrorCancelled</code>（唔係真正斷網），只在未載入過 remote 頁且 URL 屬於 remote 前綴嘅首次失敗先觸發離線頁。<br><strong>原生觸感與狀態列程式碼核實（<code>_components/native-feel.tsx</code>）：</strong>插件只在 <code>Capacitor.isNativePlatform()</code> 為 true 時先載入（瀏覽器同截圖 gate 永不載入）；Haptics 遵守「MEANINGFUL ACTIONS ONLY」——只喺選擇器 <code>[data-haptic="true"], button[type="submit"], .gradient-cta</code> 上、觸控 <code>pointerdown</code>（非 mouse）且非 disabled 時發出 <code>ImpactStyle.Light</code>，<strong>普通分頁與路由連結保持安靜唔震動</strong>。狀態列用 <code>SystemBarsStyle.Light</code>（深色圖示配淺色背景）為預設，標示 <code>data-status-bar="dark"</code> 時轉 <code>Dark</code>（淺色圖示配深橙／深色背景），由 <code>MutationObserver</code> 監聽屬性即時更新。</p></div>
  </div>
  <h3>離線分三層睇：外殼離線頁 ≠ 離線功能數據（最容易混淆嘅地方）</h3>
  <div class="table-wrap"><table class="tbl"><thead><tr><th>層次</th><th>做緊乜</th><th>唔做緊乜（重要邊界）</th></tr></thead><tbody>
    <tr><td><strong>層一：原生離線外殼頁（Fallback shell）</strong><br><code>offline/index.html</code> → <code>www/index.html</code></td><td>自包含零外部依賴（冇外部 script／CSS／字體／圖片／Next.js runtime）嘅靜態頁。只喺<strong>初次主頁載入遇到 main-frame 網絡失敗</strong>時彈出，帶住經嚴格驗證嘅 HTTPS <code>/mobile</code> <code>return</code> 參數（存 <code>sessionStorage</code>，核對必須係 production origin 且路徑以 <code>/mobile</code> 開頭，拒絕其他 origin 或自訂 scheme），顯示目標路由同「Retry 重試」連結（保留 query 同 hash）。</td><td><strong>唔係</strong> App 畫面或數據嘅離線副本、<strong>唔保存草稿</strong>。一旦遠端頁已載入，之後頁內導航出錯唔會自動換成呢張 fallback（避免摧毀已載入頁面嘅記憶體狀態同草稿）。</td></tr>
    <tr><td><strong>層二：離線外殼包更新與原子回滾</strong><br><code>AppShell</code> 插件＋<code>AppUpdateMonitor</code></td><td>經 <code>/api/system/app-shell-manifest</code> 發佈離線包（確定性 stored ZIP，只含 <code>shell.properties</code>＋<code>index.html</code> 兩個檔）。原生下載驗證 ZIP SHA-256（8 MiB 上限、CRC-32、路徑安全）、HTML SHA-256（2 MiB 上限）後解壓入暫存目錄，用<strong>原子改名</strong>切換 active 狀態，保留 <code>previous</code> 一份供即時 rollback；啟動或顯示前重新驗證 active，損毀自動退回 previous 或 factory 包。Web 新版本就緒時 <code>AppUpdateMonitor</code> 提議 <code>New version ready — Reload</code>；外殼包更新 <code>Offline shell update — Install</code> 喺背景安裝<strong>唔會 reload 或轉走現行 WebView 頁面</strong>。</td><td>Reload 永遠係用戶動作，並且要等輸入框／可編輯區<strong>冇正在輸入</strong>同<strong>冇影片播放緊</strong>先提示；安裝失敗保留舊包；無舊版 <code>AppShell</code> 插件嘅原生舊 binary 只可以做網頁更新檢查，新增插件本身要出一次新 APK／IPA。文件明言 SHA-256 係防損毀與綁定 manifest，唔等於獨立代碼簽署，信任邊界係 HTTPS 同 server 發佈控制。</td></tr>
    <tr><td><strong>層三：App 內業務離線能力（D7）</strong><br>票券、紅旗卡、日誌佇列、姐姐 outbox</td><td>寶寶日誌經 <code>useOfflineMutation</code> 離線排隊，<code>startedAt</code> 記低撳掣一刻；姐姐 tick／ack／note 入 <code>helper_outbox_v1</code> 網絡恢復先 flush（4xx rollback）；門票 QR 離線出示；紅旗警號卡同緊急電話本機預載。</td><td>單機離線時其他家庭成員裝置當然未即時見到（要等同步）；離線核銷狀態 <code>offline_pending</code> 唔可以當成已入帳 <code>ok</code> 顯示；未同步 outbox 喺登出前要有保留或警告守則。</td></tr>
  </tbody></table></div>
  <div class="card" style="margin-bottom:18px"><h4>原生離線頁面嘅真實字句（<code>capacitor/offline/index.html</code> 原文，已用 Node 測試驗證）</h4><p class="small">標題 <code>Aimeee — 離線</code>；主標題 <strong>「暫時未能連線」</strong>；內文 <strong>「Aimeee 需要網絡才能開啟完整內容。此離線頁面不是應用程式的離線副本；連線後可返回你原本開啟的頁面。」</strong>；按鈕 <strong>「重新連線」</strong>；底註 <strong>「輸入中的內容不會由這個頁面保存。請在網絡恢復後繼續。」</strong>。呢段原文直接證明咗「離線頁 ≠ 離線資料」嘅設計界線係寫喺用戶可讀文案入面，而唔止係工程師註釋。詳見手冊底部 <a href="ux-flows.html#cap-proof">視覺流程與證據頁 Capacitor 專節</a>（附程式碼片段同 4/4 測試通過紀錄）。</p></div>
  <h3>即時 HTTP 探測結果（2027-01-01 香港時間實測線上伺服器）</h3>
  <div class="table-wrap"><table class="tbl"><thead><tr><th>探測網址</th><th>HTTP 狀態</th><th>實測結果解讀</th></tr></thead><tbody>
""")
    probe_notes = {
        "https://aimeee.roadlogica.com/mobile": "回傳 `Aimeee 1.0 原型` 頁面（200），即 Capacitor 載入入口正常。",
        "https://aimeee.roadlogica.com/mobile/proto/home": "直接回 200 無轉址；同時我哋批次實測咗全部 **139 條非參數 `/proto` 路由**（加 `/mobile` 前綴）**139／139 全部回 HTTP 200 且 final path 完全一致**。",
        "https://aimeee.roadlogica.com/mobile/proto/calendar/helper": "姐姐日程家長頁 200 在線。",
        "https://aimeee.roadlogica.com/mobile/proto/parenting": "育兒中心 200 在線。",
        "https://aimeee.roadlogica.com/mobile/proto/wishes": "改善意見許願池 200 在線。",
        "https://aimeee.roadlogica.com/api/system/app-shell-manifest": "回 200 JSON：`version: 0.3.0`、`build: 77`、`stamp: 261213`、`environment: Development`、`packageAvailable: true`，並附 `offline-shell-77.zip` 下載路徑——即外殼離線包目錄校驗通過可提供下載。",
        "https://testflight.apple.com/join/undNrH1H": "TestFlight 公開邀請連結回 **200**（Join the Aimeee beta 頁面可達）。",
        "https://aimeee.roadlogica.com/privacy": "⚠️ **仍然回 HTTP 404**！LivingOS T6 於 12 月 13 日發現嘅商店私隱政策 URL 404 問題，今日實測**仍未修復**——而兩間商店後台填嘅正正係呢個網址，屬上架阻斷級風險。",
        "https://aimeee.roadlogica.com/terms": "⚠️ **仍然回 HTTP 404**！服務條款 `/terms` 同樣未發佈成功（`T6` 指出早前發佈目標主機退役後冇咗發佈路徑）。",
    }
    for u, note in probe_notes.items():
        st = lp.get(u, {}).get("status")
        pill_cls = "verified" if st == 200 else "in_progress"
        out.append(f'<tr><td><code>{esc(u)}</code></td><td><span class="status-mini {pill_cls}">{esc(st)}</span></td><td>{fmt(note)}</td></tr>')
    out.append("""</tbody></table></div>
  <div class="callout-fallback">
    <h3>商業收款、登入同自動摘要嘅「現實邊界」（勿對外過度承諾）</h3>
    <ul class="clean">
      <li><strong>示範付款而非真扣錢</strong>：LivingOS T4 與跨模組核實指出當時唯一 payment provider 為 <code>SimulatorPaymentProvider</code>（production 環境會答 <code>503 payment.unavailable</code>），但介面選項仍展示 WeChat Pay／Apple Pay／信用卡·銀聯；會員亦只有模擬開通（<code>simulate</code>）冇真實購買扣款。手冊及任何給媽媽睇嘅文案喺真支付未上線前必須標明示範性質。</li>
      <li><strong>SMS gateway 未接</strong>：Development 環境 OTP request 會成功但 <code>delivered: false</code>（真實號碼回 <code>503 auth.otp_gateway_unavailable</code>，測試用開發驗證碼登入）——呢個係開發測試環境設定，正式發佈前必須接通真 SMS gateway 並驗證費率與濫用防護。</li>
      <li><strong>晚間摘要自動排程未接</strong>：現行 <code>/proto/calendar/digest</code> 頁面確實由 server <code>GET …/notifications/digest</code> 即時按角色生成摘要（最多 12 行＋安靜時段），但 LivingOS T2 審核指出 <code>NotificationService.DigestAsync</code> 只有預覽端點一個 caller、<strong>冇排程器（scheduler）</strong>，畫面本身亦註明「自動發送仲未接上」。所以手冊描述佢為「晚間摘要預覽／按需生成」，唔誇大成每晚自動推送。</li>
    </ul>
  </div>
</section>""")

    # New Scope / Rev E / Phase 2 section
    trows = "".join(f"<tr><td><strong>{esc(t)}</strong></td><td>{esc(m)}</td><td>{d}</td><td><code>{esc(c)}</code></td><td>{esc(note)}</td></tr>" for t, m, d, c, note in TRANCHE_MODULES)
    out.append(f"""
<section id="sec-scope">
  <h2 class="sec-title">New Scope、Rev E 合約範圍與 Phase 2 邊界 <span class="en">Commercial Scope &amp; New Scope Additions</span></h2>
  <p class="sec-sub">參考來源：<code>docs/design/design-doc.md</code>／<code>.zh.md</code>、<code>docs/requirements/phase-2.md</code>、<code>feature-inventory.md</code>，以及 LivingOS <code>docs/manual/aimeee/README.md</code> 與 <code>T0-T6-reaudit.md</code>。呢一節回答一個好實際嘅問題：<b>畫面喺手機開到，唔代表佢喺合約收款範圍入面；反之報價寫咗做，亦唔代表今日手機畫面做得齊。</b></p>
  <div class="card">
    <h3 style="margin-top:0">合約 QT-AIMEEE-RL-2026-001 Rev E：金額、人天與三期收款</h3>
    <p>合約涉及 <strong>17 個功能模組</strong>，由 Tranche 2 到 Tranche 6 建置（Tranche 1 設計階段同 M1 基礎已交付）。簽署日期係 <strong>2026-10-19</strong>，雙方簽署人為 Road Logica 董事 Bernard Lee 與 Aimeee CEO &amp; Founder <strong>Lainey Wong</strong>（T0–T6 reaudit 核對 <code>schedule.json</code> 簽署頁）。發出日期有輕微文檔差異：<code>schedule.json</code> 記 <code>2026-10-14</code>，而 <code>design-doc.md</code>／<code>phase-2.md</code> 寫 <code>2026-10-13</code>——兩個來源日期並列如實記錄。</p>
    <p>人天與金額：<strong>T2 41 人天（HKD 135,300）· T3 37 人天（HKD 122,100）· T4 31 人天（HKD 102,300）· T5 23 人天（HKD 75,900）· T6 20 人天（HKD 66,000）＝ 合共 152 人天 / HKD 501,600</strong>；加已交付 T1（HKD 30,000）全約固定金額 <strong>HKD 531,600</strong>（HKD 3,000 每人天＋10% 項目管理費）。</p>
    <div class="table-wrap"><table class="tbl"><thead><tr><th>期數</th><th>比例與金額</th><th>觸發條件</th><th>設計與驗收含義</th></tr></thead><tbody>
      <tr><td>P1</td><td>40% · HKD 212,640</td><td>簽署報價（Week 1 開始）</td><td>報價 2026-10-19 已簽（tracker 快照狀態欄舊仍寫 due/planned——tracker 係 10-19 快照未更新）。</td></tr>
      <tr><td><strong>P2</strong></td><td><strong>30% · HKD 159,480</strong></td><td><strong>T2 與 T3 驗收（原計 Week 3 尾）</strong></td><td>正正因為呢筆錢喺驗收先付，LivingOS 先要求「按功能＋Tranche 附真實證據」嘅手冊，而唔係一疊無索引截圖。</td></tr>
      <tr><td><strong>P3</strong></td><td><strong>30% · HKD 159,480</strong></td><td><strong>T4–T6 驗收及商店提交（原計 Week 6 尾）</strong></td><td>商店提交亦需要真實可用私隱／條款 URL——連結上面 Capacitor 節嘅 <code>/privacy</code>、<code>/terms</code> 404 實測缺口。</td></tr>
    </tbody></table></div>
    <h4>17 個合約模組與 LivingOS 交付證明手冊章節對照</h4>
    <div class="table-wrap"><table class="tbl"><thead><tr><th>Tranche</th><th>合約模組</th><th>人天</th><th>LivingOS 手冊章節檔名（在 livingos/docs/manual/aimeee/）</th><th>UX 對應重點</th></tr></thead><tbody>{trows}</tbody></table></div>
    <p class="small muted">T0 係 Week 1 前 readiness 五項關卡（T0-1 報價簽署 ✅；T0-2 O-1…O-6 決定已裁但 <code>pendingAcceptance: true</code> 待 Aimeee 接受 ⚠️；T0-3 owner 開發者／支付商戶／主機帳戶內容數據 ❌ blocker；T0-4 設計合約創辦人簽核 ❌；T0-5 O-11／O-12 ❌），並非功能模組；T1 設計階段已交付（HKD 30,000），但設計合約文件本身版本 1.2 仍標示 "for the founders' sign-off" 未簽（T0–T6 §3–§4 核實）。</p>
  </div>

  <h3>M1「新增 New Scope」：2026 年 10 月 13 日應 Aimeee 要求加入 Rev E 嘅兩個模組</h3>
  <p>呢兩個係 <code>design-doc.md</code> 白紙黑字標明 <em>"Added to M1 at Aimeee's request on 13 October 2026"</em> 嘅額外新範圍，立於「8 個垂直行業 lead-referral 轉介模式」（B-zh p17–18）之上，當時預計 Week 2 尾交一頁式畫面清單、Week 3–5 建 MVP：</p>
  <div class="grid-2">
    <div class="card"><h4>T5-4 · 理財轉介 Financial-planning referral（3 人天）</h4>
      <p class="small"><strong>合約範圍原文含義</strong>：理財夥伴名單（財務策劃師、保險公司、教育儲蓄計劃）、附<strong>明確同意（explicit consent）</strong>嘅查詢表格、將查詢 lead 交予夥伴以及轉介追蹤（referral tracking）。<strong>只做轉介（Referral only）</strong>：App 本身絕對唔提供財務建議，合作夥伴自行持有相應牌照。</p>
      <p class="small"><strong>預定義合約故事 T5-4 私隱細則</strong>：畫面代碼 <code>t5-08</code>「理財轉介」；<code>Accept</code> 寫明 <strong>lead 保留 30 日後到期</strong>（lead 保留 30 日到期），以及 <strong>marketing 推廣同意與 referral 轉介同意必須分開，而且預設關閉（預設 unticked）</strong>。</p>
      <p class="small"><strong>現實狀態差異</strong>：LivingOS 12 月 13 日審核實測當時家庭手機係 <strong>0 個畫面</strong>（截圖 <code>fig12</code> 係用嚟證明「冇」嘅 404 頁），冇自己的轉介 endpoint（只有空表 <code>cost_plans</code>／<code>cost_facts</code>），並註明契約後續亦收窄（G-169 冇轉介卡、G-170 延後）。而現行 169 條 <code>/proto</code> 路由亦無專屬理財轉介頁——屬<strong>合約曾列 provisional 新增、產品實際未落地／延後</strong>狀態，必須由 Owner 同 Aimeee 確認最終商業去向。</p></div>
    <div class="card"><h4>T5-5 · 請工人姐姐 Hire a domestic helper（6 人天）</h4>
      <p class="small"><strong>合約範圍原文含義</strong>：由<strong>持牌僱傭中介（licensed employment agencies）</strong>提供工人名單，設篩選條件（經驗 experience、技能 skills、語言 languages、可到職日期 availability、合約狀態 contract status）、shortlist 收藏心水、聯絡中介、為 Aimeee 佣金做轉介追蹤（commission referral tracking），以及後台嘅中介機構入駐（agency onboarding in back office）。</p>
      <p class="small"><strong>合約紅線</strong>：Aimeee 只做資訊同轉介平台，<strong>唔以職業介紹所（EA）身分自己營運配對或收佣中介費以外嘅安置服務</strong>（見 <code>outOfScope</code>「以職業介紹所身分營運」排除）。現行首頁第 2 頁有「僱傭」入口連去 <code>/proto/employment</code>（已核實在 169 路由中），但同完整 T5-5 中介配對與佣金系統唔可以畫等號。</p>
      <p class="small"><strong>畫面代碼 T5-5 自註</strong>：合約畫面清單寫 <code>t5-09</code>「需求表（配對由合作中介提供——<strong>畫面與流程未有 Figma，屬新需求 provisional</strong>）」——直接證明呢個 New Scope 冇現成 Figma 圖可照抄，規格源自需求文件；12 月 13 日 LivingOS 審核亦記錄家庭 App 半邊冇專屬配對端點。</p></div>
  </div>

  <h3>Phase 2 泊車範圍（明確唔喺 Rev E 報價內，設計保留供第二期報價）</h3>
  <p class="small">原則（<code>phase-2.md</code> 原文）：<em>Nothing was deleted and nothing is hidden</em>——設計頁保留喺 design hub 但掛 <code>Phase 2</code> 標籤，一眼睇得見商業邊界而唔使將未完成定價嘅嘢偽裝成 M1 交付。</p>
  <div class="table-wrap"><table class="tbl"><thead><tr><th>泊車項目</th><th>設計位置／代碼證據</th><th>商業範圍與現行狀態解讀</th></tr></thead><tbody>
""")
    for item, where, why in PHASE2_PARKED:
        out.append(f"<tr><td><strong>{esc(item)}</strong></td><td>{fmt(where)}</td><td>{fmt(why)}</td></tr>")
    out.append("""</tbody></table></div>
  <h3>合約 outOfScope 與「M1 之後才做」清單</h3><ul class="clean">""")
    for s in OUT_OF_SCOPE_AND_DEFERRED:
        out.append(f"<li>{fmt(s)}</li>")
    out.append("""</ul>
  <div class="callout-save">
    <h3>規模落差嘅誠實背景（點解範圍同驗收經常扯皮）</h3>
    <p class="small" style="margin:4px 0">LivingOS <code>phase-2.md</code> 記錄咗一個好值得記低嘅數字：截至 2026-10-13 合約訂立時，設計規格已有 <strong>149 張畫面（<code>screens/index.json</code>）</strong>，而 T2–T6 全包只有 <strong>152 人天</strong>——平均一個人天要交付一個畫面連後端、測試同項目管理；另外當時有 <strong>174 個驗收場景</strong>（只寫籠統「acceptance tests」）同 <strong>7 個 persona 一週模擬</strong>（正正對應 <code>personas.json</code> 七個角色嘅 <code>simulation_week</code>！）。今日（2027-01-01）現行 <code>/proto</code> 路由已擴到 <strong>169 條</strong>（頁面數遠多於舊 149 嘅定義口徑）。未計價嘅「保障工作量」當時亦列明：邊界條件 gate（約 80 項發現）、Figma 保真帳（當時記錄 720／1081／702 三種口徑待對帳）、Wave 2 第二輪評審、以及臨床文案草擬（quote 只包 Aimeee 提供臨床簽核人，未包撰寫人）。呢個就係點解 LivingOS 強調按功能同 Tranche 做交付證明。</p>
  </div>
  <h3>LivingOS 對「已交付」嘅四條鐵規（本手冊採用嘅證據標準）</h3>
""")
    for title, body in PROOF_OF_DELIVERY_RULES:
        out.append(f'<div class="card" style="margin-bottom:10px"><h4>{esc(title)}</h4><p class="small" style="margin:0">{fmt(body)}</p></div>')
    out.append("""<p class="small">LivingOS 手冊總共 36 章（18 對前端／後端章節對應上表 17 個合約模組，其中商戶同 Aimeee 後台拆做兩對），加一份跨章節核對 <code>T0-T6-reaudit.md</code>。12 月 13 日總綱記錄 18 個前端章節引用 188 張磁碟實存圖；當時後端 18 章合計有 95 行標 ❌「有 handler／測試／字串但冇畫面叫」嘅未交付行——呢個數字係 12 月 13 日快照，今日個別模組已有進展，但「按畫面 caller 核實交付」嘅方法論一直有效。</p></section>""")

    # Persona disambiguation & mapping section
    pmap = {p["id"]: p["name"] for p in data["personas7"]}
    out.append("""
<section id="sec-canon-guide">
  <h2 class="sec-title">三種「人物」徹底分清：預定義 Persona、QC 種子帳號與真人評審 <span class="en">Persona Disambiguation</span></h2>
  <p class="sec-sub">項目文件入面「Agnes」「Karen」「Connie」等名字出現喺唔同層次。搞清楚呢個對照表，就唔會將虛構設計角色、測試登入帳號同畀意見嘅真人評審溝埋一齊。</p>
  <div class="grid-3">
    <div class="card"><h4>第一層：7 個預定義設計 Persona</h4><p class="small">檔案：<code>aimeee/docs/design/personas.json</code>（<code>hoiyi</code>、<code>karen</code>、<code>agnes</code>、<code>raymond</code>、<code>mei</code>、<code>joy</code>、<code>connie</code>）。每個有家庭背景、quote、JTBD、pains、red_lines、design_implications 同<strong>模擬一週（simulated week）</strong>。佢哋係<strong>虛構設計原型</strong>（個別數字註明 fictional），用嚟模擬一整週嘅決策與情緒，唔係真實用戶訪談樣本統計。</p></div>
    <div class="card"><h4>第二層：LivingOS 排定 QC 測試人物</h4><p class="small">檔案：<code>livingos/hosts/aimeee.yaml</code> 嘅 <code>review.personas</code>。共 <strong>{len(data["livingosReviewPersonas"])} 個組別、{sum(len(g.get("people", [])) for g in data["livingosReviewPersonas"])} 個帳號</strong>（5 個家庭組別陳家／劉家／何家／曾家／黃家共 18 人、1 個機構組別流光芭蕾舞學院 3 人、1 個後台組別 8 人——4+4+4+4+2+3+8＝29 人，7 個組別），電話喺 <code>+852 9000 00xx</code> 區段，係喺開發／測試環境種子化俾人登入真實 App 行流程擷取證據嘅<strong>測試身份</strong>。佢哋嘅姓名同家庭結構刻意對齊第一層嘅設計 persona！</p></div>
    <div class="card"><h4>第三層：真人評審者（Evaluators）與 Owner</h4><p class="small">審查平台留言來自六位真人（<code>ux-story-audit-20261117</code> 對 <code>spec/comments.yaml</code> 當時統計 95 條留言＋94 條回覆）：<strong>Agnes</strong>（當時 47 條留言）、<strong>Mable</strong>（24）、<strong>April</strong>（9）、<strong>Edwin</strong>（6）、<strong>Charmaine</strong>（6）、<strong>KM</strong>（3），另加 Bernard（owner）本人手機發現（<code>ux-audit-notes.md</code> 35 條 <code>U-xxx</code> 筆記）同客戶交付。記住 <code>LISTEN-015</code>：「Edwin、Agnes、Bernard 只係評審者（evaluators）唔係用戶」。</p></div>
  </div>
  <h3>七個預定義設計 Persona ↔ LivingOS 排定家庭／機構 ↔ 本手冊章節</h3>
""")
    # mapping rows with explicit links to our chapters
    mapping_spec = [
        ("hoiyi", "陳家", "Hoiyi（admin）、Ken（co_parent）、Joy（helper）、婆婆（grandparent）", "9000 0001–0004", "p1"),
        ("karen", "劉家", "Karen（admin）、Marcus（co_parent）、陳姐（confinement_nanny）、嫲嫲（grandparent）", "9000 0005–0008", "p2"),
        ("agnes", "何家", "Agnes（admin）、Dennis（co_parent）、Siti（helper）、強哥（driver）", "9000 0009–0012", "p3"),
        ("mei", "黃家", "美玲（admin）、婆婆（grandparent）", "9000 0017–0018", "p4"),
        ("raymond", "曾家", "Raymond（co_parent）、Winnie（admin）、Daisy（teen）、Kelvin（teen）", "9000 0013–0016", "p5"),
        ("joy", "陳家", "Joy（helper，陳家第 3 位成員）——同時亦關聯 Lite mode 流程", "9000 0003", "p6"),
        ("connie", "流光芭蕾舞學院（機構組別）", "Connie（org_owner）、黃老師（org_teacher）、阿文（org_scan 標籤／後端 scan_only）", "9000 0019–0021", "p12"),
    ]
    out.append('<div class="table-wrap"><table class="tbl"><thead><tr><th>預定義 ID 與姓名</th><th>原話 Quote</th><th>LivingOS 排定組別</th><th>組內成員與角色</th><th>測試電話區段</th><th>手冊章節</th></tr></thead><tbody>')
    for pid, grp, ppl, phr, anchor in mapping_spec:
        c = next(x for x in data["personas7"] if x["id"] == pid)
        out.append(f"<tr><td><code>{esc(pid)}</code><br><strong>{esc(c['name'])}</strong></td><td>「{esc(c['quote'])}」</td><td>{esc(grp)}</td><td>{esc(ppl)}</td><td><code>{esc(phr)}</code></td><td><a href=\"#{anchor}\">去 P{esc(anchor[1:])} 章 →</a></td></tr>")
    out.append("""</tbody></table></div>
  <p class="small muted">補充：第 7 個組別「Aimeee 後台」8 個測試帳號（90000101–90000108）對應 P13 後台 8 角色；其餘角色殼如陪月（見 P08）、祖父母（見 P09）、司機（見 P10）同驗票員（見 P11）分別由上面各家庭／機構組別內嘅成員帳號擔任測試載體。曾家入面 Winnie（媽媽）係 <code>admin</code>、Raymond（爸爸）係 <code>co_parent</code>，證明測試組合同樣涵蓋「爸爸做共同家長、媽媽做主帳號」嘅家庭配置。</p>
  <div class="callout-bound">
    <h3>三個同名陷阱必須避開</h3>
    <ul class="clean">
      <li><strong>Agnes 有三重身份：</strong>① 預定義虛構角色 <code>agnes</code>（Agnes Ho 何雅詩，40 歲前律師三孩媽，住九龍塘，女兒叫 Chloe）；② 真人評審者 Agnes（畀設計同產品裁決意見嘅人，例如訂低 L1 任務包、D 系列裁決）；③ LivingOS 何家測試帳號 <code>Agnes</code>（電話 <code>+852 9000 0009</code>）。喺手冊引用裁決時我哋寫「Agnes 裁決」（指決策者／評審意見），引用家庭結構時寫「設計 persona <code>agnes</code>」。</li>
      <li><strong>Connie 有兩個完全唔同嘅角色：</strong>① 預定義商戶 persona <strong>Connie Yip 葉詠詩</strong>（芭蕾舞學校老闆，機構帳號 <code>org_owner</code> <code>+852 9000 0019</code>）；② <code>LISTEN-028</code> 客戶指示從 CMS／後端清走嘅純 Figma 假專家 <strong>Miss Connie</strong>（同佢無關嘅空內容專家檔 <code>黃嘉敏</code> 一齊被移除，而真正有寫內容嘅陳敏儀、陳思穎獲保留）。一個係合法商戶角色，一個係被清理嘅設計演示資料！</li>
      <li><strong>陪月嘅叫法：</strong>預定義早期文件叫佢 <code>Carer</code> 或 <code>confinement_nanny</code>，中文有時寫「陳姐」有時流程示例寫「芳姐」——本手冊統一以正式後端角色代碼 <code>confinement_nanny</code>（外殼 <code>mode = 'nanny'</code>）為準，人物名僅作例子。</li>
    </ul>
  </div>
</section>""")
    return "".join(out)


def hub_canon_html(data):
    out = ["""
<section id="canon-overview">
  <h2 class="sec-title">三源合證：Capacitor 現行代碼 × Figma 畫面名 × LivingOS 知識庫 <span class="en">Evidence Base Upgraded</span></h2>
  __HUB_CANON_PILLS__
  <p class="sec-sub">呢一版手冊除咗 Figma 審核畫面同 Capacitor 代碼，仲正式接入咗 git 已更新（pull 已確認 up to date）嘅 <code>livingos</code> 倉庫同 <code>aimeee</code> 嘅 <code>capacitor/</code>、<code>personas.json</code>、<code>flows.json</code>、合約故事與 47 條客戶指示台帳。所有 Figma 連結文字改用<strong>畫面名稱原文</strong>，所有非參數路由晶片可直接開線上 Capacitor 頁。</p>
  <div class="grid-3">
    <div class="card"><h4>Figma 用「畫面名」直接搵圖</h4>__HUB_P_FIGMA__<p class="small">連結文字改成 verbatim Figma 圖層／畫面名（例如 <code>「20选择ai-妈妈」</code>、<code>「姐姐日程 · 01 每週日程」</code>），附頁面分組同 slug 供對照；仲整理埋 71 個 <code>f0xx</code>、33 個 <code>t*-**</code> 代碼畫面名對照表，支援喺 Figma Cmd+F 貼名搜尋。</p><p class="small"><a href="derived-ux-manual.html#sec-figma-guide">睇 Figma 命名與代碼指南 →</a></p></div>
    <div class="card"><h4>Capacitor 原生殼與離線真相</h4>__HUB_P_CAP__<p class="small">講清 <code>hk.aimeee.app</code>（iOS）同 <code>com.aimeee.app</code>（Android）點解唔同、remote <code>/mobile</code>（basePath）點映射 <code>/proto</code>、Dynamic Island 由網頁 <code>safe-area-inset</code> 處理嘅原因，同埋原生 <code>BouncingBridgeViewController</code>／<code>OVER_SCROLL_NEVER</code> 點根治「底欄被 UIScrollView 拉翹」。</p><p class="small"><a href="derived-ux-manual.html#sec-capacitor">睇 Capacitor 外殼全解與實測 →</a></p></div>
    <div class="card"><h4>New Scope 與合約商業邊界</h4>__HUB_P_SCOPE__<p class="small">Rev E（17 模組 152 人天 HKD 501,600＋T1 = HKD 531,600；P2/P3 按 T2/T3 同 T4–T6 驗收付款）同 13 Oct 加入嘅「理財轉介」「請工人姐姐」provisional 新範圍，同 Phase 2 泊車項（Home teaser、收藏相冊、四顧問分流、展覽等）全部攤開對照。</p><p class="small"><a href="derived-ux-manual.html#sec-scope">睇 New Scope 與 Phase 2 範圍表 →</a></p></div>
  </div>
  <h3>7 個預定義設計 Persona（personas.json）↔ 本手冊角色章節對照</h3>
  <div class="table-wrap"><table class="tbl"><thead><tr><th>預定義 ID</th><th>姓名與類別</th><th>原話 Quote</th><th>核心設計關懷</th><th>對應手冊章節</th></tr></thead><tbody>
"""]
    rows = [
        ("hoiyi", "校網 14 P1 申請、通告入曆、一校鎖定、姐姐交托與 21:30 安靜行政時段", "p1", "P01 媽媽／家庭主帳號"),
        ("karen", "產房紅旗先於 AI、離線 `我要生喇` 卡、夜奶共享、EPDS 危機卡、`我哋有變化` 保護開關", "p2", "P02 孕晚期至初生媽媽"),
        ("agnes", "11 個興趣班撞車偵測、多孩一次報名、課程師資比較、負荷監測與自由玩", "p3", "P03 三孩高密度課外活動媽媽"),
        ("mei", "5GB 數據第 20 日用完、64GB 舊機、免安裝公益 QR、冇施捨感、Lite mode 同去標籤 SEN 轉介", "p4", "P04 基層單親 SEN 媽媽"),
        ("raymond", "護士老婆輪班表、DSE 放榜 48h JUPAS、尊重青少年私隱、幫手俾錢唔睇內容", "p5", "P05 爸爸／共同家長"),
        ("joy", "睡前英文知聽日安排、星期日放假不被打擾、無位置追蹤、離線出示票券", "p6", "P06 工人姐姐"),
        ("connie", "少 no-show、少對數（結算四狀態）、專家 L1–L3 定案、合法同意 leads、scan_only 兼職", "p12", "P12 商戶與主辦方"),
    ]
    for pid, care, anchor, label in rows:
        c = next(x for x in data["personas7"] if x["id"] == pid)
        out.append(f'<tr><td><code>{esc(pid)}</code></td><td><strong>{esc(c["name"])}</strong><br><span class="small muted">{esc(c["segment"])}</span></td><td>「{esc(c["quote"])}」</td><td class="small">{esc(care)}</td><td><a href="derived-ux-manual.html#{anchor}">{esc(label)} →</a></td></tr>')
    out.append("""</tbody></table></div>
  <p class="small">完整人物對照（預定義 7 Personas、LivingOS 8 組 32 個 QC 種子帳號、六位真人評審者）與同名陷阱釐清，見手冊 <a href="derived-ux-manual.html#sec-canon-guide">人物對照專章</a>；47 條 <code>LISTEN</code> 客戶指示原文與 WhatsApp 證據摘要見手冊 <a href="derived-ux-manual.html#sec-listen-ref">客戶指示與知識庫附錄</a>；跨來源矛盾同待 Owner 確認清單見 <a href="derived-ux-manual.html#sec-canon-tensions">來源張力與待確認項</a>。</p>
</section>""")
    html_out = "".join(out)
    html_out = html_out.replace("__HUB_CANON_PILLS__", ui_kit.src_pills(
        ["livingos", "capacitor", "figma", "owner", "scope"],
        {"livingos": "personas.json ×7、flows.json ×34、hosts/aimeee.yaml、47 條 LISTEN 相關知識",
         "capacitor": "capacitor/ 原生殼源檔、169 條 /proto 路由與權限矩陣",
         "figma": "October 2026 與 v1.0 兩個 Figma 檔案的畫面名與畫板",
         "owner": "Owner All A D1–D11 裁決與 47 條 LISTEN 客戶指示",
         "scope": "Rev E 合約、13 Oct New Scope 與 Phase 2 泊車清單"},
    ).join(['<div class="section-pills">', '</div>']))
    html_out = html_out.replace("__HUB_P_FIGMA__", '<div class="leak-src">' + ui_kit.src_pill("figma", "71 個 f0xx、33 個 t*-** 代碼與 Figma 圖層名一一對照") + '</div>')
    html_out = html_out.replace("__HUB_P_CAP__", '<div class="leak-src">' + ui_kit.src_pills(["capacitor", "owner"], {"capacitor": "BouncingBridgeViewController.swift、NoBounceActivity.java、OfflineWebViewClient.java 等源碼", "owner": "Owner 30 Nov 原話：希望手感似 App 唔似網頁"}) + '</div>')
    html_out = html_out.replace("__HUB_P_SCOPE__", '<div class="leak-src">' + ui_kit.src_pills(["scope", "owner"], {"scope": "QT-AIMEEE-RL-2026-001 Rev E 金額與人天、13 Oct 新增模組、Phase 2 清單"}) + '</div>')
    return html_out


def md_block_html(md_text):
    lines = md_text.splitlines()
    out = []
    in_ul = False
    for ln in lines:
        s = ln.rstrip()
        if not s.strip():
            if in_ul:
                out.append("</ul>")
                in_ul = False
            continue
        if s.startswith("#### ") or s.startswith("### "):
            if in_ul:
                out.append("</ul>")
                in_ul = False
            out.append(f"<h4>{fmt(s.lstrip('#').strip())}</h4>")
        elif s.startswith("## ") or s.startswith("# "):
            if in_ul:
                out.append("</ul>")
                in_ul = False
            out.append(f"<h4>{fmt(s.lstrip('#').strip())}</h4>")
        elif re.match(r"^\s*[-*]\s+", s) or re.match(r"^\s*\d+\.\s+", s):
            if not in_ul:
                out.append('<ul class="clean small">')
                in_ul = True
            txt = re.sub(r"^\s*(?:[-*]|\d+\.)\s+", "", s)
            out.append(f"<li>{fmt(txt)}</li>")
        else:
            if in_ul:
                # continuation of previous list item: append to last <li>
                txt = fmt(s.strip())
                if out and out[-1].endswith("</li>"):
                    out[-1] = out[-1][:-5] + " " + txt + "</li>"
                else:
                    out.append(f"<p class='small'>{txt}</p>")
            else:
                out.append(f"<p class='small'>{fmt(s.strip())}</p>")
    if in_ul:
        out.append("</ul>")
    return "".join(out)


def manual_appendix_canon_html(data):
    out = []
    # 34 flows master table
    out.append("""
<section id="sec-flows-ref">
  <h2 class="sec-title">預定義 34 條目標流程總表與現行路由對照 <span class="en">flows.json Master Table</span></h2>
  <p class="sec-sub">呢張表將 <code>docs/design/flows.json</code> 全部 34 條預定義流程嘅 ID、目標（goal 原文）同現行 169 條 <code>/proto</code> 路由對照一次過列出。範圍狀態特別標出 Phase 2 排除項（如展覽）同「後端已就緒但手機畫面未接入」嘅項目——遵循 LivingOS「冇畫面叫唔算交付」原則。</p>
""")
    pmap = {c["id"]: c["name"] for c in data["personas7"]}
    rows = []
    for f in data["flows34"]:
        routes, st_lbl, note = FLOW_CURRENT.get(f["id"], ([], "待對照", "未喺預設對照表出現"))
        pnames = "、".join(pmap.get(x, x).split(" ")[0] for x in f.get("personas", []))
        cls = "verified" if st_lbl.startswith("現行") else ("in_progress" if st_lbl.startswith(("部分", "核銷", "商戶")) else "")
        rlinks = []
        for r in routes:
            if "[" not in r and live_ok_live_status(r):
                rlinks.append(f'<a class="route-chip route-live" href="https://aimeee.roadlogica.com/mobile{r}" target="_blank" rel="noopener">{esc(r)} ↗</a>')
            else:
                rlinks.append(f'<span class="route-chip">{esc(r)}</span>')
        rcell = "".join(rlinks) if rlinks else '<span class="muted small">— 無對應專屬 /proto 路由</span>'
        rows.append(f"<tr><td><code>{esc(f['id'])}</code><br><strong>{esc(f['title'])}</strong><br><span class='small muted'>{esc(pnames)}</span></td><td class='small'>{esc(f.get('goal', ''))}</td><td><span class='status-mini {cls}'>{esc(st_lbl)}</span><div class='small muted' style='margin-top:4px'>{esc(note)}</div><div style='margin-top:4px;display:flex;flex-wrap:wrap;gap:4px'>{rcell}</div></td></tr>")
    out.append(f'<div class="table-wrap"><table class="tbl"><thead><tr><th>Flow ID／標題／人物</th><th>預定義目標（原文）</th><th>現行 Capacitor 狀態與對應路由</th></tr></thead><tbody>{"".join(rows)}</tbody></table></div>')
    # also explain Nov 17 audit → current evolution
    out.append("""
  <div class="callout-save"><h3>從 11 月 17 日審計到今日：路線覆蓋已明顯推進（用日期說話）</h3>
    <p class="small" style="margin:4px 0">2026-11-17 嘅 <code>ux-story-audit-20261117.md</code> 曾點名 18 條當時喺 <code>/proto</code> 找不到對應畫面嘅旅程（<code>p1-plan</code>、<code>interview-practice</code>、<code>pregnancy-today</code>、<code>birth-day</code>、<code>baby-log</code>、<code>postpartum-mood</code>、<code>dse-results</code>、<code>travel-plan</code>、<code>typhoon-morning</code>、<code>foundation-event</code>、<code>helper-rest-day</code>、<code>helper-handoff</code>、<code>role-landing</code>、<code>staff-session</code>、<code>evening-digest</code>、<code>lite-mode</code>、<code>grandparent-pickup</code>、<code>sign-out-handover</code>），指當時 <code>apps/prototype</code> 只有 78 個 route。</p>
    <p class="small" style="margin:4px 0">到 2026-12-31／2027-01-01 盤點，<code>/proto</code> 已增至 <strong>169 條路由</strong>，上面 18 項入面大部分已搵到明確對應路由：例如 <code>p1-plan</code> → <code>/proto/admissions</code>、<code>interview-practice</code> → <code>/proto/admissions/practice</code>、<code>pregnancy-today</code> → <code>/proto/parenting/pregnancy</code>、<code>baby-log</code> → <code>/proto/parenting/baby-log</code>、<code>postpartum-mood</code> → <code>/proto/parenting/mood</code>、<code>travel-plan</code> → <code>/proto/travel</code>、<code>typhoon-morning</code> → <code>/proto/calendar/suspension</code>、<code>helper-rest-day</code> → <code>/proto/helper/leave</code>、<code>helper-handoff</code> → <code>/proto/helper/handover</code>、<code>role-landing</code> 邏輯已喺 <code>_roles/model.ts</code> 落實、<code>staff-session</code> 有 <code>/proto/staff</code>、<code>evening-digest</code> 有 <code>/proto/calendar/digest</code>、<code>grandparent-pickup</code> 有 <code>/proto/grandparent</code>。仍未見專屬頁嘅主要集中喺 <code>foundation-event</code>（公共免安裝 H5）、<code>lite-mode</code> 獨立頁同完整自動化連接層——所以「有咗頁面路由」只係第一步，後面仲要跟 LivingOS 規則核實 API caller 同實際動作有冇真接通。</p>
  </div>
</section>""")

    # LISTEN 47 & WA sections
    out.append("""
<section id="sec-listen-ref">
  <h2 class="sec-title">過往客戶指示與知識庫：Listening Loop 與 47 條 LISTEN <span class="en">Customer Instructions Ledger</span></h2>
  <p class="sec-sub">來源：<code>aimeee/docs/requirements/customer-instructions.json</code>（47 條，版本 1）、<code>listening-loop.md</code> 與 <code>whatsapp-digest-20261206.md</code>。呢個台帳嘅存在原因係客戶曾痛陳 <em>"The exact problem haunted me for weeks, customer feels never listened to"</em>（LISTEN-008）——所以產品知識唔可以靠 AI 臨場記憶，而要靠有狀態、有取代鏈、有驗證證據嘅指示台帳。</p>
  <h3>重點產品與設計相關指示精解（直接影響 UX 同手冊判斷）</h3>
""")
    for ids, title, body in LISTEN_HIGHLIGHTS:
        out.append(f'<div class="card" style="margin-bottom:10px"><h4>{esc(ids)} · {esc(title)}</h4><p class="small" style="margin:0">{fmt(body)}</p></div>')

    out.append("""
  <h3>客戶指示台帳全錄（47 條原話 Quote、接受意思 Meaning 與生命週期狀態）</h3>
  <p class="small muted">狀態說明：<code>verified</code>（已核實）· <code>accepted</code>（已接受方向／實作中後續核實）· <code>in_progress</code>（進行中）· <code>reopened</code>（已按規則由 owner 明確重開）· <code>blocked</code>（受阻）· <code>superseded</code>（已被後續明確指示取代，取代者列於「關係鏈」欄）。手冊選取方向時永遠跟 <code>verified／accepted</code> 或最新未被 supersede 嘅指示，唔會攞 <code>superseded</code> 嘅舊設計當標準。</p>
  <div class="table-wrap"><table class="tbl"><thead><tr><th>ID 與日期</th><th>狀態</th><th>客戶原話 Quote（原文）</th><th>接受嘅含義 Meaning</th><th>關係鏈／補充澄清</th></tr></thead><tbody>
""")
    inst_ids = {x["id"] for x in data["customerInstructions47"]}
    for it in data["customerInstructions47"]:
        st = it.get("status", "")
        cls = st if st in ("verified", "accepted", "in_progress", "reopened", "blocked", "superseded") else ""
        rels = []
        for k in ("clarifies", "clarifiedBy", "supersededBy", "inReplyTo"):
            v = it.get(k)
            if v:
                if isinstance(v, list):
                    rels.append(f"{esc(k)}: " + "、".join(esc(x) for x in v))
                else:
                    rels.append(f"{esc(k)}: <code>{esc(v)}</code>")
        if it.get("reopenedBy") or it.get("reopenedQuote"):
            rels.append(f"重開者：{esc(it.get('reopenedBy', ''))}；重開原話：「{esc(it.get('reopenedQuote', ''))}」")
        clars = it.get("clarifications") or []
        clar_html = ""
        if clars:
            lis = "".join(f"<li><strong>原話：</strong>「{esc(c.get('quote', ''))}」<br><strong>意思：</strong>{esc(c.get('meaning', ''))}</li>" for c in clars)
            clar_html = f'<ul class="clean small" style="margin-top:4px">{lis}</ul>'
        src = it.get("source")
        if isinstance(src, dict) and src.get("kind"):
            rels.append(f"來源類型：<code>{esc(src['kind'])}</code>")
        out.append(f"""
<tr id="listen-{esc(it["id"])}">
  <td><code>{esc(it["id"])}</code><br><span class="small muted">{esc(it.get("heardAt", ""))}</span></td>
  <td><span class="status-mini {cls}">{esc(st)}</span></td>
  <td class="small" lang="en">{esc(it.get("quote", ""))}</td>
  <td class="small">{esc(it.get("meaning", ""))}{clar_html}</td>
  <td class="small">{"<br>".join(rels) if rels else "—"}</td>
</tr>""")
    out.append("""</tbody></table></div>
  <div class="callout-help"><h3>實例：取代鏈同重開規則係真實運作緊嘅</h3>
    <p class="small" style="margin:4px 0">台帳入面 <code>LISTEN-042</code>（初版 93 條評論 PDF 要求）→ 被 <code>LISTEN-043</code> 取代 → 再被 <code>044</code>（「expert videos should show frontend not backend」）→ <code>045</code>（要求雙欄放完整原評審文字與回覆）→ 最後被 <code>LISTEN-046</code>（要求移除大面積空白、真雙欄緊湊排版）取代；每條 <code>superseded</code> 記錄都寫明 <code>supersededBy</code>。而 <code>LISTEN-041</code> 狀態係 <code>reopened</code>，記錄 <code>reopenedBy: owner</code> 同重開原話 <em>"Yes this is a problem I noticed too, can you verify if it is fixed"</em>——呢個正正係 <code>listening-loop.md</code> 第五步「verified 唔准靜靜雞重開，必須有新明確指示並記名」嘅真實運作證據。</p>
  </div>
""")

    wa = data.get("waSections", {})
    if wa.get("settled") or wa.get("active") or wa.get("open"):
        out.append('<h3>WhatsApp 客戶證據消化摘要（2026-07-07 至 12-05 對話，12 月 6 日封存整理）</h3>')
        out.append('<p class="small muted">來源檔案：<code>WhatsApp Chat with Bernard + Agnes aimeee.zip</code>（2026-12-06 08:37 HKT 收到），去重後文字記錄於 <code>whatsapp-digest-20261206.md</code>。原文特別提醒：<strong>客戶指示、廠商／AI 提案、歷史截圖、後續澄清同現行驗證係五種唔同證據類型</strong>。以下直接收錄該消化檔案嘅三大核心段落文字：</p>')
        for label, txt in [("A. 已定案理解 Settled understanding", wa.get("settled", "")), ("B. 需要同現行實作比較嘅活躍要求 Active requirements", wa.get("active", "")), ("C. 仍然開放嘅決策 Decisions that remain open", wa.get("open", ""))]:
            if txt.strip():
                out.append(f'<div class="canon-card"><h4>{esc(label)}</h4>{md_block_html(txt)}</div>')
    out.append("</section>")

    # Pre-defined stories master indexes (19 & 41) with reverse persona links
    t_rev, b_rev = {}, {}
    # PERSONA_TITLES map set via data
    p_titles = data.get("personaTitles", {})
    for p in data.get("personasList", []):
        for t in p.get("storyRefsT") or []:
            t_rev.setdefault(t, []).append((p["id"], p["num"]))
        for b in p.get("storyRefsB") or []:
            b_rev.setdefault(b, []).append((p["id"], p["num"]))

    out.append("""
<section id="sec-stories-ref">
  <h2 class="sec-title">全部預定義用戶故事索引（19 條合約故事 ＋ 41 條 LivingOS 域故事） <span class="en">All Pre-defined User Stories</span></h2>
  <p class="sec-sub">除咗喺各角色章節入面內嵌咗相關故事同 Accept 條款，呢度提供兩個總索引：19 條合約故事（<code>T2-1</code>–<code>T5-5</code>，Screen 欄已換成畫面名稱）同 LivingOS 後端需求文件入面 46 個編號小節中有明確 <code>User Story</code> 句子嘅 41 條（其餘小節為欄位／規則補充表）。</p>
  <h3>A. 19 條合約 User Stories（T2–T5）</h3>
""")
    fmap, tmap = data["fcodeNames"], data["tcodeNames"]
    rows19 = []
    for st in data["stories19"]:
        refs = "、".join(f'<a href="#{pid}">P{pnum}</a>' for pid, pnum in t_rev.get(st["id"], [])) or "見相關章節"
        scr = resolve_screen_codes(fmap, tmap, st.get("screens", ""))
        acc = st.get("accept") or "—（該故事以 States 同 API 表達約束）"
        rows19.append(f'<tr id="ref-{esc(st["id"])}"><td><strong>{esc(st["id"])} {esc(st["title"])}</strong></td><td>{esc(st["userStory"])}<div class="sp-line">Screens：{fmt(scr)}</div></td><td class="small">{fmt(acc)}</td><td>{refs}</td></tr>')
    out.append(f'<div class="table-wrap"><table class="tbl"><thead><tr><th>故事編號與標題</th><th>用戶故事與畫面（代碼＋畫面名稱）</th><th>Accept 驗收條款</th><th>手冊角色章</th></tr></thead><tbody>{"".join(rows19)}</tbody></table></div>')

    out.append('<h3>B. LivingOS 預定義域 User Stories（41 條明確 User Story 句子）</h3>')
    brows = []
    for b in data["backendStories"]:
        if not b.get("userStory"):
            continue
        refs = "、".join(f'<a href="#{pid}">P{pnum}</a>' for pid, pnum in b_rev.get(b["num"], [])) or "—"
        brows.append(f'<tr><td><strong>§{esc(b["num"])} {esc(b["title"])}</strong><br><span class="small muted">{esc(b["domain"])}</span></td><td lang="en" class="small">{esc(b["userStory"])}</td><td>{refs}</td></tr>')
    out.append(f'<div class="table-wrap"><table class="tbl"><thead><tr><th>章節編號與領域</th><th>User Story 原文（livingos docs/requirements）</th><th>手冊角色章</th></tr></thead><tbody>{"".join(brows)}</tbody></table></div></section>')

    # Source tensions section
    out.append("""
<section id="sec-canon-tensions">
  <h2 class="sec-title">跨來源張力與待 Owner 確認清單 <span class="en">Source Tensions &amp; Decisions Needed</span></h2>
  <p class="sec-sub">當 Capacitor 現行代碼、Figma 畫面、預定義 LivingOS／reference-backend 文件同後續客戶裁決唔一致時，專業做法唔係靜靜雞揀一邊抄，而係<strong>逐條列出雙方原文出處、標明而家手冊採用邊個版本、同指出需要邊個做最終確認</strong>。</p>
""")
    trows = "".join(f"<tr><td><strong>{esc(t)}</strong></td><td>{fmt(a)}</td><td>{fmt(b)}</td><td>{fmt(c)}</td></tr>" for t, a, b, c in CANON_TENSIONS)
    out.append(f'<div class="table-wrap"><table class="tbl"><thead><tr><th>議題</th><th>來源甲（早期／預定義／合約稿）</th><th>來源乙（現行代碼／後續裁決）</th><th>本手冊處理與建議確認動作</th></tr></thead><tbody>{trows}</tbody></table></div></section>')
    return "".join(out)


# global set by build.py before calling render_manual_appendix_canon_html
_LIVE_STATUS = {}


def live_ok_live_status(route):
    return _LIVE_STATUS.get(route, {}).get("status") == 200 and "[" not in route


def set_live_status(m):
    global _LIVE_STATUS
    _LIVE_STATUS = m


# ---------------- Markdown versions of new sections ----------------

def manual_front_sections_md(data, live_status):
    L = []
    L.append('<a id="sec-figma-guide"></a>\n\n## Figma 畫面命名與代碼對照指南（Reference Figma by Screen Names）\n')
    L.append("本手冊所有對 Figma 嘅引用，**連結文字一律用畫面／圖層名稱（原文保留簡繁字形，例如「首页-2」「20选择ai-妈妈」），而唔係網址 slug**。連結指向本站 `https://aimeee.roadlogica.com/figma/<slug>.html` 審核頁；名稱旁細字 slug 供工程對代碼目錄用。想喺 Figma 原生檔案搵返個 frame，可直接複製引號內名稱貼入 Figma 圖層搜尋（Cmd/Ctrl + F）。\n")
    L.append("- **Figma 檔案一（現行工作稿）**：`October 2026 redesign`（File key `RjjVVWYn25zPjN3RfJrUt8`）——本站 249 張審核畫面主要來源；內含頁面 `v1.0 迭代一（7.3）`（node `2008:5347`）同 `v1.0`（node `0:1`）。本站畫廊六大分頁：`v1.0 Ready for dev`、`v1.0 迭代一（7.3）`、`Lion + Sun`、`育兒模組`、`Tasks`、`工具`。")
    L.append("- **Figma 檔案二（8 月原始參考稿）**：`Aimee v1.0原型 - 对外 (Copy)`（File key `Zccqb2chXMrnCb6JzsqWVn`；版本 `2393848675819693664`，last modified `2026-08-31T11:11:41Z`）。")
    L.append("- **三種客戶自家命名習慣並存**（`docs/build/figma.md`）：`f001–f071`（71 張主流程畫面）、`t2-xx…t5-xx`（33 個分 tranche 代碼）、`bo-t2-xx…bo-t5-xx`（23 張後台代碼）。小差異註記：`figma.md` 話 `t*-**` 係檔案內嘅分 tranche 畫面，而 `reference-backend/docs/user-stories.md` 引言寫 `tX-NN` 係 Figma 冇 frame 時新設計嘅原型畫面；兩個說法並列，下面用代碼＋名稱表如實呈現。\n")

    L.append("### 33 個分 Tranche 畫面代碼（t2-01 … t5-09）\n")
    L.append("| 代碼 | 畫面名稱 | Tranche |\n|---|---|---|")
    for code in sorted(data["tcodeNames"]):
        L.append(f"| `{code}` | {data['tcodeNames'][code].replace('|', '／')} | {code.split('-')[0].upper()} |")
    L.append("\n### 71 個主流程代碼（f001–f071）畫面名稱總表\n")
    L.append("| 代碼 | 畫面名稱 | 代碼 | 畫面名稱 |\n|---|---|---|---|")
    keys = sorted(data["fcodeNames"])
    half = (len(keys) + 1) // 2
    for i in range(half):
        k1 = keys[i]
        k2 = keys[i + half] if i + half < len(keys) else ""
        n2 = data["fcodeNames"].get(k2, "") if k2 else ""
        c2 = f"`{k2}`" if k2 else ""
        L.append(f"| `{k1}` | {data['fcodeNames'][k1].replace('|', '／')} | {c2} | {n2.replace('|', '／')} |")
    L.append("")

    L.append('<a id="sec-capacitor"></a>\n\n## Capacitor 原生外殼、線上 `/mobile` 與離線邊界\n')
    L.append("來源：`/Users/blee/src/aimeee/capacitor/README.md`、`APP-SOURCE.md`、`capacitor.config.*.json`、原生 Swift/Java 檔案及 2027-01-01 即時線上 HTTP 探測。\n")
    L.append("### 1. 原生路線、包名與 `/mobile` 映射")
    L.append("- Owner 2026-11-16 裁決 Expo／React Native 退役，Capacitor 外殼係唯一官方原生 App，網頁係產品本身；舊 `apps/mobile` 已於 2026-11-17 從樹刪除。舊文件引用 Expo 路由（`/me/…`、`/discover/…`）或 `t2-walkthrough` 等舊審計不可當現行規格。")
    L.append("- **兩個商店 ID 唔同係刻意**：iOS bundle id `hk.aimeee.app`（共用 App Store Connect 記錄 `6828077444` 直接取代舊 Expo App）；Android package 係 `com.aimeee.app`（Play 一經上傳永久唔改得，`scripts/prepare-android.sh` patch 入 Android project）。")
    L.append("- **Remote 載入與 basePath**：`server.url` 指向 `https://aimeee.roadlogica.com/mobile`（`appSource: \"remote\"`），Next.js `basePath: '/mobile'`，所以代碼路由 `/proto/home` 嘅真實線上網址係 **`https://aimeee.roadlogica.com/mobile/proto/home`**。網頁內容更新唔使重過商店審批；原生插件改動就需要重出 binary（Capacitor 8，插件含 `@capacitor/app`、`@capacitor/haptics`、`@capacitor/keyboard 8.0.6` 等）。")
    L.append("- **原生項目生成制**：`ios/` 與 `android/` 由 `prepare-ios.sh`／`prepare-android.sh` 生成，手改生成樹會被覆寫。\n")
    L.append("### 2. Dynamic Island 安全區與「底欄翹高」根因（直接解釋早前 bounce）")
    L.append("- `ios.contentInset: \"never\"` 令 WebView edge-to-edge 延伸到狀態列與 Dynamic Island 底下；`viewport-fit=cover` 發放 `env(safe-area-inset-*)` 俾網頁 `globals.css` 自己 inset——因為珊瑚橙紫漸變帶必須喺黑丸後面穿過，外殼若硬推 WebView 落嚟會留一條異色帶。底部手勢線由 `env(safe-area-inset-bottom)` 處理；Pinch zoom 關閉；狀態列預設白字並可經 `data-status-bar=\"dark\"` 切換（`_components/native-feel.tsx`）。")
    L.append("- **底欄 hike up 真因**：iOS `UIScrollView` 橡皮筋拉伸會將內容層連同 `position: fixed` 底欄一齊拉長移位，而 CSS `overscroll-behavior: none` 要 WKWebView 16+ 先支援。所以外殼雙重原生鎖定：iOS `ios-swift/BouncingBridgeViewController.swift` 設 `bounces = false`、Android `android-java/NoBounceActivity.java` 設 `OVER_SCROLL_NEVER`。Haptics 只喺 `[data-haptic='true'], button[type='submit'], .gradient-cta` 觸控 pointerdown（非 mouse、非 disabled）觸發 Light impact，tab 與普通路由連結唔震動；插件只在原生平台載入。狀態列預設 `SystemBarsStyle.Light`（淺色底深色 icon），`data-status-bar='dark'` 轉 Dark（深色底淺色 icon）並由 MutationObserver 監聽。\n")
    L.append("### 3. 離線三層區分（外殼頁 ≠ 業務數據離線）")
    L.append("- **層一 原生離線外殼頁**：`offline/index.html`（生成入 `www/`）自包含零外部依賴；只在**初次主頁載入主幹網絡失敗**彈出，帶嚴格驗證嘅 HTTPS `/mobile` `return` 參數（存 `sessionStorage`，核對 production origin 及 `/mobile` 路徑），顯示目標路由同 Retry（保留 query/hash）。**佢唔係 App 畫面或數據嘅離線副本、唔保存草稿**（原文：「Aimeee 需要網絡才能開啟完整內容。此離線頁面不是應用程式的離線副本」「輸入中的內容不會由這個頁面保存」，主標題「暫時未能連線」、按鈕「重新連線」）；iOS 仲會略過 `NSURLErrorCancelled`。已載入頁後續導航出錯唔會自動換成 fallback。")
    L.append("- **層二 離線外殼包更新與原子回滾**：經 `/api/system/app-shell-manifest` 發佈確定性 stored ZIP（只含 `shell.properties`＋`index.html`），原生驗證 ZIP 同 HTML SHA-256、CRC-32、路徑與大小上限（下載 8 MiB／HTML 2 MiB），原子改名切換 active 並保留 `previous` 供 rollback；啟動或顯示前重驗 active，損毀自動退回 previous 或 factory。`AppUpdateMonitor` 提供嘅 Web reload 永遠係用戶動作並避開正在輸入／影片播放；`Offline shell update — Install` 喺背景安裝**唔 reload 現行頁面**。SHA-256 防損毀綁定 manifest，信任邊界係 HTTPS＋server 發佈控制。")
    L.append("- **層三 業務離線（D7）**：寶寶日誌離線佇列記真實撳掣時間 `startedAt`；姐姐 outbox（`helper_outbox_v1`）補送 tick/ack/note（4xx rollback）；門票 QR 離線出示；紅旗卡與熱線本機預載；離線核銷狀態 `offline_pending` 唔可以當 `ok`。\n")
    L.append("### 4. 2027-01-01 線上實測探測結果")
    L.append("- `https://aimeee.roadlogica.com/mobile` → **200**（`Aimeee 1.0 原型`）。")
    L.append("- **全部 139 條非參數 `/proto` 路由加上 `/mobile` 前綴逐一 GET 實測：139／139 回 HTTP 200 且 final path 完全一致**（本手冊非參數路由晶片因此可以直接連去線上頁面）。")
    L.append("- `GET /api/system/app-shell-manifest` → **200**：`version 0.3.0`、`build 77`、`stamp 261213`、`environment Development`、`packageAvailable: true`，附 `offline-shell-77.zip` 路徑。")
    L.append("- TestFlight 公開連結 `https://testflight.apple.com/join/undNrH1H` → **200**。")
    L.append("- ⚠️ **`/privacy` 與 `/terms` 仍然回 HTTP 404**（2027-01-01 實測）——LivingOS T6 喺 12 月 13 日已點名商店私隱／條款 URL 壞咗，今日兩個 URL 仍未修復，係商店提交嘅實質阻斷項。")
    L.append("- **商業與登入邊界**：LivingOS T4 記錄當時付款只有 `SimulatorPaymentProvider`（production 回 `503 payment.unavailable`），介面卻列 WeChat Pay／Apple Pay／信用卡·銀聯；會員只有 `simulate` 模擬開通，唔可以寫成可正式購買。Development 無 SMS gateway（`delivered: false`，真號碼 `503 auth.otp_gateway_unavailable`）。晚間摘要頁 `/proto/calendar/digest` 真實按需生成摘要，但 LivingOS T2 指出 `NotificationService.DigestAsync` 無排程器、畫面註明「自動發送仲未接上」，所以描述為預覽而非每晚自動推。\n")

    L.append('<a id="sec-scope"></a>\n\n## New Scope、Rev E 合約範圍與 Phase 2 邊界\n')
    L.append("來源：`design-doc.md`（.zh.md）、`phase-2.md`、`feature-inventory.md`、LivingOS `docs/manual/aimeee/README.md` 與 `T0-T6-reaudit.md`。\n")
    L.append("### 1. 合約 QT-AIMEEE-RL-2026-001 Rev E：17 模組、152 人天與三期款")
    L.append("- 簽署日期 **2026-10-19**，雙方簽署人 Road Logica 董事 Bernard Lee 與 Aimeee CEO & Founder Lainey Wong。發出日期來源有差異：`schedule.json` 記 2026-10-14，`design-doc.md`／`phase-2.md` 寫 2026-10-13，並列如實記錄。")
    L.append("- 人天與金額：T2 41 人天（HKD 135,300）＋ T3 37（HKD 122,100）＋ T4 31（HKD 102,300）＋ T5 23（HKD 75,900）＋ T6 20（HKD 66,000）＝ **152 人天 / HKD 501,600**；連已交付 T1（HKD 30,000）全約 **HKD 531,600**（HKD 3,000 每人天＋10% PM）。")
    L.append("- 收款：P1 40%（HKD 212,640，簽約）；**P2 30%（HKD 159,480，T2 與 T3 驗收）**；**P3 30%（HKD 159,480，T4–T6 驗收及商店提交）**。正正因為 P2／P3 靠驗收先收得錢，LivingOS 先強調「按功能＋Tranche 附真實證據」嘅交付手冊（而非截圖證明做過）。")
    L.append("- T0 五項關卡狀態（12 月 13 日審核快照）：T0-1 報價簽署 ✅；T0-2 O-1…O-6 決定已裁但待 Aimeee 接受 ⚠️；T0-3 owner 開發者／支付商戶／主機帳戶數據 ❌；T0-4 設計合約簽核 ❌（T1 雖已交付 HKD 30,000，設計合約 v1.2 本身仍標示未簽）；T0-5 O-11／O-12 ❌。\n")
    L.append("### 2. 17 個合約模組與 LivingOS 手冊章節對照\n")
    L.append("| Tranche | 合約模組 | 人天 | LivingOS 手冊章節檔名 | UX 對應 |")
    L.append("|---|---|---|---|---|")
    for t, m, d, c, note in TRANCHE_MODULES:
        L.append(f"| {t} | {m} | {d} | `{c}` | {note} |")
    L.append("\n### 3. 2026-10-13 加入 M1 Rev E 嘅兩個 New Scope 模組")
    L.append("- **T5-4 理財轉介（3 人天）**：夥伴名單（理財規劃師、保險、教育儲蓄）＋明確同意查詢表＋lead 交予夥伴＋轉介追蹤；**只做轉介唔提供財務建議，夥伴自備牌照**（立於 B-zh p17–18 八垂直轉介模式）。`T5-4` Accept：**lead 保留 30 日到期**；**marketing 同意與 referral 同意分開且預設關閉**。現實狀態：LivingOS 12-13 實測當時線上 0 個畫面（404 頁佐證），只有空表 `cost_plans`／`cost_facts`，契約亦收窄（G-169／G-170 延後）；現行 169 `/proto` 路由亦無專屬頁——屬 provisional 未落地／延後狀態。")
    L.append("- **T5-5 請工人姐姐（6 人天）**：**持牌僱傭中介**名單（篩選經驗、技能、語言、可到職日期、合約狀態）、shortlist、聯絡中介、Aimeee 佣金轉介追蹤與後台中介入駐。**App 唔以職業介紹所身分營運**（outOfScope）。畫面代碼 `t5-09` 自註「畫面與流程**未有 Figma，屬新需求 provisional**」——規格來自需求文件而非現成 Figma；12-13 審核記錄家庭半邊冇專屬配對端點。現行首頁第 2 頁「僱傭」連 `/proto/employment` 唔等於完整中介配對系統。\n")
    L.append("### 4. Phase 2 泊車範圍（不在 Rev E 報價內；設計保留不隱藏）\n")
    L.append("| 項目 | 設計位置／證據 | 商業邊界與現行狀態 |\n|---|---|---|")
    for item, where, why in PHASE2_PARKED:
        L.append(f"| {item.replace('|', '／')} | {where.replace('|', '／')} | {why.replace('|', '／')} |")
    L.append("\n### 5. outOfScope 與 Deferred beyond M1 清單")
    for s in OUT_OF_SCOPE_AND_DEFERRED:
        L.append(f"- {s}")
    L.append("\n### 6. 規模背景與 LivingOS 四條交付鐵規")
    L.append("- 13 Oct 合約訂立時已有 **149 張畫面對 152 人天**（約一 screen 一人天連後端、測試與 PM）、**174 個驗收場景**同 **7 個 persona 一週模擬**（即 `personas.json` 七個模擬週）；今日 `/proto` 已增至 169 條路由。未計價保障工作量當時列明邊界 gate、Figma 保真帳（720／1081／702 三口徑）、Wave 2 評審同臨床草擬。")
    for title, body in PROOF_OF_DELIVERY_RULES:
        L.append(f"- **{title}**：{body}")
    L.append("- LivingOS 36 章（18 對前後端章節對應 17 合約模組，商戶後台同 Aimeee 後台拆兩對）＋ `T0-T6-reaudit.md`；12-13 當時統計 18 後端章有 95 行 ❌「冇畫面叫」未交付（日期快照，今日部分已有進展，方法不變）。\n")

    L.append('<a id="sec-canon-guide"></a>\n\n## 三種「人物」徹底分清：預定義 Persona、QC 種子帳號與真人評審\n')
    L.append("- **第一層 預定義設計 Persona（7 個）**：`aimeee/docs/design/personas.json`（虛構設計原型，附模擬週）——`hoiyi`、`karen`、`agnes`、`raymond`、`mei`、`joy`、`connie`。")
    qgc = len(data["livingosReviewPersonas"])
    qpc = sum(len(g.get("people", [])) for g in data["livingosReviewPersonas"])
    L.append(f"- **第二層 LivingOS 排定 QC 測試人物**：`livingos/hosts/aimeee.yaml` `review.personas`（**{qgc} 個組別、{qpc} 個帳號**：`+852 9000 00xx` 測試電話區段，對齊第一層姓名與家庭結構）。7 組分別為：`陳家`（4）、`劉家`（4）、`何家`（4）、`曾家`（4）、`黃家`（2）、`流光芭蕾舞學院`（3）、`Aimeee 後台`（8）——4+4+4+4+2+3+8＝29 個帳號。")
    L.append("- **第三層 真人評審者（Evaluators）與 Owner**：`spec/comments.yaml` 95 留言＋94 回覆來自 Agnes（47）、Mable（24）、April（9）、Edwin（6）、Charmaine（6）、KM（3）六位真人（2026-11-17 統計口徑），加 owner 手機發現（`ux-audit-notes.md` `U-` 筆記）與客戶交付；記住 `LISTEN-015`：佢哋係評審者唔係產品終端用戶 persona。\n")
    L.append("### 七個預定義設計 Persona ↔ LivingOS 排定組別 ↔ 本手冊章節\n")
    L.append("| 預定義 ID 與姓名 | 原話 Quote | LivingOS 組別與成員 | 測試電話區段 | 手冊章節 |")
    L.append("|---|---|---|---|---|")
    mapping_spec = [
        ("hoiyi", "陳家：Hoiyi（admin）、Ken（co_parent）、Joy（helper）、婆婆（grandparent）", "9000 0001–0004", "p1", "P01"),
        ("karen", "劉家：Karen（admin）、Marcus（co_parent）、陳姐（confinement_nanny）、嫲嫲（grandparent）", "9000 0005–0008", "p2", "P02"),
        ("agnes", "何家：Agnes（admin）、Dennis（co_parent）、Siti（helper）、強哥（driver）", "9000 0009–0012", "p3", "P03"),
        ("mei", "黃家：美玲（admin）、婆婆（grandparent）", "9000 0017–0018", "p4", "P04"),
        ("raymond", "曾家：Raymond（co_parent）、Winnie（admin）、Daisy（teen）、Kelvin（teen）", "9000 0013–0016", "p5", "P05"),
        ("joy", "陳家 Joy（helper，亦關聯 lite-mode 流程）", "9000 0003", "p6", "P06"),
        ("connie", "流光芭蕾舞學院：Connie（org_owner）、黃老師（org_teacher）、阿文（org_scan 標籤／後端 scan_only）", "9000 0019–0021", "p12", "P12"),
    ]
    for pid, grp, phr, anc, plbl in mapping_spec:
        c = next(x for x in data["personas7"] if x["id"] == pid)
        L.append(f"| `{pid}` {c['name']} | 「{c['quote']}」 | {grp} | `{phr}` | [{plbl}](https://aimeee.roadlogica.com/figma/derived-ux-manual.html#{anc}) |")
    L.append("\n### 三個同名陷阱必須避開")
    L.append("1. **Agnes 三重身份**：虛構 persona `agnes`（Agnes Ho 何雅詩，Chloe/Ethan/Mia 之母）vs 真人評審／決策者 Agnes（訂下裁決嗰位）vs 何家 QC 種子帳號 `Agnes`（`+852 9000 0009`）。本手冊寫「Agnes 裁決」指決策意見，寫「設計 persona `agnes`」指角色檔。")
    L.append("2. **Connie 兩個不同對象**：商戶 persona **Connie Yip 葉詠詩**（芭蕾舞學校老闆 `org_owner`）vs `LISTEN-028` 被清除嘅純 Figma 無內容假專家 **Miss Connie**（連同空檔 `黃嘉敏` 被移除，而有真實內容嘅陳敏儀、陳思穎保留）。")
    L.append("3. **陪月叫法**：早期文件寫 `Carer`／「陳姐／芳姐」，統一以後端角色 `confinement_nanny`（`mode='nanny'`）為準。\n")
    return "\n".join(L)


def manual_appendix_canon_md(data, live_status):
    L = []
    L.append('<a id="sec-flows-ref"></a>\n\n## 預定義 34 條目標流程總表與現行路由對照\n')
    pmap = {c["id"]: c["name"] for c in data["personas7"]}
    for f in data["flows34"]:
        routes, st_lbl, note = FLOW_CURRENT.get(f["id"], ([], "待對照", ""))
        L.append(f"### Flow `{f['id']}` · {f['title']}")
        L.append(f"- **預定義目標 Goal**：*{f.get('goal', '')}*")
        L.append(f"- **觸發 Trigger**：{f.get('trigger', '')}")
        pnames = "、".join(pmap.get(x, x) for x in f.get("personas", []))
        L.append(f"- **涉及人物**：{pnames} ｜ **模組**：{'、'.join(f.get('modules', []))}")
        L.append(f"- **現行 Capacitor 對照（{st_lbl}）**：{note}")
        if routes:
            L.append("- 對應路由：" + route_chips_md(live_status, routes))
        else:
            L.append("- 對應路由：無專屬 `/proto` 路由（或屬公共 H5／Phase 2 排除範圍）")
        L.append("- 預定義步驟摘要：")
        for st in f.get("steps", []):
            scr, txt = flow_step_text(st)
            b = f" `[檔案 built={st['built']}]`" if st.get("built") else ""
            L.append(f"  - **{scr}**{b}：{txt}")
        L.append("")

    L.append('<a id="sec-listen-ref"></a>\n\n## 過往客戶指示與知識庫：Listening Loop 與 47 條 LISTEN\n')
    L.append("來源：`customer-instructions.json`（47 條）、`listening-loop.md`、`whatsapp-digest-20261206.md`。核心規則：保留原話與接受意思，五步閉環（Hear → Confirm meaning → Implement → Verify → Remember & review）；`verified` 指示只准由新明確客戶指示重開並記 `reopenedBy`／`reopenedQuote`。\n")
    L.append("### 重點產品與設計指示精解\n")
    for ids, title, body in LISTEN_HIGHLIGHTS:
        L.append(f"- **{ids} · {title}**：{body}")
    L.append("\n### 47 條客戶指示台帳全錄\n")
    for it in data["customerInstructions47"]:
        L.append(f"#### {it['id']} · {it.get('heardAt', '')} · 狀態 `{it.get('status', '')}`\n")
        L.append(f"- **客戶原話 Quote**：{it.get('quote', '')}")
        L.append(f"- **接受嘅含義 Meaning**：{it.get('meaning', '')}")
        for k in ("clarifies", "clarifiedBy", "supersededBy", "reopenedBy"):
            if it.get(k):
                L.append(f"- `{k}`：{it[k]}")
        if it.get("reopenedQuote"):
            L.append(f"- 重開原話：「{it['reopenedQuote']}」")
        for c in it.get("clarifications") or []:
            L.append(f"- 補充澄清原話：「{c.get('quote', '')}」→ 意思：{c.get('meaning', '')}")
        L.append("")

    wa = data.get("waSections", {})
    if wa:
        L.append("### WhatsApp 客戶證據消化摘要（原始檔案三大段落收錄）\n")
        L.append("來源：`WhatsApp Chat with Bernard + Agnes aimeee.zip`（2026-12-06 收到，涵蓋 2026-07-07 至 12-05 對話），整理檔 `whatsapp-digest-20261206.md`。原文提醒：**客戶指示、廠商／AI 提案、歷史截圖、後續澄清同現行驗證係五種唔同證據類型**。\n")
        for label, txt in [("A. 已定案理解 Settled understanding", wa.get("settled", "")), ("B. 活躍要求 Active requirements", wa.get("active", "")), ("C. 仍然開放嘅決策 Decisions that remain open", wa.get("open", ""))]:
            if txt.strip():
                L.append(f"#### {label}\n\n```text\n{txt.strip()}\n```\n")

    L.append('<a id="sec-stories-ref"></a>\n\n## 全部預定義用戶故事索引（19 條合約故事 ＋ 41 條域故事）\n')
    t_rev, b_rev = {}, {}
    for p in data.get("personasList", []):
        for t in p.get("storyRefsT") or []:
            t_rev.setdefault(t, []).append(f"P{p['num']}")
        for b in p.get("storyRefsB") or []:
            b_rev.setdefault(b, []).append(f"P{p['num']}")
    fmap, tmap = data["fcodeNames"], data["tcodeNames"]
    L.append("### A. 19 條合約 User Stories（`T2-1`–`T5-5`）\n")
    for st in data["stories19"]:
        L.append(f"- **{st['id']} {st['title']}**（{st['tranche']}）")
        L.append(f"  - 故事：*{st['userStory']}*")
        L.append(f"  - Screens（代碼＋畫面名稱）：{resolve_screen_codes(fmap, tmap, st.get('screens', ''))}")
        if st.get("states"):
            L.append(f"  - States：{st['states']}")
        L.append(f"  - Accept：{st.get('accept') or '（以 States 與 API 約束）'} ｜ 手冊章節：{'、'.join(t_rev.get(st['id'], [])) or '—'}")
    L.append("\n### B. LivingOS 41 條明確 User Story 句子\n")
    for b in data["backendStories"]:
        if b.get("userStory"):
            L.append(f"- **§{b['num']} {b['title']}**（{b['domain']}）：*{b['userStory']}*（手冊章節：{'、'.join(b_rev.get(b['num'], [])) or '—'}）")
    L.append("")

    L.append('<a id="sec-canon-tensions"></a>\n\n## 跨來源張力與待 Owner 確認清單\n')
    for t, a, b, c in CANON_TENSIONS:
        L.append(f"- **{t}**\n  - 來源甲：{a}\n  - 來源乙：{b}\n  - 本手冊處理與建議：**{c}**")
    L.append("")
    return "\n".join(L)
