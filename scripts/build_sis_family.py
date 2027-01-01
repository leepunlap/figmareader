#!/usr/bin/env python3
"""Build the 8 姐姐日程 (sis-*) screens from one shared flex/grid template.

Usage:
    python3 scripts/build_sis_family.py <site_dir> <mascot_png>

- Pure static HTML + CSS, no JavaScript, no external CDN URLs.
- styles-sis.css holds all layout and design tokens (CSS custom properties).
- Semantic flow links via <a href>; non-destination items are non-link spans.
"""
import sys, re, base64, pathlib, html as htmllib

sys.path.insert(0, '/tmp/review-B/pylib')
sys.path.insert(0, '/tmp/pydeps')
sys.path.insert(0, '/tmp')

TAB_ITEMS = [
    ('日程', 'sis-week-01.html', 'schedule'),
    ('放假', 'sis-holiday.html', 'holiday'),
    ('家務', None, 'chores'),
    ('小朋友紀錄', 'sis-child-records.html', 'records'),
]

CHEV_LEFT = '<svg viewBox="0 0 9 15" width="9" height="15" aria-hidden="true"><path d="M8 1L1.5 7.5L8 14" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CHEV_RIGHT = '<svg viewBox="0 0 9 15" width="9" height="15" aria-hidden="true"><path d="M1 1l6.5 6.5L1 14" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
BACK_SVG = '<svg viewBox="0 0 8 14" width="8" height="14" aria-hidden="true"><path d="M7 1L1 7l6 6" fill="none" stroke="#36343A" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ARROW_R = '<svg viewBox="0 0 22 14" width="22" height="14" aria-hidden="true"><path d="M1 7h18m-6-6l6 6-6 6" fill="none" stroke="#943A12" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'

NAV_ICONS = {
    'home': '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="M4 10.5L12 4l8 6.5V19a1.5 1.5 0 0 1-1.5 1.5h-4.5v-6h-4v6H5.5A1.5 1.5 0 0 1 4 19z" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/></svg>',
    'pin': '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="M12 3.5a6 6 0 0 1 6 6c0 4.2-6 8.5-6 8.5S6 13.7 6 9.5a6 6 0 0 1 6-6z" fill="none" stroke="currentColor" stroke-width="1.7"/><circle cx="12" cy="9.5" r="2" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M5 20.5h14" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></svg>',
    'cap': '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="M3 9l9-4.5L21 9l-9 4.5L3 9z" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/><path d="M6.5 11v4.5c0 1.5 2.5 3 5.5 3s5.5-1.5 5.5-3V11M21 9v6" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></svg>',
    'smile': '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><circle cx="12" cy="12" r="8" fill="none" stroke="currentColor" stroke-width="1.7"/><circle cx="9.2" cy="10.5" r="1" fill="currentColor"/><circle cx="14.8" cy="10.5" r="1" fill="currentColor"/></svg>',
}

SCHEDULE_PAGES = {
    'sis-week-prev.html': dict(
        title='姐姐日程 · 上一週', tab='schedule', range='12月21日 – 12月27日',
        dates=['21','22','23','24','25','26','27'], sel=5, day='12月26日（星期六）', count='0 項安排',
        prev_href=None, next_href='sis-week-01.html', events=[], cta=None, banner=False,
    ),
    'sis-week-01.html': dict(
        title='姐姐日程 · 日程', range='12月28日 – 1月3日',
        dates=['28','29','30','31','1','2','3'], sel=5, day='1月2日（星期六）', count='2 項安排',
        prev_href='sis-week-prev.html', next_href='sis-week-next.html', tab='schedule',
        events=[
            ('', '09:00', '09:30', '接小朋友', '到會所門口接小朋友'),
            ('', '14:00', '15:00', '買餸', '街市 · 按購物清單準備晚餐'),
        ], cta='v1-calendar-all.html', banner=False,
    ),
    'sis-week-next.html': dict(
        title='姐姐日程 · 下一週', tab='schedule', range='1月4日 – 1月10日',
        dates=['4','5','6','7','8','9','10'], sel=5, day='1月9日（星期六）', count='0 項安排',
        prev_href='sis-week-01.html', next_href=None, events=[], cta=None, banner=False,
    ),
    'sis-joined-prev.html': dict(
        title='姐姐日程 · 已加入 · 上一週', tab='schedule', range='12月21日 – 12月27日',
        dates=['21','22','23','24','25','26','27'], sel=5, day='12月26日（星期六）', count='0 項安排',
        prev_href=None, next_href='sis-week-03-joined.html', events=[], cta=None, banner=False,
    ),
    'sis-week-03-joined.html': dict(
        title='姐姐日程 · 已加入', tab='schedule', range='12月28日 – 1月3日',
        dates=['28','29','30','31','1','2','3'], sel=5, day='1月2日（星期六）', count='3 項安排',
        prev_href='sis-joined-prev.html', next_href='sis-joined-next.html',
        events=[
            ('', '09:00', '09:30', '接小朋友', '到會所門口接小朋友'),
            ('green', '10:30', '11:30', '準備燈籠材料', '屋企 · 同小朋友一齊整理材料'),
            ('', '14:00', '15:00', '買餸', '街市 · 按購物清單準備晚餐'),
        ], cta='v1-calendar-all.html', banner=True,
    ),
    'sis-joined-next.html': dict(
        title='姐姐日程 · 已加入 · 下一週', tab='schedule', range='1月4日 – 1月10日',
        dates=['4','5','6','7','8','9','10'], sel=5, day='1月9日（星期六）', count='0 項安排',
        prev_href='sis-week-03-joined.html', next_href=None, events=[], cta=None, banner=False,
    ),
}

