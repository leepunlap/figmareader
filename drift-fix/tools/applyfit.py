#!/usr/bin/env python3
"""Apply measured font-size corrections produced by tools/autofit.py.

Reads tools/work/<slug>-fit.json, groups lines per (class, current size)
block, and for every block whose median source advance differs from the
current size by >= --min (default 0.25px) with good correlation and a tight
spread, writes the correction:

  * css mode    — appends an override rule to assets/v1/<stem>.css
                  (`.ROOT .cls1.cls2 { font-size: Tpx; letter-spacing: 0 }`,
                  letter-spacing zeroed only when the block had one; the
                  source export carries no CJK letter-spacing)
  * inline mode — for elements whose size lives in a style attribute
                  (cdc__t / cdo__t pages), rewrites that attribute in the
                  page html.

Nothing else is touched; no weight changes (stem shadows stay tuned).

    python3 drift-fix/tools/applyfit.py v1-home --dry
    python3 drift-fix/tools/applyfit.py v1-home
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
BUILD = TOOLS.parent

# root class of the per-screen stylesheet, e.g. .v1-favourites-expired
ROOT_CACHE = {}


def root_class(slug: str) -> str:
    if slug in ROOT_CACHE:
        return ROOT_CACHE[slug]
    stem = slug[3:] if slug.startswith("v1-") else slug
    css = BUILD / "assets" / "v1" / f"{stem}.css"
    m = re.search(r"^(\.v1[\w-]*)", css.read_text(encoding="utf-8"), re.M)
    root = m.group(1) if m else f".v1-{slug}"
    ROOT_CACHE[slug] = root
    return root


def stem_of(slug: str) -> str:
    return slug[3:] if slug.startswith("v1-") else slug


def blocks_of(rows):
    blocks = defaultdict(list)
    for r in rows:
        blocks[(r["cls"], r["fs"])].append(r)
    return blocks


def inline_elements(html: str, cls_first: str):
    """True if the first element carrying cls_first sets font-size inline."""
    m = re.search(r'class="([^"]*\b%s\b[^"]*)"\s+style="([^"]*)"'
                  % re.escape(cls_first), html)
    if not m:
        m = re.search(r'style="([^"]*)"\s+class="([^"]*\b%s\b[^"]*)"'
                      % re.escape(cls_first), html)
        return bool(m and "font-size" in m.group(1))
    return "font-size" in m.group(2)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("slugs", nargs="+")
    ap.add_argument("--min", type=float, default=0.25)
    ap.add_argument("--corr", type=float, default=0.55)
    ap.add_argument("--spread", type=float, default=0.5)
    ap.add_argument("--dry", action="store_true")
    ap.add_argument("--filter", default="",
                    help="only apply overrides whose selector matches this "
                         "substring (bisecting)")
    ap.add_argument("--keep-ls", action="store_true",
                    help="fold the block's existing letter-spacing into the "
                         "size (fs = T - ls) instead of zeroing it")
    args = ap.parse_args()

    for slug in args.slugs:
        fit_p = TOOLS / "work" / f"{slug}-fit.json"
        if not fit_p.exists():
            print(f"[skip] {slug}: no fit json (run autofit --json first)")
            continue
        rows = json.loads(fit_p.read_text(encoding="utf-8"))
        page_p = BUILD / f"{slug}.html"
        html = page_p.read_text(encoding="utf-8")
        css_p = BUILD / "assets" / "v1" / f"{stem_of(slug)}.css"
        css = css_p.read_text(encoding="utf-8")
        root = root_class(slug)
        added, patched, skipped = [], [], []
        for (cls, fs), rs in sorted(blocks_of(rows).items(),
                                    key=lambda kv: (kv[0][0], kv[0][1])):
            good = [r for r in rs if r["corr"] >= args.corr]
            if not good:
                skipped.append((cls, fs, "low-corr"))
                continue
            tgts = [r["T"] for r in good]
            spread = max(tgts) - min(tgts)
            if spread > args.spread:
                skipped.append((cls, fs, f"spread {spread:.2f}"))
                continue
            med = round(float(sorted(tgts)[len(tgts) // 2] if len(tgts) % 2
                           else (tgts[len(tgts) // 2 - 1] + tgts[len(tgts) // 2]) / 2), 2)
            d = med - fs
            if abs(d) < args.min:
                skipped.append((cls, fs, f"|d| {abs(d):.2f}"))
                continue
            ls0 = rs[0]["ls"] not in ("normal", "0px", "")
            cls_first = cls.split()[0]
            sel = f"{root} ." + ".".join(cls.split())
            if args.filter and args.filter not in sel and \
                    args.filter not in cls:
                skipped.append((cls, fs, "filtered"))
                continue
            if inline_elements(html, cls_first):
                pat = re.compile(
                    r'(class="[^"]*\b%s\b[^"]*"\s+style="[^"]*font-size:)'
                    r'([\d.]+)px' % re.escape(cls_first))
                n = 0

                def repl(mo, med=med):
                    nonlocal n
                    if abs(float(mo.group(2)) - fs) < 0.01:
                        n += 1
                        return mo.group(1) + f"{med}px"
                    return mo.group(0)
                new_html = pat.sub(repl, html)
                if n:
                    patched.append((cls, fs, med, n))
                    html = new_html
                else:
                    skipped.append((cls, fs, "inline: no match"))
            else:
                sel = f"{root} ." + ".".join(cls.split())
                decl = f"font-size:{med}px;" + ("letter-spacing:0;" if ls0 else "")
                added.append((sel, decl))
                css += (f"\n/* autofit 2026-12-31: measured source advance */\n"
                        f"{sel} {{ {decl} }}\n")
        print(f"=== {slug} ===")
        for sel, decl in added:
            print(f"  css  + {sel} {{ {decl} }}")
        for cls, fs, med, n in patched:
            print(f"  html ~ {cls} @{fs} -> {med}  ({n} elements)")
        for cls, fs, why in skipped:
            print(f"  skip {cls} @{fs}: {why}")
        if not args.dry and (added or patched):
            if added:
                css_p.write_text(css, encoding="utf-8")
            if patched:
                page_p.write_text(html, encoding="utf-8")
            print(f"  wrote {css_p.name}" + (" + page" if patched else ""))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())