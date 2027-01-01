#!/usr/bin/env python3
"""
Apply uniform phone-frame layout rules to a directory of built Figma HTML screens.

Rules applied (pure static HTML/CSS, no JS added to pages):
  * Content z-index, position and DOM order on header/body are untouched, so
    original Figma paint order (overlaps, sheet curves over gradient bands) is
    preserved. Only inline `top` values are shifted (with `!important`) by a
    single uniform delta when text at load overlaps the Dynamic Island zone
    (screen y = 12..44 px, centered 110 px wide), so every relative gap stays exact.
  * Top background band divs (solid or horizontal CSS gradient) keep top:0 and
    extend height by delta instead of shifting down, leaving no gap above them.
  * Bottom tab bar members are fixed to the viewport bottom with `bottom` equal to
    each member's original distance from the artboard bottom, so their positions
    at full artboard height H match the Figma export, while inside an 844 px phone
    iframe the whole bar stays pinned at the bottom. Internal z-order of bar items
    is set (bar bg 54, items 55) so labels/icons are never covered by page z-index:2
    text; a white bar background div is added only if the bar has no bg element.
  * Per-page <style> adds overscroll-behavior:none, overflow-anchor:none and hides
    scrollbars so pages never rubber-band bounce, shift on load, or shrink width.
  * body background color is set to the artboard's background color so a dark body
    background never shows at rounded artboard corners.

Usage:
  python3 scripts/apply_phone_frame.py <src_html_dir> <dst_html_dir> <card_widths.json>

`card_widths.json` maps HTML filename -> phone screen width in CSS px (e.g. 390).
Pages must be renderable from <src_html_dir> (CSS/assets reachable via file://).
"""

import json, re
from html.parser import HTMLParser
from pathlib import Path