# Restore exact original <title> strings from live/pristine to preserve audit card links consistency
ORIG_TITLES = {
    'sis-week-prev.html': '姐姐日程 · 上一週',
    'sis-week-01.html': '姐姐日程 · 日程',
    'sis-week-next.html': '姐姐日程 · 下一週',
    'sis-joined-prev.html': '姐姐日程 · 已加入 · 上一週',
    'sis-week-03-joined.html': '姐姐日程 · 已加入',
    'sis-joined-next.html': '姐姐日程 · 已加入 · 下一週',
    'sis-holiday.html': '姐姐日程 · 放假',
    'sis-child-records.html': '姐姐日程 · 小朋友紀錄',
}


def header_html(active_tab):
    tabs = []
    for label, href, key in TAB_ITEMS:
        cls = 'sis-tab' + (' is-active' if key == active_tab else '')
        attrs = ' aria-current="page"' if key == active_tab else ''
        grow_style = ' style="--tab-grow:99"' if key == 'records' else ''
        if href and key != active_tab:
            tabs.append(f'<a class="{cls}" href="{href}"{attrs}{grow_style}>{label}</a>')
        elif href and key == active_tab:
            tabs.append(f'<a class="{cls}" href="{href}"{attrs}{grow_style}>{label}</a>')
        else:
            tabs.append(f'<span class="{cls}" aria-disabled="true"{grow_style}>{label}</span>')
    return (
        '<header class="sis-header">\n'
        f'  <a class="sis-back" href="v1-home.html" aria-label="返回首頁">{BACK_SVG}</a>\n'
        '  <div class="sis-title">姐姐日程</div>\n'
        '</header>\n'
        '<nav class="sis-tabs" aria-label="姐姐日程分類">\n  ' + '\n  '.join(tabs) + '\n</nav>\n'
    )


def bottombar_html(mascot_uri):
    items = [
        ('首頁', 'v1-home.html', 'home'),
        ('發現', 'v1-play.html', 'pin'),
        ('任務', 'v1-calendar-all.html', 'cap'),
        ('我嘅', 'v73-mine-01.html', 'smile'),
    ]
    cols = []
    cols.append(f'<a class="sis-bnav" href="{items[0][1]}">{NAV_ICONS["home"]}<span>{items[0][0]}</span></a>')
    cols.append(f'<a class="sis-bnav" href="{items[1][1]}">{NAV_ICONS["pin"]}<span>{items[1][0]}</span></a>')
    cols.append(f'<a class="sis-bmascot" href="sis-week-01.html" aria-label="姐姐日程日程頁"><img src="{mascot_uri}" alt=""></a>')
    cols.append(f'<a class="sis-bnav" href="{items[2][1]}">{NAV_ICONS["cap"]}<span>{items[2][0]}</span></a>')
    cols.append(f'<a class="sis-bnav" href="{items[3][1]}">{NAV_ICONS["smile"]}<span>{items[3][0]}</span></a>')
    return '<nav class="sis-bottom" aria-label="主要導覽">\n' + '\n'.join(cols) + '\n</nav>'


