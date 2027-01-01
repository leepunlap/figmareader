#!/usr/bin/env python3
"""
Render + pixel-diff the tools-20261230 batch against the 4x Figma exports.

    python3 tools-build/measure.py                 # every built screen
    python3 tools-build/measure.py reward-add-gift # one screen

Uses the same machinery as scripts/render_check.py (headless Chrome at 2x,
|ΔRGB| sum > 24 counts as different).

Output: /tmp/figma-render/<slug>.png and <slug>-diff.png
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import render_check as rc  # noqa: E402

BUILD = Path(__file__).resolve().parent


def screens() -> dict:
    out = {}
    for row in json.loads((BUILD / "manifest.json").read_text(encoding="utf-8")):
        slug = row["slug"]
        out[slug] = {
            "page": f"{slug}.html",
            "source": str(ROOT / row["dir"] / row["file"]),
            "w": int(row["css"][0]),
            "h": int(round(row["css"][1])),
        }
    return out


def main() -> int:
    names = [a for a in sys.argv[1:] if not a.startswith("-")]
    all_screens = screens()
    if not names:
        names = list(all_screens)
    print(f"{'screen':32s} {'diff px %':>10s} {'mean ch':>9s}")
    results = {}
    for name in names:
        spec = all_screens.get(name)
        if spec is None:
            print(f"[skip] unknown screen {name}")
            continue
        if not (BUILD / spec["page"]).exists():
            print(f"[skip] {name} (not built yet)")
            continue
        html = (BUILD / spec["page"]).read_text(encoding="utf-8")
        html = html.replace("<body>", '<body class="render">')
        html = html.replace(
            "<head>", f'<head>\n<base href="file://{BUILD}/">', 1
        )
        rc.WORK.mkdir(parents=True, exist_ok=True)
        (rc.WORK / spec["page"]).write_text(html, encoding="utf-8")
        shot = rc.shoot(spec["page"], spec["h"], width=spec["w"], scale=2)
        res = rc.compare(shot, Path(spec["source"]), name, 2)
        results[name] = res["pct"]
        print(f"{name:32s} {res['pct']:9.2f}% {res['mean']:9.2f}")
    if results:
        mean = sum(results.values()) / len(results)
        over = {k: v for k, v in results.items() if v > 6}
        print(f"\n{len(results)} screens · mean {mean:.2f}% · over 6%: {len(over)}")
        for k, v in sorted(over.items(), key=lambda kv: -kv[1]):
            print(f"  {k} {v:.2f}%")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())