JS_TEMPLATE = r"""const pages = __PAGES__;
const results = [];
function sleep(ms){ return new Promise(r => setTimeout(r, ms)); }

function overlaps(r, box){
  return (Math.min(r.right, box.x1) - Math.max(r.left, box.x0)) > 1.0 &&
         (Math.min(r.bottom, box.y1) - Math.max(r.top, box.y0)) > 2.5;
}

function rangeTexts(doc, scope){
  const out = [];
  const walker = doc.createTreeWalker(scope, NodeFilter.SHOW_TEXT, {
    acceptNode(n){
      const tag = n.parentElement ? n.parentElement.tagName : '';
      if (tag === 'SCRIPT' || tag === 'STYLE' || tag === 'NOSCRIPT') return NodeFilter.FILTER_REJECT;
      if (!n.nodeValue.trim()) return NodeFilter.FILTER_REJECT;
      const cs = getComputedStyle(n.parentElement);
      if (cs.display === 'none' || cs.visibility === 'hidden' || parseFloat(cs.opacity) === 0) return NodeFilter.FILTER_REJECT;
      return NodeFilter.FILTER_ACCEPT;
    }
  });
  let n;
  while ((n = walker.nextNode())){
    const rng = doc.createRange();
    rng.selectNodeContents(n);
    const r = rng.getBoundingClientRect();
    rng.detach();
    if (!r || r.width <= 0 || r.height <= 0) continue;
    out.push({node: n, el: n.parentElement, txt: n.nodeValue.trim().slice(0,30),
              r: {top:r.top, bottom:r.bottom, left:r.left, right:r.right, w:r.width, h:r.height}});
  }
  return out;
}

const GLOBAL_CSS = `
html, body { overscroll-behavior: none !important; overflow-anchor: none !important; scrollbar-width: none !important; }
html::-webkit-scrollbar, body::-webkit-scrollbar { display: none !important; width: 0 !important; height: 0 !important; }
`;

function setImp(el, prop, val){ el.style.setProperty(prop, val, 'important'); }

function runPlan(win, doc, src){
  const BODY = doc.body;
  const root = BODY.querySelector(':scope > div') || BODY.querySelector(':scope > main');
  if (!root) return {src, ok:false, reason:'no root'};
  win.scrollTo(0, 0);
  const RR0 = root.getBoundingClientRect();
  if (getComputedStyle(root).transform !== 'none'){
    return {src, ok:false, reason:'root transform'};
  }

  const allEls = [root, ...root.querySelectorAll('*')];
  const rects = new WeakMap();
  for (const el of allEls){ rects.set(el, el.getBoundingClientRect()); }

  const rr = rects.get(root);
  const VW = doc.documentElement.clientWidth || rr.width;
  const W = rr.width, H = rr.height;
  const ISL = {x0: VW/2 - 55, x1: VW/2 + 55, y0: 12, y1: 44};

  const kidEls = Array.from(root.children);
  const allTexts = rangeTexts(doc, root);

  function pathOf(el){
    const p = [];
    let cur = el;
    while (cur !== BODY){
      const parent = cur.parentElement;
      if (!parent || cur === doc.documentElement) return null;
      p.unshift(Array.from(parent.children).indexOf(cur));
      cur = parent;
    }
    return p;
  }

  // ---------------- Bottom tab bar group ----------------
  const lblNames = new Set(['首頁','發現','任務','我嘅']);
  const directText = (el) => {
    let t = ''; for (const n of el.childNodes) if (n.nodeType === 3) t += n.textContent;
    return t.trim();
  };
  const lblEls = allEls.filter(el => {
    if (!lblNames.has(directText(el))) return false;
    return !Array.from(el.children).some(c => lblNames.has(directText(c)));
  }).filter(el => { const r = rects.get(el); return r.width > 0 && r.height > 0; });

  let tabLblGroup = null;
  if (lblEls.length >= 3){
    const clusters = [];
    for (const el of lblEls){
      const y = rects.get(el).top;
      let c = clusters.find(c => Math.abs(c.y - y) < 8);
      if (!c){ c = {y, els:[]}; clusters.push(c); }
      c.els.push(el);
    }
    for (const c of clusters){
      const names = new Set(c.els.map(e => directText(e)));
      const medTop = c.els.map(e=>rects.get(e).top).sort((a,b)=>a-b)[Math.floor(c.els.length/2)];
      if (names.size >= 3 && H >= 780 && medTop >= 0.68 * H && medTop > 500){
        tabLblGroup = c.els; break;
      }
    }
  }
  // Also sis-style tab bar with baked labels in image: detect existing class="botbar" or -nav.png at bottom
  const sisBotbar = kidEls.find(ch => String(ch.className || '').split(/\s+/).includes('botbar'));

  const footEls = new Set();
  if (tabLblGroup){
    const minLT = Math.min(...tabLblGroup.map(e => rects.get(e).top));
    const maxLB = Math.max(...tabLblGroup.map(e => rects.get(e).bottom));
    const bandTop = minLT - 90, bandBot = maxLB + 48;
    for (const ch of kidEls){
      const r = rects.get(ch);
      const cls = String(ch.className || '');
      const tag = ch.tagName;
      const isLblOwner = tabLblGroup.some(le => ch === le || ch.contains(le));
      const isLblExact = lblNames.has(directText(ch));
      if (isLblOwner || (isLblExact && r.top >= bandTop - 20 && r.top <= bandBot)){
        footEls.add(ch); continue;
      }
      if (tag === 'IMG' && /(?:-nav|sis-botbar)\.png$/.test(ch.getAttribute('src') || ch.src || '') && r.width >= 0.85*W && r.height <= 150){
        footEls.add(ch); continue;
      }
      if ((tag === 'IMG' || tag === 'svg' || tag === 'SVG') && r.top >= bandTop - 10 && r.top < bandBot && r.height <= 110 && r.width <= 110){
        footEls.add(ch); continue;
      }
      const isBarBg = tag === 'DIV' && r.width >= 0.85*W && r.height <= 170 && r.top <= maxLB && r.bottom >= minLT && r.top >= bandTop - 20 && !isLblExact && (ch.innerText||'').trim().length === 0;
      const isTabCls = /tabbar|botbar|tab-bar|bottom-bar|bnav|tabbar-wrap/i.test(cls) && r.top >= bandTop - 20 && r.top < bandBot && r.height <= 180 && r.height > 8;
      if (isBarBg || isTabCls){ footEls.add(ch); continue; }
      if (/home-indicator|homebar|home-bar/i.test(cls) && r.width < 180 && r.top >= bandTop && r.top <= bandBot + 60){
        footEls.add(ch); continue;
      }
    }
    // Ensure labels included if direct children not yet in footEls
    for (const le of tabLblGroup){
      if (!Array.from(footEls).some(m => m === le || m.contains(le))){
        // find direct child ancestor of label
        let cur = le;
        while (cur.parentElement !== root && cur.parentElement) cur = cur.parentElement;
        if (cur.parentElement === root) footEls.add(cur);
        else footEls.add(le);
      }
    }
  } else if (sisBotbar){
    footEls.add(sisBotbar);
  } else {
    for (const ch of kidEls){
      const r = rects.get(ch);
      if (ch.tagName === 'IMG' && /(?:-nav|sis-botbar)\.png$/.test(ch.src || '') && r.top >= H - 140){
        footEls.add(ch);
      }
    }
  }

  // Compute foot bottom offsets relative to root original document bottom (root doc bottom = rr.top + H at scrollY=0; RR top is 0 in doc coords at scroll 0)
  // Use root-relative original bottom positions: docBottomY = rr.top + H (at scrollY=0)
  const docBottomY = rr.top + H;
  const footBottomOffsets = new Map();
  for (const fe of footEls){
    const fr = rects.get(fe);
    footBottomOffsets.set(fe, docBottomY - fr.bottom);
  }

  // ---------------- Header island collision & delta ----------------
  // Exclude bottom-bar descendants from island test (not near island anyway)
  const colliding = allTexts.filter(t => overlaps(t.r, ISL));
  let delta = 0;
  if (colliding.length){
    delta = Math.max(1, Math.ceil(52 - Math.min(...colliding.map(t => t.r.top))));
    if (delta > 80) delta = 80; // cap sanity
  }

  // Identify top background band elements (direct children of root at top:0, wide, height<=180)
  const bandEls = new Set();
  for (const ch of kidEls){
    const r = rects.get(ch);
    if (r.top <= 2 && r.left <= 4 && r.width >= 0.9*W && r.height >= 40 && r.height <= 180){
      // exclude status bars (height<=48 with 9:41 or status class)
      const cls = String(ch.className || '');
      const txt = (ch.innerText || '').replace(/\s+/g,'');
      if (r.height <= 48 && (/status/i.test(cls) || txt === '9:41' || txt === '9：41')) continue;
      // exclude full page sheet caps? height<=180 sheets are header curves/bg; check if content card (border/background white card with top > 40?) top<=2 so header bg
      bandEls.add(ch);
    }
  }

  // Apply header/content shifts (position & z-index & DOM order untouched)
  const touched = new Set();
  if (delta > 0){
    for (const ch of kidEls){
      const r = rects.get(ch);
      const cs = getComputedStyle(ch);
      if (cs.position === 'fixed') continue;
      if (bandEls.has(ch)){
        const csBg = getComputedStyle(ch).backgroundImage;
        const isCssStretchable = ch.tagName === 'DIV' && (csBg.includes('linear-gradient') && (csBg.includes('90deg') || csBg.includes('to right') || csBg === 'none') || csBg === 'none');
        if (isCssStretchable || (ch.tagName === 'DIV' && csBg === 'none')){
          setImp(ch, 'top', (r.top - rr.top) + 'px');
          setImp(ch, 'height', (r.height + delta) + 'px');
          touched.add(ch);
          for (const ik of ch.children){
            const ir = rects.get(ik);
            const ics = getComputedStyle(ik);
            if (ics.position === 'fixed') continue;
            if (ir.width >= 0.95*W && ir.top <= r.top + 2 && ir.height <= 60){
              setImp(ik, 'height', (ir.height + delta) + 'px');
            } else {
              setImp(ik, 'top', (ir.top - r.top + delta) + 'px');
            }
            touched.add(ik);
          }
          continue;
        } else {
          // img band or vertical gradient: shift down with delta like others (root bg fills top gap)
          // fallback: stretch height via important only for img? Instead keep img top:0 and only shift its inner? img has no inner.
          // Keep img at top:0 and extend box with background color? Simpler: shift img by delta too but set root background to band top color? We'll handle via fallback below.
          setImp(ch, 'top', (r.top - rr.top + delta) + 'px');
          touched.add(ch);
          continue;
        }
      }
      // container band (e.g. .hd with children) vs normal child: shift direct child by delta;
      // if child is band container with text children, shifting whole container moves bg box? We already handled top:0 band above (top:0 + height+delta) which ALSO moves its inner children down? NO - inner children absolute with top relative to band stay at same top inside band! Need shift inner children of top-band containers too!
      setImp(ch, 'top', (r.top - rr.top + delta) + 'px');
      touched.add(ch);
      // If ch is a top band container (top<=2, contains back/title inner children with their own top), also shift inner children by delta so header text inside band moves down by delta:
      if (r.top <= 2 && ch.tagName === 'DIV' && bandEls.has(ch)){
        for (const ik of ch.children){
          const ir = rects.get(ik);
          const ics = getComputedStyle(ik);
          if (ics.position === 'fixed') continue;
          // inner bg layer full width at top 0 -> stretch height instead of shifting
          if (ir.width >= 0.95*W && ir.top <= r.top + 2 && ir.height <= 60){
            setImp(ik, 'height', (ir.height + delta) + 'px');
          } else {
            setImp(ik, 'top', (ir.top - r.top + delta) + 'px');
          }
          touched.add(ik);
        }
      }
    }
  }

  // Root height: extend by delta + scroll clearance for fixed bottom bar (does not affect scrollY=0 render)
  const reserve = footEls.size ? 100 : 24;
  const newH = (H + delta > 844 || footEls.size > 0) ? Math.max(844, H + delta + reserve) : 844;
  setImp(root, 'height', newH + 'px');

  // Apply fixed bottom bar: preserve exact original bottom offsets; explicit internal z-order (bg 54, items 55)
  let hasBarBgEl = false;
  for (const fe of footEls){
    const fr = rects.get(fe);
    const csBg = getComputedStyle(fe);
    const isBgDiv = fe.tagName === 'DIV' && fr.width >= 0.85*W && fr.height >= 30 && (csBg.backgroundColor === 'rgb(255, 255, 255)' || fr.height >= 50) && (fe.innerText||'').trim().length === 0;
    const bOff = footBottomOffsets.get(fe);
    setImp(fe, 'position', 'fixed');
    setImp(fe, 'top', 'auto');
    setImp(fe, 'bottom', Math.round(bOff*10)/10 + 'px');
    if (isBgDiv){ hasBarBgEl = true; setImp(fe, 'z-index', '54'); }
    else { setImp(fe, 'z-index', '55'); }
  }

  // Match body background to page root background so black body bg never peeks at rounded artboard corners
  const rootBg = getComputedStyle(root).backgroundColor;
  if (rootBg && rootBg !== 'rgba(0, 0, 0, 0)' && rootBg !== 'transparent'){
    setImp(BODY, 'background-color', rootBg);
    touched.add(BODY);
  }

  // Build edits list (only elements in touched or footEls or root)
  const allTouched = new Set([root, BODY, ...touched, ...footEls]);
  const edits = [];
  for (const el of allTouched){
    const p = pathOf(el);
    if (p === null) return {src, ok:false, reason:'path null'};
    edits.push({path: p, tag: el.tagName.toLowerCase(), style: el.getAttribute('style') || ''});
  }

  // Self-check in DOM after mutation
  win.scrollTo(0, 0); void doc.body.offsetHeight;
  const postTexts = rangeTexts(doc, root);
  const islHits0 = postTexts.filter(t => overlaps(t.r, ISL)).length;
  // scroll test
  const s0pos = new Map();
  for (const t of postTexts){ s0pos.set(t.txt + '|' + Math.round(t.r.left), t.r.top); }
  const maxScroll = Math.max(0, doc.documentElement.scrollHeight - win.innerHeight);
  win.scrollTo(0, Math.min(200, maxScroll)); void doc.body.offsetHeight;
  const dy = win.scrollY;
  let footLabelMoved = 0;
  let footLblVisible0 = true;
  if (tabLblGroup){
    for (const le of tabLblGroup){
      const r0 = rects.get(le);
      // find text node inside le after
      const tx0 = rangeTexts(doc, le);
      for (const t of tx0){
        // at scrollY=0 position = r0.top; after scroll check below
      }
    }
  }
  win.scrollTo(0, 0); void doc.body.offsetHeight;

  // Check foot labels rects at scroll 0 vs after scroll 150
  let footDrift = 0;
  const footRect0 = new Map();
  for (const fe of footEls){ footRect0.set(fe, fe.getBoundingClientRect().top); }
  if (maxScroll > 5){ win.scrollTo(0, Math.min(150, maxScroll)); void doc.body.offsetHeight; }
  for (const fe of footEls){
    const dr = Math.abs(fe.getBoundingClientRect().top - footRect0.get(fe));
    if (dr > footDrift) footDrift = dr;
  }
  win.scrollTo(0, 0); void doc.body.offsetHeight;

  // Foot labels inside viewport at scroll 0 (using pre-edit measured positions shifted by translation)
  let footLabelsInView = true;
  for (const le of (tabLblGroup || [])){
    const leNewTop = le.getBoundingClientRect().top; // currently scroll 0
    const leH = rects.get(le).height;
    if (leNewTop < -1 || leNewTop + leH > 844.5) footLabelsInView = false;
  }

  return {
    src, ok:true, delta, edits, styleBlock: GLOBAL_CSS,
    headBandCount: bandEls.size, footCount: footEls.size, hasTabLbls: !!tabLblGroup, addBotBg: footEls.size > 0 && !hasBarBgEl, 'needsBgPlate': footEls.size > 0 && !hasBarBgEl,
    newRootH: newH,
    selfCheck: {islHits0, footDrift, footLabelsInView, maxScroll}
  };
}

async function run(){
  for (const p of pages){
    const f = document.createElement('iframe');
    f.style.cssText = 'position:absolute;left:0;top:0;border:0;width:' + p.w + 'px;height:844px;';
    f.src = p.url;
    document.body.appendChild(f);
    await new Promise(res => { let done=false; const fin=()=>{if(!done){done=true;res();}}; f.onload=fin; setTimeout(fin, 3000); });
    await sleep(180);
    try {
      results.push(runPlan(f.contentWindow, f.contentDocument, p.src));
    } catch (e) {
      results.push({src: p.src, ok:false, reason:'exception ' + String(e)});
    }
    f.remove();
  }
  document.getElementById('out').textContent = JSON.stringify(results);
}
run();
"""