def schedule_main(d):
    dows = ['一', '二', '三', '四', '五', '六', '日']
    daycols = []
    for i, (dw, num) in enumerate(zip(dows, d['dates'])):
        sel_cls = ' is-selected' if i == d['sel'] else ''
        dow_on = ' dow--on' if i == 5 else ''
        num_on = ' num--on' if i == d['sel'] else ''
        daycols.append(f'<div class="sis-daycol{sel_cls}"><span class="sis-dow{dow_on}">{dw}</span><span class="sis-num{num_on}">{num}</span></div>')

    prev_el = (f'<a class="sis-arr" href="{d["prev_href"]}" aria-label="上一週">{CHEV_LEFT}</a>' if d['prev_href']
               else f'<span class="sis-arr is-off" aria-disabled="true">{CHEV_LEFT}</span>')
    next_el = (f'<a class="sis-arr" href="{d["next_href"]}" aria-label="下一週">{CHEV_RIGHT}</a>' if d['next_href']
               else f'<span class="sis-arr is-off" aria-disabled="true">{CHEV_RIGHT}</span>')

    weeknav = (
        '<section class="sis-weeknav" aria-label="選擇日期">\n'
        '  <div class="sis-weeknav-top">\n'
        f'    {prev_el}\n'
        f'    <div class="sis-weeknav-labels"><div class="sis-range">{d["range"]}</div><div class="sis-meta">示範資料</div></div>\n'
        f'    {next_el}\n'
        '  </div>\n'
        f'  <div class="sis-weekgrid">{"".join(daycols)}</div>\n'
        '</section>'
    )
    banner = '<div class="sis-banner"><span>✓ 已加入姐姐日程</span></div>' if d['banner'] else ''
    top_group = f'<div class="sis-group sis-group--tight">{weeknav}\n{banner}</div>' if banner else weeknav

    dayrow = f'<div class="sis-dayrow"><h2 class="sis-dayhdr">{d["day"]}</h2><span class="sis-daymeta">{d["count"]}</span></div>'
    if d['events']:
        cards = []
        for ev in d['events']:
            bar_cls = 'sis-ev-bar sis-ev-bar--g' if ev[0] == 'green' else 'sis-ev-bar'
            cards.append(
                '<article class="sis-event">'
                f'<div class="{bar_cls}"></div>'
                f'<div class="sis-ev-times"><span class="sis-ev-start">{ev[1]}</span><span class="sis-ev-end">{ev[2]}</span></div>'
                f'<div class="sis-ev-info"><h3 class="sis-ev-title">{ev[3]}</h3><p class="sis-ev-desc">{ev[4]}</p></div>'
                '</article>'
            )
        content = f'<div class="sis-events">{"".join(cards)}</div>'
    else:
        content = '<div class="sis-empty-day">當日未有安排</div>'

    cta = f'<a class="sis-cta" href="{d["cta"]}">開啟日曆</a>' if d['cta'] else ''
    body_group = f'<div class="sis-group">{dayrow}\n{content}\n{cta}</div>'
    return f'<main class="sis-main sis-stack">\n{top_group}\n{body_group}\n</main>'


def holiday_main():
    return '''<main class="sis-main sis-stack sis-stack--sections">
<h1 class="sis-h1">休息日與假期</h1>
<section class="sis-carecard">
  <div class="sis-care-av">S</div>
  <div class="sis-care-info"><div class="sis-care-name">Siti</div><div class="sis-care-sub">固定休息日</div></div>
  <div class="sis-care-tag">逢星期日</div>
</section>
<section class="sis-leavecard">
  <div class="sis-leave-head"><h2 class="sis-h2">放假申請</h2><span class="sis-ok">✓ 已同意</span></div>
  <div class="sis-dates">
    <div class="sis-date-col"><span class="sis-lbl">開始 · 星期四</span><strong>1月7日</strong></div>
    <div class="sis-date-arrow">''' + ARROW_R + '''</div>
    <div class="sis-date-col"><span class="sis-lbl">結束 · 星期三</span><strong>1月13日</strong></div>
  </div>
  <p class="sis-reason">返印尼探屋企人</p>
  <a class="sis-softbtn" href="lion-08.html">對話</a>
</section>
<section class="sis-group sis-group--manage">
  <h2 class="sis-h2">管理假期</h2>
  <div class="sis-btnrow"><span class="sis-outbtn">調動休息日</span><span class="sis-outbtn">記錄法定假日</span></div>
</section>
</main>'''


