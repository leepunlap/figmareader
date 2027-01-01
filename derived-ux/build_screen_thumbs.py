#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Render mini WebP thumbnails (168x364) for all 249 built Aimeee screens.

Screenshots come from OUR OWN audit pages (/figma/<slug>.html) rendered locally in
headless Chrome — never Figma API renders or Figma PNG exports. A local caching
proxy serves each live asset once to keep requests light.

Output:
  screen-thumbs/<slug>.webp                      (repo-local reusable master set)
  analysis/derived-ux-build/screen-thumbs/<slug>.webp  (staging copy for build & deploy)
"""

import concurrent.futures
import http.server
import io
import json
import mimetypes
import os
import pathlib
import shutil
import socket
import socketserver
import subprocess
import sys
import tempfile
import threading
import time
import urllib.request

from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
LIVE_BASE = "https://aimeee.roadlogica.com/figma/"
MASTER_DIR = ROOT / "screen-thumbs"
STAGE_THUMB_DIR = ROOT / "analysis/derived-ux-build/screen-thumbs"
NODE_BIN = "/Users/blee/.nvm/versions/node/v26.13.1/bin/node"
CHROME_BIN = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

TW, TH = 168, 364
WORKERS = 6


class CacheHandler(http.server.BaseHTTPRequestHandler):
    cache = {}
    lock = threading.Lock()

    def log_message(self, *args):
        pass

    def _send(self, code, data, ctype):
        try:
            self.send_response(code)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
        except (BrokenPipeError, ConnectionResetError):
            pass

    def do_GET(self):
        path = self.path.split("?", 1)[0].split("#", 1)[0].lstrip("/")
        if not path:
            path = "index.html"
        with self.lock:
            hit = self.cache.get(path)
        if hit is not None:
            self._send(200, hit[0], hit[1])
            return
        try:
            url = LIVE_BASE + urllib.request.quote(path, safe="/.-_~%")
            req = urllib.request.Request(url, headers={"User-Agent": "screen-thumb-renderer/1.0"})
            with urllib.request.urlopen(req, timeout=25) as r:
                data = r.read()
                ctype = r.headers.get("Content-Type") or mimetypes.guess_type(path)[0] or "application/octet-stream"
            with self.lock:
                self.cache[path] = (data, ctype)
            self._send(200, data, ctype)
        except Exception as exc:
            self._send(404, str(exc).encode(), "text/plain")


class ThreadServer(socketserver.ThreadingMixIn, http.server.HTTPServer):
    daemon_threads = True
    allow_reuse_address = True


def free_port():
    s = socket.socket()
    s.bind(("127.0.0.1", 0))
    p = s.getsockname()[1]
    s.close()
    return p


WORKER_MJS = r"""
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';

const [portStr, chromePortStr, tmpDir, itemsJson] = process.argv.slice(2);
const port = Number(portStr), dp = Number(chromePortStr), tmp = tmpDir;
const items = JSON.parse(itemsJson);
const prof = fs.mkdtempSync(path.join(os.tmpdir(), 'thumb-chrome-'));
const chrome = spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', [
  '--headless=new', '--disable-gpu', '--no-first-run', '--hide-scrollbars',
  `--user-data-dir=${prof}`, `--remote-debugging-port=${dp}`,
  '--window-size=410,860', 'about:blank',
], { stdio: 'ignore' });

const sleep = ms => new Promise(r => setTimeout(r, ms));
let ws, idc = 0;
const pend = new Map();
const send = (method, params = {}) => new Promise((res, rej) => {
  const id = ++idc; pend.set(id, { res, rej });
  ws.send(JSON.stringify({ id, method, params }));
});
const ev = async ex => {
  const r = await send('Runtime.evaluate', { expression: ex, returnByValue: true, awaitPromise: true });
  return r.result && r.result.value;
};

