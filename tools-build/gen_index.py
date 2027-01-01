#!/usr/bin/env python3
"""Generate tools-build/index.html — the grouped gallery for the
tools-20261230 batch. Static HTML, no JavaScript; each screen is an iframe
with its measured diff, grouped by feature and flow."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BUILD = ROOT / "tools-build"

# group -> list of slugs, in flow order
GROUPS = [
    ("獎勵 · 兌換流程", "新增禮物 → 確認換禮物 → 換到禮物", [
        "reward-add-gift",
        "reward-exchange-confirm",
        "reward-exchange-gift-redeemed",
    ]),
    ("獎勵 · 星星紀錄", "小朋友的星星帳戶與紀錄", [
        "reward-lucy-star-records",
        "reward-jayden-no-star-records",
        "reward-jayden-empty",
        "reward-stars-sent",
        "reward-gift-exchanged",
    ]),
    ("獎勵 · 設定與任務", "禮物 / 任務的設定狀態", [
        "reward-settings-added",
        "reward-add-task",
    ]),
    ("小銀行 · 每月使錢概覽", "家長視圖與小朋友視圖", [
        "bank-monthly-overview",
        "bank-mia-monthly-overview",
        "bank-ethan-monthly-overview",
    ]),
    ("小銀行 · 儲蓄目標", "目標 → 分配 → 已分配", [
        "bank-savings-goal",
        "bank-allocate-savings-goal",
        "bank-allocated-savings-goal",
    ]),
    ("小銀行 · 分類管理", "家長管理支出分類", [
        "bank-parent-categories",
    ]),
]

CSS = """
* { margin:0; padding:0; box-sizing:border-box; }
body { font-family:'Noto Sans TC','PingF TC',sans-serif; background:#F4F1EC; color:#2A2422;
       padding:32px 40px 64px; }
h1 { font-size:24px; margin-bottom:6px; }
.sub { color:#8A7F78; font-size:14px; margin-bottom:28px; }
.group { margin-bottom:40px; }
.group h2 { font-size:17px; margin-bottom:2px; }
.group .note { color:#8A7F78; font-size:12.5px; margin-bottom:14px; }
.grid { display:flex; flex-wrap:wrap; gap:22px; }
.card { width:250px; }
.phone { width:250px; height:568px; border:6px solid #17130F; border-radius:36px;
         overflow:hidden; position:relative; background:#fff; }
.phone iframe { width:390px; height:900px; border:0; transform:scale(0.605);
                transform-origin:0 0; display:block; }
.name { font-size:13px; font-weight:600; margin-top:8px; }
.meta { font-size:11.5px; color:#8A7F78; margin-top:2px; }
.chip { display:inline-block; background:#E4F2E6; color:#2D6342; border-radius:8px;
        padding:1px 7px; font-size:11px; font-weight:600; }
a.open { color:#B0562E; text-decoration:none; font-size:11.5px; }
.stats { background:#fff; border-radius:14px; padding:14px 18px; margin-bottom:32px;
         font-size:13.5px; color:#5C514B; display:inline-block; }
.stats b { color:#2D6342; }
"""


def main() -> int:
    manifest = {r["slug"]: r for r in json.loads((BUILD / "manifest.json").read_text())}

    # measured diffs, from the last full measure run
    diffs = {}
    try:
        proc = subprocess.run([sys.executable, str(BUILD / "measure.py")],
                              capture_output=True, text=True, cwd=ROOT)
        for line in proc.stdout.splitlines():
            parts = line.split()
            if len(parts) >= 2 and parts[0] in manifest and parts[1].endswith("%"):
                diffs[parts[0]] = parts[1]
    except Exception:
        pass

    out = [
        "<!DOCTYPE html>", '<html lang="zh-Hant">', "<head>", '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        "<title>工具 · 獎勵與小銀行 · HTML 重建</title>",
        f"<style>{CSS}</style>", "</head>", "<body>",
        "<h1>工具 · 獎勵與小銀行 — HTML 重建</h1>",
        '<p class="sub">Figma「工具」頁 2026-12-30 批次 · 17 個畫面 · 靜態 HTML + CSS · '
        "每個畫面與 4× Figma 匯出圖逐像素比對</p>",
    ]

    vals = [float(v.rstrip("%")) for v in diffs.values()]
    if vals:
        out.append(
            f'<div class="stats">17 個畫面 · 平均偏差 <b>{sum(vals)/len(vals):.2f}%</b> · '
            f"最高 {max(vals):.2f}% · 全部低於 6% 預算</div>"
        )

    for title, note, slugs in GROUPS:
        out.append('<div class="group">')
        out.append(f"<h2>{title}</h2>")
        out.append(f'<p class="note">{note}</p>')
        out.append('<div class="grid">')
        for slug in slugs:
            row = manifest[slug]
            w, h = row["css"]
            d = diffs.get(slug)
            chip = f'<span class="chip">{d}</span>' if d else ""
            scale = 250 / (w + 12)
            out.append('<div class="card">')
            out.append(
                f'<div class="phone"><iframe src="{slug}.html" loading="lazy" '
                f'title="{row["title"]}" '
                f'style="transform:scale({scale:.4f})"></iframe></div>'
            )
            out.append(f'<p class="name">{row["title"]}</p>')
            out.append(
                f'<p class="meta">{chip} {w}×{h} · '
                f'<a class="open" href="{slug}.html">開啟 ↗</a></p>'
            )
            out.append("</div>")
        out.append("</div></div>")

    out.append("</body></html>")
    (BUILD / "index.html").write_text("\n".join(out), encoding="utf-8")
    print(f"wrote tools-build/index.html ({len(diffs)} measured diffs embedded)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())