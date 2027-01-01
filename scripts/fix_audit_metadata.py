#!/usr/bin/env python3
"""
Make audit gallery headers, notes, and card role labels consistent with card grids (no JS added).

Usage:
    python3 scripts/fix_audit_metadata.py <site_dir> [--v1-manifest <v1-20261229-manifest.json>]

Idempotent: re-running on an already patched site produces identical bytes.
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

STATUS_LABELS = ["已驗證", "偏差", "待重驗", "未建立", "待讀取"]


def card_parts(card: str):
    name_m = re.search(r'<p class="name">(.*?)</p>', card, re.S)
    name = name_m.group(1).strip() if name_m else ""
    src_m = re.search(r'iframe src="([^"]+)"', card)
    src = src_m.group(1) if src_m else ""
    return name, src


def add_meta_tag(card: str, label: str) -> str:
    tag = f'<span class="kind">{label}</span>'
    if tag in card:
        return card
    if '<p class="meta">' in card:
        return card.replace('<p class="meta">', f'<p class="meta">{tag} ', 1)
    return card


def append_links(card: str, links_html: str, site_dir: Path) -> str:
    # insert only links whose target file exists in site_dir, and dedupe by href
    items = re.findall(r'<a href="([^"]+)">[^<]+</a>', links_html)
    to_add = []
    for href in items:
        target = href.split("#")[0]
        if (site_dir / target).exists() and f'href="{href}"' not in card:
            a = re.search(rf'<a href="{re.escape(href)}">[^<]+</a>', links_html)
            if a:
                to_add.append(a.group(0))
    if not to_add:
        return card
    frag = "".join(to_add)
    m = re.search(r'<p class="links">(.*?)</p>', card, re.S)
    if m:
        inner = m.group(1)
        sep = " " if inner.strip() else ""
        new_inner = (inner.rstrip() + sep + frag).strip() if inner.strip() else frag
        return card[: m.start(1)] + new_inner + card[m.end(1):]
    return card.replace("</figcaption>", f'<p class="links">{frag}</p></figcaption>', 1)


def set_note(html: str, fn) -> str:
    m = re.search(r'<p class="note">(.*?)</p>', html, re.S)
    if not m:
        return html
    new_inner = fn(m.group(1))
    return html[: m.start(1)] + new_inner + html[m.end(1):]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("site_dir")
    ap.add_argument("--v1-manifest", default="")
    args = ap.parse_args()
    site = Path(args.site_dir)

    v1_by_cand = {}
    if args.v1_manifest and Path(args.v1_manifest).exists():
        mdata = json.loads(Path(args.v1_manifest).read_text(encoding="utf-8"))
        for row in mdata.get("frames", []):
            for k in ("candidate", "label"):
                if row.get(k):
                    v1_by_cand[row[k]] = row

    totals_by_page = {}
    for page_path in sorted(site.glob("page-*.html")):
        html = page_path.read_text(encoding="utf-8")
        cards = re.findall(r"<figure class=\"card [^\"]*\">.*?</figure>", html, re.S)
        if not cards:
            continue

        counts = {lbl: 0 for lbl in STATUS_LABELS}
        seen_src = set()
        out_cards = []

        for card in cards:
            name, src = card_parts(card)
            chip_m = re.search(r'<span class="chip chip--[a-z]+">([^<]+)</span>', card)
            if chip_m and chip_m.group(1) in counts:
                counts[chip_m.group(1)] += 1

            stem = src[:-5] if src.endswith(".html") else ""
            new_card = card

            if 'card--missing' in card:
                if "<span class=\"kind\">元件</span>" in card:
                    new_card = add_meta_tag(new_card, "非獨立頁面")
                elif name in ("功能开发中弹窗", "比賽-排序", "比賽-时间筛选", "玩樂-排序"):
                    new_card = add_meta_tag(new_card, "浮層/彈窗")

            # helpful cross-links on missing overlays/components (only existing targets)
            link_map = {
                "比賽-排序": '<a href="v73-competition2-08.html">已建近似雙胞胎 ↗</a>',
                "玩樂-排序": '<a href="v73-competition2-08.html">已建近似雙胞胎 ↗</a>',
                "比賽-时间筛选": '<a href="v73-competition2-04.html">已建近似雙胞胎 ↗</a>',
                "點贊反饋": '<a href="v1-chat-like-feedback.html">相關已建頁 ↗</a>',
                "點踩反饋": '<a href="v1-chat-dislike-feedback.html">相關已建頁 ↗</a>',
            }
            if name in link_map and 'card--missing' in card:
                new_card = append_links(new_card, link_map[name], site)

            # duplicate built iframe cards on Lion page
            if page_path.name == "page-lion.html" and src:
                if src in seen_src:
                    new_card = add_meta_tag(new_card, "同源重複")
                else:
                    seen_src.add(src)

            # built partial / non-screen component cards on v1 page
            if page_path.name == "page-v1.html" and 'card--missing' not in card and stem in v1_by_cand:
                kind = v1_by_cand[stem].get("kind")
                if kind and kind != "screen" and '<span class="kind">' not in new_card:
                    new_card = add_meta_tag(new_card, "局部/系統圖層")

            out_cards.append(new_card)

        # splice cards back in order
        it = iter(out_cards)
        new_html = re.sub(r"<figure class=\"card [^\"]*\">.*?</figure>", lambda m: next(it), html, flags=re.S)

        # rewrite header <p class="sub"> from computed chip counts
        ver = counts["已驗證"]
        drift = counts["偏差"]
        pend = counts["待重驗"]
        miss = counts["未建立"]
        unread = counts["待讀取"]
        built = ver + drift + pend
        assert built + miss + unread == len(cards), (page_path.name, counts, len(cards))

        def sub_repl(m):
            prefix = m.group(1).split("·")[0].strip()
            return (
                f'<p class="sub">{prefix} · 已建立 {built} · 已驗證 {ver} · '
                f'偏差 {drift} · 待重驗 {pend} · 未建立 {miss} · 待讀取 {unread}</p>'
            )

        new_html, nsub = re.subn(r'<p class="sub">(.*?)</p>', sub_repl, new_html, count=1)
        assert nsub == 1
        totals_by_page[page_path.name] = {"cards": len(cards), "built": built, "verified": ver, "drift": drift, "pending": pend, "missing": miss}

        # page-specific notes
        if page_path.name == "page-tasks.html":
            new_html = set_note(new_html, lambda old: (
                "十個頂層圖層：6 個已建畫面（原 Tasks 4 個畫面中的部分及後補畫面，含 Day-1 長畫板與 C01 完成頁），"
                "以及 4 張「未建立」卡 —— 它們是 Figma 的「元件」層級圖層（寬 318px 的步驟反應與「孩子還不想做」子元件），"
                "屬於 Day-1 步驟卡內部零件、並非獨立手機畫面（卡上已標記「非獨立頁面」）。"
            ))
        elif page_path.name == "page-yuer-module.html":
            def yuer_note(old):
                s = old.replace("整頁未建立。", "")
                if "非缺少的獨立全頁畫面" not in s:
                    s = s.replace(
                        "清單見 source/yuer-20261229/manifest.json。",
                        "清單見 source/yuer-20261229/manifest.json。<br>說明：下方 5 張「未建立」卡皆為元件實例或外層零件（Header / Footer / 捲動容器 / logo 等，多已內嵌於已建頁面），並非缺少的獨立全頁畫面。"
                    )
                return s
            new_html = set_note(new_html, yuer_note)
        elif page_path.name == "page-v1.html":
            def v1_note(old):
                if "2026-12-31 狀態更新" not in old:
                    return old + (
                        "<br>2026-12-31 狀態更新：先前 12 張新畫面（姐姐日程 8、改善意見 4）現已全部建成並已驗證。"
                        "現有 15 張「未建立」卡中，11 張為元件（已標「非獨立頁面」）、4 張為彈窗／篩選浮層（已標「浮層/彈窗」，"
                        "其中排序與時間篩選已附已建 7.3 近似雙胞胎連結），並無未建的純全頁新畫面。"
                    )
                return old
            new_html = set_note(new_html, v1_note)
        elif page_path.name == "page-lion.html":
            def lion_note(old):
                if "2026-12-31 重複卡說明" not in old:
                    return old + (
                        "<br>2026-12-31 重複卡說明：23 張畫廊卡實際對應 11 個獨立 HTML 頁面，其中 12 張重複引用同一 HTML 的卡已標記「同源重複」（不應視為 12 個獨立畫面）。"
                        "5 張「偏差」卡同樣只對應 2 個獨立頁面（lion-06 與 lion-09）。"
                    )
                return old
            new_html = set_note(new_html, lion_note)
        elif page_path.name == "page-tools.html":
            diffs = [float(x) for x in re.findall(r'<span class="num">([0-9.]+)%</span>', new_html)]
            mean_diff = sum(diffs) / len(diffs) if diffs else 0.0
            new_html = set_note(new_html, lambda old: re.sub(r"平均 [0-9.]+%", f"平均 {mean_diff:.2f}%", old))

        assert "<script" not in new_html.lower(), f"script tag in {page_path.name}"
        page_path.write_text(new_html, encoding="utf-8")

    idx = site / "index.html"
    if idx.exists():
        t = idx.read_text(encoding="utf-8")
        assert "<script" not in t.lower()
        # verify index summary sub numbers still consistent with totals across pages
        tot_built = sum(v["built"] for v in totals_by_page.values())
        tot_ver = sum(v["verified"] for v in totals_by_page.values())
        tot_drift = sum(v["drift"] for v in totals_by_page.values())
        tot_pend = sum(v["pending"] for v in totals_by_page.values())
        tot_miss = sum(v["missing"] for v in totals_by_page.values())
        print("page card totals:", json.dumps({
            "cards": sum(v["cards"] for v in totals_by_page.values()),
            "built": tot_built, "verified": tot_ver, "drift": tot_drift,
            "pending": tot_pend, "missing": tot_miss}, ensure_ascii=False))
        m = re.search(r"已建立 (\d+) · 已驗證 (\d+) · 偏差 (\d+) · 待重驗 (\d+) · 未建立 (\d+)", t)
        if m:
            vals = tuple(int(x) for x in m.groups())
            assert vals == (tot_built, tot_ver, tot_drift, tot_pend, tot_miss), (vals, (tot_built, tot_ver, tot_drift, tot_pend, tot_miss))
            print("index.html summary sub verified consistent:", vals)
    print("audit metadata updated in", site)


if __name__ == "__main__":
    main()