try {
  let wsUrl = null;
  for (let i = 0; i < 100; i++) {
    try {
      const list = await (await fetch(`http://127.0.0.1:${dp}/json/list`)).json();
      const pg = list.find(x => x.type === 'page');
      if (pg && pg.webSocketDebuggerUrl) { wsUrl = pg.webSocketDebuggerUrl; break; }
    } catch {}
    await sleep(100);
  }
  if (!wsUrl) throw new Error('CDP connect failed');
  ws = new WebSocket(wsUrl);
  await new Promise((r, j) => { ws.onopen = r; ws.onerror = j; });
  ws.onmessage = e => {
    const m = JSON.parse(e.data);
    if (m.id && pend.has(m.id)) { pend.get(m.id).res(m.result); pend.delete(m.id); }
  };
  await send('Page.enable');

  let ok = 0, fail = [];
  for (const it of items) {
    try {
      await send('Emulation.setDeviceMetricsOverride', { width: it.w, height: it.capH, deviceScaleFactor: 1, mobile: false });
      await send('Page.navigate', { url: `http://127.0.0.1:${port}/${it.slug}.html` });
      for (let i = 0; i < 45; i++) {
        const st = await ev('document.readyState');
        if (st === 'complete') break;
        await sleep(100);
      }
      for (let i = 0; i < 30; i++) {
        const imgsDone = await ev(`Array.from(document.images).every(im => im.complete)`);
        if (imgsDone) break;
        await sleep(100);
      }
      await sleep(220);
      await ev(`window.scrollTo({top:0, behavior:'instant'}); true`);
      const r = await send('Page.captureScreenshot', { format: 'png', clip: { x: 0, y: 0, width: it.w, height: it.capH, scale: 1 }, captureBeyondViewport: false });
      fs.writeFileSync(path.join(tmp, it.slug + '.png'), Buffer.from(r.data, 'base64'));
      ok++;
    } catch (e) {
      fail.push(it.slug + ':' + String(e).slice(0, 60));
    }
  }
  console.log(JSON.stringify({ ok, fail }));
  await send('Browser.close');
} finally {
  try { chrome.kill('SIGKILL'); } catch {}
  try { fs.rmSync(prof, { recursive: true, force: true }); } catch {}
}
"""


def run_worker(idx, slice_items, port, tmp_dir):
    dp = free_port()
    mjs = pathlib.Path(tempfile.gettempdir()) / f"thumb_worker_{os.getpid()}.mjs"
    if not mjs.exists():
        mjs.write_text(WORKER_MJS, encoding="utf-8")
    payload = json.dumps(slice_items, ensure_ascii=False)
    r = subprocess.run([NODE_BIN, str(mjs), str(port), str(dp), str(tmp_dir), payload], capture_output=True, text=True, timeout=240)
    if r.returncode != 0:
        return {"worker": idx, "ok": 0, "fail": ["node rc " + str(r.returncode) + ": " + r.stderr[-200:]]}
    last = r.stdout.strip().splitlines()[-1]
    return json.loads(last)


def main():
    rm = json.loads((ROOT / "native-bridge/from-figmareader/figma-route-map.json").read_text(encoding="utf-8"))
    items = []
    for f in rm["frames"]:
        cw = int(round(f.get("cssWidth") or 390))
        ch = float(f.get("cssHeight") or 844)
        cap_h = int(min(max(round(ch), 200), 844))
        items.append({"slug": f["slug"], "w": cw, "h": int(round(ch)), "capH": cap_h})
    assert len(items) == 249

    MASTER_DIR.mkdir(parents=True, exist_ok=True)
    STAGE_THUMB_DIR.mkdir(parents=True, exist_ok=True)

    srv = ThreadServer(("127.0.0.1", 0), CacheHandler)
    port = srv.server_address[1]
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    print(f"Thumb cache proxy on 127.0.0.1:{port}", flush=True)

    t0 = time.time()
    slices = [items[i::WORKERS] for i in range(WORKERS)]
    all_fail = []
    try:
        with tempfile.TemporaryDirectory(prefix="thumb-png-") as tmp_dir:
            with concurrent.futures.ThreadPoolExecutor(max_workers=WORKERS) as ex:
                futs = [ex.submit(run_worker, i, slices[i], port, tmp_dir) for i in range(WORKERS)]
                for fu in concurrent.futures.as_completed(futs):
                    res = fu.result()
                    print(f"Worker {res.get('worker', '?')}: ok={res.get('ok')} fail={len(res.get('fail', []))}", flush=True)
                    all_fail.extend(res.get("fail", []))

            # Convert to exact 168x364 WebP
            made = 0
            for it in items:
                png_p = pathlib.Path(tmp_dir) / (it["slug"] + ".png")
                if not png_p.is_file():
                    continue
                with Image.open(str(png_p)) as im:
                    im = im.convert("RGB")
                    im.thumbnail((TW, TH), Image.Resampling.LANCZOS)
                    canvas = Image.new("RGB", (TW, TH), (255, 255, 255))
                    canvas.paste(im, ((TW - im.width) // 2, 0))
                    out_master = MASTER_DIR / (it["slug"] + ".webp")
                    canvas.save(str(out_master), format="WEBP", quality=74, method=6)
                    shutil.copy2(str(out_master), str(STAGE_THUMB_DIR / out_master.name))
                    made += 1
            print(f"WebP created: {made}/249 in {time.time() - t0:.1f}s; cached URLs={len(CacheHandler.cache)}; failures={len(all_fail)}", flush=True)
            if all_fail:
                print("Failure details sample:", all_fail[:10])
    finally:
        srv.shutdown()
        srv.server_close()
        mjs = pathlib.Path(tempfile.gettempdir()) / f"thumb_worker_{os.getpid()}.mjs"
        mjs.unlink(missing_ok=True)

    files = list(MASTER_DIR.glob("*.webp"))
    total_bytes = sum(f.stat().st_size for f in files)
    print(f"Master thumbs in {MASTER_DIR}: {len(files)} files, total {total_bytes / 1024:.0f} KB ({total_bytes/1024/len(files):.1f} KB avg)")


if __name__ == "__main__":
    main()
