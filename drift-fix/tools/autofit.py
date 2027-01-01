#!/usr/bin/env python3
"""Measurement-driven font-size autofit for drift-fix screens.

Method (per text line recorded by tools/linegeo.py):

  The render is a clean ruler: its per-glyph advance is exactly
  fs + letter-spacing (CJK is 1 em, text-spacing-trim: space-all).  The
  source export is drawn at the TRUE design size T, which is what the page
  should use.  We template-match the source's ink column profile against the
  render's, sweeping a scale factor k:  T = k * (fs + ls).  Template
  matching (instead of a run-mode or blind autocorrelation) is robust to
  glyphs that split into two ink runs at 4x, to short 2-glyph lines, and to
  mixed Latin/CJK lines.  A low correlation flags a line whose page text no
  longer matches the export.

Also reported: dy (vertical ink offset, render vs source) for the residual
1px-offset hunt, and dx from the template shift.

    python3 drift-fix/tools/autofit.py v1-home            # full table
    python3 drift-fix/tools/autofit.py v1-home --min 0.1  # only deltas
    python3 drift-fix/tools/autofit.py v1-home --suggest  # per-block proposal

Blocks are (css class, current font-size) groups — one size per design
block; the proposal is the median source size of the block's lines.

Requires: drift-fix/tools/work/<slug>-geo.json (linegeo.py) and a current
render at /tmp/figma-render/<slug>.png (drift-fix/measure.py <slug>).
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
from PIL import Image

TOOLS = Path(__file__).resolve().parent
BUILD = TOOLS.parent
RENDER_DIR = Path("/tmp/figma-render")
CJK = re.compile(r"[\u4e00-\u9fff\u3400-\u4dbf]")
ASCII = re.compile(r"[0-9A-Za-z]")

MANIFEST = json.loads((BUILD / "manifest.json").read_text(encoding="utf-8"))
SPECS = {r["slug"]: r for r in MANIFEST}


def smooth(a: np.ndarray, sigma: float = 0.7) -> np.ndarray:
    r = max(1, int(round(3 * sigma)))
    x = np.arange(-r, r + 1)
    k = np.exp(-(x ** 2) / (2 * sigma ** 2))
    k /= k.sum()
    if a.ndim == 1:
        return np.convolve(a, k, mode="same")
    pad = np.pad(a, ((0, 0), (r, r)), mode="constant")
    out = np.zeros_like(a)
    for i, w in enumerate(k):
        out += w * pad[:, i:i + a.shape[1]]
    return out


def ink_map(img: np.ndarray, y0: int, y1: int, x0: int, x1: int):
    """Deviation map of a crop (bg = modal min-channel value).  abs() so
    white-on-colour text (badges, header titles) counts as ink too."""
    band = img[y0:y1, x0:x1].min(axis=2)
    vals, counts = np.unique(band, return_counts=True)
    bg = float(vals[counts.argmax()])
    ink = np.abs(band.astype(float) - bg)
    ink[ink < 15] = 0.0
    return smooth(ink), bg


def ncc(p: np.ndarray, q: np.ndarray) -> float:
    p = p - p.mean()
    q = q - q.mean()
    d = float(np.sqrt((p * p).sum() * (q * q).sum()))
    return float((p * q).sum() / d) if d > 0 else 0.0


def template_match(src_prof: np.ndarray, ren_prof: np.ndarray,
                   k0: float, k1: float, kstep: float,
                   max_shift: int):
    """Best (k, shift, corr) with src[x] ~ ren[(x - shift)/k]."""
    L = len(src_prof)
    best = (0.0, k0, 0)
    n_k = int(round((k1 - k0) / kstep)) + 1
    for i in range(n_k):
        k = k0 + i * kstep
        xs = np.arange(L) / k
        qk = np.interp(xs, np.arange(len(ren_prof)), ren_prof,
                       left=0.0, right=0.0)
        qk = qk - qk.mean()
        for s in range(-max_shift, max_shift + 1):
            if s >= 0:
                a, b = src_prof[s:], qk[:L - s] if s else qk
            else:
                a, b = src_prof[:s], qk[-s:]
            if len(a) < 8:
                continue
            c = ncc(a, b)
            if c > best[0]:
                best = (c, k, s)
    return best


def measure_line(src4: np.ndarray, ren2: np.ndarray, ln: dict):
    """Source size estimate + offsets for one line.  All in css px."""
    fs = ln["fs"]
    ls = 0.0 if ln["ls"] in ("normal", "0px", "") else float(
        ln["ls"].replace("px", ""))
    adv_ren = fs + ls                      # render's true per-glyph advance
    x0 = max(0, int(round(ln["x"] * 2)) - 2)
    x1 = min(ren2.shape[1], int(round((ln["x"] + ln["w"]) * 2)) + 2)
    y0 = max(0, int(round(ln["y"] * 2)))
    y1 = min(ren2.shape[0], int(round((ln["y"] + ln["h"]) * 2)))
    if x1 - x0 < 8 or y1 - y0 < 6:
        return None
    # source at 4x over the same css rect, then to 2x (LANCZOS, as compare)
    sx0, sy0, sx1, sy1 = x0 * 2, y0 * 2, x1 * 2, y1 * 2
    crop = Image.fromarray(src4[sy0:sy1, sx0:sx1].astype(np.uint8))
    crop = crop.resize((x1 - x0, y1 - y0), Image.LANCZOS)
    src2 = np.asarray(crop).astype(int)

    s_ink, _ = ink_map(src2, 0, y1 - y0, 0, x1 - x0)
    r_ink, _ = ink_map(ren2, y0, y1, x0, x1)
    s_prof = smooth(s_ink.sum(axis=0))
    r_prof = smooth(r_ink.sum(axis=0))
    corr, k, shift = template_match(s_prof, r_prof, 0.85, 1.15, 0.005, 6)
    T = k * adv_ren

    # vertical offset from ink tops (both windows identical css rect)
    s_top = np.nonzero(s_ink.max(axis=1) > 8)[0]
    r_top = np.nonzero(r_ink.max(axis=1) > 8)[0]
    dy = (r_top[0] - s_top[0]) / 2 if len(s_top) and len(r_top) else 0.0
    return {
        "T": T, "delta": T - fs, "corr": corr, "k": k,
        "dx": shift / 2, "dy": dy,
        "adv_ren": adv_ren,
    }


def measure_lines(slug: str):
    geo = json.loads((TOOLS / "work" / f"{slug}-geo.json").read_text())
    spec = SPECS[slug]
    src4 = np.asarray(Image.open(BUILD / spec["source"]).convert("RGB")).astype(int)
    ren_p = RENDER_DIR / f"{slug}.png"
    if not ren_p.exists():
        raise SystemExit(f"[error] no render {ren_p}; run measure.py {slug} first")
    ren2 = np.asarray(Image.open(ren_p).convert("RGB")).astype(int)
    w = int(spec["css"][0])
    if src4.shape[1] != w * 4:
        raise SystemExit(f"[error] source width {src4.shape[1]} != 4x css {w}")
    if ren2.shape[1] != w * 2:
        raise SystemExit(f"[error] render width {ren2.shape[1]} != 2x css {w}")

    rows = []
    for ln in geo:
        text = ln["text"]
        if len(CJK.findall(text)) < 1 and not ASCII.search(text):
            continue
        if not text.strip():
            continue
        m = measure_line(src4, ren2, ln)
        if not m:
            continue
        rows.append({
            "cls": ln["cls"], "text": text, "y": ln["y"], "fs": ln["fs"],
            "ls": ln["ls"], "fw": ln["fw"],
            "mixed": bool(ASCII.search(text)),
            **m,
        })
    return rows


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("slugs", nargs="+")
    ap.add_argument("--min", type=float, default=0.0,
                    help="only show rows with |delta| >= this")
    ap.add_argument("--suggest", action="store_true",
                    help="per-block proposal instead of the line table")
    ap.add_argument("--json", action="store_true",
                    help="also write tools/work/<slug>-fit.json")
    args = ap.parse_args()

    for slug in args.slugs:
        rows = measure_lines(slug)
        if args.json:
            (TOOLS / "work" / f"{slug}-fit.json").write_text(
                json.dumps(rows, ensure_ascii=False, indent=1),
                encoding="utf-8")
        print(f"\n=== {slug} ({len(rows)} lines) ===")
        if args.suggest:
            blocks = defaultdict(list)
            for r in rows:
                blocks[(r["cls"], r["fs"])].append(r)
            print(f"{'class @fs':44s} {'n':>2s} {'tgt':>6s} {'delta':>6s}  note")
            for (cls, fs), rs in sorted(blocks.items(),
                                         key=lambda kv: (kv[0][0], kv[0][1])):
                good = [r for r in rs if r["corr"] >= 0.45]
                note = ""
                if not good:
                    print(f"{(cls + ' @' + str(fs)):44s} {len(rs):2d} "
                          f"{'?':>6s} {'?':>6s}  all low-corr, inspect")
                    continue
                tgts = [r["T"] for r in good]
                med = float(np.median(tgts))
                spread = max(tgts) - min(tgts)
                d = med - fs
                if len(good) < len(rs):
                    note += f"LOWCORR x{len(rs) - len(good)} "
                if spread > 0.4:
                    note += f"SPREAD {spread:.2f} "
                if abs(d) >= 0.05:
                    note += f"-> {med:.2f}px"
                print(f"{(cls + ' @' + str(fs)):44s} {len(rs):2d} "
                      f"{med:6.2f} {d:+6.2f}  {note}")
            continue
        print(f"{'y':>7s} {'fs':>5s} {'T':>6s} {'dlt':>6s} {'corr':>5s} "
              f"{'dx':>4s} {'dy':>4s}  text")
        for r in sorted(rows, key=lambda r: r["y"]):
            if abs(r["delta"]) < args.min:
                continue
            tag = " ~" if r["mixed"] else ""
            if r["corr"] < 0.45:
                tag += " LOWCORR"
            print(f"{r['y']:7.1f} {r['fs']:5.2f} {r['T']:6.2f} "
                  f"{r['delta']:+6.2f} {r['corr']:5.2f} {r['dx']:+4.1f} "
                  f"{r['dy']:+4.1f}{tag} {r['text'][:22]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())