def records_main():
    return '''<main class="sis-main sis-stack sis-stack--records">
<div class="sis-titles"><h1 class="sis-h1">小朋友紀錄</h1><p class="sis-sub">睇返飲食、瞓覺同用藥紀錄。</p></div>
<div class="sis-chips">
  <div class="sis-chip is-active"><span class="sis-av">E</span><span class="sis-cname">Ethan</span></div>
  <div class="sis-chip"><span class="sis-av">M</span><span class="sis-cname">Mia</span></div>
  <div class="sis-chip"><span class="sis-av">C</span><span class="sis-cname">Chloe</span></div>
</div>
<section class="sis-daycard">
  <span class="sis-arr sis-arr--plain">''' + CHEV_LEFT + '''</span>
  <div class="sis-daycard-mid"><div class="sis-daycard-top">今日 · 星期一</div><div class="sis-daycard-date">12月28日</div></div>
  <span class="sis-arr sis-arr--plain">''' + CHEV_RIGHT + '''</span>
</section>
<section class="sis-record-empty">
  <img class="sis-record-mascot" src="assets/fonts/sis-mascot.png" alt="">
  <h2 class="sis-record-title">Ethan 今日未有紀錄</h2>
  <p class="sis-record-sub">姐姐用手機嘅「Log」記低之後，<br>呢度就會見到。</p>
</section>
</main>'''


