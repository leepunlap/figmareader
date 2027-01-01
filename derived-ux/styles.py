CSS = r"""
:root {
  --bg: #FAF7F4;
  --card: #FFFFFF;
  --ink: #24201D;
  --soft: #5E554E;
  --muted: #857B73;
  --line: #E7E0DA;
  --coral: #D9542B;
  --coral-dark: #B5411D;
  --coral-soft: #FFF0E8;
  --peach: #FFEFE5;
  --mint: #0E9255;
  --mint-soft: #EAF9F0;
  --purple: #7B4BA6;
  --purple-soft: #F4EEFF;
  --blue: #3E6BB5;
  --blue-soft: #EEF4FF;
  --amber: #9A6215;
  --amber-soft: #FFF7E5;
  --radius: 18px;
  --shadow: 0 2px 14px rgba(66, 42, 24, 0.045);
}
* { box-sizing: border-box; }
html { scroll-behavior: smooth; -webkit-text-size-adjust: 100%; }
body {
  margin: 0;
  background: var(--bg);
  color: var(--ink);
  font: 15px/1.78 -apple-system, BlinkMacSystemFont, "PingFang TC", "PingFang SC", "Noto Sans TC", sans-serif;
  overflow-wrap: break-word;
}
img { max-width: 100%; display: block; }
a { color: var(--coral-dark); text-decoration: none; }
a:hover { text-decoration: underline; }
code {
  font: 0.88em/1.5 ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  background: #F3EFEB;
  border-radius: 5px;
  padding: 1px 5px;
  color: #4B3E35;
  word-break: break-word;
}
.wrap { max-width: 1240px; margin: 0 auto; padding: 22px 28px 72px; }
.wrap-wide { max-width: 1380px; margin: 0 auto; padding: 22px 28px 72px; }

/* Top site navigation — matches gallery convention, zero JS */
.nav {
  display: flex; flex-wrap: wrap; align-items: center; gap: 6px 14px;
  padding: 0 0 14px; border-bottom: 1px solid var(--line);
  margin-bottom: 20px; font-size: 13px;
}
.nav a { color: var(--soft); text-decoration: none; padding: 4px 0; }
.nav a.on { color: var(--ink); font-weight: 700; }
.nav .nav-cta {
  background: var(--coral); color: #fff !important; border-radius: 999px;
  padding: 4px 12px !important; font-weight: 600;
}
.nav .nav-cta:hover { text-decoration: none; background: var(--coral-dark); }

.hero {
  background: linear-gradient(135deg, #FFF1E6 0%, #FFE8DA 48%, #F1EAFF 100%);
  border: 1px solid #F5D8C6;
  border-radius: 24px;
  padding: 34px 36px 30px;
  margin-bottom: 24px;
}
.hero .kicker {
  display: inline-block; font-size: 12px; font-weight: 700; letter-spacing: .06em;
  color: var(--coral-dark); background: rgba(255,255,255,.8);
  padding: 3px 10px; border-radius: 999px; margin-bottom: 12px;
}
.hero h1 { font-size: 32px; line-height: 1.3; margin: 0 0 10px; letter-spacing: -0.01em; }
.hero p.lead { font-size: 17px; line-height: 1.7; color: #3D332C; max-width: 900px; margin: 0 0 16px; }
.hero p.meta { font-size: 13px; color: var(--soft); margin: 0 0 20px; }
.stat-row { display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 22px; }
.stat-pill {
  background: rgba(255,255,255,.88); border: 1px solid rgba(217,84,43,.15);
  border-radius: 12px; padding: 6px 12px; font-size: 13px; color: #4A3B32;
}
.stat-pill strong { color: var(--coral-dark); font-size: 15px; margin-right: 3px; }
.btn-row { display: flex; flex-wrap: wrap; gap: 10px; align-items: center; }
.btn {
  display: inline-block; border-radius: 999px; padding: 10px 20px;
  font-weight: 700; font-size: 14px; text-decoration: none !important;
  border: 1px solid transparent; min-height: 44px; line-height: 22px;
}
.btn-primary { background: linear-gradient(135deg, #E0533A, #D9542B); color: #fff; box-shadow: 0 4px 14px rgba(217,84,43,.22); }
.btn-outline { background: #fff; color: var(--coral-dark); border-color: #F0BFA9; }
.btn-ghost { background: rgba(255,255,255,.65); color: var(--ink); border-color: var(--line); }

.subnav {
  position: sticky; top: 0; z-index: 30;
  background: rgba(250,247,244,.95); backdrop-filter: blur(8px);
  border-bottom: 1px solid var(--line);
  padding: 10px 0; margin: 0 0 22px;
  display: flex; flex-wrap: wrap; gap: 6px;
}
.subnav a {
  font-size: 12.5px; color: var(--soft); background: #fff;
  border: 1px solid var(--line); border-radius: 999px; padding: 3px 11px;
}
.subnav a:hover { color: var(--coral-dark); border-color: #F0BFA9; text-decoration: none; }

section, .persona-card, .journey-card { scroll-margin-top: 78px; }
h2.sec-title {
  font-size: 23px; margin: 38px 0 6px; line-height: 1.35;
  display: flex; align-items: baseline; flex-wrap: wrap; gap: 8px;
}
h2.sec-title .en { font-size: 14px; font-weight: 600; color: var(--muted); }
p.sec-sub { color: var(--soft); margin: 0 0 18px; max-width: 900px; font-size: 14px; }
h3 { font-size: 17px; margin: 24px 0 10px; line-height: 1.45; }
h4 { font-size: 15.5px; margin: 0 0 8px; line-height: 1.5; }

.grid-2 { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 16px; }
.grid-3 { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 14px; }
.grid-4 { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 12px; }

.card {
  background: var(--card); border: 1px solid var(--line);
  border-radius: var(--radius); padding: 20px 22px; box-shadow: var(--shadow);
  min-width: 0;
}
.card h3, .card h4 { margin-top: 0; }
.muted { color: var(--muted); }
.small { font-size: 13px; }

ul.clean { margin: 6px 0 12px; padding-left: 20px; }
ul.clean li { margin: 5px 0; }

.badge {
  display: inline-block; font-size: 11.5px; font-weight: 600; line-height: 1.5;
  padding: 2px 9px; border-radius: 999px; vertical-align: middle;
  background: var(--purple-soft); color: var(--purple); white-space: nowrap;
}
.badge.status { background: #EEF4F8; color: #3B5B77; }
.badge.num { background: var(--coral); color: #fff; font-size: 13px; padding: 3px 10px; }

.route-chips { display: flex; flex-wrap: wrap; gap: 6px; margin: 10px 0 4px; }
.route-chip {
  font: 12px/1.5 ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  background: #F5F1EC; color: #5B4636; border: 1px solid #EAE1D8;
  border-radius: 8px; padding: 3px 8px; word-break: break-all;
}
.figma-links { display: flex; flex-wrap: wrap; gap: 6px 8px; margin-top: 8px; align-items: center; font-size: 12.5px; }
.figma-links .lbl { color: var(--muted); font-size: 12px; }
.figma-link {
  display: inline-block; background: #FFF6F0; color: var(--coral-dark);
  border: 1px solid #F6D5C2; border-radius: 999px; padding: 2px 10px;
  font-size: 12px; text-decoration: none;
}
.figma-link:hover { background: #FFE8DA; text-decoration: none; }

/* Persona hub cards */
.p-card {
  background: var(--card); border: 1px solid var(--line); border-radius: 20px;
  box-shadow: var(--shadow); overflow: hidden; display: flex; flex-direction: column;
}
.p-card-top { padding: 20px 22px 14px; border-top: 4px solid var(--coral); }
.p-card.acc-coral .p-card-top { border-top-color: #E0533A; }
.p-card.acc-purple .p-card-top, .p-card.acc-indigo .p-card-top { border-top-color: #895AB7; }
.p-card.acc-mint .p-card-top, .p-card.acc-green .p-card-top { border-top-color: #18A566; }
.p-card.acc-lavender .p-card-top { border-top-color: #9B77AC; }
.p-card.acc-amber .p-card-top { border-top-color: #D9902B; }
.p-card.acc-blue .p-card-top { border-top-color: #5B86D6; }
.p-card.acc-slate .p-card-top { border-top-color: #607080; }
.p-card.acc-teal .p-card-top { border-top-color: #2B9A8C; }
.p-card-top h3 { font-size: 20px; margin: 8px 0 2px; }
.p-card-top .en-name { color: var(--muted); font-size: 13px; font-weight: 600; }
.p-card-body { padding: 0 22px 20px; display: flex; flex-direction: column; flex: 1; }
.tagline-box {
  background: #FAF7F4; border-left: 3px solid var(--coral);
  border-radius: 0 10px 10px 0; padding: 10px 13px; margin: 10px 0 14px;
  font-size: 13.5px; color: #4A3E35; font-weight: 500;
}
.mini-block { margin-bottom: 11px; font-size: 13.5px; }
.mini-block .mb-title { font-weight: 700; font-size: 12.5px; color: var(--soft); margin-bottom: 4px; }
.mini-block ul { margin: 0; padding-left: 18px; }
.mini-block li { margin: 3px 0; }
.mini-thumb {
  width: 100%; height: 230px; object-fit: cover; object-position: top;
  border-radius: 12px; border: 1px solid var(--line); background: #F5F1EC; margin: 4px 0 10px;
}
.p-card-cta {
  margin-top: auto; display: block; text-align: center;
  background: var(--coral-soft); color: var(--coral-dark) !important;
  font-weight: 700; font-size: 13.5px; border-radius: 999px; padding: 10px 14px;
}
.p-card-cta:hover { text-decoration: none; background: #FFE4D4; }

/* Leak cards */
.leak-card {
  background: var(--card); border: 1px solid var(--line); border-radius: 16px;
  padding: 16px 18px; box-shadow: var(--shadow); display: flex; flex-direction: column;
}
.leak-card h4 { font-size: 15px; margin: 0 0 8px; color: var(--coral-dark); }
.leak-card p { margin: 0 0 8px; font-size: 13px; line-height: 1.65; }
.leak-card .lk-lbl { font-weight: 700; color: var(--soft); font-size: 11.5px; display: block; }
.est-tag {
  margin-top: auto; align-self: flex-start; background: var(--amber-soft);
  color: var(--amber); border-radius: 8px; padding: 3px 8px; font-size: 12px; font-weight: 600;
}

/* Collaboration loop diagram (pure CSS) */
.loop-card { background: #fff; border: 1px solid var(--line); border-radius: 20px; padding: 22px; margin-bottom: 16px; }
.loop-chain { display: flex; flex-wrap: wrap; align-items: stretch; gap: 8px; margin: 14px 0 12px; }
.loop-node {
  flex: 1 1 160px; min-width: 140px; background: #FAF7F4; border: 1.5px solid #EBE2DA;
  border-radius: 14px; padding: 11px 13px; position: relative;
}
.loop-node .ln-who { font-size: 11.5px; font-weight: 700; display: block; margin-bottom: 3px; }
.loop-node .ln-txt { font-size: 13px; font-weight: 600; color: var(--ink); line-height: 1.5; }
.loop-arrow { align-self: center; color: var(--coral); font-weight: 800; font-size: 18px; }

/* Full manual layout with sticky TOC */
.manual-layout { display: grid; grid-template-columns: 268px minmax(0, 1fr); gap: 28px; align-items: start; }
.toc-box {
  position: sticky; top: 16px; max-height: calc(100vh - 32px); overflow-y: auto;
  background: var(--card); border: 1px solid var(--line); border-radius: 18px;
  padding: 16px 14px; box-shadow: var(--shadow); font-size: 13px;
}
.toc-box .toc-h { font-weight: 700; font-size: 14px; margin: 4px 8px 8px; color: var(--ink); }
.toc-box a { display: block; color: var(--soft); padding: 4px 8px; border-radius: 7px; line-height: 1.45; }
.toc-box a:hover { background: #FAF2EC; color: var(--coral-dark); text-decoration: none; }
.toc-box .toc-sub { padding-left: 14px; font-size: 12.5px; }
.toc-box .toc-div { border-top: 1px solid var(--line); margin: 8px 0; }
.manual-content { min-width: 0; }

.persona-card {
  background: var(--card); border: 1px solid var(--line); border-radius: 22px;
  box-shadow: var(--shadow); margin-bottom: 28px; overflow: hidden;
}
.pc-head { padding: 26px 30px 20px; background: linear-gradient(135deg, #FFF8F3 0%, #FFFFFF 70%); border-bottom: 1px solid var(--line); border-top: 5px solid var(--coral); }
.persona-card.acc-purple .pc-head, .persona-card.acc-indigo .pc-head { border-top-color: #895AB7; }
.persona-card.acc-mint .pc-head, .persona-card.acc-green .pc-head { border-top-color: #18A566; }
.persona-card.acc-lavender .pc-head { border-top-color: #9B77AC; }
.persona-card.acc-amber .pc-head { border-top-color: #D9902B; }
.persona-card.acc-blue .pc-head { border-top-color: #5B86D6; }
.persona-card.acc-slate .pc-head { border-top-color: #607080; }
.persona-card.acc-teal .pc-head { border-top-color: #2B9A8C; }
.pc-head h2 { font-size: 25px; margin: 8px 0 4px; line-height: 1.35; }
.pc-head .en-name { color: var(--soft); font-size: 14px; font-weight: 600; margin-right: 8px; }
.pc-code { font-size: 12px; margin-top: 8px; }
.pc-body { padding: 10px 30px 26px; }

.en-summary {
  background: var(--blue-soft); border-left: 3px solid #5B86D6; border-radius: 0 12px 12px 0;
  padding: 12px 16px; margin: 16px 0 8px; color: #283B59; font-size: 14px; line-height: 1.65;
}
.en-summary .es-lbl { display: block; font-weight: 700; font-size: 11.5px; letter-spacing: .04em; text-transform: uppercase; color: #3E6BB5; margin-bottom: 2px; }

.ux-block {
  background: #FDFBF9; border: 1px solid #EFE8E2; border-radius: 14px;
  padding: 15px 18px; margin-bottom: 12px;
}
.ux-block p { margin: 0 0 4px; color: #332B26; }

.story-list { display: grid; gap: 8px; margin: 8px 0 6px; }
.story-quote {
  margin: 0; background: #FFF8F2; border-left: 4px solid #F0A57C;
  padding: 10px 15px; border-radius: 0 12px 12px 0; font-size: 14px; color: #4A3528;
}

.callout-save, .callout-help, .callout-bound, .callout-fallback {
  border-radius: 14px; padding: 4px 18px 12px; margin: 14px 0; border: 1px solid transparent;
}
.callout-save { background: #FFF5EB; border-color: #FAD9C2; }
.callout-save h3 { color: var(--coral-dark); }
.callout-help { background: #EEFAF3; border-color: #CBEFDA; }
.callout-help h3 { color: #137546; }
.callout-bound { background: #F6F3FC; border-color: #E2D8F5; }
.callout-bound h3 { color: #63418C; }
.callout-fallback { background: #F3F6FA; border-color: #DCE5F0; }
.callout-fallback h3 { color: #3C587A; }

.shots-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 14px; margin: 14px 0; }
figure.shot { margin: 0; background: #fff; border: 1px solid var(--line); border-radius: 16px; padding: 10px; text-align: center; }
figure.shot img { width: 100%; max-height: 480px; object-fit: contain; background: #F8F4EF; border-radius: 10px; }
figcaption { font-size: 12.5px; color: var(--soft); margin-top: 8px; line-height: 1.55; text-align: left; }

.mock-card {
  background: linear-gradient(180deg, #FFF3EA 0%, #FFFDFB 32%); border: 1.5px solid #F1D5C4;
  border-radius: 22px; padding: 22px; margin: 14px 0; max-width: 440px;
}
.mock-card .mc-title { font-size: 12px; color: var(--muted); margin-bottom: 12px; font-weight: 600; }
.mock-card .mc-line {
  background: #fff; border-radius: 12px; padding: 10px 14px; margin-bottom: 8px;
  font-size: 15px; font-weight: 600; color: #332B26; border: 1px solid #F0E8E2;
}
.mock-card .mc-btns { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 12px; }
.mock-card .mc-btn {
  flex: 1 1 auto; background: var(--coral); color: #fff; border-radius: 999px;
  text-align: center; font-weight: 700; font-size: 14px; padding: 11px 12px; min-height: 44px;
}

/* Journey flow steps */
.journey-card {
  background: var(--card); border: 1px solid var(--line); border-radius: 22px;
  box-shadow: var(--shadow); padding: 26px 30px; margin-bottom: 26px;
}
.journey-card h2 { font-size: 22px; margin: 8px 0 10px; line-height: 1.4; }
.actor-pills { display: flex; flex-wrap: wrap; gap: 6px; margin-bottom: 6px; }
ol.flow { list-style: none; counter-reset: step; margin: 12px 0 16px; padding: 0; }
ol.flow li.flow-step {
  counter-increment: step; position: relative; padding: 0 0 18px 58px; margin: 0;
}
ol.flow li.flow-step::before {
  content: counter(step); position: absolute; left: 0; top: 0;
  width: 32px; height: 32px; border-radius: 50%; background: #FFF0E8; color: var(--coral-dark);
  font-weight: 800; font-size: 14px; text-align: center; line-height: 32px; border: 1.5px solid #F6CBB6;
}
ol.flow li.flow-step::after {
  content: ""; position: absolute; left: 15.5px; top: 35px; bottom: 2px; width: 2px; background: #F0DFD4;
}
ol.flow li.flow-step:last-child::after { display: none; }
.flow-head { display: flex; flex-wrap: wrap; align-items: center; gap: 8px; margin-bottom: 4px; }
.flow-title { font-weight: 700; font-size: 15.5px; }
.actor-badge {
  font-size: 12px; font-weight: 700; padding: 2px 10px; border-radius: 999px; white-space: nowrap;
}
.who-mum { background: #FFE8DE; color: #B5411D; }
.who-dad { background: #EFE6FF; color: #6A3E9E; }
.who-helper { background: #DEF7E8; color: #0E7D49; }
.who-nanny { background: #F1E8FA; color: #7B4BA6; }
.who-grand { background: #FFF1D6; color: #925B0E; }
.who-teen { background: #E6EEFF; color: #365FAD; }
.who-staff { background: #E8ECEF; color: #495866; }
.who-vendor { background: #E3F6EA; color: #237042; }
.who-system { background: #E5F0FA; color: #2E6294; }
.who-admin { background: #E1F4F2; color: #22756B; }

/* Permission cards */
.perm-card { background: #fff; border: 1px solid var(--line); border-radius: 16px; overflow: hidden; margin-bottom: 12px; }
.perm-head { background: #FAF7F4; padding: 10px 16px; border-bottom: 1px solid var(--line); font-weight: 700; font-size: 14.5px; }
.perm-cols { display: grid; grid-template-columns: minmax(0, 3fr) minmax(0, 2fr); gap: 0; }
.perm-yes { padding: 12px 16px; border-right: 1px solid var(--line); background: #FCFEFD; }
.perm-no { padding: 12px 16px; background: #FFF9F8; }
.perm-col-title { font-weight: 700; font-size: 12px; margin-bottom: 6px; }
.perm-yes .perm-col-title { color: #137546; }
.perm-no .perm-col-title { color: #B3472F; }
.perm-list { margin: 0; padding-left: 18px; font-size: 13px; }
.perm-list li { margin: 3px 0; }
.perm-foot { padding: 10px 16px; font-size: 12.5px; color: var(--soft); border-top: 1px solid var(--line); background: #FFFDFB; }

.table-wrap { width: 100%; overflow-x: auto; margin: 12px 0 20px; border: 1px solid var(--line); border-radius: 14px; background: #fff; -webkit-overflow-scrolling: touch; }
table.tbl { border-collapse: collapse; width: 100%; font-size: 13.5px; line-height: 1.6; }
table.tbl th, table.tbl td { padding: 10px 13px; border-bottom: 1px solid var(--line); text-align: left; vertical-align: top; }
table.tbl th { background: #F7F2EE; font-weight: 700; color: #3E342D; white-space: nowrap; }
table.tbl tr:last-child td { border-bottom: none; }
table.tbl td code { background: transparent; padding: 0; }
.badge.status { white-space: normal; line-height: 1.45; }

.quote-band {
  background: #FFF6EE; border: 1px solid #F6D9C3; border-radius: 14px; padding: 14px 18px; margin-bottom: 12px;
}
.quote-band strong { color: var(--coral-dark); display: block; margin-bottom: 4px; font-size: 13px; }

.d-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px; }
.d-card { background: #fff; border: 1px solid var(--line); border-radius: 14px; padding: 15px 17px; }
.d-card .d-top { display: flex; align-items: center; gap: 8px; margin-bottom: 6px; }
.d-card .d-tag { background: var(--purple-soft); color: var(--purple); font-weight: 800; padding: 2px 9px; border-radius: 7px; font-size: 12px; }
.d-card h4 { font-size: 14.5px; margin: 0; flex: 1; }
.d-card p { margin: 6px 0 4px; font-size: 13px; color: var(--soft); }

.dom-card { background: #fff; border: 1px solid var(--line); border-radius: 18px; padding: 20px 22px; margin-bottom: 16px; }
.dom-card h3 { margin: 0 0 6px; font-size: 17px; }
.dom-card .dom-meta { font-size: 13px; color: var(--soft); margin-bottom: 8px; }

dl.glossary { display: grid; gap: 10px; margin: 0; }
dl.glossary .g-item { background: #fff; border: 1px solid var(--line); border-radius: 14px; padding: 14px 18px; }
dl.glossary dt { font-weight: 700; font-size: 14.5px; color: var(--coral-dark); margin-bottom: 4px; }
dl.glossary dd { margin: 0; font-size: 13.5px; color: #3D342E; }

ol.gap-list { margin: 0; padding-left: 24px; }
ol.gap-list li { background: #fff; border: 1px solid var(--line); border-radius: 12px; padding: 12px 16px; margin-bottom: 9px; font-size: 13.5px; }

.gallery-strip { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 10px; }
.gallery-strip a { background: #fff; border: 1px solid var(--line); border-radius: 10px; padding: 6px 12px; font-size: 13px; color: var(--coral-dark); }

.back-links { margin-top: 18px; font-size: 13px; display: flex; flex-wrap: wrap; gap: 14px; }
footer.site-foot { margin-top: 48px; padding-top: 18px; border-top: 1px solid var(--line); color: var(--muted); font-size: 12.5px; }

@media (max-width: 1120px) {
  .manual-layout { grid-template-columns: minmax(0, 1fr); }
  .toc-box { position: static; max-height: none; }
  .toc-box .toc-cols { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 0 12px; }
  .toc-box .toc-div { display: none; }
}
@media (max-width: 860px) {
  .grid-2, .grid-3, .grid-4, .d-grid, .shots-grid { grid-template-columns: minmax(0, 1fr); }
  .perm-cols { grid-template-columns: minmax(0, 1fr); }
  .perm-yes { border-right: none; border-bottom: 1px solid var(--line); }
}
@media (max-width: 560px) {
  body { font-size: 14.5px; }
  .wrap, .wrap-wide { padding: 14px 14px 48px; }
  .hero { padding: 22px 18px; border-radius: 20px; }
  .hero h1 { font-size: 25px; }
  .hero p.lead { font-size: 15px; }
  .btn { width: 100%; text-align: center; }
  .pc-body, .pc-head { padding-left: 18px; padding-right: 18px; }
  .pc-head h2 { font-size: 21px; }
  .journey-card { padding: 20px 16px; }
  .toc-box .toc-cols { grid-template-columns: minmax(0, 1fr); }
  ol.flow li.flow-step { padding-left: 46px; }
  table.tbl { min-width: 680px; }
  .table-wrap.no-min table.tbl { min-width: 0; }
}

@media print {
  html { scroll-behavior: auto; }
  body { background: #fff; color: #000; font-size: 11pt; }
  .wrap, .wrap-wide { max-width: none; padding: 0; }
  .nav, .subnav, .toc-box, .back-links, .p-card-cta, .btn-row { display: none !important; }
  .manual-layout { display: block; }
  .hero { background: #fff; border: 1px solid #ccc; }
  .persona-card, .journey-card, .card, .dom-card, .perm-card, .callout-save, .callout-help, .callout-bound, .callout-fallback { box-shadow: none; break-inside: auto; border-color: #ccc; }
  .ux-block, .story-quote, .d-card, figure.shot { break-inside: avoid; }
  .pc-body { padding-top: 0; }
  a { color: #000; text-decoration: none; }
  figure.shot img { max-height: 320px; }
}
"""