VOID = {'area','base','br','col','embed','hr','img','input','link','meta','param','source','track','wbr'}

class Frame:
    __slots__ = ('tag', 'path', 'nchildren')
    def __init__(self, tag, path):
        self.tag = tag
        self.path = path
        self.nchildren = 0

class PathMapper(HTMLParser):
    def __init__(self, text):
        super().__init__(convert_charrefs=False)
        self.text = text
        self.line_starts = [0] + [m.end() for m in re.finditer('\n', text)]
        self.stack = []
        self.spans = {}

    def _abs(self):
        line, col = self.getpos()
        return self.line_starts[line-1] + col

    def _start(self, tag, push):
        t = tag.lower()
        raw = self.get_starttag_text()
        start = self._abs()
        my = None
        if t == 'body':
            my = ()
        elif t != 'html' and self.stack:
            top = self.stack[-1]
            if top.path is not None:
                idx = top.nchildren
                top.nchildren += 1
                my = (idx,) if top.path == () else top.path + (idx,)
        if my is not None:
            self.spans[my] = (start, raw, t)
        if push and t not in VOID:
            self.stack.append(Frame(t, my))

    def handle_starttag(self, tag, attrs):
        self._start(tag, True)

    def handle_startendtag(self, tag, attrs):
        self._start(tag, False)

    def handle_endtag(self, tag):
        t = tag.lower()
        if t in VOID or not self.stack:
            return
        for k in range(len(self.stack)-1, -1, -1):
            if self.stack[k].tag == t:
                del self.stack[k:]
                break

