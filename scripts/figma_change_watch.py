#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Figma screen & Aimeee `/figma` audit change detector (stdlib only).

Detects upstream Figma changes and build-progress changes without bulk-downloading
or committing Figma images (respects LISTEN-001 and LISTEN-002).

Layers watched:
  1. live       Live gallery pages on https://aimeee.roadlogica.com/figma/ (HTML only):
                card status (未建立 / 已驗證 / 偏差 / 待重驗), diff %, artboard size,
                Figma layer name, related/twin links, and page summary counts.
  2. source     macmini ~/src/figma manifests, referenced capture PNG SHA-256s, and
                MCode plugin receiver outputs (_export-manifest.json + *-tree.json).
                Hashes are computed on macmini; no PNG bytes cross the wire.
  3. local      Local *-build/ and drift-fix/ HTML + manifest titles, cross-matched
                against unbuilt `/figma` cards to find builds already done locally.
  4. upstream   OPTIONAL Figma REST metadata (`--figma-meta` with FIGMA_TOKEN env):
                file lastModified / version + top-level frame id/name/size/position.
                Metadata JSON only; never calls /v1/images or downloads renders.

Baseline is sticky: normal checks NEVER overwrite baseline.json. Unacknowledged
changes keep appearing until you run `--ack` (which backs up the old baseline first).

Usage examples:
  python3 scripts/figma_change_watch.py                    # check against baseline
  python3 scripts/figma_change_watch.py --list-unbuilt     # show 未建立 + 偏差/待重驗 now
  python3 scripts/figma_change_watch.py --ack              # accept current state as new baseline
  python3 scripts/figma_change_watch.py --watch 900        # poll every 15 min until Ctrl+C
  python3 scripts/figma_change_watch.py --exit-code        # exit 2 when unacknowledged changes exist
  FIGMA_TOKEN=... python3 scripts/figma_change_watch.py --figma-meta
  python3 scripts/figma_change_watch.py --live-only        # fast check (HTTPS HTML only, ~1-2s)
  python3 scripts/figma_change_watch.py --self-test        # run offline self-test suite

Cron example (every 15 min, live layer only; do not run API mode more often than hourly
because Figma Tier-1 file endpoints can have tight per-seat quotas):
  */15 * * * * cd /Users/blee/src/FigmaReader && /usr/bin/python3 scripts/figma_change_watch.py --live-only --exit-code >> analysis/figma-watch/cron.log 2>&1
