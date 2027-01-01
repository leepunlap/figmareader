#!/usr/bin/env python3
"""Sub-pixel shift probe: for a css rect, find the (dx, dy) that best
registers the 2x render onto the 4x source, and report the hot-pixel
fraction before/after.  Used to find residual 1px list offsets and photo
misplacements that the ink-size fitter cannot see.

    python3 drift-fix/tools/bandshift.py v1-favourites-expired --rect 0,195,390,50
    python3 drift-fix/tools/bandshift.py v1-home --rects 0,60,390,120 0,300,390,200

Range +-6 css px, step 0.25 (render resampled bicubically).
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

TOOLS = Path(__file__).resolve().parent
BUILD = TOOLS.parent
RENDER_DIR = Path("/tmp/figma-render")

MANIFEST = json.loads((BUILD / "manifest.json").read_text(encoding="utf-8"))
SPECS = {r["slug"]: r for r in MANIFEST}


def load(slug: str):
    spec = SPECS[slug]
    src = Image.open(BUILD / spec["source"]).convert("RGB")
    ren = Image.open(RENDER_DIR / f"{slug}.png").convert("RGB")
    src2 = src.resize((ren.width, ren.height), Image.LANCZOS)
    return np.asarray(src2).astype(np.float32), np.asarray(ren).astype(np.float32)


def hotfrac(A, B, y0, y1, x0, x1):
    d = np.abs(A[y0:y1, x0:x1] - B[y0:y1, x0:x1]).sum(axis=2)
    return float((d > 24).mean()) * 100


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("slug")
    ap.add_argument("--rect", action="append", default=[],
                    help="x,y,w,h css (repeatable)")
    args = ap.parse_args()
    src, ren = load(args.slug)
    rects = [tuple(int(v) for v in r.split(",")) for r in args.rect]
    if not rects:
        print("no --rect given")
        return 1
    for (x, y, w, h) in rects:
        y0, y1 = y * 2, (y + h) * 2
        x0, x1 = x * 2, (x + w) * 2
        base = hotfrac(src, ren, y0, y1, x0, x1)
        m = 16  # margin so shifted content fills the window
        cy0, cy1 = max(0, y0 - m), min(src.shape[0], y1 + m)
        cx0, cx1 = max(0, x0 - m), min(src.shape[1], x1 + m)
        src_c = src[cy0:cy1, cx0:cx1]
        ren_img = Image.fromarray(ren[cy0:cy1, cx0:cx1].astype(np.uint8))
        best = (base, 0.0, 0.0)
        wy0, wy1 = y0 - cy0, y1 - cy0
        wx0, wx1 = x0 - cx0, x1 - cx0
        for dy in np.arange(-6, 6.01, 0.25):
            for dx in np.arange(-6, 6.01, 0.25):
                if dx == 0 and dy == 0:
                    continue
                sh = np.asarray(ren_img.transform(
                    ren_img.size, Image.AFFINE,
                    (1, 0, -dx * 2, 0, 1, -dy * 2),
                    resample=Image.BICUBIC)).astype(np.float32)
                f = hotfrac(src_c, sh, wy0, wy1, wx0, wx1)
                if f < best[0]:
                    best = (f, float(dx), float(dy))
        print(f"rect {x},{y},{w},{h}: base {base:.2f}%  best {best[0]:.2f}% "
              f"at dx={best[1]:+.2f} dy={best[2]:+.2f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())