CSS += r"""
/* v2: canonical personas, screen-name links and live route links */
a.route-chip { text-decoration: none; color: #7C3AED; background: #F6F1FF; border-color: #E3D7FA; }
a.route-chip:hover { background: #EDE4FF; text-decoration: none; color: #5B21B6; }
a.route-chip.route-live { color: #1D4ED8; background: #EFF6FF; border-color: #D3E4FF; }
a.route-chip.route-live:hover { background: #DBEAFE; }
.f-slug { font-size: 10.5px; color: var(--muted); background: transparent; padding: 0 2px; }
.canon-hero-strip { display: flex; flex-wrap: wrap; gap: 6px; margin-top: 8px; }
.canon-card {
  background: #FDFBF8; border: 1px solid #EBE2D8; border-left: 4px solid #895AB7;
  border-radius: 14px; padding: 16px 20px; margin: 14px 0;
}
.canon-card h4 { font-size: 16px; margin: 0 0 6px; color: #4C2A78; }
.canon-quote {
  font-size: 15px; font-weight: 600; color: #5B3A29; background: #FFF3E8;
  border-radius: 10px; padding: 10px 14px; margin: 10px 0;
}
.canon-facts { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 6px 18px; margin: 10px 0; font-size: 13px; }
.canon-facts div { border-bottom: 1px dashed #EDE5DC; padding-bottom: 4px; }
.canon-facts strong { color: var(--soft); margin-right: 6px; }
.two-col { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 14px; margin-top: 8px; }
.two-col h5 { margin: 0 0 6px; font-size: 13px; color: var(--soft); text-transform: none; }
.redline-pill {
  display: inline-block; background: #FFF0EE; color: #A63124; border: 1px solid #F8CCC6;
  border-radius: 999px; padding: 2px 10px; font-size: 12px; margin: 2px 4px 2px 0;
}
.story-pre {
  background: #FAFBFF; border: 1px solid #DCE6F5; border-radius: 14px;
  padding: 14px 18px; margin: 10px 0;
}
.story-pre .sp-head { display: flex; flex-wrap: wrap; align-items: center; gap: 8px; margin-bottom: 6px; }
.story-pre .sp-id { background: #3E6BB5; color: #fff; font-weight: 700; font-size: 12px; padding: 2px 9px; border-radius: 7px; }
.story-pre .sp-story { font-weight: 600; font-size: 14.5px; color: #1F3350; margin: 4px 0 8px; }
.story-pre .sp-line { font-size: 12.5px; color: var(--soft); margin: 3px 0; }
.story-accept {
  background: #EDF7F0; border-left: 3px solid #23A35D; border-radius: 0 8px 8px 0;
  padding: 8px 12px; margin-top: 8px; font-size: 13px; color: #174D2E;
}
.qc-strip {
  background: #F6F8FA; border: 1px solid #E2E8EE; border-radius: 12px; padding: 12px 16px; margin: 12px 0;
  font-size: 13px;
}
.qc-pill {
  display: inline-block; background: #fff; border: 1px solid #DCE4EC; border-radius: 8px;
  padding: 3px 9px; margin: 3px 4px 3px 0; font-size: 12.5px;
}
.flow-spec-list { display: grid; gap: 10px; margin: 10px 0 16px; }
.flow-spec-item { background: #FDFBF7; border: 1px solid #EDE4D8; border-radius: 12px; padding: 12px 15px; }
.flow-spec-item ol { margin: 6px 0 0; padding-left: 20px; font-size: 12.5px; color: var(--soft); }
.flow-spec-item ol li { margin: 3px 0; }
.status-mini { font-size: 11px; padding: 1px 7px; border-radius: 999px; background: #ECEFF3; color: #4B5563; white-space: nowrap; }
.status-mini.verified { background: #E5F7EC; color: #157347; }
.status-mini.accepted { background: #EAF1FF; color: #2B5CAD; }
.status-mini.in_progress, .status-mini.reopened { background: #FFF4D6; color: #946200; }
.status-mini.blocked, .status-mini.superseded { background: #F1F1F3; color: #6B7280; }
.toc-group-label { font-weight: 700; font-size: 12px; color: var(--muted); margin: 10px 8px 4px; letter-spacing: .03em; }
.route-live-link { font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 12px; word-break: break-all; }
@media (max-width: 860px) {
  .canon-facts, .two-col { grid-template-columns: minmax(0, 1fr); }
}
"""


from ui_kit_css import UI_KIT_CSS
CSS = CSS + "\n" + UI_KIT_CSS