STYLES_CSS = r'''/* Shared design system for 姐姐日程 (sis-*) — flex/grid layout with design tokens. */
:root {
  --sis-bg: #FFF9F5;
  --sis-card: #FFFFFF;
  --sis-cream: #FCF5EF;
  --sis-pill: #FFEDE2;
  --sis-tab-pill: #FFE8DA;
  --sis-chip-on-bg: #FFEBDE;
  --sis-accent-ring: #EE8D5E;
  --sis-accent-text: #9A4115;
  --sis-accent-deep: #974115;
  --sis-accent-brown: #943A12;
  --sis-ink: #29262D;
  --sis-ink-2: #282220;
  --sis-title-ink: #262229;
  --sis-muted: #54545C;
  --sis-muted-2: #5A514B;
  --sis-lbl: #6F6660;
  --sis-reason: #706863;
  --sis-record-sub: #6E6660;
  --sis-border: #EBE7E7;
  --sis-border-2: #EBE3DD;
  --sis-off-bg: #F8F6F5;
  --sis-plain-arr: #F7F5F2;
  --sis-arr-off-ink: #A6A09C;
  --sis-plain-arr-ink: #B5AFAA;
  --sis-bar-o: #EF9666;
  --sis-bar-g: #6EA57A;
  --sis-av-on: #C64811;
  --sis-av-bg: #FCF5EF;
  --sis-chip-on-ink: #943A12;
  --sis-green-bg: #EAF6EC;
  --sis-green-ink: #2A5E3A;
  --sis-ok-bg: #E6F4EA;
  --sis-ok-ink: #275C37;
  --sis-nav-ink: #6982A0;
  --sis-gutter: 16px;
  --sis-top-safe: 40px;
  --sis-tab-h: 48px;
  --sis-bottom-h: 68px;
  --sis-r-card: 24px;
  --sis-r-ev: 16px;
  --sis-r-pill: 22px;
  --sis-font: 'Noto Sans TC', 'PingFang TC', sans-serif;
}

* { box-sizing: border-box; margin: 0; padding: 0; }
html, body { background: var(--sis-bg); }
body {
  font-family: var(--sis-font);
  -webkit-font-smoothing: antialiased;
  color: var(--sis-ink);
}
a { text-decoration: none; color: inherit; display: block; }
h1, h2, h3, p { margin: 0; font-size: inherit; font-weight: inherit; }

.sis-page {
  position: relative;
  width: 100%;
  max-width: 390px;
  min-height: 100vh;
  background: var(--sis-bg);
  overflow-x: clip;
}

.sis-header {
  display: flex;
  align-items: center;
  gap: 20px;
  padding: var(--sis-top-safe) var(--gutter, var(--sis-gutter)) 0 14px;
  min-height: calc(var(--sis-top-safe) + 36px);
}
.sis-back {
  width: 36px; height: 36px; border-radius: 50%;
  background: var(--sis-card);
  box-shadow: 0 2px 8px rgba(120,90,70,.08);
  display: flex; align-items: center; justify-content: center;
  flex: 0 0 36px;
}
.sis-title { font-size: 20px; font-weight: 700; color: var(--sis-title-ink); line-height: 1; }

.sis-tabs {
  margin: 6px var(--sis-gutter) 0;
  height: var(--sis-tab-h);
  background: var(--sis-card);
  border-radius: var(--sis-r-pill);
  padding: 4px;
  display: flex;
  align-items: stretch;
}
.sis-tab {
  flex: var(--tab-grow, 83) 1 0;
  display: flex; align-items: center; justify-content: center;
  font-size: 13px; font-weight: 400; line-height: 1;
  color: var(--sis-muted); white-space: nowrap;
  border-radius: 20px; text-align: center;
}
.sis-tab.is-active { background: var(--sis-tab-pill); color: var(--sis-accent-text); font-weight: 500; }

.sis-main { padding: 0 var(--sis-gutter); margin-top: 10px; }
.sis-stack { display: flex; flex-direction: column; row-gap: 16px; }
.sis-stack--sections { row-gap: 16px; }
.sis-stack--records { row-gap: 16px; }
.sis-group { display: flex; flex-direction: column; row-gap: 14px; }
.sis-group--tight { row-gap: 16px; }
.sis-group--manage { row-gap: 12px; }

.sis-card-surface { background: var(--sis-card); box-shadow: inset 0 0 0 1px var(--sis-border); }
.sis-weeknav {
  background: var(--sis-card);
  box-shadow: inset 0 0 0 1px var(--sis-border);
  border-radius: var(--sis-r-card);
  padding: 5px 8px 14px;
}
.sis-weeknav-top {
  display: grid;
  grid-template-columns: 44px 1fr 44px;
  align-items: center;
  height: 44px;
}
.sis-arr {
  width: 44px; height: 44px; border-radius: 50%;
  background: var(--sis-pill);
  color: var(--sis-accent-deep);
  display: flex; align-items: center; justify-content: center;
}
.sis-arr.is-off { background: var(--sis-off-bg); color: var(--sis-arr-off-ink); }
.sis-arr--plain { background: var(--sis-plain-arr); color: var(--sis-plain-arr-ink); flex: 0 0 44px; }
.sis-weeknav-labels { display: flex; flex-direction: column; align-items: center; gap: 1px; }
.sis-range { font-size: 15px; font-weight: 700; color: var(--sis-ink); line-height: 18px; }
.sis-meta { font-size: 11px; color: var(--sis-muted); line-height: 14px; }
.sis-weekgrid {
  margin-top: 4px;
  display: grid;
  grid-template-columns: repeat(7, minmax(0, 1fr));
  align-items: center;
}
.sis-daycol {
  display: flex; flex-direction: column; align-items: center; justify-content: center;
  gap: 4px; padding: 6px 0; border-radius: 21px;
}
.sis-daycol.is-selected { background: var(--sis-pill); }
.sis-dow { font-size: 12px; line-height: 16px; color: var(--sis-muted); }
.sis-dow.dow--on { color: var(--sis-accent-deep); font-weight: 500; }
.sis-num { font-size: 14px; line-height: 20px; font-weight: 500; color: var(--sis-ink); }
.sis-num.num--on { color: var(--sis-accent-deep); font-weight: 700; }

.sis-banner {
  min-height: 40px;
  border-radius: 20px;
  background: var(--sis-green-bg);
  display: flex; align-items: center;
  padding: 0 16px;
  font-size: 13px; font-weight: 500; color: var(--sis-green-ink);
}

.sis-dayrow { display: flex; align-items: baseline; justify-content: space-between; gap: 12px; }
.sis-dayhdr { font-size: 18px; font-weight: 700; color: var(--sis-ink); line-height: 18px; }
.sis-daymeta { font-size: 12px; color: var(--sis-muted); line-height: 1; white-space: nowrap; }

.sis-events { display: flex; flex-direction: column; row-gap: 10px; }
.sis-event {
  height: 79px;
  border-radius: var(--sis-r-ev);
  background: var(--sis-card);
  box-shadow: inset 0 0 0 1px var(--sis-border);
  display: grid;
  grid-template-columns: 4px 60px minmax(0, 1fr);
  column-gap: 10px;
  align-items: center;
  padding: 0 12px 0 11px;
}
.sis-ev-bar { width: 4px; height: 50px; border-radius: 2px; background: var(--sis-bar-o); }
.sis-ev-bar--g { background: var(--sis-bar-g); }
.sis-ev-times { display: flex; flex-direction: column; row-gap: 7px; }
.sis-ev-start { font-size: 15px; font-weight: 700; color: var(--sis-ink); line-height: 1; }
.sis-ev-end { font-size: 12px; color: var(--sis-muted); line-height: 1; }
.sis-ev-info { display: flex; flex-direction: column; row-gap: 8px; }
.sis-ev-title { font-size: 16px; font-weight: 700; color: var(--sis-ink); line-height: 1; }
.sis-ev-desc { font-size: 12px; color: var(--sis-muted); line-height: 1; white-space: nowrap; }

.sis-empty-day {
  height: 97px;
  border-radius: var(--sis-r-ev);
  background: var(--sis-card);
  box-shadow: inset 0 0 0 1px var(--sis-border);
  display: flex; align-items: center;
  padding: 0 17px;
  font-size: 15px; color: var(--sis-muted); line-height: 1;
}

.sis-cta {
  margin-top: 4px;
  height: 44px;
  border-radius: var(--sis-r-pill);
  background: linear-gradient(90deg, #FE884A 0%, #FF6666 50%, #895AB6 100%);
  color: #fff;
  font-size: 16px; font-weight: 600; line-height: 1;
  display: flex; align-items: center; justify-content: center;
}

.sis-h1 { font-size: 27px; font-weight: 700; line-height: 1.1; color: var(--sis-ink-2); }
.sis-h2 { font-size: 16px; font-weight: 700; line-height: 1.2; color: var(--sis-ink-2); }

.sis-carecard {
  background: var(--sis-card);
  box-shadow: inset 0 0 0 1px var(--sis-border-2);
  border-radius: var(--sis-r-card);
  min-height: 92px;
  padding: 16px 18px;
  display: flex; align-items: center; gap: 10px;
}
.sis-care-av {
  width: 56px; height: 56px; border-radius: 50%;
  background: var(--sis-chip-on-bg);
  color: var(--sis-av-on);
  font-size: 20px; font-weight: 700;
  display: flex; align-items: center; justify-content: center;
  flex: 0 0 56px;
}
.sis-care-info { display: flex; flex-direction: column; row-gap: 6px; flex: 1; }
.sis-care-name { font-size: 16px; font-weight: 700; color: var(--sis-ink-2); }
.sis-care-sub { font-size: 12px; color: var(--sis-muted-2); }
.sis-care-tag {
  min-width: 96px; height: 44px; border-radius: var(--sis-r-pill);
  background: var(--sis-cream);
  font-size: 13px; font-weight: 500; color: var(--sis-ink-2);
  display: flex; align-items: center; justify-content: center;
  padding: 0 12px;
}

.sis-leavecard {
  background: var(--sis-card);
  box-shadow: inset 0 0 0 1px var(--sis-border-2);
  border-radius: var(--sis-r-card);
  padding: 14px 13px 17px;
  display: flex; flex-direction: column; row-gap: 14px;
}
.sis-leave-head { display: flex; align-items: center; justify-content: space-between; padding: 0 3px; }
.sis-ok {
  min-width: 83px; height: 28px; border-radius: 14px;
  background: var(--sis-ok-bg); color: var(--sis-ok-ink);
  font-size: 12px; font-weight: 500;
  display: inline-flex; align-items: center; justify-content: center;
  padding: 0 8px;
}
.sis-dates {
  background: var(--sis-cream);
  border-radius: var(--sis-r-ev);
  min-height: 92px;
  padding: 12px 14px;
  display: grid;
  grid-template-columns: 1fr auto 1fr;
  align-items: center;
  column-gap: 8px;
}
.sis-date-col { display: flex; flex-direction: column; row-gap: 8px; }
.sis-date-col strong { font-size: 24px; font-weight: 700; color: var(--sis-ink-2); line-height: 1.1; white-space: nowrap; }
.sis-lbl { font-size: 12px; color: var(--sis-lbl); }
.sis-date-arrow { display: flex; align-items: center; justify-content: center; padding-top: 18px; }
.sis-reason { font-size: 14px; color: var(--sis-reason); line-height: 1.2; padding: 0 5px; }
.sis-softbtn {
  height: 44px; border-radius: var(--sis-r-pill);
  background: var(--sis-chip-on-bg); color: var(--sis-accent-brown);
  font-size: 14px; font-weight: 500;
  display: flex; align-items: center; justify-content: center;
}
.sis-btnrow { display: flex; gap: 13px; }
.sis-outbtn {
  flex: 1; min-height: 45px; border-radius: var(--sis-r-pill);
  background: var(--sis-card);
  box-shadow: inset 0 0 0 1px var(--sis-border-2);
  font-size: 13px; font-weight: 500; color: var(--sis-ink-2);
  display: flex; align-items: center; justify-content: center;
}

.sis-titles { display: flex; flex-direction: column; row-gap: 8px; }
.sis-sub { font-size: 13px; color: var(--sis-muted-2); line-height: 1.2; }
.sis-chips { display: flex; gap: 7px; }
.sis-chip {
  flex: 1; height: 47px; border-radius: var(--sis-r-card);
  background: var(--sis-card);
  box-shadow: inset 0 0 0 1px var(--sis-border-2);
  display: flex; align-items: center;
  padding: 0 7px; column-gap: 6px;
}
.sis-chip.is-active { background: var(--sis-chip-on-bg); box-shadow: inset 0 0 0 1.5px var(--sis-accent-ring); }
.sis-av {
  width: 30px; height: 30px; border-radius: 50%;
  background: var(--sis-av-bg); color: var(--sis-muted-2);
  font-size: 14px; font-weight: 700;
  display: flex; align-items: center; justify-content: center;
  flex: 0 0 30px;
}
.sis-chip.is-active .sis-av { background: var(--sis-av-on); color: #fff; }
.sis-cname { font-size: 14px; font-weight: 500; color: var(--sis-ink-2); white-space: nowrap; }
.sis-chip.is-active .sis-cname { color: var(--sis-chip-on-ink); }

.sis-daycard {
  min-height: 85px; border-radius: var(--sis-r-card);
  background: var(--sis-card);
  box-shadow: inset 0 0 0 1px var(--sis-border-2);
  display: grid; grid-template-columns: 44px 1fr 44px; align-items: center;
  padding: 0 8px;
}
.sis-daycard-mid { display: flex; flex-direction: column; align-items: center; row-gap: 8px; }
.sis-daycard-top { font-size: 12px; color: var(--sis-muted-2); line-height: 1; }
.sis-daycard-date { font-size: 24px; font-weight: 700; color: var(--sis-ink-2); line-height: 1; }

.sis-record-empty {
  min-height: 217px; border-radius: var(--sis-r-card);
  background: var(--sis-cream);
  box-shadow: inset 0 0 0 1px var(--sis-border-2);
  display: flex; flex-direction: column; align-items: center;
  padding-top: 16px; text-align: center;
}
.sis-record-mascot { width: 70px; height: 70px; display: block; }
.sis-record-title { margin-top: 20px; font-size: 18px; font-weight: 700; color: var(--sis-ink-2); line-height: 1.2; }
.sis-record-sub { margin-top: 10px; font-size: 13px; color: var(--sis-record-sub); line-height: 18px; }

.sis-bottom {
  position: fixed;
  left: 0; right: 0; bottom: 0;
  max-width: 390px;
  margin: 0 auto;
  height: var(--sis-bottom-h);
  background: #fff;
  z-index: 40;
  display: grid;
  grid-template-columns: repeat(5, minmax(0, 1fr));
  align-items: end;
  padding: 0 6px 8px;
  box-shadow: 0 -1px 0 rgba(0,0,0,0.02);
}
.sis-bnav {
  display: flex; flex-direction: column; align-items: center; justify-content: flex-end;
  row-gap: 5px;
  color: var(--sis-nav-ink);
  font-size: 11px; font-weight: 500; line-height: 1;
  height: 100%;
  padding-top: 16px;
}
.sis-bmascot { display: flex; align-items: flex-end; justify-content: center; height: 100%; }
.sis-bmascot img { width: 64px; height: 54px; object-fit: contain; display: block; margin-bottom: 6px; transform: translateY(-10px); }

.sis-page { padding-bottom: calc(var(--sis-bottom-h) + 8px); }

@media (hover:hover) and (max-width:420px) and (max-height:920px) {
  html, body { overflow: clip !important; height: 100% !important; }
  .sis-page { overflow: clip !important; }
}
'''