"""

import argparse
import copy
import hashlib
import html
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from html.parser import HTMLParser

ROOT = pathlib.Path(__file__).resolve().parent.parent
DEFAULT_STATE_DIR = ROOT / "analysis" / "figma-watch"
DEFAULT_LIVE_BASE = "https://aimeee.roadlogica.com/figma/"
GALLERY_PAGES = [
    "page-v73.html",
    "page-tasks.html",
    "page-v1.html",
    "page-lion.html",
    "page-yuer-module.html",
    "page-tools.html",
]
DEFAULT_FILE_KEYS = ["RjjVVWYn25zPjN3RfJrUt8", "Zccqb2chXMrnCb6JzsqWVn"]
FIGMA_API = "https://api.figma.com/v1"

MACMINI_MANIFESTS = [
    "source/lion-20261229/manifest.json",
    "source/v1-20261229/manifest.json",
    "source/v1raw/manifest.json",
    "source/v1raw/screens/manifest.json",
    "source/v1raw73/screens/manifest.json",
    "source/yuer-20261229/manifest.json",
    "source/yuer/manifest.json",
]

STATUS_ORDER_BAD = {"未建立": 3, "待重驗": 2, "偏差": 1, "已驗證": 0}

REMOTE_SOURCE_PY = r'''
import hashlib, json, os, pathlib, socket

root = pathlib.Path.home() / "src" / "figma"
manifest_rels = __MANIFEST_RELS__

def sha256_file(p):
    h = hashlib.sha256()
    with open(str(p), "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def find_list(obj):
    if isinstance(obj, list):
        return obj
    if isinstance(obj, dict):
        for v in obj.values():
            if isinstance(v, list) and (not v or isinstance(v[0], dict)):
                return v
    return []

manifest_hashes = {}
captures = {}
errors = []

def register_png(png_path, manifest_rel, item):
    try:
        rel = str(png_path.resolve().relative_to(root))
    except Exception:
        rel = str(png_path)
    rec = captures.get(rel)
    if rec is None:
        size = None
        css = item.get("css") or item.get("pt") or item.get("px")
        if not css and item.get("css_width") and item.get("css_height"):
            css = [item.get("css_width"), item.get("css_height")]
        size = css
        st = png_path.stat()
        rec = {
            "png": rel,
            "pngSha256": sha256_file(png_path),
            "pngBytes": st.st_size,
            "names": [],
            "figmaNames": [],
            "sizes": [],
            "manifests": [],
            "states": [],
        }
        captures[rel] = rec
    for field, key in (("names", "name"), ("figmaNames", "figma_name"), ("manifests", None), ("states", "state")):
        val = manifest_rel if key is None else item.get(key)
        if val is not None:
            sval = json.dumps(val, ensure_ascii=False, sort_keys=True) if isinstance(val, (dict, list)) else str(val)
            if sval not in rec[field]:
                rec[field].append(sval)
    size_val = item.get("css") or item.get("pt") or item.get("px")
    if not size_val and item.get("css_width") and item.get("css_height"):
        size_val = [item.get("css_width"), item.get("css_height")]
    if size_val is not None:
        sval = json.dumps(size_val, ensure_ascii=False)
        if sval not in rec["sizes"]:
            rec["sizes"].append(sval)

for mrel in manifest_rels:
    mp = root / mrel
    if not mp.exists():
        errors.append("missing manifest " + mrel)
        continue
    manifest_hashes[mrel] = sha256_file(mp)
    try:
        items = find_list(json.loads(mp.read_text(encoding="utf-8")))
    except Exception as exc:
        errors.append("parse error %s: %s" % (mrel, exc))
        continue
    mdir = mp.parent
    for it in items:
        if not isinstance(it, dict):
            continue
        frel = it.get("file") or it.get("png")
        if isinstance(frel, list):
            frel = None
        if not frel:
            continue
        candidates = [
            mdir / frel,
            mdir / "screens" / frel,
            root / "source" / frel,
            root / frel,
        ]
        chosen = next((c for c in candidates if c.exists()), None)
        if chosen is not None:
            register_png(chosen, mrel, it)

plugin_files = {}
for rel in ["source/_export-manifest.json"]:
    p = root / rel
    if p.exists():
        plugin_files[rel] = sha256_file(p)
analysis_dir = root / "analysis"
if analysis_dir.is_dir():
    for p in sorted(analysis_dir.glob("*-tree.json")):
        if p.is_file():
            plugin_files[str(p.relative_to(root))] = sha256_file(p)
assets_dir = root / "source" / "assets"
asset_count = 0
assets_name_hash = ""
if assets_dir.is_dir():
    names = sorted(x.name for x in assets_dir.iterdir() if x.is_file())
    asset_count = len(names)
    assets_name_hash = hashlib.sha256("\n".join(names).encode("utf-8")).hexdigest()

sock = socket.socket()
sock.settimeout(0.5)
receiver_listening = (sock.connect_ex(("127.0.0.1", 8765)) == 0)
sock.close()

for rec in captures.values():
    for k in ("names", "figmaNames", "manifests", "states", "sizes"):
        rec[k] = sorted(rec[k])

print(json.dumps({
    "manifestHashes": manifest_hashes,
    "captures": captures,
    "pluginFiles": plugin_files,
    "assetCount": asset_count,
    "assetsNameHash": assets_name_hash,
    "receiverListening": receiver_listening,
    "errors": errors,
}))
'''.replace('__MANIFEST_RELS__', repr(MACMINI_MANIFESTS))


class GalleryParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.figures = []
        self.sub_texts = []
        self._sections = []
        self._dropped_depth = 0
        self._cur_fig = None
        self._cur_p = None
        self._cur_span = None
        self._cur_a = None
        self._buf = []
        self._in_sub = False
        self._skip_en_depth = 0

    @staticmethod
    def _cls(attrs):
        return dict(attrs).get("class", "") or ""

    VOID_TAGS = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}

    def handle_starttag(self, tag, attrs):
        cls = self._cls(attrs)
        cls_parts = cls.split()
        if self._skip_en_depth > 0:
            if tag not in self.VOID_TAGS:
                self._skip_en_depth += 1
            return
        if "lang-en-only" in cls_parts or "bi-en" in cls_parts or "bi-en-in" in cls_parts or "name-en" in cls_parts:
            self._skip_en_depth = 1
            return
        attrs_d = dict(attrs)
        if tag == "section":
            self._sections.append(attrs_d.get("id") or (self._sections[-1] if self._sections else ""))
        if tag == "details" and "dropped" in cls.split():
            self._dropped_depth += 1

        if tag == "figure":
            self._cur_fig = {
                "figureClasses": cls.split(),
                "section": self._sections[-1] if self._sections else "",
                "inDropped": self._dropped_depth > 0,
                "iframeSrc": None,
                "imgSrc": None,
                "name": "",
                "status": "",
                "kinds": [],
                "diffPct": None,
                "dims": "",
                "note": "",
                "links": [],
            }
            self._cur_p = None
            return

        if self._cur_fig is not None:
            if tag == "iframe" and attrs_d.get("src"):
                self._cur_fig["iframeSrc"] = attrs_d["src"]
            elif tag == "img" and attrs_d.get("src") and self._cur_fig["imgSrc"] is None:
                self._cur_fig["imgSrc"] = attrs_d["src"]
            elif tag == "p":
                pcls = cls.split()
                self._cur_p = pcls[0] if pcls else "p"
                self._buf = []
            elif tag == "span" and self._cur_p == "meta":
                scls = cls.split()
                self._cur_span = scls[0] if scls else None
                self._buf = []
            elif tag == "a" and self._cur_p == "links":
                self._cur_a = attrs_d.get("href") or ""
                self._buf = []
            return

        if tag == "p" and "sub" in cls.split():
            self._in_sub = True
            self._buf = []

    def handle_data(self, data):
        if self._skip_en_depth > 0:
            return
        if self._cur_fig is not None or self._in_sub or self._cur_p is not None or self._cur_span is not None or self._cur_a is not None:
            self._buf.append(data)

    def handle_endtag(self, tag):
        if self._skip_en_depth > 0:
            if tag not in self.VOID_TAGS:
                self._skip_en_depth -= 1
            return
        if tag == "span" and self._cur_fig is not None and self._cur_span:
            txt = "".join(self._buf).strip()
            if self._cur_span == "chip" and txt:
                self._cur_fig["status"] = txt
            elif self._cur_span == "kind" and txt:
                self._cur_fig["kinds"].append(txt)
            elif self._cur_span == "num" and txt:
                m_pct = re.match(r"^([\d.]+)%$", txt)
                if m_pct:
                    self._cur_fig["diffPct"] = float(m_pct.group(1))
                elif "×" in txt:
                    self._cur_fig["dims"] = txt
            self._cur_span = None
            self._buf = []
            return

        if tag == "a" and self._cur_a is not None and self._cur_fig is not None:
            href = self._cur_a
            if href and href not in self._cur_fig["links"]:
                self._cur_fig["links"].append(href)
            self._cur_a = None
            self._buf = []
            return

        if tag == "p" and self._cur_p is not None and self._cur_fig is not None:
            txt = re.sub(r"\s+", " ", "".join(self._buf)).strip()
            if self._cur_p == "name":
                self._cur_fig["name"] = html.unescape(txt)
            elif self._cur_p == "note":
                self._cur_fig["note"] = txt
            elif self._cur_p == "meta" and not self._cur_fig["status"]:
                for st in STATUS_ORDER_BAD:
                    if st in txt:
                        self._cur_fig["status"] = st
                        break
                m_pct = re.search(r"([\d.]+)%", txt)
                if m_pct and self._cur_fig["diffPct"] is None:
                    self._cur_fig["diffPct"] = float(m_pct.group(1))
            self._cur_p = None
            self._buf = []
            return

        if tag == "p" and self._in_sub:
            txt = re.sub(r"\s+", " ", "".join(self._buf)).strip()
            self.sub_texts.append(html.unescape(txt))
            self._in_sub = False
            self._buf = []
            return

        if tag == "figure" and self._cur_fig is not None:
            f = self._cur_fig
            self._cur_fig = None
            classes = f["figureClasses"]
            status = f["status"]
            if not status:
                if "card--missing" in classes:
                    status = "未建立"
                elif "card--drift" in classes:
                    status = "偏差"
                else:
                    status = "已驗證"
            f["status"] = status
            f["kindLabel"] = "missing" if status == "未建立" or "card--missing" in classes else "built"
            slug = None
            src = f["iframeSrc"] or ""
            m_src = re.search(r"([^/]+)\.html(?:[?#].*)?$", src)
            if m_src and f["kindLabel"] == "built":
                slug = m_src.group(1)
            f["slug"] = slug
            f["key"] = slug if slug else "layer:" + (f["name"] or str(len(self.figures)))
            self.figures.append(f)

        if tag == "details" and self._dropped_depth > 0:
            self._dropped_depth -= 1
        if tag == "section" and self._sections:
            self._sections.pop()


def http_get(url, headers=None, timeout=20, retries=1):
    hdrs = {"User-Agent": "figma-change-watch/1.0"}
    if headers:
        hdrs.update(headers)
    last_exc = None
    for attempt in range(retries + 1):
        try:
            req = urllib.request.Request(url, headers=hdrs)
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.status, resp.read()
        except urllib.error.HTTPError:
            raise
        except Exception as exc:
            last_exc = exc
            if attempt < retries:
                time.sleep(1.0)
    raise last_exc


def parse_counts_from_sub(sub):
    counts = {}
    for label, pat in [
        ("topLevel", r"頂層圖層\s*(\d+)"),
        ("built", r"已建立\s*(\d+)"),
        ("verified", r"已驗證\s*(\d+)"),
        ("drift", r"偏差\s*(\d+)"),
        ("recheck", r"待重驗\s*(\d+)"),
        ("missing", r"未建立\s*(\d+)"),
        ("pending", r"待讀取\s*(\d+)"),
    ]:
        m = re.search(pat, sub or "")
        if m:
            counts[label] = int(m.group(1))
    return counts


def collect_live(base_url):
    base = base_url.rstrip("/") + "/"
    out = {"enabled": True, "ok": True, "baseUrl": base, "pages": {}, "summaryTotals": {}, "errors": []}
    for page in GALLERY_PAGES:
        try:
            status, body = http_get(base + page, timeout=20, retries=1)
            if status != 200:
                raise RuntimeError("HTTP %s" % status)
            parser = GalleryParser()
            parser.feed(body.decode("utf-8", errors="replace"))
            parser.close()
            figs = {}
            seen = {}
            for f in parser.figures:
                key = f["key"]
                if key in figs:
                    seen[key] = seen.get(key, 1) + 1
                    key = "%s|%d" % (key, seen[f["key"]])
                clean = {k: v for k, v in f.items() if k not in ("iframeSrc", "imgSrc", "figureClasses")}
                figs[key] = clean
            sub = next((s for s in parser.sub_texts if "已建立" in s), parser.sub_texts[0] if parser.sub_texts else "")
            out["pages"][page] = {
                "sub": sub,
                "counts": parse_counts_from_sub(sub),
                "figures": figs,
            }
        except Exception as exc:
            out["ok"] = False
            out["errors"].append("%s: %s" % (page, exc))

    totals = {"built": 0, "verified": 0, "drift": 0, "recheck": 0, "missing": 0, "pending": 0}
    if out["ok"]:
        for page in GALLERY_PAGES:
            for k in totals:
                totals[k] += out["pages"][page]["counts"].get(k, 0)
    out["summaryTotals"] = totals
    return out


def collect_source(host="macmini", timeout=50):
    try:
        proc = subprocess.run(
            ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=8", host, "python3 -"],
            input=REMOTE_SOURCE_PY,
            capture_output=True,
            text=True,
            timeout=timeout,
        )
        if proc.returncode != 0:
            return {"enabled": True, "ok": False, "error": "ssh exit %s: %s" % (proc.returncode, proc.stderr.strip()[:300])}
        data = json.loads(proc.stdout.strip().splitlines()[-1])
        data.update({"enabled": True, "ok": True, "host": host, "error": None})
        return data
    except Exception as exc:
        return {"enabled": True, "ok": False, "error": str(exc)[:300]}


def collect_local_build(root=ROOT):
    by_title = {}
    files = {}
    manifests = []
    dirs = sorted(
        [p for p in root.iterdir() if p.is_dir() and (p.name.endswith("-build") or p.name == "drift-fix")],
        key=lambda p: p.name,
    )
    for d in dirs:
        mpath = d / "manifest.json"
        if mpath.is_file():
            try:
                data = json.loads(mpath.read_text(encoding="utf-8"))
                items = data if isinstance(data, list) else data.get("items", data.get("frames", []))
                manifests.append(str(mpath.relative_to(root)))
                for it in items:
                    if not isinstance(it, dict):
                        continue
                    title = it.get("title") or it.get("name") or it.get("figma_name")
                    slug = it.get("slug")
                    if not title:
                        continue
                    html_name = (slug + ".html") if slug else None
                    html_path = d / html_name if html_name else None
                    rel_html = str(html_path.relative_to(root)) if html_path else ""
                    exists = bool(html_path and html_path.is_file())
                    entry = {"slug": slug or "", "dir": d.name, "html": rel_html, "htmlExists": exists}
                    lst = by_title.setdefault(title, [])
                    if not any(x["slug"] == entry["slug"] and x["dir"] == d.name for x in lst):
                        lst.append(entry)
            except Exception:
                pass
        for hp in sorted(d.glob("*.html")):
            try:
                h = hashlib.sha256(hp.read_bytes()).hexdigest()
                files[str(hp.relative_to(root))] = h
            except Exception:
                pass
    for k in list(by_title.keys()):
        by_title[k] = sorted(by_title[k], key=lambda x: (x["dir"], x["slug"]))
    return {"enabled": True, "ok": True, "byTitle": by_title, "files": files, "manifests": sorted(manifests)}


def _sanitize_node(node):
    keep = {
        "id", "name", "type", "visible", "opacity", "characters",
        "absoluteBoundingBox", "cornerRadius", "rectangleCornerRadii",
        "layoutMode", "itemSpacing", "paddingLeft", "paddingRight", "paddingTop", "paddingBottom",
        "primaryAxisAlignItems", "counterAxisAlignItems", "layoutAlign", "layoutGrow",
        "fontSize", "fontName", "fills", "strokes", "strokeWeight", "effects", "textStyle",
    }
    if not isinstance(node, dict):
        return None
    out = {k: node[k] for k in keep if k in node}
    style = node.get("style")
    if isinstance(style, dict):
        out["style"] = {k: style[k] for k in ("fontFamily", "fontPostScriptName", "fontWeight", "fontSize", "letterSpacing", "lineHeightPx", "lineHeightPercent") if k in style}
    children = node.get("children") or []
    if children:
        out["children"] = [_sanitize_node(c) for c in children if isinstance(c, dict)]
    return out


def _node_content_hash(node):
    clean = _sanitize_node(node)
    raw = json.dumps(clean, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()


def collect_upstream(file_keys, deep=False, node_ids=None):
    token = os.environ.get("FIGMA_TOKEN") or os.environ.get("FIGMA_ACCESS_TOKEN")
    if not token:
        return {
            "enabled": False,
            "ok": False,
            "skippedReason": "FIGMA_TOKEN not set in environment (metadata mode skipped; live/source layers unaffected)",
            "files": {},
        }
    result = {"enabled": True, "ok": True, "deep": bool(deep), "files": {}, "errors": []}
    headers = {"X-Figma-Token": token.strip()}

    for fk in file_keys:
        entry = {
            "fileKey": fk,
            "fileName": "",
            "lastModified": None,
            "version": None,
            "pages": [],
            "frames": {},
            "httpStatus": None,
            "ok": True,
            "error": None,
        }
        try:
            url = "%s/files/%s?depth=2" % (FIGMA_API, fk)
            status, body = http_get(url, headers=headers, timeout=45, retries=0)
            entry["httpStatus"] = status
            doc = json.loads(body.decode("utf-8"))
            entry["fileName"] = doc.get("name") or ""
            entry["lastModified"] = doc.get("lastModified")
            entry["version"] = str(doc.get("version")) if doc.get("version") is not None else None
            root_doc = doc.get("document") or {}
            for page in root_doc.get("children") or []:
                entry["pages"].append({"id": page.get("id"), "name": page.get("name")})
                for child in page.get("children") or []:
                    cid = child.get("id")
                    if not cid:
                        continue
                    box = child.get("absoluteBoundingBox") or {}
                    entry["frames"][cid] = {
                        "id": cid,
                        "name": child.get("name") or "",
                        "type": child.get("type") or "",
                        "page": page.get("name") or "",
                        "w": box.get("width"),
                        "h": box.get("height"),
                        "x": box.get("x"),
                        "y": box.get("y"),
                        "childCount": len(child.get("children") or []),
                    }
        except urllib.error.HTTPError as exc:
            entry["ok"] = False
            entry["httpStatus"] = exc.code
            if exc.code == 429:
                entry["error"] = "HTTP 429 Figma rate limit — back off (quota-frugal advice: do not poll REST faster than hourly)"
            elif exc.code in (401, 403):
                entry["error"] = "HTTP %s token invalid/expired or seat lacks file API access" % exc.code
            else:
                entry["error"] = "HTTP %s from Figma API" % exc.code
            result["errors"].append("%s: %s" % (fk, entry["error"]))
        except Exception as exc:
            entry["ok"] = False
            entry["error"] = str(exc)[:250]
            result["errors"].append("%s: %s" % (fk, entry["error"]))

        if deep and entry["ok"] and node_ids:
            try:
                fingerprints = entry.setdefault("nodeFingerprints", {})
                ids = list(node_ids)
                for i in range(0, len(ids), 20):
                    batch = ids[i:i + 20]
                    url = "%s/files/%s/nodes?ids=%s" % (FIGMA_API, fk, ",".join(batch))
                    status, body = http_get(url, headers=headers, timeout=60, retries=0)
                    data = json.loads(body.decode("utf-8"))
                    nodes_map = data.get("nodes") or {}
                    for nid, wrap in nodes_map.items():
                        doc_n = (wrap or {}).get("document") or {}
                        fingerprints[nid] = {
                            "name": doc_n.get("name") or "",
                            "hash": _node_content_hash(doc_n),
                        }
            except Exception as exc:
                entry["deepError"] = str(exc)[:250]

        result["files"][fk] = entry

    if all(not v.get("ok") for v in result["files"].values()):
        result["ok"] = False
    return result


def now_iso():
    return datetime.now().astimezone().isoformat(timespec="seconds")


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def take_snapshot(args):
    layers = {}
    run_live = not args.skip_live
    run_source = not args.skip_source and not args.live_only
    run_local = not args.skip_local
    run_upstream = args.figma_meta or args.all

    if run_live:
        layers["live"] = collect_live(args.live_base)
    else:
        layers["live"] = {"enabled": False, "ok": False, "skipped": True}

    if run_source:
        layers["source"] = collect_source(host=args.mini_host)
    else:
        layers["source"] = {"enabled": False, "ok": False, "skipped": True}

    if run_local:
        layers["local"] = collect_local_build(ROOT)
    else:
        layers["local"] = {"enabled": False, "ok": False, "skipped": True}

    if run_upstream:
        node_ids = []
        if args.node_ids:
            node_ids = [s.strip() for s in args.node_ids.split(",") if s.strip()]
        layers["upstream"] = collect_upstream(args.file_keys, deep=args.upstream_deep, node_ids=node_ids)
    else:
        layers["upstream"] = {"enabled": False, "ok": False, "skipped": True, "files": {}, "skippedReason": "not requested (--figma-meta)"}

    return {"version": 1, "capturedAt": now_iso(), "layers": layers}


def make_event(category, severity, layer, title, detail, page="", old=None, new=None):
    fp_src = "%s|%s|%s|%s|%s" % (layer, category, page, title, detail)
    return {
        "id": hashlib.sha1(fp_src.encode("utf-8")).hexdigest()[:12],
        "category": category,
        "severity": severity,
        "layer": layer,
        "page": page,
        "title": title,
        "detail": detail,
        "old": old,
        "new": new,
    }


def _layer_comparable(base_layer, cur_layer):
    if not base_layer or not cur_layer:
        return False
    if cur_layer.get("skipped") or cur_layer.get("enabled") is False:
        return False
    return True


def diff_live(base, cur, events):
    if not _layer_comparable(base, cur):
        return
    if not cur.get("ok"):
        events.append(make_event("layer_unavailable", "warning", "live", "live /figma fetch incomplete", "; ".join(cur.get("errors", [])) or "fetch failed"))
        return
    if not base.get("ok"):
        return

    for page in GALLERY_PAGES:
        bp = base.get("pages", {}).get(page)
        cp = cur.get("pages", {}).get(page)
        if not bp or not cp:
            continue
        bsub, csub = bp.get("sub", ""), cp.get("sub", "")
        if bsub != csub:
            events.append(make_event("summary_changed", "info", "live", "%s 頁面統計變更" % page, "%s → %s" % (bsub, csub), page=page, old=bsub, new=csub))

        bfigs = bp.get("figures", {})
        cfigs = cp.get("figures", {})
        all_keys = sorted(set(bfigs) | set(cfigs))
        for k in all_keys:
            b, c = bfigs.get(k), cfigs.get(k)
            label = (c or b).get("name") or k
            slug_info = ("slug `%s`" % (c or b).get("slug")) if (c or b).get("slug") else "圖層卡片"
            if b is None:
                if c.get("inDropped"):
                    continue
                sev = "warning" if c["status"] == "未建立" else "progress"
                events.append(make_event("card_added", sev, "live", "%s（%s）" % (label, page), "新增卡片狀態=%s %s" % (c["status"], c.get("dims") or ""), page=page, new=c["status"]))
                continue
            if c is None:
                if b.get("inDropped"):
                    continue
                events.append(make_event("card_removed", "warning", "live", "%s（%s）" % (label, page), "卡片消失（原狀態 %s）" % b["status"], page=page, old=b["status"]))
                continue
            if b.get("inDropped") != c.get("inDropped"):
                events.append(make_event("dropped_state_changed", "info", "live", "%s（%s）" % (label, page), "dropped 區間歸屬變更 %s → %s" % (b.get("inDropped"), c.get("inDropped")), page=page))

            bs, cs = b.get("status"), c.get("status")
            if bs != cs:
                b_rank = STATUS_ORDER_BAD.get(bs, 0)
                c_rank = STATUS_ORDER_BAD.get(cs, 0)
                if cs == "未建立" or c_rank > b_rank:
                    sev = "regression"
                elif b["kindLabel"] == "missing" and c["kindLabel"] == "built":
                    sev = "progress"
                elif c_rank < b_rank:
                    sev = "progress"
                else:
                    sev = "info"
                events.append(make_event("status_changed", sev, "live", "%s（%s · %s）" % (label, page, slug_info), "狀態 %s → %s" % (bs, cs), page=page, old=bs, new=cs))

            if b.get("name") != c.get("name"):
                events.append(make_event("name_changed", "figma_edit", "live", "%s（%s）" % (c.get("name") or k, page), "卡片標題（Figma 圖層名）改變：「%s」→「%s」" % (b.get("name"), c.get("name")), page=page, old=b.get("name"), new=c.get("name")))

            if b.get("diffPct") != c.get("diffPct"):
                bd, cd = b.get("diffPct"), c.get("diffPct")
                sev = "info"
                if bd is not None and cd is not None and abs(cd - bd) >= 0.05:
                    sev = "warning" if cd > bd else "progress"
                events.append(make_event("diff_changed", sev, "live", "%s（%s · %s）" % (c.get("name") or k, page, c.get("slug") or k), "diff %%：%s%% → %s%%" % (bd, cd), page=page, old=bd, new=cd))

            if b.get("dims") != c.get("dims"):
                events.append(make_event("dims_changed", "figma_edit", "live", "%s（%s · %s）" % (c.get("name") or k, page, c.get("slug") or k), "畫布尺寸 %s → %s（Figma frame 尺寸可能已改）" % (b.get("dims") or "-", c.get("dims") or "-"), page=page, old=b.get("dims"), new=c.get("dims")))

            if b.get("note") != c.get("note"):
                events.append(make_event("note_changed", "info", "live", "%s（%s）" % (label, page), "備註變更：「%s」→「%s」" % (b.get("note"), c.get("note")), page=page))


def diff_source(base, cur, events):
    if not _layer_comparable(base, cur):
        return
    if not cur.get("ok"):
        events.append(make_event("layer_unavailable", "warning", "source", "macmini source 層讀取失敗（本輪略過比對，不當成刪除）", cur.get("error") or "ssh error"))
        return
    if not base.get("ok"):
        events.append(make_event("layer_enabled", "info", "source", "macmini source 基準已建立", "後續執行將比對 manifest / PNG SHA-256 / plugin tree JSON"))
        return

    bm, cm = base.get("manifestHashes", {}), cur.get("manifestHashes", {})
    for m in sorted(set(bm) - set(cm)):
        events.append(make_event("manifest_removed", "warning", "source", m, "macmini manifest 消失"))
    for m in sorted(set(cm) - set(bm)):
        events.append(make_event("manifest_added", "info", "source", m, "新增 manifest 清單"))
    for m in sorted(set(bm) & set(cm)):
        if bm[m] != cm[m]:
            events.append(make_event("manifest_changed", "figma_edit", "source", m, "Figma 匯出 manifest 內容改變（可能重新匯出或重新配對）"))

    bc, cc = base.get("captures", {}), cur.get("captures", {})
    added_pngs = sorted(set(cc) - set(bc))
    removed_pngs = sorted(set(bc) - set(cc))
    if removed_pngs and len(removed_pngs) > 50 and len(bc) > 0 and len(added_pngs) == 0 and len(cc) == 0:
        events.append(make_event("layer_unavailable", "warning", "source", "macmini captures 異常清空（略過個別刪除噪音）", "0 captures returned"))
    else:
        for p in removed_pngs:
            events.append(make_event("capture_removed", "warning", "source", p, "原本有 hash 記錄的 Figma 匯出 PNG 消失"))
        for p in added_pngs:
            rec = cc[p]
            events.append(make_event("capture_added", "figma_edit", "source", p, "新增 Figma 匯出圖（名稱 %s，尺寸 %s）— 可能係新匯出 Figma 畫面" % (", ".join(rec.get("names", [])[:2]), ", ".join(rec.get("sizes", [])[:2]))))
        for p in sorted(set(bc) & set(cc)):
            b, c = bc[p], cc[p]
            nm = (c.get("figmaNames") or c.get("names") or [p])[0]
            if b.get("pngSha256") != c.get("pngSha256"):
                events.append(make_event("capture_png_changed", "figma_edit", "source", "%s（%s）" % (nm, p), "Figma 匯出 PNG 像素內容改變（SHA-256 變更）— 畫面已被重新匯出", old=b.get("pngSha256", "")[:12], new=c.get("pngSha256", "")[:12]))
            for field, label in (("names", "name"), ("figmaNames", "figma_name"), ("sizes", "尺寸")):
                if b.get(field, []) != c.get(field, []):
                    events.append(make_event("capture_meta_changed", "info", "source", "%s（%s）" % (nm, p), "匯出 metadata %s 改變：%s → %s" % (label, b.get(field), c.get(field))))

    bpf, cpf = base.get("pluginFiles", {}), cur.get("pluginFiles", {})
    for f in sorted(set(bpf) - set(cpf)):
        events.append(make_event("plugin_tree_removed", "warning", "source", f, "MCode plugin 匯出檔消失"))
    for f in sorted(set(cpf) - set(bpf)):
        events.append(make_event("plugin_tree_added", "figma_edit", "source", f, "MCode plugin 新增匯出設計樹／清單"))
    for f in sorted(set(bpf) & set(cpf)):
        if bpf[f] != cpf[f]:
            events.append(make_event("plugin_tree_changed", "figma_edit", "source", f, "MCode Export 插件設計樹 JSON 改變（字型/顏色/Auto Layout/文案等編輯訊號）"))

    if base.get("assetsNameHash") != cur.get("assetsNameHash") and base.get("assetCount") is not None:
        events.append(make_event("plugin_assets_changed", "figma_edit", "source", "source/assets 圖示資產清單", "資產數量 %s → %s" % (base.get("assetCount"), cur.get("assetCount")), old=base.get("assetCount"), new=cur.get("assetCount")))


def diff_local(base, cur, events):
    if not _layer_comparable(base, cur) or not base.get("ok") or not cur.get("ok"):
        return
    bfiles, cfiles = base.get("files", {}), cur.get("files", {})
    added = sorted(set(cfiles) - set(bfiles))
    removed = sorted(set(bfiles) - set(cfiles))
    changed = sorted(f for f in set(bfiles) & set(cfiles) if bfiles[f] != cfiles[f])
    if added:
        events.append(make_event("local_html_added", "progress", "local", "本地新增 %d 個 build HTML" % len(added), ", ".join(added[:15]) + (" …" if len(added) > 15 else "")))
    if removed:
        events.append(make_event("local_html_removed", "info", "local", "本地移除 %d 個 build HTML" % len(removed), ", ".join(removed[:15]) + (" …" if len(removed) > 15 else "")))
    if changed:
        events.append(make_event("local_html_changed", "info", "local", "本地 %d 個 build HTML 有修改" % len(changed), ", ".join(changed[:15]) + (" …" if len(changed) > 15 else "")))


def diff_upstream(base, cur, events):
    if not _layer_comparable(base, cur) or not cur.get("enabled"):
        return
    if not cur.get("ok") or not cur.get("files"):
        events.append(make_event("layer_unavailable", "warning", "upstream", "Figma REST metadata 查詢失敗（本輪略過 upstream 比對）", "; ".join(cur.get("errors", []))[:400]))
        return
    bfiles = base.get("files", {}) if base.get("enabled") else {}
    if not bfiles:
        events.append(make_event("upstream_initialized", "info", "upstream", "已記錄上游 Figma 檔案 metadata 基準", "檔案數 %d — 之後比對 lastModified / version 與頂層 frame 名稱、尺寸、增刪" % len(cur.get("files", {}))))
        return

    for fk, cf in cur.get("files", {}).items():
        bf = bfiles.get(fk)
        fname = cf.get("fileName") or fk
        if not cf.get("ok"):
            events.append(make_event("upstream_file_error", "warning", "upstream", "%s（%s）" % (fname, fk), "上游查詢失敗：%s（略過此檔 frame 比對）" % cf.get("error")))
            continue
        if not bf or not bf.get("ok"):
            events.append(make_event("upstream_file_added_to_watch", "info", "upstream", "%s（%s）" % (fname, fk), "新加入 upstream 監察的 Figma 檔案（記錄基準）"))
            continue

        if bf.get("lastModified") != cf.get("lastModified") or bf.get("version") != cf.get("version"):
            events.append(make_event(
                "upstream_file_modified", "figma_edit", "upstream", "%s（fileKey %s）" % (fname, fk),
                "上游 Figma 檔案 lastModified 改變：%s → %s（version %s → %s）" % (bf.get("lastModified"), cf.get("lastModified"), bf.get("version"), cf.get("version")),
                old=bf.get("lastModified"), new=cf.get("lastModified"),
            ))

        bfr, cfr = bf.get("frames", {}), cf.get("frames", {})
        for nid in sorted(set(cfr) - set(bfr)):
            n = cfr[nid]
            events.append(make_event("upstream_frame_added", "figma_edit", "upstream", "%s · %s" % (n.get("name"), n.get("page")), "上游新增頂層圖層 id=%s type=%s size=%s×%s" % (nid, n.get("type"), n.get("w"), n.get("h"))))
        for nid in sorted(set(bfr) - set(cfr)):
            n = bfr[nid]
            events.append(make_event("upstream_frame_removed", "figma_edit", "upstream", "%s · %s" % (n.get("name"), n.get("page")), "上游頂層圖層消失 id=%s" % nid))
        for nid in sorted(set(bfr) & set(cfr)):
            b, c = bfr[nid], cfr[nid]
            label = "%s → %s" % (b.get("name"), c.get("name")) if b.get("name") != c.get("name") else c.get("name")
            if b.get("name") != c.get("name"):
                events.append(make_event("upstream_frame_renamed", "figma_edit", "upstream", "%s（node %s）" % (label, nid), "上游 Figma frame 重新命名：「%s」→「%s」（page %s）" % (b.get("name"), c.get("name"), c.get("page"))))
            if b.get("w") != c.get("w") or b.get("h") != c.get("h"):
                events.append(make_event("upstream_frame_resized", "figma_edit", "upstream", "%s（node %s · %s）" % (label, nid, c.get("page")), "上游 frame 尺寸改變 %s×%s → %s×%s" % (b.get("w"), b.get("h"), c.get("w"), c.get("h"))))
            elif b.get("x") != c.get("x") or b.get("y") != c.get("y"):
                events.append(make_event("upstream_frame_moved", "info", "upstream", "%s（node %s）" % (c.get("name"), nid), "上游 frame 畫布位置移動 (%s,%s) → (%s,%s)" % (b.get("x"), b.get("y"), c.get("x"), c.get("y"))))
            if b.get("page") != c.get("page"):
                events.append(make_event("upstream_frame_moved_page", "info", "upstream", "%s（node %s）" % (c.get("name"), nid), "上游 frame 跨頁移動：%s → %s" % (b.get("page"), c.get("page"))))

        bfp, cfp = bf.get("nodeFingerprints", {}), cf.get("nodeFingerprints", {})
        for nid in sorted(set(cfp) - set(bfp)):
            events.append(make_event("upstream_subtree_added_watch", "info", "upstream", cfp[nid].get("name") or nid, "新增深層 fingerprint 監察 node %s" % nid))
        for nid in sorted(set(bfp) & set(cfp)):
            if bfp[nid].get("hash") != cfp[nid].get("hash") or bfp[nid].get("name") != cfp[nid].get("name"):
                events.append(make_event("upstream_subtree_content_changed", "figma_edit", "upstream", "%s（node %s）" % (cfp[nid].get("name") or bfp[nid].get("name"), nid), "深層 subtree 內容指紋改變（內部文案/顏色/字型/間距/子層改動，未下載 PNG）"))


def compute_diff(baseline, current):
    events = []
    bl = baseline.get("layers", {})
    cl = current.get("layers", {})
    diff_live(bl.get("live"), cl.get("live"), events)
    diff_source(bl.get("source"), cl.get("source"), events)
    diff_local(bl.get("local"), cl.get("local"), events)
    diff_upstream(bl.get("upstream"), cl.get("upstream"), events)
    sev_rank = {"regression": 0, "figma_edit": 1, "warning": 2, "progress": 3, "info": 4}
    events.sort(key=lambda e: (sev_rank.get(e["severity"], 9), e["layer"], e["category"], e["title"]))
    return events


def unbuilt_with_local_build(current):
    live = current.get("layers", {}).get("live", {})
    local = current.get("layers", {}).get("local", {})
    by_title = local.get("byTitle", {}) if local.get("ok") else {}
    results = []
    for page, pdata in live.get("pages", {}).items():
        for f in pdata.get("figures", {}).values():
            if f.get("status") != "未建立":
                continue
            matches = [m for m in by_title.get(f.get("name"), []) if m.get("htmlExists")]
            results.append({
                "page": page,
                "name": f.get("name"),
                "kinds": f.get("kinds", []),
                "dims": f.get("dims") or "",
                "note": f.get("note") or "",
                "section": f.get("section") or "",
                "links": [x for x in f.get("links", []) if "detail/" not in x],
                "localBuilds": matches,
            })
    results.sort(key=lambda r: (r["page"], r["name"] or ""))
    return results


def pending_built_cards(current):
    live = current.get("layers", {}).get("live", {})
    drift, recheck = [], []
    for page, pdata in live.get("pages", {}).items():
        for key, f in pdata.get("figures", {}).items():
            if f.get("status") in ("偏差", "待重驗"):
                item = {
                    "page": page,
                    "slug": f.get("slug") or key,
                    "name": f.get("name"),
                    "status": f.get("status"),
                    "diffPct": f.get("diffPct"),
                    "dims": f.get("dims") or "",
                }
                (recheck if f.get("status") == "待重驗" else drift).append(item)
    drift.sort(key=lambda x: -(x["diffPct"] or 0))
    recheck.sort(key=lambda x: x["slug"])
    return drift, recheck


def summarize_unbuilt(unbuilt):
    cats = {"component": 0, "overlay": 0, "export_failed": 0, "other": 0}
    for r in unbuilt:
        kinds = " ".join(r.get("kinds", []))
        if "匯出時沒有產生檔案" in r.get("note", ""):
            cats["export_failed"] += 1
        elif "浮層" in kinds or "彈窗" in kinds:
            cats["overlay"] += 1
        elif "元件" in kinds or "非獨立頁面" in kinds:
            cats["component"] += 1
        else:
            cats["other"] += 1
    return cats


def merge_for_ack(baseline, current):
    merged = copy.deepcopy(current)
    bl = (baseline or {}).get("layers", {})
    cl = merged.get("layers", {})
    for lname in ("live", "source", "local", "upstream"):
        base_layer = bl.get(lname)
        cur_layer = cl.get(lname)
        if base_layer is None:
            continue
        if not cur_layer or cur_layer.get("skipped") or cur_layer.get("enabled") is False:
            cl[lname] = copy.deepcopy(base_layer)
        elif not cur_layer.get("ok"):
            # keep baseline layer data rather than saving a failed/partial snapshot
            cl[lname] = copy.deepcopy(base_layer)
    return merged


def write_json(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    tmp.replace(path)


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


SEV_LABEL = {
    "regression": "REGRESSION 回退",
    "figma_edit": "FIGMA_EDIT 上游變動",
    "warning": "WARNING 注意",
    "progress": "PROGRESS 進展",
    "info": "INFO 資訊",
}


def build_report(baseline, current, events):
    now = now_iso()
    btime = (baseline or {}).get("capturedAt", "(none)")
    sev_counts = {}
    for e in events:
        sev_counts[e["severity"]] = sev_counts.get(e["severity"], 0) + 1

    unbuilt = unbuilt_with_local_build(current)
    ucats = summarize_unbuilt(unbuilt)
    drift, recheck = pending_built_cards(current)
    local_matches = [r for r in unbuilt if r["localBuilds"]]

    lines = []
    lines.append("# Figma / `/figma` 畫面變更監察報告")
    lines.append("")
    lines.append("- 檢查時間：`%s`" % now)
    lines.append("- 比對基準（baseline）時間：`%s`" % btime)
    lines.append("- 基準是否變更：**%s**" % ("否 — 本次只讀比對，baseline.json 未被改寫" if baseline else "首次建立"))
    lines.append("")
    lines.append("## 1. 總結")
    lines.append("")
    if events:
        lines.append("**發現 %d 項未確認（unacknowledged）變更。** 變更不會因再次執行而消失，確認後請執行 `--ack` 更新基準。" % len(events))
    else:
        lines.append("**與基準一致：0 項變更。**")
    lines.append("")
    lines.append("| 類別 | 數量 |")
    lines.append("|---|---|")
    for sev in ("regression", "figma_edit", "warning", "progress", "info"):
        if sev_counts.get(sev):
            lines.append("| %s | %d |" % (SEV_LABEL[sev], sev_counts[sev]))
    lines.append("")
    live_tot = current.get("layers", {}).get("live", {}).get("summaryTotals", {})
    if live_tot:
        lines.append("目前 live `/figma` 總計：`已建立 %s · 已驗證 %s · 偏差 %s · 待重驗 %s · 未建立 %s`" % (
            live_tot.get("built"), live_tot.get("verified"), live_tot.get("drift"),
            live_tot.get("recheck"), live_tot.get("missing"),
        ))
        lines.append("")

    lines.append("## 2. 未確認變更明細（自基準以來）")
    lines.append("")
    if not events:
        lines.append("（無）")
    else:
        cur_sev = None
        for e in events:
            if e["severity"] != cur_sev:
                cur_sev = e["severity"]
                lines.append("")
                lines.append("### %s" % SEV_LABEL[cur_sev])
                lines.append("")
            lines.append("- [%s] **%s** — %s" % (e["category"], e["title"], e["detail"]))
    lines.append("")

    lines.append("## 3. 目前仍未建立（`未建立`）清單與成因分類")
    lines.append("")
    lines.append("目前共 **%d** 張 `未建立` 卡片，按 `/figma` 卡片標籤分類：" % len(unbuilt))
    lines.append("")
    lines.append("| 分類 | 數量 | 說明 |")
    lines.append("|---|---|---|")
    lines.append("| 非獨立元件 `非獨立頁面 / 元件` | %d | Figma 內的元件／圖層，非獨立全頁畫面 |" % ucats["component"])
    lines.append("| 浮層／彈窗 `浮層/彈窗` | %d | 彈窗或浮層卡（多數已有近似已建頁連結） |" % ucats["overlay"])
    lines.append("| 匯出時沒有產生檔案 | %d | 上次匯出未產生 PNG（見備註，需確認是否元件或漏匯） |" % ucats["export_failed"])
    lines.append("| **其他（可能是未建獨立全頁）** | **%d** | **非元件／非浮層標籤的未建卡 — 最值得留意** |" % ucats["other"])
    lines.append("")
    if ucats["other"] == 0:
        lines.append("> 重點：目前 `未建立` 當中 **0 張被審核頁標示為獨立全頁畫面**；真正需要留意的是上游 Figma 之後新增／修改的畫面，以及下方有本地已建但未接上 `/figma` 的項目。")
        lines.append("")
    if local_matches:
        lines.append("### 本地已建 HTML、但未接進 `/figma` 的 `未建立` 卡（%d 張）" % len(local_matches))
        lines.append("")
        lines.append("| 頁面 | Figma 圖層名 | 本地 HTML | 分類 |")
        lines.append("|---|---|---|---|")
        for r in local_matches:
            paths = ", ".join("`%s`" % m["html"] for m in r["localBuilds"])
            lines.append("| `%s` | %s | %s | %s |" % (r["page"], r["name"], paths, " / ".join(r["kinds"])))
        lines.append("")

    lines.append("### 全部 `未建立` 卡明細")
    lines.append("")
    lines.append("| 頁面 | 圖層名 | 標籤 | 尺寸 | 相關已建頁連結 | 備註 |")
    lines.append("|---|---|---|---|---|---|")
    for r in unbuilt:
        links = ", ".join("`%s`" % x for x in r["links"]) or "—"
        lines.append("| `%s` | %s | %s | %s | %s | %s |" % (
            r["page"].replace("page-", "").replace(".html", ""),
            (r["name"] or "").replace("|", "\\|"),
            " / ".join(r["kinds"]) or "—",
            r["dims"] or "—",
            links,
            (r["note"] or "").replace("|", "\\|")[:80],
        ))
    lines.append("")

    lines.append("## 4. 已建但未達全綠：`偏差`（%d）與 `待重驗`（%d）" % (len(drift), len(recheck)))
    lines.append("")
    lines.append("| 狀態 | slug | Figma 名稱 | diff % | 尺寸 |")
    lines.append("|---|---|---|---|---|")
    for r in drift + recheck:
        lines.append("| %s | `%s` | %s | %s%% | %s |" % (r["status"], r["slug"], (r["name"] or "").replace("|", "\\|"), r["diffPct"], r["dims"]))
    lines.append("")

    lines.append("## 5. 各監察層狀態與上游 Figma metadata")
    lines.append("")
    layers = current.get("layers", {})
    live_l = layers.get("live", {})
    src_l = layers.get("source", {})
    up_l = layers.get("upstream", {})
    lines.append("- **live `/figma`**：`ok=%s`，監察 %d 個圖廊頁" % (live_l.get("ok"), len(live_l.get("pages", {}))))
    if src_l.get("enabled"):
        lines.append("- **macmini `~/src/figma`**：`ok=%s`，manifest %d 份、capture PNG hash %d 個、MCode plugin JSON %d 個、receiver(127.0.0.1:8765) 監聽中=%s" % (
            src_l.get("ok"), len(src_l.get("manifestHashes", {})), len(src_l.get("captures", {})),
            len(src_l.get("pluginFiles", {})), src_l.get("receiverListening"),
        ))
    else:
        lines.append("- **macmini `~/src/figma`**：本輪略過")
    lines.append("- **Figma REST upstream metadata**：`enabled=%s` %s" % (up_l.get("enabled"), up_l.get("skippedReason") or ""))
    if up_l.get("enabled"):
        lines.append("")
        lines.append("| fileKey | 檔名 | lastModified | version | 頂層監察數 | 狀態 |")
        lines.append("|---|---|---|---|---|---|")
        for fk, f in up_l.get("files", {}).items():
            lines.append("| `%s` | %s | `%s` | `%s` | %d | %s |" % (fk, f.get("fileName") or "", f.get("lastModified"), f.get("version"), len(f.get("frames", {})), "OK" if f.get("ok") else (f.get("error") or "error")))
    lines.append("")

    lines.append("## 6. 建議下一步")
    lines.append("")
    next_steps = []
    figma_edits = [e for e in events if e["severity"] in ("figma_edit", "regression")]
    if figma_edits:
        next_steps.append("偵測到 Figma 上游或匯出層變動（上方 `FIGMA_EDIT` / `REGRESSION` 區塊）：先核對改動的畫面名與尺寸，然後**只重匯有改動的 frame**（LISTEN-001）。")
        next_steps.append("零 API 配額匯出路線：在 Figma 桌面版用本 repo 的 **MCode Export** 插件（`plugin/mcode-export`）匯出選取 frame，macmini 端先跑 `python3 scripts/figma-receive.py` 接收 PNG + `analysis/<frame>-tree.json`；再次執行本腳本即可驗證哪些 capture hash 已更新。")
    if local_matches:
        next_steps.append("`%s` 等 %d 張 `未建立` 卡其實本地 `*-build` 已有對應 HTML：可直接把這些頁接上 `/figma` 卡片並重新量度 diff %%（或先人工確認是否元件毋須獨立成頁）。" % (local_matches[0]["name"], len(local_matches)))
    if ucats["other"] > 0:
        next_steps.append("有 %d 張未歸類為元件／浮層的 `未建立` 卡：建議優先檢視是否真正未建全頁。" % ucats["other"])
    if not events:
        next_steps.append("目前無新變更。可用 `--watch 900` 每 15 分鐘輪詢；有 FIGMA_TOKEN 時加 `--figma-meta` 直接追蹤 Figma 檔案 lastModified 與 frame 改名／改尺寸。")
    next_steps.append("檢視並處理完畢後，執行 `python3 scripts/figma_change_watch.py --ack`（建議需要 upstream 基準時加 `--figma-meta`）將目前狀態設為新基準；舊基準會自動備份到 `history/`。")
    for s in next_steps:
        lines.append("- " + s)
    lines.append("")
    return "\n".join(lines)


def save_reports(state_dir, baseline, current, events):
    state_dir.mkdir(parents=True, exist_ok=True)
    report_md = build_report(baseline, current, events)
    report_obj = {
        "checkedAt": current.get("capturedAt"),
        "baselineCapturedAt": (baseline or {}).get("capturedAt"),
        "changeCount": len(events),
        "events": events,
        "summaryTotals": current.get("layers", {}).get("live", {}).get("summaryTotals", {}),
        "unbuiltCount": len(unbuilt_with_local_build(current)),
        "unbuiltCategories": summarize_unbuilt(unbuilt_with_local_build(current)),
    }
    md_path = state_dir / "latest-report.md"
    json_path = state_dir / "latest-report.json"
    md_path.write_text(report_md, encoding="utf-8")
    write_json(json_path, report_obj)
    write_json(state_dir / "latest-seen.json", current)
    if events:
        hist = state_dir / "history"
        hist.mkdir(parents=True, exist_ok=True)
        stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
        (hist / ("report-%s.md" % stamp)).write_text(report_md, encoding="utf-8")
    return md_path, json_path, report_md


def print_console_summary(current, events, md_path, baseline_written):
    live_tot = current.get("layers", {}).get("live", {}).get("summaryTotals", {})
    print("=" * 72)
    if baseline_written:
        print("[baseline] 已建立基準：%s" % current.get("capturedAt"))
    else:
        print("[check] 檢查時間 %s · 對照基準變更 %d 項" % (now_iso(), len(events)))
    if live_tot:
        print("[live /figma] 已建立 %(built)s · 已驗證 %(verified)s · 偏差 %(drift)s · 待重驗 %(recheck)s · 未建立 %(missing)s" % live_tot)
    src = current.get("layers", {}).get("source", {})
    if src.get("enabled"):
        print("[macmini source] ok=%s · manifests=%d · PNG hashes=%d · plugin JSON=%d · receiver=%s" % (
            src.get("ok"), len(src.get("manifestHashes", {})), len(src.get("captures", {})),
            len(src.get("pluginFiles", {})), src.get("receiverListening"),
        ))
        if not src.get("ok"):
            print("   error: %s" % src.get("error"))
    up = current.get("layers", {}).get("upstream", {})
    if up.get("enabled"):
        print("[upstream REST] files=%d ok=%s" % (len(up.get("files", {})), up.get("ok")))
    else:
        print("[upstream REST] skipped — %s" % up.get("skippedReason"))

    if events:
        sev_counts = {}
        for e in events:
            sev_counts[e["severity"]] = sev_counts.get(e["severity"], 0) + 1
        print("[changes by severity] %s" % ", ".join("%s=%d" % (k, v) for k, v in sorted(sev_counts.items())))
        for e in events[:40]:
            print("  [%s] %s — %s" % (e["category"], e["title"], e["detail"][:160]))
        if len(events) > 40:
            print("  ... 另外 %d 項見完整報告" % (len(events) - 40))
    else:
        print("[result] 與基準一致，無未確認變更。")

    unbuilt = unbuilt_with_local_build(current)
    ucats = summarize_unbuilt(unbuilt)
    lm = [r for r in unbuilt if r["localBuilds"]]
    print("[未建立分類] 元件/非獨立頁面=%d · 浮層/彈窗=%d · 匯出無檔案=%d · 其他(可能全頁)=%d" % (
        ucats["component"], ucats["overlay"], ucats["export_failed"], ucats["other"],
    ))
    if lm:
        print("[本地已建未接上] %d 張：%s" % (len(lm), "；".join("%s → %s" % (r["name"], r["localBuilds"][0]["html"]) for r in lm[:6])))
    print("[報告] %s" % md_path)
    print("=" * 72)


def print_unbuilt_only(snapshot):
    unbuilt = unbuilt_with_local_build(snapshot)
    ucats = summarize_unbuilt(unbuilt)
    drift, recheck = pending_built_cards(snapshot)
    live_tot = snapshot.get("layers", {}).get("live", {}).get("summaryTotals", {})
    print("Live `/figma` 即時統計：", live_tot)
    print("未建立 %d 張分類：元件/非獨立=%d · 浮層/彈窗=%d · 匯出無檔案=%d · 其他(可能獨立全頁)=%d" % (
        len(unbuilt), ucats["component"], ucats["overlay"], ucats["export_failed"], ucats["other"],
    ))
    print("-" * 72)
    for r in unbuilt:
        lm = " · 本地已有: " + ", ".join(m["html"] for m in r["localBuilds"]) if r["localBuilds"] else ""
        links = " · 相關頁: " + ", ".join(r["links"]) if r["links"] else ""
        print("[%s] %s | %s | %s%s%s" % (r["page"], r["name"], "/".join(r["kinds"]) or "無標籤", r["dims"], links, lm))
        if "匯出時沒有產生檔案" in r["note"]:
            print("      NOTE: %s" % r["note"])
    print("-" * 72)
    print("偏差 %d 張 + 待重驗 %d 張：" % (len(drift), len(recheck)))
    for r in drift + recheck:
        print("  [%s] %-38s %-32s %s%% (%s)" % (r["status"], r["slug"], (r["name"] or "")[:30], r["diffPct"], r["page"]))


def run_self_test():
    failures = []

    def check(cond, msg):
        if not cond:
            failures.append(msg)

    def make_fig(slug, name, status, diff=4.0, dims="390×844", kinds=None, note="", links=None, section="grp-1", in_dropped=False):
        return {
            "key": slug or ("layer:" + name),
            "slug": slug,
            "name": name,
            "status": status,
            "kindLabel": "missing" if status == "未建立" else "built",
            "kinds": kinds or [],
            "diffPct": diff if status != "未建立" else None,
            "dims": dims,
            "note": note,
            "links": links or [],
            "section": section,
            "inDropped": in_dropped,
        }

    def base_snap():
        figs = {
            "a": make_fig("a", "畫面 A", "已驗證", 3.2),
            "b": make_fig("b", "畫面 B", "偏差", 8.5),
            "layer:元件X": make_fig(None, "元件X", "未建立", kinds=["非獨立頁面", "元件"], dims="355×64"),
            "layer:彈窗Y": make_fig(None, "彈窗Y", "未建立", kinds=["浮層/彈窗"], dims="375×812", links=["twin.html"]),
        }
        sub = "Figma 頂層圖層 6 · 已建立 2 · 已驗證 1 · 偏差 1 · 待重驗 0 · 未建立 2 · 待讀取 0"
        pages = {}
        for p in GALLERY_PAGES:
            pages[p] = {"sub": sub if p == "page-v1.html" else "已建立 0 · 未建立 0", "counts": parse_counts_from_sub(sub if p == "page-v1.html" else "已建立 0 · 未建立 0"), "figures": figs if p == "page-v1.html" else {}}
        return {
            "version": 1,
            "capturedAt": "2027-01-01T10:00:00+08:00",
            "layers": {
                "live": {"enabled": True, "ok": True, "pages": pages, "summaryTotals": {}},
                "source": {
                    "enabled": True, "ok": True,
                    "manifestHashes": {"source/v1-20261229/manifest.json": "m1"},
                    "captures": {"source/v1-20261229/a.png": {"png": "source/v1-20261229/a.png", "pngSha256": "p1", "names": ["畫面 A"], "figmaNames": [], "sizes": ["[390, 844]"]}},
                    "pluginFiles": {"source/_export-manifest.json": "j1"},
                    "assetCount": 10, "assetsNameHash": "ah1",
                },
                "local": {"enabled": True, "ok": True, "byTitle": {"元件X": [{"slug": "comp-x", "dir": "taskcomp-build", "html": "taskcomp-build/comp-x.html", "htmlExists": True}]}, "files": {"taskcomp-build/comp-x.html": "h1"}},
                "upstream": {
                    "enabled": True, "ok": True,
                    "files": {
                        "FK1": {
                            "fileKey": "FK1", "fileName": "Aimeee-2026-OCT", "lastModified": "2026-12-31T01:00:00Z", "version": "100", "ok": True,
                            "frames": {
                                "1:2": {"id": "1:2", "name": "Home-Hero", "type": "FRAME", "page": "v1", "w": 390, "h": 844, "x": 0, "y": 0},
                                "1:3": {"id": "1:3", "name": "Keep-Me", "type": "FRAME", "page": "v1", "w": 390, "h": 844, "x": 0, "y": 0},
                            },
                        }
                    },
                },
            },
        }

    b = base_snap()
    c = copy.deepcopy(b)
    cf = c["layers"]["live"]["pages"]["page-v1.html"]["figures"]
    cf["a"]["status"] = "偏差"
    cf["a"]["diffPct"] = 9.1
    cf["b"]["status"] = "已驗證"
    cf["b"]["name"] = "畫面 B（新名）"
    cf["b"]["dims"] = "390×900"
    cf["layer:元件X"]["status"] = "已驗證"
    cf["layer:元件X"]["kindLabel"] = "built"
    cf["layer:彈窗Y"]["dims"] = "375×820"
    c["layers"]["live"]["pages"]["page-v1.html"]["sub"] = "Figma 頂層圖層 8 · 已建立 4 · 已驗證 2 · 偏差 1 · 待重驗 0 · 未建立 2 · 待讀取 0"
    cf["new1"] = make_fig("new1", "新畫面", "已驗證")
    cf["layer:新浮層"] = make_fig(None, "新浮層", "未建立", kinds=["浮層/彈窗"])

    c["layers"]["source"]["manifestHashes"]["source/v1-20261229/manifest.json"] = "m2"
    c["layers"]["source"]["captures"]["source/v1-20261229/a.png"]["pngSha256"] = "p2"
    c["layers"]["source"]["captures"]["source/v1-20261229/b.png"] = {"png": "source/v1-20261229/b.png", "pngSha256": "p3", "names": ["新圖"], "figmaNames": [], "sizes": []}
    c["layers"]["source"]["pluginFiles"]["analysis/New-tree.json"] = "t1"
    c["layers"]["local"]["files"]["taskcomp-build/comp-x.html"] = "h2"

    uf = c["layers"]["upstream"]["files"]["FK1"]
    uf["lastModified"] = "2027-01-01T09:00:00Z"
    uf["version"] = "101"
    uf["frames"]["1:3"]["name"] = "Keep-Me-Renamed"
    uf["frames"]["1:2"]["w"] = 420
    uf["frames"]["9:9"] = {"id": "9:9", "name": "Brand-New-Frame", "type": "FRAME", "page": "v1", "w": 390, "h": 844, "x": 0, "y": 0}

    ev = compute_diff(b, c)
    cats = [e["category"] for e in ev]

    for expected in [
        "summary_changed", "status_changed", "name_changed", "diff_changed", "dims_changed",
        "card_added", "manifest_changed", "capture_png_changed", "capture_added", "plugin_tree_added",
        "local_html_changed", "upstream_file_modified", "upstream_frame_renamed",
        "upstream_frame_resized", "upstream_frame_added",
    ]:
        check(expected in cats, "self-test missing expected category %s (got %s)" % (expected, cats))

    check(any(e["category"] == "status_changed" and e["severity"] == "regression" for e in ev), "verified->drift must be regression")
    check(any(e["category"] == "status_changed" and e["severity"] == "progress" for e in ev), "missing->built must be progress")
    check(any(e["category"] == "card_added" and e["severity"] == "warning" for e in ev), "new missing card must be warning")

    c_rem = copy.deepcopy(b)
    del c_rem["layers"]["upstream"]["files"]["FK1"]["frames"]["1:3"]
    ev_rem = compute_diff(b, c_rem)
    check(any(e["category"] == "upstream_frame_removed" for e in ev_rem), "upstream_frame_removed not detected")

    # Failed / skipped layers must NEVER emit mass removals
    c_fail = copy.deepcopy(b)
    c_fail["layers"]["source"] = {"enabled": True, "ok": False, "error": "ssh timeout", "captures": {}, "manifestHashes": {}, "pluginFiles": {}}
    c_fail["layers"]["upstream"] = {"enabled": False, "ok": False, "skipped": True, "files": {}}
    ev_fail = compute_diff(b, c_fail)
    check(not any(e["category"] in ("capture_removed", "upstream_frame_removed", "manifest_removed") for e in ev_fail), "failed/skipped layer produced false removals: %s" % [e["category"] for e in ev_fail])
    check(any(e["category"] == "layer_unavailable" and e["layer"] == "source" for e in ev_fail), "source failure should emit single layer_unavailable")

    # Report + local cross-match + unbuilt summary on clean baseline
    c_clean = copy.deepcopy(b)
    c_clean["layers"]["live"]["pages"]["page-v1.html"]["figures"]["layer:胎動"] = make_fig(None, "Aimeee / 胎動記錄 / 日常感覺", "未建立", kinds=["非獨立頁面", "元件"], note="未建立 · 匯出時沒有產生檔案")
    unb = unbuilt_with_local_build(c_clean)
    ucat = summarize_unbuilt(unb)
    check(ucat["component"] == 1 and ucat["overlay"] == 1 and ucat["export_failed"] == 1, "unbuilt categories wrong: %s" % ucat)
    rep = build_report(b, c, ev)
    check("upstream_frame_renamed" in rep or "Keep-Me" in rep, "markdown report missing renamed frame detail")

    # Subprocess CLI tests in isolated state dir with --snapshot-in and baseline stickiness
    with tempfile.TemporaryDirectory(prefix="figma-watch-test-") as td:
        tdp = pathlib.Path(td)
        sdir = tdp / "state"
        s1 = tdp / "s1.json"
        s2 = tdp / "s2.json"
        s1.write_text(json.dumps(b), encoding="utf-8")
        s2.write_text(json.dumps(c), encoding="utf-8")
        script = str(Path_self())

        r1 = subprocess.run([sys.executable, script, "--state-dir", str(sdir), "--snapshot-in", str(s1), "--init", "--exit-code"], capture_output=True, text=True)
        check(r1.returncode == 0, "--init failed: %s %s" % (r1.stdout, r1.stderr))
        bpath = sdir / "baseline.json"
        check(bpath.is_file(), "baseline.json not written by --init")
        bsha = sha256_bytes(bpath.read_bytes())

        r2 = subprocess.run([sys.executable, script, "--state-dir", str(sdir), "--snapshot-in", str(s1), "--exit-code"], capture_output=True, text=True)
        check(r2.returncode == 0, "clean check should exit 0 under --exit-code: got %s (%s)" % (r2.returncode, r2.stdout))
        check(sha256_bytes(bpath.read_bytes()) == bsha, "normal check must never overwrite baseline.json")

        r3 = subprocess.run([sys.executable, script, "--state-dir", str(sdir), "--snapshot-in", str(s2), "--exit-code"], capture_output=True, text=True)
        check(r3.returncode == 2, "changed check should exit 2 under --exit-code: got %s" % r3.returncode)
        check(sha256_bytes(bpath.read_bytes()) == bsha, "changed check must still not overwrite baseline.json without --ack")

        r4 = subprocess.run([sys.executable, script, "--state-dir", str(sdir), "--snapshot-in", str(s2), "--ack"], capture_output=True, text=True)
        check(r4.returncode == 0, "--ack failed: %s" % r4.stderr)
        check(sha256_bytes(bpath.read_bytes()) != bsha, "--ack should update baseline.json")
        check(any(p.name.startswith("baseline-") for p in (sdir / "history").glob("baseline-*.json")), "--ack must back up previous baseline into history/")

        r5 = subprocess.run([sys.executable, script, "--state-dir", str(sdir), "--snapshot-in", str(s2), "--exit-code"], capture_output=True, text=True)
        check(r5.returncode == 0, "after --ack, clean check on same snapshot must exit 0")

    if failures:
        print("SELF-TEST FAILED (%d):" % len(failures))
        for f in failures:
            print("  - " + f)
        return 1
    print("SELF-TEST PASSED: diff categories, severities, failed-layer protection, baseline stickiness, --ack backup, exit codes.")
    return 0


def Path_self():
    return pathlib.Path(__file__).resolve()


def parse_args(argv=None):
    epilog = (
        "Baseline stickiness: normal checks NEVER overwrite baseline.json. Use --ack after reviewing "
        "latest-report.md. Layers skipped or failed in a run are not treated as mass deletions.\n\n"
        "Figma API quota note: --figma-meta calls GET /v1/files/:key?depth=2 once per file per run "
        "(metadata JSON only, no PNG renders). Figma Tier-1 quotas can be very low for View/Collab seats "
        "in paid folders (see macmini scripts/figma-fetch.mjs) — prefer hourly or on-demand use, and "
        "prefer MCode Export plugin for zero-quota re-exports. --upstream-deep additionally calls "
        "/nodes?ids=... in batches of 20 (use only when needed).\n\n"
        "Cron example:\n  */15 * * * * cd /Users/blee/src/FigmaReader && /usr/bin/python3 scripts/figma_change_watch.py --live-only --exit-code >> analysis/figma-watch/cron.log 2>&1"
    )
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter, epilog=epilog)
    ap.add_argument("--state-dir", default=str(DEFAULT_STATE_DIR), help="state directory (default analysis/figma-watch, gitignored)")
    ap.add_argument("--live-base", default=DEFAULT_LIVE_BASE, help="live gallery base URL")
    ap.add_argument("--mini-host", default="macmini", help="ssh host for macmini source manifests (default macmini)")

    ap.add_argument("--init", action="store_true", help="(re)initialize baseline from current state and exit")
    ap.add_argument("--ack", action="store_true", help="acknowledge current state as new baseline (backs up previous baseline to history/)")
    ap.add_argument("--list-unbuilt", action="store_true", help="print current 未建立 (classified) + 偏差/待重驗 lists and exit without touching baseline")
    ap.add_argument("--watch", type=float, default=0, metavar="SECONDS", help="loop every SECONDS until Ctrl+C (minimum 15s)")
    ap.add_argument("--exit-code", action="store_true", help="exit 2 if unacknowledged changes vs baseline exist (0 = clean, 1 = fatal error)")
    ap.add_argument("--json", action="store_true", help="print machine-readable diff JSON to stdout instead of text summary")

    ap.add_argument("--live-only", action="store_true", help="watch only live /figma HTML + local build (skip macmini ssh & Figma API)")
    ap.add_argument("--skip-live", action="store_true", help="skip live /figma layer")
    ap.add_argument("--skip-source", action="store_true", help="skip macmini source/capture-hash layer")
    ap.add_argument("--skip-local", action="store_true", help="skip local build manifest/HTML layer")

    ap.add_argument("--figma-meta", action="store_true", help="enable Figma REST metadata layer using FIGMA_TOKEN env (no image downloads)")
    ap.add_argument("--all", action="store_true", help="enable all layers including --figma-meta")
    ap.add_argument("--file-keys", default=",".join(DEFAULT_FILE_KEYS), help="comma-separated Figma file keys for --figma-meta")
    ap.add_argument("--upstream-deep", action="store_true", help="with --figma-meta, also hash node subtrees from --node-ids (batches of 20)")
    ap.add_argument("--node-ids", default="", help="comma-separated Figma node IDs for --upstream-deep content fingerprints")
    ap.add_argument("--snapshot-in", default="", help=argparse.SUPPRESS)
    ap.add_argument("--self-test", action="store_true", help="run offline self-tests and exit")
    ap.add_argument("--file-key", action="append", default=[], help="extra single Figma file key to include in --figma-meta")

    args = ap.parse_args(argv)
    fk_list = [s.strip() for s in args.file_keys.split(",") if s.strip()]
    for extra in args.file_key:
        if extra.strip() and extra.strip() not in fk_list:
            fk_list.append(extra.strip())
    args.file_keys = fk_list
    return args


def main(argv=None):
    args = parse_args(argv)
    if args.self_test:
        return run_self_test()

    state_dir = pathlib.Path(args.state_dir).expanduser().resolve()
    bpath = state_dir / "baseline.json"
    state_dir.mkdir(parents=True, exist_ok=True)

    try:
        if args.list_unbuilt:
            snap = take_snapshot(args)
            if args.json:
                print(json.dumps({"summaryTotals": snap["layers"]["live"].get("summaryTotals", {}), "unbuilt": unbuilt_with_local_build(snap), "pendingBuilt": list(pending_built_cards(snap)[0]) + list(pending_built_cards(snap)[1])}, ensure_ascii=False, indent=2))
            else:
                print_unbuilt_only(snap)
            return 0

        interval = args.watch
        if interval and interval < 15:
            print("WARNING: --watch interval raised to minimum 15s", file=sys.stderr)
            interval = 15.0

        if args.init or args.ack:
            current = load_json(pathlib.Path(args.snapshot_in)) if args.snapshot_in else take_snapshot(args)
            if args.ack and bpath.is_file():
                baseline = load_json(bpath)
                hist = state_dir / "history"
                hist.mkdir(parents=True, exist_ok=True)
                stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
                shutil.copy2(str(bpath), str(hist / ("baseline-%s.json" % stamp)))
                merged = merge_for_ack(baseline, current)
                write_json(bpath, merged)
                md_path, _, _ = save_reports(state_dir, merged, current, [])
                print("[ack] 已接受目前狀態為新基準；舊基準已備份到 %s" % (hist / ("baseline-%s.json" % stamp)))
                print("[報告] %s" % md_path)
                return 0
            write_json(bpath, current)
            md_path, _, _ = save_reports(state_dir, current, current, [])
            print_console_summary(current, [], md_path, baseline_written=True)
            return 0

        seen_event_ids = set()
        while True:
            current = load_json(pathlib.Path(args.snapshot_in)) if args.snapshot_in else take_snapshot(args)
            baseline = load_json(bpath) if bpath.is_file() else None

            if baseline is None:
                write_json(bpath, current)
                md_path, _, _ = save_reports(state_dir, current, current, [])
                print_console_summary(current, [], md_path, baseline_written=True)
                if not interval:
                    return 0
            else:
                events = compute_diff(baseline, current)
                md_path, _, _ = save_reports(state_dir, baseline, current, events)
                if args.json:
                    print(json.dumps({"changeCount": len(events), "events": events}, ensure_ascii=False, indent=2))
                else:
                    print_console_summary(current, events, md_path, baseline_written=False)

                if interval:
                    new_ids = {e["id"] for e in events if e["id"] not in seen_event_ids}
                    if new_ids:
                        print("[watch] 本輪新增 %d 項未見過的變更（完整累積清單見 %s）" % (len(new_ids), md_path))
                    seen_event_ids.update(e["id"] for e in events)
                elif args.exit_code:
                    return 2 if events else 0

            if not interval:
                return 0

            try:
                time.sleep(interval)
            except KeyboardInterrupt:
                print("\n[watch] stopped by user (baseline 保持不變).")
                return 0

    except KeyboardInterrupt:
        print("\nInterrupted.", file=sys.stderr)
        return 130
    except Exception as exc:
        print("ERROR: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
