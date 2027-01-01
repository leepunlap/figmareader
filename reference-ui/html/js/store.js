window.RefApp = window.RefApp || {};
(function (R) {
  const F = window.FAKE_DATA;
  const clone = obj => JSON.parse(JSON.stringify(obj));
  R.clone = clone;

  let seqCounter = 100;
  R.nextSeq = () => ++seqCounter;

  const D = {
    collecting: R.STATUS_META.collecting,
    planned: R.STATUS_META.planned,
    building: R.STATUS_META.building,
    live: R.STATUS_META.live
  };

  function buildInitialState() {
    return {
      route: { path: '/proto/home', fullPath: '/proto/home', query: {}, params: {} },
      navStack: [],
      expectHash: null,
      role: 'parent',
      lang: 'zh-HK',
      userTier: 'free',
      userName: F.user.name,
      loggedIn: true,
      childrenList: clone(F.children),
      userProfileName: F.user.name,
      profileSavedNote: '',
      wishesList: clone(F.wishes).map((w, i) => Object.assign({}, w, { createdSeq: F.wishes.length - i, by: '匿名' })),
      votedIds: new Set(),
      frozenOrder: null,
      wishTab: 'form',
      wishFilter: 'all',
      wishSort: 'top',
      wishMonthMode: 'month',
      wishShowBuildingDemo: true,
      wishDraft: { kind: 'new_feature', title: '', detail: '', named: false },
      wishError: '',
      wishThanks: null,
      taskProgress: 0,
      taskReactions: {},
      taskSupportOpen: {},
      taskFilterAge: 'all',
      taskFilterStatus: 'all',
      babyLogs: clone(F.babyLogs),
      lastAddedLogId: null,
      lastAddedLogSummary: '',
      orders: clone(F.orders),
      certificates: clone(F.certificates),
      starBalance: F.starWallet.balance,
      starBalanceNullDemo: false,
      starLedger: clone(F.starLedger),
      starCheckedIn: false,
      starShopFilter: 'all',
      lastRedeemedProductId: null,
      rewardBalances: clone(F.rewardBalances),
      rewardTasks: clone(F.rewardTasks).map(t => Object.assign({}, t, { pendingConfirm: false })),
      bankEntries: clone(F.bankEntries),
      documents: clone(F.documents),
      favorites: ['cs1', 'cs3', 'ac1'],
      favFilter: 'all',
      familyProfilePct: 60,
      profileAreaSteps: { address: false, schooling: false, interests: false, schedule: false },
      notifPrefs: { activity: true, weekly: true, quiet: false },
      privacyToggles: { shareStage: true, analytics: false, personalAds: false },
      deletePending: false,
      deleteRequestedAt: '',
      exportPreview: '',
      familyInviteLink: '',
      copiedReferral: false,
      aiConsentGiven: false,
      advisorId: F.advisors[0].id,
      chatMessages: [],
      chatVotes: {},
      enrollDraft: null,
      sessionParticipants: clone(F.children).map(c => ({ id: c.id, name: c.name })),
      calendarEvents: clone(F.calendarEvents),
      calendarDay: 1,
      calendarMonthOffset: 0,
      sisJoined: false,
      sisWeekOffset: 0,
      sisWeekday: 5,
      sisTab: 'schedule',
      sisChildId: 'c3',
      sisDayOffset: 0,
      sisHolidayMessages: [
        { from: 'Siti', text: '姐媽，我 1月7日 到 1月13日 想放假返印尼探屋企人。', me: false },
        { from: '你', text: '好呀，我哋安排到，已經同意咗喇。', me: true }
      ],
      sisHolidayAdjustments: [],
      chores: [
        { id: 'ch1', title: '執好客廳玩具', done: true },
        { id: 'ch2', title: '洗小朋友餐盒同水樽', done: false },
        { id: 'ch3', title: '摺好晾乾嘅衫', done: false },
        { id: 'ch4', title: '抺乾淨飯檯同BB櫈', done: false }
      ],
      parentingStage: 'baby',
      vomitLogs: [
        { id: 'v1', dayOffset: 0, timeLabel: '14:20', note: '午餐後', level: '中等' },
        { id: 'v2', dayOffset: 0, timeLabel: '08:30', note: '早餐前', level: '輕微' },
        { id: 'v3', dayOffset: -1, timeLabel: '09:10', note: '早餐後', level: '中等' },
        { id: 'v4', dayOffset: -1, timeLabel: '16:40', note: '下午茶後', level: '輕微' },
        { id: 'v5', dayOffset: -2, timeLabel: '08:50', note: '早餐後', level: '嚴重' },
        { id: 'v6', dayOffset: -3, timeLabel: '13:10', note: '午餐後', level: '中等' },
        { id: 'v7', dayOffset: -3, timeLabel: '19:00', note: '晚餐後', level: '輕微' },
        { id: 'v8', dayOffset: -4, timeLabel: '09:30', note: '早餐後', level: '中等' },
        { id: 'v9', dayOffset: -5, timeLabel: '14:40', note: '午後', level: '輕微' },
        { id: 'v10', dayOffset: -6, timeLabel: '10:05', note: '朝早', level: '輕微' }
      ],
      vomitSelectedDay: 0,
      timeline: [
        { id: 'tl1', title: '晴晴出生喇', ageLabel: '出世當日', dateLabel: '2026/08/13', note: '第一次抱你喺懷裏，手仔好細。' },
        { id: 'tl2', title: '第一次笑', ageLabel: '2個月', dateLabel: '2026/10/18', note: '同你講早安嗰陣，你甜甜哋笑咗一下。' }
      ],
      simpleStore: {},
      kickCount: 0,
      mumLogs: [],
      helperPlanDone: {},
      helperRange: 'today',
      driverTrips: [
        { id: 'dr1', title: '早上送 Ethan 返學校', time: '08:00 – 08:30', route: '屋企 → 跑馬地（示例）', status: '已到達' },
        { id: 'dr2', title: '下午接 Mia 興趣班', time: '16:00 – 16:30', route: '鰂魚涌 → 屋企（示例）', status: '待出發' },
        { id: 'dr3', title: '傍晚接送全家聚餐', time: '18:15 – 19:00', route: '屋企 → 尖沙咀（示例）', status: '待出發' }
      ],
      grandHandoff: {},
      grandChat: [{ from: 'aimee', text: '爺爺你好！有咩想問我，慢慢打就得。' }],
      staffLastResult: null,
      ui: { sheet: null, dialog: null, toasts: [] },
      previewMode: 'phone',
      matchSort: 'default',
      matchHoliday: 'all',
      playFilters: { time: 'all', cat: 'all', custom: 'all', sort: 'default' },
      courseTab: 'org',
      courseDistrict: 'all',
      schoolFilters: { stage: 'all', district: 'all', network: 'all' }
    };
  }

  R.state = buildInitialState();

  /* Pure helpers */
  R.activeFor = function (path) {
    if (path.startsWith('/proto/me') || path.startsWith('/proto/stars') || path.startsWith('/proto/vip')) return 'me';
    if (path.startsWith('/proto/tasks')) return 'task';
    if (path.startsWith('/proto/courses') || path.startsWith('/proto/play') || path.startsWith('/proto/matches') || path.startsWith('/proto/search')) return 'discover';
    if (path.startsWith('/proto/calendar') || path.startsWith('/proto/notifications')) return 'none';
    return 'home';
  };

  R.shouldShowGlobalTabBar = function (path, state) {
    const s = state || R.state;
    const roleObj = F.roles.find(r => r.id === s.role);
    if (!roleObj || !roleObj.isFamilyMode || s.role !== 'parent') return false;
    const exactHidden = ['/proto/sign-in', '/proto/chat'];
    if (exactHidden.includes(path)) return false;
    const prefixHidden = ['/proto/chat/', '/proto/talk', '/proto/helper', '/proto/nanny', '/proto/grandparent', '/proto/driver', '/proto/staff', '/proto/teen', '/proto/invite', '/proto/legal', '/proto/test'];
    if (prefixHidden.some(p => path === p || path.startsWith(p))) return false;
    const segs = path.split('/').filter(Boolean);
    if (segs.some(seg => ['enroll', 'checkout', 'pay', 'done'].includes(seg))) return false;
    return true;
  };

  R.districtLabel = function (d) {
    const map = {
      central_and_western: '中西區', wan_chai: '灣仔區', eastern: '東區', southern: '南區',
      kowloon_city: '九龍城區', yau_tsim_mong: '油尖旺區', kwun_tong: '觀塘區'
    };
    return map[d] || d || '香港';
  };

  R.kindLabel = k => ({ new_feature: '新功能', change: '改善現有功能', all: '全部意見' }[k] || k);
  R.boardKindLabel = k => ({ new_feature: '新增功能', change: '改善現有功能', all: '全部意見' }[k] || k);

  R.getFilteredWishes = function (filter, sort) {
    const st = R.state;
    let list = st.wishesList.filter(w => {
      if (filter === 'all') return true;
      return w.kind === filter;
    });
    if (sort === 'new') {
      list = list.slice().sort((a, b) => (b.createdSeq || 0) - (a.createdSeq || 0));
      return list;
    }
    if (st.frozenOrder && st.frozenOrder.length) {
      const pos = new Map(st.frozenOrder.map((id, idx) => [id, idx]));
      const inFrozen = list.filter(w => pos.has(w.id)).sort((a, b) => pos.get(a.id) - pos.get(b.id));
      const newItems = list.filter(w => !pos.has(w.id)).sort((a, b) => b.votes - a.votes || (b.createdSeq || 0) - (a.createdSeq || 0));
      return newItems.concat(inFrozen);
    }
    return list.slice().sort((a, b) => b.votes - a.votes || (b.createdSeq || 0) - (a.createdSeq || 0));
  };

  R.wishOverviewRows = function () {
    const st = R.state;
    const pool = st.wishesList.filter(w => (st.wishMonthMode === 'all' ? true : w.isThisMonth !== false) && (st.wishShowBuildingDemo || w.status !== 'building'));
    const keys = ['collecting', 'planned', 'building', 'live'];
    return keys.map(k => ({
      status: k,
      label: D[k].label,
      cls: D[k].cls,
      count: pool.filter(w => w.status === k).length
    })).filter(r => r.status !== 'building' || r.count > 0);
  };

  R.getRewardBalance = function (childId) {
    const row = R.state.rewardBalances.find(r => r.childId === childId);
    return row ? row.stars : 0;
  };
  R.addRewardStars = function (childId, delta) {
    let row = R.state.rewardBalances.find(r => r.childId === childId);
    if (!row) { row = { childId, stars: 0 }; R.state.rewardBalances.push(row); }
    row.stars = Math.max(0, row.stars + delta);
    return row.stars;
  };
  R.getBankBalance = function (childId) {
    return R.state.bankEntries
      .filter(e => e.childId === childId && e.confirmed !== false)
      .reduce((sum, e) => sum + (e.kind === 'in' ? Number(e.amountHkd) : -Number(e.amountHkd)), 0);
  };

  /* Router */
  R.parseRoute = function (raw) {
    let s = (raw || '').replace(/^#/, '');
    if (!s.startsWith('/')) s = '/' + s;
    const qIdx = s.indexOf('?');
    let path = qIdx >= 0 ? s.slice(0, qIdx) : s;
    const qs = qIdx >= 0 ? s.slice(qIdx + 1) : '';
    path = path.replace(/\/+$/, '') || '/proto/home';
    const query = {};
    if (qs) {
      const sp = new URLSearchParams(qs);
      sp.forEach((v, k) => { query[k] = v; });
    }
    return { path, fullPath: path + (Object.keys(query).length ? '?' + new URLSearchParams(query).toString() : ''), query, params: {} };
  };

  R.currentRoute = function () { return R.state.route; };

  R.navigate = function (to, opts) {
    opts = opts || {};
    const target = R.parseRoute(to);
    const cur = R.state.route;
    if (!opts.fromBack && !opts.replace && cur && cur.fullPath !== target.fullPath) {
      R.state.navStack.push(cur.fullPath);
      if (R.state.navStack.length > 60) R.state.navStack.shift();
    }
    if (opts.replace) R.state.navStack.pop();
    const hash = '#' + target.fullPath;
    if (window.location.hash === hash) {
      R.state.expectHash = null;
      if (R.handleRouteChange) R.handleRouteChange(opts.replace || opts.fromBack ? 'internal' : 'same');
    } else {
      R.state.expectHash = hash;
      window.location.hash = hash;
    }
  };

  R.goBack = function (fallback) {
    let target = null;
    while (R.state.navStack.length && !target) {
      const cand = R.state.navStack.pop();
      if (cand !== R.state.route.fullPath) target = cand;
    }
    if (!target) target = fallback || '/proto/home';
    R.navigate(target, { fromBack: true });
  };

  /* Domain actions */
  R.toast = function (msg) {
    const id = R.nextSeq();
    R.state.ui.toasts.push({ id, msg });
    renderToasts();
    setTimeout(() => {
      R.state.ui.toasts = R.state.ui.toasts.filter(t => t.id !== id);
      renderToasts();
    }, 2400);
  };

  function renderToasts() {
    const root = document.getElementById('toast-root');
    if (!root) return;
    root.innerHTML = R.state.ui.toasts.map(t => '<div class="toast" role="status">' + R.esc(t.msg) + '</div>').join('');
  }

  R.openSheet = function (type, data) {
    R.state.ui.sheet = { type, data: data || {} };
    R.state.sheetForm = Object.assign({}, (data && data.form) || {});
    if (R.renderOverlay) R.renderOverlay();
  };
  R.openDialog = function (type, data) {
    R.state.ui.dialog = { type, data: data || {} };
    if (R.renderOverlay) R.renderOverlay();
  };
  R.closeOverlay = function () {
    R.state.ui.sheet = null;
    R.state.ui.dialog = null;
    R.state.sheetForm = {};
    if (R.renderOverlay) R.renderOverlay();
  };

  R.switchRole = function (roleId) {
    const role = F.roles.find(r => r.id === roleId) || F.roles[0];
    R.state.role = role.id;
    R.state.lang = role.defaultLang || 'zh-HK';
    R.closeOverlay();
    R.navigate(role.homeRoute, { replace: true });
  };

  R.setLang = function (lang) {
    R.state.lang = lang;
    if (R.renderApp) R.renderApp();
  };

  R.voteWish = function (id) {
    const st = R.state;
    const w = st.wishesList.find(x => x.id === id);
    if (!w) return;
    if (!st.frozenOrder) {
      st.frozenOrder = R.getFilteredWishes(st.wishFilter, st.wishSort).map(x => x.id);
    }
    w.votes += 1;
    st.votedIds.add(id);
  };

  R.submitWish = function () {
    const st = R.state;
    const d = st.wishDraft;
    const title = (d.title || '').trim();
    const detail = (d.detail || '').trim();
    if (title.length < 2) { st.wishError = '請最少寫 2 個字'; return false; }
    const pii = /(\+?852[- ]?)?[569]\d{7}|@[a-z0-9.-]+\.[a-z]{2,}|https?:\/\/|www\./i;
    if (pii.test(title) || pii.test(detail)) {
      st.wishError = '請刪去電話、電郵、網址或身份證號碼，因為所有用戶都會看到。';
      return false;
    }
    const seq = R.nextSeq();
    const item = {
      id: 'w-user-' + seq,
      kind: d.kind || 'new_feature',
      title,
      detail,
      status: 'collecting',
      votes: 0,
      eta: '',
      isThisMonth: true,
      createdSeq: seq,
      by: d.named ? st.userProfileName : '匿名'
    };
    st.wishesList.unshift(item);
    st.wishThanks = { title, message: '「' + title + '」已經放上榜，大家可以投票。' };
    st.wishDraft = { kind: 'new_feature', title: '', detail: '', named: false };
    st.wishError = '';
    st.wishTab = 'board';
    st.wishFilter = 'all';
    return true;
  };

  R.addBabyLog = function (opts) {
    const entry = {
      id: 'bl-user-' + R.nextSeq(),
      childId: opts.childId,
      kind: opts.kind,
      dayOffset: opts.dayOffset == null ? 0 : opts.dayOffset,
      timeLabel: opts.timeLabel || nowHHMM(),
      summary: opts.summary,
      byLabel: opts.byLabel || '姐姐 Siti'
    };
    R.state.babyLogs.unshift(entry);
    R.state.lastAddedLogId = entry.id;
    R.state.lastAddedLogSummary = entry.summary;
    return entry;
  };

  function nowHHMM() {
    const d = new Date();
    return String(d.getHours()).padStart(2, '0') + ':' + String(d.getMinutes()).padStart(2, '0');
  }
  R.nowHHMM = nowHHMM;

  R.resetData = function () {
    const mode = R.state.previewMode;
    R.state = buildInitialState();
    R.state.previewMode = mode;
    R.closeOverlay();
    const tr = document.getElementById('toast-root'); if (tr) tr.innerHTML = '';
    R.navigate('/proto/home', { replace: true });
    if (R.handleRouteChange) R.handleRouteChange('reset');
    R.toast('已重置所有示範資料');
  };

  R.completeDay = function (dayNum) {
    const n = Number(dayNum);
    if (n > R.state.taskProgress && n <= 7) R.state.taskProgress = n;
  };

  R.createOrder = function (payload) {
    const id = 'ord-user-' + R.nextSeq();
    const last4 = String(1000 + Math.floor(Math.random() * 8999));
    const ord = Object.assign({
      id, voucherState: 'unused', qty: 1, dateLabel: '2027/01/16 10:30', venue: '上環文娛中心', amountHkd: 0, codeLast4: last4
    }, payload, { id });
    R.state.orders.unshift(ord);
    return ord;
  };
})(window.RefApp);