def set_style(raw, new_style):
    esc = new_style.replace('"', '&quot;')
    if re.search(r'\sstyle="[^"]*"', raw):
        return re.sub(r'\sstyle="[^"]*"', lambda m: f' style="{esc}"', raw, count=1)
    if re.search(r"\sstyle='[^']*'", raw):
        return re.sub(r"\sstyle='[^']*'", lambda m: f" style=\"{esc}\"", raw, count=1)
    if raw.endswith('/>'):
        return raw[:-2] + f' style="{esc}"/>'
    return raw[:-1] + f' style="{esc}">'

def set_style(raw, new_style):
    esc = new_style.replace('"', '&quot;')
    if re.search(r'\sstyle="[^"]*"', raw):
        return re.sub(r'\sstyle="[^"]*"', lambda m: f' style="{esc}"', raw, count=1)
    if re.search(r"\sstyle='[^']*'", raw):
        return re.sub(r"\sstyle='[^']*'", lambda m: f" style=\"{esc}\"", raw, count=1)
    if raw.endswith('/>'):
        return raw[:-2] + f' style="{esc}"/>'
    return raw[:-1] + f' style="{esc}">'

def apply_to_html(text, plan):
    pm = PathMapper(text)
    pm.feed(text)
    spans = dict(pm.spans)
    replacements = []  # (start, end, new_text)
    for ed in plan['edits']:
        key = tuple(ed['path'])
        assert key in spans, f"missing path {key} in {plan['src']}"
        st, raw, t = spans[key]
        assert t == ed['tag'].lower(), f"tag mismatch {plan['src']} {key}: {t} vs {ed['tag']}"
        end = st + len(raw)
        new_raw = set_style(raw, ed['style'])
        replacements.append((st, end, new_raw))
    # replace from bottom to top so offsets stay valid
    replacements.sort(key=lambda x: -x[0])
    out = text
    for st, en, rep in replacements:
        out = out[:st] + rep + out[en:]
    # insert style block right before </head>
    block = '<style data-phone-frame="1">' + plan['styleBlock'] + '</style>\n'
    if '<style data-phone-frame="1">' not in out:
        assert '</head>' in out
        out = out.replace('</head>', block + '</head>', 1)
    return out

