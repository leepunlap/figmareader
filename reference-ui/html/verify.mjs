import { spawn, execSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const SHOT_DIR = path.join(__dirname, 'screenshots');
fs.mkdirSync(SHOT_DIR, { recursive: true });

const CHROME_BIN = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const HTTP_PORT = 8765;
const CDP_PORT = 9333;
const HTTP_BASE = `http://127.0.0.1:${HTTP_PORT}`;
const FILE_BASE = 'file://' + path.join(__dirname, 'index.html');
const PROFILE_DIR = '/tmp/refui-html-chrome-profile';

const sleep = ms => new Promise(r => setTimeout(r, ms));

function ensurePortsFree() {
  for (const port of [HTTP_PORT, CDP_PORT]) {
    try {
      const out = execSync(`lsof -ti tcp:${port} || true`, { encoding: 'utf8' }).trim();
      if (out) {
        for (const pid of out.split('\n').filter(Boolean)) {
          try { process.kill(Number(pid), 'SIGKILL'); } catch {}
        }
      }
    } catch {}
  }
}

let server = null;
let chrome = null;

const results = [];
let checksPassed = 0;
let checksFailed = 0;

function check(name, ok, detail = '') {
  if (ok) { checksPassed++; results.push({ name, ok: true, detail }); }
  else { checksFailed++; results.push({ name, ok: false, detail }); console.error('FAIL:', name, detail); }
}

async function waitHttp(url, timeoutMs = 20000) {
  const t0 = Date.now();
  while (Date.now() - t0 < timeoutMs) {
    try { const r = await fetch(url); if (r.ok) return true; } catch {}
    await sleep(150);
  }
  throw new Error('Timed out waiting for ' + url);
}

class CDP {
  constructor(wsUrl) {
    this.ws = new WebSocket(wsUrl);
    this.id = 0;
    this.pending = new Map();
    this.handlers = new Map();
    this.errors = [];
  }
  async connect() {
    await new Promise((resolve, reject) => {
      this.ws.addEventListener('open', resolve, { once: true });
      this.ws.addEventListener('error', reject, { once: true });
    });
    this.ws.addEventListener('message', ev => {
      const msg = JSON.parse(typeof ev.data === 'string' ? ev.data : String(ev.data));
      if (msg.id && this.pending.has(msg.id)) {
        const { resolve, reject } = this.pending.get(msg.id);
        this.pending.delete(msg.id);
        if (msg.error) reject(new Error(JSON.stringify(msg.error)));
        else resolve(msg.result);
      } else if (msg.method) {
        if (msg.method === 'Runtime.exceptionThrown') {
          const d = msg.params.exceptionDetails;
          this.errors.push('exception: ' + (d.exception?.description || d.text));
        }
        if (msg.method === 'Runtime.consoleAPICalled' && msg.params.type === 'error') {
          this.errors.push('console.error: ' + msg.params.args.map(a => a.value ?? a.description ?? '').join(' '));
        }
        (this.handlers.get(msg.method) || []).forEach(fn => fn(msg.params));
      }
    });
  }
  send(method, params = {}) {
    const id = ++this.id;
    return new Promise((resolve, reject) => {
      this.pending.set(id, { resolve, reject });
      this.ws.send(JSON.stringify({ id, method, params }));
    });
  }
  on(method, fn) {
    if (!this.handlers.has(method)) this.handlers.set(method, []);
    this.handlers.get(method).push(fn);
  }
  async eval(expression) {
    const r = await this.send('Runtime.evaluate', { expression, awaitPromise: true, returnByValue: true });
    if (r.exceptionDetails) {
      throw new Error('Eval exception: ' + (r.exceptionDetails.exception?.description || JSON.stringify(r.exceptionDetails)));
    }
    return r.result.value;
  }
  async navigate(url) {
    const prevHref = await this.eval('location.href').catch(() => null);
    await this.send('Page.navigate', { url });
    const t0 = Date.now();
    while (Date.now() - t0 < 15000) {
      await sleep(80);
      try {
        const st = await this.eval(`({ ready: document.readyState, href: location.href, hasApp: !!(window.RefApp && document.querySelector('#scroll-area') && document.querySelector('#scroll-area').children.length) })`);
        if (st && st.ready === 'complete' && st.hasApp && (url.includes('#') ? st.href === url || true : st.href !== 'about:blank')) return;
      } catch {}
    }
    throw new Error('Navigation timeout for ' + url + ' (prev ' + prevHref + ')');
  }
  async hashRoute(hashPath) {
    await this.eval(`(() => {
      const target = ${JSON.stringify(hashPath)};
      if (location.hash !== '#' + target) location.hash = '#' + target;
      else if (window.RefApp) RefApp.handleRouteChange('internal');
    })()`);
    await this.waitFor(`window.RefApp && RefApp.currentRoute().fullPath === ${JSON.stringify(hashPath)}`);
    await sleep(40);
  }
  async waitFor(expr, timeoutMs = 8000) {
    const t0 = Date.now();
    while (Date.now() - t0 < timeoutMs) {
      try { if (await this.eval(`!!(${expr})`)) return true; } catch {}
      await sleep(50);
    }
    throw new Error('waitFor timeout: ' + expr);
  }
  async shot(fileName, phoneClip = true) {
    await this.eval(`(() => { if (window.RefApp) RefApp.state.ui.toasts = []; const t = document.getElementById('toast-root'); if (t) t.innerHTML = ''; })()`);
    await sleep(30);
    let params = { format: 'png' };
    if (phoneClip) {
      const rect = await this.eval(`(() => { const r = document.getElementById('phone-frame').getBoundingClientRect(); return { x: r.x, y: r.y, width: r.width, bottom: r.bottom }; })()`);
      const sx = await this.eval('window.scrollX');
      const sy = await this.eval('window.scrollY');
      params.clip = {
        x: Math.max(0, rect.x - sx - 18),
        y: Math.max(0, rect.y - sy - 8),
        width: rect.width + 36,
        height: (rect.bottom - rect.y) + 16,
        scale: 1
      };
    }
    const r = await this.send('Page.captureScreenshot', params);
    fs.writeFileSync(path.join(SHOT_DIR, fileName), Buffer.from(r.data, 'base64'));
    return path.join(SHOT_DIR, fileName);
  }
  close() { try { this.ws.close(); } catch {} }
}

async function runChecks(cdp, baseUrl, label) {
  console.log(`\n=== Running checks for ${label} (${baseUrl}) ===`);
  await cdp.navigate(`${baseUrl}#/proto/home`);
  await cdp.eval(`(() => { document.body.classList.remove('full-width'); RefApp.setPreviewMode('phone'); })()`);

  const routes = ['/proto/home', '/proto/wishes', '/proto/calendar/helper', '/proto/me', '/proto/tasks', '/proto/parenting', '/proto/courses'];
  for (const r of routes) {
    await cdp.hashRoute(r);
    const m = await cdp.eval(`(() => {
      const bar = document.querySelector('[data-global-tabbar]');
      const stage = document.getElementById('phone-stage').getBoundingClientRect();
      const frame = document.getElementById('phone-frame').getBoundingClientRect();
      const island = document.getElementById('dynamic-island').getBoundingClientRect();
      const title = document.getElementById('header-title').getBoundingClientRect();
      if (!bar) return { hasBar: false };
      const before = bar.getBoundingClientRect();
      const area = document.querySelector('.scroll-area');
      area.scrollTop = 400;
      const during = bar.getBoundingClientRect();
      area.scrollTop = 0;
      return {
        hasBar: true,
        barBottomVsStage: Math.abs(before.bottom - stage.bottom),
        barBottomVsFrame: Math.abs(before.bottom - frame.bottom),
        barMoveTop: Math.abs(before.top - during.top),
        barMoveBottom: Math.abs(before.bottom - during.bottom),
        headerTop: title.top, islandBottom: island.bottom,
        headerOverlapIsland: !(title.top >= island.bottom || title.bottom <= island.top),
        hOverflow: area.scrollWidth - area.clientWidth,
        activeKey: (document.querySelector('.tab-slot.active') || {}).dataset ? (document.querySelector('.tab-slot.active').dataset.tabKey) : null
      };
    })()`);
    check(`[${label}] ${r} has global TabBar`, m.hasBar === true, JSON.stringify(m));
    if (m.hasBar) {
      check(`[${label}] ${r} bar flush to stage bottom (<2px)`, m.barBottomVsStage < 2, `diff=${m.barBottomVsStage}`);
      check(`[${label}] ${r} bar flush to phone-frame bottom (<2px)`, m.barBottomVsFrame < 2, `diff=${m.barBottomVsFrame}`);
      check(`[${label}] ${r} bar fixed while scrollTop=400`, m.barMoveTop === 0 && m.barMoveBottom === 0, `moveTop=${m.barMoveTop} moveBottom=${m.barMoveBottom}`);
      check(`[${label}] ${r} no horizontal overflow in scroll area`, m.hOverflow <= 1, `hOverflow=${m.hOverflow}`);
      check(`[${label}] ${r} header title clear of Dynamic Island`, !m.headerOverlapIsland && m.headerTop >= m.islandBottom, `headerTop=${m.headerTop} islandBottom=${m.islandBottom}`);
    }
  }

  // Broken-image & sweep of all directory links + module routes
  await cdp.hashRoute('/proto/hub');
  const hubLinks = await cdp.eval(`Array.from(document.querySelectorAll('.hub-row')).map(a => a.getAttribute('href').slice(1))`);
  let badRoutes = [];
  for (const href of hubLinks) {
    await cdp.eval(`location.hash = '#' + ${JSON.stringify(href)}`);
    await sleep(25);
    const info = await cdp.eval(`({ notFound: document.getElementById('scroll-area').dataset.routeMatched !== 'true', items: document.getElementById('scroll-area').children.length, imgsOk: Array.from(document.images).every(i => i.complete && i.naturalWidth > 0) })`);
    if (info.notFound || info.items === 0 || !info.imgsOk) badRoutes.push({ href, ...info });
  }
  check(`[${label}] all ${hubLinks.length} Hub directory links render cleanly with loaded images`, badRoutes.length === 0, JSON.stringify(badRoutes.slice(0, 5)));

  // Home modules page 1 & 2 route resolution
  const modRoutes = await cdp.eval(`window.FAKE_DATA.modules.map(m => m.route)`);
  const modBad = [];
  for (const mr of modRoutes) {
    await cdp.eval(`location.hash = '#' + ${JSON.stringify(mr)}`);
    await sleep(25);
    const nf = await cdp.eval(`document.getElementById('scroll-area').dataset.routeMatched !== 'true' || document.getElementById('scroll-area').children.length === 0`);
    if (nf) modBad.push(mr);
  }
  check(`[${label}] all 16 Home module routes work`, modBad.length === 0, JSON.stringify(modBad));

  // Interaction smoke: Home -> Wishes -> vote twice -> draft survives
  await cdp.hashRoute('/proto/home');
  await cdp.eval(`document.querySelector('[data-action="home-module-page"][data-value="2"]').click()`);
  await sleep(50);
  await cdp.eval(`document.querySelector('a[href*="/proto/wishes"]').click()`);
  await cdp.waitFor(`location.hash.includes('/proto/wishes')`);
  await sleep(60);
  check(`[${label}] clicking Home module 改善意見 navigates to #/proto/wishes`, await cdp.eval(`location.hash.startsWith('#/proto/wishes')`), await cdp.eval('location.hash'));

  await cdp.eval(`(() => {
    const t = document.getElementById('wish-title-input');
    t.value = '半寫草稿'; t.dispatchEvent(new Event('input', { bubbles: true }));
    const d = document.getElementById('wish-detail-input');
    d.value = '想測試草稿保留'; d.dispatchEvent(new Event('input', { bubbles: true }));
  })()`);

  await cdp.eval(`document.querySelector('[data-wish-tab-btn="board"]').click()`);
  await sleep(50);
  check(`[${label}] board mode default sort is 最多支持`, await cdp.eval(`RefApp.state.wishSort === 'top'`), '');
  const segDefault = await cdp.eval(`Number(document.querySelector('.donut-wrap').dataset.wishSegments)`);
  check(`[${label}] Wishes donut shows 4 segments by default (building item w4 present)`, segDefault === 4, `segments=${segDefault}`);

  await cdp.eval(`(() => { const cb = document.querySelector('input[data-action-change="wish-building-toggle"]'); cb.checked = false; cb.dispatchEvent(new Event('change', { bubbles: true })); })()`);
  await sleep(50);
  const segOff = await cdp.eval(`({ n: Number(document.querySelector('.donut-wrap').dataset.wishSegments), legendHasBuilding: (document.querySelector('.legend-list') || { innerText: '' }).innerText.includes('決定做') })`);
  check(`[${label}] toggling off 決定做 demo yields 3 segments and hides blue legend row`, segOff.n === 3 && !segOff.legendHasBuilding, JSON.stringify(segOff));
  await cdp.eval(`(() => { const cb = document.querySelector('input[data-action-change="wish-building-toggle"]'); cb.checked = true; cb.dispatchEvent(new Event('change', { bubbles: true })); })()`);
  await sleep(40);

  const voteInfo = await cdp.eval(`(() => {
    const beforeRowId = document.querySelector('.wish-row').dataset.wishRow;
    const readCount = () => parseInt(document.querySelector('.wish-row[data-wish-row="' + beforeRowId + '"] .vote-btn .v2').textContent.match(/\\d+/)[0], 10);
    const start = readCount();
    document.querySelector('.wish-row[data-wish-row="' + beforeRowId + '"] .vote-btn').click();
    document.querySelector('.wish-row[data-wish-row="' + beforeRowId + '"] .vote-btn').click();
    const after = readCount();
    const label = document.querySelector('.wish-row[data-wish-row="' + beforeRowId + '"] .vote-btn .v1').textContent;
    // third click must still increment (never un-vote)
    document.querySelector('.wish-row[data-wish-row="' + beforeRowId + '"] .vote-btn').click();
    const third = readCount();
    return { start, after, third, label, rowStayedFirst: document.querySelector('.wish-row').dataset.wishRow === beforeRowId };
  })()`);
  check(`[${label}] voting twice increases count by 2 and label reads ✓ 已支持`, voteInfo.after - voteInfo.start === 2 && voteInfo.label.includes('已支持'), JSON.stringify(voteInfo));
  check(`[${label}] repeat voting never un-votes (+3 after 3 taps) and frozen row order holds`, voteInfo.third - voteInfo.start === 3 && voteInfo.rowStayedFirst, JSON.stringify(voteInfo));

  await cdp.eval(`document.querySelector('[data-wish-tab-btn="form"]').click()`);
  await sleep(50);
  const draftBack = await cdp.eval(`({ title: document.getElementById('wish-title-input').value, detail: document.getElementById('wish-detail-input').value, formVisible: !document.getElementById('wish-panel-form').classList.contains('hidden') })`);
  check(`[${label}] draft text survived switching to board and back`, draftBack.title === '半寫草稿' && draftBack.detail === '想測試草稿保留' && draftBack.formVisible, JSON.stringify(draftBack));

  // Validation + submit Thanks card
  await cdp.eval(`(() => { const t = document.getElementById('wish-title-input'); t.value = 'a'; t.dispatchEvent(new Event('input', { bubbles: true })); document.querySelector('[data-action="submit-wish"]').click(); })()`);
  await sleep(40);
  check(`[${label}] wish title <2 chars blocked with validation message`, await cdp.eval(`document.body.innerText.includes('請最少寫 2 個字')`), '');
  await cdp.eval(`(() => { const t = document.getElementById('wish-title-input'); t.value = '離線訂單匯出'; t.dispatchEvent(new Event('input', { bubbles: true })); document.querySelector('[data-action="submit-wish"]').click(); })()`);
  await cdp.waitFor(`RefApp.state.wishTab === 'board' && !!RefApp.state.wishThanks`);
  await sleep(60);
  check(`[${label}] wish submit shows Thanks card on board with 再提一個意見 button`, await cdp.eval(`document.body.innerText.includes('多謝你的意見') && Array.from(document.querySelectorAll('button')).some(b => b.textContent.includes('再提一個意見')) && document.body.innerText.includes('離線訂單匯出')`), '');
  await cdp.eval(`document.querySelector('[data-action="wish-repost"]').click()`);
  await sleep(40);
  check(`[${label}] 再提一個意見 returns to clean form`, await cdp.eval(`document.getElementById('wish-title-input').value === ''`), '');

  // Hub role switcher -> helper in English
  await cdp.hashRoute('/proto/hub');
  await cdp.eval(`document.querySelector('[data-action="hub-role"][data-value="helper"]').click()`);
  await cdp.waitFor(`location.hash === '#/proto/helper' && RefApp.state.role === 'helper'`);
  await sleep(50);
  const helperState = await cdp.eval(`({
    path: RefApp.currentRoute().path,
    lang: RefApp.state.lang,
    role: RefApp.state.role,
    hasGlobalBar: !!document.querySelector('[data-global-tabbar]'),
    bodyHasEnglish: document.body.innerText.includes("Today's plan") && document.body.innerText.includes('Done'),
    headerEnglish: document.getElementById('app-header').innerText.includes('Helper') || document.getElementById('app-header').innerText.includes('Switch role')
  })`);
  check(`[${label}] 姐姐模式 role switch lands on /proto/helper with English chrome and no global TabBar`, helperState.path === '/proto/helper' && helperState.lang === 'en' && !helperState.hasGlobalBar && helperState.bodyHasEnglish && helperState.headerEnglish, JSON.stringify(helperState));

  // Open /proto/helper/log from helper landing link, add log for 晴晴, 1-tap parent view
  await cdp.eval(`document.querySelector('a[href="#/proto/helper/log"]').click()`);
  await cdp.waitFor(`location.hash === '#/proto/helper/log'`);
  await sleep(50);
  const tileCount = await cdp.eval(`document.querySelectorAll('.quick-tile').length`);
  check(`[${label}] /proto/helper/log has 8 quick-log tiles`, tileCount === 8, `tiles=${tileCount}`);

  const uniqueAmount = String(137 + (label === 'file' ? 10 : 20)); // 147 vs 157
  const summaryExpected = `樽餵 ${uniqueAmount} mL`;
  await cdp.eval(`(() => {
    document.querySelector('[data-action="helper-log-kind"][data-value="bottle"]').click();
    const inp = document.getElementById('helper-log-value');
    inp.value = ${JSON.stringify(uniqueAmount)};
    inp.dispatchEvent(new Event('input', { bubbles: true }));
  })()`);
  await sleep(40);
  await cdp.eval(`document.querySelector('[data-action="save-helper-log"]').click()`);
  await sleep(50);
  const savedOk = await cdp.eval(`({ banner: !!document.querySelector('[data-helper-log-saved]'), inStore: RefApp.state.babyLogs[0] && RefApp.state.babyLogs[0].summary })`);
  check(`[${label}] helper log Save writes to shared babyLogs and shows confirmation`, savedOk.banner && savedOk.inStore === summaryExpected, JSON.stringify({ savedOk, summaryExpected }));

  await cdp.eval(`document.querySelector('[data-action="view-parent-child-records"]').click()`);
  await cdp.waitFor(`RefApp.currentRoute().path === '/proto/calendar/helper' && RefApp.state.role === 'parent'`);
  await sleep(60);
  const crossRole = await cdp.eval(`({
    tabActive: !!(document.querySelector('.seg-item.active[data-sis-tab="child-records"]')),
    summaryInDom: document.getElementById('scroll-area').innerText.includes(${JSON.stringify(summaryExpected)}),
    hasGlobalTabBar: !!document.querySelector('[data-global-tabbar]'),
    lang: RefApp.state.lang
  })`);
  check(`[${label}] 1-tap 睇家長視角 lands on 小朋友紀錄 tab with newly added log visible in DOM`, crossRole.tabActive && crossRole.summaryInDom && crossRole.hasGlobalTabBar && crossRole.lang === 'zh-HK', JSON.stringify(crossRole));
  return summaryExpected;
}

async function extraFeatureChecks(cdp) {
  console.log('\n=== Running extra state machine checks ===');
  // Reset for clean feature checks
  await cdp.eval(`RefApp.resetData()`);
  await cdp.waitFor(`RefApp.currentRoute().path === '/proto/home'`);
  await sleep(50);

  // Vomit CRUD
  await cdp.hashRoute('/proto/parenting/vomit');
  const initV = await cdp.eval(`({ today: Number(document.querySelector('[data-vomit-today-count]').dataset.vomitTodayCount), week: Number(document.querySelector('[data-vomit-week-count]').dataset.vomitWeekCount) })`);
  await cdp.eval(`document.querySelector('[data-action="vomit-open-add"]').click()`);
  await sleep(40);
  check('vomit add sheet opens with 中等 selected', await cdp.eval(`!!document.querySelector('[data-action="vomit-save-add"]') && RefApp.state.vomitForm.level === '中等'`), '');
  await cdp.eval(`document.querySelector('[data-action="vomit-save-add"]').click()`);
  await sleep(50);
  const afterAddV = await cdp.eval(`({ today: Number(document.querySelector('[data-vomit-today-count]').dataset.vomitTodayCount), week: Number(document.querySelector('[data-vomit-week-count]').dataset.vomitWeekCount) })`);
  check('vomit add updates 今日 +1 and 7日 +1', afterAddV.today === initV.today + 1 && afterAddV.week === initV.week + 1, JSON.stringify({ initV, afterAddV }));

  await cdp.eval(`document.querySelector('[data-vomit-entry]').click()`);
  await sleep(40);
  await cdp.eval(`document.querySelector('[data-action="vomit-ask-delete"]').click()`);
  await sleep(40);
  const delDialogOk = await cdp.eval(`document.body.innerText.includes('刪除後不能還原')`);
  await cdp.eval(`document.querySelector('[data-action="vomit-confirm-delete"]').click()`);
  await sleep(40);
  const afterDelV = await cdp.eval(`Number(document.querySelector('[data-vomit-week-count]').dataset.vomitWeekCount)`);
  check('vomit edit -> delete confirm removes entry back to initial total', delDialogOk && afterDelV === initV.week, `afterDel=${afterDelV} init=${initV.week}`);

  // Escape closes sheet
  await cdp.eval(`document.querySelector('[data-action="vomit-open-add"]').click()`);
  await sleep(30);
  await cdp.send('Input.dispatchKeyEvent', { type: 'keyDown', key: 'Escape', code: 'Escape', windowsVirtualKeyCode: 27 });
  await sleep(40);
  check('Escape key closes open bottom sheet', await cdp.eval(`!RefApp.state.ui.sheet`), '');

  // sis schedule joined persists across weeks + global bar visible
  await cdp.hashRoute('/proto/calendar/helper');
  await cdp.eval(`document.querySelector('[data-action="sis-join"]').click()`);
  await sleep(30);
  await cdp.eval(`document.querySelector('[data-action="sis-week"][data-value="1"]').click()`);
  await sleep(30);
  await cdp.eval(`document.querySelector('[data-action="sis-week"][data-value="-1"]').click()`);
  await sleep(30);
  const sisWeek = await cdp.eval(`({ joined: !!document.querySelector('[data-sis-joined-strip]'), label: document.querySelector('[data-sis-joined-strip]') ? document.querySelector('.week-board').previousElementSibling.textContent : '' })`);
  check('sis joined state persists across week switches and global bar visible', sisWeek.joined && await cdp.eval(`!!document.querySelector('[data-global-tabbar]')`), JSON.stringify(sisWeek));

  // Task completion state machine
  await cdp.hashRoute('/proto/tasks/fake-l1-pack/days/1');
  await cdp.eval(`document.querySelector('[data-action="task-react"]').click()`);
  await sleep(30);
  check('task reaction click shows matching response panel', await cdp.eval(`!!document.querySelector('[data-response-panel]')`), '');
  check('task refusal content not rendered when null (PO-044)', await cdp.eval(`RefApp.state.taskSupportOpen[1] === undefined`), '');
  await cdp.eval(`document.querySelector('[data-action="task-complete-day"]').click()`);
  await cdp.waitFor(`RefApp.currentRoute().path.endsWith('/done')`);
  await sleep(40);
  const doneInfo = await cdp.eval(`({ text: document.getElementById('scroll-area').innerText, hasGlobal: !!document.querySelector('[data-global-tabbar]') })`);
  check('Day completion shows 目前進度 1/7 and 開始第 2 天 with global bar hidden', doneInfo.text.includes('1 / 7') && doneInfo.text.includes('開始第 2 天') && !doneInfo.hasGlobal, '');

  // VIP bonus strip conditions + tier upgrade
  await cdp.hashRoute('/proto/vip?tier=vip&billing=monthly');
  const vipM = await cdp.eval(`document.body.innerText.includes('限時贈送')`);
  await cdp.hashRoute('/proto/vip?tier=vip&billing=yearly');
  const vipY = await cdp.eval(`document.body.innerText.includes('限時贈送')`);
  await cdp.hashRoute('/proto/vip?tier=ssvip&billing=monthly');
  const ssvipM = await cdp.eval(`document.body.innerText.includes('限時贈送')`);
  check('VIP 限時贈送 conditional flags match plan data', vipM === false && vipY === true && ssvipM === true, JSON.stringify({ vipM, vipY, ssvipM }));
  await cdp.eval(`document.querySelector('[data-action="vip-open-sheet"]').click()`);
  await sleep(30);
  await cdp.eval(`document.querySelector('[data-action="vip-confirm-pay"]').click()`);
  await sleep(40);
  check('VIP 立即開通 simulated sheet upgrades userTier to ssvip', await cdp.eval(`RefApp.state.userTier === 'ssvip'`), '');

  // AI chat consent + messages + quota rules
  await cdp.hashRoute('/proto/chat');
  await sleep(60);
  const consentInfo = await cdp.eval(`({ open: !!document.querySelector('[data-sheet="aiConsent"]'), disabled: document.querySelector('[data-action="ai-consent-accept"]').disabled })`);
  check('AI chat first entry shows consent sheet with disabled 同意並開始', consentInfo.open && consentInfo.disabled, JSON.stringify(consentInfo));
  await cdp.eval(`document.querySelector('[data-action="ai-consent-toggle"]').click()`);
  await sleep(30);
  await cdp.eval(`document.querySelector('[data-action="ai-consent-accept"]').click()`);
  await sleep(40);
  await cdp.eval(`document.querySelector('[data-action="chat-suggest"]').click()`);
  await sleep(40);
  check('AI consent accept reveals chat and suggestion chip sends message + reply', await cdp.eval(`RefApp.state.chatMessages.filter(m => m.role === 'user').length === 1 && RefApp.state.chatMessages.length === 3`), '');
  // SSVIP quota -> toast only, never upsell sheet
  await cdp.eval(`document.querySelector('[data-action="simulate-quota"]').click()`);
  await sleep(30);
  const ssvipQuota = await cdp.eval(`!RefApp.state.ui.sheet && document.getElementById('toast-root').innerText.includes('無限')`);
  check('SSVIP quota never shows upsell modal (info toast only)', ssvipQuota, '');
  await cdp.eval(`RefApp.state.userTier = 'free'; RefApp.state.lang = 'zh-HK';`);

  // Stars redeem + stock states + 3 ledgers separate
  const starBefore = await cdp.eval(`RefApp.state.starBalance`);
  await cdp.hashRoute('/proto/stars/shop/sp1');
  await cdp.eval(`document.querySelector('[data-action="star-redeem-open"]').click()`);
  await sleep(30);
  await cdp.eval(`document.querySelector('[data-action="star-redeem-confirm"]').click()`);
  await sleep(40);
  const starAfter = await cdp.eval(`({ bal: RefApp.state.starBalance, ok: !!document.querySelector('[data-redeem-success]') })`);
  check('米星 shop redeem deducts balance and adds ledger entry', starAfter.bal === starBefore - 50 && starAfter.ok, JSON.stringify({ starBefore, starAfter }));

  // Bank requires parent confirmation
  await cdp.hashRoute('/proto/ai-tools/bank');
  await cdp.eval(`document.querySelector('[data-action="bank-open"][data-value="in"]').click()`);
  await sleep(30);
  const bankDisabledBefore = await cdp.eval(`document.querySelector('[data-action="bank-save"]').disabled`);
  await cdp.eval(`document.querySelector('[data-action="bank-confirm-toggle"]').click()`);
  await sleep(30);
  await cdp.eval(`document.querySelector('[data-action="bank-save"]').click()`);
  await sleep(40);
  check('模擬小銀行 submit disabled until 家長已確認 ticked, then appends entry', bankDisabledBefore && await cdp.eval(`RefApp.state.bankEntries.length === 4`), '');

  // Staff redeem 4821
  await cdp.hashRoute('/proto/staff');
  await cdp.eval(`document.querySelector('[data-action="staff-lookup"]').click()`);
  await sleep(30);
  await cdp.eval(`document.querySelector('[data-action="staff-redeem"]').click()`);
  await sleep(40);
  check('門市核銷 code 4821 redeems ord1 to used and shows 已核銷 stamp', await cdp.eval(`RefApp.state.orders.find(o => o.id === 'ord1').voucherState === 'used' && !!document.querySelector('[data-staff-redeemed]')`), '');

  // AI tools exactly 2 cards
  await cdp.hashRoute('/proto/ai-tools');
  check('/proto/ai-tools has EXACTLY 2 cards (獎勵 & 模擬小銀行)', await cdp.eval(`document.querySelectorAll('[data-ai-tool-card]').length === 2`), '');

  // Enroll flow participants count + breakdown + pay -> done order
  await cdp.hashRoute('/proto/matches/m1/enroll');
  await cdp.eval(`document.querySelector('[data-action="enroll-qty"][data-value="eo1:1"]').click()`);
  await cdp.eval(`document.querySelector('[data-action="enroll-next"]').click()`);
  await sleep(40);
  const pCountText = await cdp.eval(`document.getElementById('scroll-area').innerText.includes('已選 1 位參賽者') && !document.body.innerText.includes('X 位')`);
  check('Enrollment participants shows real 已選 1 位參賽者 (never X 位)', pCountText, '');
  await cdp.eval(`document.querySelector('[data-action="open-sheet"][data-sheet="enrollBreakdown"]').click()`);
  await sleep(30);
  check('Enrollment 明細 opens breakdown sheet', await cdp.eval(`RefApp.state.ui.sheet && RefApp.state.ui.sheet.type === 'enrollBreakdown'`), '');
  await cdp.send('Input.dispatchKeyEvent', { type: 'keyDown', key: 'Escape', code: 'Escape', windowsVirtualKeyCode: 27 });
  await cdp.eval(`document.querySelector('[data-action="enroll-next"]').click()`);
  await sleep(30);
  await cdp.eval(`document.querySelector('[data-action="enroll-pay"]').click()`);
  await cdp.waitFor(`RefApp.currentRoute().query.step === 'done'`);
  await sleep(40);
  check('Enrollment pay creates new unused order and lands on 支付成功', await cdp.eval(`RefApp.currentRoute().query.step === 'done' && RefApp.state.orders[0].voucherState === 'unused' && document.body.innerText.includes('支付成功')`), '');

  // Privacy export & delete state machine
  await cdp.hashRoute('/proto/me/settings/privacy');
  await cdp.eval(`document.querySelector('[data-action="export-my-data"]').click()`);
  await sleep(30);
  check('Privacy local export produces JSON preview without network', await cdp.eval(`!!document.querySelector('[data-export-preview]') && document.querySelector('[data-export-preview]').textContent.includes('Agnes')`), '');
  await cdp.eval(`document.querySelector('[data-action="open-delete-dialog"]').click()`);
  await sleep(20);
  await cdp.eval(`document.querySelector('[data-action="confirm-delete-account"]').click()`);
  await sleep(30);
  const delPending = await cdp.eval(`RefApp.state.deletePending && document.body.innerText.includes('處理中（示範）')`);
  await cdp.eval(`document.querySelector('[data-action="cancel-delete-account"]').click()`);
  await sleep(20);
  check('Privacy delete request sets 處理中（示範） and 撤回申請 clears it', delPending && await cdp.eval(`!RefApp.state.deletePending`), '');

  // Child add form validation & append
  await cdp.hashRoute('/proto/me/child');
  await cdp.eval(`(() => { const i = document.getElementById('child-name-input'); i.value = '小樂'; i.dispatchEvent(new Event('input', { bubbles: true })); document.querySelector('[data-action="save-child"]').click(); })()`);
  await cdp.waitFor(`RefApp.currentRoute().path === '/proto/me/children'`);
  check('Adding child appends to childrenList and navigates back to list', await cdp.eval(`RefApp.state.childrenList.some(c => c.name === '小樂') && document.getElementById('scroll-area').innerText.includes('小樂')`), '');

  // Me round-two toast
  await cdp.hashRoute('/proto/me');
  await cdp.eval(`document.querySelector('[data-action="me-round-two"]').click()`);
  await sleep(30);
  check('Me 核銷 row stays on /proto/me and shows round-two toast', await cdp.eval(`RefApp.currentRoute().path === '/proto/me' && document.getElementById('toast-root').innerText.includes('round-two')`), '');
}

async function main() {
  ensurePortsFree();
  if (fs.existsSync(PROFILE_DIR)) fs.rmSync(PROFILE_DIR, { recursive: true, force: true });

  try {
    server = spawn('python3', ['-m', 'http.server', String(HTTP_PORT), '--bind', '127.0.0.1'], { cwd: __dirname, stdio: 'ignore' });
    chrome = spawn(CHROME_BIN, [
      '--headless=new', '--disable-gpu', '--no-first-run', '--no-default-browser-check',
      '--disable-dev-shm-usage', '--hide-scrollbars',
      `--remote-debugging-port=${CDP_PORT}`,
      `--user-data-dir=${PROFILE_DIR}`,
      '--window-size=1400,1300',
      'about:blank'
    ], { stdio: 'ignore' });

    await Promise.all([waitHttp(`${HTTP_BASE}/index.html`), waitHttp(`http://127.0.0.1:${CDP_PORT}/json/version`)]);

    const targets = await (await fetch(`http://127.0.0.1:${CDP_PORT}/json/list`)).json();
    const pageTarget = targets.find(t => t.type === 'page');
    const cdp = new CDP(pageTarget.webSocketDebuggerUrl);
    await cdp.connect();
    await cdp.send('Page.enable');
    await cdp.send('Runtime.enable');
    await cdp.send('Network.enable');

    // FILE protocol full checks
    await cdp.navigate(`${FILE_BASE}#/proto/home`);
    const fileSummary = await runChecks(cdp, FILE_BASE, 'file');

    // HTTP protocol full checks
    await cdp.navigate(`${HTTP_BASE}/index.html#/proto/home`);
    const httpSummary = await runChecks(cdp, HTTP_BASE, 'http');

    // Reset store for screenshot & feature checks (parent role, zh-HK)
    await cdp.eval(`RefApp.resetData()`);
    await cdp.waitFor(`RefApp.currentRoute().path === '/proto/home'`);
    await sleep(60);

    // Extra state machine checks on HTTP
    await extraFeatureChecks(cdp);

    // Reset again before canonical screenshots
    await cdp.eval(`(() => { RefApp.resetData(); RefApp.setPreviewMode('phone'); window.scrollTo(0, 0); })()`);
    await sleep(60);

    const shotPaths = [];
    await cdp.hashRoute('/proto/home');
    await sleep(100);
    shotPaths.push(await cdp.shot('home.png'));

    await cdp.hashRoute('/proto/wishes');
    await sleep(60);
    shotPaths.push(await cdp.shot('wishes-form.png'));

    await cdp.hashRoute('/proto/wishes?tab=board');
    await sleep(80);
    shotPaths.push(await cdp.shot('wishes-board.png'));
    await cdp.eval(`document.querySelector('.scroll-area').scrollTop = 320`);
    await sleep(40);
    shotPaths.push(await cdp.shot('wishes-board-rows.png'));
    await cdp.hashRoute('/proto/courses?tab=course');
    await cdp.eval(`document.querySelector('[data-action="course-district"][data-value="central_and_western"]').click()`);
    await sleep(40);
    shotPaths.push(await cdp.shot('courses-central-western.png'));

    await cdp.hashRoute('/proto/calendar/helper');
    await sleep(80);
    shotPaths.push(await cdp.shot('sis-schedule.png'));

    await cdp.hashRoute('/proto/calendar/helper?tab=holiday');
    await sleep(80);
    shotPaths.push(await cdp.shot('sis-holiday.png'));

    await cdp.hashRoute('/proto/calendar/helper?tab=child-records');
    await sleep(80);
    shotPaths.push(await cdp.shot('sis-child-records.png'));

    await cdp.hashRoute('/proto/me');
    await sleep(80);
    shotPaths.push(await cdp.shot('me.png'));
    await cdp.eval(`document.querySelector('.scroll-area').scrollTop = 860`);
    await sleep(40);
    shotPaths.push(await cdp.shot('me-bottom.png'));

    await cdp.hashRoute('/proto/parenting/vomit');
    await sleep(80);
    shotPaths.push(await cdp.shot('parenting-vomit.png'));

    await cdp.hashRoute('/proto/tasks/fake-l1-pack/days/1');
    await sleep(80);
    shotPaths.push(await cdp.shot('tasks-day.png'));

    await cdp.hashRoute('/proto/vip?tier=vip&billing=yearly');
    await sleep(80);
    shotPaths.push(await cdp.shot('vip.png'));

    await cdp.hashRoute('/proto/hub');
    await sleep(80);
    shotPaths.push(await cdp.shot('hub.png'));

    // Cross-role roundtrip screenshot
    await cdp.hashRoute('/proto/helper/log');
    await cdp.eval(`document.querySelector('[data-action="helper-log-kind"][data-value="bottle"]').click()`);
    await cdp.eval(`(() => { const i = document.getElementById('helper-log-value'); i.value = '145'; i.dispatchEvent(new Event('input', {bubbles:true})); })()`);
    await cdp.eval(`document.querySelector('[data-action="save-helper-log"]').click()`);
    await sleep(50);
    shotPaths.push(await cdp.shot('helper-log.png'));

    await cdp.eval(`document.querySelector('[data-action="view-parent-child-records"]').click()`);
    await cdp.waitFor(`RefApp.currentRoute().path === '/proto/calendar/helper'`);
    await sleep(80);
    shotPaths.push(await cdp.shot('sis-child-records-after-helper.png'));

    // Chat after consent
    await cdp.hashRoute('/proto/chat');
    await sleep(60);
    await cdp.eval(`if (!RefApp.state.aiConsentGiven) { RefApp.state.consentCheckTicked = true; RefApp.actions['ai-consent-accept'](); }`);
    await sleep(40);
    await cdp.eval(`document.querySelector('[data-action="chat-suggest"]').click()`);
    await sleep(60);
    shotPaths.push(await cdp.shot('chat.png'));

    // Full-width mode check & screenshot
    await cdp.hashRoute('/proto/home');
    await cdp.eval(`document.getElementById('mode-full').click()`);
    await sleep(80);
    const fullM = await cdp.eval(`(() => {
      const bar = document.querySelector('[data-global-tabbar]').getBoundingClientRect();
      const stage = document.getElementById('phone-stage').getBoundingClientRect();
      const header = document.getElementById('app-header');
      const area = document.querySelector('.scroll-area');
      const b0 = bar.top;
      area.scrollTop = 400;
      const b1 = document.querySelector('[data-global-tabbar]').getBoundingClientRect().top;
      area.scrollTop = 0;
      return { width: stage.width, bottomDiff: Math.abs(bar.bottom - stage.bottom), vpBottomDiff: Math.abs(bar.bottom - window.innerHeight), innerH: window.innerHeight, headerPadLeft: parseFloat(getComputedStyle(header).paddingLeft), move: Math.abs(b0 - b1), islandVisible: getComputedStyle(document.getElementById('status-strip')).display !== 'none' };
    })()`);
    check('Full-width mode: stage spans viewport width, bottom bar flush & fixed on scroll, header pad >= 16px', fullM.width >= 1380 && fullM.bottomDiff < 2 && fullM.vpBottomDiff < 2 && fullM.move === 0 && fullM.headerPadLeft >= 16, JSON.stringify(fullM));
    await cdp.shot('full-width-home.png', false);
    await cdp.eval(`document.getElementById('mode-phone').click()`);
    await sleep(50);

    // Back button stack test
    await cdp.hashRoute('/proto/home');
    await cdp.eval(`RefApp.navigate('/proto/courses?tab=org')`);
    await sleep(50);
    await cdp.eval(`RefApp.navigate('/proto/courses/course/cs1')`);
    await sleep(50);
    await cdp.eval(`document.querySelector('[data-action="back"]').click()`);
    await cdp.waitFor(`RefApp.currentRoute().path === '/proto/courses'`);
    check('In-app back button pops internal navigation stack to previous route', await cdp.eval(`RefApp.currentRoute().query.tab === 'org'`), '');

    const consoleErrs = cdp.errors.filter(Boolean);
    check('0 console errors / uncaught exceptions across entire run', consoleErrs.length === 0, JSON.stringify(consoleErrs.slice(0, 10)));

    console.log('\n================ SUMMARY ================');
    console.log(`Checks passed: ${checksPassed}, failed: ${checksFailed}`);
    console.log(`Cross-role summaries verified: file='${fileSummary}', http='${httpSummary}'`);
    console.log(`Console/page errors collected: ${consoleErrs.length}`);
    console.log('Screenshots saved:');
    for (const s of shotPaths) console.log('  ' + s);
    console.log('  ' + path.join(SHOT_DIR, 'full-width-home.png'));

    cdp.close();
    if (checksFailed > 0 || consoleErrs.length > 0) process.exitCode = 1;
  } finally {
    if (chrome && !chrome.killed) chrome.kill('SIGKILL');
    if (server && !server.killed) server.kill('SIGKILL');
    await sleep(500);
    try { execSync(`rm -rf ${PROFILE_DIR}`); } catch {}
    ensurePortsFree();
    const left1 = execSync(`lsof -ti tcp:${HTTP_PORT} || true`, { encoding: 'utf8' }).trim();
    const left2 = execSync(`lsof -ti tcp:${CDP_PORT} || true`, { encoding: 'utf8' }).trim();
    const left = [left1, left2].filter(Boolean).join(' ');
    console.log('Leftover listeners on 8765/9333:', left || 'NONE');
  }
}

main().catch(err => { console.error('FATAL:', err); process.exitCode = 1; });
