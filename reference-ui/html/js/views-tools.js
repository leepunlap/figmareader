window.RefApp = window.RefApp || {};
(function (R) {
  const V = R.Views = R.Views || {};
  const F = window.FAKE_DATA;
  const esc = s => R.esc(s);

  /* ===================== WISHES 2-mode hub ===================== */
  function wishDonutSvg(rows) {
    const total = rows.reduce((s, r) => s + r.count, 0);
    const C = 2 * Math.PI * 59;
    let startCum = 0;
    const circles = rows.map(r => {
      if (r.count <= 0 || total <= 0) return '';
      const frac = r.count / total;
      const len = Math.max(0, frac * C - (r.count === total ? 0 : 4));
      const offset = -(startCum / total) * C;
      startCum += r.count;
      return '<circle class="donut-circle ring ' + r.cls + '" cx="67" cy="67" r="59" stroke-width="16" fill="none" stroke-dasharray="' + len.toFixed(2) + ' ' + C.toFixed(2) + '" stroke-dashoffset="' + offset.toFixed(2) + '"></circle>';
    }).join('');
    return '<div class="donut-wrap" data-wish-segments="' + rows.filter(r => r.count > 0).length + '">' +
      '<svg class="donut-svg" viewBox="0 0 134 134" role="img" aria-label="本月意見概況圓環圖">' +
      '<circle class="donut-circle donut-track" cx="67" cy="67" r="59" stroke-width="16" fill="none"></circle>' + circles +
      '</svg>' +
      '<div class="donut-center"><span class="donut-num">' + total + '</span><span class="donut-unit">則意見</span></div></div>';
  }

  function wishOverviewHtml() {
    const st = R.state;
    const rows = R.wishOverviewRows();
    return '<div class="card" style="padding:14px; box-shadow:var(--shadow-wishes); border-color:var(--hairline-cool);">' +
      '<div class="row-between"><span class="fs-13 fw-600" style="font-weight:500;">本月意見概況 ・ 示範資料</span>' +
      '<button type="button" class="chip' + (st.wishMonthMode === 'month' ? ' selected' : '') + '" style="min-height:28px;padding:2px 10px;font-size:var(--fs-11);" data-action="wish-month-toggle">' + (st.wishMonthMode === 'month' ? '只計本月' : '全部月份') + '</button></div>' +
      '<div class="row" style="gap:14px; margin-top:var(--s12); align-items:center;">' +
        wishDonutSvg(rows) +
        '<ul class="legend-list">' + rows.map(r =>
          '<li class="legend-row ' + r.cls + '"><span class="legend-dot"></span><span>' + r.label + '</span><span class="legend-count">' + r.count + ' 則</span></li>'
        ).join('') + '</ul>' +
      '</div>' +
      '<label class="row" style="margin-top:var(--s12);gap:var(--s8);cursor:pointer;"><input type="checkbox" ' + (st.wishShowBuildingDemo ? 'checked' : '') + ' data-action-change="wish-building-toggle"> <span class="fs-12 muted">顯示決定做示範（剔走後 0 則自動收起藍色段）</span></label>' +
    '</div>';
  }

  function wishBoardContentHtml() {
    const st = R.state;
    const filter = st.wishFilter || 'all';
    const sort = st.wishSort || 'top';
    const list = R.getFilteredWishes(filter, sort);
    const headingMap = { all: '意見列表', new_feature: '新增功能意見', change: '改善現有功能意見' };
    const fixedW = { all: '90px', new_feature: '98px', change: '130px' };

    return wishOverviewHtml() +
      '<div class="wish-filter-row">' +
        [['all', '全部意見'], ['new_feature', '新增功能'], ['change', '改善現有功能']].map(([k, l]) =>
          '<button type="button" class="chip' + (filter === k ? ' selected' : '') + '" style="width:' + fixedW[k] + ';flex:0 0 auto;" data-action="wish-filter" data-value="' + k + '">' + l + '</button>'
        ).join('') +
      '</div>' +
      '<div class="row-between" style="margin-top:var(--s16);">' +
        '<h3 class="fs-16 fw-700">' + headingMap[filter] + '</h3>' +
        '<div class="row" style="gap:var(--s16);">' +
          '<button type="button" class="fs-13" style="font-weight:500;color:' + (sort === 'new' ? 'var(--sort-active)' : 'var(--ink)') + '" data-action="wish-sort" data-value="new">最新</button>' +
          '<button type="button" class="fs-13" style="font-weight:' + (sort === 'top' ? '700' : '500') + ';color:' + (sort === 'top' ? 'var(--sort-active)' : 'var(--ink)') + '" data-action="wish-sort" data-value="top">最多支持</button>' +
        '</div>' +
      '</div>' +
      (st.wishThanks ?
        '<div class="thanks-card" style="margin-top:var(--s12);">' +
          '<div class="fs-18 fw-700">多謝你的意見！</div>' +
          '<p class="fs-14 lh" style="margin-top:var(--s4);">' + esc(st.wishThanks.message) + '</p>' +
          '<button type="button" class="btn btn-outline btn-sm" style="margin-top:var(--s12);color:var(--accent-text);font-weight:600;" data-action="wish-repost">再提一個意見</button>' +
        '</div>' : '') +
      '<div class="wish-board-box" style="margin-top:var(--s12);">' +
        (list.length ? list.map(w => {
          const meta = R.STATUS_META[w.status] || R.STATUS_META.collecting;
          const voted = st.votedIds.has(w.id);
          return '<article class="wish-row" data-wish-row="' + w.id + '">' +
            '<div style="flex:1;min-width:0;">' +
              '<div class="fs-14 lh" style="font-weight:500;line-height:22px;"><span class="fw-600">' + esc(w.title) + '</span> <span class="badge st ' + meta.cls + '" style="vertical-align:1px;margin-left:2px;">' + meta.label + '</span></div>' +
              (w.detail ? '<p class="fs-12 lh" style="color:var(--detail-muted);margin-top:4px;">' + esc(w.detail) + '</p>' : '') +
              (w.eta && w.status !== 'live' ? '<div class="fs-12 fw-600" style="color:var(--orange-ink);margin-top:4px;">預計推出：' + esc(w.eta) + '</div>' : (w.eta && w.status === 'live' ? '<div class="fs-12 fw-600" style="color:var(--orange-ink);margin-top:4px;">' + esc(w.eta) + '</div>' : '')) +
            '</div>' +
            '<button type="button" class="vote-btn' + (voted ? ' voted' : '') + '" data-action="vote-wish" data-value="' + w.id + '" aria-label="支持 ' + esc(w.title) + '">' +
              '<span class="v1">' + (voted ? '✓ 已支持' : '＋ 支持') + '</span><span class="v2">' + w.votes + ' 票</span></button>' +
          '</article>';
        }).join('') : '<div class="fs-14 muted" style="padding:var(--s24) 0;text-align:center;">仲未有人提意見</div>') +
      '</div>' +
      '<button type="button" class="btn btn-primary btn-block" style="margin-top:var(--s16);" data-action="wish-tab" data-value="form">＋ 提出新意見</button>';
  }

  function wishFormHtml() {
    const st = R.state;
    const d = st.wishDraft;
    const kind = d.kind || 'new_feature';
    const titleHint = kind === 'new_feature' ? '例如：想加個儲蓄目標功能' : '例如：日曆可以分顏色';
    return '<div class="stack">' +
      '<img src="assets/wishes_hero.png" alt="改善意見插畫" style="width:100%;height:148px;object-fit:cover;object-position:center 22%;border-radius:var(--r20);">' +
      '<div class="card stack" style="background:var(--page-bg-warm);border-color:var(--hairline-cool);">' +
        '<div><h2 class="fs-20 fw-700">一齊令 Aimeee 更好</h2><p class="fs-14 muted lh" style="margin-top:4px;">想 Aimeee 加啲咩、改啲咩？同我哋講吖。</p></div>' +

        '<div><div class="field-label" style="margin-top:0;">意見類別</div>' +
          '<div class="choice-grid">' + [['new_feature', '新功能'], ['change', '改善現有功能']].map(([k, l]) =>
            '<button type="button" class="choice-btn' + (kind === k ? ' selected' : '') + '" data-action="wish-kind" data-value="' + k + '">' + (kind === k ? '✓ ' : '') + l + '</button>').join('') + '</div></div>' +

        '<div><label class="field-label" for="wish-title-input">你嘅意見（必填）</label>' +
          '<input id="wish-title-input" class="input" style="border-radius:var(--r-pill);height:46px;" maxlength="60" placeholder="' + titleHint + '" value="' + esc(d.title) + '" data-input="wishDraftTitle">' +
          (st.wishError ? '<div class="error-text" data-wish-error="true">' + esc(st.wishError) + '</div>' : '') + '</div>' +

        '<div><label class="field-label" for="wish-detail-input">補充說明（選填）</label>' +
          '<textarea id="wish-detail-input" class="textarea" style="height:75px;" maxlength="500" placeholder="你會喺咩情況用到？想點樣用？" data-input="wishDraftDetail">' + esc(d.detail) + '</textarea>' +
          ((d.detail || '').length > 400 ? '<div class="fs-12 muted" style="text-align:right;">' + d.detail.length + '/500</div>' : '') + '</div>' +

        '<div class="privacy-box">你嘅意見會公開，其他用戶都睇到。<br>請勿填寫電話、電郵或其他個人資料。</div>' +

        '<div><div class="field-label" style="margin-top:0;">公開顯示名稱</div>' +
          '<div class="choice-grid">' +
            '<button type="button" class="choice-btn' + (!d.named ? ' selected' : '') + '" data-action="wish-name-mode" data-value="anon">' + (!d.named ? '✓ ' : '') + '匿名</button>' +
            '<button type="button" class="choice-btn' + (d.named ? ' selected' : '') + '" data-action="wish-name-mode" data-value="named">' + (d.named ? '✓ ' : '') + '顯示用戶名稱</button>' +
          '</div>' +
          (d.named ? '<div class="fs-12 muted" style="margin-top:var(--s8);">所有用戶都會看到「' + esc(st.userProfileName) + '」這個名稱。</div>' : '') + '</div>' +

        '<button type="button" class="btn btn-primary btn-block" data-action="submit-wish">提交意見&nbsp;&nbsp;→</button>' +
        '<button type="button" class="text-btn" style="align-self:center;color:var(--picked-ink);font-weight:700;" data-action="wish-tab" data-value="board">睇吓大家嘅意見 ›</button>' +
      '</div>' +
    '</div>';
  }

  V.wishes = function (route) {
    const st = R.state;
    if (route.query.tab === 'board' || route.query.tab === 'form') st.wishTab = route.query.tab;
    const tab = st.wishTab || 'form';
    const html = '<div style="background:var(--page-bg-warm);min-height:100%;">' +
      '<div class="wishes-band-card">' +
        '<div class="wishes-band-top">' +
          '<div class="row" style="gap:var(--s8);"><button type="button" class="icon-btn plain" style="color:var(--white);border-color:rgba(255,255,255,0.4);" data-action="back" data-fallback="/proto/home" aria-label="返回">' + R.icon('back') + '</button>' +
          '<h2 class="fs-20 fw-700" id="header-title">改善意見</h2></div>' +
          '<a href="#/proto/hub" class="pill-link">目錄</a>' +
        '</div>' +
        '<div class="wishes-mode-pills">' +
          '<button type="button" class="wishes-mode-pill' + (tab === 'form' ? ' active' : '') + '" style="width:88px;justify-content:center;" data-action="wish-tab" data-value="form" data-wish-tab-btn="form">提意見</button>' +
          '<button type="button" class="wishes-mode-pill' + (tab === 'board' ? ' active' : '') + '" style="width:116px;justify-content:center;" data-action="wish-tab" data-value="board" data-wish-tab-btn="board">大家的意見</button>' +
        '</div>' +
      '</div>' +
      '<div class="wishes-sheet">' +
        '<div id="wish-panel-form" class="' + (tab === 'form' ? '' : 'hidden') + '">' + wishFormHtml() + '</div>' +
        '<div id="wish-panel-board" class="' + (tab === 'board' ? '' : 'hidden') + '">' + (tab === 'board' ? wishBoardContentHtml() : '') + '</div>' +
      '</div>' +
    '</div>';
    const headerHtml = '<div class="header-left"><h1 class="header-title dark" id="header-title">改善意見</h1></div>' +
      '<div class="header-right"><a href="#/proto/hub" class="pill-link">目錄</a></div>';
    return { html, headerHtml, hideHeader: true, warm: true };
  };

  function refreshBoardDom() {
    const box = document.getElementById('wish-panel-board');
    if (box && !box.classList.contains('hidden')) box.innerHTML = wishBoardContentHtml();
  }
  R.actions['wish-tab'] = function (el) {
    const t = el.dataset.value;
    R.state.wishTab = t;
    document.querySelectorAll('[data-wish-tab-btn]').forEach(b => b.classList.toggle('active', b.dataset.wishTabBtn === t));
    const fp = document.getElementById('wish-panel-form');
    const bp = document.getElementById('wish-panel-board');
    if (fp && bp) {
      fp.classList.toggle('hidden', t !== 'form');
      bp.classList.toggle('hidden', t !== 'board');
      if (t === 'board') bp.innerHTML = wishBoardContentHtml();
      if (t === 'form' && fp.innerHTML.trim() === '') fp.innerHTML = wishFormHtml();
      return;
    }
    R.renderApp({ keepScroll: true });
  };
  R.inputHandlers.wishDraftTitle = v => { R.state.wishDraft.title = v; if (R.state.wishError && v.trim().length >= 2) R.state.wishError = ''; };
  R.inputHandlers.wishDraftDetail = v => { R.state.wishDraft.detail = v; };
  R.actions['wish-kind'] = el => { R.state.wishDraft.kind = el.dataset.value; R.renderApp({ keepScroll: true }); };
  R.actions['wish-name-mode'] = el => { R.state.wishDraft.named = el.dataset.value === 'named'; R.renderApp({ keepScroll: true }); };
  R.actions['wish-filter'] = el => { R.state.wishFilter = el.dataset.value; R.state.frozenOrder = null; refreshBoardDom(); };
  R.actions['wish-sort'] = el => { R.state.wishSort = el.dataset.value; R.state.frozenOrder = null; refreshBoardDom(); };
  R.actions['wish-month-toggle'] = () => { R.state.wishMonthMode = R.state.wishMonthMode === 'month' ? 'all' : 'month'; refreshBoardDom(); };
  R.actions['vote-wish'] = el => { R.voteWish(el.dataset.value); refreshBoardDom(); };
  R.actions['submit-wish'] = () => {
    const ok = R.submitWish();
    if (!ok) {
      R.renderApp({ keepScroll: true });
      return;
    }
    R.navigate('/proto/wishes?tab=board', { replace: true });
    R.toast('多謝你嘅意見，已經放咗上榜！');
  };
  R.actions['wish-repost'] = () => {
    R.state.wishThanks = null;
    R.state.wishTab = 'form';
    R.renderApp({ keepScroll: true });
  };

  /* ===================== VIP ===================== */
  V.vip = function (route) {
    const st = R.state;
    if (['vip', 'svip', 'ssvip'].includes(route.query.tier)) st.vipTier = route.query.tier;
    if (['monthly', 'yearly'].includes(route.query.billing)) st.vipBilling = route.query.billing;
    const tier = st.vipTier || 'vip';
    const billing = st.vipBilling || 'monthly';
    const plan = F.membershipPlans.find(p => p.tier === tier && p.billing === billing) || F.membershipPlans[0];
    const active = st.userTier === tier;
    const quotaFor = t => (F.membershipPlans.find(p => p.tier === t) || {}).dailyAiQuotaLabel || '';

    const html = '<div class="page-pad stack">' +
      (st.userTier !== 'free' ? '<div class="joined-strip">目前方案：' + R.tierLabel(st.userTier) + '（示範已開通）<a href="#/proto/me" class="text-btn" style="margin-left:8px;">去「我的」睇 ›</a></div>' : '') +
      R.seg([{ key: 'vip', label: 'VIP' }, { key: 'svip', label: 'SVIP' }, { key: 'ssvip', label: 'SSVIP' }], tier, 'vip-tier', 'small') +
      '<div class="grid-2">' +
        [['monthly', '月費'], ['yearly', '年費']].map(([k, l]) => {
          const p = F.membershipPlans.find(x => x.tier === tier && x.billing === k);
          return '<button type="button" class="card' + (billing === k ? ' selected' : '') + '" style="text-align:center;border:1.5px solid ' + (billing === k ? 'var(--chip-selected-border)' : 'var(--chip-plain-border)') + ';background:' + (billing === k ? 'var(--chip-selected-bg)' : 'var(--surface-card)') + ';" data-action="vip-billing" data-value="' + k + '">' +
            '<div class="fs-14 fw-700">' + l + '</div><div class="fs-13 ink-accent fw-600" style="margin-top:4px;">HK$' + p.priceHkd + '</div></button>';
        }).join('') +
      '</div>' +
      (plan.hasBonusGiftStrip ? '<div class="card soft row" style="gap:8px;background:var(--amber-soft);border-color:var(--warm-border);padding:10px 14px;"><span style="width:20px;height:20px;color:var(--amber-ink);display:inline-flex;">' + R.icon('gift') + '</span><span class="fs-13 fw-700" style="color:var(--amber-ink);">限時贈送：開通即送親子禮物包（示範）</span></div>' : '') +
      '<div class="card r24 stack" style="border-color:var(--chip-selected-border);">' +
        '<div class="row-between"><span class="fs-20 fw-700">' + plan.tierLabel + ' ' + (billing === 'monthly' ? '月費計劃' : '年費計劃') + '</span>' + (active ? '<span class="badge green">已開通</span>' : '') + '</div>' +
        '<div class="row" style="align-items:baseline;gap:var(--s8);"><span class="fs-30 fw-700 ink-accent">HK$' + plan.priceHkd + '</span><span class="strike">HK$' + plan.originalPriceHkd + '</span><span class="fs-13 muted">/ ' + (billing === 'monthly' ? '月' : '年') + '</span></div>' +
        '<div class="fs-13 muted">折合每月 HK$' + plan.monthlyEquivHkd + ' · 每日 AI 提問額度：' + plan.dailyAiQuotaLabel + '</div>' +
        '<button type="button" class="btn btn-primary btn-lg btn-block" data-action="vip-open-sheet" data-value="' + tier + '">' + (active ? '已開通此方案 · 查看' : '立即開通 · HK$' + plan.priceHkd) + '</button>' +
      '</div>' +
      '<div class="grid-2">' +
        '<div class="card stack" style="padding:var(--s12);"><div class="badge peach">AI 陪傾</div><div class="fs-14 fw-700">每日 AI 提問額度</div><p class="fs-12 muted lh">每日可問 ' + plan.dailyAiQuotaLabel + ' 次，由顧問團隊陪你拆解教養疑難。</p></div>' +
        '<div class="card stack" style="padding:var(--s12);"><div class="badge lavender">家庭權益</div><div class="fs-14 fw-700">專屬任務與報告</div><p class="fs-12 muted lh">解鎖進階任務包建議同家庭成長觀察卡（示範）。</p></div>' +
      '</div>' +
      '<div class="card stack"><div class="fs-18 fw-700">4 大權益對照</div>' +
        '<table class="info-table" style="table-layout:fixed;"><thead><tr><th class="fs-12">權益項目</th><th class="fs-13">VIP</th><th class="fs-13">SVIP</th><th class="fs-13">SSVIP</th></tr></thead><tbody>' +
          '<tr><td class="fs-12 muted">AI 提問次數</td><td class="fs-13">' + quotaFor('vip') + '</td><td class="fs-13">' + quotaFor('svip') + '</td><td class="fs-13">' + quotaFor('ssvip') + '</td></tr>' +
          '<tr><td class="fs-12 muted">精選任務包</td><td class="fs-13">基礎 3 個</td><td class="fs-13">進階全部</td><td class="fs-13">全部＋優先新包</td></tr>' +
          '<tr><td class="fs-12 muted">家庭成員上限</td><td class="fs-13">3 位</td><td class="fs-13">5 位</td><td class="fs-13">8 位</td></tr>' +
          '<tr><td class="fs-12 muted">專家直播回放</td><td class="fs-13">—</td><td class="fs-13">每月 2 場</td><td class="fs-13">全部回放</td></tr>' +
        '</tbody></table>' +
      '</div>' +
    '</div>';
    return { html, headerHtml: R.header({ title: '會員方案', fallback: '/proto/me' }) };
  };
  R.actions['vip-tier'] = el => { R.state.vipTier = el.dataset.value; R.renderApp({ keepScroll: true }); };
  R.actions['vip-billing'] = el => { R.state.vipBilling = el.dataset.value; R.renderApp({ keepScroll: true }); };
  R.actions['vip-open-sheet'] = el => R.openSheet('vipPay', { tier: el.dataset.value });
  R.sheetRenderers.vipPay = data => {
    const tier = data.tier;
    const billing = R.state.vipBilling || 'monthly';
    const plan = F.membershipPlans.find(p => p.tier === tier && p.billing === billing) || F.membershipPlans[0];
    return R.sheetShell('模擬開通會員',
      '<div class="card-peach stack"><div class="fs-18 fw-700">' + plan.tierLabel + ' · HK$' + plan.priceHkd + '</div>' +
      '<p class="fs-13 lh">模擬開通，不會扣款。確認後只會喺呢個原型入面更新你嘅會員層級（目前為 ' + R.tierLabel(R.state.userTier) + '）。</p></div>' +
      '<button type="button" class="btn btn-primary btn-block btn-lg" style="margin-top:var(--s16);" data-action="vip-confirm-pay" data-value="' + tier + '">確認模擬開通</button>');
  };
  R.actions['vip-confirm-pay'] = el => {
    R.state.userTier = el.dataset.value;
    R.closeOverlay();
    R.renderApp({ keepScroll: true });
    R.toast('已成功模擬開通 ' + R.tierLabel(R.state.userTier) + '！');
  };

  /* ===================== Stars 米星 ===================== */
  V.stars = function () {
    const st = R.state;
    const balText = st.starBalanceNullDemo ? '未開始' : String(st.starBalance);
    return {
      html: '<div class="page-pad stack">' +
        '<div class="star-band"><div class="row-between"><div><div class="fs-13">米星錢包</div><div class="fs-13" style="opacity:0.9;margin-top:4px;">簽到、玩任務就可以儲米星換禮物</div></div>' +
        '<a href="#/proto/stars/records" class="pill-link" style="color:var(--ink);">米星明細 ›</a></div></div>' +
        '<div class="star-balance-card" style="margin-top:-28px;">' +
          '<div class="row-between"><span class="fs-13 muted">可用米星</span><span class="badge peach">獨立於獎勵星星</span></div>' +
          '<div class="row-between"><span class="fs-34 fw-700">' + balText + '</span><span class="fs-22" style="color:var(--brand-orange);">★</span></div>' +
          '<label class="row" style="gap:var(--s8);"><input type="checkbox" ' + (st.starBalanceNullDemo ? 'checked' : '') + ' data-action-change="star-null-toggle"><span class="fs-12 muted">模擬未開通(null)餘額</span></label>' +
        '</div>' +
        '<button type="button" class="btn btn-primary btn-block" ' + (st.starCheckedIn ? 'disabled' : '') + ' data-action="star-checkin">' + (st.starCheckedIn ? '今日已簽到 ✓' : '簽到領米星（+10）') + '</button>' +
        '<div class="section-head" style="margin-bottom:0;"><h2 class="section-title">熱門兌換</h2><a href="#/proto/stars/shop" class="text-btn">進入米星商城 ›</a></div>' +
        '<div class="grid-2">' + F.starProducts.slice(0, 6).map(p =>
          '<a href="#/proto/stars/shop/' + p.id + '" class="card" style="display:block;">' +
          '<div style="height:64px;border-radius:var(--r12);background:var(--peach-soft);display:flex;align-items:center;justify-content:center;color:var(--brand-orange);margin-bottom:var(--s8);">' + R.icon('star') + '</div>' +
          '<div class="fs-14 fw-700 lh">' + esc(p.title) + '</div>' +
          '<div class="row-between" style="margin-top:var(--s8);"><span class="fs-13 fw-700 ink-accent">★ ' + p.costStars + '</span><span class="fs-11 muted">' + esc(p.tag) + '</span></div></a>').join('') + '</div>' +
        '<div class="fs-12 muted lh" style="text-align:center;">米星係家長錢包；小朋友嘅任務獎勵星星請去「AI 工具 → 獎勵」查看。</div>' +
      '</div>',
      headerHtml: R.header({ title: '我的米星', fallback: '/proto/me' })
    };
  };
  R.actions['star-null-toggle'] = el => { R.state.starBalanceNullDemo = el.checked; R.renderApp({ keepScroll: true }); };
  R.actions['star-checkin'] = () => {
    if (R.state.starCheckedIn) return;
    R.state.starCheckedIn = true;
    R.state.starBalance += 10;
    R.state.starLedger.unshift({ title: '每日簽到獎勵', delta: 10, dateLabel: '2027/01/01' });
    R.renderApp({ keepScroll: true });
    R.toast('簽到成功，獲得 +10 米星！');
  };

  V.starRecords = function () {
    return {
      html: '<div class="page-pad stack">' +
        '<div class="card row-between"><span class="fs-14 muted">目前米星結餘</span><span class="fs-22 fw-700 ink-accent">' + R.state.starBalance + '</span></div>' +
        '<div class="card menu-list" style="padding:0 var(--s16);">' + R.state.starLedger.map(l =>
          '<div class="menu-row" style="min-height:64px;border-bottom:1px solid var(--hairline-cool);"><div style="flex:1;"><div class="fs-14 fw-600">' + esc(l.title) + '</div><div class="fs-12 muted">' + esc(l.dateLabel) + '</div></div>' +
          '<span class="fs-16 fw-700" style="color:' + (l.delta >= 0 ? 'var(--success-ink)' : 'var(--danger)') + ';">' + (l.delta >= 0 ? '+' : '') + l.delta + '</span></div>').join('') + '</div>' +
      '</div>',
      headerHtml: R.header({ title: '米星明細', fallback: '/proto/stars' })
    };
  };

  V.starShop = function () {
    const f = R.state.starShopFilter || 'all';
    const list = F.starProducts.filter(p => f === 'all' ? true : f === 'available' ? p.stockStatus === 'available' : p.stockStatus !== 'available');
    return {
      html: '<div class="page-pad stack">' +
        '<div class="chip-row">' +
          [['all', '全部'], ['available', '可用'], ['status', '狀態示範']].map(([k, l]) => '<button type="button" class="chip' + (f === k ? ' selected' : '') + '" data-action="star-shop-filter" data-value="' + k + '">' + l + '</button>').join('') +
        '</div>' +
        '<div class="grid-2">' + list.map(p => {
          const stMap = { available: ['可兌換', 'green'], 'out-of-stock': ['已售罄', 'gray'], delisted: ['已下架', 'gray'], 'limit-reached': ['已達上限', 'amber'], 'insufficient-stars': ['米星不足', 'amber'] };
          const [lbl, cls] = stMap[p.stockStatus] || ['查看', 'gray'];
          return '<a href="#/proto/stars/shop/' + p.id + '" class="card" style="display:block;">' +
            '<span class="badge ' + cls + '">' + lbl + '</span><div class="fs-14 fw-700 lh" style="margin-top:var(--s8);">' + esc(p.title) + '</div>' +
            '<div class="fs-12 muted" style="margin-top:4px;">' + esc(p.tag) + '</div>' +
            '<div class="fs-18 fw-700 ink-accent" style="margin-top:var(--s8);">★ ' + p.costStars + '</div></a>';
        }).join('') + '</div>' +
      '</div>',
      headerHtml: R.header({ title: '米星商城', fallback: '/proto/stars' })
    };
  };
  R.actions['star-shop-filter'] = el => { R.state.starShopFilter = el.dataset.value; R.renderApp({ keepScroll: true }); };

  const STOCK_LABELS = {
    available: '立即兌換',
    delisted: '商品已下架',
    'limit-reached': '已達每月兌換上限',
    'insufficient-stars': '米星不足，未能兌換',
    'out-of-stock': '已售罄，補貨中'
  };

  V.starProductDetail = function (route, params) {
    const p = F.starProducts.find(x => x.id === (params.id || route.query.id || route.query.product)) || F.starProducts[0];
    R.state.productStockOverride = R.state.productStockOverride || {};
    const status = route.query.state || R.state.productStockOverride[p.id] || p.stockStatus;
    const bal = R.state.starBalance;
    const isAvail = status === 'available';
    const enough = bal >= p.costStars;
    const redeemed = R.state.lastRedeemedProductId === p.id;
    const btnLabel = isAvail && !enough ? '米星不足（差 ' + (p.costStars - bal) + ' 米星）' : STOCK_LABELS[status];

    return {
      html: '<div class="page-pad stack">' +
        '<div class="card soft" style="background:var(--page-bg-warm);">' +
          '<div class="fs-12 muted" style="margin-bottom:var(--s8);">狀態預覽（切換 stockStatus 檢視同一模板）</div>' +
          '<div class="chip-row">' + Object.keys(STOCK_LABELS).map(k =>
            '<button type="button" class="chip' + (status === k ? ' selected' : '') + '" style="font-size:var(--fs-12);padding:4px 10px;" data-action="product-stock-preview" data-value="' + k + '" data-product="' + p.id + '">' +
            ({ available: '可兌換', delisted: '已下架', 'limit-reached': '已達上限', 'insufficient-stars': '米星不足', 'out-of-stock': '已售罄' }[k]) + '</button>').join('') + '</div>' +
        '</div>' +
        '<div class="card r24 stack" style="text-align:center;">' +
          '<div style="width:88px;height:88px;margin:0 auto;border-radius:var(--r24);background:var(--peach-soft);color:var(--brand-orange);display:flex;align-items:center;justify-content:center;">' + R.icon('star') + '</div>' +
          '<span class="badge peach" style="margin:0 auto;">' + esc(p.tag) + '</span>' +
          '<h2 class="fs-22 fw-700">' + esc(p.title) + '</h2>' +
          '<div class="fs-30 fw-700 ink-accent">★ ' + p.costStars + ' <span class="fs-13 muted" style="font-weight:400;">米星</span></div>' +
          '<div class="fs-12 muted">你目前有 ' + bal + ' 米星</div>' +
        '</div>' +
        (redeemed ? '<div class="joined-strip" data-redeem-success="true">✓ 兌換成功！禮品券已存入「我的活動和比賽」，餘下 ' + R.state.starBalance + ' 米星。<a href="#/proto/stars/records" class="text-btn" style="margin-left:4px;">睇明細 ›</a></div>' : '') +
        (isAvail && enough
          ? '<button type="button" class="btn btn-primary btn-lg btn-block" data-action="star-redeem-open" data-value="' + p.id + '">立即兌換</button>'
          : '<button type="button" class="btn btn-outline btn-lg btn-block" disabled>' + esc(btnLabel) + '</button>') +
        '<div class="grid-2"><a href="#/proto/stars/shop" class="btn btn-outline">返回商城</a><a href="#/proto/stars" class="btn btn-secondary">去賺米星</a></div>' +
      '</div>',
      headerHtml: R.header({ title: '商品詳情', fallback: '/proto/stars/shop' })
    };
  };
  R.actions['product-stock-preview'] = el => {
    R.state.productStockOverride[el.dataset.product] = el.dataset.value;
    R.state.lastRedeemedProductId = null;
    R.renderApp({ keepScroll: true });
  };
  R.actions['star-redeem-open'] = el => R.openSheet('starRedeem', { productId: el.dataset.value });
  R.sheetRenderers.starRedeem = data => {
    const p = F.starProducts.find(x => x.id === data.productId) || F.starProducts[0];
    return R.sheetShell('確認兌換',
      '<div class="fs-16 fw-700">' + esc(p.title) + '</div><p class="fs-14 muted lh" style="margin-top:var(--s8);">確認以 ' + p.costStars + ' 米星兌換？兌換後會喺米星明細扣減。</p>' +
      '<button type="button" class="btn btn-primary btn-block btn-lg" style="margin-top:var(--s20);" data-action="star-redeem-confirm" data-value="' + p.id + '">確認兌換</button>');
  };
  R.actions['star-redeem-confirm'] = el => {
    const p = F.starProducts.find(x => x.id === el.dataset.value);
    if (!p) return;
    if (R.state.starBalance < p.costStars) {
      R.state.productStockOverride[p.id] = 'insufficient-stars';
      R.closeOverlay();
      R.renderApp({ keepScroll: true });
      R.toast('米星唔夠，去簽到儲多啲先！');
      return;
    }
    R.state.starBalance -= p.costStars;
    R.state.starLedger.unshift({ title: '兌換「' + p.title + '」', delta: -p.costStars, dateLabel: '2027/01/01' });
    R.state.lastRedeemedProductId = p.id;
    R.state.productStockOverride[p.id] = 'available';
    R.closeOverlay();
    R.renderApp({ keepScroll: true });
    R.toast('兌換成功！已扣除 ' + p.costStars + ' 米星');
  };

  /* ===================== AI Tools: 2 cards, rewards, bank ===================== */
  V.aiTools = function () {
    return {
      html: '<div style="background:linear-gradient(180deg, var(--tools-band-top), var(--page-bg-warm)); min-height:100%;">' +
        '<div class="page-pad stack-lg" style="padding-top:var(--s8);">' +
          '<div><div class="fs-28 fw-700">AI 工具</div><p class="fs-14 muted lh" style="margin-top:var(--s4);">陪小朋友一齊建立好習慣同金錢觀</p></div>' +
          '<a href="#/proto/ai-tools/rewards" class="tool-big-card" data-ai-tool-card="rewards">' +
            '<div><div class="fs-22 fw-700">獎勵</div><p class="fs-14 muted lh" style="margin-top:var(--s8);">小朋友任務星星與禮物兌換</p><span class="badge peach" style="margin-top:var(--s12);">獨立獎勵星星帳</span></div>' +
            '<img src="assets/reward_card_art.png" alt="獎勵"></a>' +
          '<a href="#/proto/ai-tools/bank" class="tool-big-card" data-ai-tool-card="bank">' +
            '<div><div class="fs-22 fw-700">模擬小銀行</div><p class="fs-14 muted lh" style="margin-top:var(--s8);">零用錢記帳本，學習儲蓄與分配</p><span class="badge green" style="margin-top:var(--s12);">家長確認記帳</span></div>' +
            '<img src="assets/bank_card_art.png" alt="模擬小銀行"></a>' +
          '<div class="privacy-box">三個經濟獨立計算：呢度嘅「獎勵星星」同「小銀行零用錢」，同「我的米星」錢包互不相通。</div>' +
        '</div>' +
      '</div>',
      headerHtml: R.header({ title: '工具', fallback: '/proto/home' })
    };
  };

  V.rewards = function () {
    const st = R.state;
    const childId = st.rewardChildId || 'c1';
    const child = st.childrenList.find(c => c.id === childId) || st.childrenList[0];
    const bal = R.getRewardBalance(child.id);
    const tab = st.rewardTab || 'tasks';
    const tasks = st.rewardTasks.filter(t => t.childId === child.id);
    const lastGift = st.lastGiftExchange && st.lastGiftExchange.childId === child.id ? st.lastGiftExchange : null;

    const body = tab === 'tasks'
      ? '<div class="stack">' +
          '<div class="privacy-box">星星唔會因未完成任務而扣減，小朋友之間唔比較。儲夠星星可以一齊揀禮物！</div>' +
          tasks.map(t => {
            let actionHtml = '';
            if (t.done) actionHtml = '<span class="badge green">已完成 +' + t.stars + '★</span>';
            else if (t.pendingConfirm) actionHtml = '<div class="row" style="gap:6px;"><span class="badge amber">待確認</span><button type="button" class="btn btn-primary btn-sm" data-action="reward-confirm" data-value="' + t.id + '">確認打卡</button></div>';
            else actionHtml = '<div class="row" style="gap:6px;"><button type="button" class="btn btn-outline btn-sm" data-action="reward-mark" data-value="' + t.id + '">打勾</button><button type="button" class="btn btn-secondary btn-sm" data-action="reward-confirm" data-value="' + t.id + '">家長確認</button></div>';
            return '<div class="card row-between"><div><div class="fs-14 fw-700">' + esc(t.title) + '</div><div class="fs-13 ink-accent fw-600">+' + t.stars + ' 粒獎勵星星</div></div>' + actionHtml + '</div>';
          }).join('') +
          '<button type="button" class="btn btn-outline btn-block" data-action="open-sheet" data-sheet="addRewardTask">＋ 新增每日任務</button>' +
        '</div>'
      : '<div class="stack">' +
          (lastGift ? '<div class="joined-strip" data-gift-success="true">✓ 已換領「' + esc(lastGift.title) + '」！' + esc(child.name) + ' 而家仲有 ' + R.getRewardBalance(child.id) + ' 粒獎勵星星。</div>' : '') +
          st.rewardGifts.map(g => '<div class="card row-between"><div><div class="fs-14 fw-700">' + esc(g.title) + '</div><div class="fs-13 ink-accent fw-600">' + g.costStars + ' 粒獎勵星星</div></div>' +
            '<button type="button" class="btn btn-primary btn-sm" data-action="gift-open" data-value="' + g.id + '">兌換</button></div>').join('') +
        '</div>';

    return {
      html: '<div class="page-pad stack">' +
        '<div class="chip-row">' + st.childrenList.map(c => '<button type="button" class="chip' + (c.id === child.id ? ' selected' : '') + '" data-action="reward-child" data-value="' + c.id + '">' + esc(c.name) + '</button>').join('') + '</div>' +
        '<div class="card r24" style="background:linear-gradient(120deg, var(--lavender-soft), var(--surface-card));">' +
          '<div class="row-between"><div><div class="fs-13 muted">' + esc(child.name) + ' 嘅獎勵星星</div><div class="fs-34 fw-700" style="color:var(--purple-ink);">' + bal + ' <span class="fs-18">★</span></div></div><span class="badge lavender">獨立於米星</span></div>' +
        '</div>' +
        '<div class="row-between">' + R.seg([{ key: 'tasks', label: '每日任務' }, { key: 'gifts', label: '禮物兌換' }], tab, 'reward-tab', 'small').replace('class="seg small"', 'class="seg small" style="flex:1;"') + '</div>' +
        body +
      '</div>',
      headerHtml: R.header({ title: '獎勵', fallback: '/proto/ai-tools' })
    };
  };
  R.actions['reward-child'] = el => { R.state.rewardChildId = el.dataset.value; R.state.lastGiftExchange = null; R.renderApp({ keepScroll: true }); };
  R.actions['reward-tab'] = el => { R.state.rewardTab = el.dataset.value; R.renderApp({ keepScroll: true }); };
  R.actions['reward-mark'] = el => {
    const t = R.state.rewardTasks.find(x => x.id === el.dataset.value);
    if (t && !t.done) { t.pendingConfirm = true; R.renderApp({ keepScroll: true }); R.toast('已打勾，等家長確認就會加星星'); }
  };
  R.actions['reward-confirm'] = el => {
    const t = R.state.rewardTasks.find(x => x.id === el.dataset.value);
    if (t && !t.done) {
      t.done = true; t.pendingConfirm = false;
      const nb = R.addRewardStars(t.childId, t.stars);
      R.renderApp({ keepScroll: true });
      R.toast('已加 ' + t.stars + ' 粒星星，而家共有 ' + nb + ' 粒！');
    }
  };
  R.sheetRenderers.addRewardTask = () => R.sheetShell('新增每日任務',
    R.fieldInput('任務名稱', 'newTaskTitle', '例如：自己收好書包') +
    R.fieldInput('完成可獲星星數', 'newTaskStars', '3', 'number') +
    '<button type="button" class="btn btn-primary btn-block" style="margin-top:var(--s16);" data-action="add-reward-task-save">新增任務</button>');
  R.actions['add-reward-task-save'] = () => {
    const title = (R.state.sheetForm.newTaskTitle || '').trim();
    const stars = Math.max(1, Math.min(20, Number(R.state.sheetForm.newTaskStars || 3)));
    if (!title) { R.toast('請輸入任務名稱'); return; }
    R.state.rewardTasks.push({ id: 'rt-' + R.nextSeq(), childId: R.state.rewardChildId || 'c1', title, stars, done: false, pendingConfirm: false });
    R.closeOverlay();
    R.renderApp({ keepScroll: true });
    R.toast('已新增任務');
  };

  R.actions['gift-open'] = el => R.openSheet('giftExchange', { giftId: el.dataset.value });
  R.sheetRenderers.giftExchange = data => {
    const g = F.rewardGifts.find(x => x.id === data.giftId);
    const childId = R.state.rewardChildId || 'c1';
    const child = R.state.childrenList.find(c => c.id === childId);
    const bal = R.getRewardBalance(childId);
    return R.sheetShell('確認換禮物',
      '<p class="fs-16 lh">用 ' + g.costStars + ' 粒獎勵星星換「' + esc(g.title) + '」？</p>' +
      '<div class="card-peach" style="margin-top:var(--s12);"><span class="fs-13">' + esc(child.name) + ' 目前有 ' + bal + ' 粒獎勵星星</span></div>' +
      '<button type="button" class="btn btn-primary btn-block btn-lg" style="margin-top:var(--s16);" data-action="gift-confirm" data-value="' + g.id + '">確認兌換</button>');
  };
  R.actions['gift-confirm'] = el => {
    const g = F.rewardGifts.find(x => x.id === el.dataset.value);
    const childId = R.state.rewardChildId || 'c1';
    const bal = R.getRewardBalance(childId);
    if (bal < g.costStars) {
      R.closeOverlay();
      R.toast('星星唔夠，繼續儲啦！');
      return;
    }
    R.addRewardStars(childId, -g.costStars);
    R.state.lastGiftExchange = { childId, title: g.title, cost: g.costStars };
    R.closeOverlay();
    R.renderApp({ keepScroll: true });
    R.toast('換領成功，小朋友一定好開心！');
  };

  V.bank = function () {
    const st = R.state;
    const childId = st.bankChildId || 'c1';
    const child = st.childrenList.find(c => c.id === childId) || st.childrenList[0];
    const bal = R.getBankBalance(child.id);
    const entries = st.bankEntries.filter(e => e.childId === child.id);
    return {
      html: '<div class="page-pad stack">' +
        '<div class="chip-row">' + st.childrenList.map(c => '<button type="button" class="chip' + (c.id === child.id ? ' selected' : '') + '" data-action="bank-child" data-value="' + c.id + '">' + esc(c.name) + '</button>').join('') + '</div>' +
        '<div class="card r24" style="background:var(--surface-card);">' +
          '<div class="row-between"><span class="fs-13 muted">' + esc(child.name) + ' 嘅零用錢結餘</span><span class="badge peach">HK$</span></div>' +
          '<div class="fs-34 fw-700" style="margin-top:var(--s4);">HK$' + bal + '</div>' +
        '</div>' +
        '<div class="card" style="background:var(--savings-peach);border-color:var(--savings-peach);">' +
          '<div class="row-between"><span class="fs-14 fw-700">儲蓄目標：買單車</span><span class="fs-13 fw-600">40%</span></div>' +
          '<div class="progress-track" style="margin:var(--s12) 0 var(--s8);"><div class="progress-fill" style="width:40%;"></div></div>' +
          '<div class="fs-12 muted">示範儲蓄目標進度（獨立記錄，唔會自動扣入錢）</div>' +
        '</div>' +
        '<div class="grid-2"><button type="button" class="btn btn-primary btn-lg" data-action="bank-open" data-value="in">＋ 入錢</button>' +
          '<button type="button" class="btn btn-outline btn-lg" data-action="bank-open" data-value="out">− 使錢</button></div>' +
        '<div class="fs-12 muted" style="text-align:center;">零用錢記帳本（示範），唔涉及真錢交易</div>' +
        '<div class="section-title fs-18">記帳紀錄</div>' +
        (entries.length ? entries.map(e =>
          '<div class="card row-between" style="padding:12px 14px;"><div><div class="fs-14 fw-600">' + esc(e.note) + '</div><div class="fs-12 muted">' + esc(e.dateLabel) + (e.confirmed ? '' : ' · 待確認') + '</div></div>' +
          '<span class="fs-16 fw-700" style="color:' + (e.kind === 'in' ? 'var(--success-ink)' : 'var(--danger)') + ';">' + (e.kind === 'in' ? '+' : '−') + 'HK$' + e.amountHkd + '</span></div>').join('') :
          R.emptyCard('暫時未有記錄', '撳入錢或使錢開始記低第一筆。')) +
      '</div>',
      headerHtml: R.header({ title: '模擬小銀行', fallback: '/proto/ai-tools' })
    };
  };
  R.actions['bank-child'] = el => { R.state.bankChildId = el.dataset.value; R.renderApp({ keepScroll: true }); };
  R.actions['bank-open'] = el => {
    const kind = el.dataset.value;
    R.state.bankForm = { kind, amount: 20, note: kind === 'in' ? '每週零用錢' : '買文具', confirmed: false };
    R.openSheet('bankEntry', { kind });
  };
  R.sheetRenderers.bankEntry = () => {
    const bf = R.state.bankForm;
    const reasons = bf.kind === 'in' ? ['每週零用錢', '利是錢', '獎勵金'] : ['買文具', '零食', '小玩具'];
    return R.sheetShell(bf.kind === 'in' ? '入錢（記收入）' : '使錢（記支出）',
      '<div class="stack">' +
        '<div><label class="field-label" style="margin-top:0;">金額（HK$）</label>' +
        '<div class="row"><button type="button" class="icon-btn" data-action="bank-amt" data-value="-5">−</button>' +
        '<input class="input" type="number" style="flex:1;text-align:center;" value="' + bf.amount + '" data-sheet-field-live="bankAmount">' +
        '<button type="button" class="icon-btn" data-action="bank-amt" data-value="5">＋</button></div></div>' +
        '<div><div class="field-label">原因分類</div><div class="chip-row">' +
          reasons.map(r => '<button type="button" class="chip' + (bf.note === r ? ' selected' : '') + '" data-action="bank-note" data-value="' + r + '">' + r + '</button>').join('') + '</div></div>' +
        '<button type="button" class="card row-between" style="width:100%;text-align:left;background:var(--peach-soft);" data-action="bank-confirm-toggle">' +
          '<span class="fs-14 fw-700">家長已確認</span>' +
          '<span style="width:22px;height:22px;border-radius:6px;border:2px solid var(--cta-start);background:' + (bf.confirmed ? 'var(--cta-start)' : 'var(--surface-card)') + ';color:var(--white);display:inline-flex;align-items:center;justify-content:center;font-size:var(--fs-12);">' + (bf.confirmed ? '✓' : '') + '</span></button>' +
        '<button type="button" class="btn btn-primary btn-block btn-lg" ' + (!bf.confirmed ? 'disabled' : '') + ' data-action="bank-save">儲存記錄</button>' +
      '</div>');
  };
  R.actions['bank-amt'] = el => {
    R.state.bankForm.amount = Math.max(1, Number(R.state.bankForm.amount || 0) + Number(el.dataset.value));
    R.renderOverlay();
  };
  R.actions['bank-note'] = el => { R.state.bankForm.note = el.dataset.value; R.renderOverlay(); };
  R.actions['bank-confirm-toggle'] = () => { R.state.bankForm.confirmed = !R.state.bankForm.confirmed; R.renderOverlay(); };
  R.inputHandlers['sheet-live-bankAmount'] = v => { if (R.state.bankForm) R.state.bankForm.amount = Math.max(0, Number(v) || 0); };
  R.actions['bank-save'] = () => {
    const bf = R.state.bankForm;
    if (!bf || !bf.confirmed) return;
    const amount = Number(bf.amount);
    const childId = R.state.bankChildId || 'c1';
    if (!amount || amount <= 0) { R.toast('金額要大多過 0 先可以儲存'); return; }
    if (bf.kind === 'out' && amount > R.getBankBalance(childId)) { R.toast('結餘唔夠使，試下入細啲金額'); return; }
    R.state.bankEntries.unshift({ id: 'bk-' + R.nextSeq(), childId, kind: bf.kind, amountHkd: amount, note: bf.note, dateLabel: '2027/01/01', confirmed: true });
    R.closeOverlay();
    R.renderApp({ keepScroll: true });
    R.toast('已記低' + (bf.kind === 'in' ? '入錢' : '使錢') + ' HK$' + amount);
  };

  /* ===================== TASKS ===================== */
  function getTaskDay(n) {
    const days = F.taskPack.days;
    return days.find(d => d.day === Number(n)) || days[0];
  }

  V.tasksMarket = function () {
    const st = R.state;
    const f = st.taskFilterStatus || 'all';
    const prog = st.taskProgress;
    const pack = F.taskPack;
    const showPack = f === 'all' || (f === 'started' && prog > 0 && prog < 7) || (f === 'new' && prog === 0) || (f === 'done' && prog >= 7);
    return {
      html: '<div class="page-pad stack">' +
        '<div class="card r24" style="background:linear-gradient(120deg, var(--lavender-soft), var(--page-bg-warm));border-color:var(--task-track);">' +
          '<div class="fs-13 fw-600" style="color:var(--purple-ink);">親子共學任務包</div>' +
          '<div class="fs-22 fw-700" style="margin-top:4px;">每日 5 分鐘，一齊玩住學</div></div>' +
        '<div class="chip-row">' +
          [['all', '全部'], ['new', '剛開始'], ['started', '進行中'], ['done', '全部完成']].map(([k, l]) =>
            '<button type="button" class="chip' + (f === k ? ' selected' : '') + '" data-action="task-market-filter" data-value="' + k + '">' + l + '</button>').join('') + '</div>' +
        (showPack ? '<a href="#/proto/tasks/' + pack.id + '" class="card r24" style="display:block;border-color:var(--task-track);">' +
          '<div class="row-between"><span class="badge lavender">7 天任務包</span><span class="pack-age" style="background:var(--surface-card);border-radius:var(--r8);padding:2px 8px;font-size:var(--fs-11);font-weight:600;">' + esc(pack.ageLabel) + '</span></div>' +
          '<div class="fs-20 fw-700" style="margin-top:var(--s12);">' + esc(pack.title) + '</div>' +
          '<div class="fs-12 muted" style="margin-top:4px;">共 7 天 · 每日 ' + esc(pack.days[0].durationLabel) + '</div>' +
          '<div class="progress-track" style="margin-top:var(--s12);"><div class="progress-fill" style="width:' + (prog / pack.totalDays * 100) + '%;"></div></div>' +
          '<div class="row-between" style="margin-top:var(--s8);"><span class="fs-12 muted">完成 ' + prog + ' / ' + pack.totalDays + ' 天</span><span class="text-btn">查看詳情 ›</span></div></a>'
          : R.emptyCard('呢個狀態暫時未有任務包', '完成 7 天練習後，就會喺「全部完成」見到呢個包。', '<button type="button" class="btn btn-primary" data-action="task-market-filter" data-value="all">睇全部任務包</button>')) +
      '</div>',
      headerHtml: R.header({ title: '任務', sub: '親子任務包市場', back: false, fallback: '/proto/home' })
    };
  };
  R.actions['task-market-filter'] = el => { R.state.taskFilterStatus = el.dataset.value; R.renderApp({ keepScroll: true }); };

  V.tasksMine = function () {
    const pack = F.taskPack;
    return {
      html: '<div class="page-pad stack">' +
        '<div class="card stack"><div class="row-between"><span class="badge lavender">進行中</span><span class="fs-13 muted">已完成 ' + R.state.taskProgress + ' / 7 天</span></div>' +
          '<div class="fs-18 fw-700">' + esc(pack.title) + '</div><div class="fs-12 muted">' + esc(pack.ageLabel) + '</div>' +
          '<a href="#/proto/tasks/' + pack.id + '" class="btn btn-primary btn-block">繼續任務包</a></div>' +
        '<a href="#/proto/tasks" class="btn btn-outline btn-block">探索更多任務包</a>' +
      '</div>',
      headerHtml: R.header({ title: '我的任務包', fallback: '/proto/me' })
    };
  };

  V.taskPackDetail = function (route, params) {
    const pack = F.taskPack;
    const n = R.state.taskProgress;
    const nextDay = Math.min(7, n + 1);
    const ctaLabel = n >= 7 ? '查看 7 天完成狀態' : n === 0 ? '開始第 1 天' : '繼續第 ' + nextDay + ' 天';
    return {
      html: '<div class="page-pad stack">' +
        '<div class="card r24" style="background:var(--lavender-soft);border-color:var(--task-track);">' +
          '<span style="background:var(--surface-card);border-radius:var(--r8);padding:4px 10px;font-size:var(--fs-12);font-weight:600;display:inline-block;">' + esc(pack.ageLabel) + '</span>' +
          '<h2 class="fs-22 fw-700" style="margin-top:var(--s12);">' + esc(pack.title) + '</h2>' +
          (pack.outcomesHeading ? '<div class="fs-13 muted" style="margin-top:4px;">' + esc(pack.outcomesHeading) + '</div>' : '') +
          '<div class="row-between" style="margin-top:var(--s16);"><span class="fs-13 muted">目前進度</span><span class="fs-16 fw-700">' + n + ' / ' + pack.totalDays + '</span></div>' +
          '<div class="progress-track" style="margin-top:var(--s8);"><div class="progress-fill" style="width:' + (n / pack.totalDays * 100) + '%;"></div></div>' +
        '</div>' +
        '<div class="row-between"><h3 class="section-title fs-18">7 天任務階梯</h3><a href="#/proto/tasks/' + pack.id + '/days" class="text-btn">全部日子 ›</a></div>' +
        '<div class="stack">' + pack.days.map(d => {
          const done = d.day <= n;
          const unlocked = d.day <= n + 1;
          const cls = done ? 'green' : unlocked ? 'peach' : 'gray';
          const label = done ? '已完成' : unlocked ? (d.day === n + 1 ? '今日可玩' : '待開始') : '未解鎖';
          return '<div class="card row-between" style="padding:12px 14px;">' +
            '<div class="row"><div class="step-num">' + d.day + '</div><div><div class="fs-14 fw-700">' + esc(d.title) + '</div><div class="fs-12 muted">' + esc(d.durationLabel) + '</div></div></div>' +
            (unlocked ? '<a href="#/proto/tasks/' + pack.id + '/days/' + d.day + '" class="badge ' + cls + '">' + label + ' ›</a>' : '<button type="button" class="badge gray" data-action="toast" data-value="完成第 ' + n + ' 天就會解鎖下一日">未解鎖</button>') + '</div>';
        }).join('') + '</div>' +
        '<button type="button" class="btn btn-primary btn-block btn-lg" data-go="/proto/tasks/' + pack.id + '/days/' + nextDay + '">' + ctaLabel + '</button>' +
      '</div>',
      headerHtml: R.header({ title: '任務包詳情', fallback: '/proto/tasks' })
    };
  };

  V.taskDaysList = function () {
    const pack = F.taskPack;
    const n = R.state.taskProgress;
    return {
      html: '<div class="page-pad stack">' + pack.days.map(d =>
        '<a href="#/proto/tasks/' + pack.id + '/days/' + d.day + '" class="card row-between" style="display:flex;">' +
        '<div class="row"><div class="step-num">' + d.day + '</div><div><div class="fs-14 fw-700">Day ' + d.day + ' · ' + esc(d.title) + '</div><div class="fs-12 muted">' + esc(d.durationLabel) + '</div></div></div>' +
        '<span class="badge ' + (d.day <= n ? 'green' : 'gray') + '">' + (d.day <= n ? '已完成' : '查看') + '</span></a>').join('') + '</div>',
      headerHtml: R.header({ title: pack.title, sub: '7 天日程', fallback: '/proto/tasks/' + pack.id })
    };
  };

  V.taskDay = function (route, params) {
    const pack = F.taskPack;
    const day = getTaskDay(params.day || route.query.day || 1);
    const dayN = day.day;
    const isDone = dayN <= R.state.taskProgress;
    const reactKey = dayN + '-0';
    const selReact = R.state.taskReactions[reactKey];
    const supportOpen = !!R.state.taskSupportOpen[dayN];

    const stepsHtml = day.steps.map((s, idx) =>
      '<div class="card stack" style="box-shadow:none;"><div class="row" style="gap:var(--s8);"><span class="step-num">' + (idx + 1) + '</span><div class="fs-16 fw-700">' + esc(s.heading) + '</div></div>' +
      '<p class="fs-14 muted lh">' + esc(s.body) + '</p></div>').join('');

    const body = '<div class="page-pad stack">' +
      '<div class="row-between"><span class="fs-13 muted">' + esc(pack.title) + ' · 第 ' + dayN + ' 天</span><span class="badge lavender">Day ' + dayN + '</span></div>' +
      '<div><h2 class="fs-28 fw-700">' + esc(day.title) + '</h2><div class="fs-13 muted" style="margin-top:4px;">' + esc(day.durationLabel) + '</div></div>' +
      '<div class="card" style="background:var(--lavender-soft);border-color:var(--task-track);">' +
        '<div class="fs-12 fw-700" style="color:var(--purple-ink);">可以先這樣說</div>' +
        '<p class="fs-16 lh" style="margin-top:var(--s8);">「' + esc(day.script) + '」</p></div>' +
      '<div class="card row-between" style="padding:12px 14px;"><span class="fs-14 fw-600">這次需要</span><span style="background:var(--surface-card);border:1px solid var(--hairline);border-radius:var(--r8);padding:4px 10px;font-size:var(--fs-12);font-weight:600;">' + esc(day.needLabel) + '</span></div>' +
      '<div class="fs-14 fw-700">按順序完成 ' + day.steps.length + ' 個步驟</div>' +
      stepsHtml +
      '<div class="card stack">' +
        '<div class="fs-16 fw-700">孩子現在有什麼反應？</div>' +
        day.reactions.map((r, i) => '<button type="button" class="reaction-chip' + (selReact === i ? ' selected' : '') + '" data-action="task-react" data-key="' + reactKey + '" data-value="' + i + '">' + (selReact === i ? '✓ ' : '') + esc(r) + '</button>').join('') +
        (selReact != null && day.responses && day.responses[selReact] ? '<div class="card-peach" style="background:var(--lavender-soft);" data-response-panel="true"><div class="fs-12 fw-700" style="color:var(--purple-ink);">可以這樣回應</div><p class="fs-14 lh" style="margin-top:4px;">' + esc(day.responses[selReact]) + '</p></div>' : '') +
        '<button type="button" class="btn btn-outline btn-sm" style="align-self:flex-start;" data-action="task-support-toggle" data-value="' + dayN + '">' + (supportOpen ? '收起「孩子還不想做？」' : '孩子還不想做？') + '</button>' +
        (supportOpen ? '<div class="card-peach" data-support-hint="true"><p class="fs-13 lh" style="margin:0;">' + esc((day.refusal && day.refusal.trim()) ? day.refusal : R.standardReluctanceHint) + '</p></div>' : '') +
      '</div>' +
    '</div>';

    const footer = isDone
      ? R.detailFooter('<div class="footer-stack"><div class="joined-strip">✓ 第 ' + dayN + ' 天已完成</div><div class="row"><button type="button" class="btn btn-outline" style="flex:1;" data-go="/proto/tasks/' + pack.id + '/days/' + (dayN < 7 ? dayN + 1 : dayN) + '">' + (dayN < 7 ? '下一日：第 ' + (dayN + 1) + ' 天' : '完成 7 天挑戰') + '</button><button type="button" class="btn btn-secondary" data-go="/proto/tasks/' + pack.id + '">任務包</button></div></div>')
      : R.detailFooter('<button type="button" class="btn btn-primary btn-lg btn-block" data-action="task-complete-day" data-value="' + dayN + '">今天完成</button>');
    return { html: body, headerHtml: R.header({ title: 'Day ' + dayN + ' · ' + day.title, fallback: '/proto/tasks/' + pack.id }), bottomHtml: footer, ownFooter: true };
  };
  R.actions['task-react'] = el => {
    R.state.taskReactions[el.dataset.key] = Number(el.dataset.value);
    R.renderApp({ keepScroll: true });
  };
  R.actions['task-support-toggle'] = el => {
    const k = el.dataset.value;
    R.state.taskSupportOpen[k] = !R.state.taskSupportOpen[k];
    R.renderApp({ keepScroll: true });
  };
  R.actions['task-complete-day'] = el => {
    const n = Number(el.dataset.value);
    R.completeDay(n);
    const packId = F.taskPack.id;
    R.navigate('/proto/tasks/' + packId + '/days/' + n + '/done', { replace: true });
  };

  V.taskDayDone = function (route, params) {
    const pack = F.taskPack;
    const day = getTaskDay(params.day || 1);
    const n = Math.max(R.state.taskProgress, day.day <= R.state.taskProgress ? R.state.taskProgress : day.day);
    const completedCount = Math.min(pack.totalDays, Math.max(R.state.taskProgress, day.day));
    if (completedCount > R.state.taskProgress) R.completeDay(day.day);
    const doneCount = R.state.taskProgress;
    return {
      html: '<div class="page-pad stack" style="padding-top:var(--s32);">' +
        '<div style="text-align:center;"><div style="width:76px;height:76px;margin:0 auto;border-radius:var(--r-pill);background:var(--success-soft);color:var(--success-ink);display:flex;align-items:center;justify-content:center;">' + R.icon('check') + '</div>' +
        '<div class="fs-18 fw-700 ink-green" style="margin-top:var(--s16);">✓ 第 ' + day.day + ' 天完成</div></div>' +
        '<div class="card r24 stack" style="text-align:center;">' +
          '<div class="fs-14 muted">你今天完成了</div>' +
          '<div class="fs-22 fw-700">「' + esc(day.title) + '」</div>' +
          '<p class="fs-14 muted lh">你願意等一等，讓他按自己的步調參與，就是支持。</p>' +
          '<div style="background:var(--peach-soft);border-radius:var(--r16);padding:var(--s16);"><div class="fs-13 muted">目前進度</div><div class="fs-30 fw-700 ink-accent" data-task-progress="' + doneCount + '">' + doneCount + ' / ' + pack.totalDays + '</div></div>' +
        '</div>' +
        '<div class="stack">' +
          (doneCount < pack.totalDays
            ? '<button type="button" class="btn btn-primary btn-lg btn-block" data-go="/proto/tasks/' + pack.id + '/days/' + (doneCount + 1) + '">開始第 ' + (doneCount + 1) + ' 天</button>'
            : '<a href="#/proto/tasks/' + pack.id + '/days" class="btn btn-primary btn-lg btn-block">查看 7 天完成狀態</a>') +
          '<a href="#/proto/tasks/' + pack.id + '" class="btn btn-outline btn-block">返回 7 天任務包</a>' +
        '</div>' +
      '</div>',
      headerHtml: R.header({ title: '每日完成', back: false, rightHtml: '<a href="#/proto/home" class="pill-link ghost">首頁</a>' })
    };
  };

  /* ===================== AI Chat ===================== */
  V.chatPick = function () {
    const sel = R.state.advisorId || F.advisors[0].id;
    return {
      html: '<div class="page-pad stack">' +
        '<p class="fs-14 muted lh">揀一位最貼近你今日需要嘅 AI 顧問，隨時可以喺對話入面轉換。</p>' +
        F.advisors.map(a => '<button type="button" class="advisor-card' + (a.id === sel ? ' selected' : '') + '" data-action="pick-advisor" data-value="' + a.id + '">' +
          '<span class="avatar lg tint-' + (a.tint || 'coral') + '">' + esc(a.nameZh.slice(0, 1)) + '</span>' +
          '<div style="flex:1;"><div class="fs-16 fw-700">' + esc(a.nameZh) + '</div><div class="fs-13 muted">' + esc(a.roleZh) + '</div></div>' +
          (a.id === sel ? '<span class="ink-accent fw-700">✓</span>' : '') + '</button>').join('') +
        '<div style="text-align:center;margin-top:var(--s8);"><button type="button" class="text-btn" data-action="chat-skip-pick">直接同 Aimeee 傾 ›</button></div>' +
      '</div>',
      headerHtml: R.header({ title: '選擇AI', fallback: '/proto/home' }),
      bottomHtml: R.detailFooter('<button type="button" class="btn btn-primary btn-lg btn-block" data-action="start-advisor-chat">開始傾計</button>'),
      ownFooter: true
    };
  };
  R.actions['pick-advisor'] = el => { R.state.advisorId = el.dataset.value; R.renderApp({ keepScroll: true }); };
  R.actions['start-advisor-chat'] = () => { R.navigate('/proto/chat'); };
  R.actions['chat-skip-pick'] = () => { R.state.advisorId = F.advisors[0].id; R.navigate('/proto/chat'); };

  V.chat = function () {
    const st = R.state;
    const adv = F.advisors.find(a => a.id === st.advisorId) || F.advisors[0];
    if (!st.chatMessages.length) {
      st.chatMessages.push({ id: 'm-greet', role: 'advisor', text: 'Hello, ' + st.userProfileName + '！今日想傾啲咩？' });
    }
    const suggestions = ['點樣陪 2 歲小朋友玩？', '幫我比較課程', '俾個週末親子活動建議'];

    const msgsHtml = st.chatMessages.map(m => {
      if (m.role === 'user') return '<div class="msg-row user"><div class="msg-bubble">' + esc(m.text) + '</div></div>';
      const voted = st.chatVotes[m.id];
      const cardHtml = m.cardRoute ? '<a href="#' + m.cardRoute + '" class="card" style="margin-top:var(--s8);padding:10px 12px;display:block;background:var(--peach-soft);border-color:var(--hairline);"><div class="fs-12 fw-700 ink-accent">精選推薦</div><div class="fs-13 fw-600" style="margin-top:2px;">' + esc(m.cardTitle) + ' ›</div></a>' : '';
      return '<div class="msg-row advisor"><div class="msg-bubble">' + esc(m.text) + cardHtml + '</div>' +
        '<div class="row" style="gap:var(--s8);margin-top:4px;">' +
          '<button type="button" class="icon-btn plain" style="width:28px;height:28px;color:' + (voted === 'up' ? 'var(--cta-start)' : 'var(--text-secondary)') + '" data-action="chat-thumbs-up" data-value="' + m.id + '" aria-label="讚好">' + R.icon('up') + '</button>' +
          '<button type="button" class="icon-btn plain" style="width:28px;height:28px;color:' + (voted === 'down' ? 'var(--cta-start)' : 'var(--text-secondary)') + '" data-action="chat-thumbs-down" data-value="' + m.id + '" aria-label="點踩">' + R.icon('downvote') + '</button>' +
        '</div></div>';
    }).join('');

    const html = '<div class="chat-scroll">' +
      '<div class="row-wrap" style="justify-content:center;">' + suggestions.map(s => '<button type="button" class="chip" style="font-size:var(--fs-12);" data-action="chat-suggest" data-value="' + esc(s) + '">' + esc(s) + '</button>').join('') + '</div>' +
      msgsHtml +
    '</div>';

    const headerHtml = '<div class="header-left" style="gap:6px;">' + R.backBtn('/proto/chat/pick') +
      '<button type="button" class="pill-link" style="max-width:180px;" data-go="/proto/chat/pick" title="更換顧問"><span class="avatar sm tint-coral" style="width:20px;height:20px;font-size:10px;">' + esc(adv.nameZh.slice(0, 1)) + '</span><h1 class="fs-13 fw-700" id="header-title" style="overflow:hidden;text-overflow:ellipsis;white-space:nowrap;">' + esc(adv.nameZh) + '</h1><span>▾</span></button></div>' +
      '<div class="header-right"><button type="button" class="pill-link ghost" data-action="simulate-quota">模擬配額</button></div>';

    const bottomHtml = '<div class="composer"><input placeholder="同顧問講下你嘅情況…" value="' + esc(st.chatDraft || '') + '" data-input="chatDraft" id="chat-input" aria-label="訊息輸入"><button type="button" class="btn btn-primary" style="width:48px;height:48px;min-height:48px;padding:0;border-radius:var(--r-pill);" data-action="chat-send" aria-label="送出">' + R.icon('send') + '</button><div class="home-indicator" style="bottom:5px;"></div></div>';
    return { html, headerHtml, bottomHtml, ownFooter: true, noScrollResetOnMount: true };
  };

  R.sheetRenderers.aiConsent = () => {
    const st = R.state;
    const tick = !!st.consentCheckTicked;
    return '<div class="scrim"></div><div class="sheet" role="dialog" aria-modal="true" aria-label="私隱政策聲明" data-sheet="aiConsent">' +
      '<div class="sheet-head"><h3 class="sheet-title">私隱政策聲明</h3></div>' +
      '<div class="sheet-body stack">' +
        '<p class="fs-14 lh muted">同 AI 顧問對話之前，想你知道：</p>' +
        '<ul class="stack fs-13 lh" style="list-style:disc;padding-left:20px;"><li>你分享嘅對話只用作整理回應建議（本地示範唔會連網）。</li><li>請避免輸入身份證號碼、完整地址等敏感資料。</li><li>AI 建議只供參考，醫療或法律問題請諮詢專業人士。</li></ul>' +
        '<button type="button" class="card soft row" style="gap:var(--s8);width:100%;text-align:left;" data-action="ai-consent-toggle">' +
          '<span style="width:20px;height:20px;border-radius:6px;border:1.5px solid var(--chip-selected-border);background:' + (tick ? 'var(--cta-start)' : 'var(--surface-card)') + ';color:var(--white);display:inline-flex;align-items:center;justify-content:center;font-size:var(--fs-12);">' + (tick ? '✓' : '') + '</span>' +
          '<span class="fs-14 fw-600">我已閱讀並同意私隱政策聲明</span></button>' +
        '<button type="button" class="btn btn-primary btn-block btn-lg" ' + (!tick ? 'disabled' : '') + ' data-action="ai-consent-accept">同意並開始</button>' +
        '<button type="button" class="btn btn-outline btn-block" data-action="ai-consent-decline">暫不</button>' +
      '</div></div>';
  };
  R.actions['ai-consent-toggle'] = () => { R.state.consentCheckTicked = !R.state.consentCheckTicked; R.renderOverlay(); };
  R.actions['ai-consent-accept'] = () => {
    if (!R.state.consentCheckTicked) return;
    R.state.aiConsentGiven = true;
    R.closeOverlay();
  };
  R.actions['ai-consent-decline'] = () => {
    R.state.consentCheckTicked = false;
    R.closeOverlay();
    R.navigate('/proto/chat/pick', { fromBack: true });
  };

  R.inputHandlers.chatDraft = v => { R.state.chatDraft = v; };
  function sendChatText(text) {
    const t = String(text || '').trim();
    if (!t) return;
    const st = R.state;
    st.chatMessages.push({ id: 'u-' + R.nextSeq(), role: 'user', text: t });
    const short = t.length > 14 ? t.slice(0, 14) + '…' : t;
    const isCourse = /課程|比較|學校/.test(t);
    const isActivity = /活動|週末/.test(t);
    st.chatMessages.push({
      id: 'a-' + R.nextSeq(),
      role: 'advisor',
      text: '多謝你話我知「' + short + '」。可以試下由一個 5 分鐘嘅小步驟開始，跟住小朋友嘅節奏觀察佢嘅反應，唔使急住一次過做晒。呢度有個相關內容你可能有興趣：',
      cardRoute: isCourse ? '/proto/courses' : isActivity ? '/proto/play/activities' : '/proto/tasks',
      cardTitle: isCourse ? '睇睇精選親子課程' : isActivity ? '今個週末活動靈感' : '親子 7 天小任務包'
    });
    st.chatDraft = '';
    if (R.renderApp) R.renderApp({ keepScroll: true });
    const area = document.getElementById('scroll-area');
    if (area) area.scrollTop = area.scrollHeight;
  }
  R.actions['chat-suggest'] = el => sendChatText(el.dataset.value);
  R.actions['chat-send'] = () => sendChatText(R.state.chatDraft || '');
  R.actions['chat-thumbs-up'] = el => {
    R.state.chatVotes[el.dataset.value] = 'up';
    R.renderApp({ keepScroll: true });
    R.toast('多謝你嘅鼓勵');
  };
  R.actions['chat-thumbs-down'] = el => {
    R.state.sheetForm.feedbackReason = '內容唔準確';
    R.state.feedbackMsgId = el.dataset.value;
    R.openSheet('chatFeedback', { msgId: el.dataset.value });
  };
  R.sheetRenderers.chatFeedback = () => {
    const reasons = ['內容唔準確', '太長', '太生硬', '答非所問'];
    const cur = R.state.sheetForm.feedbackReason || reasons[0];
    return R.sheetShell('點踩反饋',
      '<div class="field-label" style="margin-top:0;">選擇原因</div>' +
      '<div class="chip-row">' + reasons.map(r => '<button type="button" class="chip' + (cur === r ? ' selected' : '') + '" data-action="chat-feedback-reason" data-value="' + r + '">' + r + '</button>').join('') + '</div>' +
      '<label class="field-label">補充說明（選填）</label><input class="input" placeholder="話俾我哋知可以點改好" data-sheet-field="feedbackNote">' +
      '<button type="button" class="btn btn-primary btn-block" style="margin-top:var(--s16);" data-action="chat-feedback-submit">提交</button>');
  };
  R.actions['chat-feedback-reason'] = el => { R.state.sheetForm.feedbackReason = el.dataset.value; R.renderOverlay(); };
  R.actions['chat-feedback-submit'] = () => {
    if (R.state.feedbackMsgId) R.state.chatVotes[R.state.feedbackMsgId] = 'down';
    R.closeOverlay();
    R.renderApp({ keepScroll: true });
    R.toast('多謝你嘅意見');
  };

  R.actions['simulate-quota'] = () => {
    const tier = R.state.userTier;
    if (tier === 'ssvip') {
      R.toast('SSVIP 每日 AI 提問係無限（示範設定）');
      return;
    }
    R.openSheet('quotaModal', { userTier: tier });
  };
  R.sheetRenderers.quotaModal = data => {
    const tMap = { free: 'vip', vip: 'svip', svip: 'ssvip' };
    const target = tMap[data.userTier] || 'vip';
    const adv = F.advisors.find(a => a.id === R.state.advisorId) || F.advisors[0];
    const plan = F.membershipPlans.find(p => p.tier === target && p.billing === 'monthly');
    const curQuota = { free: '10', vip: '40', svip: '120' }[data.userTier] || '10';
    const tgtQuota = plan ? plan.dailyAiQuotaLabel : '120';
    return R.sheetShell('今日 AI 次數用盡啦',
      '<div class="card-peach stack"><div class="fs-16 fw-700">' + esc(adv.nameZh) + ' 想繼續陪你傾！</div>' +
      '<p class="fs-14 lh">你目前方案（' + data.userTier.toUpperCase() + '）每日可以問 ' + curQuota + ' 次；升級 ' + target.toUpperCase() + ' 即可享有每日 ' + tgtQuota + ' 次提問額度。</p></div>' +
      '<div class="stack" style="margin-top:var(--s16);">' +
        '<a href="#/proto/vip?tier=' + target + '" class="btn btn-primary btn-block btn-lg" data-action="close-overlay" data-nav-after="/proto/vip?tier=' + target + '">去開通 ' + target.toUpperCase() + '</a>' +
        '<button type="button" class="btn btn-outline btn-block" data-action="close-overlay">知道啦</button></div>');
  };
})(window.RefApp);
