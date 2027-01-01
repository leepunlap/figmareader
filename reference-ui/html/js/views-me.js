window.RefApp = window.RefApp || {};
(function (R) {
  const V = R.Views = R.Views || {};
  const F = window.FAKE_DATA;
  const esc = s => R.esc(s);

  const TIER_LABEL = { free: 'Free', vip: 'VIP', svip: 'SVIP', ssvip: 'SSVIP' };
  R.tierLabel = t => TIER_LABEL[t] || String(t || 'free').toUpperCase();

  V.me = function () {
    const st = R.state;
    const householdKids = st.childrenList.filter(c => c.isHousehold);
    const pct = st.familyProfilePct;
    const menuRows = [
      { icon: 'bell', label: '訊息通知', go: '/proto/notifications' },
      { icon: 'trophy', label: '我的活動和比賽', go: '/proto/matches/mine' },
      { icon: 'heart', label: '我的收藏', go: '/proto/me/favorites' },
      { icon: 'star', label: '我的米星', go: '/proto/stars' },
      { icon: 'file', label: '我的文件', go: '/proto/me/documents' },
      { icon: 'box', label: '我的任務包', go: '/proto/tasks/mine' },
      { icon: 'ticket', label: '核銷', action: 'me-round-two' },
      { icon: 'gift', label: '邀請好友', go: '/proto/invite' },
      { icon: 'users', label: '合作與夥伴', go: '/proto/me/partner' },
      { icon: 'settings', label: '設定', go: '/proto/me/settings' },
      { icon: 'logout', label: '登出', action: 'me-logout-confirm', danger: true }
    ];
    const menuHtml = menuRows.map(m => {
      const inner = '<div class="menu-icon">' + R.icon(m.icon) + '</div>' +
        '<span class="fs-14 fw-600" style="flex:1;' + (m.danger ? 'color:var(--danger);' : '') + '">' + m.label + '</span>' +
        '<span class="muted">›</span>';
      return m.go
        ? '<a href="#' + m.go + '" class="menu-row me-menu-row">' + inner + '</a>'
        : '<button type="button" class="menu-row me-menu-row" data-action="' + m.action + '">' + inner + '</button>';
    }).join('');

    const bandHtml = '<div class="me-band" style="margin-top:-12px;">' +
      '<div class="me-hero-row">' +
        '<div style="flex:1;min-width:0;"><h1 class="fs-22 fw-700" id="header-title" style="color:var(--me-title-brown);">在這裡</h1>' +
        '<div class="fs-16 fw-600" style="color:var(--me-title-brown);margin-top:4px;">收藏家的每一份陪伴</div>' +
        '<div class="fs-12 muted" style="margin-top:var(--s8);">你好，' + esc(st.userProfileName) + '</div></div>' +
        '<img src="assets/me_hero.png" class="me-hero-img" alt="Me hero art">' +
      '</div>' +
      '<div class="me-avatar-row">' +
        '<a href="#/proto/me/profile" class="avatar xl tint-coral" style="border:3px solid var(--surface-card);">A</a>' +
        '<div class="row-wrap" style="justify-content:flex-end;gap:6px;">' +
          '<a href="#/proto/me/family/invite" class="pill-link" style="min-height:36px;">＋ 邀請家人</a>' +
          '<a href="#/proto/hub" class="pill-link ghost" style="min-height:36px;">切換角色</a>' +
        '</div>' +
      '</div>' +
    '</div>';

    const html = bandHtml +
      '<div class="page-pad me-pad stack" style="margin-top:var(--s12);">' +
        '<a href="#/proto/home/family-members" class="card r24 row-between" style="min-height:78px;padding:14px 16px;">' +
          '<div class="row"><div class="menu-icon">' + R.icon('users') + '</div>' +
          '<div><div class="fs-16 fw-700">我的家庭成員</div><div class="fs-12 muted">' + householdKids.length + '個小朋友</div></div></div>' +
          '<div class="row" style="gap:4px;">' + householdKids.slice(0, 3).map((c, i) =>
            '<span class="avatar sm tint-' + (c.tint || 'coral') + '" style="border:2px solid var(--surface-card);">' + esc(c.name.slice(0, 1)) + '</span>').join('') +
          '<span class="fs-14 muted" style="margin-left:4px;">›</span></div>' +
        '</a>' +

        '<div class="card" style="border-color:var(--warm-border);">' +
          '<div class="row-between"><span class="fs-14 fw-700">家庭信息完成度</span><span class="fs-20 fw-700 ink-accent">' + pct + '%</span></div>' +
          '<div class="progress-track" style="margin:var(--s12) 0;"><div class="progress-fill" style="width:' + pct + '%;"></div></div>' +
          '<button type="button" class="btn btn-primary btn-block" data-go="/proto/account/area">' + (pct < 100 ? '補充家庭信息' : '我的家庭信息') + '</button>' +
        '</div>' +

        '<div class="card r24 stack">' +
          '<div class="row-between"><span class="fs-16 fw-700">會員權益</span><span class="badge peach">' + R.tierLabel(st.userTier) + '</span></div>' +
          '<p class="fs-12 muted lh">目前方案：' + R.tierLabel(st.userTier) + (st.userTier === 'free' ? ' · 升級解鎖更多 AI 提問額度與家庭權益' : ' · 已啟用進階權益') + '</p>' +
          '<div class="grid-2"><a href="#/proto/vip" class="btn btn-outline btn-sm">睇全部權益</a><a href="#/proto/vip" class="btn btn-primary btn-sm">' + (st.userTier === 'free' ? '立即開通' : '管理方案') + '</a></div>' +
        '</div>' +

        '<div class="card r24 menu-list">' + menuHtml + '</div>' +

        '<a href="#/proto/me/family-report" class="report-banner">' +
          '<div><div class="fs-20 fw-700" style="white-space:nowrap;">我家庭嘅報告</div><div class="fs-13" style="margin-top:6px;">用天賦，指引家庭的成長方向</div></div>' +
          '<img src="assets/me_report.png" alt="家庭報告">' +
        '</a>' +

        '<a href="#/proto/me/contact" class="contact-banner">' +
          '<div style="flex:1;"><div class="fs-18 fw-700">我們很在意你的想法</div>' +
          '<p class="fs-13 muted lh" style="margin:6px 0 12px;">有任何建議或者遇到問題，隨時同我哋傾傾。</p>' +
          '<span class="wa-btn">聯繫我們</span></div>' +
          '<img src="assets/me_contact.png" alt="聯繫我們">' +
        '</a>' +
      '</div>';

    const headerHtml = '<div class="header-left"><span class="fs-16 fw-700">我的</span></div>' +
      '<div class="header-right"><a href="#/proto/me/settings" class="icon-btn plain" aria-label="設定">' + R.icon('settings') + '</a><a href="#/proto/hub" class="pill-link">目錄</a></div>';
    return { html, headerHtml, warm: false };
  };

  R.actions['me-round-two'] = () => R.toast('核銷功能稍後開放（round-two 提示）');
  R.actions['me-logout-confirm'] = () => R.openDialog('logoutConfirm');
  R.dialogRenderers.logoutConfirm = () => R.dialogShell('確定登出？', '<p>呢個只係本地示範，登出後可以隨時撳「登入（示範）」返嚟。</p>',
    '<button type="button" class="btn btn-outline" data-action="close-overlay">取消</button><button type="button" class="btn btn-danger" data-action="do-logout">確定登出</button>');
  R.actions['do-logout'] = () => {
    R.state.loggedIn = false;
    R.state.votedIds = new Set();
    R.closeOverlay();
    R.navigate('/proto/sign-in');
  };

  V.meProfile = function () {
    const st = R.state;
    return {
      html: '<div class="page-pad stack">' +
        '<div class="card r24" style="text-align:center;">' +
          '<div class="avatar xl tint-coral" style="margin:0 auto;">' + esc(st.userProfileName.slice(0, 1)) + '</div>' +
          '<div class="fs-22 fw-700" style="margin-top:var(--s12);">' + esc(st.userProfileName) + '</div>' +
          '<div class="row-wrap" style="justify-content:center;margin-top:var(--s8);"><span class="badge peach">' + R.tierLabel(st.userTier) + '</span><span class="badge lavender">' + esc(F.user.learnerTagZh) + '</span></div>' +
        '</div>' +
        '<div class="card"><label class="field-label" style="margin-top:0;">顯示名稱</label>' +
          '<input class="input" value="' + esc(st.userProfileName) + '" data-input="profileName">' +
          '<button type="button" class="btn btn-primary btn-block" style="margin-top:var(--s16);" data-action="save-profile-name">儲存名稱</button></div>' +
      '</div>',
      headerHtml: R.header({ title: '個人檔案', fallback: '/proto/me' })
    };
  };
  R.inputHandlers.profileName = (v) => { R.state.pendingProfileName = v; };
  R.actions['save-profile-name'] = () => {
    const n = (R.state.pendingProfileName != null ? R.state.pendingProfileName : R.state.userProfileName).trim();
    if (!n) { R.toast('名稱唔可以留空'); return; }
    R.state.userProfileName = n;
    R.state.pendingProfileName = null;
    R.renderApp({ keepScroll: true });
    R.toast('已儲存個人顯示名稱');
  };

  V.meSettings = function () {
    const appearance = R.state.appearance || 'system';
    return {
      html: '<div class="page-pad stack">' +
        '<div class="card r24 menu-list">' +
          '<div class="menu-row" style="flex-wrap:wrap;gap:var(--s8);"><span class="fs-14 fw-600" style="flex:1;">外觀</span>' +
            '<div class="chip-row">' +
              '<button type="button" class="chip' + (appearance === 'system' ? ' selected' : '') + '" data-action="appearance-pick" data-value="system">跟系統</button>' +
              '<button type="button" class="chip' + (appearance === 'light' ? ' selected' : '') + '" data-action="appearance-pick" data-value="light">淺色</button>' +
            '</div></div>' +
          [['通知設定', '/proto/me/settings/notifications'], ['私隱設定', '/proto/me/settings/privacy'], ['語言', '/proto/me/language'], ['聯繫我們', '/proto/me/contact'], ['關於Aimeee', '/proto/me/about']].map(([l, go]) =>
            '<a href="#' + go + '" class="menu-row"><span class="fs-14 fw-600" style="flex:1;">' + l + '</span><span class="muted">›</span></a>').join('') +
        '</div>' +
        '<a href="#/proto/hub" class="btn btn-outline btn-block">角色與示範資料設定（目錄）</a>' +
      '</div>',
      headerHtml: R.header({ title: '設定', fallback: '/proto/me' })
    };
  };
  R.actions['appearance-pick'] = el => {
    R.state.appearance = el.dataset.value;
    R.renderApp({ keepScroll: true });
    R.toast('外觀已設為「' + (el.dataset.value === 'light' ? '淺色' : '跟系統') + '」（示範）');
  };

  V.notifSettings = function () {
    const p = R.state.notifPrefs;
    const row = (key, title, sub) => '<div class="row-between card" style="box-shadow:none;">' +
      '<div><div class="fs-14 fw-700">' + title + '</div><div class="fs-12 muted">' + sub + '</div></div>' +
      '<button type="button" class="switch' + (p[key] ? ' on' : '') + '" data-action="toggle-notif-pref" data-value="' + key + '" role="switch" aria-checked="' + p[key] + '" aria-label="' + title + '"></button></div>';
    return {
      html: '<div class="page-pad stack">' +
        row('activity', '活動提醒', '報名截止同活動前 1 日提醒') +
        row('weekly', '每週摘要', '逢星期一早上發送家庭週報') +
        row('quiet', '安靜時段', '開啟後 22:00 – 08:00 唔會彈出推播') +
      '</div>',
      headerHtml: R.header({ title: '通知設定', fallback: '/proto/me/settings' })
    };
  };
  R.actions['toggle-notif-pref'] = el => {
    const k = el.dataset.value;
    R.state.notifPrefs[k] = !R.state.notifPrefs[k];
    R.renderApp({ keepScroll: true });
  };

  V.privacySettings = function () {
    const st = R.state;
    const t = st.privacyToggles;
    const tRow = (key, label, sub) => '<div class="row-between card" style="box-shadow:none;">' +
      '<div style="flex:1;"><div class="fs-14 fw-700">' + label + '</div><div class="fs-12 muted lh">' + sub + '</div></div>' +
      '<button type="button" class="switch' + (t[key] ? ' on' : '') + '" data-action="toggle-privacy-pref" data-value="' + key + '" role="switch" aria-checked="' + t[key] + '" aria-label="' + label + '"></button></div>';

    const exportHtml = st.exportPreview
      ? '<div class="code-box" data-export-preview="true">' + esc(st.exportPreview) + '</div><div class="fs-12 ink-green fw-600">已在本機生成預覽（冇傳送任何網絡請求）</div>'
      : '<p class="fs-13 muted lh">撳下面按鈕即時喺畫面生成你嘅本地假資料 JSON 預覽，唔會上傳到任何伺服器。</p>';

    const deleteHtml = st.deletePending
      ? '<div class="row-between"><span class="fs-14 fw-700">註銷帳戶申請</span><span class="badge amber">處理中（示範）</span></div>' +
        '<p class="fs-12 muted lh">申請時間：' + esc(st.deleteRequestedAt) + '（本地示範狀態，15 日冷靜期內可撤回）。</p>' +
        '<button type="button" class="btn btn-outline btn-block" data-action="cancel-delete-account">撤回申請</button>'
      : '<div class="fs-14 fw-700">刪除帳戶與資料申請</div>' +
        '<p class="fs-13 muted lh">提交後帳戶會進入「處理中」狀態；示範唔會真正刪除你嘅資料。</p>' +
        '<button type="button" class="btn btn-danger-outline btn-block" data-action="open-delete-dialog">申請刪除帳戶</button>';

    return {
      html: '<div class="page-pad stack">' +
        tRow('shareStage', '公開小朋友階段', '只顯示階段（例如 K3），唔顯示出生日期') +
        tRow('analytics', '匿名使用數據分析', '幫助改善產品體驗（本地開關示範）') +
        tRow('personalAds', '個人化活動推薦', '按興趣推薦附近課程（本地開關示範）') +
        '<div class="card stack"><div class="fs-16 fw-700">匯出我的資料</div>' + exportHtml +
          '<button type="button" class="btn btn-primary btn-block" data-action="export-my-data">匯出我的資料</button></div>' +
        '<div class="card stack">' + deleteHtml + '</div>' +
      '</div>',
      headerHtml: R.header({ title: '私隱設定', fallback: '/proto/me/settings' })
    };
  };
  R.actions['toggle-privacy-pref'] = el => {
    const k = el.dataset.value;
    R.state.privacyToggles[k] = !R.state.privacyToggles[k];
    R.renderApp({ keepScroll: true });
  };
  R.actions['export-my-data'] = () => {
    const payload = {
      notice: '本地示範匯出，不含真實個人資料',
      exportedAt: '2027-01-01T09:41:00+08:00',
      profile: { name: R.state.userProfileName, tier: R.state.userTier, lang: R.state.lang },
      children: R.state.childrenList.map(c => ({ id: c.id, name: c.name, stage: c.stageLabel })),
      wishVotesCount: R.state.votedIds.size,
      babyLogsCount: R.state.babyLogs.length,
      ordersCount: R.state.orders.length
    };
    R.state.exportPreview = JSON.stringify(payload, null, 2);
    R.renderApp({ keepScroll: true });
    R.toast('已生成本地資料匯出預覽');
  };
  R.actions['open-delete-dialog'] = () => R.openDialog('deleteAccount');
  R.dialogRenderers.deleteAccount = () => R.dialogShell('確定申請刪除帳戶？',
    '<p>提交後會進入「處理中」狀態（示範）。呢個操作只改變本地狀態。</p>',
    '<button type="button" class="btn btn-outline" data-action="close-overlay">取消</button><button type="button" class="btn btn-danger" data-action="confirm-delete-account">確定申請</button>');
  R.actions['confirm-delete-account'] = () => {
    R.state.deletePending = true;
    R.state.deleteRequestedAt = F.meta.todayLabel + ' ' + R.nowHHMM();
    R.closeOverlay();
    R.renderApp({ keepScroll: true });
    R.toast('已提交刪除申請（示範狀態：處理中）');
  };
  R.actions['cancel-delete-account'] = () => {
    R.state.deletePending = false;
    R.state.deleteRequestedAt = '';
    R.renderApp({ keepScroll: true });
    R.toast('已撤回刪除申請');
  };

  V.languageSetting = function () {
    const cur = R.state.lang;
    return {
      html: '<div class="page-pad stack">' +
        '<div class="card r24 stack">' +
          [['zh-HK', '繁體中文（香港）'], ['en', 'English']].map(([k, label]) =>
            '<button type="button" class="reaction-chip' + (cur === k ? ' selected' : '') + '" data-action="lang-pick-row" data-value="' + k + '" style="min-height:48px;display:flex;justify-content:space-between;">' +
            '<span>' + label + '</span><span>' + (cur === k ? '✓' : '') + '</span></button>').join('') +
        '</div>' +
        '<button type="button" class="btn btn-primary btn-block" data-action="lang-confirm">確定</button>' +
      '</div>',
      headerHtml: R.header({ title: '語言', fallback: '/proto/me/settings' })
    };
  };
  R.actions['lang-pick-row'] = el => { R.state.lang = el.dataset.value; R.renderApp({ keepScroll: true }); };
  R.actions['lang-confirm'] = () => R.navigate('/proto/me/settings', { fromBack: true });

  V.favorites = function () {
    const st = R.state;
    const f = st.favFilter || 'all';
    let items = st.favorites.map(id => {
      const c = F.courses.find(x => x.id === id);
      if (c) return { id, title: c.title, sub: c.orgName, go: '/proto/courses/course/' + c.id, expired: false };
      const a = F.activities.find(x => x.id === id);
      return { id, title: a.title, sub: a.dateRangeLabel, go: '/proto/play/' + a.id, expired: false };
    });
    if (f === 'expired') {
      items = [{ id: 'exp-demo', title: '秋日親子野餐日（已完結）', sub: '2026/10/01 · 活動已結束', go: '/proto/play/activities', expired: true }];
    }
    return {
      html: '<div class="page-pad stack">' +
        '<div class="chip-row">' +
          '<button type="button" class="chip' + (f === 'all' ? ' selected' : '') + '" data-action="fav-filter" data-value="all">全部</button>' +
          '<button type="button" class="chip' + (f === 'expired' ? ' selected' : '') + '" data-action="fav-filter" data-value="expired">已失效示例</button>' +
        '</div>' +
        (items.length ? items.map(it => '<div class="card row-between"><div style="flex:1;"><div class="row-wrap"><span class="badge ' + (it.expired ? 'gray' : 'peach') + '">' + (it.expired ? '已失效' : '收藏中') + '</span></div>' +
          '<div class="fs-14 fw-700 lh" style="margin-top:6px;">' + esc(it.title) + '</div><div class="fs-12 muted">' + esc(it.sub) + '</div></div>' +
          '<div class="row" style="gap:4px;"><a href="#' + it.go + '" class="text-btn">詳情</a>' +
          (!it.expired ? '<button type="button" class="text-btn danger" data-action="remove-fav" data-value="' + it.id + '">移除</button>' : '') + '</div></div>').join('') :
          R.emptyCard('收藏夾空空如也', '去課程或活動詳情撳「收藏」，就會喺呢度見到。')) +
      '</div>',
      headerHtml: R.header({ title: '我的收藏', fallback: '/proto/me' })
    };
  };
  R.actions['fav-filter'] = el => { R.state.favFilter = el.dataset.value; R.renderApp({ keepScroll: true }); };
  R.actions['remove-fav'] = el => {
    R.state.favorites = R.state.favorites.filter(id => id !== el.dataset.value);
    R.renderApp({ keepScroll: true });
    R.toast('已從收藏移除');
  };

  V.familyMembers = function () {
    const kids = R.state.childrenList.filter(c => c.isHousehold);
    const people = [
      { name: R.state.userProfileName, role: '爸爸／媽媽・主帳戶', initial: 'A', tint: 'coral' },
      ...kids.map(c => ({ name: c.name, role: '小朋友 · ' + c.stageLabel, initial: c.name.slice(0, 1), tint: c.tint || 'lavender', id: c.id })),
      { name: 'Siti', role: '工人姐姐・照顧者', initial: 'S', tint: 'mint' }
    ];
    return {
      html: '<div class="page-pad stack">' +
        people.map(p => '<div class="card row-between">' +
          '<div class="row"><span class="avatar tint-' + p.tint + '">' + esc(p.initial) + '</span>' +
          '<div><div class="fs-16 fw-700">' + esc(p.name) + '</div><div class="fs-12 muted">' + esc(p.role) + '</div></div></div>' +
          (p.id ? '<a href="#/proto/me/children/' + p.id + '" class="text-btn">檔案 ›</a>' : '<span class="badge green">在家庭中</span>') + '</div>').join('') +
        '<a href="#/proto/me/family/invite" class="btn btn-primary btn-block">＋ 邀請家人加入</a>' +
      '</div>',
      headerHtml: R.header({ title: '家庭成員', fallback: '/proto/me' })
    };
  };

  V.familyInvite = function () {
    const roles = ['伴侶', '爺爺嫲嫲', '工人姐姐', '其他照顧者'];
    const role = R.state.familyInviteRole || '伴侶';
    const link = R.state.familyInviteLink;
    return {
      html: '<div class="page-pad stack">' +
        '<div class="card stack">' +
          '<label class="field-label" style="margin-top:0;">邀請角色</label>' +
          '<div class="choice-grid">' + roles.map(r => '<button type="button" class="choice-btn' + (role === r ? ' selected' : '') + '" data-action="family-invite-role" data-value="' + r + '">' + (role === r ? '✓ ' : '') + r + '</button>').join('') + '</div>' +
          '<label class="field-label">對方稱呼（選填）</label><input class="input" placeholder="例如：爸爸、Siti" id="family-invite-name">' +
          '<label class="field-label">聯絡電話（選填，示範用）</label><input class="input" placeholder="+852 9000 0000" id="family-invite-phone">' +
          '<button type="button" class="btn btn-primary btn-block" data-action="generate-family-invite">產生邀請連結</button>' +
        '</div>' +
        (link ? '<div class="card stack" style="background:var(--peach-soft);"><div class="fs-14 fw-700">邀請連結已產生（' + esc(role) + '）</div>' +
          '<div class="code-box" style="background:var(--surface-card);">' + esc(link) + '</div>' +
          '<button type="button" class="btn btn-secondary btn-block" data-action="copy-family-link">複製連結</button>' +
          '<div class="fs-12 muted">呢個係本機假連結，唔會真正發送邀請。</div></div>' : '') +
      '</div>',
      headerHtml: R.header({ title: '邀請家人', fallback: '/proto/me' })
    };
  };
  R.actions['family-invite-role'] = el => { R.state.familyInviteRole = el.dataset.value; R.renderApp({ keepScroll: true }); };
  R.actions['generate-family-invite'] = () => {
    const suffix = Math.random().toString(36).slice(2, 8);
    R.state.familyInviteLink = 'https://example.invalid/join/' + (suffix || 'demo123');
    R.renderApp({ keepScroll: true });
    R.toast('已產生本地示範邀請連結');
  };
  R.actions['copy-family-link'] = () => {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      try { const p = navigator.clipboard.writeText(R.state.familyInviteLink); if (p && p.catch) p.catch(() => {}); } catch (e) {}
    }
    R.toast('已複製邀請連結（示範）');
  };

  V.referral = function () {
    return {
      html: '<div class="page-pad stack">' +
        '<div class="card r24" style="background:linear-gradient(135deg, var(--peach-action-bg), var(--surface-card)); text-align:center; padding:var(--s32) var(--s20);">' +
          '<div class="fs-28 fw-700 ink-accent">邀請好友 一齊賺米星</div>' +
          '<p class="fs-14 muted lh" style="margin-top:var(--s12);">每成功邀請一位朋友加入 Aimeee，雙方都可以獲得米星獎賞（本地示範活動）。</p>' +
          '<img src="assets/eee_fab.png" alt="eee" style="width:112px;height:112px;margin:var(--s16) auto;">' +
        '</div>' +
        '<div class="card stack" style="text-align:center;">' +
          '<div class="fs-13 muted">你嘅專屬邀請碼</div>' +
          '<div class="fs-34 fw-700" style="letter-spacing:4px;">DEMO88</div>' +
          '<button type="button" class="btn btn-primary btn-block" data-action="copy-referral-code">複製邀請碼</button>' +
        '</div>' +
        '<a href="#/proto/invite/records" class="card row-between"><span class="fs-14 fw-600">查看邀請紀錄</span><span class="ink-accent fw-700">›</span></a>' +
      '</div>',
      headerHtml: R.header({ title: '邀請好友', fallback: '/proto/me' })
    };
  };
  R.actions['copy-referral-code'] = () => {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      try { const p = navigator.clipboard.writeText('DEMO88'); if (p && p.catch) p.catch(() => {}); } catch (e) {}
    }
    R.toast('已複製邀請碼 DEMO88');
  };

  V.referralRecords = function () {
    const rows = [
      { name: '好友 C***n', status: '已註冊', bonus: '+100 米星', date: '2026/12/28' },
      { name: '好友 K***y', status: '已註冊', bonus: '+100 米星', date: '2026/12/20' },
      { name: '好友 W***g', status: '待完成首次登入', bonus: '待發放', date: '2027/01/01' }
    ];
    return {
      html: '<div class="page-pad stack">' + rows.map(r =>
        '<div class="card row-between"><div><div class="fs-14 fw-700">' + r.name + '</div><div class="fs-12 muted">' + r.date + ' · ' + r.status + '</div></div><span class="badge ' + (r.bonus.startsWith('+') ? 'green' : 'gray') + '">' + r.bonus + '</span></div>').join('') + '</div>',
      headerHtml: R.header({ title: '邀請紀錄', fallback: '/proto/invite' })
    };
  };

  V.documents = function () {
    const cat = R.state.docCategory || 'all';
    const cats = ['all'].concat(Array.from(new Set(R.state.documents.map(d => d.category))));
    const list = R.state.documents.filter(d => cat === 'all' || d.category === cat);
    return {
      html: '<div class="page-pad stack">' +
        '<div class="chip-row">' + cats.map(c => '<button type="button" class="chip' + (cat === c ? ' selected' : '') + '" data-action="doc-cat" data-value="' + esc(c) + '">' + (c === 'all' ? '全部' : esc(c)) + '</button>').join('') + '</div>' +
        '<button type="button" class="btn btn-primary btn-block" data-action="open-sheet" data-sheet="addDocument">＋ 新增文件</button>' +
        list.map(d => '<div class="card row-between"><div class="row"><div class="menu-icon">' + R.icon('file') + '</div><div><div class="fs-14 fw-700">' + esc(d.title) + '</div><div class="fs-12 muted">' + esc(d.category) + ' · 更新 ' + esc(d.updatedLabel) + '</div></div></div>' +
          '<button type="button" class="text-btn" data-action="toast" data-value="本地原型只展示文件卡（無真實檔案）">查看</button></div>').join('') +
      '</div>',
      headerHtml: R.header({ title: '我的文件', fallback: '/proto/me' })
    };
  };
  R.actions['doc-cat'] = el => { R.state.docCategory = el.dataset.value; R.renderApp({ keepScroll: true }); };
  R.sheetRenderers.addDocument = () => R.sheetShell('新增文件',
    R.fieldInput('文件名稱', 'docTitle', '例如：幼稚園面試通知') +
    R.fieldInput('分類', 'docCategory', '例如：學校文件') +
    '<button type="button" class="btn btn-primary btn-block" style="margin-top:var(--s16);" data-action="add-document-save">儲存文件</button>');
  R.actions['add-document-save'] = () => {
    const title = (R.state.sheetForm.docTitle || '').trim();
    if (!title) { R.toast('請輸入文件名稱'); return; }
    R.state.documents.unshift({ id: 'doc-' + R.nextSeq(), title, category: (R.state.sheetForm.docCategory || '').trim() || '其他', updatedLabel: '2027/01/01' });
    R.closeOverlay();
    R.renderApp({ keepScroll: true });
    R.toast('已加入文件');
  };

  /* Children profiles */
  V.childrenList = function () {
    return {
      html: '<div class="page-pad stack">' +
        R.state.childrenList.map(c =>
          '<a href="#/proto/me/children/' + c.id + '" class="card r24" style="display:block;">' +
          '<div class="row-between"><div class="row"><span class="avatar lg tint-' + (c.tint || 'coral') + '">' + esc(c.name.slice(0, 1)) + '</span>' +
          '<div><div class="fs-18 fw-700">' + esc(c.name) + '</div><div class="fs-13 muted">' + esc(c.ageLabel) + '</div></div></div>' +
          '<span class="badge ' + (c.isHousehold ? 'green' : 'amber') + '">' + (c.isHousehold ? '家庭成員' : '非家庭成員') + '</span></div>' +
          '<div class="row-between" style="margin-top:var(--s12);"><span class="chip selected" style="min-height:28px;font-size:var(--fs-12);padding:2px 10px;">' + esc(c.stageLabel) + '</span><span class="text-btn">查看檔案 ›</span></div></a>'
        ).join('') +
        '<a href="#/proto/me/child" class="card" style="border:1.5px dashed var(--chip-selected-border); text-align:center; display:block; background:var(--peach-soft);">' +
          '<div class="fs-16 fw-700 ink-accent">＋ 添加孩子資料</div><div class="fs-12 muted" style="margin-top:4px;">建立檔案方便報名活動同記錄成長</div></a>' +
      '</div>',
      headerHtml: R.header({ title: '孩子檔案', fallback: '/proto/me' })
    };
  };

  V.childForm = function (route) {
    const editId = route.query.child;
    const editChild = editId ? R.state.childrenList.find(c => c.id === editId) : null;
    if (!R.state.childForm || R.state.childFormFor !== (editId || 'new')) {
      R.state.childFormFor = editId || 'new';
      R.state.childForm = editChild ? {
        name: editChild.name, dob: editChild.dobLabel || '2024-01-15', stage: editChild.stageLabel || '幼稚園 K3', gender: editChild.gender || '女仔', note: editChild.note || ''
      } : { name: '', dob: '2024-01-15', stage: '幼稚園 K3', gender: '女仔', note: '' };
    }
    const f = R.state.childForm;
    const stages = ['嬰兒', '幼兒班 PN', '幼稚園 K3', '小學一年級'];
    const dobs = [['2024-01-15', '2024 年 1 月'], ['2023-08-20', '2023 年 8 月'], ['2026-08-13', '2026 年 8 月']];
    return {
      html: '<div class="page-pad stack">' +
        '<div class="card stack">' +
          '<label class="field-label" style="margin-top:0;">孩子姓名 *</label>' +
          '<input class="input" id="child-name-input" placeholder="請輸入孩子姓名" value="' + esc(f.name) + '" data-input="childFormName">' +
          '<label class="field-label">出生日期（示範選擇）</label>' +
          '<div class="chip-row">' + dobs.map(([d, l]) => '<button type="button" class="chip' + (f.dob === d ? ' selected' : '') + '" data-action="child-form-set" data-field="dob" data-value="' + d + '">' + l + '</button>').join('') + '</div>' +
          '<label class="field-label">就學階段</label>' +
          '<div class="chip-row">' + stages.map(s => '<button type="button" class="chip' + (f.stage === s ? ' selected' : '') + '" data-action="child-form-set" data-field="stage" data-value="' + s + '">' + s + '</button>').join('') + '</div>' +
          '<label class="field-label">性別</label>' +
          '<div class="grid-2">' + [['女仔', 'lavender'], ['男仔', 'coral']].map(([g, tint]) =>
            '<button type="button" class="card soft" style="text-align:center;border:1.5px solid ' + (f.gender === g ? 'var(--chip-selected-border)' : 'var(--hairline-cool)') + ';background:var(--tint-bg,var(--peach-soft));" data-action="child-form-set" data-field="gender" data-value="' + g + '">' +
            '<span class="avatar tint-' + tint + '" style="margin:0 auto var(--s8);">' + (g === '女仔' ? '♀' : '♂') + '</span>' +
            '<div class="fs-14 fw-700">' + (f.gender === g ? '✓ ' : '') + g + '</div></button>').join('') + '</div>' +
          '<label class="field-label">備註（選填）</label>' +
          '<input class="input" placeholder="例如：對花生敏感（示範）" value="' + esc(f.note) + '" data-input="childFormNote">' +
        '</div>' +
        '<button type="button" class="btn btn-primary btn-block btn-lg" data-action="save-child">儲存孩子資料</button>' +
      '</div>',
      headerHtml: R.header({ title: editChild ? '編輯孩子資料' : '新增孩子資料', fallback: '/proto/me/children' })
    };
  };
  R.inputHandlers.childFormName = v => { if (R.state.childForm) R.state.childForm.name = v; };
  R.inputHandlers.childFormNote = v => { if (R.state.childForm) R.state.childForm.note = v; };
  R.actions['child-form-set'] = el => {
    if (R.state.childForm) R.state.childForm[el.dataset.field] = el.dataset.value;
    R.renderApp({ keepScroll: true });
  };
  R.actions['save-child'] = () => {
    const f = R.state.childForm || {};
    const name = (f.name || '').trim();
    if (!name) { R.toast('請填寫孩子姓名先'); return; }
    const tint = f.gender === '男仔' ? 'coral' : 'lavender';
    if (R.state.childFormFor && R.state.childFormFor !== 'new') {
      const c = R.state.childrenList.find(x => x.id === R.state.childFormFor);
      if (c) Object.assign(c, { name, dobLabel: f.dob, gender: f.gender, stageLabel: f.stage, note: f.note, tint });
    } else {
      R.state.childrenList.push({
        id: 'c-user-' + R.nextSeq(), name, ageLabel: '3歲・' + f.gender, gender: f.gender,
        dobLabel: f.dob, stageLabel: f.stage, isHousehold: true, tint, note: f.note
      });
    }
    R.state.childForm = null;
    R.navigate('/proto/me/children', { replace: true });
    R.toast('已儲存「' + name + '」嘅資料');
  };

  V.childDetail = function (route, params) {
    const id = params.id || route.query.child;
    const c = R.state.childrenList.find(x => x.id === id) || R.state.childrenList[0];
    const tab = route.query.tab || 'basic';
    let body = '';
    if (tab === 'basic') {
      body = '<div class="card"><table class="info-table">' +
        '<tr><td>姓名</td><td class="fw-600">' + esc(c.name) + '</td></tr><tr><td>年齡</td><td>' + esc(c.ageLabel) + '</td></tr>' +
        '<tr><td>性別</td><td>' + esc(c.gender) + '</td></tr><tr><td>出生日期</td><td>' + esc(c.dobLabel || '—') + '</td></tr>' +
        '<tr><td>就學階段</td><td>' + esc(c.stageLabel) + '</td></tr></table>' +
        '<a href="#/proto/me/child?child=' + c.id + '" class="btn btn-outline btn-block" style="margin-top:var(--s12);">編輯基本資料</a></div>';
    } else if (tab === 'activities') {
      body = '<div class="stack">' + R.state.orders.map(o =>
        '<a href="#/proto/matches/orders/' + o.id + '" class="card row-between" style="display:flex;"><div><div class="fs-14 fw-700">' + esc(o.title) + '</div><div class="fs-12 muted">' + esc(o.dateLabel) + '</div></div><span class="badge peach">' + VSTATE_LABEL_SAFE(o.voucherState) + '</span></a>').join('') + '</div>';
    } else {
      body = '<div class="stack">' + R.state.certificates.map(cf =>
        '<a href="#/proto/matches/mine/certs/' + cf.id + '" class="card row-between" style="display:flex;"><div class="fs-14 fw-700">' + esc(cf.title) + '</div><span class="badge ' + (cf.claimState === 'claimed' ? 'green' : 'amber') + '">' + (cf.claimState === 'claimed' ? '已領取' : '待領取') + '</span></a>').join('') + '</div>';
    }
    return {
      html: '<div class="page-pad stack">' +
        '<div class="card r24 row-between" style="background:var(--peach-soft);">' +
          '<div class="row"><span class="avatar xl tint-' + (c.tint || 'coral') + '">' + esc(c.name.slice(0, 1)) + '</span>' +
          '<div><div class="fs-22 fw-700">' + esc(c.name) + '</div><div class="fs-13 muted">' + esc(c.ageLabel) + '</div><div class="badge green" style="margin-top:6px;">資料完整</div></div></div>' +
        '</div>' +
        R.seg([{ key: 'basic', label: '基本資料' }, { key: 'activities', label: '報名活動' }, { key: 'certificates', label: '證書記錄' }], tab, 'child-detail-tab', 'small') +
        body +
      '</div>',
      headerHtml: R.header({ title: '孩子檔案', fallback: '/proto/me/children' })
    };
  };
  function VSTATE_LABEL_SAFE(s) { return { unused: '待使用', used: '已使用', expired: '已失效' }[s] || s; }
  R.actions['child-detail-tab'] = el => {
    const cur = R.currentRoute();
    const id = cur.params.id || 'c1';
    R.navigate('/proto/me/children/' + id + '?tab=' + el.dataset.value, { replace: true });
  };

  V.familyReport = function () {
    const hasResult = R.state.familyReportGenerated;
    return {
      html: '<div class="page-pad stack">' +
        '<div class="row-between"><span class="fs-13 muted">報告狀態預覽</span>' +
        '<button type="button" class="btn btn-outline btn-sm" data-action="toggle-family-report">' + (hasResult ? '睇返未有結果狀態' : '已有結果預覽') + '</button></div>' +
        (hasResult
          ? '<div class="card stack"><div class="badge peach">成人與家庭觀察總覽（示範）</div><h2 class="fs-20 fw-700">Agnes 嘅家庭優勢方向</h2>' +
            '<p class="fs-13 muted lh">以下係傾向與觀察角度，唔係固定標籤。每個家庭都可以按日常相處調整節奏。</p>' +
            [['探索力與好奇心', 86], ['表達與創造力', 78], ['同理與共感力', 92]].map(([t, v]) =>
              '<div><div class="row-between fs-14 fw-600"><span>' + t + '</span><span>' + v + '%</span></div><div class="progress-track" style="margin-top:6px;"><div class="progress-fill" style="width:' + v + '%;"></div></div></div>').join('') +
          '</div>'
          : '<div class="card stack" style="text-align:center;padding:var(--s32) var(--s20);">' +
            '<img src="assets/me_report.png" alt="" style="width:128px;height:104px;object-fit:contain;margin:0 auto;">' +
            '<div class="fs-20 fw-700">未有測試結果</div><p class="fs-13 muted lh">完成家庭小測驗或者生成示範報告，了解屋企嘅相處優勢。</p>' +
            '<button type="button" class="btn btn-primary btn-block" data-action="generate-family-report">創建專屬天賦報告</button></div>') +
      '</div>',
      headerHtml: R.header({ title: '我家庭嘅報告', fallback: '/proto/me' })
    };
  };
  R.actions['generate-family-report'] = () => { R.state.familyReportGenerated = true; R.renderApp({ keepScroll: true }); R.toast('已生成示範家庭報告'); };
  R.actions['toggle-family-report'] = () => { R.state.familyReportGenerated = !R.state.familyReportGenerated; R.renderApp({ keepScroll: true }); };

  V.contact = function () {
    return {
      html: '<div class="page-pad stack">' +
        '<div class="contact-banner"><div><div class="fs-20 fw-700">我們很在意你的想法</div><p class="fs-13 muted lh" style="margin-top:6px;">辦公時間：星期一至五 10:00–18:00</p></div><img src="assets/me_contact.png" alt=""></div>' +
        '<div class="card stack"><div class="fs-16 fw-700">WhatsApp 客服</div><p class="fs-13 muted lh">有咩想問或者建議，可以直接喺 WhatsApp 同我哋講。</p><button type="button" class="wa-btn" data-action="toast" data-value="示範：將開啟 WhatsApp">聯繫我們</button></div>' +
        '<a href="#/proto/wishes?tab=form" class="btn btn-outline btn-block">去「改善意見」提議 ›</a>' +
      '</div>',
      headerHtml: R.header({ title: '聯繫我們', fallback: '/proto/me' })
    };
  };

  V.about = function () {
    return {
      html: '<div class="page-pad stack">' +
        '<div class="card r24" style="text-align:center;padding:var(--s32);"><div class="fs-34 fw-700 ink-accent">Aimeee</div><div class="fs-13 muted" style="margin-top:var(--s8);">版本 1.0 Reference（本地原型）</div></div>' +
        '<div class="card stack"><div class="fs-16 fw-700">關於呢個 Reference UI</div><p class="fs-13 muted lh">呢個係純 HTML／CSS／原生 JavaScript 製作嘅可點擊參考介面，全部資料都係本地假資料，唔連接任何伺服器、唔收集個人資料，亦唔會進行真實付款。</p></div>' +
      '</div>',
      headerHtml: R.header({ title: '關於Aimeee', fallback: '/proto/me/settings' })
    };
  };

  /* Sign in */
  V.signIn = function () {
    const st = R.state;
    const otpSent = st.otpSent;
    const consent = st.signInConsent;
    const code = st.otpCode || '';
    const html = '<div class="page-pad stack-lg" style="padding-top:var(--s32);">' +
      '<div style="text-align:center;"><div class="fs-34 fw-700 ink-accent" style="font-size:var(--fs-34);">Aimeee</div>' +
      '<p class="fs-14 muted" style="margin-top:var(--s8);">同家人一齊，記低每一段成長</p></div>' +
      '<div class="card stack">' +
        '<label class="field-label" style="margin-top:0;">手機號碼</label>' +
        '<input class="input" value="+852 9000 0001" id="signin-phone" aria-label="手機號碼">' +
        '<button type="button" class="btn btn-outline btn-block" data-action="signin-send-otp">' + (otpSent ? '重新發送驗證碼' : '發送驗證碼') + '</button>' +
        (otpSent ? '<div class="privacy-box">示範驗證碼：000000</div>' +
          '<div class="row"><input class="input" placeholder="輸入 6 位驗證碼" value="' + esc(code) + '" data-input="otpCode" style="flex:1;letter-spacing:6px;"><button type="button" class="btn btn-secondary" data-action="signin-fill-otp">一鍵填入</button></div>' : '') +
        '<button type="button" class="row" style="align-items:flex-start;text-align:left;gap:var(--s8);margin-top:var(--s4);" data-action="signin-toggle-consent">' +
          '<span style="width:20px;height:20px;border-radius:6px;border:1.5px solid ' + (consent ? 'var(--cta-start)' : 'var(--chip-plain-border)') + ';background:' + (consent ? 'var(--cta-start)' : 'var(--surface-card)') + ';color:var(--white);display:inline-flex;align-items:center;justify-content:center;font-size:var(--fs-12);flex-shrink:0;">' + (consent ? '✓' : '') + '</span>' +
          '<span class="fs-13 lh">我已閱讀並同意服務條款及私隱政策</span></button>' +
        '<button type="button" class="btn btn-primary btn-lg btn-block" ' + (!consent ? 'disabled' : '') + ' data-action="signin-submit">登入（示範）</button>' +
      '</div>' +
      '<div class="row" style="justify-content:center;gap:var(--s12);">' +
        '<button type="button" class="btn btn-outline btn-sm" data-action="toast" data-value="示範環境不支援 Apple 登入">Apple</button>' +
        '<button type="button" class="btn btn-outline btn-sm" data-action="toast" data-value="示範環境不支援 Google 登入">Google</button>' +
      '</div>' +
      '<div class="fs-12 muted" style="text-align:center;">第三方登入按鈕只作版面參考，請用上方模擬手機登入。</div>' +
    '</div>';
    return { html, headerHtml: R.header({ title: '登入 Aimeee', back: false, noHub: false, rightHtml: '<a href="#/proto/home" class="pill-link ghost">先睇首頁</a>' }) };
  };
  R.inputHandlers.otpCode = v => { R.state.otpCode = v; };
  R.actions['signin-send-otp'] = () => { R.state.otpSent = true; R.renderApp({ keepScroll: true }); R.toast('示範驗證碼已生成：000000'); };
  R.actions['signin-fill-otp'] = () => { R.state.otpCode = '000000'; R.renderApp({ keepScroll: true }); };
  R.actions['signin-toggle-consent'] = () => { R.state.signInConsent = !R.state.signInConsent; R.renderApp({ keepScroll: true }); };
  R.actions['signin-submit'] = () => {
    if (!R.state.signInConsent) return;
    if (R.state.otpSent && (R.state.otpCode || '') !== '000000') { R.toast('請填入示範驗證碼 000000'); return; }
    R.state.loggedIn = true;
    R.navigate('/proto/home', { replace: true });
    R.toast('登入成功（示範）');
  };
})(window.RefApp);