def parse_existing_font_cmap(site_dir, css_href):
    import io, base64
    from fontTools.ttLib import TTFont
    cps = set()
    css_text = (pathlib.Path(site_dir) / css_href).read_text(encoding='utf-8', errors='ignore')
    for m in re.finditer(r'url\(\s*data:font/woff2;base64,([A-Za-z0-9+/=]+)\s*\)', css_text):
        f = TTFont(io.BytesIO(base64.b64decode(m.group(1))), lazy=True)
        cps |= set((f.getBestCmap() or {}).keys())
    return cps


def build_font_block(site_dir, slug, body_text):
    import font_subsets as FS
    cps = parse_existing_font_cmap(site_dir, f'assets/fonts/{slug}-fonts.css')
    needed = {ord(c) for c in body_text if not c.isspace() and ord(c) >= 32}
    missing = sorted(needed - cps)
    if not missing:
        return '', []
    # fetch Google TC/SC subsets for weights used (400,500,600,700)
    rules = []
    blobs = []
    info = []
    for w in [400, 500, 600, 700]:
        faces = FS.subset_faces_for_weight(w, missing)
        for data, cov in faces:
            b64 = base64.b64encode(data).decode()
            ur = ', '.join(f'U+{cp:04X}' for cp in cov)
            rules.append(f"@font-face{{font-family:'Noto Sans TC';font-style:normal;font-weight:{w};font-display:swap;unicode-range:{ur};src:url(data:font/woff2;base64,{b64}) format('woff2');}}")
            blobs.append((data, cov))
        info.append((w, len(missing)))
    FS.validate_fonts_in_browser(blobs)
    return '<style id="s3-font-subset">\n' + '\n'.join(rules) + '\n</style>\n', info


