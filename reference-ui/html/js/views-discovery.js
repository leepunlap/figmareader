window.RefApp = window.RefApp || {};
(function (R) {
  const V = R.Views = R.Views || {};
  const F = window.FAKE_DATA;
  const esc = s => R.esc(s);
  const clean = s => String(s || '').replace(/点心/g, '點心').replace(/报名/g, '報名');
  R.cleanText = clean;

  const ORGS = [];
  F.courses.forEach(c => {
    let o = ORGS.find(x => x.name === c.orgName);
    if (!o) { o = { id: 'org' + ORGS.length, name: c.orgName, courses: [] }; ORGS.push(o); }
    o.courses.push(c);
  });
  R.getOrgs = () => ORGS;

  function findCourse(id) { return F.courses.find(c => c.id === id) || F.courses[0]; }
  function findActivity(id) { return F.activities.find(a => a.id === id) || F.activities[0]; }
  function findMatch(id) { return F.matches.find(m => m.id === id) || F.matches[0]; }

  function matchDistrict(districtVal, districtField) {
    if (!districtVal || districtVal === 'all') return true;
    if (districtVal === 'hk_island') return ['central_and_western', 'wan_chai', 'eastern', 'southern'].includes(districtField);
    return districtField === districtVal;
  }

  V.courses = function (route) {
    const st = R.state;
    if (['org', 'course', 'activity'].includes(route.query.tab)) st.courseTab = route.query.tab;
    const tab = st.courseTab || 'org';
    const dist = st.courseDistrict || 'all';
    const filteredCourses = F.courses.filter(c => matchDistrict(dist, c.district));
    const filteredActs = F.activities.filter(a => matchDistrict(dist, a.district));

    let content = '';
    if (tab === 'org') {
      const orgs = ORGS.filter(o => o.courses.some(c => matchDistrict(dist, c.district)));
      content = orgs.map(o => {
        const count = o.courses.filter(c => matchDistrict(dist, c.district)).length;
        return '<a href="#/proto/courses/org/' + o.id + '" class="card row-between" style="display:flex;">' +
          '<div class="row"><div class="menu-icon">' + R.icon('school') + '</div>' +
          '<div><div class="fs-16 fw-700">' + esc(o.name) + '</div>' +
          '<div class="fs-12 muted" style="margin-top:2px;">' + count + ' 個精選課程 · 已認證機構</div></div></div>' +
          '<span class="ink-accent">›</span></a>';
      }).join('') || R.emptyCard('呢個地區暫時未有機構', '試下揀其他地區，或者清除篩選睇晒全部機構。');
    } else if (tab === 'course') {
      content = '<div class="grid-2">' + filteredCourses.map(R.courseCard).join('') + '</div>' +
        (filteredCourses.length ? '' : '<div style="margin-top:var(--s12);">' + R.emptyCard('呢個地區暫時未有課程', '清除地區篩選睇返全部課程。') + '</div>');
    } else {
      content = '<div class="stack">' + filteredActs.map(R.activityCard).join('') + '</div>' +
        (filteredActs.length ? '' : '<div style="margin-top:var(--s12);">' + R.emptyCard('呢個地區暫時未有活動', '清除地區篩選睇返全部活動。') + '</div>');
    }

    const distLabel = dist === 'all' ? '全部地區' : dist === 'hk_island' ? '港島' : R.districtLabel(dist);
    const html = '<div class="page-pad stack">' +
      '<div class="card soft" style="background:var(--page-bg-warm);">' +
        R.seg([
          { key: 'org', label: '機構' }, { key: 'course', label: '課程' }, { key: 'activity', label: '活動' }
        ], tab, 'courses-tab', 'small') +
        '<div class="row-between" style="margin-top:var(--s12);">' +
          '<div class="chip-row">' +
            '<button type="button" class="chip' + (dist !== 'all' ? ' selected' : '') + '" data-action="open-play-sheet" data-value="courseDistrict">地區：' + esc(distLabel) + ' ▾</button>' +
            R.chip('全部', dist === 'all', 'course-district', 'all') +
            R.chip('中西區', dist === 'central_and_western', 'course-district', 'central_and_western') +
            R.chip('港島', dist === 'hk_island', 'course-district', 'hk_island') +
          '</div>' +
        '</div>' +
        '<div class="fs-12 muted" style="margin-top:var(--s8);">中西區包含 central_and_western 課程；可按地區即時過濾。</div>' +
      '</div>' +
      '<div class="row-wrap">' +
        '<a href="#/proto/courses/compare?a=cs1&b=cs2" class="pill-link ghost">課程比較 ›</a>' +
        '<a href="#/proto/schools" class="pill-link">學校搜尋 ›</a>' +
        '<a href="#/proto/matches" class="pill-link">比賽資訊 ›</a>' +
      '</div>' +
      content +
    '</div>';
    return { html, headerHtml: R.header({ title: '發現', sub: '機構・課程・活動・學校', back: false, fallback: '/proto/home' }) };
  };
  R.actions['courses-tab'] = el => {
    R.state.courseTab = el.dataset.value;
    R.navigate('/proto/courses?tab=' + el.dataset.value, { replace: true });
  };
  R.actions['course-district'] = el => {
    R.state.courseDistrict = el.dataset.value;
    R.renderApp({ keepScroll: true });
  };

  V.courseDetail = function (route, params) {
    const c = findCourse(params.id || route.query.id);
    const org = ORGS.find(o => o.name === c.orgName) || ORGS[0];
    const tab = route.query.tab || R.state.courseDetailTab || 'info';
    const listPrice = Math.round(c.priceHkd * 1.2);
    let body = '';
    if (tab === 'info') {
      body = '<div class="card stack"><div class="fs-18 fw-700">課程簡介</div>' +
        '<p class="fs-14 lh muted">由「' + esc(c.orgName) + '」設計嘅' + esc(c.category) + '課程，主打' + esc(c.tag) + '。導師會按小朋友年齡同興趣分組，循序漸進建立信心（本地示範介紹文字）。</p>' +
        '<div class="row-wrap"><span class="badge peach">' + esc(c.tag) + '</span><span class="badge lavender">' + esc(c.category) + '</span><span class="badge sky">' + esc(R.districtLabel(c.district)) + '</span></div>' +
        '<table class="info-table"><tr><td>上課地區</td><td>' + esc(R.districtLabel(c.district)) + '</td></tr><tr><td>課堂節數</td><td>共 ' + c.lessonCount + ' 節</td></tr><tr><td>適合對象</td><td>3–10 歲小朋友（按程度分組）</td></tr></table></div>';
    } else if (tab === 'schedule') {
      const rows = ['第 1–2 節：認識工具與基礎練習', '第 3–5 節：分組小創作與技巧訓練', '第 6–8 節：主題作品製作', '第 9–' + c.lessonCount + ' 節：作品完成與分享'];
      body = '<div class="stack">' + rows.map((r, i) => '<div class="card row-between"><div><div class="fs-14 fw-700">' + esc(r) + '</div><div class="fs-13 muted" style="margin-top:4px;">' + esc(c.scheduleText) + '</div></div><span class="badge peach">第 ' + (i + 1) + ' 單元</span></div>').join('') + '</div>';
    } else {
      body = '<div class="card stack"><div class="row-between"><div class="fs-16 fw-700">' + esc(c.orgName) + '</div><span class="badge green">✓ 已認證機構</span></div>' +
        '<p class="fs-13 muted lh">本地示範機構介紹：專注兒童興趣培養與小班教學，提供安全舒適嘅學習空間。</p>' +
        '<a href="#/proto/courses/org/' + org.id + '" class="btn btn-outline btn-block">查看機構主頁 ›</a></div>';
    }
    const html = '<div class="page-pad stack">' +
      '<div class="detail-hero">' +
        '<div class="row-wrap" style="justify-content:space-between;"><span class="badge" style="background:rgba(255,255,255,0.2);color:var(--white);">' + esc(c.tag) + '</span><span class="fs-13">HK$' + c.priceHkd + ' / ' + c.lessonCount + '節</span></div>' +
        '<div class="hero-price" style="margin-top:var(--s12);">HK$' + c.priceHkd + ' <span class="fs-16" style="font-weight:500;">/ ' + c.lessonCount + '節</span></div>' +
        '<div class="row-wrap" style="margin-top:var(--s8);"><span style="background:var(--surface-card);color:var(--accent-text);padding:4px 12px;border-radius:var(--r-pill);font-size:var(--fs-12);font-weight:700;">HK$' + c.perLessonHkd + '/節</span><span class="strike">原價 HK$' + listPrice + '</span></div>' +
        '<h2 class="fs-22 fw-700" style="margin-top:var(--s12);">' + esc(clean(c.title)) + '</h2>' +
        '<div class="fs-13" style="margin-top:var(--s4);">「' + esc(c.tag) + '」・' + esc(c.orgName) + '</div>' +
      '</div>' +
      R.seg([
        { key: 'info', label: '課程' }, { key: 'schedule', label: '課表' }, { key: 'org', label: '機構' }
      ], tab, 'course-detail-tab', 'small') +
      body +
      '<div class="row-wrap"><a href="#/proto/courses/compare?a=' + c.id + '&b=' + (F.courses.find(x => x.id !== c.id) || c).id + '" class="pill-link">同其他課程比較 ›</a></div>' +
    '</div>';
    const footer = R.detailFooter('<button type="button" class="btn btn-outline" data-action="toast" data-value="已加入收藏清單（示範）">收藏</button><button type="button" class="btn btn-primary btn-lg" style="flex:1;" data-go="/proto/courses/course/' + c.id + '/enroll">立即預約</button>');
    return { html, headerHtml: R.header({ title: '課程詳情', fallback: '/proto/courses' }), bottomHtml: footer, ownFooter: true };
  };
  R.actions['course-detail-tab'] = el => {
    R.state.courseDetailTab = el.dataset.value;
    R.renderApp({ keepScroll: true });
  };

  V.orgDetail = function (route, params) {
    const num = String(params.id || route.query.id || 'org0').replace('org', '');
    const org = ORGS[Number(num)] || ORGS.find(o => o.id === params.id) || ORGS[0];
    const tab = R.state.orgTab || 'course';
    const acts = F.activities.filter(a => a.orgName === org.name);
    const body = tab === 'course'
      ? '<div class="grid-2">' + org.courses.map(R.courseCard).join('') + '</div>'
      : '<div class="stack">' + (acts.length ? acts.map(R.activityCard).join('') : F.activities.slice(0, 2).map(R.activityCard).join('')) + '</div>';
    return {
      html: '<div class="page-pad stack">' +
        '<div class="card r24" style="background:var(--peach-soft); border-color:var(--hairline);">' +
          '<div class="row"><div class="menu-icon" style="width:52px;height:52px;">' + R.icon('school') + '</div>' +
          '<div><div class="fs-20 fw-700">' + esc(org.name) + '</div><div class="badge green" style="margin-top:4px;">✓ 已認證機構</div></div></div>' +
          '<p class="fs-13 muted lh" style="margin-top:var(--s12);">本地示範機構介紹：我哋相信每個小朋友都有自己嘅節奏，透過小班互動同豐富教具，讓學習變成開心嘅探索旅程。</p>' +
        '</div>' +
        R.seg([{ key: 'course', label: '課程' }, { key: 'activity', label: '活動' }], tab, 'org-tab', 'small') +
        body +
      '</div>',
      headerHtml: R.header({ title: '機構詳情', fallback: '/proto/courses?tab=org' })
    };
  };
  R.actions['org-tab'] = el => { R.state.orgTab = el.dataset.value; R.renderApp({ keepScroll: true }); };

  V.courseCompare = function (route) {
    const a = findCourse(route.query.a || 'cs1');
    const b = findCourse(route.query.b || 'cs2');
    const rows = [
      ['課程名稱', clean(a.title), clean(b.title)],
      ['機構', a.orgName, b.orgName],
      ['總價錢', 'HK$' + a.priceHkd, 'HK$' + b.priceHkd],
      ['每節平均', 'HK$' + a.perLessonHkd + '/節', 'HK$' + b.perLessonHkd + '/節'],
      ['節數', a.lessonCount + ' 節', b.lessonCount + ' 節'],
      ['地區', R.districtLabel(a.district), R.districtLabel(b.district)],
      ['時間', a.scheduleText, b.scheduleText],
      ['特色', a.tag, b.tag]
    ];
    return {
      html: '<div class="page-pad stack">' +
        '<div class="chip-row">' + F.courses.map(c => '<button type="button" class="chip' + (b.id === c.id ? ' selected' : '') + '" data-action="compare-b" data-value="' + c.id + '" data-a="' + a.id + '">右欄：' + esc(c.category) + '・' + esc(c.title.slice(0, 6)) + '…</button>').join('') + '</div>' +
        '<div class="card"><table class="info-table" style="table-layout:fixed;">' +
        '<thead><tr><th class="fs-13" style="width:22%;">項目</th><th class="fs-14" style="width:39%;">' + esc(a.category) + '</th><th class="fs-14" style="width:39%;">' + esc(b.category) + '</th></tr></thead><tbody>' +
        rows.map(r => '<tr><td style="width:22%;">' + r[0] + '</td><td style="width:39%;" class="fs-13">' + esc(r[1]) + '</td><td style="width:39%;" class="fs-13">' + esc(r[2]) + '</td></tr>').join('') +
        '</tbody></table></div>' +
        '<div class="grid-2"><a href="#/proto/courses/course/' + a.id + '" class="btn btn-outline">詳情 A</a><a href="#/proto/courses/course/' + b.id + '" class="btn btn-outline">詳情 B</a></div>' +
      '</div>',
      headerHtml: R.header({ title: '課程比較', fallback: '/proto/courses?tab=course' })
    };
  };
  R.actions['compare-b'] = el => R.navigate('/proto/courses/compare?a=' + el.dataset.a + '&b=' + el.dataset.value, { replace: true });

  /* Activities list & 4 filter sheets */
  function filteredActivities(route) {
    const st = R.state;
    if (route.query.empty === '1') return [];
    const f = st.playFilters;
    let list = F.activities.filter(a => {
      if (f.time === 'weekend' && !a.dateRangeLabel.includes('01/16')) return false;
      if (f.time === 'late' && !/(01\/2[3-9]|01\/3\d)/.test(a.dateRangeLabel)) return false;
      if (f.cat !== 'all' && a.category !== f.cat) return false;
      if (f.custom === 'registerable' && a.isRegisterable === false) return false;
      if (f.custom === 'budget' && a.priceHkd >= 300) return false;
      return true;
    });
    if (f.sort === 'priceAsc') list = list.slice().sort((a, b) => a.priceHkd - b.priceHkd);
    if (f.sort === 'priceDesc') list = list.slice().sort((a, b) => b.priceHkd - a.priceHkd);
    return list;
  }

  V.playActivities = function (route) {
    const st = R.state;
    const list = filteredActivities(route);
    const f = st.playFilters;
    const cats = ['all', '手作', '戶外', '音樂', '生活'];
    const html = '<div class="page-pad stack">' +
      '<div class="card soft" style="background:var(--page-bg-warm);">' +
        '<div class="grid-4">' +
          [['time', '時間'], ['cat', '分類'], ['custom', '自選'], ['sort', '排序']].map(([k, label]) => {
            const active = f[k] !== (k === 'sort' ? 'default' : 'all');
            return '<button type="button" class="chip' + (active ? ' selected' : '') + '" style="width:100%;padding:6px 8px;" data-action="open-play-sheet" data-value="' + k + '">' + label + ' ▾</button>';
          }).join('') +
        '</div>' +
        '<div class="chip-row" style="margin-top:var(--s12);">' +
          cats.map(c => '<button type="button" class="chip' + (f.cat === c ? ' selected' : '') + '" data-action="play-cat-chip" data-value="' + c + '">' + (c === 'all' ? '全部分類' : c) + '</button>').join('') +
        '</div>' +
        (route.query.empty === '1' || f.time !== 'all' || f.cat !== 'all' || f.custom !== 'all' || f.sort !== 'default' ?
          '<div class="row-between" style="margin-top:var(--s8);"><span class="fs-12 muted">已套用篩選條件</span><button type="button" class="text-btn" data-action="clear-play-filters">清除篩選</button></div>' : '') +
      '</div>' +
      '<div class="row-between"><h2 class="section-title">精選活動（' + list.length + '）</h2><a href="#/proto/play/activities?empty=1" class="text-btn">空狀態預覽</a></div>' +
      (list.length ? list.map(R.activityCard).join('') :
        R.emptyCard('呢個組合暫時冇活動', '呢度冇符合你篩選條件嘅活動，試下清除篩選或者放寬時間同分類。', '<button type="button" class="btn btn-primary" data-action="clear-play-filters">清除篩選</button>')) +
    '</div>';
    return { html, headerHtml: R.header({ title: '活動列表', fallback: '/proto/home' }) };
  };

  const PLAY_FILTER_OPTIONS = {
    time: { title: '時間篩選', opts: [['all', '全部時間'], ['weekend', '1月16–17日（本週末）'], ['late', '1月下旬（23日之後）']] },
    cat: { title: '分類篩選', opts: [['all', '全部分類'], ['手作', '手作'], ['戶外', '戶外'], ['音樂', '音樂'], ['生活', '生活']] },
    custom: { title: '自選條件', opts: [['all', '不限條件'], ['registerable', '只睇可報名活動'], ['budget', 'HK$300 以下']] },
    sort: { title: '排序方式', opts: [['default', '預設排序'], ['priceAsc', '價錢：低至高'], ['priceDesc', '價錢：高至低']] }
  };

  R.sheetRenderers.playFilter = data => {
    const key = data.key;
    const cfg = PLAY_FILTER_OPTIONS[key] || PLAY_FILTER_OPTIONS.time;
    const st = R.state;
    const cur = key === 'courseDistrict' ? st.courseDistrict : st.playFilters[key];
    const opts = key === 'courseDistrict'
      ? [['all', '全部地區'], ['central_and_western', '中西區 (central_and_western)'], ['wan_chai', '灣仔區 (wan_chai)'], ['eastern', '東區 (eastern)'], ['southern', '南區 (southern)'], ['kowloon_city', '九龍城區 (kowloon_city)'], ['yau_tsim_mong', '油尖旺區 (yau_tsim_mong)'], ['hk_island', '港島（整個地區）']]
      : cfg.opts;
    return R.sheetShell(key === 'courseDistrict' ? '地區篩選' : cfg.title,
      '<div class="stack">' + opts.map(([v, label]) => {
        const sel = (cur || (key === 'sort' ? 'default' : 'all')) === v;
        return '<button type="button" class="reaction-chip' + (sel ? ' selected' : '') + '" data-action="apply-play-filter" data-key="' + key + '" data-value="' + v + '">' + (sel ? '✓ ' : '') + esc(label) + '</button>';
      }).join('') + '</div>');
  };
  R.actions['open-play-sheet'] = el => {
    R.openSheet('playFilter', { key: el.dataset.value });
  };
  R.actions['apply-play-filter'] = el => {
    const key = el.dataset.key;
    if (key === 'courseDistrict') R.state.courseDistrict = el.dataset.value;
    else R.state.playFilters[key] = el.dataset.value;
    R.closeOverlay();
    R.renderApp({ keepScroll: true });
  };
  R.actions['play-cat-chip'] = el => {
    R.state.playFilters.cat = el.dataset.value;
    if (R.currentRoute().query.empty) R.navigate('/proto/play/activities', { replace: true });
    else R.renderApp({ keepScroll: true });
  };
  R.actions['clear-play-filters'] = () => {
    R.state.playFilters = { time: 'all', cat: 'all', custom: 'all', sort: 'default' };
    if (R.currentRoute().query.empty) R.navigate('/proto/play/activities', { replace: true });
    else R.renderApp({ keepScroll: true });
  };

  V.playDetail = function (route, params) {
    const a = findActivity(params.id || route.query.id);
    const regOverride = R.state.playRegOverride && R.state.playRegOverride[a.id];
    const isReg = regOverride != null ? regOverride : a.isRegisterable !== false;
    const tab = R.state.playDetailTab || 'intro';
    let body = '';
    if (tab === 'intro') {
      body = '<div class="card stack"><div class="fs-16 fw-700">活動介紹</div><p class="fs-14 lh muted">由 ' + esc(a.orgName) + ' 精心設計嘅親子體驗，鼓勵大人同小朋友一齊動手、探索同分享。現場提供全部材料，完成嘅作品可以帶返屋企留念（本地示範介紹）。</p>' +
        '<div class="row-wrap"><span class="badge peach">適合 ' + esc(a.ageLabel) + '</span><span class="badge lavender">' + esc(a.category) + '</span></div></div>';
    } else if (tab === 'fee') {
      body = '<div class="card stack"><div class="row-between"><span class="fs-16 fw-700">收費詳情</span><span class="fs-22 fw-700 ink-accent">HK$' + a.priceHkd + '</span></div>' +
        '<table class="info-table"><tr><td>每位參加者</td><td>HK$' + a.priceHkd + '</td></tr><tr><td>費用包括</td><td>活動材料、導師指導及場地費（示範）</td></tr></table></div>';
    } else if (tab === 'schedule') {
      body = '<div class="card stack"><div class="fs-16 fw-700">日程表</div>' +
        [['10:00–10:30', '簽到及材料介紹'], ['10:30–11:45', '導師示範與親子創作'], ['11:45–12:00', '作品分享與合照']].map(([t, s]) =>
          '<div class="row" style="align-items:flex-start;"><span class="badge peach">' + t + '</span><span class="fs-14">' + s + '</span></div>').join('') + '</div>';
    } else {
      body = '<div class="card stack"><div class="fs-16 fw-700">參加須知</div><ul class="stack fs-13 muted lh" style="list-style:disc;padding-left:18px;"><li>建議提前 15 分鐘到場簽到。</li><li>穿著輕便衣物，小小朋友建議多帶一件替換衫。</li><li>如需改期，請於截止日前聯絡主辦方。</li></ul></div>';
    }
    const html = '<div class="page-pad stack">' +
      '<div class="detail-hero" style="background:linear-gradient(135deg, var(--brand-purple), var(--brand-orange));">' +
        '<span class="badge" style="background:rgba(255,255,255,0.2);color:var(--white);">' + esc(a.category) + ' · ' + esc(a.ageLabel) + '</span>' +
        '<h2 class="fs-22 fw-700" style="margin-top:var(--s12);">' + esc(clean(a.title)) + '</h2>' +
        '<div class="fs-14" style="margin-top:var(--s8);">' + esc(a.dateRangeLabel) + '</div>' +
        '<div class="fs-13" style="margin-top:var(--s4);">' + esc(a.location) + '</div>' +
        (a.deadlineLabel ? '<div class="fs-12" style="margin-top:var(--s8);">' + esc(a.deadlineLabel) + '</div>' : '') +
      '</div>' +
      '<div class="card soft" style="background:var(--amber-soft); border-color:var(--amber-soft);">' +
        '<div class="row-between"><span class="fs-13">預覽報名狀態：' + (isReg ? '接受報名' : '暫停報名') + '</span>' +
        '<button type="button" class="text-btn" data-action="toggle-play-reg" data-value="' + a.id + '">切換報名狀態</button></div>' +
      '</div>' +
      R.seg([
        { key: 'intro', label: '活動介紹' }, { key: 'fee', label: '收費' }, { key: 'schedule', label: '日程表' }, { key: 'notice', label: '參加須知' }
      ], tab, 'play-detail-tab', 'small') +
      body +
    '</div>';
    const footer = isReg
      ? R.detailFooter('<button type="button" class="btn btn-outline" data-action="toast" data-value="示範：已打開主辦方聯絡對話">聯絡</button><button type="button" class="btn btn-primary btn-lg" style="flex:1;" data-go="/proto/play/' + a.id + '/enroll">報名</button>')
      : R.detailFooter('<button type="button" class="btn btn-outline" data-action="toast" data-value="示範：已打開主辦方聯絡對話">聯絡</button><button type="button" class="btn btn-outline btn-lg" style="flex:1;" disabled>暫未接受報名</button>');
    return { html, headerHtml: R.header({ title: '活動詳情', fallback: '/proto/play/activities' }), bottomHtml: footer, ownFooter: true };
  };
  R.actions['play-detail-tab'] = el => { R.state.playDetailTab = el.dataset.value; R.renderApp({ keepScroll: true }); };
  R.actions['toggle-play-reg'] = el => {
    const id = el.dataset.value;
    R.state.playRegOverride = R.state.playRegOverride || {};
    const a = findActivity(id);
    const cur = R.state.playRegOverride[id] != null ? R.state.playRegOverride[id] : a.isRegisterable !== false;
    R.state.playRegOverride[id] = !cur;
    R.renderApp({ keepScroll: true });
  };

  /* Matches */
  V.matches = function (route) {
    const st = R.state;
    const cat = st.matchCat || '全部';
    const cats = ['全部'].concat(Array.from(new Set(F.matches.map(m => m.category))));
    let list = F.matches.filter(m => cat === '全部' || m.category === cat);
    if (st.matchHoliday === 'none') list = [];
    if (st.matchSort === 'priceAsc') list = list.slice().sort((a, b) => a.priceHkd - b.priceHkd);
    if (st.matchSort === 'priceDesc') list = list.slice().sort((a, b) => b.priceHkd - a.priceHkd);
    const html = '<div class="page-pad stack">' +
      '<div class="chip-row">' + cats.map(c => '<button type="button" class="chip' + (cat === c ? ' selected' : '') + '" data-action="match-cat" data-value="' + c + '">' + esc(c) + '</button>').join('') + '</div>' +
      '<div class="row-wrap">' +
        '<button type="button" class="chip' + (st.matchSort !== 'default' ? ' selected' : '') + '" data-action="open-sheet" data-sheet="matchSort">排序 ▾</button>' +
        '<button type="button" class="chip' + (st.matchHoliday !== 'all' ? ' selected' : '') + '" data-action="open-sheet" data-sheet="matchHoliday">節假日 ▾</button>' +
        '<a href="#/proto/matches/mine" class="pill-link ghost">我的比賽 ›</a>' +
      '</div>' +
      (list.length ? list.map(m =>
        '<a href="#/proto/matches/' + m.id + '" class="card" style="display:block;">' +
          '<div class="row-between"><span class="badge peach">' + esc(m.category) + '</span>' +
          '<span class="badge ' + (m.isOpen ? 'green' : 'gray') + '">' + (m.isOpen ? '接受報名' : '報名已結束') + '</span></div>' +
          '<div class="fs-16 fw-700 lh" style="margin-top:var(--s8);">' + esc(m.title) + '</div>' +
          '<div class="fs-12 muted" style="margin-top:var(--s8);">' + esc(m.datesLabel) + '</div>' +
          '<div class="fs-12 muted">' + esc(m.location) + ' · ' + esc(m.ageLabel) + '</div>' +
          '<div class="row-between" style="margin-top:var(--s8);"><span class="fs-16 fw-700 ink-accent">' + (m.priceHkd ? 'HK$' + m.priceHkd : '免費') + '</span><span class="fs-12 muted">' + esc(m.orgName) + '</span></div>' +
        '</a>').join('') : R.emptyCard('呢個篩選暫時冇比賽', '試下揀返「全部」或者清除篩選條件。', '<button type="button" class="btn btn-primary" data-action="match-clear">清除篩選</button>')) +
    '</div>';
    return { html, headerHtml: R.header({ title: '比賽', fallback: '/proto/home' }) };
  };
  R.actions['match-cat'] = el => { R.state.matchCat = el.dataset.value; R.renderApp({ keepScroll: true }); };
  R.actions['match-clear'] = () => {
    R.state.matchCat = '全部'; R.state.matchSort = 'default'; R.state.matchHoliday = 'all';
    R.renderApp({ keepScroll: true });
  };
  R.actions['open-sheet'] = el => {
    const type = el.dataset.sheet;
    if (R.sheetRenderers[type]) R.openSheet(type, {});
  };
  R.sheetRenderers.matchSort = () => R.sheetShell('排序方式',
    '<div class="stack">' + [['default', '預設排序'], ['priceAsc', '報名費：低至高'], ['priceDesc', '報名費：高至低']].map(([k, l]) =>
      '<button type="button" class="reaction-chip' + (R.state.matchSort === k ? ' selected' : '') + '" data-action="match-sort-pick" data-value="' + k + '">' + l + '</button>').join('') + '</div>');
  R.actions['match-sort-pick'] = el => { R.state.matchSort = el.dataset.value; R.closeOverlay(); R.renderApp({ keepScroll: true }); };
  R.sheetRenderers.matchHoliday = () => R.sheetShell('節假日篩選',
    '<div class="stack">' + [['all', '全部日子'], ['holiday', '只睇公眾假期／節假日場次'], ['none', '示範：節假日無排期（空狀態）']].map(([k, l]) =>
      '<button type="button" class="reaction-chip' + (R.state.matchHoliday === k ? ' selected' : '') + '" data-action="match-holiday-pick" data-value="' + k + '">' + l + '</button>').join('') + '</div>');
  R.actions['match-holiday-pick'] = el => { R.state.matchHoliday = el.dataset.value; R.closeOverlay(); R.renderApp({ keepScroll: true }); };

  V.matchDetail = function (route, params) {
    const m = findMatch(params.id || route.query.id);
    const isOpen = route.query.state === 'open' ? true : route.query.state === 'ended' ? false : m.isOpen;
    const html = '<div class="page-pad stack">' +
      '<div class="card soft" style="background:var(--peach-soft); border-color:var(--hairline);">' +
        '<div class="row-between"><span class="fs-12 muted">狀態預覽</span><div class="chip-row">' +
        '<a href="#/proto/matches/' + m.id + '?state=open" class="chip' + (isOpen ? ' selected' : '') + '" style="min-height:30px;font-size:var(--fs-12);">開放報名</a>' +
        '<a href="#/proto/matches/' + m.id + '?state=ended" class="chip' + (!isOpen ? ' selected' : '') + '" style="min-height:30px;font-size:var(--fs-12);">已截止</a></div></div>' +
      '</div>' +
      '<div class="card r24 stack">' +
        '<div class="row-wrap"><span class="badge peach">' + esc(m.category) + '</span><span class="badge ' + (isOpen ? 'green' : 'gray') + '">' + (isOpen ? '接受報名' : '報名已結束') + '</span><span class="badge lavender">' + esc(m.ageLabel) + '</span></div>' +
        '<h2 class="fs-22 fw-700 lh">' + esc(m.title) + '</h2>' +
        '<table class="info-table"><tr><td>比賽日期</td><td>' + esc(m.datesLabel) + '</td></tr><tr><td>地點</td><td>' + esc(m.location) + '</td></tr><tr><td>主辦機構</td><td>' + esc(m.orgName) + '</td></tr><tr><td>報名費用</td><td class="fw-700 ink-accent">' + (m.priceHkd ? 'HK$' + m.priceHkd : '免費') + '</td></tr></table>' +
      '</div>' +
      '<div class="card stack"><h3 class="fs-18 fw-700">比賽介紹</h3><p class="fs-14 muted lh">鼓勵小朋友發揮創意同自信，透過比賽學習表達自己同欣賞同學作品。比賽分組按年齡劃分，評審團由資深導師同業界人士組成（本地示範介紹文字）。</p></div>' +
      '<div class="card stack"><h3 class="fs-18 fw-700">報名須知</h3><ul class="stack fs-13 muted lh" style="list-style:disc;padding-left:18px;"><li>每位參賽者只需提交一份個人資料。</li><li>提交報名後會收到電子票券及核銷碼。</li><li>如需更改參賽組別，請聯絡主辦方。</li></ul></div>' +
      (!isOpen ? '<div class="card soft" style="background:var(--input-bg);text-align:center;"><div class="fs-14 fw-700 muted">報名已結束</div><p class="fs-12 muted" style="margin-top:4px;">多謝你嘅關注，可以留意下一屆比賽消息。</p></div>' : '') +
      '<a href="#/proto/matches" class="btn btn-outline btn-block">返回比賽列表</a>' +
    '</div>';
    const header = R.header({ title: '比賽詳情', fallback: '/proto/matches' });
    if (!isOpen) return { html, headerHtml: header };
    const footer = R.detailFooter('<button type="button" class="btn btn-outline btn-sm" data-action="toast" data-value="示範：查詢電話 +852 3900 0000">致電</button><button type="button" class="btn btn-outline btn-sm" data-action="toast" data-value="示範：已開啟比賽查詢">查詢</button><button type="button" class="btn btn-primary btn-lg" style="flex:1;" data-go="/proto/matches/' + m.id + '/enroll">報名</button>');
    return { html, headerHtml: header, bottomHtml: footer, ownFooter: true };
  };

  /* Shared stepped enrollment flow */
  function resolveEnrollContext(route, params) {
    const q = route.query;
    if (route.path.startsWith('/proto/matches/')) {
      const m = findMatch(params.id || q.id);
      return { key: 'match-' + m.id, kind: 'match', host: m, title: m.title, venue: m.location, dateLabel: m.datesLabel, basePath: '/proto/matches/' + m.id + '/enroll' };
    }
    if (q.kind === 'course' || q.courseId || route.path.startsWith('/proto/courses/')) {
      const c = findCourse(q.courseId || params.id);
      return { key: 'course-' + c.id, kind: 'course', host: c, title: c.title, venue: R.districtLabel(c.district) + '（上課地點示範）', dateLabel: c.scheduleText, basePath: '/proto/courses/course/' + c.id + '/enroll' };
    }
    const a = findActivity(params.id || q.id);
    return { key: 'activity-' + a.id, kind: 'activity', host: a, title: a.title, venue: a.location, dateLabel: a.dateRangeLabel, basePath: '/proto/play/' + a.id + '/enroll' };
  }

  function getEnrollSession(ctx) {
    R.state.enrollSessions = R.state.enrollSessions || {};
    if (!R.state.enrollSessions[ctx.key]) {
      R.state.enrollSessions[ctx.key] = {
        step: 'items',
        qtys: { eo1: 1, eo2: 0, eo3: 0 },
        childIds: [R.state.childrenList[0] ? R.state.childrenList[0].id : 'c1'],
        method: '信用卡（示範）',
        orderId: null
      };
    }
    return R.state.enrollSessions[ctx.key];
  }

  function enrollTotals(sess) {
    let qty = 0, total = 0;
    F.enrollOptions.forEach(o => {
      const q = sess.qtys[o.id] || 0;
      qty += q;
      total += q * o.unitPriceHkd;
    });
    return { qty, total };
  }

  V.enroll = function (route, params) {
    const ctx = resolveEnrollContext(route, params);
    const sess = getEnrollSession(ctx);
    const step = ['items', 'participants', 'pay', 'done'].includes(route.query.step) ? route.query.step : sess.step;
    sess.step = step;
    const t = enrollTotals(sess);
    const stepIdx = { items: 1, participants: 2, pay: 3, done: 4 }[step];

    const progress = '<div class="card soft" style="padding:var(--s12); background:var(--page-bg-warm);">' +
      '<div class="grid-3">' + [['items', '1 項目'], ['participants', '2 參賽者'], ['pay', '3 支付']].map(([k, label], i) => {
        const on = (k === 'items' && step === 'items') || (k === 'participants' && step === 'participants') || (k === 'pay' && (step === 'pay' || step === 'done'));
        return '<div style="text-align:center; padding:6px 4px; border-radius:var(--r-pill); font-size:var(--fs-12); font-weight:700; background:' + (on ? 'var(--chip-selected-bg)' : 'transparent') + '; color:' + (on ? 'var(--chip-selected-text)' : 'var(--text-secondary)') + ';">' + label + '</div>';
      }).join('') + '</div></div>';

    let body = '';
    if (step === 'items') {
      body = '<div class="card stack"><div class="fs-18 fw-700">報名項目</div>' +
        '<p class="fs-12 muted">活動：' + esc(clean(ctx.title)) + '</p>' +
        F.enrollOptions.map(o => {
          const q = sess.qtys[o.id] || 0;
          return '<div class="row-between" style="padding:var(--s12);border-radius:var(--r16);background:var(--peach-soft);">' +
            '<div><div class="fs-14 fw-700">' + esc(o.label) + '</div><div class="fs-13 ink-accent fw-600">HK$' + o.unitPriceHkd + '</div></div>' +
            '<div class="row" style="gap:var(--s8);"><button type="button" class="icon-btn" data-action="enroll-qty" data-value="' + o.id + ':-1" aria-label="減少">−</button>' +
            '<span class="fs-18 fw-700" style="min-width:24px;text-align:center;">' + q + '</span>' +
            '<button type="button" class="icon-btn" data-action="enroll-qty" data-value="' + o.id + ':1" aria-label="增加">＋</button></div></div>';
        }).join('') +
        '<div class="row-between" style="padding-top:var(--s8);"><span class="fs-14 muted">合計（共 ' + t.qty + ' 份）</span><span class="fs-22 fw-700 ink-accent">HK$' + t.total + '</span></div>' +
        (t.qty === 0 ? '<div class="error-text">請最少選擇 1 份報名項目</div>' : '') +
      '</div>';
    } else if (step === 'participants') {
      const selected = new Set(sess.childIds);
      body = '<div class="card stack">' +
        '<div class="row-between"><h2 class="fs-18 fw-700">選擇參賽者</h2><span class="badge peach">已選 ' + sess.childIds.length + ' 位參賽者</span></div>' +
        '<div class="stack">' + R.state.sessionParticipants.map(c => {
          const on = selected.has(c.id);
          return '<button type="button" class="reaction-chip' + (on ? ' selected' : '') + '" style="display:flex;align-items:center;justify-content:space-between;" data-action="enroll-child" data-value="' + c.id + '">' +
            '<span>' + (on ? '✓ ' : '') + esc(c.name) + '</span><span class="fs-12 muted">' + (on ? '已選' : '未選') + '</span></button>';
        }).join('') + '</div>' +
        '<button type="button" class="btn btn-outline btn-block" data-action="open-sheet" data-sheet="addParticipant">＋ 新增參賽者</button>' +
        (sess.childIds.length === 0 ? '<div class="error-text">請最少選擇 1 位參賽者</div>' : '') +
      '</div>';
    } else if (step === 'pay') {
      const methods = ['信用卡（示範）', 'PayMe（示範）', 'AlipayHK（示範）'];
      body = '<div class="card stack">' +
        '<div class="fs-18 fw-700">訂單摘要</div>' +
        '<table class="info-table"><tr><td>項目</td><td>' + esc(clean(ctx.title)) + '</td></tr><tr><td>日期</td><td>' + esc(ctx.dateLabel) + '</td></tr><tr><td>參賽者人數</td><td>' + sess.childIds.length + ' 位</td></tr><tr><td>項目份數</td><td>' + t.qty + ' 份</td></tr><tr><td>應付金額</td><td class="fw-700 ink-accent fs-18">HK$' + t.total + '</td></tr></table>' +
      '</div>' +
      '<div class="card stack"><div class="fs-16 fw-700">支付方式（模擬，不會扣款）</div>' +
        methods.map(m => '<button type="button" class="reaction-chip' + (sess.method === m ? ' selected' : '') + '" data-action="enroll-method" data-value="' + m + '">' + (sess.method === m ? '● ' : '○ ') + esc(m) + '</button>').join('') +
      '</div>';
    } else {
      const ord = R.state.orders.find(o => o.id === sess.orderId) || R.state.orders[0];
      body = '<div class="card stack" style="text-align:center;">' +
        '<div style="width:72px;height:72px;border-radius:var(--r-pill);background:var(--success-soft);color:var(--success-ink);display:flex;align-items:center;justify-content:center;margin:0 auto;">' + R.icon('check') + '</div>' +
        '<h2 class="fs-22 fw-700">支付成功</h2>' +
        '<p class="fs-13 muted">呢個只係本地模擬支付，唔會收取任何費用。電子票券已經生成。</p>' +
        '<div class="card-peach" style="text-align:left;"><table class="info-table">' +
          '<tr><td>訂單編號</td><td>' + esc(ord.id) + '</td></tr><tr><td>活動</td><td>' + esc(ord.title) + '</td></tr>' +
          '<tr><td>金額</td><td>HK$' + ord.amountHkd + '</td></tr><tr><td>核銷碼尾數</td><td>' + esc(ord.codeLast4) + '</td></tr>' +
        '</table></div>' +
        '<div class="stack"><a href="#/proto/matches/orders/' + ord.id + '" class="btn btn-primary btn-block">查看訂單</a>' +
        '<a href="#/proto/home" class="btn btn-outline btn-block">返回首頁</a>' +
        '<a href="#/proto/matches/mine" class="text-btn">查看我的比賽與活動 ›</a></div>' +
      '</div>';
    }

    let footer = '';
    if (step === 'items') {
      footer = R.detailFooter('<button type="button" class="btn btn-primary btn-lg" style="width:100%;" ' + (t.qty === 0 ? 'disabled' : '') + ' data-action="enroll-next">下一步 · HK$' + t.total + '</button>');
    } else if (step === 'participants') {
      footer = R.detailFooter('<button type="button" class="btn btn-outline" data-action="enroll-prev">上一步</button><button type="button" class="btn btn-secondary" data-action="open-sheet" data-sheet="enrollBreakdown">明細</button><button type="button" class="btn btn-primary" style="flex:1;" ' + (sess.childIds.length === 0 ? 'disabled' : '') + ' data-action="enroll-next">前往支付</button>');
    } else if (step === 'pay') {
      footer = R.detailFooter('<button type="button" class="btn btn-outline" data-action="enroll-prev">上一步</button><button type="button" class="btn btn-primary btn-lg" style="flex:1;" data-action="enroll-pay">確認支付 HK$' + t.total + '</button>');
    } else {
      const ord = R.state.orders.find(o => o.id === sess.orderId) || R.state.orders[0];
      footer = R.detailFooter('<a href="#/proto/home" class="btn btn-outline" style="flex:1;">返回首頁</a><a href="#/proto/matches/orders/' + ord.id + '" class="btn btn-primary" style="flex:1;">查看訂單</a>');
    }

    R.state.enrollContextCache = { ctx, sess };
    return {
      html: '<div class="page-pad stack">' + progress + body + '</div>',
      headerHtml: R.header({ title: step === 'done' ? '支付結果' : '報名資料', sub: clean(ctx.title), fallback: ctx.kind === 'match' ? '/proto/matches/' + (ctx.host.id) : ctx.kind === 'course' ? '/proto/courses/course/' + ctx.host.id : '/proto/play/' + ctx.host.id }),
      bottomHtml: footer, ownFooter: true
    };
  };

  function currentEnrollSession() {
    const ctx = R.state.enrollContextCache.ctx;
    return { ctx, sess: getEnrollSession(ctx) };
  }
  R.actions['enroll-qty'] = el => {
    const [id, delta] = el.dataset.value.split(':');
    const { sess } = currentEnrollSession();
    sess.qtys[id] = Math.max(0, (sess.qtys[id] || 0) + Number(delta));
    R.renderApp({ keepScroll: true });
  };
  R.actions['enroll-child'] = el => {
    const { sess } = currentEnrollSession();
    const id = el.dataset.value;
    if (sess.childIds.includes(id)) sess.childIds = sess.childIds.filter(x => x !== id);
    else sess.childIds.push(id);
    R.renderApp({ keepScroll: true });
  };
  R.actions['enroll-method'] = el => {
    const { sess } = currentEnrollSession();
    sess.method = el.dataset.value;
    R.renderApp({ keepScroll: true });
  };
  R.actions['enroll-prev'] = () => {
    const { sess } = currentEnrollSession();
    sess.step = sess.step === 'pay' ? 'participants' : 'items';
    R.navigate(enrollBase() + '?step=' + sess.step, { replace: true });
  };
  R.actions['enroll-next'] = () => {
    const { sess } = currentEnrollSession();
    sess.step = sess.step === 'items' ? 'participants' : 'pay';
    R.navigate(enrollBase() + '?step=' + sess.step, { replace: true });
  };
  function enrollBase() {
    return R.state.enrollContextCache.ctx.basePath;
  }
  R.actions['enroll-pay'] = () => {
    const { ctx, sess } = currentEnrollSession();
    const t = enrollTotals(sess);
    if (t.qty === 0) { R.toast('請先揀選報名項目數量'); sess.step = 'items'; R.navigate(ctx.basePath + '?step=items'); return; }
    const ord = R.createOrder({
      title: clean(ctx.title),
      amountHkd: t.total,
      qty: t.qty,
      venue: ctx.venue,
      dateLabel: ctx.dateLabel
    });
    sess.orderId = ord.id;
    sess.step = 'done';
    R.navigate(ctx.basePath + '?step=done', { replace: true });
    R.toast('模擬支付成功');
  };

  R.sheetRenderers.enrollBreakdown = () => {
    const { sess } = currentEnrollSession();
    const t = enrollTotals(sess);
    return R.sheetShell('費用明細',
      '<div class="stack">' + F.enrollOptions.filter(o => (sess.qtys[o.id] || 0) > 0).map(o =>
        '<div class="row-between card-peach" style="padding:10px 12px;"><span class="fs-14">' + esc(o.label) + ' × ' + sess.qtys[o.id] + '</span><span class="fs-14 fw-600">HK$' + (sess.qtys[o.id] * o.unitPriceHkd) + '</span></div>').join('') +
        '<div class="row-between" style="padding-top:var(--s12);"><span class="fs-16 fw-700">合計</span><span class="fs-20 fw-700 ink-accent">HK$' + t.total + '</span></div></div>');
  };

  R.sheetRenderers.addParticipant = () => R.sheetShell('新增參賽者',
    R.fieldInput('參賽者姓名', 'participantName', '例如：小明') +
    '<button type="button" class="btn btn-primary btn-block" style="margin-top:var(--s16);" data-action="add-participant-save">加入名單</button>');
  R.actions['add-participant-save'] = () => {
    const name = (R.state.sheetForm.participantName || '').trim();
    if (!name) { R.toast('請輸入參賽者姓名'); return; }
    const id = 'sp-' + R.nextSeq();
    R.state.sessionParticipants.push({ id, name });
    const { sess } = currentEnrollSession();
    sess.childIds.push(id);
    R.closeOverlay();
    R.renderApp({ keepScroll: true });
    R.toast('已新增參賽者 ' + name);
  };

  /* Order detail, mine list, certificates */
  const VSTATE_LABEL = { unused: '待使用', used: '已核銷', expired: '已過期' };
  V.orderDetail = function (route, params) {
    const ord = R.state.orders.find(o => o.id === (params.id || route.query.id)) || R.state.orders[0];
    R.state.orderPreviewStates = R.state.orderPreviewStates || {};
    const override = R.state.orderPreviewStates[ord.id];
    const state = override || ord.voucherState || 'unused';
    const label = VSTATE_LABEL[state] || '待使用';
    const badgeCls = state === 'unused' ? 'peach' : state === 'used' ? 'green' : 'gray';
    return {
      html: '<div class="page-pad stack">' +
        '<div class="card soft" style="background:var(--page-bg-warm);">' +
          '<div class="fs-12 muted" style="margin-bottom:var(--s8);">狀態預覽（只改畫面，唔改訂單資料）</div>' +
          '<div class="chip-row">' + ['unused', 'used', 'expired'].map(k =>
            '<button type="button" class="chip' + (state === k ? ' selected' : '') + '" data-action="order-preview-state" data-value="' + k + '" data-order="' + ord.id + '">' + VSTATE_LABEL[k] + '</button>').join('') + '</div>' +
        '</div>' +
        '<div class="card r24 stack" style="text-align:center;">' +
          '<span class="badge ' + badgeCls + '" style="margin:0 auto;">' + label + '</span>' +
          R.qrHtml(ord.codeLast4, state) +
          '<div class="fs-12 muted">示範 QR</div>' +
          '<div class="fs-22 fw-700" style="letter-spacing:2px;">**** ' + esc(ord.codeLast4) + '</div>' +
          '<div class="fs-12 muted">向門市職員出示此核銷碼即可換領</div>' +
        '</div>' +
        '<div class="card"><table class="info-table">' +
          '<tr><td>活動／比賽</td><td class="fw-600">' + esc(ord.title) + '</td></tr>' +
          '<tr><td>日期時間</td><td>' + esc(ord.dateLabel) + '</td></tr>' +
          '<tr><td>地點</td><td>' + esc(ord.venue) + '</td></tr>' +
          '<tr><td>數量</td><td>' + ord.qty + ' 份</td></tr>' +
          '<tr><td>訂單金額</td><td>HK$' + ord.amountHkd + '</td></tr>' +
        '</table></div>' +
        '<div class="grid-2"><button type="button" class="btn btn-outline" data-action="toast" data-value="示範：客服會盡快回覆你">聯絡客服</button><a href="#/proto/matches/mine" class="btn btn-secondary">我的比賽</a></div>' +
        '<a href="#/proto/staff?code=' + esc(ord.codeLast4) + '" class="pill-link ghost" style="align-self:center;">去門市職員模式試核銷 ' + esc(ord.codeLast4) + ' ›</a>' +
      '</div>',
      headerHtml: R.header({ title: '訂單詳情', fallback: '/proto/matches/mine' })
    };
  };
  R.actions['order-preview-state'] = el => {
    R.state.orderPreviewStates[el.dataset.order] = el.dataset.value;
    R.renderApp({ keepScroll: true });
  };

  V.myMatches = function (route) {
    const tab = route.query.tab || R.state.myMatchesTab || 'all';
    const tabs = [['all', '全部'], ['unused', '待使用'], ['used', '已完成'], ['expired', '已失效'], ['aftersale', '售後中']];
    const badgeMap = { unused: 'peach', used: 'green', expired: 'gray' };
    const orders = R.state.orders.filter(o => tab === 'all' ? true : tab === 'aftersale' ? false : o.voucherState === tab);
    const acts = tab === 'all' || tab === 'unused' ? F.activities.filter(a => a.isRegisterable !== false).slice(0, 2) : [];
    return {
      html: '<div class="page-pad stack">' +
        '<div class="chip-row nowrap">' + tabs.map(([k, l]) =>
          '<button type="button" class="chip' + (tab === k ? ' selected' : '') + '" data-action="my-matches-tab" data-value="' + k + '">' + l + '</button>').join('') + '</div>' +
        (orders.length ? orders.map(o =>
          '<a href="#/proto/matches/orders/' + o.id + '" class="card" style="display:block;">' +
          '<div class="row-between"><span class="badge ' + (badgeMap[o.voucherState] || 'gray') + '">' + VSTATE_LABEL[o.voucherState] + '</span><span class="fs-12 muted">**** ' + esc(o.codeLast4) + '</span></div>' +
          '<div class="fs-16 fw-700 lh" style="margin-top:var(--s8);">' + esc(o.title) + '</div>' +
          '<div class="fs-12 muted" style="margin-top:var(--s4);">' + esc(o.dateLabel) + ' · ' + esc(o.venue) + '</div>' +
          '<div class="row-between" style="margin-top:var(--s8);"><span class="fs-14 fw-700">HK$' + o.amountHkd + '</span><span class="text-btn">查看票券 ›</span></div></a>').join('') :
          (tab === 'aftersale' ? R.emptyCard('暫時冇售後中的申請', '如需申請退款或改期，可以喺訂單詳情撳「聯絡客服」。') : R.emptyCard('呢個狀態暫時冇記錄', '去活動或者比賽頁睇下有咩啱玩。'))) +
        (acts.length ? '<div class="section-title fs-16">相關活動</div>' + acts.map(R.activityCard).join('') : '') +
        '<a href="#/proto/matches/mine/certs" class="btn btn-outline btn-block">查看我的證書 ›</a>' +
      '</div>',
      headerHtml: R.header({ title: '我的比賽和活動', fallback: '/proto/me' })
    };
  };
  R.actions['my-matches-tab'] = el => {
    R.state.myMatchesTab = el.dataset.value;
    R.navigate('/proto/matches/mine?tab=' + el.dataset.value, { replace: true });
  };

  V.certsList = function () {
    return {
      html: '<div class="page-pad stack">' + R.state.certificates.map(c =>
        '<a href="#/proto/matches/mine/certs/' + c.id + '" class="card row-between" style="display:flex;">' +
        '<div class="row"><div class="menu-icon">' + R.icon('star') + '</div>' +
        '<div><div class="fs-14 fw-700">' + esc(c.title) + '</div><div class="fs-12 muted">' + esc(c.tierLabel) + ' · ' + esc(c.dateLabel) + '</div></div></div>' +
        '<span class="badge ' + (c.claimState === 'claimed' ? 'green' : 'amber') + '">' + (c.claimState === 'claimed' ? '已領取' : '待領取') + '</span></a>').join('') + '</div>',
      headerHtml: R.header({ title: '證書記錄', fallback: '/proto/matches/mine' })
    };
  };

  V.certDetail = function (route, params) {
    const c = R.state.certificates.find(x => x.id === (params.id || route.query.id)) || R.state.certificates[0];
    const claimed = c.claimState === 'claimed';
    return {
      html: '<div class="page-pad stack">' +
        '<div class="card r24" style="background:linear-gradient(145deg, var(--me-band-top), var(--surface-card)); border:2px solid var(--warm-border); text-align:center; padding:var(--s32) var(--s20);">' +
          '<div style="width:56px;height:56px;margin:0 auto;border-radius:var(--r-pill);background:var(--surface-card);display:flex;align-items:center;justify-content:center;color:var(--accent-text);">' + R.icon('trophy') + '</div>' +
          '<div class="fs-12 ink-accent fw-700" style="margin-top:var(--s12);">AIMEEE 親子活動紀念</div>' +
          '<div class="fs-22 fw-700" style="margin-top:var(--s8);">' + esc(c.title) + '</div>' +
          '<div class="badge peach" style="margin-top:var(--s8);">' + esc(c.tierLabel) + '</div>' +
          '<div class="fs-13 muted" style="margin-top:var(--s16);">頒發日期：' + esc(c.dateLabel) + '</div>' +
        '</div>' +
        '<div class="stack">' +
          (claimed ? '<div class="joined-strip">✓ 已領取證書</div>' : '<button type="button" class="btn btn-primary btn-block btn-lg" data-action="claim-cert" data-value="' + c.id + '">領取證書</button>') +
          '<button type="button" class="btn btn-outline btn-block" data-action="toast" data-value="已準備儲存（示範）">保存證書</button>' +
          '<a href="#/proto/matches/mine/certs" class="btn btn-ghost btn-block">返回證書列表</a>' +
        '</div>' +
      '</div>',
      headerHtml: R.header({ title: '證書詳情', fallback: '/proto/matches/mine/certs' })
    };
  };
  R.actions['claim-cert'] = el => {
    const c = R.state.certificates.find(x => x.id === el.dataset.value);
    if (c) { c.claimState = 'claimed'; R.renderApp({ keepScroll: true }); R.toast('已領取證書'); }
  };

  /* Schools */
  V.schools = function () {
    const st = R.state;
    const f = st.schoolFilters;
    const stages = ['all', '幼稚園', '國際學校'];
    const list = F.schools.filter(s =>
      (f.stage === 'all' || s.stage === f.stage) &&
      (f.district === 'all' || s.district === f.district) &&
      (f.band === 'all' || !f.band || s.band === f.band) &&
      (f.network === 'all' || !f.network || R.districtLabel(s.district) === f.network)
    );
    const netPrereq = f.stage === 'all';
    const html = '<div class="page-pad stack">' +
      '<div class="card soft" style="background:var(--page-bg-warm);">' +
        '<div class="grid-4">' +
          [['stage', '階段'], ['district', '地區'], ['network', '校網'], ['band', '自選']].map(([k, l]) =>
            '<button type="button" class="chip' + ((k === 'network' && f.network !== 'all') || (k !== 'network' && (f[k] && f[k] !== 'all')) ? ' selected' : '') + '" style="width:100%;padding:6px 4px;font-size:var(--fs-12);" data-action="open-school-filter" data-value="' + k + '">' + l + ' ▾</button>').join('') +
        '</div>' +
        '<div class="chip-row" style="margin-top:var(--s12);">' +
          stages.map(s => '<button type="button" class="chip' + (f.stage === s ? ' selected' : '') + '" data-action="school-stage-chip" data-value="' + s + '">' + (s === 'all' ? '全部階段' : s) + '</button>').join('') +
        '</div>' +
        (netPrereq ? '<div class="fs-12 lh" style="margin-top:var(--s12); color:var(--amber-ink); background:var(--amber-soft); padding:8px 12px; border-radius:var(--r12);">請先選擇階段後，才能查看相應校網</div>' : '') +
      '</div>' +
      (list.length ? list.map(s =>
        '<a href="#/proto/schools/' + s.id + '" class="card" style="display:block;">' +
        '<div class="row-between"><span class="badge lavender">' + esc(s.stage) + '</span><span class="badge peach">' + esc(s.band) + '</span></div>' +
        '<div class="fs-16 fw-700 lh" style="margin-top:var(--s8);">' + esc(s.name) + '</div>' +
        '<div class="fs-12 muted" style="margin-top:var(--s4);">' + esc(R.districtLabel(s.district)) + ' · ' + esc(s.address) + '</div></a>').join('') :
        R.emptyCard('未有符合條件的學校', '試下更改階段或地區篩選。', '<button type="button" class="btn btn-primary" data-action="clear-school-filters">清除篩選</button>')) +
    '</div>';
    return { html, headerHtml: R.header({ title: '學校', fallback: '/proto/home' }) };
  };
  R.actions['school-stage-chip'] = el => {
    R.state.schoolFilters.stage = el.dataset.value;
    R.renderApp({ keepScroll: true });
  };
  R.actions['clear-school-filters'] = () => {
    R.state.schoolFilters = { stage: 'all', district: 'all', network: 'all', band: 'all' };
    R.renderApp({ keepScroll: true });
  };
  R.actions['open-school-filter'] = el => R.openSheet('schoolFilter', { key: el.dataset.value });
  R.sheetRenderers.schoolFilter = data => {
    const k = data.key;
    const f = R.state.schoolFilters;
    if (k === 'network' && f.stage === 'all') {
      return R.sheetShell('校網篩選', '<div class="privacy-box">請先選擇階段後，才能查看相應校網</div>' +
        '<button type="button" class="btn btn-primary btn-block" style="margin-top:var(--s16);" data-action="school-choose-stage-hint">揀選幼稚園階段</button>');
    }
    const opts = k === 'stage' ? [['all', '全部階段'], ['幼稚園', '幼稚園'], ['國際學校', '國際學校'], ['小學', '小學（示範空結果）']]
      : k === 'district' ? [['all', '全部地區'], ['central_and_western', '中西區'], ['wan_chai', '灣仔區'], ['kowloon_city', '九龍城區']]
      : k === 'band' ? [['all', '全部類型'], ['非牟利', '非牟利'], ['私立/國際', '私立／國際']]
      : [['all', '全部校網'], ['中西區', '中西區校網（11）'], ['灣仔區', '灣仔區校網（12）'], ['九龍城區', '九龍城區校網（34）']];
    return R.sheetShell('篩選選項', '<div class="stack">' + opts.map(([v, l]) => {
      const cur = f[k] || 'all';
      return '<button type="button" class="reaction-chip' + (cur === v ? ' selected' : '') + '" data-action="apply-school-filter" data-key="' + k + '" data-value="' + v + '">' + (cur === v ? '✓ ' : '') + esc(l) + '</button>';
    }).join('') + '</div>');
  };
  R.actions['school-choose-stage-hint'] = () => { R.closeOverlay(); R.state.schoolFilters.stage = '幼稚園'; R.renderApp({ keepScroll: true }); };
  R.actions['apply-school-filter'] = el => {
    const k = el.dataset.key;
    R.state.schoolFilters[k] = el.dataset.value;
    if (k === 'stage') R.state.schoolFilters.network = 'all';
    R.closeOverlay();
    R.renderApp({ keepScroll: true });
  };

  V.schoolDetail = function (route, params) {
    const s = F.schools.find(x => x.id === (params.id || route.query.id)) || F.schools[0];
    return {
      html: '<div class="page-pad stack">' +
        '<div class="card r24 stack" style="background:var(--peach-soft); border-color:var(--hairline);">' +
          '<div class="row-wrap"><span class="badge lavender">' + esc(s.stage) + '</span><span class="badge peach">' + esc(s.band) + '</span><span class="badge sky">' + esc(R.districtLabel(s.district)) + '</span></div>' +
          '<h2 class="fs-22 fw-700 lh">' + esc(s.name) + '</h2>' +
          '<p class="fs-13 muted lh">學校地址：' + esc(s.address) + '</p>' +
        '</div>' +
        '<div class="card stack"><div class="fs-16 fw-700">學校簡介（示範）</div><p class="fs-13 muted lh">呢度只係本地示範學校資料，地址同名稱均為虛構示例，唔代表任何真實學校嘅官方資訊。</p></div>' +
        '<div class="stack"><button type="button" class="btn btn-primary btn-block" data-action="toast" data-value="示範：已打開學校聯絡頁面">聯絡學校</button><a href="#/proto/schools" class="btn btn-outline btn-block">返回學校列表</a></div>' +
      '</div>',
      headerHtml: R.header({ title: '學校詳情', fallback: '/proto/schools' })
    };
  };

  R.actions['toast'] = el => R.toast(el.dataset.value || '示範提示');
})(window.RefApp);
