#!/usr/bin/env python3
"""
Fix the phone framing of the generated Figma audit site (idempotent).

Run against a built `figma/` site directory before uploading it:

    python3 scripts/fix_phone_framing.py /path/to/figma-site

What it fixes:
  * `.phone__scroll` was given the content height (e.g. 900–2796 px) and the
    iframe was scaled by `844 / content_height` while CSS forced it to
    `width:100%; height:100%` — shrinking the page width to ~366 px inside a
    390 px screen, leaving right/bottom white gaps and clipping bottom bars.
    Now `.phone__scroll` is always the phone viewport (width × 844 px) and the
    iframe renders 1:1 inside it (transform removed, iframe height 844 px), so
    tall pages scroll naturally inside their own iframe.
  * `.phone__island` was often hidden inline (`style="display:none"`). It is
    shown on every phone, placed at screen y = 12..44 px (Dynamic Island zone),
    above the iframe and non-blocking for clicks.

Pages inside the phone are expected to handle top safe area (header below
~58 px) and a fixed bottom bar (`position:fixed; bottom:0`) themselves — see
the `sis-*.html` screens in `v1new-build/`.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

SCREEN_H = 844


def patch_site_css(css: str) -> str:
    def sub_rule(selector: str, pattern: str, repl: str, text: str) -> str:
        new, n = re.subn(pattern, repl, text, count=1)
        assert n == 1, f"rule not found in site.css: {selector}"
        return new

    css = sub_rule(
        ".phone__island",
        r"\.phone__island\{[^}]*\}",
        ".phone__island{position:absolute;top:calc(var(--bezel) + 12px);left:50%;"
        "width:110px;height:32px;margin-left:-55px;border-radius:16px;background:#000;"
        "z-index:5;pointer-events:none}",
        css,
    )
    css = sub_rule(
        ".phone__screen iframe",
        r"\.phone__screen iframe\{[^}]*\}",
        ".phone__screen iframe{display:block;border:0;width:100%;height:100%;transform:none;pointer-events:none}",
        css,
    )
    css = sub_rule(
        ".phone__scroll",
        r"\.phone__scroll\{[^}]*\}",
        ".phone__scroll{position:absolute;top:0;left:0;overflow:hidden}",
        css,
    )
    return css


def patch_html(html: str) -> str:
    def fix_scroll_open(m: re.Match) -> str:
        style = m.group(1)
        if re.search(r"height:[0-9.]+px", style):
            style = re.sub(r"height:[0-9.]+px", f"height:{SCREEN_H}px", style, count=1)
        else:
            style = style.rstrip(";") + f";height:{SCREEN_H}px"
        return f'<div class="phone__scroll" style="{style}">'

    out, n_scroll = re.subn(
        r'<div class="phone__scroll" style="([^"]*)">', fix_scroll_open, html
    )
    assert n_scroll == html.count('class="phone__scroll"')

    def clean_iframe_tag(tag: str) -> str:
        tag = re.sub(r'\s+style="[^"]*transform\s*:\s*scale\([^"]*"', "", tag)
        if re.search(r'\bheight="\d+"', tag):
            tag = re.sub(r'\bheight="\d+"', f'height="{SCREEN_H}"', tag, count=1)
        else:
            tag = tag.replace("<iframe", f'<iframe height="{SCREEN_H}"', 1)
        return tag

    out = re.sub(
        r'(<div class="phone__scroll" style="[^"]*">)(<iframe[^>]*>)',
        lambda m: m.group(1) + clean_iframe_tag(m.group(2)),
        out,
    )

    out = out.replace('<span class="phone__island" style="display:none"></span>',
                      '<span class="phone__island"></span>')
    out = out.replace('<span class="phone__island" style="display: none"></span>',
                      '<span class="phone__island"></span>')
    return out


def main() -> int:
    root = Path(sys.argv[1])
    css_path = root / "site.css"
    old_css = css_path.read_text(encoding="utf-8")
    new_css = patch_site_css(old_css)
    if new_css != old_css:
        css_path.write_text(new_css, encoding="utf-8")
    changed = ["site.css"] if new_css != old_css else []
    targets = sorted(root.glob("page-*.html")) + sorted(root.glob("detail/*.html"))
    for p in targets:
        old = p.read_text(encoding="utf-8")
        new = patch_html(old)
        if new != old:
            p.write_text(new, encoding="utf-8")
            changed.append(str(p.relative_to(root)))
    print(f"patched {len(changed)} files in {root}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