def build_all(site_dir, mascot_png):
    site_dir = pathlib.Path(site_dir)
    (site_dir / 'styles-sis.css').write_text(STYLES_CSS, encoding='utf-8')
    mascot_b64 = base64.b64encode(pathlib.Path(mascot_png).read_bytes()).decode()
    mascot_uri = f'data:image/png;base64,{mascot_b64}'

    # read original <title> values from existing live files before overwriting
    orig_titles = {}
    for src in list(SCHEDULE_PAGES.keys()) + ['sis-holiday.html', 'sis-child-records.html']:
        t_old = (site_dir / src).read_text(encoding='utf-8')
        m = re.search(r'<title>(.*?)</title>', t_old)
        orig_titles[src] = m.group(1) if m else '姐姐日程'

    all_pages = list(SCHEDULE_PAGES.keys()) + ['sis-holiday.html', 'sis-child-records.html']
    results = {}
    for src in all_pages:
        slug = src[:-5]
        if src in SCHEDULE_PAGES:
            tab = 'schedule'
            main_html = schedule_main(SCHEDULE_PAGES[src])
        elif src == 'sis-holiday.html':
            tab = 'holiday'
            main_html = holiday_main()
        else:
            tab = 'records'
            main_html = records_main()
        hdr = header_html(tab)
        bbar = bottombar_html(mascot_uri)
        body_inner = hdr + main_html + '\n' + bbar
        body_text = htmllib.unescape(re.sub(r'<[^>]+>', ' ', body_inner))
        font_block, finfo = build_font_block(site_dir, slug, body_text)
        title = orig_titles[src]
        html_out = (
            '<!DOCTYPE html>\n<html lang="zh-Hant">\n<head>\n'
            '<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=390, initial-scale=1">\n'
            f'<title>{title}</title>\n'
            f'<link rel="stylesheet" href="assets/fonts/{slug}-fonts.css">\n'
            f'{font_block}'
            '<link rel="stylesheet" href="styles-sis.css">\n'
            '</head>\n'
            f'<body>\n<div class="sis-page">\n{body_inner}\n</div>\n</body>\n</html>\n'
        )
        assert '<script' not in html_out.lower()
        for href in re.findall(r'<link rel="stylesheet" href="([^"]+)"', html_out):
            assert (site_dir / href).is_file(), f'missing stylesheet {href} for {src}'
        (site_dir / src).write_text(html_out, encoding='utf-8')
        results[src] = finfo
    return results


if __name__ == '__main__':
    out = build_all(sys.argv[1], sys.argv[2])
    for k, v in out.items():
        print(k, 'font extra info:', v)
