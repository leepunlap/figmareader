window.RefApp = window.RefApp || {};
(function (R) {
  const V = R.Views = R.Views || {};
  const F = window.FAKE_DATA;
  const esc = s => R.esc(s);
  const WK = ['日', '一', '二', '三', '四', '五', '六'];
  const WK_MON = ['一', '二', '三', '四', '五', '六', '日'];

  /* ===================== Calendar ===================== */
  V.calendar = function (route) {
    const st = R.state;
    const mOff = st.calendarMonthOffset || 0;
    const dateBase = new Date(2027, mOff, 1);
    const year = dateBase.getFullYear();
    const month = dateBase.getMonth();
    const monthLabel = mOff === 0 ? F.meta.monthLabel : year + '年' + (month + 1) + '月';
    const daysInMonth = new Date(year, month + 1, 0).getDate();
    const offset = (new Date(year, month, 1).getDay() + 6) % 7;
    const selDay = Math.min(daysInMonth, st.calendarDay || 1);
    st.calendarDay = selDay;
    const listMode = st.calendarListMode || 'day';

    let cells = '';
    for (let i = 0; i < offset; i++) cells += '<div class="cal-day"></div>';
    for (let d = 1; d <= daysInMonth; d++) {
      const hasEv = mOff === 0 && st.calendarEvents.some(e => e.day === d);
      cells += '<button type="button" class="cal-day' + (d === selDay ? ' selected' : '') + '" data-action="cal-select-day" data-value="' + d + '">' +
        '<span>' + d + '</span><span class="cal-dots">' + (hasEv ? '<i></i>' : '') + '</span></button>';
    }
    const selDate = new Date(year, month, selDay);
    const selHeading = (month + 1) + '月' + selDay + '日（星期' + WK[selDate.getDay()] + '）';
    const evList = st.calendarEvents.filter(e => listMode === 'all' || (mOff === 0 && e.day === selDay)).sort((a, b) => a.day - b.day);

    return {
      html: '<div class="page-pad stack">' +
        '<div class="card r24">' +
          '<div class="row-between">' +
            '<button type="button" class="icon-btn" data-action="cal-month" data-value="-1" aria-label="上個月">‹</button>' +
            '<button type="button" class="fs-18 fw-700" data-action="open-sheet" data-sheet="monthPicker">' + esc(monthLabel) + ' ▾</button>' +
            '<button type="button" class="icon-btn" data-action="cal-month" data-value="1" aria-label="下個月">›</button>' +
          '</div>' +
          '<div class="cal-grid" style="margin-top:var(--s12);">' + WK_MON.map(w => '<div class="fs-12 muted fw-600" style="height:28px;">' + w + '</div>').join('') + cells + '</div>' +
        '</div>' +
        '<div class="row-between"><h2 class="fs-18 fw-700">' + esc(selHeading) + '</h2><button type="button" class="btn btn-primary btn-sm" data-action="open-sheet" data-sheet="addCalendarEvent">＋ 新增日程</button></div>' +
        '<div class="row-between">' +
          '<div class="chip-row">' +
            '<button type="button" class="chip' + (listMode === 'day' ? ' selected' : '') + '" data-action="cal-list-mode" data-value="day">當日日程</button>' +
            '<button type="button" class="chip' + (listMode === 'all' ? ' selected' : '') + '" data-action="cal-list-mode" data-value="all">全部日程</button>' +
          '</div>' +
          '<a href="#/proto/calendar/helper" class="pill-link ghost">姐姐日程 ›</a>' +
        '</div>' +
        (evList.length ? evList.map(ev =>
          '<button type="button" class="card row-between" style="width:100%;text-align:left;" data-action="open-event-detail" data-value="' + ev.id + '">' +
          '<div><div class="fs-14 fw-700">' + (mOff !== 0 || listMode === 'all' ? (ev.day || selDay) + '日 · ' : '') + esc(ev.title) + '</div>' +
          '<div class="fs-12 muted" style="margin-top:4px;">' + esc(ev.timeLabel) + ' · ' + esc(ev.location || '屋企') + '</div></div>' +
          '<span class="ink-accent">›</span></button>').join('') :
          R.emptyCard('呢一日暫時冇日程', '撳「＋ 新增日程」記低下一個家庭安排。', '<button type="button" class="btn btn-primary btn-sm" data-action="open-sheet" data-sheet="addCalendarEvent">＋ 新增日程</button>')) +
      '</div>',
      headerHtml: R.header({ title: '全部日曆', fallback: '/proto/home' })
    };
  };
  R.actions['cal-select-day'] = el => { R.state.calendarDay = Number(el.dataset.value); R.renderApp({ keepScroll: true }); };
  R.actions['cal-month'] = el => {
    R.state.calendarMonthOffset = Math.max(-1, Math.min(2, (R.state.calendarMonthOffset || 0) + Number(el.dataset.value)));
    R.renderApp({ keepScroll: true });
  };
  R.actions['cal-list-mode'] = el => { R.state.calendarListMode = el.dataset.value; R.renderApp({ keepScroll: true }); };
  R.actions['open-event-detail'] = el => {
    const ev = R.state.calendarEvents.find(x => x.id === el.dataset.value);
    if (ev) R.openSheet('eventDetail', { event: ev });
  };
  R.sheetRenderers.eventDetail = data => {
    const ev = data.event;
    return R.sheetShell('日程詳情',
      '<div class="stack"><div class="fs-18 fw-700">' + esc(ev.title) + '</div>' +
      '<div class="fs-14 muted">1月' + (ev.day || 1) + '日 · ' + esc(ev.timeLabel) + '</div>' +
      '<div class="fs-14 muted">地點：' + esc(ev.location || '未設定') + '</div>' +
      '<a href="#/proto/calendar" class="btn btn-primary btn-block" data-action="close-overlay">查看詳情</a></div>');
  };
  R.sheetRenderers.monthPicker = () => R.sheetShell('選擇月份',
    '<div class="grid-3">' + [['-1', '2026年12月'], ['0', '2027年1月'], ['1', '2027年2月'], ['2', '2027年3月']].map(([k, l]) =>
      '<button type="button" class="chip' + (String(R.state.calendarMonthOffset || 0) === k ? ' selected' : '') + '" data-action="pick-cal-month" data-value="' + k + '">' + l + '</button>').join('') + '</div>');
  R.actions['pick-cal-month'] = el => {
    R.state.calendarMonthOffset = Number(el.dataset.value);
    R.closeOverlay();
    R.renderApp({ keepScroll: true });
  };
  R.sheetRenderers.addCalendarEvent = () => {
    R.state.sheetForm.evDay = R.state.sheetForm.evDay || R.state.calendarDay || 1;
    return R.sheetShell('新增日程',
      R.fieldInput('日程名稱', 'evTitle', '例如：Mia 體檢') +
      R.fieldInput('時間', 'evTime', '例如：15:00–16:00') +
      R.fieldInput('地點（選填）', 'evLoc', '例如：健康院') +
      '<label class="field-label">日期（1月幾號）</label><div class="row">' +
      '<button type="button" class="icon-btn" data-action="ev-day-step" data-value="-1">−</button>' +
      '<span class="fs-18 fw-700" style="flex:1;text-align:center;">1月' + R.state.sheetForm.evDay + '日</span>' +
      '<button type="button" class="icon-btn" data-action="ev-day-step" data-value="1">＋</button></div>' +
      '<button type="button" class="btn btn-primary btn-block" style="margin-top:var(--s16);" data-action="save-calendar-event">儲存</button>');
  };
  R.actions['ev-day-step'] = el => {
    R.state.sheetForm.evDay = Math.max(1, Math.min(31, (R.state.sheetForm.evDay || 1) + Number(el.dataset.value)));
    R.renderOverlay();
  };
  R.actions['save-calendar-event'] = () => {
    const title = (R.state.sheetForm.evTitle || '').trim();
    if (!title) { R.toast('請輸入日程名稱'); return; }
    const day = R.state.sheetForm.evDay || 1;
    R.state.calendarEvents.push({ id: 'ev-' + R.nextSeq(), day, title, timeLabel: (R.state.sheetForm.evTime || '').trim() || '10:00–11:00', kind: 'custom', location: (R.state.sheetForm.evLoc || '').trim() || '屋企' });
    R.state.calendarDay = day;
    R.state.calendarMonthOffset = 0;
    R.closeOverlay();
    R.renderApp({ keepScroll: true });
    R.toast('已新增 1月' + day + '日 日程');
  };

  /* ===================== sis 姐姐日程 4 tabs ===================== */
  function sisWeekDates(weekOffset) {
    const mon = new Date(2026, 11, 28 + weekOffset * 7);
    return Array.from({ length: 7 }, (_, i) => new Date(mon.getFullYear(), mon.getMonth(), mon.getDate() + i));
  }
  const fmtMD = d => (d.getMonth() + 1) + '月' + d.getDate() + '日';

  const SIS_KIND_LABEL = {
    bottle: '樽餵', breastfeed: '埋身', pump: '泵奶', sleep: '睡眠', nappy: '尿片', temp: '體溫',
    medicine: '藥物', growth: '生長', solids: '副食'
  };

  function sisScheduleHtml() {
    const st = R.state;
    const dates = sisWeekDates(st.sisWeekOffset || 0);
    const wd = st.sisWeekday == null ? 5 : st.sisWeekday;
    const selDate = dates[wd];
    const rangeLabel = fmtMD(dates[0]) + '–' + fmtMD(dates[6]);
    const evs = F.sisEvents.filter(e => e.weekOffset === (st.sisWeekOffset || 0) && e.weekday === wd);
    return '<div class="stack">' +
      '<div class="card r24">' +
        '<div class="row-between">' +
          '<button type="button" class="icon-btn" data-action="sis-week" data-value="-1" aria-label="上一週">‹</button>' +
          '<div class="fs-16 fw-700">' + rangeLabel + '</div>' +
          '<button type="button" class="icon-btn" data-action="sis-week" data-value="1" aria-label="下一週">›</button>' +
        '</div>' +
        '<div class="week-board" style="margin-top:var(--s12);">' +
          dates.map((d, i) => '<button type="button" class="week-col' + (i === wd ? ' selected' : '') + '" data-action="sis-select-weekday" data-value="' + i + '">' +
            '<span class="muted">週' + WK_MON[i] + '</span><span class="week-num">' + d.getDate() + '</span></button>').join('') +
        '</div>' +
        '<div style="margin-top:var(--s16);">' +
          (st.sisJoined
            ? '<div class="joined-strip" data-sis-joined-strip="true">✓ 已加入姐姐日程</div>'
            : '<button type="button" class="btn btn-primary btn-block" data-action="sis-join">加入姐姐日程</button>') +
        '</div>' +
      '</div>' +
      '<div class="row-between"><h3 class="fs-18 fw-700">' + fmtMD(selDate) + '（星期' + WK[selDate.getDay()] + '）</h3><span class="fs-13 muted">' + evs.length + ' 項安排</span></div>' +
      (evs.length ? evs.map(ev =>
        '<div class="event-card"><div class="event-bar' + (ev.tone === 'green' ? ' green' : '') + '"></div>' +
        '<div class="event-time"><span>' + esc(ev.start) + '</span><span class="muted" style="font-weight:400;">' + esc(ev.end) + '</span></div>' +
        '<div class="event-body"><div class="fs-14 fw-700">' + esc(ev.title) + '</div><div class="fs-12 muted lh">' + esc(ev.subtitle) + '</div></div></div>').join('')
        : '<div class="card soft" style="text-align:center;padding:var(--s24);"><div class="fs-14 fw-600 muted">當日未有安排</div></div>') +
      '<a href="#/proto/calendar" class="btn btn-primary btn-block">開啟日曆</a>' +
    '</div>';
  }

  function sisHolidayHtml() {
    const st = R.state;
    return '<div class="stack">' +
      '<h3 class="fs-18 fw-700">休息日與假期</h3>' +
      '<div class="card row-between"><div class="row"><span class="avatar tint-coral" style="background:var(--date-blob-peach);color:var(--accent-text);">S</span>' +
      '<div><div class="fs-16 fw-700">Siti</div><div class="fs-12 muted">固定休息日</div></div></div><span class="chip peach" style="background:var(--peach-soft);">' + esc(F.helper.restDayLabel) + '</span></div>' +
      '<div class="card stack">' +
        '<div class="row-between"><span class="fs-16 fw-700">放假申請</span><span class="badge green">✓ 已同意</span></div>' +
        '<div class="leave-panel">' +
          '<div><div class="fs-12 muted">開始・' + esc(F.helper.startWeekdayLabel) + '</div><div class="fs-16 fw-700">' + esc(F.helper.startDateLabel) + '</div></div>' +
          '<span class="fs-18 ink-accent">→</span>' +
          '<div><div class="fs-12 muted">結束・' + esc(F.helper.endWeekdayLabel) + '</div><div class="fs-16 fw-700">' + esc(F.helper.endDateLabel) + '</div></div>' +
        '</div>' +
        '<div class="fs-13 muted">原因：' + esc(F.helper.reason) + '</div>' +
        '<button type="button" class="btn btn-block" style="background:var(--peach-action-bg);color:var(--peach-action-text);" data-action="open-sheet" data-sheet="holidayChat">對話</button>' +
      '</div>' +
      (st.sisHolidayAdjustments.length ? '<div class="card stack" style="background:var(--peach-soft);"><div class="fs-14 fw-700">已記錄的假期安排</div>' +
        st.sisHolidayAdjustments.map(a => '<div class="fs-13">' + esc(a) + '</div>').join('') + '</div>' : '') +
      '<h3 class="fs-18 fw-700">管理假期</h3>' +
      '<div class="grid-2">' +
        '<button type="button" class="card" style="text-align:left;" data-action="open-sheet" data-sheet="adjustRestDay"><div class="menu-icon" style="margin-bottom:var(--s8);">' + R.icon('calendar') + '</div><div class="fs-14 fw-700">調動休息日</div><div class="fs-12 muted" style="margin-top:4px;">改動每週休息日</div></button>' +
        '<button type="button" class="card" style="text-align:left;" data-action="open-sheet" data-sheet="addPublicHoliday"><div class="menu-icon" style="margin-bottom:var(--s8);">' + R.icon('gift') + '</div><div class="fs-14 fw-700">記錄法定假日</div><div class="fs-12 muted" style="margin-top:4px;">加上香港假期日子</div></button>' +
      '</div>' +
    '</div>';
  }

  function sisChoresHtml() {
    const doneCount = R.state.chores.filter(c => c.done).length;
    return '<div class="stack">' +
      '<div class="privacy-box">此分頁 Figma 無畫面示範（0 個畫面），以簡潔清單補足導航；勾選狀態會即時儲存在本機。</div>' +
      '<div class="row-between"><span class="fs-14 muted">今日已完成 ' + doneCount + ' / ' + R.state.chores.length + '</span><button type="button" class="text-btn" data-action="open-sheet" data-sheet="addChore">＋ 新增家務</button></div>' +
      R.state.chores.map(c => '<button type="button" class="card row-between" style="width:100%;text-align:left;" data-action="chore-toggle" data-value="' + c.id + '">' +
        '<span class="fs-14 fw-600" style="' + (c.done ? 'text-decoration:line-through;color:var(--text-secondary);' : '') + '">' + esc(c.title) + '</span>' +
        '<span style="width:24px;height:24px;border-radius:8px;border:2px solid var(--chip-selected-border);background:' + (c.done ? 'var(--cta-start)' : 'var(--surface-card)') + ';color:var(--white);display:inline-flex;align-items:center;justify-content:center;font-size:var(--fs-13);">' + (c.done ? '✓' : '') + '</span></button>').join('') +
      '<button type="button" class="btn btn-outline btn-block" data-action="go-helper-role">切換去姐姐視角</button>' +
    '</div>';
  }

  function sisChildRecordsHtml() {
    const st = R.state;
    const kids = st.childrenList.slice(0, 3);
    const child = kids.find(c => c.id === st.sisChildId) || kids[2] || kids[0];
    st.sisChildId = child.id;
    const dayOff = st.sisDayOffset == null ? 0 : st.sisDayOffset;
    const dObj = new Date(2027, 0, 1 + dayOff);
    const relLabel = dayOff === 0 ? '今日・' : dayOff === -1 ? '昨日・' : '前日・';
    const dateLabel = relLabel + fmtMD(dObj);
    const logs = st.babyLogs.filter(l => l.childId === child.id && (l.dayOffset || 0) === dayOff);
    return '<div class="stack" data-child-records-panel="true">' +
      '<div><h3 class="fs-20 fw-700">小朋友紀錄</h3><p class="fs-13 muted" style="margin-top:4px;">睇返飲食、瞓覺同用藥紀錄。</p></div>' +
      '<div class="row-wrap" style="gap:var(--s8);">' + kids.map(c => {
        const on = c.id === child.id;
        return '<button type="button" class="chip' + (on ? ' selected' : '') + '" style="min-height:40px;padding:6px 12px;' + (on ? 'background:var(--peach-action-bg);border-color:var(--event-bar-orange);' : '') + '" data-action="sis-child-chip" data-value="' + c.id + '">' +
          '<span class="avatar sm" style="width:24px;height:24px;font-size:var(--fs-11);' + (on ? 'background:var(--cta-start);color:var(--white);' : '') + '">' + esc(c.name.slice(0, 1)) + '</span>' + esc(c.name) + '</button>';
      }).join('') + '</div>' +
      '<div class="card row-between" style="padding:12px 14px;">' +
        '<button type="button" class="icon-btn" data-action="sis-day-step" data-value="-1" aria-label="前一日" ' + (dayOff <= -2 ? 'disabled' : '') + '>‹</button>' +
        '<span class="fs-16 fw-700" data-day-offset="' + dayOff + '">' + dateLabel + '</span>' +
        '<button type="button" class="icon-btn" data-action="sis-day-step" data-value="1" aria-label="後一日" ' + (dayOff >= 0 ? 'disabled' : '') + '>›</button>' +
      '</div>' +
      (logs.length
        ? '<div class="stack" data-baby-log-list="' + child.id + '">' + logs.map(l => {
            const isNew = l.id === st.lastAddedLogId;
            return '<div class="card" ' + (isNew ? 'data-latest-helper-log="true" style="border-color:var(--chip-selected-border);"' : '') + '>' +
              '<div class="row-between"><span class="badge peach">' + esc(SIS_KIND_LABEL[l.kind] || l.kind) + '</span><span class="fs-12 muted">' + esc(l.timeLabel) + '</span></div>' +
              '<div class="fs-16 fw-700" style="margin-top:var(--s8);">' + esc(l.summary) + '</div>' +
              '<div class="fs-12 muted" style="margin-top:4px;">記錄人：' + esc(l.byLabel) + '</div></div>';
          }).join('') + '</div>'
        : '<div class="card soft" style="text-align:center;padding:var(--s24) var(--s16);background:var(--page-bg-warm);" data-baby-log-empty="true">' +
          '<img src="assets/eee_fab.png" alt="eee" style="width:72px;height:72px;object-fit:contain;margin:0 auto var(--s12);">' +
          '<div class="fs-16 fw-700">' + esc(child.name) + ' 今日未有紀錄</div>' +
          '<p class="fs-13 muted lh" style="margin-top:var(--s8);">姐姐用手機嘅「Log」記低之後，<br>呢度就會見到。</p></div>') +
      '<button type="button" class="btn btn-secondary btn-block" data-action="sis-sim-log">模擬姐姐記一筆</button>' +
      '<div class="fs-12 muted" style="text-align:center;">想試完整跨角色流程？撳右上角「切換去姐姐視角」入去記一筆再返嚟。</div>' +
    '</div>';
  }

  V.calendarHelper = function (route) {
    const st = R.state;
    const tabMap = {
      schedule: 'schedule', holiday: 'holiday', chores: 'chores', 'child-records': 'child-records',
      '日程': 'schedule', '放假': 'holiday', '家務': 'chores', '小朋友紀錄': 'child-records'
    };
    if (route.query.tab && tabMap[route.query.tab]) st.sisTab = tabMap[route.query.tab];
    if (route.query.child) st.sisChildId = route.query.child;
    if (route.query.dayOffset != null && !isNaN(Number(route.query.dayOffset))) st.sisDayOffset = Number(route.query.dayOffset);
    const tab = st.sisTab || 'schedule';

    const body = tab === 'schedule' ? sisScheduleHtml() : tab === 'holiday' ? sisHolidayHtml() : tab === 'chores' ? sisChoresHtml() : sisChildRecordsHtml();
    const html = '<div class="page-pad stack" style="background:var(--page-bg-warm);min-height:100%;">' +
      '<div class="row-between"><div class="fs-13 muted">姐姐：' + esc(F.helper.name) + '（' + esc(F.helper.restDayLabel) + '休息）</div>' +
      '<button type="button" class="text-btn" data-action="go-helper-role">切換去姐姐視角</button></div>' +
      '<div class="seg" data-sis-tabs="true">' +
        [['schedule', '日程'], ['holiday', '放假'], ['chores', '家務'], ['child-records', '小朋友紀錄']].map(([k, l]) =>
          '<button type="button" class="seg-item' + (tab === k ? ' active' : '') + '" data-action="sis-tab" data-value="' + k + '" data-sis-tab="' + k + '">' + l + '</button>').join('') +
      '</div>' +
      body +
    '</div>';
    const headerHtml = R.header({ title: '姐姐日程', fallback: '/proto/home', rightHtml: '<button type="button" class="pill-link ghost" data-action="go-helper-role">姐姐視角</button>' });
    return { html, headerHtml, warm: true };
  };

  R.actions['sis-tab'] = el => {
    R.state.sisTab = el.dataset.value;
    R.navigate('/proto/calendar/helper?tab=' + el.dataset.value, { replace: true });
  };
  R.actions['sis-week'] = el => {
    R.state.sisWeekOffset = Math.max(-2, Math.min(2, (R.state.sisWeekOffset || 0) + Number(el.dataset.value)));
    R.renderApp({ keepScroll: true });
  };
  R.actions['sis-select-weekday'] = el => { R.state.sisWeekday = Number(el.dataset.value); R.renderApp({ keepScroll: true }); };
  R.actions['sis-join'] = () => { R.state.sisJoined = true; R.renderApp({ keepScroll: true }); R.toast('已加入姐姐日程，轉週都會保留'); };
  R.actions['sis-child-chip'] = el => { R.state.sisChildId = el.dataset.value; R.renderApp({ keepScroll: true }); };
  R.actions['sis-day-step'] = el => {
    R.state.sisDayOffset = Math.max(-2, Math.min(0, (R.state.sisDayOffset || 0) + Number(el.dataset.value)));
    R.renderApp({ keepScroll: true });
  };
  R.actions['sis-sim-log'] = () => {
    const childId = R.state.sisChildId || 'c3';
    const entry = R.addBabyLog({ childId, kind: 'bottle', summary: '樽餵 120 mL（模擬）', timeLabel: R.nowHHMM(), byLabel: '姐姐 Siti', dayOffset: R.state.sisDayOffset || 0 });
    R.renderApp({ keepScroll: true });
    R.toast('已模擬姐姐記低：' + entry.summary);
  };
  R.actions['chore-toggle'] = el => {
    const c = R.state.chores.find(x => x.id === el.dataset.value);
    if (c) { c.done = !c.done; R.renderApp({ keepScroll: true }); }
  };
  R.actions['go-helper-role'] = () => R.switchRole('helper');
  R.actions['back-to-parent-role'] = () => R.switchRole('parent');

  R.sheetRenderers.holidayChat = () => {
    const msgs = R.state.sisHolidayMessages;
    return R.sheetShell('同 Siti 對話（放假申請）',
      '<div class="stack" data-holiday-chat-list="true">' + msgs.map(m =>
        '<div class="msg-row ' + (m.me ? 'user' : 'advisor') + '" style="max-width:100%;"><div class="msg-bubble"><div class="fs-11 muted">' + esc(m.from) + '</div>' + esc(m.text) + '</div></div>').join('') + '</div>' +
      '<div class="row" style="margin-top:var(--s16);"><input class="input" placeholder="輸入訊息…" id="holiday-msg-input" value="' + esc(R.state.holidayDraft || '') + '" data-input="holidayDraft"><button type="button" class="btn btn-primary" data-action="send-holiday-msg">傳送</button></div>');
  };
  R.inputHandlers.holidayDraft = v => { R.state.holidayDraft = v; };
  R.actions['send-holiday-msg'] = () => {
    const t = (R.state.holidayDraft || '').trim();
    if (!t) { R.toast('請先輸入訊息'); return; }
    R.state.sisHolidayMessages.push({ from: '你', text: t, me: true });
    R.state.sisHolidayMessages.push({ from: 'Siti', text: '收到！多謝你安排～', me: false });
    R.state.holidayDraft = '';
    R.renderOverlay();
  };

  R.sheetRenderers.adjustRestDay = () => {
    const cur = R.state.sheetForm.restDay || '星期一';
    return R.sheetShell('調動休息日',
      '<div class="chip-row">' + ['星期日', '星期一', '星期二', '星期三', '星期四', '星期五', '星期六'].map(d =>
        '<button type="button" class="chip' + (cur === d ? ' selected' : '') + '" data-action="sheet-chip-set" data-field="restDay" data-value="' + d + '">' + d + '</button>').join('') + '</div>' +
      '<button type="button" class="btn btn-primary btn-block" style="margin-top:var(--s16);" data-action="save-rest-day-adjust">儲存</button>');
  };
  R.actions['sheet-chip-set'] = el => { R.state.sheetForm[el.dataset.field] = el.dataset.value; R.renderOverlay(); };
  R.actions['save-rest-day-adjust'] = () => {
    R.state.sisHolidayAdjustments.push('下週休息日調動為「' + (R.state.sheetForm.restDay || '星期一') + '」（示範）');
    R.closeOverlay(); R.renderApp({ keepScroll: true }); R.toast('已更新休息日調動');
  };

  R.sheetRenderers.addPublicHoliday = () => {
    const cur = R.state.sheetForm.holidayName || '佛誕（農曆四月初八）';
    return R.sheetShell('記錄法定假日',
      '<div class="chip-row">' + ['佛誕（農曆四月初八）', '端午節', '香港特別行政區成立紀念日', '聖誕節'].map(h =>
        '<button type="button" class="chip' + (cur === h ? ' selected' : '') + '" data-action="sheet-chip-set" data-field="holidayName" data-value="' + h + '">' + h + '</button>').join('') + '</div>' +
      '<button type="button" class="btn btn-primary btn-block" style="margin-top:var(--s16);" data-action="save-public-holiday">儲存</button>');
  };
  R.actions['save-public-holiday'] = () => {
    R.state.sisHolidayAdjustments.push('法定假日：' + (R.state.sheetForm.holidayName || '佛誕') + '（已記錄）');
    R.closeOverlay(); R.renderApp({ keepScroll: true }); R.toast('已記錄法定假日');
  };
  R.sheetRenderers.addChore = () => R.sheetShell('新增家務',
    R.fieldInput('家務內容', 'choreTitle', '例如：清潔玩具箱') +
    '<button type="button" class="btn btn-primary btn-block" style="margin-top:var(--s16);" data-action="save-chore">新增</button>');
  R.actions['save-chore'] = () => {
    const t = (R.state.sheetForm.choreTitle || '').trim();
    if (!t) { R.toast('請輸入家務內容'); return; }
    R.state.chores.push({ id: 'ch-' + R.nextSeq(), title: t, done: false });
    R.closeOverlay(); R.renderApp({ keepScroll: true }); R.toast('已新增家務');
  };

  /* ===================== Parenting ===================== */
  const PREG_LINKS = [
    ['/proto/parenting/vomit', '孕吐記錄', 'icon_parenting'], ['/proto/parenting/pregcal', '孕期日曆', 'icon_calendar'],
    ['/proto/parenting/prep', '待產包', 'icon_tools'], ['/proto/parenting/milestones', '孕期里程碑', 'icon_gala'],
    ['/proto/parenting/kicks', '胎動記錄', 'icon_test'], ['/proto/parenting/todo', '孕期待辦', 'icon_admissions'],
    ['/proto/parenting/notices', '產檢提示', 'icon_expert'], ['/proto/parenting/mum-log', '媽媽日誌', 'icon_wishes']
  ];
  function pregTileHtml(go, label, icon) {
    const fallbackIcon = icon === 'icon_calendar' ? 'icon_helper_schedule' : icon === 'icon_parenting' ? 'icon_parenting' : icon;
    return '<a href="' + '#' + go + '" class="quick-tile" style="min-height:84px;"><img src="assets/' + fallbackIcon + '.png" alt="" style="width:34px;height:34px;object-fit:contain;"><span class="fs-13">' + label + '</span></a>';
  }

  V.parentingHub = function () {
    const st = R.state;
    const stage = st.parentingStage || 'baby';
    let body = '';
    if (stage === 'pregnancy') {
      body = '<div class="card r24" style="background:linear-gradient(135deg, var(--date-blob-peach), var(--surface-card));border-color:var(--hairline);">' +
        '<span class="badge peach">孕中期</span><div class="fs-28 fw-700" style="margin-top:var(--s8);">孕中期・16週3天</div>' +
        '<p class="fs-13 muted lh" style="margin-top:var(--s4);">BB 而家大約一個牛油果咁大，記得保持輕鬆心情。</p></div>' +
        '<div class="section-title fs-18">孕期小工具</div><div class="grid-4">' + PREG_LINKS.map(([go, l, ic]) => pregTileHtml(go, l, ic)).join('') + '</div>';
    } else {
      body = '<div class="card r24" style="background:linear-gradient(135deg, var(--lavender-soft), var(--surface-card));border-color:var(--task-track);">' +
        '<div class="fs-18 fw-700">晴晴 4個月啦</div><div class="fs-13 muted" style="margin-top:4px;">一齊記低飲食、睡眠同成長點滴</div></div>' +
        '<div class="grid-4">' + [['餵奶', 'bottle'], ['睡眠', 'sleep'], ['尿片', 'nappy'], ['生長', 'growth']].map(([l, k]) =>
          '<button type="button" class="quick-tile" data-action="open-baby-track" data-value="' + k + '"><span class="fs-22 ink-accent">★</span><span class="fs-13">' + l + '</span></button>').join('') + '</div>' +
        '<a href="#/proto/parenting/timeline" class="card r24 row-between" style="background:var(--peach-soft);"><div><div class="fs-16 fw-700">成長旅程</div><div class="fs-12 muted">記低每個第一次</div></div><span class="ink-accent">›</span></a>' +
        '<a href="#/proto/parenting/vaccines" class="card row-between"><div><div class="badge green">下次覆診 / 疫苗</div><div class="fs-16 fw-700" style="margin-top:6px;">2個月免疫接種（已預約）</div><div class="fs-12 muted">母嬰健康院 · 示範日期 2月15日 10:30</div></div><span class="ink-accent">›</span></a>' +
        '<div class="grid-2"><a href="#/proto/parenting/mum-log" class="card" style="display:block;"><div class="fs-16 fw-700">媽媽日誌</div><div class="fs-12 muted" style="margin-top:4px;">記錄心情同身體狀態</div></a><a href="#/proto/parenting/food" class="card" style="display:block;"><div class="fs-16 fw-700">副食</div><div class="fs-12 muted" style="margin-top:4px;">新食物與餐單記錄</div></a></div>';
    }
    return {
      html: '<div class="page-pad stack">' +
        '<div class="row-between"><span class="fs-13 muted">育兒階段</span><div class="chip-row">' +
          '<button type="button" class="chip' + (stage === 'pregnancy' ? ' selected' : '') + '" data-action="parenting-stage" data-value="pregnancy">懷孕中</button>' +
          '<button type="button" class="chip' + (stage === 'baby' ? ' selected' : '') + '" data-action="parenting-stage" data-value="baby">BB 出世後</button></div></div>' +
        body +
      '</div>',
      headerHtml: R.header({ title: '育兒', fallback: '/proto/home' })
    };
  };
  R.actions['parenting-stage'] = el => { R.state.parentingStage = el.dataset.value; R.renderApp({ keepScroll: true }); };

  V.pregnancy = function () {
    const mood = R.state.todayPregMood || '開心';
    return {
      html: '<div class="page-pad stack">' +
        '<div class="detail-hero" style="background:linear-gradient(135deg, var(--brand-coral), var(--brand-purple));">' +
          '<div class="fs-14">孕中期</div><div class="fs-30 fw-700" style="margin-top:4px;">16週3天</div>' +
          '<div class="fs-14" style="margin-top:var(--s8);">BB 大約係牛油果大小（約 11 cm）</div>' +
          '<div class="fs-12" style="margin-top:var(--s12);">預產期 2027/03/05 · 距離預產期 63天（示範倒數）</div></div>' +
        '<div class="card row-between"><div><div class="fs-14 fw-700">今日心情：' + esc(mood) + '</div><div class="fs-12 muted">記錄自己嘅感受一樣重要</div></div><button type="button" class="chip selected" data-action="open-sheet" data-sheet="moodLog">今日已記錄・修改</button></div>' +
        '<div class="section-title fs-18">孕期小工具</div><div class="grid-4">' + PREG_LINKS.map(([go, l, ic]) => pregTileHtml(go, l, ic)).join('') + '</div>' +
      '</div>',
      headerHtml: R.header({ title: '孕期日誌', fallback: '/proto/parenting' })
    };
  };
  R.sheetRenderers.moodLog = () => R.sheetShell('今日心情記錄',
    '<div class="chip-row">' + ['開心', '平靜', '疲倦', '想有人傾下'].map(m =>
      '<button type="button" class="chip' + ((R.state.sheetForm.mood || R.state.todayPregMood || '開心') === m ? ' selected' : '') + '" data-action="sheet-chip-set" data-field="mood" data-value="' + m + '">' + m + '</button>').join('') + '</div>' +
    '<button type="button" class="btn btn-primary btn-block" style="margin-top:var(--s16);" data-action="save-preg-mood">儲存心情</button>');
  R.actions['save-preg-mood'] = () => {
    R.state.todayPregMood = R.state.sheetForm.mood || '開心';
    R.closeOverlay(); R.renderApp({ keepScroll: true }); R.toast('已更新今日心情');
  };

  /* Vomit CRUD */
  V.vomit = function () {
    const st = R.state;
    const todayCount = st.vomitLogs.filter(v => v.dayOffset === 0).length;
    const weekCount = st.vomitLogs.length;
    const offsets = [0, -1, -2, -3, -4, -5, -6];
    const counts = offsets.map(o => st.vomitLogs.filter(v => v.dayOffset === o).length);
    const maxC = Math.max(1, ...counts);
    const sel = st.vomitSelectedDay || 0;
    const dayLogs = st.vomitLogs.filter(v => v.dayOffset === sel);
    const lvlBadge = l => l === '嚴重' ? 'badge peach' : l === '中等' ? 'badge amber' : 'badge green';

    return {
      html: '<div class="page-pad stack">' +
        '<div class="grid-2">' +
          '<div class="card" style="background:var(--cta-gradient);color:var(--white);border:0;"><div class="fs-13">今日</div><div class="fs-30 fw-700" data-vomit-today-count="' + todayCount + '">' + todayCount + ' <span class="fs-14">次</span></div></div>' +
          '<div class="card"><div class="fs-13 muted">最近7日</div><div class="fs-30 fw-700 ink-accent" data-vomit-week-count="' + weekCount + '">' + weekCount + ' <span class="fs-14">次</span></div></div>' +
        '</div>' +
        '<div class="card r24">' +
          '<div class="row-between"><span class="fs-14 fw-700">過去7天趨勢</span><span class="fs-12 muted">撳柱狀睇當日</span></div>' +
          '<div class="bar-chart">' + offsets.map((o, i) => {
            const d = new Date(2027, 0, 1 + o);
            const label = o === 0 ? '今日' : (d.getMonth() + 1) + '/' + d.getDate();
            const h = Math.max(8, Math.round((counts[i] / maxC) * 104));
            return '<button type="button" class="bar-col' + (sel === o ? ' selected' : '') + '" data-action="vomit-select-day" data-value="' + o + '">' +
              '<span class="fs-12 fw-700">' + counts[i] + '</span><div class="bar-fill" style="height:' + h + 'px;"></div><span>' + label + '</span></button>';
          }).join('') + '</div>' +
        '</div>' +
        '<div class="row-between"><h2 class="section-title fs-18">' + (sel === 0 ? '今日記錄' : (sel * -1) + ' 日前記錄') + '</h2><span class="fs-13 muted">' + dayLogs.length + ' 筆</span></div>' +
        (dayLogs.length ? dayLogs.map(v =>
          '<button type="button" class="card row-between" style="width:100%;text-align:left;" data-action="vomit-open-edit" data-value="' + v.id + '" data-vomit-entry="' + v.id + '">' +
          '<div><div class="fs-18 fw-700">' + esc(v.timeLabel) + '</div><div class="fs-12 muted">' + esc(v.note || '未填備註') + '</div></div>' +
          '<span class="' + lvlBadge(v.level) + '">' + esc(v.level) + '</span></button>').join('') :
          R.emptyCard('呢一日冇記錄', '身體舒服咗就好好，想記錄隨時撳「＋ 記錄一次」。')) +
        '<div class="fs-12 muted" style="text-align:center;">數字只供你自己記錄參考，記錄只儲存在本機（示範）。</div>' +
      '</div>',
      headerHtml: R.header({ title: '孕吐記錄', sub: '過去7天', fallback: '/proto/parenting', noHub: true, rightHtml: '<button type="button" class="btn btn-primary btn-sm" data-action="vomit-open-add">＋ 記錄一次</button>' })
    };
  };

  R.actions['vomit-select-day'] = el => { R.state.vomitSelectedDay = Number(el.dataset.value); R.renderApp({ keepScroll: true }); };
  R.actions['vomit-open-add'] = () => {
    R.state.vomitForm = { dayOffset: R.state.vomitSelectedDay || 0, timeLabel: R.nowHHMM(), level: '中等', note: '午餐後' };
    R.openSheet('vomitAdd');
  };
  R.sheetRenderers.vomitAdd = () => {
    const f = R.state.vomitForm;
    const d = new Date(2027, 0, 1 + f.dayOffset);
    const dateLabel = (f.dayOffset === 0 ? '今日・' : '') + fmtMD(d);
    return R.sheetShell('記錄一次孕吐',
      '<div class="stack">' +
        '<div class="fs-13 muted">日期：' + dateLabel + '</div>' +
        '<div><label class="field-label" style="margin-top:0;">時間</label><input class="input" type="time" value="' + esc(f.timeLabel) + '" data-vomit-field="timeLabel"></div>' +
        '<div><div class="field-label">程度</div><div class="grid-3">' + ['輕微', '中等', '嚴重'].map(l =>
          '<button type="button" class="choice-btn' + (f.level === l ? ' selected' : '') + '" data-action="vomit-pick-level" data-value="' + l + '">' + (f.level === l ? '✓ ' : '') + l + '</button>').join('') + '</div></div>' +
        '<div><div class="field-label">時段備註</div><div class="chip-row">' + ['早餐前', '早餐後', '午餐後', '晚餐後'].map(n =>
          '<button type="button" class="chip' + (f.note === n ? ' selected' : '') + '" data-action="vomit-pick-note" data-value="' + n + '">' + n + '</button>').join('') + '</div></div>' +
        '<button type="button" class="btn btn-primary btn-block btn-lg" data-action="vomit-save-add">儲存</button>' +
        '<div class="fs-12 muted" style="text-align:center;">記錄只儲存在本機（示範）。</div>' +
      '</div>');
  };
  R.actions['vomit-pick-level'] = el => { R.state.vomitForm.level = el.dataset.value; R.renderOverlay(); };
  R.actions['vomit-pick-note'] = el => { R.state.vomitForm.note = el.dataset.value; R.renderOverlay(); };
  R.actions['vomit-save-add'] = () => {
    const f = R.state.vomitForm;
    if (!f.timeLabel) { R.toast('請選擇時間'); return; }
    R.state.vomitLogs.unshift({ id: 'v-user-' + R.nextSeq(), dayOffset: f.dayOffset, timeLabel: f.timeLabel, level: f.level, note: f.note });
    R.state.vomitSelectedDay = f.dayOffset;
    R.closeOverlay();
    R.renderApp({ keepScroll: true });
    R.toast('已儲存孕吐記錄');
  };
  R.actions['vomit-open-edit'] = el => {
    const v = R.state.vomitLogs.find(x => x.id === el.dataset.value);
    if (!v) return;
    R.state.vomitEditId = v.id;
    R.state.vomitForm = { dayOffset: v.dayOffset, timeLabel: v.timeLabel, level: v.level, note: v.note };
    R.openSheet('vomitEdit', { id: v.id });
  };
  R.sheetRenderers.vomitEdit = () => {
    const f = R.state.vomitForm;
    return R.sheetShell('編輯孕吐記錄',
      '<div class="stack">' +
        '<div><label class="field-label" style="margin-top:0;">時間</label><input class="input" type="time" value="' + esc(f.timeLabel) + '" data-vomit-field="timeLabel"></div>' +
        '<div><div class="field-label">程度</div><div class="grid-3">' + ['輕微', '中等', '嚴重'].map(l =>
          '<button type="button" class="choice-btn' + (f.level === l ? ' selected' : '') + '" data-action="vomit-pick-level" data-value="' + l + '">' + (f.level === l ? '✓ ' : '') + l + '</button>').join('') + '</div></div>' +
        '<button type="button" class="btn btn-primary btn-block btn-lg" data-action="vomit-save-edit">儲存</button>' +
        '<button type="button" class="text-btn danger" style="align-self:center;" data-action="vomit-ask-delete">刪除記錄</button>' +
      '</div>');
  };
  R.actions['vomit-save-edit'] = () => {
    const v = R.state.vomitLogs.find(x => x.id === R.state.vomitEditId);
    if (v) { v.timeLabel = R.state.vomitForm.timeLabel || v.timeLabel; v.level = R.state.vomitForm.level; v.note = R.state.vomitForm.note; }
    R.closeOverlay(); R.renderApp({ keepScroll: true }); R.toast('已更新記錄');
  };
  R.actions['vomit-ask-delete'] = () => {
    R.state.ui.sheet = null;
    R.openDialog('vomitDelete', { id: R.state.vomitEditId });
  };
  R.dialogRenderers.vomitDelete = () => R.dialogShell('刪除這筆記錄？',
    '<p>刪除後不能還原。</p>',
    '<button type="button" class="btn btn-outline" data-action="close-overlay">取消</button><button type="button" class="btn btn-danger" data-action="vomit-confirm-delete">刪除</button>');
  R.actions['vomit-confirm-delete'] = () => {
    R.state.vomitLogs = R.state.vomitLogs.filter(x => x.id !== R.state.vomitEditId);
    R.closeOverlay(); R.renderApp({ keepScroll: true }); R.toast('已刪除記錄');
  };

  /* Baby log & TrackSheet */
  V.babyLog = function (route) {
    const st = R.state;
    const childId = st.babyLogChildId || 'c3';
    const child = st.childrenList.find(c => c.id === childId) || st.childrenList[0];
    const logs = st.babyLogs.filter(l => l.childId === child.id && (l.dayOffset || 0) === 0);
    const tileDefs = [['bottle', '餵奶'], ['sleep', '睡眠'], ['nappy', '尿片'], ['growth', '生長']];
    return {
      html: '<div class="page-pad stack">' +
        '<div class="chip-row">' + st.childrenList.map(c => '<button type="button" class="chip' + (c.id === child.id ? ' selected' : '') + '" data-action="baby-log-child" data-value="' + c.id + '">' + esc(c.name) + '</button>').join('') + '</div>' +
        '<div class="grid-2">' + tileDefs.map(([kind, label]) => {
          const last = st.babyLogs.find(l => l.childId === child.id && (kind === 'bottle' ? ['bottle', 'breastfeed'].includes(l.kind) : l.kind === kind));
          return '<button type="button" class="card stack" style="text-align:left;" data-action="open-baby-track" data-value="' + kind + '">' +
            '<span class="badge peach">' + label + '</span><div class="fs-14 fw-700 lh">' + esc(last ? last.summary : '今日未記錄') + '</div><div class="fs-12 muted">' + esc(last ? last.timeLabel : '撳呢度記低') + '</div></button>';
        }).join('') + '</div>' +
        '<div class="section-title fs-18">今日摘要（' + esc(child.name) + '）</div>' +
        (logs.length ? logs.map(l => '<div class="card row-between" style="padding:12px 14px;"><div><div class="fs-14 fw-700">' + esc(l.summary) + '</div><div class="fs-12 muted">' + esc(l.timeLabel) + ' · ' + esc(l.byLabel) + '</div></div>' +
          '<button type="button" class="text-btn danger" data-action="baby-log-delete" data-value="' + l.id + '">刪除</button></div>').join('') : R.emptyCard(child.name + ' 今日未有紀錄', '撳上面四格其中一項開始記錄。')) +
      '</div>',
      headerHtml: R.header({ title: 'BB 日常記錄', fallback: '/proto/parenting' })
    };
  };
  R.actions['baby-log-child'] = el => { R.state.babyLogChildId = el.dataset.value; R.renderApp({ keepScroll: true }); };
  R.actions['open-baby-track'] = el => {
    const kind = el.dataset.value;
    R.state.babyTrackForm = { kind, mode: kind === 'nappy' ? '濕尿片' : '樽餵', amount: kind === 'growth' ? 6.5 : kind === 'sleep' ? 60 : 120 };
    R.openSheet('babyTrack', { kind });
  };
  R.sheetRenderers.babyTrack = () => {
    const f = R.state.babyTrackForm;
    const titleMap = { bottle: '記錄餵奶', sleep: '記錄睡眠', nappy: '記錄尿片', growth: '記錄生長', feed: '記錄餵奶' };
    const k = f.kind === 'feed' ? 'bottle' : f.kind;
    let controls = '';
    if (k === 'bottle') {
      controls = '<div class="chip-row">' + ['埋身', '樽餵'].map(m => '<button type="button" class="chip' + (f.mode === m ? ' selected' : '') + '" data-action="track-mode" data-value="' + m + '">' + m + '</button>').join('') + '</div>' +
        '<div class="row" style="margin-top:var(--s12);"><button type="button" class="icon-btn" data-action="track-step" data-value="-30">−</button><span class="fs-20 fw-700" style="flex:1;text-align:center;">' + f.amount + ' mL</span><button type="button" class="icon-btn" data-action="track-step" data-value="30">＋</button></div>';
    } else if (k === 'sleep') {
      controls = '<div class="row"><button type="button" class="icon-btn" data-action="track-step" data-value="-15">−</button><span class="fs-20 fw-700" style="flex:1;text-align:center;">' + f.amount + ' 分鐘</span><button type="button" class="icon-btn" data-action="track-step" data-value="15">＋</button></div>';
    } else if (k === 'nappy') {
      controls = '<div class="chip-row">' + ['濕尿片', '便便', '濕尿片＋便便'].map(m => '<button type="button" class="chip' + (f.mode === m ? ' selected' : '') + '" data-action="track-mode" data-value="' + m + '">' + m + '</button>').join('') + '</div>';
    } else {
      controls = '<div class="row"><button type="button" class="icon-btn" data-action="track-step" data-value="-0.1">−</button><span class="fs-20 fw-700" style="flex:1;text-align:center;">' + Number(f.amount).toFixed(1) + ' kg</span><button type="button" class="icon-btn" data-action="track-step" data-value="0.1">＋</button></div>';
    }
    return R.sheetShell(titleMap[f.kind] || '記錄', '<div class="stack">' + controls +
      '<button type="button" class="btn btn-primary btn-block btn-lg" data-action="track-save">儲存</button>' +
      '<div class="fs-12 muted" style="text-align:center;">會儲存到共用 babyLogs，姐姐日程嘅小朋友紀錄亦見到。</div></div>');
  };
  R.actions['track-mode'] = el => { R.state.babyTrackForm.mode = el.dataset.value; R.renderOverlay(); };
  R.actions['track-step'] = el => {
    const f = R.state.babyTrackForm;
    f.amount = Math.round((f.amount + Number(el.dataset.value)) * 10) / 10;
    R.renderOverlay();
  };
  R.actions['track-save'] = () => {
    const f = R.state.babyTrackForm;
    const childId = R.state.babyLogChildId || 'c3';
    let kind = f.kind === 'feed' ? 'bottle' : f.kind, summary = '';
    if (f.kind === 'bottle' || f.kind === 'feed') {
      if (f.mode === '埋身') { kind = 'breastfeed'; summary = '埋身餵哺 ' + f.amount + ' 分鐘'; } else summary = '樽餵 ' + f.amount + ' mL';
    } else if (f.kind === 'sleep') summary = '睡眠 ' + f.amount + ' 分鐘';
    else if (f.kind === 'nappy') summary = '尿片・' + f.mode;
    else summary = '體重 ' + Number(f.amount).toFixed(1) + ' kg';
    R.addBabyLog({ childId, kind, summary, byLabel: '媽媽', dayOffset: 0, timeLabel: R.nowHHMM() });
    R.closeOverlay();
    R.renderApp({ keepScroll: true });
    R.toast('已記低：' + summary);
  };
  R.actions['baby-log-delete'] = el => {
    R.state.babyLogs = R.state.babyLogs.filter(l => l.id !== el.dataset.value);
    R.renderApp({ keepScroll: true });
    R.toast('已刪除該筆記錄');
  };

  V.timeline = function () {
    return {
      html: '<div class="page-pad stack">' +
        '<div class="privacy-box">每個小朋友都有自己嘅步伐。呢度記低珍貴嘅第一次，唔係標準進度表。</div>' +
        '<button type="button" class="btn btn-primary btn-block" data-action="open-sheet" data-sheet="addMemory">＋ 記低第一次</button>' +
        R.state.timeline.map(t => '<div class="card r24 stack" style="background:linear-gradient(120deg, var(--peach-soft), var(--surface-card));">' +
          '<div class="row-between"><span class="badge peach">' + esc(t.ageLabel) + '</span><span class="fs-12 muted">' + esc(t.dateLabel) + '</span></div>' +
          '<div class="fs-18 fw-700">' + esc(t.title) + '</div><p class="fs-13 muted lh">' + esc(t.note || '') + '</p></div>').join('') +
      '</div>',
      headerHtml: R.header({ title: '成長時間線', fallback: '/proto/parenting' })
    };
  };
  R.sheetRenderers.addMemory = () => {
    const t = R.state.sheetForm.memTitle || '第一次笑';
    return R.sheetShell('記低第一次',
      '<div class="chip-row">' + ['第一次笑', '第一次翻身', '第一次叫媽媽', '第一次自己坐穩'].map(x =>
        '<button type="button" class="chip' + (t === x ? ' selected' : '') + '" data-action="sheet-chip-set" data-field="memTitle" data-value="' + x + '">' + x + '</button>').join('') + '</div>' +
      R.fieldInput('日期標籤', 'memDate', '例如：4個月') +
      R.fieldInput('想記低嘅畫面', 'memNote', '例如：今日係床上突然笑咗出聲') +
      '<button type="button" class="btn btn-primary btn-block" style="margin-top:var(--s16);" data-action="save-memory">儲存</button>');
  };
  R.actions['save-memory'] = () => {
    const title = R.state.sheetForm.memTitle || '第一次笑';
    R.state.timeline.unshift({ id: 'tl-' + R.nextSeq(), title, ageLabel: R.state.sheetForm.memDate || '今日', dateLabel: '2027/01/01', note: R.state.sheetForm.memNote || '' });
    R.closeOverlay(); R.renderApp({ keepScroll: true }); R.toast('已記低呢個珍貴時刻');
  };

  const SIMPLE_CFG = {
    '/proto/parenting/pregcal': { title: '孕期日曆', sub: '產檢與重要日子提示', items: ['第 16 週產檢（已預約 1月8日）', '第 20 週超聲波掃描（2月5日）', '準備待產包清單（2月中）'] },
    '/proto/parenting/prep': { title: '待產包清單', sub: '入院袋輕鬆執', items: ['媽媽安心褲 × 6', '嬰兒紗巾 × 4', '初生尿片 1 包', '孕婦手冊同身份證'] },
    '/proto/parenting/milestones': { title: '孕期里程碑', sub: '一步步迎接 BB', items: ['第 12 週：初次聽到心跳', '第 16 週：開始有輕微胎動感覺', '第 20 週：結構超聲波檢查'] },
    '/proto/parenting/todo': { title: '孕期待辦', sub: '按自己節奏慢慢做', items: ['預約下一個月產檢時間', '選擇嬰兒床尺寸', '同家人傾產假安排'] },
    '/proto/parenting/notices': { title: '產檢提示', sub: '提醒項目一覽', items: ['帶備孕婦手冊', '糖耐量測試前按護士指示準備', '出發前確認診所時間'] },
    '/proto/parenting/food': { title: '副食', sub: '新食物慢慢試', items: ['南瓜蓉 2 湯匙（已嘗試）', '蘋果蓉 2 湯匙（已嘗試）', '西蘭花蓉（待嘗試）'] }
  };

  V.parentSimple = function (route) {
    const path = route.path;
    if (path === '/proto/parenting/kicks') {
      return {
        html: '<div class="page-pad stack"><div class="card r24 stack" style="text-align:center;padding:var(--s32);">' +
          '<div class="fs-14 muted">今日已感覺</div><div class="fs-34 fw-700 ink-accent" data-kick-count="' + R.state.kickCount + '">' + R.state.kickCount + ' 次</div>' +
          '<button type="button" class="btn btn-primary btn-lg btn-block" data-action="kick-increment">記一次胎動</button></div>' +
          '<div class="privacy-box">胎動感覺因時段同人而異，呢度只係幫你記低日常次數，唔係診斷指標。如有任何擔心，請聯絡產科醫生或健康院。</div></div>',
        headerHtml: R.header({ title: '胎動記錄', fallback: '/proto/parenting' })
      };
    }
    if (path === '/proto/parenting/vaccines') {
      const defs = [
        { id: 'vc1', age: '出生', name: '卡介苗（BCG）＋ 乙型肝炎疫苗第一劑', def: '已接種' },
        { id: 'vc2', age: '1個月', name: '乙型肝炎疫苗第二劑', def: '已接種' },
        { id: 'vc3', age: '2個月', name: '白喉、百日咳、破傷風、無細胞型百日咳及小兒麻痺混合疫苗 ＋ Hib', def: '已預約' },
        { id: 'vc4', age: '4個月', name: '四合一混合疫苗第二劑', def: '待安排' },
        { id: 'vc5', age: '6個月', name: '乙型肝炎疫苗第三劑', def: '待安排' }
      ];
      R.state.vaccineStatus = R.state.vaccineStatus || {};
      return {
        html: '<div class="page-pad stack">' + defs.map(v => {
          const st = R.state.vaccineStatus[v.id] || v.def;
          const badge = st === '已接種' ? 'green' : st === '已預約' ? 'peach' : 'gray';
          return '<div class="card stack" style="gap:var(--s8);"><div class="row-between"><span class="badge lavender">' + v.age + '</span><span class="badge ' + badge + '">' + st + '</span></div>' +
            '<div class="fs-14 fw-700 lh">' + esc(v.name) + '</div>' +
            '<button type="button" class="btn btn-outline btn-sm" data-action="vaccine-next-status" data-value="' + v.id + '" data-def="' + v.def + '">' + (st === '已接種' ? '標記為未接種（改狀態）' : '記低接種日期（標記已接種）') + '</button></div>';
        }).join('') + '<div class="fs-12 muted lh">資料來源參考：香港衛生署免疫接種計劃（示範文字）。</div></div>',
        headerHtml: R.header({ title: '疫苗接種計劃', fallback: '/proto/parenting' })
      };
    }
    if (path === '/proto/parenting/mum-log') {
      const f = R.state.mumForm || (R.state.mumForm = { weight: '52.5', mood: '開心', symptoms: [], note: '' });
      const moods = ['開心', '平靜', '疲倦', '緊張'];
      const tags = ['冇特別', '腰酸背痛', '腳腫', '失眠'];
      return {
        html: '<div class="page-pad stack">' +
          (R.state.mumLogSavedBanner ? '<div class="joined-strip">✓ 已儲存今日記錄（只存於本機示範）</div>' : '') +
          '<div class="card stack">' +
            '<div><label class="field-label" style="margin-top:0;">體重 kg（選填）</label><input class="input" type="number" value="' + esc(f.weight) + '" data-input="mumWeight"></div>' +
            '<div><div class="field-label">今日心情</div><div class="chip-row">' + moods.map(m => '<button type="button" class="chip' + (f.mood === m ? ' selected' : '') + '" data-action="mum-mood" data-value="' + m + '">' + m + '</button>').join('') + '</div></div>' +
            '<div><div class="field-label">身體症狀（可多選）</div><div class="chip-row">' + tags.map(t => '<button type="button" class="chip' + (f.symptoms.includes(t) ? ' selected' : '') + '" data-action="mum-tag" data-value="' + t + '">' + t + '</button>').join('') + '</div></div>' +
            '<div><label class="field-label">今日一句話</label><input class="input" placeholder="今日覺得…" value="' + esc(f.note) + '" data-input="mumNote"></div>' +
            '<button type="button" class="btn btn-primary btn-block" data-action="mum-log-save">儲存今日記錄</button>' +
          '</div>' +
          R.state.mumLogs.map(l => '<div class="card"><div class="row-between"><span class="badge peach">' + esc(l.mood) + '</span><span class="fs-12 muted">' + esc(l.date) + '</span></div><div class="fs-13" style="margin-top:6px;">體重 ' + esc(l.weight) + ' kg · ' + esc(l.symptoms.join('、') || '無') + '</div><p class="fs-13 muted" style="margin-top:4px;">' + esc(l.note) + '</p></div>').join('') +
        '</div>',
        headerHtml: R.header({ title: '媽媽日誌', fallback: '/proto/parenting' })
      };
    }
    const cfg = SIMPLE_CFG[path] || { title: '孕期清單', sub: '', items: ['項目一', '項目二'] };
    R.state.simpleChecks = R.state.simpleChecks || {};
    const checks = R.state.simpleChecks[path] || (R.state.simpleChecks[path] = {});
    return {
      html: '<div class="page-pad stack">' +
        '<div class="card-peach"><div class="fs-14 fw-600">' + esc(cfg.sub) + '</div></div>' +
        (checks.__custom || []).map((t, i) => '<div class="card fs-14">' + esc(t) + '（自訂）</div>').join('') +
        cfg.items.map((it, i) => '<button type="button" class="card row-between" style="width:100%;text-align:left;" data-action="simple-check-toggle" data-path="' + path + '" data-value="' + i + '">' +
          '<span class="fs-14 fw-600">' + esc(it) + '</span><span class="badge ' + (checks[i] ? 'green' : 'gray') + '">' + (checks[i] ? '✓ 已完成' : '待完成') + '</span></button>').join('') +
        '<button type="button" class="btn btn-outline btn-block" data-action="simple-check-add" data-path="' + path + '">＋ 加一項</button>' +
      '</div>',
      headerHtml: R.header({ title: cfg.title, fallback: '/proto/parenting' })
    };
  };
  R.actions['kick-increment'] = () => { R.state.kickCount += 1; R.renderApp({ keepScroll: true }); };
  R.actions['vaccine-next-status'] = el => {
    const id = el.dataset.value;
    const cur = R.state.vaccineStatus[id] || el.dataset.def;
    R.state.vaccineStatus[id] = cur === '已接種' ? '待安排' : cur === '已預約' ? '已接種' : '已接種';
    R.renderApp({ keepScroll: true });
    R.toast('疫苗狀態已更新為「' + R.state.vaccineStatus[id] + '」');
  };
  R.actions['simple-check-toggle'] = el => {
    const p = el.dataset.path, idx = el.dataset.value;
    R.state.simpleChecks[p] = R.state.simpleChecks[p] || {};
    R.state.simpleChecks[p][idx] = !R.state.simpleChecks[p][idx];
    R.renderApp({ keepScroll: true });
  };
  R.actions['simple-check-add'] = el => {
    const p = el.dataset.path;
    R.state.simpleChecks[p] = R.state.simpleChecks[p] || {};
    R.state.simpleChecks[p].__custom = R.state.simpleChecks[p].__custom || [];
    R.state.simpleChecks[p].__custom.push('自訂項目 ' + (R.state.simpleChecks[p].__custom.length + 1));
    R.renderApp({ keepScroll: true });
    R.toast('已加入一項新清單');
  };
  R.inputHandlers.mumWeight = v => { R.state.mumForm.weight = v; };
  R.inputHandlers.mumNote = v => { R.state.mumForm.note = v; };
  R.actions['mum-mood'] = el => { R.state.mumForm.mood = el.dataset.value; R.renderApp({ keepScroll: true }); };
  R.actions['mum-tag'] = el => {
    const f = R.state.mumForm, v = el.dataset.value;
    if (f.symptoms.includes(v)) f.symptoms = f.symptoms.filter(x => x !== v); else f.symptoms.push(v);
    R.renderApp({ keepScroll: true });
  };
  R.actions['mum-log-save'] = () => {
    const f = R.state.mumForm;
    R.state.mumLogs.unshift({ mood: f.mood, weight: f.weight || '—', symptoms: f.symptoms.slice(), note: f.note || '今日平靜地過咗一日。', date: '2027/01/01' });
    R.state.mumLogSavedBanner = true;
    f.note = '';
    R.renderApp({ keepScroll: true });
  };

  /* ===================== Non-parent role shells ===================== */
  function roleShellBottom(roleId) {
    return R.detailFooter('<button type="button" class="btn btn-outline btn-block" data-action="back-to-parent-role">' + (roleId === 'helper' ? 'Back to Parent Mode' : '切返家長模式') + '</button>');
  }

  V.helperHome = function () {
    const st = R.state;
    const en = st.lang === 'en';
    const hkHour = Number(new Intl.DateTimeFormat('en-US', { hour: 'numeric', hour12: false, timeZone: 'Asia/Hong_Kong' }).format(new Date()));
    const greet = en ? (hkHour < 12 ? 'Good morning' : hkHour < 18 ? 'Good afternoon' : 'Good evening') : '你好';
    const ranges = en ? [['today', 'Today'], ['7days', '7 days'], ['30days', '30 days']] : [['today', '今日'], ['7days', '7 天'], ['30days', '30 天']];
    const range = st.helperRange || 'today';
    const rows = [
      { id: 'hp1', scope: 'today', title: en ? 'Prepare breakfast and tidy kitchen' : '準備早餐及收拾廚房', time: '07:30 – 08:30' },
      { id: 'hp2', scope: 'today', title: en ? 'Pick up Ethan at school gate' : '到學校門口接 Ethan', time: '15:30 – 16:00' },
      { id: 'hp3', scope: 'today', title: en ? 'Bath time and baby bottle wash' : 'BB 沖涼及清洗奶瓶', time: '19:00 – 20:00' },
      { id: 'hp4', scope: '7days', title: en ? 'Weekly grocery shopping' : '每週街市買餸', time: 'Wed' },
      { id: 'hp5', scope: '7days', title: en ? 'Siti fixed rest day (Sunday)' : 'Siti 固定星期日休息', time: 'Sun' },
      { id: 'hp6', scope: '30days', title: en ? 'January leave plan (7–13 Jan)' : '1月7–13日 放假安排', time: '1月' }
    ];
    const minScope = range === 'today' ? 0 : range === '7days' ? 1 : 2;
    const scopeRank = { today: 0, '7days': 1, '30days': 2 };
    const visible = rows.filter(r => scopeRank[r.scope] <= minScope);

    return {
      html: '<div class="grandparent-none page-pad stack">' +
        '<div class="role-hero">' +
          '<div class="row-between"><div class="row"><span class="avatar lg tint-coral">S</span><div><div class="fs-22 fw-700">' + esc(greet + ', Siti') + '</div><div class="fs-13 muted">' + (en ? 'Helper · Household schedule' : '姐姐 · 家庭日程') + '</div></div></div>' +
          '<button type="button" class="chip" data-action="switch-lang-header">' + (en ? '繁' : 'EN') + '</button></div>' +
        '</div>' +
        '<div class="chip-row">' + ranges.map(([k, l]) => '<button type="button" class="chip' + (range === k ? ' selected' : '') + '" data-action="helper-range" data-value="' + k + '">' + l + '</button>').join('') + '</div>' +
        '<div class="card stack"><div class="fs-18 fw-700">' + (en ? "Today's plan" : '今日日程') + '</div>' +
          visible.map(r => {
            const done = !!st.helperPlanDone[r.id];
            return '<div class="card row-between soft" style="background:var(--page-bg-warm);padding:12px;"><div><div class="fs-14 fw-700">' + esc(r.title) + '</div><div class="fs-12 muted">' + esc(r.time) + '</div></div>' +
              (done ? '<button type="button" class="badge green" data-action="helper-plan-done" data-value="' + r.id + '">✓ Done</button>' : '<button type="button" class="btn btn-secondary btn-sm" data-action="helper-plan-done" data-value="' + r.id + '">' + (en ? 'Done' : '完成') + '</button>') + '</div>';
          }).join('') +
        '</div>' +
        '<a href="#/proto/helper/log" class="card r24" style="display:block;background:linear-gradient(120deg, var(--peach-action-bg), var(--surface-card));border-color:var(--chip-selected-border);">' +
          '<div class="fs-20 fw-700">Log</div><p class="fs-13 muted lh" style="margin-top:4px;">' + (en ? 'Quick child log — Bottle, Sleep, Nappy & more' : '快速記錄小朋友日常（樽餵、睡眠、尿片…）') + '</p><div class="fs-13 ink-accent fw-700" style="margin-top:var(--s8);">' + (en ? 'Open quick log ›' : '打開快速記錄 ›') + '</div></a>' +
        '<div class="grid-2">' +
          '<a href="#/proto/helper/leave" class="btn btn-outline btn-block">' + (en ? 'Leave' : '放假') + '</a>' +
          '<a href="#/proto/helper/family" class="btn btn-outline btn-block">' + (en ? 'Family' : '家庭資料') + '</a>' +
        '</div>' +
        '<div class="row-between" style="justify-content:center;gap:var(--s16);"><button type="button" class="text-btn" data-action="back-to-parent-role">' + (en ? 'Switch to Parent view' : '睇返家長視角') + '</button><a href="#/proto/hub" class="text-btn">' + (en ? 'Switch role' : '切換角色') + '</a></div>' +
      '</div>',
      headerHtml: R.header({ title: en ? 'Helper' : '姐姐模式', back: false, fallback: '/proto/hub', noHub: true, rightHtml: '<a href="#/proto/hub" class="pill-link ghost">' + (en ? 'Switch role' : '切換角色') + '</a>' }),
      bottomHtml: roleShellBottom('helper'), ownFooter: true
    };
  };
  R.actions['helper-range'] = el => { R.state.helperRange = el.dataset.value; R.renderApp({ keepScroll: true }); };
  R.actions['helper-plan-done'] = el => { R.state.helperPlanDone[el.dataset.value] = !R.state.helperPlanDone[el.dataset.value]; R.renderApp({ keepScroll: true }); };

  V.helperLeave = function () {
    const en = R.state.lang === 'en';
    return {
      html: '<div class="page-pad stack">' +
        '<div class="card r24"><div class="fs-16 fw-700">' + (en ? 'Weekly rest day' : '固定休息日') + '</div><div class="fs-22 fw-700" style="margin-top:6px;">' + (en ? 'Every Sunday' : '逢星期日') + '</div></div>' +
        '<div class="card stack"><div class="row-between"><span class="fs-14 fw-700">' + (en ? 'Approved leave' : '已批核假期') + '</span><span class="badge green">' + (en ? 'Approved' : '已同意') + '</span></div><div class="fs-13 muted">7 Jan – 13 Jan · ' + (en ? 'Home visit' : '返印尼探屋企人') + '</div>' +
        '<button type="button" class="btn btn-primary btn-block" data-action="toast" data-value="' + (en ? 'Leave request noted (demo)' : '已記低放假申請（示範）') + '">' + (en ? 'Request leave' : '申請放假') + '</button></div>' +
      '</div>',
      headerHtml: R.header({ title: en ? 'Leave' : '放假', fallback: '/proto/helper' }),
      bottomHtml: roleShellBottom('helper'), ownFooter: true
    };
  };

  V.helperFamily = function () {
    const en = R.state.lang === 'en';
    return {
      html: '<div class="page-pad stack">' +
        '<div class="card stack"><div class="fs-16 fw-700">' + (en ? 'Family contacts' : '家庭聯絡') + '</div>' +
          '<div class="row-between"><span class="fs-14">' + (en ? 'Agnes (Mum)' : 'Agnes（媽媽）') + '</span><span class="badge gray">+852 **** 0001</span></div>' +
          '<div class="row-between"><span class="fs-14">' + (en ? 'Kids' : '小朋友') + '</span><span class="fs-13 muted">Ethan · Mia · 晴晴</span></div></div>' +
        '<div class="privacy-box">' + (en ? 'Emergency number in HK is 999. Always contact parents first for non-emergencies.' : '香港緊急求助電話係 999，非緊急情況先聯絡家長。') + '</div>' +
      '</div>',
      headerHtml: R.header({ title: en ? 'Family' : '家庭資料', fallback: '/proto/helper' }),
      bottomHtml: roleShellBottom('helper'), ownFooter: true
    };
  };

  const HELPER_KINDS = ['breastfeed', 'bottle', 'pump', 'sleep', 'nappy', 'temp', 'medicine', 'growth'];
  function helperSummary(kind, val, text) {
    if (kind === 'breastfeed') return '埋身餵哺 ' + val + ' 分鐘';
    if (kind === 'bottle') return '樽餵 ' + val + ' mL';
    if (kind === 'pump') return '泵奶 ' + val + ' mL';
    if (kind === 'sleep') return '睡眠 ' + val + ' 分鐘';
    if (kind === 'nappy') return '尿片・' + (text || '濕尿片');
    if (kind === 'temp') return '體溫 ' + val + '°C';
    if (kind === 'medicine') return '藥物・' + (text || '維他命 D');
    return '生長・體重 ' + val + ' kg';
  }

  V.helperLog = function () {
    const st = R.state;
    const en = st.lang === 'en';
    const childId = st.helperLogChildId || 'c3';
    const kind = st.helperLogKind || 'bottle';
    const defaults = { breastfeed: '15', bottle: '120', pump: '100', sleep: '60', nappy: '濕尿片', temp: '36.8', medicine: '維他命 D', growth: '6.5' };
    if (st.helperLogValKind !== kind) { st.helperLogValKind = kind; st.helperLogVal = defaults[kind]; }
    const val = st.helperLogVal || defaults[kind];
    const summary = helperSummary(kind, val, val);
    const todayLogs = st.babyLogs.filter(l => (l.dayOffset || 0) === 0).slice(0, 8);

    return {
      html: '<div class="page-pad stack">' +
        '<div class="card soft" style="background:var(--peach-soft);padding:12px 14px;"><div class="fs-12 muted">Which child / 記邊位小朋友</div>' +
          '<div class="chip-row" style="margin-top:var(--s8);">' + st.childrenList.map(c =>
            '<button type="button" class="chip' + (c.id === childId ? ' selected' : '') + '" data-action="helper-log-child" data-value="' + c.id + '">' + esc(c.name) + '</button>').join('') + '</div></div>' +

        '<div class="grid-4">' + HELPER_KINDS.map(k => {
          const icMap = { breastfeed: 'baby', bottle: 'drop', pump: 'star', sleep: 'moon', nappy: 'layers', temp: 'clock', medicine: 'pill', growth: 'chart' };
          return '<button type="button" class="quick-tile' + (kind === k ? ' selected' : '') + '" style="min-height:74px;padding:10px 6px;font-size:var(--fs-12);" data-action="helper-log-kind" data-value="' + k + '">' +
          '<span style="width:24px;height:24px;color:var(--accent-text);">' + R.icon(icMap[k]) + '</span><span>' + R.t('helper.' + k) + '</span></button>';
        }).join('') + '</div>' +

        '<div class="card stack" data-helper-log-form="true">' +
          '<div class="row-between"><span class="fs-16 fw-700">' + R.t('helper.' + kind) + '</span><span class="badge peach">' + esc((st.childrenList.find(c => c.id === childId) || {}).name || '') + '</span></div>' +
          '<div class="fs-12 muted">' + (kind === 'bottle' || kind === 'pump' ? 'Amount (mL)' : kind === 'breastfeed' || kind === 'sleep' ? 'Minutes (min)' : kind === 'temp' ? 'Temperature (°C)' : kind === 'growth' ? 'Weight (kg)' : 'Note') + '</div>' +
          '<input class="input" id="helper-log-value" value="' + esc(val) + '" data-input="helperLogVal" aria-label="記錄數值">' +
          '<div class="card-peach fs-13">預覽：' + esc(summary) + '</div>' +
          '<button type="button" class="btn btn-primary btn-lg btn-block" data-action="save-helper-log">Save / 儲存</button>' +
        '</div>' +

        (st.helperLogSavedBanner ? '<div class="joined-strip" data-helper-log-saved="true">✓ Saved — visible to parents in Child log（已儲存，家長喺「小朋友紀錄」會即時見到）</div>' : '') +

        '<button type="button" class="btn btn-secondary btn-lg btn-block" data-action="view-parent-child-records">睇家長視角（切去家長姐姐日程）</button>' +

        '<div class="section-title fs-16">Today\'s recent logs（今日最新記錄）</div>' +
        '<div class="stack">' + todayLogs.map(l =>
          '<div class="card" style="padding:12px 14px;" data-helper-recent-log="' + l.id + '"><div class="row-between"><span class="fs-14 fw-700">' + esc(l.summary) + '</span><span class="fs-12 muted">' + esc(l.timeLabel) + '</span></div><div class="fs-12 muted" style="margin-top:4px;">' + esc(l.byLabel) + '</div></div>').join('') + '</div>' +
      '</div>',
      headerHtml: R.header({ title: en ? 'Child log' : '姐姐快速記錄', sub: en ? 'Log a moment for the family' : '姐姐手機快速記錄', fallback: '/proto/helper', noHub: true, rightHtml: '<button type="button" class="pill-link ghost" data-action="switch-lang-header">' + (en ? '繁' : 'EN') + '</button>' }),
      bottomHtml: roleShellBottom('helper'), ownFooter: true
    };
  };
  R.actions['helper-log-child'] = el => { R.state.helperLogChildId = el.dataset.value; R.state.helperLogSavedBanner = false; R.renderApp({ keepScroll: true }); };
  R.actions['helper-log-kind'] = el => { R.state.helperLogKind = el.dataset.value; R.state.helperLogSavedBanner = false; R.renderApp({ keepScroll: true }); };
  R.inputHandlers.helperLogVal = v => { R.state.helperLogVal = v; };
  R.actions['save-helper-log'] = () => {
    const st = R.state;
    const childId = st.helperLogChildId || 'c3';
    const kind = st.helperLogKind || 'bottle';
    const val = st.helperLogVal || '';
    if (!String(val).trim()) { R.toast('Please enter a value'); return; }
    const summary = helperSummary(kind, val, val);
    R.addBabyLog({ childId, kind, summary, timeLabel: R.nowHHMM(), byLabel: '姐姐 Siti', dayOffset: 0 });
    st.helperLogSavedBanner = true;
    R.renderApp({ keepScroll: true });
    R.toast('Saved: ' + summary);
  };
  R.actions['view-parent-child-records'] = () => {
    const st = R.state;
    const childId = st.helperLogChildId || 'c3';
    st.role = 'parent';
    st.lang = 'zh-HK';
    st.sisChildId = childId;
    st.sisDayOffset = 0;
    st.sisTab = 'child-records';
    R.navigate('/proto/calendar/helper?tab=child-records&child=' + encodeURIComponent(childId), { replace: true });
    R.toast('已切返家長視角，睇下啱先記低嘅紀錄');
  };

  V.nanny = function () {
    const st = R.state;
    return {
      html: '<div class="page-pad stack">' +
        '<div class="role-hero"><div class="row-between"><div><div class="fs-22 fw-700">陳姨 · 陪月今日</div><div class="fs-13 muted">Nanny mode · 照顧晴晴第 20 日（示範）</div></div><a href="#/proto/hub" class="pill-link">切換角色</a></div></div>' +
        '<div class="card stack"><div class="fs-16 fw-700">照顧須知</div><div class="row-between"><span class="fs-13 muted">過敏紀錄</span><span class="badge green">無已知過敏（示範）</span></div><p class="fs-13 muted lh">沖涼水溫約 37–38°C；每次餵奶後留意掃風。呢啲係本地示範提示文字。</p></div>' +
        '<div class="section-title fs-18">快速記一筆</div><div class="grid-4">' +
          [['bottle', '餵奶'], ['sleep', '睡眠'], ['nappy', '尿片'], ['temp', '體溫']].map(([k, l]) =>
            '<button type="button" class="quick-tile" data-action="nanny-quick-log" data-value="' + k + '"><span class="fs-14">' + l + '</span></button>').join('') + '</div>' +
        '<div class="card stack" style="border-color:var(--hairline);background:var(--peach-soft);"><div class="fs-16 fw-700 ink-danger">緊急情況</div><p class="fs-13 muted lh">如小朋友出現呼吸困難、持續抽搐或嚴重過敏反應，請立即求助。</p>' +
          '<button type="button" class="btn btn-danger btn-block" data-action="nanny-999">999 緊急求助</button></div>' +
      '</div>',
      headerHtml: R.header({ title: '陪月模式', back: false, fallback: '/proto/hub', noHub: true, rightHtml: '<button type="button" class="pill-link ghost" data-action="back-to-parent-role">家長模式</button>' }),
      bottomHtml: roleShellBottom('nanny'), ownFooter: true
    };
  };
  R.actions['nanny-quick-log'] = el => {
    R.state.babyLogChildId = 'c3';
    R.actions['open-baby-track']({ dataset: { value: el.dataset.value } });
  };
  R.actions['nanny-999'] = () => R.openDialog('infoMsg', { title: '示範：緊急求助 999', body: '呢個只係安全提示原型，唔會打出任何電話。真實緊急情況請直接用手機撥打 999。' });

  V.grandparent = function () {
    const st = R.state;
    const gc = st.grandChildId || 'c1';
    const msgs = st.grandChat;
    return {
      html: '<div class="page-pad grandparent-shell stack">' +
        '<div class="card r24 stack" style="background:var(--date-blob-peach);"><div class="fs-22 fw-700">爺爺，早晨！</div><div class="fs-16">今日想睇下邊個小朋友？</div>' +
          '<div class="chip-row">' + st.childrenList.slice(0, 3).map(c => '<button type="button" class="chip' + (gc === c.id ? ' selected' : '') + '" data-action="grand-child" data-value="' + c.id + '">' + esc(c.name) + '</button>').join('') + '</div></div>' +
        '<button type="button" class="btn btn-primary btn-block btn-lg" data-action="grand-ask">問 Aimee</button>' +
        (st.grandChatOpen ? '<div class="card stack"><div class="fs-16 fw-700">問 Aimee</div>' +
          msgs.map(m => '<div class="msg-bubble" style="background:' + (m.from === 'me' ? 'var(--peach-action-bg)' : 'var(--page-bg-warm)') + ';">' + esc(m.text) + '</div>').join('') +
          '<div class="row"><input class="input" placeholder="例如：小朋友幾點食飯？" value="' + esc(st.grandDraft || '') + '" data-input="grandDraft"><button type="button" class="btn btn-primary" data-action="grand-send">送出</button></div></div>' : '') +
        '<div class="section-title fs-20">交接事項</div>' +
        [['hand1', 'Ethan 放學後先去公園半個鐘'], ['hand2', '晴晴下晝 3 點要飲奶']].map(([id, text]) =>
          '<div class="card stack"><div class="fs-18 fw-700">' + text + '</div>' +
          '<div class="fs-16 ink-accent fw-700">' + esc(st.grandHandoff[id] ? '狀態：' + st.grandHandoff[id] : '未回覆') + '</div>' +
          '<div class="grid-3"><button type="button" class="btn btn-secondary" data-action="grand-handoff" data-key="' + id + '" data-value="睇咗">睇咗</button>' +
          '<button type="button" class="btn btn-outline" data-action="grand-handoff" data-key="' + id + '" data-value="有疑問">有疑問</button>' +
          '<button type="button" class="btn btn-outline" data-action="grand-handoff" data-key="' + id + '" data-value="唔方便">唔方便</button></div></div>').join('') +
      '</div>',
      headerHtml: R.header({ title: '長輩模式', back: false, fallback: '/proto/hub', noHub: true, rightHtml: '<button type="button" class="pill-link ghost" data-action="back-to-parent-role">家長模式</button>' }),
      bottomHtml: roleShellBottom('grandparent'), ownFooter: true
    };
  };
  R.actions['grand-child'] = el => { R.state.grandChildId = el.dataset.value; R.renderApp({ keepScroll: true }); };
  R.actions['grand-ask'] = () => { R.state.grandChatOpen = true; R.renderApp({ keepScroll: true }); };
  R.inputHandlers.grandDraft = v => { R.state.grandDraft = v; };
  R.actions['grand-send'] = () => {
    const t = (R.state.grandDraft || '').trim();
    if (!t) return;
    R.state.grandChat.push({ from: 'me', text: t }, { from: 'aimee', text: '收到！家長而家設定咗晴晴大約 3 點飲奶，如果佢未肚餓可以等多少少。' });
    R.state.grandDraft = '';
    R.renderApp({ keepScroll: true });
  };
  R.actions['grand-handoff'] = el => {
    R.state.grandHandoff[el.dataset.key] = el.dataset.value;
    R.renderApp({ keepScroll: true });
    R.toast('已回覆：' + el.dataset.value);
  };

  V.driver = function () {
    return {
      html: '<div class="page-pad stack">' +
        '<div class="role-hero"><div class="row-between"><div><div class="fs-22 fw-700">陳生 · 司機今日</div><div class="fs-13 muted">Driver mode · 今日共 3 個行程</div></div><a href="#/proto/hub" class="pill-link">切換角色</a></div></div>' +
        R.state.driverTrips.map(t => '<div class="card stack">' +
          '<div class="row-between"><span class="badge ' + (t.status === '已到達' ? 'green' : t.status === '途中' ? 'peach' : 'gray') + '">' + t.status + '</span><span class="fs-13 muted">' + t.time + '</span></div>' +
          '<div class="fs-16 fw-700">' + esc(t.title) + '</div><div class="fs-13 muted">' + esc(t.route) + '</div>' +
          '<div class="grid-2"><button type="button" class="btn btn-outline btn-sm" data-action="driver-status" data-value="' + t.id + '" data-status="途中">出發</button>' +
          '<button type="button" class="btn btn-primary btn-sm" data-action="driver-status" data-value="' + t.id + '" data-status="已到達">已到達</button></div></div>').join('') +
      '</div>',
      headerHtml: R.header({ title: '司機模式', back: false, fallback: '/proto/hub', noHub: true, rightHtml: '<button type="button" class="pill-link ghost" data-action="back-to-parent-role">家長模式</button>' }),
      bottomHtml: roleShellBottom('driver'), ownFooter: true
    };
  };
  R.actions['driver-status'] = el => {
    const t = R.state.driverTrips.find(x => x.id === el.dataset.value);
    if (t) { t.status = el.dataset.status; R.renderApp({ keepScroll: true }); R.toast('行程已更新：' + t.status); }
  };

  V.staff = function (route) {
    const st = R.state;
    if (route.query.code && st.staffCodeForRoute !== route.fullPath) st.staffCode = route.query.code;
    st.staffCodeForRoute = route.fullPath;
    if (st.staffCode == null) st.staffCode = '4821';
    const found = st.orders.find(o => o.id === st.staffFoundId);
    const usedOrders = st.orders.filter(o => o.voucherState === 'used');
    const showHistory = !!st.staffShowHistory;

    return {
      html: '<div class="page-pad stack">' +
        '<div class="role-hero"><div class="row-between"><div><div class="fs-22 fw-700">門市職員 · 票券核銷</div><div class="fs-13 muted">Door staff mode · 本地核銷示範</div></div><a href="#/proto/hub" class="pill-link">切換角色</a></div></div>' +
        '<div class="card stack">' +
          '<label class="field-label" style="margin-top:0;">掃描／輸入核銷碼（尾 4 位）</label>' +
          '<input class="input" placeholder="例如 4821" value="' + esc(st.staffCode) + '" data-input="staffCode" style="letter-spacing:4px;font-size:var(--fs-20);text-align:center;" data-staff-code-input="true">' +
          '<div class="row-wrap"><span class="fs-12 muted">試試 ord1 核銷碼：</span><button type="button" class="chip selected" data-action="staff-fill-code" data-value="4821">4821</button><button type="button" class="chip" data-action="staff-fill-code" data-value="9012">9012</button></div>' +
          '<button type="button" class="btn btn-primary btn-block" data-action="staff-lookup">查詢票券</button>' +
        '</div>' +
        (found ? '<div class="card r24 stack" style="text-align:center;" data-staff-found="true">' +
          '<span class="badge ' + (found.voucherState === 'used' ? 'green' : 'peach') + '">' + (found.voucherState === 'used' ? '已核銷' : found.voucherState === 'expired' ? '已過期' : '待使用') + '</span>' +
          '<h3 class="fs-18 fw-700">' + esc(found.title) + '</h3>' +
          '<div class="fs-13 muted">核銷碼 **** ' + esc(found.codeLast4) + ' · ' + esc(found.dateLabel) + '</div>' +
          R.qrHtml(found.codeLast4, found.voucherState) +
          (found.voucherState === 'used'
            ? '<div class="joined-strip" data-staff-redeemed="true">✓ 已核銷</div>'
            : found.voucherState === 'expired'
              ? '<button type="button" class="btn btn-outline btn-block" disabled>票券已過期，不能核銷</button>'
              : '<button type="button" class="btn btn-primary btn-lg btn-block" data-action="staff-redeem" data-value="' + found.id + '">確認核銷</button>') +
        '</div>' : '') +
        '<div class="row-between card" style="padding:12px 14px;"><div><div class="fs-14 fw-700">今日已核銷</div><div class="fs-12 muted">' + usedOrders.length + ' 張票券</div></div>' +
          '<button type="button" class="text-btn" data-action="staff-toggle-history">查看今日核銷紀錄</button></div>' +
        (showHistory ? usedOrders.map(o => '<div class="card row-between" style="padding:12px 14px;"><div class="fs-14 fw-600">' + esc(o.title) + '</div><span class="badge green">已核銷</span></div>').join('') : '') +
        '<div class="privacy-box">角色分離說明：家長「我的」頁嘅「核銷」行會彈出 round-two 提示；真正核銷操作喺門市職員呢度做（只改本地狀態）。</div>' +
      '</div>',
      headerHtml: R.header({ title: '門市核銷', back: false, fallback: '/proto/hub', noHub: true, rightHtml: '<button type="button" class="pill-link ghost" data-action="back-to-parent-role">家長模式</button>' }),
      bottomHtml: roleShellBottom('staff'), ownFooter: true
    };
  };
  R.inputHandlers.staffCode = v => { R.state.staffCode = v; };
  R.actions['staff-fill-code'] = el => { R.state.staffCode = el.dataset.value; R.state.staffFoundId = null; R.renderApp({ keepScroll: true }); };
  R.actions['staff-lookup'] = () => {
    const code = (R.state.staffCode || '').trim();
    const ord = R.state.orders.find(o => String(o.codeLast4).slice(-4) === code.slice(-4) && code.length >= 4);
    if (!ord) { R.state.staffFoundId = null; R.renderApp({ keepScroll: true }); R.toast('搵唔到尾數係 ' + code + ' 嘅票券'); return; }
    R.state.staffFoundId = ord.id;
    R.renderApp({ keepScroll: true });
  };
  R.actions['staff-redeem'] = el => {
    const ord = R.state.orders.find(o => o.id === el.dataset.value);
    if (!ord) return;
    ord.voucherState = 'used';
    if (R.state.orderPreviewStates) delete R.state.orderPreviewStates[ord.id];
    R.renderApp({ keepScroll: true });
    R.toast('核銷成功！訂單已更新為「已核銷」');
  };
  R.actions['staff-toggle-history'] = () => { R.state.staffShowHistory = !R.state.staffShowHistory; R.renderApp({ keepScroll: true }); };
})(window.RefApp);
