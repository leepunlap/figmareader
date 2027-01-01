window.RefApp = window.RefApp || {};
(function (R) {
  const V = R.Views;

  const ROUTES = [
    ['/proto/hub', V.hub],
    ['/proto/home', V.home],
    ['/proto/search', V.search],
    ['/proto/notifications', V.notifications],
    ['/proto/sign-in', V.signIn],
    ['/proto/account/area', V.accountArea],
    ['/proto/me/partner', V.partner],

    ['/proto/courses/compare', V.courseCompare],
    ['/proto/courses/course/:id/enroll', V.enroll],
    ['/proto/courses/course/:id', V.courseDetail],
    ['/proto/courses/org/:id', V.orgDetail],
    ['/proto/courses', V.courses],

    ['/proto/play/activities', V.playActivities],
    ['/proto/play/:id/enroll', V.enroll],
    ['/proto/play/:id', V.playDetail],

    ['/proto/matches/mine/certs/:id', V.certDetail],
    ['/proto/matches/mine/certs', V.certsList],
    ['/proto/matches/mine', V.myMatches],
    ['/proto/matches/orders/:id', V.orderDetail],
    ['/proto/matches/:id/enroll', V.enroll],
    ['/proto/matches/:id', V.matchDetail],
    ['/proto/matches', V.matches],

    ['/proto/schools/:id', V.schoolDetail],
    ['/proto/schools', V.schools],

    ['/proto/me/profile', V.meProfile],
    ['/proto/me/settings/notifications', V.notifSettings],
    ['/proto/me/settings/privacy', V.privacySettings],
    ['/proto/me/settings', V.meSettings],
    ['/proto/me/language', V.languageSetting],
    ['/proto/me/favorites', V.favorites],
    ['/proto/home/family-members', V.familyMembers],
    ['/proto/me/family/invite', V.familyInvite],
    ['/proto/invite/records', V.referralRecords],
    ['/proto/invite', V.referral],
    ['/proto/me/documents', V.documents],
    ['/proto/me/children/:id', V.childDetail],
    ['/proto/me/children', V.childrenList],
    ['/proto/me/child', V.childForm],
    ['/proto/me/family-report', V.familyReport],
    ['/proto/me/contact', V.contact],
    ['/proto/me/about', V.about],
    ['/proto/me', V.me],

    ['/proto/wishes', V.wishes],
    ['/proto/vip', V.vip],
    ['/proto/stars/records', V.starRecords],
    ['/proto/stars/shop/:id', V.starProductDetail],
    ['/proto/stars/shop', V.starShop],
    ['/proto/stars', V.stars],
    ['/proto/ai-tools/rewards', V.rewards],
    ['/proto/ai-tools/bank', V.bank],
    ['/proto/ai-tools', V.aiTools],

    ['/proto/tasks/mine', V.tasksMine],
    ['/proto/tasks/:id/days/:day/done', V.taskDayDone],
    ['/proto/tasks/:id/days/:day', V.taskDay],
    ['/proto/tasks/:id/days', V.taskDaysList],
    ['/proto/tasks/:id', V.taskPackDetail],
    ['/proto/tasks', V.tasksMarket],

    ['/proto/chat/pick', V.chatPick],
    ['/proto/chat', V.chat],

    ['/proto/calendar/helper', V.calendarHelper],
    ['/proto/calendar', V.calendar],

    ['/proto/parenting/pregnancy', V.pregnancy],
    ['/proto/parenting/vomit', V.vomit],
    ['/proto/parenting/baby-log', V.babyLog],
    ['/proto/parenting/timeline', V.timeline],
    ['/proto/parenting/pregcal', V.parentSimple],
    ['/proto/parenting/prep', V.parentSimple],
    ['/proto/parenting/milestones', V.parentSimple],
    ['/proto/parenting/kicks', V.parentSimple],
    ['/proto/parenting/todo', V.parentSimple],
    ['/proto/parenting/notices', V.parentSimple],
    ['/proto/parenting/vaccines', V.parentSimple],
    ['/proto/parenting/mum-log', V.parentSimple],
    ['/proto/parenting/food', V.parentSimple],
    ['/proto/parenting', V.parentingHub],

    ['/proto/helper/log', V.helperLog],
    ['/proto/helper/leave', V.helperLeave],
    ['/proto/helper/family', V.helperFamily],
    ['/proto/helper', V.helperHome],
    ['/proto/nanny', V.nanny],
    ['/proto/grandparent', V.grandparent],
    ['/proto/driver', V.driver],
    ['/proto/staff', V.staff],

    ['/proto/expert-directory', V.infoModule],
    ['/proto/experts', V.infoModule],
    ['/proto/test', V.infoModule],
    ['/proto/employment', V.infoModule],
    ['/proto/travel', V.infoModule],
    ['/proto/admissions', V.infoModule],
    ['/proto/gala', V.infoModule]
  ];

  function compile(pattern) {
    const keys = [];
    const rx = pattern.split('/').map(seg => {
      if (!seg) return '';
      if (seg.startsWith(':')) { keys.push(seg.slice(1)); return '([^/]+)'; }
      return seg.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
    }).join('/');
    return { rx: new RegExp('^' + rx + '$'), keys };
  }
  const COMPILED = ROUTES.map(([p, fn]) => Object.assign({ pattern: p, fn }, compile(p)));

  function matchRoute(path) {
    for (const r of COMPILED) {
      const m = r.rx.exec(path);
      if (m) {
        const params = {};
        r.keys.forEach((k, i) => {
          try { params[k] = decodeURIComponent(m[i + 1]); } catch (e) { params[k] = m[i + 1]; }
        });
        return { fn: r.fn, params, pattern: r.pattern };
      }
    }
    return null;
  }
  R.matchRoute = matchRoute;
  R.registeredPatterns = ROUTES.map(r => r[0]);

  function setPreviewMode(mode) {
    R.state.previewMode = mode === 'full' ? 'full' : 'phone';
    document.body.classList.toggle('full-width', R.state.previewMode === 'full');
    const mp = document.getElementById('mode-phone');
    const mf = document.getElementById('mode-full');
    if (mp && mf) { mp.classList.toggle('active', R.state.previewMode === 'phone'); mf.classList.toggle('active', R.state.previewMode === 'full'); }
  }
  R.setPreviewMode = setPreviewMode;

  let currentPattern = null;

  R.renderApp = function (opts) {
    opts = opts || {};
    const st = R.state;
    const route = st.route;
    const area = document.getElementById('scroll-area');
    const headerEl = document.getElementById('app-header');
    const bottomEl = document.getElementById('bottom-region');
    const prevScroll = area.scrollTop;

    const m = matchRoute(route.path);
    currentPattern = m ? m.pattern : null;
    route.params = m ? m.params : {};

    let desc;
    if (m) {
      desc = m.fn(route, route.params) || {};
    } else {
      desc = {
        html: '<div class="page-pad stack"><div class="card stack" style="text-align:center;"><div class="fs-20 fw-700">搵唔到呢個頁面</div><p class="fs-13 muted">' + R.esc(route.path) + '</p><a href="#/proto/home" class="btn btn-primary btn-block">返回首頁</a><a href="#/proto/hub" class="btn btn-outline btn-block">開啟目錄</a></div></div>',
        headerHtml: R.header({ title: '頁面未找到', fallback: '/proto/home' })
      };
    }

    if (desc.hideHeader) {
      headerEl.style.display = 'none';
      headerEl.innerHTML = '';
    } else {
      headerEl.style.display = '';
      headerEl.className = 'app-header' + (desc.headerClass ? ' ' + desc.headerClass : '');
      headerEl.innerHTML = desc.headerHtml || R.header({ title: '', fallback: '/proto/home' });
    }

    area.className = 'scroll-area' + (desc.warm ? ' warm' : '');
    area.dataset.routeMatched = m ? 'true' : 'false';
    area.innerHTML = desc.html;

    if (desc.bottomHtml != null) {
      bottomEl.innerHTML = desc.bottomHtml;
      bottomEl.setAttribute('data-bottom-kind', 'own');
    } else if (R.shouldShowGlobalTabBar(route.path)) {
      bottomEl.innerHTML = R.renderGlobalTabBar(route.path);
      bottomEl.setAttribute('data-bottom-kind', 'global-tabbar');
    } else {
      bottomEl.innerHTML = '';
      bottomEl.setAttribute('data-bottom-kind', 'none');
    }

    if (opts.keepScroll) area.scrollTop = prevScroll;
    else if (desc.noScrollResetOnMount && prevScroll > 0) area.scrollTop = prevScroll;
    else area.scrollTop = 0;

    document.documentElement.lang = st.lang === 'en' ? 'en' : 'zh-HK';
  };

  R.handleRouteChange = function (source) {
    const raw = window.location.hash ? window.location.hash.slice(1) : '/proto/home';
    const route = R.parseRoute(raw || '/proto/home');
    const prevPath = R.state.route && R.state.route.path;
    if (source === 'external') {
      const prevFull = R.state.route.fullPath;
      if (prevFull && prevFull !== route.fullPath && !R.state.navStack.includes(prevFull)) {
        R.state.navStack.push(prevFull);
      }
    }
    R.state.expectHash = null;
    R.state.route = route;

    if (R.state.ui && (R.state.ui.sheet || R.state.ui.dialog)) {
      if (!R.state.keepOverlayOnRoute) R.closeOverlay();
    }

    const keepScroll = source === 'internal' && prevPath === route.path;
    R.renderApp({ keepScroll });

    if (route.path === '/proto/chat' && !R.state.aiConsentGiven) {
      R.openSheet('aiConsent');
    }
    if (route.query.sheet === 'month' && route.path === '/proto/calendar') {
      R.openSheet('monthPicker');
    }
  };

  window.addEventListener('hashchange', () => {
    const expected = R.state.expectHash;
    if (expected && window.location.hash === expected) {
      R.handleRouteChange('internal');
    } else {
      R.handleRouteChange('external');
    }
  });

  document.addEventListener('click', ev => {
    const disabledBtn = ev.target.closest('[disabled]');
    if (disabledBtn && (disabledBtn.tagName === 'BUTTON' || disabledBtn.classList.contains('btn') || disabledBtn.classList.contains('chip'))) return;

    const pm = ev.target.closest('[data-preview-mode]');
    if (pm) { setPreviewMode(pm.dataset.previewMode); return; }

    const actionEl = ev.target.closest('[data-action]');
    if (actionEl) {
      const name = actionEl.dataset.action;
      const fn = R.actions[name];
      if (fn) {
        if (actionEl.tagName !== 'A') ev.preventDefault();
        fn(actionEl, ev);
        return;
      }
    }

    const goEl = ev.target.closest('[data-go]');
    if (goEl && !goEl.disabled) {
      ev.preventDefault();
      R.navigate(goEl.dataset.go);
      return;
    }

    const a = ev.target.closest('a[href^="#/"]');
    if (a) {
      ev.preventDefault();
      R.navigate(a.getAttribute('href').slice(1));
    }
  });

  document.addEventListener('input', ev => {
    const el = ev.target;
    if (!el) return;
    if (el.dataset.input && R.inputHandlers[el.dataset.input]) {
      R.inputHandlers[el.dataset.input](el.value, el);
    }
    if (el.dataset.vomitField && R.state.vomitForm) {
      R.state.vomitForm[el.dataset.vomitField] = el.value;
    }
    if (el.dataset.sheetField) R.state.sheetForm[el.dataset.sheetField] = el.value;
    if (el.dataset.sheetFieldLive === 'bankAmount') R.state.bankForm.amount = Number(el.value) || 0;
  });

  document.addEventListener('change', ev => {
    const el = ev.target;
    if (!el) return;
    if (el.dataset.actionChange === 'wish-building-toggle') {
      R.state.wishShowBuildingDemo = el.checked;
      R.renderApp({ keepScroll: true });
    } else if (el.dataset.actionChange === 'star-null-toggle') {
      R.state.starBalanceNullDemo = el.checked;
      R.renderApp({ keepScroll: true });
    }
    if (el.dataset.sheetField) R.state.sheetForm[el.dataset.sheetField] = el.value;
    if (el.dataset.vomitField && R.state.vomitForm) R.state.vomitForm[el.dataset.vomitField] = el.value;
  });

  document.addEventListener('keydown', ev => {
    if (ev.key === 'Escape' && (R.state.ui.sheet || R.state.ui.dialog)) {
      ev.preventDefault();
      R.closeOverlay();
    } else if (ev.key === 'Enter' && ev.target && ev.target.id === 'chat-input') {
      ev.preventDefault();
      R.actions['chat-send']();
    } else if (ev.key === 'Enter' && ev.target && ev.target.id === 'holiday-msg-input') {
      ev.preventDefault();
      R.actions['send-holiday-msg']();
    }
  });

  /* Swipe support on Home module grid */
  (function () {
    let startX = 0, startY = 0;
    document.addEventListener('touchstart', ev => {
      if (ev.target.closest && ev.target.closest('#module-grid')) {
        startX = ev.touches[0].clientX; startY = ev.touches[0].clientY;
      }
    }, { passive: true });
    document.addEventListener('touchend', ev => {
      if (!startX || !(ev.target.closest && ev.target.closest('#module-grid'))) return;
      const dx = ev.changedTouches[0].clientX - startX;
      const dy = ev.changedTouches[0].clientY - startY;
      startX = 0;
      if (Math.abs(dx) > 45 && Math.abs(dx) > Math.abs(dy)) {
        R.state.homeModulePage = dx < 0 ? 2 : 1;
        R.renderApp({ keepScroll: true });
      }
    }, { passive: true });
  })();

  function boot() {
    if (!window.location.hash || window.location.hash === '#') {
      window.location.hash = '#/proto/home';
    }
    R.state.route = R.parseRoute(window.location.hash.slice(1));
    R.renderApp();
    if (R.state.route.path === '/proto/chat' && !R.state.aiConsentGiven) R.openSheet('aiConsent');
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();
})(window.RefApp);