def apply_to_html(text, plan):
    pm = PathMapper(text)
    pm.feed(text)
    spans = dict(pm.spans)
    replacements = []
    for ed in plan['edits']:
        key = tuple(ed['path'])
        if key not in spans:
            continue
        st, raw, t = spans[key]
        if t != ed['tag'].lower():
            continue
        end = st + len(raw)
        replacements.append((st, end, set_style(raw, ed['style'])))
    replacements.sort(key=lambda x: -x[0])
    out = text
    for st, en, rep in replacements:
        out = out[:st] + rep + out[en:]
    if plan.get('addBotBg'):
        root_paths = [tuple(e['path']) for e in plan['edits'] if len(e['path']) == 1]
        if root_paths:
            pm2 = PathMapper(out)
            pm2.feed(out)
            st, raw, _ = pm2.spans[root_paths[0]]
            ins_at = st + len(raw)
            plate = ('<div aria-hidden="true" style="position:fixed;left:0;bottom:0;width:100%;height:82px;'
                     'background:#ffffff;z-index:54"></div>'
                     '<div aria-hidden="true" style="position:fixed;left:50%;bottom:8px;width:120px;height:5px;'
                     'margin-left:-60px;border-radius:3px;background:#1B1B1D;z-index:56"></div>')
            out = out[:ins_at] + plate + out[ins_at:]
    block = '<style data-phone-frame="1">' + plan['styleBlock'] + '</style>\n'
    if '<style data-phone-frame="1">' not in out and '</head>' in out:
        out = out.replace('</head>', block + '</head>', 1)
    return out


