#!/usr/bin/env python3
"""Extract per-line text geometry from a drift-fix page via headless Chrome.

Renders the page exactly like drift-fix/measure.py does (same base-href and
body.render injection), but with --dump-dom and a measurement script that
records, for every element carrying direct text:

    class, tag, text, rect(x,y,w,h in css px), computed font-size,
    letter-spacing, font-weight, font-family, color

The measurement script lives only in the throwaway copy under
/tmp/figma-render/geo/ — the real pages are never touched.

    python3 drift-fix/tools/linegeo.py v1-home
    python3 drift-fix/tools/linegeo.py v1-home v1-invite-1

Writes drift-fix/tools/work/<slug>-geo.json
"""

from __future__ import annotations

import html
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
BUILD = TOOLS.parent                      # drift-fix/
ROOT = BUILD.parent                       # repo root
WORK = Path("/tmp/figma-render/geo")
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

MANIFEST = json.loads((BUILD / "manifest.json").read_text(encoding="utf-8"))
SPECS = {r["slug"]: r for r in MANIFEST}

# runs after the page's own stylesheets; records one entry per text line
PROBE = """
<script>
(function () {
  function collect() {
    if (window.__linegeoDone) return;
    window.__linegeoDone = true;
    var out = [];
    var els = document.querySelectorAll('.v1 *');
    for (var i = 0; i < els.length; i++) {
      var el = els[i];
      var txt = '';
      for (var j = 0; j < el.childNodes.length; j++) {
        var n = el.childNodes[j];
        if (n.nodeType === 3) txt += n.textContent;
      }
      if (!txt.trim()) continue;
      var r = document.createRange();
      r.selectNodeContents(el);
      var b = r.getBoundingClientRect();
      var cs = getComputedStyle(el);
      out.push({
        cls: (el.className || '').toString(),
        tag: el.tagName,
        text: txt.trim(),
        x: Math.round(b.x * 100) / 100,
        y: Math.round(b.y * 100) / 100,
        w: Math.round(b.width * 100) / 100,
        h: Math.round(b.height * 100) / 100,
        fs: parseFloat(cs.fontSize),
        ls: cs.letterSpacing,
        fw: cs.fontWeight,
        ff: cs.fontFamily,
        color: cs.color
      });
    }
    var pre = document.createElement('pre');
    pre.id = '__linegeo';
    pre.textContent = JSON.stringify(out);
    document.body.appendChild(pre);
  }
  if (document.fonts && document.fonts.ready) {
    document.fonts.ready.then(collect);
    setTimeout(collect, 4000);   // fallback if fonts.ready never settles
  } else {
    setTimeout(collect, 500);
  }
})();
</script>
"""


def shoot_dom(slug: str) -> str:
    spec = SPECS[slug]
    src = (BUILD / f"{slug}.html").read_text(encoding="utf-8")
    src = src.replace("<body>", '<body class="render">')
    src = src.replace("<head>", f'<head>\n<base href="file://{BUILD}/">', 1)
    src = src.replace("</body>", PROBE + "</body>")
    WORK.mkdir(parents=True, exist_ok=True)
    page = WORK / f"{slug}.html"
    page.write_text(src, encoding="utf-8")

    profile = WORK / f"profile-{os.getpid()}-{slug}"
    if profile.exists():
        shutil.rmtree(profile, ignore_errors=True)
    profile.mkdir(parents=True, exist_ok=True)
    cmd = [
        CHROME,
        "--headless=new",
        "--disable-gpu",
        "--hide-scrollbars",
        "--no-first-run",
        "--no-default-browser-check",
        "--disable-extensions",
        "--allow-file-access-from-files",
        "--force-device-scale-factor=2",
        "--virtual-time-budget=12000",
        "--user-data-dir=%s" % profile,
        "--window-size=%d,%d" % (int(spec["css"][0]), int(spec["css"][1])),
        "--dump-dom",
        "file://%s" % page,
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
    shutil.rmtree(profile, ignore_errors=True)
    return res.stdout


def parse_geo(dump: str) -> list:
    m = re.search(r'<pre id="__linegeo">(.*?)</pre>', dump, re.S)
    if not m:
        raise SystemExit("[error] probe did not run (no __linegeo pre in dump)")
    return json.loads(html.unescape(m.group(1)))


def main() -> int:
    slugs = sys.argv[1:]
    if not slugs:
        raise SystemExit("usage: linegeo.py <slug> [...]")
    (TOOLS / "work").mkdir(exist_ok=True)
    for slug in slugs:
        if slug not in SPECS:
            print(f"[skip] unknown slug {slug}")
            continue
        dump = shoot_dom(slug)
        lines = parse_geo(dump)
        out = TOOLS / "work" / f"{slug}-geo.json"
        out.write_text(json.dumps(lines, ensure_ascii=False, indent=1),
                       encoding="utf-8")
        print(f"{slug}: {len(lines)} text lines -> {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())