window.RefApp = window.RefApp || {};
(function (R) {
  R.esc = function (s) {
    return String(s == null ? '' : s)
      .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;').replace(/'/g, '&#39;');
  };

  R.actions = {};
  R.inputHandlers = {};
  R.sheetRenderers = {};
  R.dialogRenderers = {};

  const ICONS = {
    home: '<path d="M3 10.5 12 3l9 7.5"/><path d="M5 9.5V20h14V9.5"/><path d="M10 20v-6h4v6"/>',
    compass: '<circle cx="12" cy="12" r="9"/><path d="m15.5 8.5-2 5-5 2 2-5z"/>',
    box: '<path d="M4 7.5 12 3l8 4.5v9L12 21l-8-4.5z"/><path d="M4 7.5 12 12l8-4.5M12 12v9"/>',
    smile: '<circle cx="12" cy="12" r="9"/><path d="M8.5 14.5c1 1.3 2.2 2 3.5 2s2.5-.7 3.5-2"/><circle cx="9" cy="10" r=".6" fill="currentColor"/><circle cx="15" cy="10" r=".6" fill="currentColor"/>',
    back: '<path d="m14.5 5-7 7 7 7"/>',
    chevron: '<path d="m9 5 7 7-7 7"/>',
    down: '<path d="m6 9 6 6 6-6"/>',
    search: '<circle cx="10.5" cy="10.5" r="6.5"/><path d="m16 16 4.5 4.5"/>',
    bell: '<path d="M6 16V11a6 6 0 0 1 12 0v5l1.5 2H4.5z"/><path d="M10 20a2.2 2.2 0 0 0 4 0"/>',
    plus: '<path d="M12 5v14M5 12h14"/>',
    close: '<path d="m6 6 12 12M18 6 6 18"/>',
    calendar: '<rect x="4" y="5" width="16" height="15" rx="3"/><path d="M8 3v4M16 3v4M4 10h16"/>',
    star: '<path d="m12 3 2.7 5.5 6 .9-4.3 4.2 1 6-5.4-2.8L6.6 19.6l1-6L3.3 9.4l6-.9z"/>',
    heart: '<path d="M12 20s-7.5-4.5-7.5-10A4.3 4.3 0 0 1 12 7.4 4.3 4.3 0 0 1 19.5 10c0 5.5-7.5 10-7.5 10z"/>',
    ticket: '<path d="M4 7h16v3a2 2 0 0 0 0 4v3H4v-3a2 2 0 0 0 0-4z"/><path d="M12 7v10" stroke-dasharray="2 2"/>',
    settings: '<circle cx="12" cy="12" r="3.2"/><path d="M12 3v3M12 18v3M3 12h3M18 12h3M5.6 5.6l2.1 2.1M16.3 16.3l2.1 2.1M18.4 5.6l-2.1 2.1M7.7 16.3l-2.1 2.1"/>',
    users: '<circle cx="9" cy="8" r="3.2"/><path d="M3.5 19c.5-3.2 2.5-5 5.5-5s5 1.8 5.5 5"/><circle cx="17" cy="9" r="2.4"/><path d="M16 14.2c2.4.2 3.9 1.6 4.3 4.3"/>',
    file: '<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v5h4M9 13h6M9 17h4"/>',
    gift: '<rect x="4" y="10" width="16" height="10" rx="2"/><path d="M3 7h18v3H3zM12 7v13M12 7c-3 0-4.5-4-1.5-4 1.5 0 1.5 4 1.5 4zm0 0c3 0 4.5-4 1.5-4-1.5 0-1.5 4-1.5 4z"/>',
    msg: '<path d="M4 5h16v11H8l-4 4z"/>',
    check: '<path d="m5 12 4.5 4.5L19 7"/>',
    info: '<circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/>',
    send: '<path d="M4 12 20 4l-4 16-4-6z"/><path d="M12 14 20 4"/>',
    up: '<path d="M7 10v10H4V10zM7 10l4-6c2 0 2.5 1.5 2 4h5a2 2 0 0 1 2 2.4l-1.3 7A2 2 0 0 1 17 20H7"/>',
    downvote: '<path d="M7 14V4H4v10zM7 14l4 6c2 0 2.5-1.5 2-4h5a2 2 0 0 0 2-2.4l-1.3-7A2 2 0 0 0 17 4H7"/>',
    clock: '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    globe: '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3.5 3 14.5 0 18-3-3.5-3-14.5 0-18z"/>',
    shield: '<path d="M12 3 4.5 6v6c0 4.5 3 7.5 7.5 9 4.5-1.5 7.5-4.5 7.5-9V6z"/>',
    logout: '<path d="M14 4H5v16h9M16 8l4 4-4 4M10 12h10"/>',
    edit: '<path d="M4 20h4L19 9l-4-4L4 16z"/>',
    trash: '<path d="M4 7h16M9 7V4h6v3M6 7l1 13h10l1-13"/>',
    sparkles: '<path d="m12 3 1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8zM19 16l.8 2.2L22 19l-2.2.8L19 22l-.8-2.2L16 19l2.2-.8z"/>',
    baby: '<circle cx="12" cy="13" r="8"/><path d="M12 5c0-2 2-2.5 2.5-1.5"/><circle cx="9.5" cy="12.5" r=".7" fill="currentColor"/><circle cx="14.5" cy="12.5" r=".7" fill="currentColor"/><path d="M10 16c1.2.8 2.8.8 4 0"/>',
    trophy: '<path d="M8 4h8v5a4 4 0 0 1-8 0zM8 5H5v2a3 3 0 0 0 3 3M16 5h3v2a3 3 0 0 1-3 3M12 13v5M8 20h8"/>',
    school: '<path d="m3 9 9-5 9 5-9 5z"/><path d="M7 11.5V17c3 2 7 2 10 0v-5.5"/>',
    pin: '<path d="M12 21s-6-5.5-6-11a6 6 0 0 1 12 0c0 5.5-6 11-6 11z"/><circle cx="12" cy="10" r="2.2"/>',
    drop: '<path d="M12 3c4 5 6 7.5 6 10.5a6 6 0 0 1-12 0C6 10.5 8 8 12 3z"/>',
    moon: '<path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/>',
    pill: '<rect x="3" y="8" width="18" height="8" rx="4" transform="rotate(-30 12 12)"/><path d="m11 9 3 6"/>',
    chart: '<path d="M4 20h16M6 16v-4M12 16V6M18 16v-8"/>',
    layers: '<path d="m12 3 9 5-9 5-9-5z"/><path d="m3 12 9 5 9-5M3 16l9 5 9-5"/>',
    qr: '<rect x="4" y="4" width="6" height="6"/><rect x="14" y="4" width="6" height="6"/><rect x="4" y="14" width="6" height="6"/><path d="M14 14h2v2h-2zM18 14h2v6h-6v-2"/>'
  };

  R.icon = function (name, cls) {
    const body = ICONS[name] || ICONS.info;
    return '<svg class="' + (cls || '') + '" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + body + '</svg>';
  };

  R.goLink = function (route, label, cls, extraAttrs) {
    return '<a href="#' + R.esc(route) + '" class="' + (cls || '') + '" ' + (extraAttrs || '') + '>' + label + '</a>';
  };

  R.backBtn = function (fallback) {
    return '<button type="button" class="icon-btn" data-action="back" data-fallback="' + R.esc(fallback || '/proto/home') + '" aria-label="' + R.t('nav.back') + '">' + R.icon('back') + '</button>';
  };

  R.header = function (opts) {
    opts = opts || {};
    const titleCls = 'header-title' + (opts.band ? '' : ' dark');
    const left = (opts.back !== false ? R.backBtn(opts.fallback) : '') +
      '<div class="header-left-inner"><h1 class="' + titleCls + '" id="header-title">' + R.esc(opts.title || '') + '</h1>' +
      (opts.sub ? '<div class="header-sub" style="color:' + (opts.band ? 'inherit' : 'var(--text-secondary)') + '">' + R.esc(opts.sub) + '</div>' : '') + '</div>';
    const right = '<div class="header-right">' + (opts.rightHtml || '') +
      (opts.noHub ? '' : '<a href="#/proto/hub" class="pill-link">' + R.t('nav.directory') + '</a>') + '</div>';
    return '<div class="header-left">' + left + '</div>' + right;
  };

  R.renderGlobalTabBar = function (path) {
    const active = R.activeFor(path);
    const tabs = window.FAKE_DATA.tabs;
    const slot = (t, key) => {
      const isActive = key === active;
      const label = t.key === 'home' ? R.t('tab.home') : t.key === 'discover' ? R.t('tab.discover') : t.key === 'task' ? R.t('tab.task') : R.t('tab.me');
      return '<a href="#' + t.route + '" class="tab-slot' + (isActive ? ' active' : '') + '" data-tab-key="' + t.key + '">' +
        R.icon(t.iconSymbol) + '<span>' + R.esc(label) + '</span></a>';
    };
    const homeT = tabs.find(t => t.key === 'home');
    const discT = tabs.find(t => t.key === 'discover');
    const taskT = tabs.find(t => t.key === 'task');
    const meT = tabs.find(t => t.key === 'me');
    return '<nav class="tabbar-wrap" data-global-tabbar="true" aria-label="Global TabBar">' +
      '<div class="tabbar-white"></div>' +
      '<div class="tabbar-row">' +
      slot(homeT, 'home') + slot(discT, 'discover') +
      '<div class="tab-spacer" aria-hidden="true"></div>' +
      slot(taskT, 'task') + slot(meT, 'me') +
      '</div>' +
      '<a href="#/proto/chat/pick" class="tab-mascot" data-tab-key="eee" aria-label="Aimeee 顧問">' +
      '<img src="assets/eee_fab.png" alt="eee 吉祥物"></a>' +
      '<div class="home-indicator"></div>' +
      '</nav>';
  };

  R.detailFooter = function (innerHtml, cls) {
    return '<div class="detail-footer ' + (cls || '') + '" data-detail-footer="true">' + innerHtml + '<div class="home-indicator"></div></div>';
  };

  R.chip = function (label, selected, action, value, extraAttrs) {
    return '<button type="button" class="chip' + (selected ? ' selected' : '') + '" data-action="' + R.esc(action) + '" data-value="' + R.esc(value) + '" ' + (extraAttrs || '') + '>' + label + '</button>';
  };

  R.seg = function (items, activeKey, actionName, extraCls) {
    return '<div class="seg ' + (extraCls || '') + '" role="tablist">' + items.map(it =>
      '<button type="button" role="tab" aria-selected="' + (it.key === activeKey) + '" class="seg-item' + (it.key === activeKey ? ' active' : '') + '" data-action="' + R.esc(actionName) + '" data-value="' + R.esc(it.key) + '"' + (it.attrs || '') + '>' + it.label + '</button>'
    ).join('') + '</div>';
  };

  R.emptyCard = function (title, desc, actionHtml) {
    return '<div class="card soft" style="text-align:center; padding: var(--s24) var(--s16); background: var(--page-bg-warm);">' +
      '<img src="assets/eee_fab.png" alt="eee" style="width:72px;height:72px;object-fit:contain;margin:0 auto var(--s12);">' +
      '<div class="fs-16 fw-700">' + R.esc(title) + '</div>' +
      (desc ? '<p class="fs-13 muted lh" style="margin-top:var(--s8);">' + R.esc(desc) + '</p>' : '') +
      (actionHtml ? '<div style="margin-top:var(--s16);">' + actionHtml + '</div>' : '') + '</div>';
  };

  R.courseCard = function (c) {
    return '<a href="#/proto/courses/course/' + R.esc(c.id) + '" class="course-card">' +
      '<div class="course-art">' + R.esc(c.category || '課程') + '</div>' +
      '<div class="course-body">' +
      '<div class="fs-14 fw-700 lh" style="min-height:42px;">' + R.esc(c.title) + '</div>' +
      '<div class="fs-12 muted">' + R.esc(c.orgName) + '</div>' +
      '<div class="fs-12 muted">' + R.esc(R.districtLabel(c.district)) + ' · ' + R.esc(c.tag || '') + '</div>' +
      '<div class="fs-16 fw-700 ink-accent">HK$' + c.priceHkd + ' <span class="fs-12 muted">/ ' + c.lessonCount + '節</span></div>' +
      '</div></a>';
  };

  R.activityCard = function (a) {
    return '<a href="#/proto/play/' + R.esc(a.id) + '" class="card" style="display:block;">' +
      '<div class="row-between"><span class="badge peach">' + R.esc(a.category) + '</span><span class="fs-12 muted">' + R.esc(a.ageLabel) + '</span></div>' +
      '<div class="fs-16 fw-700 lh" style="margin-top:var(--s8);">' + R.esc(a.title) + '</div>' +
      '<div class="fs-13 muted" style="margin-top:var(--s8);">' + R.esc(a.dateRangeLabel) + '</div>' +
      '<div class="fs-12 muted">' + R.esc(a.location) + ' · ' + R.esc(R.districtLabel(a.district)) + '</div>' +
      '<div class="fs-12 ink-accent fw-600" style="margin-top:var(--s4);">' + R.esc(a.deadlineLabel) + '</div>' +
      '<div class="row-between" style="margin-top:var(--s8);">' +
      '<span class="fs-18 fw-700">HK$' + a.priceHkd + '</span>' +
      '<span class="badge ' + (a.isRegisterable !== false ? 'green' : 'gray') + '">' + (a.isRegisterable !== false ? '接受報名' : '暫停報名') + '</span></div></a>';
  };

  R.sheetShell = function (title, bodyHtml, hideCloseText) {
    return '<div class="scrim" data-action="close-overlay"></div>' +
      '<div class="sheet" role="dialog" aria-modal="true" aria-label="' + R.esc(title) + '">' +
      '<div class="sheet-head"><h3 class="sheet-title">' + R.esc(title) + '</h3>' +
      '<button type="button" class="text-btn" data-action="close-overlay">' + (hideCloseText || R.t('nav.close')) + '</button></div>' +
      '<div class="sheet-body">' + bodyHtml + '</div></div>';
  };

  R.dialogShell = function (title, bodyHtml, actionsHtml) {
    return '<div class="scrim" data-action="close-overlay"></div>' +
      '<div class="dialog-wrap" style="pointer-events:none;"><div class="dialog" style="pointer-events:auto;" role="dialog" aria-modal="true">' +
      '<h3 class="fs-18 fw-700">' + R.esc(title) + '</h3>' +
      '<div class="fs-14 lh muted">' + bodyHtml + '</div>' +
      '<div class="row" style="justify-content:flex-end; margin-top:var(--s8); flex-wrap:wrap;">' + actionsHtml + '</div>' +
      '</div></div>';
  };

  R.renderOverlay = function () {
    const root = document.getElementById('overlay-root');
    if (!root) return;
    const ui = R.state.ui;
    if (ui.sheet) {
      const fn = R.sheetRenderers[ui.sheet.type];
      root.className = 'overlay-root active';
      root.innerHTML = fn ? fn(ui.sheet.data) : R.sheetShell('示範', '<p>本地示範視窗</p>');
    } else if (ui.dialog) {
      const fn = R.dialogRenderers[ui.dialog.type];
      root.className = 'overlay-root active';
      root.innerHTML = fn ? fn(ui.dialog.data) : R.dialogShell('提示', '', '');
    } else {
      root.className = 'overlay-root';
      root.innerHTML = '';
    }
  };

  R.actions['back'] = el => R.goBack(el.dataset.fallback || '/proto/home');
  R.actions['close-overlay'] = () => R.closeOverlay();

  R.qrHtml = function (seedStr, state) {
    const seed = String(seedStr || '4821').split('').reduce((a, c) => (a * 31 + c.charCodeAt(0)) >>> 0, 7);
    let cells = '';
    for (let r = 0; r < 11; r++) {
      for (let c = 0; c < 11; c++) {
        const inFinder = (r < 3 && c < 3) || (r < 3 && c > 7) || (r > 7 && c < 3);
        const ring = (r === 0 || r === 2 || c === 0 || c === 2) || (r === 0 || r === 2 || c === 8 || c === 10) || (r === 8 || r === 10 || c === 0 || c === 2);
        const on = inFinder ? ring : (((seed >> ((r * 11 + c) % 24)) ^ (r * 7 + c * 13)) % 3 !== 0);
        cells += '<span class="qr-cell' + (on ? '' : ' off') + '"></span>';
      }
    }
    const cls = state === 'used' || state === 'expired' ? ' expired' : '';
    const stamp = state === 'used' ? '<div class="qr-stamp"><span>已核銷</span></div>' : state === 'expired' ? '<div class="qr-stamp"><span>已過期</span></div>' : '';
    return '<div class="qr-box' + cls + '"><div class="qr-grid">' + cells + '</div>' + stamp + '</div>';
  };

  /* Shared simple form sheet field helper */
  R.fieldInput = function (label, inputKey, placeholder, type, value) {
    return '<label class="field-label">' + R.esc(label) + '</label>' +
      '<input class="input" type="' + (type || 'text') + '" placeholder="' + R.esc(placeholder || '') + '" value="' + R.esc(value != null ? value : (R.state.sheetForm[inputKey] || '')) + '" data-sheet-field="' + R.esc(inputKey) + '">';
  };
})(window.RefApp);
