window.RefApp = window.RefApp || {};
(function (R) {
  const V = R.Views = R.Views || {};
  const F = window.FAKE_DATA;
  const esc = s => R.esc(s);

  V.home = function () {
    const st = R.state;
    const page = st.homeModulePage || 1;
    const mods = F.modules.filter(m => m.page === page);
    const lang = st.lang;
    const todayCards = [
      { title: '親子陶藝體驗日', sub: '1月2日 10:30 · 上環', tag: '活動提醒', go: '/proto/play/ac1' },
      { title: '任務包：摸摸我的小臉', sub: '第 1 天 · 約 3–5 分鐘', tag: '今日任務', go: '/proto/tasks/' + F.taskPack.id + '/days/1' },
      { title: '姐姐接送安排', sub: '1月2日 放學接送確認', tag: '家庭日程', go: '/proto/calendar/helper' },
      { title: '四價流感疫苗接種日', sub: '1月5日 15:00 · 診所', tag: '健康提醒', go: '/proto/calendar' }
    ];
    const weekDays = [['一', 28], ['二', 29], ['三', 30], ['四', 31], ['五', 1], ['六', 2], ['日', 3]];
    const courses = F.courses.slice(0, 4);

    const html = '<div style="padding-bottom:var(--s24);">' +
      '<div style="padding: 0 var(--page-gutter) var(--s12);">' +
        '<a href="#/proto/search" class="search-pill">' + R.icon('search') + '<span>' + esc(R.pick('搜尋課程、活動、學校…', 'Search courses, activities, schools…')) + '</span></a>' +
      '</div>' +
      '<div class="page-pad stack" style="padding-top:0;">' +
        '<div class="module-grid-card">' +
          '<div class="module-grid" id="module-grid">' +
            mods.map(m => '<a href="#' + m.route + '" class="module-item"><img src="assets/' + m.icon + '.png" alt="' + esc(m.labelZh) + '"><span>' + esc(lang === 'en' ? m.labelEn : m.labelZh) + '</span></a>').join('') +
          '</div>' +
          '<div class="pager-dots">' +
            '<button type="button" class="pager-dot' + (page === 1 ? ' active' : '') + '" data-action="home-module-page" data-value="1">第 1 頁</button>' +
            '<button type="button" class="pager-dot' + (page === 2 ? ' active' : '') + '" data-action="home-module-page" data-value="2">第 2 頁</button>' +
          '</div>' +
        '</div>' +

        '<a href="#/proto/vip" class="vip-banner">' +
          '<div><div class="fs-18 fw-700" style="color:var(--accent-text);">立即開通 VIP</div>' +
          '<div class="fs-12 muted lh" style="margin:6px 0 10px;">每日更多 AI 提問額度，解鎖家庭專屬權益</div>' +
          '<span class="btn btn-primary btn-sm">了解詳情</span></div>' +
          '<img src="assets/vip_art.png" alt="VIP">' +
        '</a>' +

        '<div><div class="section-head" style="margin-top:var(--s8);"><h2 class="section-title">今日重要的事情</h2>' +
          '<button type="button" class="text-btn" data-go="/proto/tasks">新增任務 ＋</button></div>' +
          '<div class="h-scroll">' + todayCards.map(c =>
            '<a href="#' + c.go + '" class="card h-card" style="display:block;">' +
            '<span class="badge peach">' + c.tag + '</span>' +
            '<div class="fs-14 fw-700 lh" style="margin-top:var(--s8);">' + c.title + '</div>' +
            '<div class="fs-12 muted" style="margin-top:var(--s4);">' + c.sub + '</div></a>'
          ).join('') + '</div>' +
        '</div>' +

        '<div class="card r24">' +
          '<div class="row-between"><h2 class="section-title">本週計畫</h2><a href="#/proto/calendar" class="text-btn">查看日程 ›</a></div>' +
          '<div class="week-strip" style="margin-top:var(--s12);">' +
            weekDays.map(([w, d]) => '<div class="week-cell"><span class="muted fs-11">週' + w + '</span><span class="week-day-num' + (d === 1 ? ' today' : '') + '">' + d + '</span></div>').join('') +
          '</div>' +
          '<div class="stack" style="margin-top:var(--s12);">' +
            '<a href="#/proto/calendar" class="card-peach row-between" style="padding:10px 12px;"><span class="fs-13 fw-600">1月1日 · 新一年家庭早餐</span><span class="fs-12 ink-accent">10:00</span></a>' +
            '<a href="#/proto/calendar" class="card-peach row-between" style="padding:10px 12px;"><span class="fs-13 fw-600">1月5日 · Ethan 家長日</span><span class="fs-12 ink-accent">15:00</span></a>' +
          '</div>' +
        '</div>' +

        '<div><div class="section-head"><h2 class="section-title">本週活動</h2><a href="#/proto/play/activities" class="text-btn">查看全部 ›</a></div>' +
          '<div class="stack">' + F.activities.slice(0, 2).map(R.activityCard).join('') + '</div>' +
        '</div>' +

        '<div><div class="section-head"><h2 class="section-title">重點課程</h2><a href="#/proto/courses" class="text-btn">更多課程 ›</a></div>' +
          '<div class="grid-2">' + courses.map(R.courseCard).join('') + '</div>' +
        '</div>' +
      '</div>' +
    '</div>';

    const headerHtml = '<div class="row" style="flex:1;min-width:0;">' +
      '<a href="#/proto/me/profile" class="avatar tint-coral" aria-label="個人檔案">A</a>' +
      '<div style="min-width:0;"><h1 class="header-title dark" id="header-title">Hello, Agnes</h1>' +
      '<div class="header-sub">' + esc(R.pick('同你嘅家人，一齊記低生活小事', 'Warm family moments, together')) + '</div></div></div>' +
      '<div class="header-right">' +
      '<a href="#/proto/hub" class="pill-link" data-hub-pill="true">' + R.t('nav.directory') + '</a>' +
      '<a href="#/proto/notifications" class="icon-btn plain" aria-label="通知">' + R.icon('bell') + '</a></div>';

    return { html, headerHtml, warm: true };
  };

  R.inputHandlers.searchQuery = function (val) {
    R.state.searchQuery = val;
    const box = document.getElementById('search-results');
    if (box) box.innerHTML = searchResultsHtml(val);
  };

  function searchResultsHtml(q) {
    const st = R.state;
    const query = (q || '').trim().toLowerCase();
    let cs = F.courses, as = F.activities, ss = F.schools;
    if (query) {
      cs = cs.filter(c => (c.title + c.orgName + c.category).toLowerCase().includes(query));
      as = as.filter(a => (a.title + a.location + a.category).toLowerCase().includes(query));
      ss = ss.filter(s => (s.name + s.address + s.stage).toLowerCase().includes(query));
    }
    const total = cs.length + as.length + ss.length;
    if (!total) return R.emptyCard('搵唔到相關結果', '試下其他關鍵字，例如「陶藝」、「親子」或者「幼稚園」。');
    return '<div class="stack">' +
      (cs.length ? '<div class="section-title fs-16">課程（' + cs.length + '）</div>' + cs.map(R.courseCard).join('') : '') +
      (as.length ? '<div class="section-title fs-16">活動（' + as.length + '）</div>' + as.map(R.activityCard).join('') : '') +
      (ss.length ? '<div class="section-title fs-16">學校（' + ss.length + '）</div>' + ss.map(s =>
        '<a href="#/proto/schools/' + s.id + '" class="card row-between" style="display:flex;"><div><div class="fs-14 fw-700">' + esc(s.name) + '</div><div class="fs-12 muted">' + esc(s.address) + '</div></div><span class="fs-12 ink-accent">詳情 ›</span></a>'
      ).join('') : '') +
    '</div>';
  }

  V.search = function (route) {
    const q = route.query.q != null ? route.query.q : (R.state.searchQuery || '');
    R.state.searchQuery = q;
    const chips = ['陶藝', '音樂', '親子', '幼稚園', '中西區'];
    const html = '<div class="page-pad stack">' +
      '<div style="position:relative;"><input id="search-input" class="input" style="border-radius:var(--r-pill);" placeholder="輸入課程、活動或學校名稱" value="' + esc(q) + '" data-input="searchQuery" autofocus></div>' +
      '<div class="chip-row">' + chips.map(c => '<button type="button" class="chip' + (q === c ? ' selected' : '') + '" data-action="search-suggest" data-value="' + esc(c) + '">' + esc(c) + '</button>').join('') + '</div>' +
      '<div id="search-results">' + searchResultsHtml(q) + '</div>' +
    '</div>';
    return { html, headerHtml: R.header({ title: '搜尋', fallback: '/proto/home' }) };
  };

  R.actions['search-suggest'] = function (el) {
    R.navigate('/proto/search?q=' + encodeURIComponent(el.dataset.value), { replace: true });
  };
  R.actions['home-module-page'] = function (el) {
    R.state.homeModulePage = Number(el.dataset.value) || 1;
    R.renderApp({ keepScroll: true });
  };

  /* Directory Hub */
  const HUB_GROUPS = [
    {
      title: '核心與導航', desc: 'Home、目錄、搜尋、通知',
      routes: [
        ['/proto/home', '首頁 Home', '16 模組兩頁泡泡格 + VIP + 本週計畫'],
        ['/proto/hub', '參考目錄 Hub', '全部路由、角色切換、語言、會員層級與重置'],
        ['/proto/search', '搜尋', '本地即時搜尋課程／活動／學校'],
        ['/proto/notifications', '訊息通知', '通知列表與已讀狀態'],
        ['/proto/sign-in', '登入畫面', '驗證碼與同意條款狀態機']
      ]
    },
    {
      title: '發現、課程、活動、比賽與報名', desc: '課程／機構／比賽詳情與四步報名',
      routes: [
        ['/proto/courses?tab=org', '發現 - 機構', '?tab=org 選機構；支援地區篩選（含中西區）'],
        ['/proto/courses?tab=course', '發現 - 課程', '課程卡片與地區篩選'],
        ['/proto/courses?tab=activity', '發現 - 活動', '活動卡片與地區篩選'],
        ['/proto/courses/course/cs1', '課程詳情 cs1', '價錢 Hero、課程／課表／機構 tabs、立即預約'],
        ['/proto/courses/org/org0', '機構詳情', '機構介紹、認證徽章與旗下課程'],
        ['/proto/courses/compare?a=cs1&b=cs2', '課程比較', '兩科課程並排比較'],
        ['/proto/play/activities', '活動列表', '時間／分類／自選／排序 4 篩選 sheet 與空狀態'],
        ['/proto/play/ac1', '活動詳情 ac1', '收費／日程／須知 tabs + 聯絡／報名'],
        ['/proto/matches', '比賽列表', '類別 tab、排序與節假日 sheet'],
        ['/proto/matches/m1?state=open', '比賽詳情（開放）', '?state=open 強制開放報名'],
        ['/proto/matches/m4?state=ended', '比賽詳情（已截止）', '?state=ended 報名已結束橫額'],
        ['/proto/matches/m1/enroll', '比賽報名流程', '項目 → 參賽者 → 支付 → 成功 共用模板'],
        ['/proto/play/ac1/enroll?kind=course', '活動／課程報名流程', '共用 Enrollment 狀態機'],
        ['/proto/matches/orders/ord1', '訂單票券詳情', '核銷碼 4821、QR 預覽與狀態切換'],
        ['/proto/matches/mine', '我的比賽／活動', '全部／待使用／已完成／已失效／售後中'],
        ['/proto/matches/mine/certs', '證書列表', '已領取／待領取證書'],
        ['/proto/matches/mine/certs/cf2', '證書詳情 cf2', '領取證書互動示範'],
        ['/proto/schools', '學校列表', '階段／地區／校網（前置條件提示）篩選'],
        ['/proto/schools/sc1', '學校詳情 sc1', '學校資料與聯絡按鈕']
      ]
    },
    {
      title: '我的 Me 與家庭', desc: 'Me 主頁、設定、私隱、孩子檔案與邀請',
      routes: [
        ['/proto/me', 'Me 主頁', '漸層帶、家庭成員、完成度、會員權益、11 行選單'],
        ['/proto/me/profile', '個人檔案', '顯示名稱編輯'],
        ['/proto/me/settings', '設定', '外觀、通知、私隱、語言'],
        ['/proto/me/settings/notifications', '通知設定', '開關與安靜時段'],
        ['/proto/me/settings/privacy', '私隱設定', '本地 JSON 匯出預覽與註銷申請狀態機'],
        ['/proto/me/language', '語言設定', '繁體中文（香港）／English'],
        ['/proto/me/favorites', '我的收藏', '收藏清單移除與狀態篩選'],
        ['/proto/home/family-members', '家庭成員名單', '大人、小孩與姐姐角色卡'],
        ['/proto/me/family/invite', '邀請家人', '角色 chips 與假邀請連結產生'],
        ['/proto/invite', '邀請好友（米星）', '複製邀請碼 DEMO88 與紀錄連結'],
        ['/proto/invite/records', '邀請紀錄', '好友邀請獎賞紀錄'],
        ['/proto/me/documents', '我的文件', '分類篩選與新增文件 sheet'],
        ['/proto/me/children', '孩子檔案列表', '家庭成員徽章、添加孩子入口'],
        ['/proto/me/child', '新增孩子', '姓名驗證、階段與性別卡片'],
        ['/proto/me/children/c1?tab=basic', '孩子詳情 c1', '基本資料／報名活動／證書記錄 3 tabs'],
        ['/proto/me/family-report', '我家庭嘅報告', '未有結果 ↔ 生成報告切換'],
        ['/proto/me/contact', '聯繫我們', 'WhatsApp 示範按鈕'],
        ['/proto/me/about', '關於 Aimeee', '版本與本地示範聲明'],
        ['/proto/me/partner', '合作與夥伴', '合作入駐資料表單'],
        ['/proto/account/area', '補充家庭信息', '完成步驟提升完成度 60% → 100%']
      ]
    },
    {
      title: '意見、會員、米星與 AI 工具', desc: 'Wishes、VIP、米星錢包、獎勵與小銀行',
      routes: [
        ['/proto/wishes', '改善意見（預設提意見）', '兩模式 hub；草稿切換保留'],
        ['/proto/wishes?tab=board', '大家的意見（Board）', '4 狀態甜甜圈、篩選／排序、無限重複投票凍結排序'],
        ['/proto/vip', '會員方案 VIP', '月費／年費與限時贈送條件顯示'],
        ['/proto/vip?tier=ssvip&billing=yearly', '會員方案 SSVIP 年費', '無限 AI 額度方案'],
        ['/proto/stars', '米星錢包', '簽到領米星、餘額與 2×3 商品格'],
        ['/proto/stars/records', '米星明細', '正負異動帳本'],
        ['/proto/stars/shop', '米星商城', '全部商品與狀態篩選'],
        ['/proto/stars/shop/sp1', '商品詳情 sp1', '5 種庫存狀態預覽與兌換確認'],
        ['/proto/ai-tools', 'AI 工具（只 2 卡）', '獎勵 + 模擬小銀行（PO-042）'],
        ['/proto/ai-tools/rewards', '獎勵（兒童星星）', '每日任務確認加星、禮物兌換獨立帳'],
        ['/proto/ai-tools/bank', '模擬小銀行', '入錢／使錢需家長確認，獨立零用錢帳']
      ]
    },
    {
      title: '任務包與 AI 對話', desc: 'Tasks 階梯、Day 完成與顧問聊天',
      routes: [
        ['/proto/tasks', '任務市場', '任務包清單與篩選'],
        ['/proto/tasks/mine', '我的任務包', '進度追蹤'],
        ['/proto/tasks/fake-l1-pack', '任務包詳情', '7 日階梯與開始／繼續'],
        ['/proto/tasks/fake-l1-pack/days', '7 天日程列表', '全部日子狀態'],
        ['/proto/tasks/fake-l1-pack/days/1', 'Day 1 任務步驟', '步驟、反應→回應、不想做提示與完成'],
        ['/proto/tasks/fake-l1-pack/days/1/done', 'Day 完成頁', '目前進度 n/7 與下一天 CTA（亦可用內頁按鈕完成）'],
        ['/proto/chat/pick', '選擇 AI 顧問', '4 位顧問卡，中心吉祥物 eee 目的地'],
        ['/proto/chat', 'AI 對話', '首次私隱同意 sheet、建議句、點讚／點踩、配額 modal']
      ]
    },
    {
      title: '日曆、姐姐日程與育兒', desc: '全部日曆、sis 4 tabs、孕吐 CRUD、BB 記錄',
      routes: [
        ['/proto/calendar', '全部日曆', '2027年1月（星期五起，offset 4）、新增日程'],
        ['/proto/calendar/helper', '姐姐日程 - 日程', '週切換、持久已加入狀態'],
        ['/proto/calendar/helper?tab=holiday', '姐姐日程 - 放假', 'Siti 卡片、放假申請與對話 sheet'],
        ['/proto/calendar/helper?tab=chores', '姐姐日程 - 家務', 'Figma 無畫面示範清單'],
        ['/proto/calendar/helper?tab=child-records', '姐姐日程 - 小朋友紀錄', '共用 babyLogs、空狀態與模擬記一筆'],
        ['/proto/parenting', '育兒 Hub（階段切換）', '懷孕中／BB 出世後切換'],
        ['/proto/parenting/pregnancy', '孕期日誌首頁', '16週3天與心情記錄'],
        ['/proto/parenting/vomit', '孕吐記錄', '新增／編輯／刪除三段式 CRUD 與 7 日柱狀圖'],
        ['/proto/parenting/baby-log', 'BB 日常記錄', '4 個 TrackSheet 寫入共用 babyLogs'],
        ['/proto/parenting/timeline', '成長時間線', '記低第一次里程碑'],
        ['/proto/parenting/pregcal', '孕期日曆', '通用清單模板'],
        ['/proto/parenting/prep', '待產包清單', '勾選互動'],
        ['/proto/parenting/milestones', '孕期里程碑', '里程碑卡片'],
        ['/proto/parenting/kicks', '胎動記錄', '一按計數器'],
        ['/proto/parenting/todo', '孕期待辦', '待辦清單'],
        ['/proto/parenting/notices', '產檢提示', '產檢預約提示卡'],
        ['/proto/parenting/vaccines', '疫苗接種計劃', '香港免疫接種示範狀態更新'],
        ['/proto/parenting/mum-log', '媽媽日誌', '心情／症狀／一句話儲存'],
        ['/proto/parenting/food', '副食記錄', '食物記錄清單']
      ]
    },
    {
      title: '非家長角色外殼', desc: '姐姐、陪月、長輩、司機與門市職員',
      routes: [
        ['/proto/helper', '姐姐模式 Home', '預設英文 Today／Schedule／Log'],
        ['/proto/helper/log', '姐姐快速記錄', '8 個快速記錄 tiles 寫入 babyLogs + 一鍵睇家長視角'],
        ['/proto/helper/leave', '姐姐放假頁', '英文放假資訊與申請'],
        ['/proto/helper/family', '姐姐家庭頁', '服務家庭聯絡資訊'],
        ['/proto/nanny', '陪月模式', '照顧須知與 999 安全提示 dialog'],
        ['/proto/grandparent', '長輩模式', '大字版問 Aimee 與交接三按鈕'],
        ['/proto/driver', '司機模式', '今日接送行程狀態切換'],
        ['/proto/staff', '門市核銷模式', '輸入 4821 核銷 ord1 至已核銷']
      ]
    }
  ];

  V.hub = function () {
    const st = R.state;
    const rolesHtml = '<div class="grid-2">' + F.roles.map(r =>
      '<button type="button" class="card soft" style="text-align:left; border:' + (st.role === r.id ? '2px solid var(--chip-selected-border); background:var(--chip-selected-bg)' : '1px solid var(--hairline-cool)') + '" data-action="hub-role" data-value="' + r.id + '">' +
      '<div class="fs-14 fw-700">' + esc(r.labelZh) + '</div>' +
      '<div class="fs-12 muted">' + esc(r.labelEn) + '</div>' +
      '<div class="fs-11 ink-accent" style="margin-top:var(--s4);">' + esc(r.homeRoute) + '</div></button>'
    ).join('') + '</div>';

    const html = '<div class="page-pad stack-lg">' +
      '<div class="card" style="background:var(--peach-soft); border-color:var(--hairline);">' +
        '<div class="fs-16 fw-700">參考介面說明</div>' +
        '<p class="fs-13 muted lh" style="margin-top:var(--s4);">全部畫面只使用本地假資料，所有變動儲存於記憶體。支援手機框與全頁寬度預覽、角色切換、語言切換與一鍵重置。</p>' +
      '</div>' +

      '<section><div class="section-head" style="margin-top:0;"><h2 class="section-title">切換角色（6 個模式）</h2></div>' + rolesHtml + '</section>' +

      '<section class="card stack">' +
        '<div class="row-between"><div><div class="fs-14 fw-700">介面語言 Language</div><div class="fs-12 muted">當前：' + esc(st.lang === 'en' ? 'English' : '繁體中文（香港）') + '</div></div>' +
        '<div class="chip-row">' +
          '<button type="button" class="chip' + (st.lang !== 'en' ? ' selected' : '') + '" data-action="set-lang" data-value="zh-HK">繁體中文</button>' +
          '<button type="button" class="chip' + (st.lang === 'en' ? ' selected' : '') + '" data-action="set-lang" data-value="en">English</button>' +
        '</div></div>' +
        '<div class="row-between" style="flex-wrap:wrap;"><div><div class="fs-14 fw-700">會員層級測試</div><div class="fs-12 muted">用於測試 AI 配額與會員權益</div></div>' +
        '<div class="chip-row">' + ['free', 'vip', 'svip', 'ssvip'].map(t =>
          '<button type="button" class="chip' + (st.userTier === t ? ' selected' : '') + '" data-action="hub-tier" data-value="' + t + '">' + t.toUpperCase() + '</button>'
        ).join('') + '</div></div>' +
        '<div class="row-wrap">' +
          '<button type="button" class="btn btn-outline btn-sm" data-action="hub-reset-consent">重新顯示 AI 私隱聲明</button>' +
          '<button type="button" class="btn btn-danger btn-sm" data-action="hub-reset-data">重置示範資料</button>' +
        '</div>' +
      '</section>' +

      HUB_GROUPS.map(g => '<section class="hub-group">' +
        '<div class="section-head" style="margin-top:0;"><div><h2 class="section-title">' + esc(g.title) + '</h2><div class="fs-12 muted">' + esc(g.desc) + '</div></div></div>' +
        '<div class="card menu-list" style="padding:0 var(--s16);">' +
          g.routes.map(([route, name, desc]) =>
            '<a href="#' + route + '" class="hub-row">' +
            '<div style="min-width:0;flex:1;"><div class="fw-600">' + esc(name) + '</div>' +
            '<div class="fs-12 muted lh">' + esc(desc) + '</div>' +
            '<div class="fs-11 muted">' + esc(route) + '</div></div>' +
            '<span class="ink-accent">›</span></a>'
          ).join('') +
        '</div></section>').join('') +
    '</div>';
    return { html, headerHtml: R.header({ title: '目錄與流程總覽', sub: 'Route Directory & Role Switcher', fallback: '/proto/home', rightHtml: '<a href="#/proto/home" class="pill-link ghost">首頁</a>' }) };
  };

  R.actions['hub-role'] = el => R.switchRole(el.dataset.value);
  R.actions['set-lang'] = el => {
    R.setLang(el.dataset.value);
    R.toast(el.dataset.value === 'en' ? 'Language switched to English' : '已切換為繁體中文');
  };
  R.actions['hub-tier'] = el => {
    R.state.userTier = el.dataset.value;
    R.renderApp({ keepScroll: true });
    R.toast('會員層級已設為 ' + el.dataset.value.toUpperCase());
  };
  R.actions['hub-reset-consent'] = () => {
    R.state.aiConsentGiven = false;
    R.toast('AI 私隱聲明已重置，下次入 chat 會再顯示');
  };
  R.actions['hub-reset-data'] = () => R.resetData();

  R.actions['switch-lang-header'] = () => {
    R.setLang(R.state.lang === 'en' ? 'zh-HK' : 'en');
  };
  R.actions['open-role-switcher'] = () => {
    R.navigate('/proto/hub');
  };

  V.notifications = function () {
    const items = R.state.notificationsRead || {};
    const list = [
      { id: 'n1', title: '活動報名提醒', body: '你收藏的「冬日手捏陶杯親子工作坊」1月10日截止報名。', time: '10 分鐘前', go: '/proto/play/ac1' },
      { id: 'n2', title: '任務包新進度', body: '今日同小朋友一齊玩 5 分鐘小遊戲啦。', time: '2 小時前', go: '/proto/tasks/fake-l1-pack' },
      { id: 'n3', title: '姐姐放假申請已同意', body: 'Siti 1月7日–1月13日 放假申請狀態已更新。', time: '昨天', go: '/proto/calendar/helper?tab=holiday' }
    ];
    const html = '<div class="page-pad stack">' +
      list.map(n => '<div class="card"><div class="row-between"><span class="badge ' + (items[n.id] ? 'gray' : 'peach') + '">' + (items[n.id] ? '已讀' : '未讀') + '</span><span class="fs-12 muted">' + n.time + '</span></div>' +
        '<div class="fs-16 fw-700" style="margin-top:var(--s8);">' + n.title + '</div>' +
        '<p class="fs-13 muted lh" style="margin-top:var(--s4);">' + n.body + '</p>' +
        '<div class="row-between" style="margin-top:var(--s12);"><button type="button" class="text-btn" data-action="notif-read" data-value="' + n.id + '">標記已讀</button>' +
        '<a href="#' + n.go + '" class="text-btn">查看詳情 ›</a></div></div>').join('') +
    '</div>';
    return { html, headerHtml: R.header({ title: '訊息通知', fallback: '/proto/home' }) };
  };
  R.actions['notif-read'] = el => {
    R.state.notificationsRead = R.state.notificationsRead || {};
    R.state.notificationsRead[el.dataset.value] = true;
    R.renderApp({ keepScroll: true });
    R.toast('已標記為已讀');
  };

  const INFO_MODULES = {
    '/proto/expert-directory': { title: '專家目錄', icon: 'icon_expert', desc: '兒童發展、升學與家庭教養顧問陣容（示範資料）', kind: 'experts' },
    '/proto/experts': { title: '專家教學', icon: 'icon_video', desc: '精選短片與專家分享系列，挑選一集開始觀看', kind: 'videos' },
    '/proto/test': { title: '天賦測試', icon: 'icon_test', desc: '親子互動小測驗入口（示範，不作標籤用途）', kind: 'quiz' },
    '/proto/employment': { title: '僱傭資訊', icon: 'icon_employment', desc: '聘請家庭幫手流程、注意事項與常用聯絡', kind: 'list' },
    '/proto/travel': { title: '親子旅遊', icon: 'icon_travel', desc: '適合親子出遊的輕鬆行程靈感', kind: 'cards' },
    '/proto/admissions': { title: '升學資訊', icon: 'icon_admissions', desc: '幼稚園、小學入學資訊與重要日期提醒', kind: 'cards' },
    '/proto/gala': { title: '親子盛會', icon: 'icon_gala', desc: '年度親子節目與精選活動票務資訊', kind: 'cards' }
  };

  V.infoModule = function (route, config) {
    const key = Object.keys(INFO_MODULES).find(k => k === route.path) || '/proto/expert-directory';
    const cfg = INFO_MODULES[key];
    let body = '';
    if (cfg.kind === 'experts') {
      body = '<div class="grid-2">' + F.advisors.map(a =>
        '<div class="card"><div class="avatar tint-lavender" style="margin-bottom:var(--s8);">' + esc(a.nameZh.slice(0, 1)) + '</div>' +
        '<div class="fs-14 fw-700">' + esc(a.nameZh) + '</div><div class="fs-12 muted lh">' + esc(a.roleZh) + '</div>' +
        '<button type="button" class="btn btn-secondary btn-sm" style="margin-top:var(--s12);width:100%;" data-action="book-advisor" data-value="' + a.id + '">預約諮詢</button></div>'
      ).join('') + '</div>';
    } else if (cfg.kind === 'videos') {
      body = '<div class="stack">' + ['親子共讀三步曲：由繪本開始對話', '幼儿感統遊戲在家點樣玩', '面試唔使急：家長心态準備'].map((t, i) =>
        '<div class="card row-between"><div><div class="fs-14 fw-700">' + esc(t.replace('幼儿', '幼兒').replace('心态', '心態')) + '</div><div class="fs-12 muted">約 ' + (4 + i * 2) + ' 分鐘 · 示範短片</div></div>' +
        '<button type="button" class="btn btn-primary btn-sm" data-action="play-video-demo" data-value="' + esc(t) + '">播放</button></div>'
      ).join('') + '</div>';
    } else if (cfg.kind === 'quiz') {
      body = '<div class="card stack"><div class="fs-16 fw-700">親子觀察小測驗（3 題）</div>' +
        '<p class="fs-13 muted lh">透過日常觀察了解小朋友嘅興趣傾向，結果只供參考，唔會幫小朋友貼標籤。</p>' +
        '<button type="button" class="btn btn-primary btn-block" data-action="start-quiz-demo">開始 3 題小測驗</button></div>';
    } else {
      body = '<div class="stack">' + [
        ['報名簡介會及申請時間表', '列出 2027 年度主要申請日子與準備文件清單。'],
        ['親身體驗活動與開放日', '精選院校及親子場地開放日，記低你感興趣的場次。'],
        ['家庭實用貼士與常見問題', '由過來人家長分享嘅準備小貼士（本地示範文字）。']
      ].map(([t, d]) => '<div class="card"><div class="fs-16 fw-700">' + t + '</div><p class="fs-13 muted lh" style="margin:6px 0 12px;">' + d + '</p><button type="button" class="btn btn-outline btn-sm" data-action="info-module-save" data-value="' + esc(t) + '">收藏提醒</button></div>').join('') + '</div>';
    }
    const hero = '<div class="card r24" style="background:var(--peach-soft); border-color:var(--hairline);"><div class="row"><img src="assets/' + cfg.icon + '.png" alt="" style="width:56px;height:56px;object-fit:contain;"><div><div class="fs-18 fw-700">' + esc(cfg.title) + '</div><div class="fs-13 muted lh">' + esc(cfg.desc) + '</div></div></div></div>';
    return { html: '<div class="page-pad stack">' + hero + body + '</div>', headerHtml: R.header({ title: cfg.title, fallback: '/proto/home' }) };
  };

  R.actions['book-advisor'] = el => {
    R.openSheet('bookAdvisor', { advisorId: el.dataset.value });
  };
  R.sheetRenderers.bookAdvisor = data => {
    const a = F.advisors.find(x => x.id === data.advisorId) || F.advisors[0];
    return R.sheetShell('預約諮詢（示範）',
      '<div class="fs-14 fw-700">' + esc(a.nameZh) + '</div><p class="fs-13 muted lh" style="margin:6px 0 12px;">' + esc(a.roleZh) + '</p>' +
      R.fieldInput('備註想傾嘅主題', 'topic', '例如：小朋友學習節奏') +
      '<button type="button" class="btn btn-primary btn-block" style="margin-top:var(--s16);" data-action="confirm-book-advisor" data-value="' + a.id + '">提交預約申請</button>');
  };
  R.actions['confirm-book-advisor'] = () => {
    R.closeOverlay();
    R.toast('已提交預約申請（本地示範，不會收費）');
  };
  R.actions['play-video-demo'] = el => {
    R.openDialog('infoMsg', { title: '播放示範', body: '播放「' + el.dataset.value + '」（本地原型不載入外部影片）。' });
  };
  R.dialogRenderers.infoMsg = d => R.dialogShell(d.title || '提示', '<p>' + esc(d.body || '') + '</p>', '<button type="button" class="btn btn-primary" data-action="close-overlay">知道啦</button>');
  R.actions['start-quiz-demo'] = () => {
    R.openDialog('infoMsg', { title: '小測驗（示範）', body: '第 1 題：小朋友聽故事時，最投入嘅時刻係咩？<br><br>A. 主角冒險時<br>B. 角色說話時<br>C. 翻頁搵圖案時<br><br><button type="button" class="btn btn-primary btn-sm" data-action="quiz-finish">完成並睇鼓勵小結</button>' });
  };
  R.actions['quiz-finish'] = () => {
    R.openDialog('infoMsg', { title: '多謝你嘅觀察！', body: '小朋友對故事有好奇心，平時可以多啲問佢「你覺得跟住會點？」，跟住佢嘅節奏一齊探索啦。' });
  };
  R.actions['info-module-save'] = el => {
    R.toast('已加入提醒：' + el.dataset.value);
  };

  V.accountArea = function () {
    const steps = [
      ['address', '屋企地區', '已選：中西區（示例）'],
      ['schooling', '小朋友就學階段', '幼稚園／小學階段資料'],
      ['interests', '家庭興趣方向', '手作、音樂、戶外活動'],
      ['schedule', '平日作息時間', '接送與休息時間段']
    ];
    const map = R.state.profileAreaSteps;
    const html = '<div class="page-pad stack">' +
      '<div class="card"><div class="row-between"><span class="fs-14 fw-700">家庭信息完成度</span><span class="fs-20 fw-700 ink-accent">' + R.state.familyProfilePct + '%</span></div>' +
      '<div class="progress-track" style="margin-top:var(--s8);"><div class="progress-fill" style="width:' + R.state.familyProfilePct + '%;"></div></div></div>' +
      steps.map(([k, t, sub]) => '<button type="button" class="card row-between" style="width:100%;text-align:left;" data-action="toggle-area-step" data-value="' + k + '">' +
        '<div><div class="fs-14 fw-700">' + t + '</div><div class="fs-12 muted">' + sub + '</div></div>' +
        '<span class="badge ' + (map[k] ? 'green' : 'gray') + '">' + (map[k] ? '✓ 已補充' : '待補充') + '</span></button>').join('') +
      '<button type="button" class="btn btn-primary btn-block btn-lg" data-action="save-area-profile">儲存家庭信息</button>' +
    '</div>';
    return { html, headerHtml: R.header({ title: '補充家庭信息', fallback: '/proto/me' }) };
  };
  R.actions['toggle-area-step'] = el => {
    const k = el.dataset.value;
    R.state.profileAreaSteps[k] = !R.state.profileAreaSteps[k];
    R.renderApp({ keepScroll: true });
  };
  R.actions['save-area-profile'] = () => {
    const done = Object.values(R.state.profileAreaSteps).filter(Boolean).length;
    R.state.familyProfilePct = Math.min(100, 60 + done * 10);
    R.toast('家庭信息完成度已更新至 ' + R.state.familyProfilePct + '%');
    R.renderApp({ keepScroll: true });
  };

  V.partner = function () {
    return {
      html: '<div class="page-pad stack"><div class="card"><div class="fs-18 fw-700">合作與夥伴</div><p class="fs-13 muted lh" style="margin-top:var(--s8);">歡迎教育機構、活動主辦方或社福夥伴留下合作意向，呢度只係本地示範表單。</p></div>' +
        '<div class="card stack"><label class="field-label" style="margin-top:0;">機構／品牌名稱</label><input class="input" id="partner-name" placeholder="例如：彩虹手作工房">' +
        '<label class="field-label">合作方向</label><input class="input" id="partner-topic" placeholder="課程上架、活動聯辦…">' +
        '<button type="button" class="btn btn-primary btn-block" data-action="submit-partner">提交合作意向</button></div></div>',
      headerHtml: R.header({ title: '合作與夥伴', fallback: '/proto/me' })
    };
  };
  R.actions['submit-partner'] = () => {
    const n = document.getElementById('partner-name');
    if (!n || !n.value.trim()) { R.toast('請先填寫機構名稱'); return; }
    R.toast('已收到「' + n.value.trim() + '」的合作意向（示範）');
  };
})(window.RefApp);