def main():
    import argparse, concurrent.futures, html, json, re, shutil, subprocess, sys
    ap = argparse.ArgumentParser()
    ap.add_argument('src_dir')
    ap.add_argument('dst_dir')
    ap.add_argument('card_widths')
    args = ap.parse_args()
    site = Path(args.src_dir).resolve()
    dst = Path(args.dst_dir).resolve()
    card_w = json.load(open(args.card_widths))
    chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
    work = dst.parent / (dst.name + '-work')
    shutil.rmtree(work, ignore_errors=True)
    work.mkdir(parents=True)
    js_code = JS_TEMPLATE

    def run_chunk(idx, chunk):
        prof = work / f'prof-{idx}'
        items = [{'src': s, 'w': card_w[s], 'url': (site / s).as_uri()} for s in chunk]
        doc = f'<!DOCTYPE html><html><body><pre id="out"></pre><script>{js_code.replace("__PAGES__", json.dumps(items))}</script></body></html>'
        hp = work / f'chunk-{idx}.html'
        hp.write_text(doc)
        r = subprocess.run([chrome, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--no-first-run',
            '--disable-extensions', '--allow-file-access-from-files', '--force-device-scale-factor=1',
            '--virtual-time-budget=30000', f'--user-data-dir={prof}', '--dump-dom', hp.as_uri()],
            capture_output=True, text=True, timeout=120)
        shutil.rmtree(prof, ignore_errors=True)
        m = re.search(r'<pre id="out">(.*?)</pre>', r.stdout, re.S)
        return json.loads(html.unescape(m.group(1))) if m else [{'src': s, 'ok': False} for s in chunk]

    srcs = sorted(card_w.keys())
    chunks = [srcs[i:i+12] for i in range(0, len(srcs), 12)]
    plans = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        for r in ex.map(run_chunk, range(len(chunks)), chunks):
            plans.extend(r)
    if dst.exists():
        shutil.rmtree(dst)
    shutil.copytree(site, dst)
    ok = 0
    for p in plans:
        if p.get('ok'):
            f = dst / p['src']
            f.write_text(apply_to_html(f.read_text(encoding='utf-8'), p), encoding='utf-8')
            ok += 1
    shutil.rmtree(work, ignore_errors=True)
    print(f'applied phone frame to {ok}/{len(srcs)} pages in {dst}')


if __name__ == '__main__':
    main()
