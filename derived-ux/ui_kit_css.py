# -*- coding: utf-8 -*-
"""Shared design-system CSS for graphical nav, source pills, tooltips and folds.

Appended to BOTH grouping.css and derived-ux.css so all 260 HTML pages render the
same components with zero JavaScript and no external requests. All tooltips and
menus are position:absolute/fixed overlays — hovering NEVER changes page layout.
"""

UI_KIT_CSS = r"""
/* ==================== Unified graphical top navigation ==================== */
.gnav {
  position: sticky; top: 10px; z-index: 220;
  margin: 0 0 16px; padding: 0;
  font-family: -apple-system, BlinkMacSystemFont, "PingFang TC", "PingFang SC", "Noto Sans TC", sans-serif;
  font-size: 13px; line-height: 1.4; color: #2A2420;
}
.gn-bar {
  position: relative;
  display: flex; align-items: center; gap: 10px;
  background: rgba(255, 252, 249, .95);
  backdrop-filter: blur(14px); -webkit-backdrop-filter: blur(14px);
  border: 1px solid #E7DDD3; border-radius: 18px;
  padding: 7px 10px; box-shadow: 0 6px 24px rgba(70, 45, 25, .08);
}
.gn-brand {
  display: inline-flex; align-items: center; gap: 8px; flex: 0 0 auto;
  text-decoration: none !important; color: #24201D !important; font-weight: 800; font-size: 15px;
  padding: 4px 8px 4px 4px; border-radius: 12px;
}
.gn-brand-dot {
  width: 24px; height: 24px; border-radius: 50%;
  background: radial-gradient(circle at 32% 30%, #FFB38A 0%, #E0533A 55%, #B83A1B 100%);
  box-shadow: inset 0 0 0 2px rgba(255,255,255,.6); display: inline-block;
}
.gn-links { display: flex; align-items: center; flex-wrap: wrap; gap: 4px; flex: 1 1 auto; min-width: 0; }
.gn-tail { display: flex; align-items: center; gap: 6px; flex: 0 0 auto; margin-left: auto; }
.gn-btn {
  position: relative; display: inline-flex; align-items: center; gap: 6px;
  padding: 8px 11px; border-radius: 12px; border: 1px solid transparent;
  background: transparent; color: #4A4038 !important;
  font-size: 13px; font-weight: 600; line-height: 1.2; text-decoration: none !important;
  cursor: pointer; white-space: nowrap; list-style: none;
}
.gn-btn::-webkit-details-marker { display: none; }
.gn-btn:hover { background: #FFF1E8; color: #B5411D !important; border-color: #F8DCCB; text-decoration: none !important; }
.gn-btn.on, .gn-dd:focus-within > .gn-btn {
  background: linear-gradient(135deg, #E0533A, #D9542B); color: #FFFFFF !important;
  border-color: #D9542B; box-shadow: 0 3px 10px rgba(217, 84, 43, .22);
}
.gn-btn.on .gn-chev, .gn-dd:focus-within > .gn-btn .gn-chev { color: #FFFFFF; }
.gn-btn-subtle { background: #F5EFE8; border-color: #EBE1D6; color: #5A4D43 !important; }
.gn-ico { width: 17px; height: 17px; flex: 0 0 auto; display: inline-block; vertical-align: middle; }
.gn-chev { width: 13px; height: 13px; color: #9A8C80; transition: transform .16s ease; display: inline-block; }
.gn-dd:focus-within > .gn-btn .gn-chev, .gn-dd:hover > summary.gn-btn .gn-chev { transform: rotate(180deg); }
.gn-num {
  font-size: 10.5px; font-weight: 700; padding: 1px 6px; border-radius: 999px;
  background: rgba(0,0,0,.06); color: inherit;
}
.gn-btn.on .gn-num { background: rgba(255,255,255,.24); color: #fff; }
.gn-cur-tag {
  font-size: 11px; font-weight: 700; padding: 2px 7px; border-radius: 999px;
  background: #FFE9DC; color: #B5411D; max-width: 92px; overflow: hidden; text-overflow: ellipsis;
}
.gn-lbl-sm { display: none; }

.gn-dd, .gn-hover-host { position: relative; }
.gn-dd > .gn-btn { user-select: none; }
.gn-menu {
  position: absolute; top: calc(100% + 10px); left: 0; z-index: 260;
  display: none;
  width: 560px; max-width: calc(100vw - 24px);
  background: #FFFFFF; border: 1px solid #E9DFD6; border-radius: 18px;
  box-shadow: 0 22px 54px rgba(60, 38, 20, .17);
  padding: 14px; color: #2A2420;
  text-align: left; font-weight: 400;
}
.gn-menu::before { content: ""; position: absolute; top: -13px; left: 0; right: 0; height: 14px; }
.gn-dd:focus-within > .gn-menu { display: block; }
@media (hover: hover) and (min-width: 861px) {
  .gn-dd:hover > .gn-menu { display: block; }
}
.gn-right > .gn-menu { left: auto; right: 0; }

.gnm-head { display: flex; align-items: center; justify-content: space-between; gap: 10px; margin: 0 2px 10px; font-size: 12.5px; color: #6B5E54; }
.gnm-head strong { color: #2A2420; font-size: 13.5px; }
.gnm-hint { font-size: 11.5px; color: #8C7D71; margin: 10px 2px 0; padding-top: 9px; border-top: 1px solid #F1EAE3; }
.gal-menu-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px; }
.gal-m-card {
  display: block; padding: 10px 12px; border-radius: 13px; text-decoration: none !important;
  border: 1px solid #EFE6DD; background: #FDFBF9; color: #2A2420 !important;
}
.gal-m-card:hover, .gal-m-card.cur { background: #FFF4EC; border-color: #F0BFA6; text-decoration: none !important; }
.gm-top { display: flex; align-items: center; gap: 8px; margin-bottom: 3px; }
.gm-dot { width: 10px; height: 10px; border-radius: 50%; flex: 0 0 auto; }
.gm-title { font-weight: 700; font-size: 13.5px; color: #2A2420; }
.gm-full { font-size: 11.5px; color: #7B6E63; margin-bottom: 6px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.gm-stats { display: flex; flex-wrap: wrap; gap: 4px 8px; font-size: 11px; color: #5E554E; font-variant-numeric: tabular-nums; }
.gm-stats b { font-weight: 700; }
.gm-bar { height: 4px; border-radius: 99px; background: #EFE8E0; overflow: hidden; display: flex; margin-top: 7px; }
.gm-bar i { display: block; height: 100%; }

.ux-menu-lead { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; margin-bottom: 10px; }
.ux-m-lead-card {
  display: block; padding: 11px 12px; border-radius: 13px; text-decoration: none !important;
  background: linear-gradient(135deg, #FFF3EA, #FFF9F5); border: 1px solid #F5D4C2; color: #2A2420 !important;
}
.ux-m-lead-card:hover { background: #FFE8D8; text-decoration: none !important; }
.ux-m-lead-card b { display: block; font-size: 13.5px; color: #B5411D; margin-bottom: 3px; }
.ux-m-lead-card span { font-size: 11.5px; color: #6E5F54; line-height: 1.45; }
.gnm-sub { font-size: 11.5px; font-weight: 700; color: #7A6C60; margin: 6px 2px 6px; }
.p-links { display: flex; flex-wrap: wrap; gap: 5px; margin-bottom: 8px; }
.p-links a {
  display: inline-block; font-size: 11.5px; padding: 4px 9px; border-radius: 999px;
  background: #F7F3EE; color: #4B4038 !important; text-decoration: none !important; border: 1px solid #ECE3D9;
}
.p-links a:hover { background: #FFE9DC; color: #B5411D !important; border-color: #F3C8B2; }
.ux-m-foot { display: flex; flex-wrap: wrap; gap: 6px 14px; font-size: 12px; padding-top: 8px; border-top: 1px solid #F1EAE3; }
.ux-m-foot a { color: #B5411D; text-decoration: none !important; font-weight: 600; }
.ux-m-foot a:hover { text-decoration: underline !important; }

.gn-float-card {
  position: absolute; top: calc(100% + 10px); left: 0; z-index: 255;
  display: none;
  width: 310px; max-width: calc(100vw - 24px);
  background: #FFFFFF; border: 1px solid #E9DFD6; border-radius: 16px;
  box-shadow: 0 18px 44px rgba(60, 38, 20, .15); padding: 13px 15px;
  font-size: 12px; color: #4B4038;
}
.gn-float-card::before { content: ""; position: absolute; top: -11px; left: 0; right: 0; height: 12px; }
.gn-float-card strong { display: block; font-size: 13px; color: #2A2420; margin-bottom: 5px; }
.gn-float-card ul { margin: 0; padding-left: 16px; line-height: 1.75; font-size: 12px; color: #5E554E; }
@media (hover: hover) and (min-width: 861px) {
  .gn-hover-host:hover > .gn-float-card, .gn-hover-host:focus-within > .gn-float-card { display: block; }
}

.leg-row { display: flex; align-items: flex-start; gap: 9px; padding: 5px 0; font-size: 12px; line-height: 1.45; }
.leg-row-txt b { color: #2A2420; }
.leg-row-txt span { color: #6B5E54; display: block; font-size: 11.5px; }
.gn-menu-legend { width: 380px; }
.gn-status-legend { display: flex; flex-wrap: wrap; gap: 5px; margin-top: 6px; }

@media (max-width: 860px) {
  .gnav { top: 6px; }
  .gn-brand-txt { display: none; }
  .gn-brand { padding: 3px; }
  .gn-btn { padding: 7px 8px; gap: 4px; font-size: 12.5px; }
  .gn-cur-tag, .gn-num { display: none; }
  .gn-menu { width: min(540px, calc(100vw - 32px)); }
}
@media (max-width: 640px) {
  .gnav { margin: 0 0 12px; }
  .gn-bar { padding: 5px 6px; gap: 4px; border-radius: 14px; flex-wrap: nowrap; }
  .gn-links { flex-wrap: nowrap; gap: 2px; justify-content: space-between; width: 100%; }
  .gn-tail { margin-left: 0; }
  .gn-brand { display: none; }
  .gn-btn { padding: 7px 6px; font-size: 12px; gap: 3px; border-radius: 9px; }
  .gn-btn .gn-ico { width: 15px; height: 15px; }
  .gn-lbl-full { display: none; }
  .gn-lbl-sm { display: inline; }
  .gn-chev { width: 11px; height: 11px; }
  .gn-dd { position: static; }
  .gn-menu {
    top: calc(100% + 8px); left: 0 !important; right: 0 !important; width: 100% !important;
    max-height: calc(100vh - 110px); overflow-y: auto; padding: 11px;
  }
  .gal-menu-grid, .ux-menu-lead { grid-template-columns: 1fr; }
  .gn-float-card { display: none !important; }
}

/* ==================== Reasoning-source colored pills ==================== */
.sp-row { display: inline-flex; flex-wrap: wrap; align-items: center; gap: 5px; vertical-align: middle; }
.sp-lead { font-size: 11.5px; color: #7A6C60; font-weight: 600; margin-right: 2px; }
.sp {
  position: relative; display: inline-flex; align-items: center; gap: 5px;
  font-family: -apple-system, BlinkMacSystemFont, "PingFang TC", "PingFang SC", "Noto Sans TC", sans-serif;
  font-size: 11px; line-height: 1.4; font-weight: 700; letter-spacing: 0;
  padding: 2px 8px 2px 7px; border-radius: 999px; border: 1px solid transparent;
  white-space: nowrap; cursor: help; vertical-align: middle; user-select: none;
  text-decoration: none !important;
}
.sp-dot { width: 6px; height: 6px; border-radius: 50%; display: inline-block; flex: 0 0 auto; }
.sp-livingos { background: #E6F7F3; border-color: #A7E6D8; color: #0B6B5D !important; }
.sp-livingos .sp-dot { background: #0F9488; }
.sp-capacitor { background: #E9F1FE; border-color: #BFD5FA; color: #1E4FA3 !important; }
.sp-capacitor .sp-dot { background: #2F6FDE; }
.sp-figma { background: #F3EDFC; border-color: #DAC8F7; color: #6328A8 !important; }
.sp-figma .sp-dot { background: #8B46DB; }
.sp-owner { background: #FDECF0; border-color: #F7C3D0; color: #A8153D !important; }
.sp-owner .sp-dot { background: #D92D5B; }
.sp-scope { background: #FEF4DF; border-color: #F6D995; color: #92500A !important; }
.sp-scope .sp-dot { background: #D98A12; }
.sp-derived { background: #FFF0E6; border-color: #F8CBB0; color: #B53E14 !important; }
.sp-derived .sp-dot { background: #E05A2B; }
.sp:hover, .sp:focus { outline: none; box-shadow: 0 0 0 3px rgba(217, 84, 43, .14); }

.sp-pop {
  position: absolute; top: calc(100% + 8px); left: 0; z-index: 420;
  display: none;
  width: 286px; max-width: min(286px, calc(100vw - 28px));
  background: #2A2421; color: #FAF6F2; border-radius: 12px;
  padding: 10px 12px; font-size: 12px; line-height: 1.62; font-weight: 400;
  box-shadow: 0 14px 34px rgba(25, 16, 8, .28); white-space: normal; cursor: default;
  text-align: left; letter-spacing: 0;
}
.sp-pop::before { content: ""; position: absolute; top: -10px; left: 0; width: 100%; height: 12px; }
.sp:hover > .sp-pop, .sp:focus > .sp-pop, .sp:focus-within > .sp-pop { display: block; }
.sp-pop strong { color: #FFFFFF; font-weight: 700; display: block; margin-bottom: 3px; }
.sp-ev { display: block; margin-top: 6px; padding-top: 6px; border-top: 1px solid rgba(255,255,255,.16); color: #FCD2B6; font-size: 11.5px; }
.sp.sp-right .sp-pop { left: auto; right: 0; }
.uf > summary .sp { pointer-events: none; }
.uf > summary .sp-pop { display: none; }

/* ==================== Non-shifting hover tooltip (.ut) ==================== */
.ut { position: relative; display: inline-flex; align-items: center; vertical-align: middle; }
.ut-b {
  display: inline-flex; align-items: center; justify-content: center; gap: 4px;
  border-radius: 999px; cursor: help; color: #7A6C60;
}
.ut-i {
  width: 19px; height: 19px; border-radius: 50%; background: #F1EAE2; color: #8A6A52;
  font-size: 11px; font-weight: 800; display: inline-flex; align-items: center; justify-content: center;
  border: 1px solid #E5D9CE;
}
.ut:hover > .ut-b, .ut:focus-within > .ut-b, .ut:focus > .ut-b { color: #B5411D; background: #FFF0E6; }
.ut-pop {
  position: absolute; top: calc(100% + 9px); left: 0; z-index: 410;
  display: none;
  width: 320px; max-width: min(320px, calc(100vw - 28px));
  background: #FFFFFF; color: #2F2722; border: 1px solid #E7DDD3; border-radius: 14px;
  box-shadow: 0 16px 40px rgba(60, 38, 20, .17);
  padding: 11px 13px; font-size: 12.5px; line-height: 1.65; font-weight: 400;
  white-space: normal; text-align: left; cursor: default;
}
.ut-pop::before { content: ""; position: absolute; top: -11px; left: 0; width: 100%; height: 12px; }
.ut:hover > .ut-pop, .ut:focus-within > .ut-pop, .ut:focus > .ut-pop { display: block; }
.ut.right > .ut-pop { left: auto; right: 0; }
.ut-line { display: block; margin-top: 5px; color: #6B5E54; font-size: 11.5px; }
.ut-title { display: block; font-weight: 700; color: #2A2420; font-size: 13px; margin-bottom: 4px; }
.ut-block { display: block; }

/* Mobile: bottom-sheet style tooltip so it NEVER goes offscreen left/right */
@media (max-width: 640px) {
  .sp-pop, .ut-pop {
    position: fixed !important; position-anchor: auto !important; position-area: none !important;
    left: 12px !important; right: 12px !important; bottom: 14px !important; top: auto !important;
    width: auto !important; max-width: none !important; max-height: 52vh; overflow-y: auto;
    transform: translateY(8px); box-shadow: 0 -8px 40px rgba(25, 16, 8, .28); z-index: 600;
  }
  .sp-pop { background: #2A2421; }
  .sp-pop::before, .ut-pop::before { display: none; }
}

/* ==================== Collapsible <details> folds ==================== */
.uf {
  background: #FFFDFB; border: 1px solid #ECE3DA; border-radius: 12px;
  margin: 10px 0; overflow: visible;
}
.uf > summary {
  display: flex; align-items: center; justify-content: space-between; gap: 10px;
  padding: 9px 13px; cursor: pointer; list-style: none; font-size: 12.5px; font-weight: 600;
  color: #4B4038; border-radius: 12px; line-height: 1.45;
}
.uf > summary::-webkit-details-marker { display: none; }
.uf > summary:hover { background: #FFF5EE; border-radius: 12px; }
.uf[open] > summary { border-bottom: 1px solid #F1E8DF; border-radius: 12px 12px 0 0; background: #FFFBF7; }
.uf-stitle { display: inline-flex; align-items: center; flex-wrap: wrap; gap: 6px; min-width: 0; }
.uf-chev {
  width: 22px; height: 22px; border-radius: 50%; background: #F4EDE6; color: #8A6A52;
  display: inline-flex; align-items: center; justify-content: center; flex: 0 0 auto;
  font-size: 12px; transition: transform .15s ease;
}
.uf[open] > summary .uf-chev { transform: rotate(180deg); background: #FFE6D6; color: #B5411D; }
.uf-body { padding: 11px 13px; min-width: 0; }
.uf-mini { margin: 6px 0; border-radius: 10px; }
.uf-mini > summary { padding: 6px 10px; font-size: 12px; font-weight: 500; }
.uf-mini .uf-body { padding: 8px 10px; }

@media print {
  .gnav { position: static !important; box-shadow: none; }
  .gn-menu, .gn-float-card, .sp-pop, .ut-pop { display: none !important; }
  .uf > .uf-body, details.uf:not([open]) > .uf-body { display: block !important; }
  .jumpbar, .subnav, .toc-box { position: static !important; }
}

/* ==================== Page header & group header compact visuals ==================== */
section[id], .grp-sec, .sb-sec, .persona-card, .journey-card, .dom-card { scroll-margin-top: 86px; }
.jumpbar { position: static !important; box-shadow: none !important; }
.subnav { position: static !important; top: auto !important; }
.toc-box { top: 86px !important; max-height: calc(100vh - 108px) !important; }

.g-top-card {
  background: #FFFFFF; border: 1px solid #ECE3DA; border-radius: 18px;
  padding: 18px 22px 14px; margin-bottom: 16px;
}
.g-top-head { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 10px; margin-bottom: 10px; }
.g-top-head h1 { margin: 0; font-size: 23px; line-height: 1.3; color: #24201D; }
.g-top-src { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; }

.stat-strip { display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 8px; margin: 10px 0 6px; }
.stat-tile {
  position: relative; display: block; border-radius: 12px; padding: 9px 11px;
  border: 1px solid #EFE6DD; background: #FDFBF9; text-decoration: none !important; color: #2A2420 !important;
}
.stat-tile:hover { background: #FFF4EC; border-color: #F0C7B2; text-decoration: none !important; }
.stat-num { font-size: 20px; font-weight: 800; line-height: 1.15; font-variant-numeric: tabular-nums; }
.stat-lbl { font-size: 11.5px; color: #6E6156; margin-top: 2px; display: flex; align-items: center; justify-content: space-between; gap: 4px; }
.stat-tile.st-ok { background: #F2FBF6; border-color: #CBEED9; } .stat-tile.st-ok .stat-num { color: #137546; }
.stat-tile.st-drift { background: #FFF8EC; border-color: #F5DCAC; } .stat-tile.st-drift .stat-num { color: #9A6215; }
.stat-tile.st-recheck { background: #EFF6FF; border-color: #C7DCFA; } .stat-tile.st-recheck .stat-num { color: #2563EB; }
.stat-tile.st-miss { background: #F6F4F2; border-color: #E4DFD9; } .stat-tile.st-miss .stat-num { color: #6B625B; }
.stat-tile.st-built { background: #FFF3EB; border-color: #F8D3BD; } .stat-tile.st-built .stat-num { color: #B5411D; }
@media (max-width: 720px) {
  .stat-strip { grid-template-columns: repeat(3, minmax(0, 1fr)); }
  .g-top-card { padding: 14px 14px 10px; }
  .g-top-head h1 { font-size: 20px; }
}

.mini-bar {
  display: inline-flex; width: 86px; height: 6px; border-radius: 999px;
  overflow: hidden; background: #EFE8E0; vertical-align: middle; flex: 0 0 auto;
}
.mini-bar i { display: block; height: 100%; }
.mb-ok { background: #2FA86B; } .mb-drift { background: #E5A93B; } .mb-recheck { background: #5B9BF0; } .mb-miss { background: #C9C1B8; }

.jumpbar {
  display: flex; flex-wrap: wrap; align-items: center; gap: 5px;
  padding: 8px 10px; margin: 0 0 20px;
  background: rgba(255, 253, 250, .92); border: 1px solid #ECE3DA; border-radius: 14px;
}
.jumpbar .jb-label { font-size: 12px; font-weight: 700; color: #7A6C60; margin-right: 2px; display: inline-flex; align-items: center; gap: 4px; }
.jumpbar > a {
  position: relative; display: inline-flex; align-items: center; gap: 5px;
  font-size: 12px; padding: 4px 10px; border-radius: 999px; background: #FFFFFF; color: #4B4038 !important;
  border: 1px solid #ECE1D6; text-decoration: none !important; white-space: nowrap; line-height: 1.4;
}
.jumpbar > a:hover { background: #FFF1E7; border-color: #F2BFA6; color: #B5411D !important; }
.jumpbar > a span.jb-cnt { font-size: 10.5px; font-weight: 700; color: #9A6A52; background: #FAF1EB; border-radius: 99px; padding: 0 5px; }
.jumpbar > a.jb-dot-a .jb-dot { width: 7px; height: 7px; border-radius: 50%; display: inline-block; }
.jumpbar > a.jb-ext { background: #F6F1FC; color: #63338F !important; border-color: #E3D6F7; }
.grp-sec-head {
  background: #FFFFFF; border: 1px solid #ECE3DA; border-left: 4px solid var(--grp-coral, #D9542B);
  border-radius: 15px; padding: 12px 15px; margin-bottom: 14px;
}
.grp-topline { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 8px 12px; }
.grp-title-wrap { display: flex; flex-wrap: wrap; align-items: center; gap: 8px; min-width: 0; }
.grp-ico-badge {
  width: 30px; height: 30px; border-radius: 9px; display: inline-flex; align-items: center; justify-content: center;
  flex: 0 0 auto;
}
.grp-sec-head h2 { font-size: 16.5px; margin: 0; line-height: 1.35; display: flex; align-items: center; flex-wrap: wrap; gap: 6px; }
.grp-cnt { font-size: 11px; font-weight: 700; background: #FFF0E6; color: #B5411D; border-radius: 999px; padding: 1px 8px; }
.grp-act-links { display: inline-flex; flex-wrap: wrap; align-items: center; gap: 5px; }
.gal-act-btn {
  display: inline-flex; align-items: center; gap: 4px; font-size: 11.5px; font-weight: 600;
  padding: 4px 9px; border-radius: 999px; background: #FAF6F2; color: #5A4638 !important;
  border: 1px solid #ECE1D6; text-decoration: none !important; white-space: nowrap;
}
.gal-act-btn:hover { background: #FFEDE2; color: #B5411D !important; border-color: #F4C5AE; text-decoration: none !important; }
.gal-act-btn .gn-ico { width: 13px; height: 13px; }
.grp-subline { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 6px 12px; margin-top: 7px; }
.grp-brief-peek {
  font-size: 12px; color: #6B5E54; margin: 0; min-width: 0; flex: 1 1 260px;
  white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
}
.grp-brief-peek .ut { max-width: 100%; }

.fam-subhead {
  display: flex; flex-wrap: wrap; align-items: center; gap: 6px;
  font-size: 13px; font-weight: 700; color: #3A2C24;
  background: #F4EFE9; border-left: 3px solid #895AB7;
  border-radius: 0 10px 10px 0; padding: 6px 10px; margin: 0 0 12px;
}
.fam-subhead .fam-ico { color: #7B4BA6; display: inline-flex; }
.fam-subhead .tag {
  font-size: 11px; font-weight: 600; background: #fff; color: #6B4C8A; border-radius: 999px; padding: 1px 8px;
}
.fam-subhead .tag.early { color: #8A5A14; background: #FFF4DB; }

/* ==================== Detail wrapper clean layout ==================== */
.d-breadcrumb {
  display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 8px 12px;
  padding: 8px 12px; margin: -4px 0 16px; background: #FFFFFF; border: 1px solid #ECE3DA; border-radius: 12px;
  font-size: 12.5px; color: #6B5E54;
}
.d-crumbs { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; }
.d-crumbs a { color: #B5411D; text-decoration: none; font-weight: 600; }
.d-crumbs a:hover { text-decoration: underline; }
.d-crumb-sep { color: #C4B8AC; }
.d-pager { display: inline-flex; align-items: center; gap: 6px; }
.d-pager a, .d-pager span.dis {
  display: inline-flex; align-items: center; gap: 4px; padding: 5px 10px; border-radius: 999px;
  font-size: 12px; font-weight: 600; text-decoration: none; background: #FFF4EC; color: #B5411D; border: 1px solid #F3D2BF;
}
.d-pager span.dis { opacity: .45; }
body.detail-body { padding-top: 18px !important; }
.detail__meta h1 { margin-top: 0; }
.kv th { white-space: nowrap; width: 108px; color: #6B5E54; font-weight: 600; }
.kv td a { text-decoration: none; } .kv td a:hover { text-decoration: underline; }
.detail__meta .kv tr:last-child td, .detail__meta .kv tr:last-child th { border-bottom: none; }
.d-links-row { display: flex; flex-wrap: wrap; gap: 7px; margin: 12px 0 6px; }
.d-link-pill {
  display: inline-flex; align-items: center; gap: 5px; padding: 6px 12px; border-radius: 999px;
  font-size: 12.5px; font-weight: 700; text-decoration: none !important; background: #D9542B; color: #FFFFFF !important;
}
.d-link-pill.sec { background: #FFF4EC; color: #B5411D !important; border: 1px solid #F3D0BC; }
.d-link-pill:hover { filter: brightness(.96); }
.sib-box { margin-top: 12px; padding: 11px 13px; }

/* ==================== Index dashboard & sitemap cards ==================== */
.dash-tiles { display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 10px; margin: 0 0 18px; }
.dash-tile {
  position: relative; display: flex; flex-direction: column; gap: 4px;
  padding: 14px 15px; border-radius: 16px; border: 1px solid #EFE1D6; text-decoration: none !important;
  background: #FFFFFF; color: #2A2420 !important; overflow: hidden;
  box-shadow: 0 2px 10px rgba(60, 38, 20, .03); transition: box-shadow .15s ease, border-color .15s ease;
}
.dash-tile:hover { border-color: #F0BFA6; box-shadow: 0 10px 26px rgba(217, 84, 43, .12); text-decoration: none !important; }
.dt-ico { width: 34px; height: 34px; border-radius: 10px; display: flex; align-items: center; justify-content: center; margin-bottom: 4px; }
.dash-tile b { font-size: 15px; font-weight: 800; color: #2A2420; }
.dash-tile span.dt-sub { font-size: 12px; color: #7A6C60; line-height: 1.4; }
@media (max-width: 1080px) { .dash-tiles { grid-template-columns: repeat(3, minmax(0, 1fr)); } }
@media (max-width: 680px) { .dash-tiles { grid-template-columns: repeat(2, minmax(0, 1fr)); } }

.dom-link-card.dtile { position: relative; padding: 11px 13px; background: #FDFBF9; }
.dtile-top { display: flex; align-items: center; gap: 8px; margin-bottom: 6px; }
.dtile-ico { width: 26px; height: 26px; border-radius: 8px; display: inline-flex; align-items: center; justify-content: center; flex: 0 0 auto; }
.dtile-title { font-weight: 700; font-size: 13px; line-height: 1.35; flex: 1; min-width: 0; }
.dtile-title a { color: #2A2420; text-decoration: none; }
.dtile-title a:hover { color: #B5411D; }
.dtile-meta { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 6px; font-size: 11.5px; color: #7A6C60; margin-bottom: 6px; }
.dtile-links { display: flex; flex-wrap: wrap; align-items: center; gap: 4px 10px; font-size: 11.5px; }
.dtile-links a, .dl-links a { text-decoration: none !important; font-weight: 600; color: #B5411D; }
.dtile-links a:hover, .dl-links a:hover { text-decoration: underline !important; }

.persona-lens-card { padding: 12px 13px; background: #FFFFFF; border: 1px solid #EFE6DD; border-radius: 14px; }
.pl-head { display: flex; align-items: center; gap: 9px; margin-bottom: 6px; }
.pl-avatar {
  width: 32px; height: 32px; border-radius: 50%; flex: 0 0 auto;
  display: inline-flex; align-items: center; justify-content: center; font-weight: 800; font-size: 13px; color: #fff;
}
.pl-name { font-weight: 700; font-size: 13px; color: #2A2420; line-height: 1.35; }
.pl-tag { font-size: 11.5px; color: #7A6C60; margin-top: 1px; }
.pl-sub { font-size: 12px; color: #5E554E; line-height: 1.5; margin: 4px 0 7px; }
.sm-card .sm-title a { text-decoration: none; color: #2A2420; }
.sm-card .sm-title a:hover { color: #B5411D; text-decoration: underline; }
.sm-card .sm-links a { text-decoration: none; }
.sm-card .sm-links a:hover { text-decoration: underline; }
.sm-src { display: flex; flex-wrap: wrap; align-items: center; gap: 4px; margin: 5px 0 3px; }
.step-chip { cursor: help; }

/* ==================== Visual storyboards decluttered ==================== */
.sb-head-line { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 8px 12px; }
.sb-title-line { display: flex; flex-wrap: wrap; align-items: center; gap: 8px; margin: 4px 0 8px; }
.sb-sec h2 { margin: 0 !important; font-size: 19.5px; }
.sb-personas { font-size: 12px; color: #7A6C60; }
.sb-us { margin: 8px 0 10px !important; padding: 9px 13px !important; font-size: 13.5px !important; line-height: 1.65 !important; }
.sb-pain-line { font-size: 12.5px; color: #5E554E; margin: 0 0 10px; display: flex; flex-wrap: wrap; align-items: center; gap: 5px; }
.chain-chip {
  display: inline-flex; align-items: center; gap: 5px; padding: 3px 8px; border-radius: 999px;
  background: #FFFFFF; border: 1px solid #F0DCD0; color: #4B3A2F; font-size: 11.5px;
}
.chain-chip b { color: #B5411D; }
.chain-sep { color: #D8A98F; font-weight: 700; font-size: 11px; }

.sb-grid { grid-template-columns: repeat(auto-fill, minmax(208px, 1fr)); gap: 12px; align-items: stretch; }
.sb-step { position: relative; padding: 10px 10px 9px; }
.sb-step-top { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 4px; }
.sb-step .sb-thumb { width: 172px; height: 372px; margin: 9px auto 8px; border-radius: 15px; }
.sb-name-link { display: block; font-size: 12.5px; line-height: 1.4; margin-bottom: 4px; }
.sb-name-link a { text-decoration: none; } .sb-name-link a:hover { text-decoration: underline; }
.sb-step h4 { font-size: 13.5px; margin: 0 0 5px; line-height: 1.4; }
.sb-desc-box .sb-desc {
  display: -webkit-box; -webkit-line-clamp: 3; -webkit-box-orient: vertical;
  overflow: hidden; font-size: 12px !important; line-height: 1.6 !important; margin: 0 0 8px !important;
  color: #4B4038 !important;
}
.sb-desc-box { border-radius: 8px; }
.sb-step-foot { display: flex; flex-wrap: wrap; align-items: center; gap: 4px 8px; font-size: 11px; padding-top: 6px; }
.sb-folds-row { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 9px; margin-top: 12px; }
.sb-folds-row > .uf { margin: 0; }
.sb-folds-row .uf-body { font-size: 12.5px; }
.sb-folds-row ul { margin: 0; padding-left: 17px; line-height: 1.7; }
.sb-folds-row .uf > summary { font-size: 12px; padding: 8px 10px; flex-wrap: wrap; }
@media (max-width: 980px) { .sb-folds-row { grid-template-columns: minmax(0, 1fr); } }
@media (max-width: 560px) {
  .sb-thumb, .sb-step .sb-thumb { width: 205px; height: 443px; }
  }

.code-fold { margin: 8px 0; }
.code-fold .uf-body { padding: 8px; }
.code-fold pre.code-proof { margin: 0; }

/* Manual persona / journey / hero polish */
.pc-src-row { margin-top: 8px; }
.en-fold { background: #FAF8F5; }
.en-fold .en-summary { margin: 0 !important; border: none !important; background: transparent !important; padding: 0 !important; }
.canon-fold > summary { background: #F6F1FC; color: #5A3478; }
.canon-fold[open] > summary { background: #EFE7FB; }
.pc-head .tagline-box { margin-top: 8px; }
.ux-src-row { margin: 6px 0 2px; }
.leak-src { margin: 4px 0 6px; }
.dom-src { margin-left: 6px; }
.section-pills { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; margin: -4px 0 12px; }
.source-guide-bar {
  display: flex; flex-wrap: wrap; align-items: center; gap: 6px 8px;
  background: #FFFFFF; border: 1px solid #ECE3DA; border-radius: 14px;
  padding: 10px 14px; margin: 0 0 16px; font-size: 12px; color: #6B5E54;
}
:target { outline-offset: 4px; }
.persona-card:target, .journey-card:target { box-shadow: 0 0 0 3px rgba(217, 84, 43, .35); }

/* Legend status chips rendered identically with or without site.css */
.gn-status-legend .chip { display: inline-block; padding: 1px 8px; border-radius: 9px; font-size: 11px; font-weight: 600; color: #fff; line-height: 1.5; }
.gn-status-legend .chip--verified { background: #1E9E5A; }
.gn-status-legend .chip--drift { background: #D98A12; }
.gn-status-legend .chip--pending { background: #3B7BE0; }
.gn-status-legend .chip--missing { background: #8A8178; }
.jumpbar > a .jb-t { max-width: 12em; overflow: hidden; text-overflow: ellipsis; display: inline-block; vertical-align: bottom; }


/* Storyboard wireframe phone placeholder matches real thumbnail size exactly */
.sb-spec-visual {
  width: 172px; height: 372px; margin: 9px auto 8px; padding: 14px 11px;
  border: 2px dashed #D8B46A; border-radius: 15px;
  background: linear-gradient(180deg, #FFF7E6 0%, #FFFDF7 100%);
  display: flex; flex-direction: column; align-items: center; gap: 10px; text-align: center;
  position: relative;
}
.sb-spec-visual .sb-spec-badge { align-self: center; font-size: 10.5px; line-height: 1.35; padding: 4px 8px; border-radius: 10px; }
.sb-spec-num { font-size: 26px; font-weight: 800; color: #D8A24A; line-height: 1.1; margin-top: 4px; }
.sb-wire { width: 100%; display: flex; flex-direction: column; gap: 10px; margin-top: 6px; padding: 0 3px; }
.sb-wire i { display: block; height: 28px; border-radius: 8px; background: rgba(216, 180, 106, .18); }
.sb-wire i:first-child { height: 56px; background: rgba(216, 180, 106, .24); }
.sb-spec-mini-lbl { font-size: 11px; color: #9A7426; font-weight: 600; }
.sb-desc-box.ut > .ut-pop { text-align: left; }


.table-scroll { max-width: 100%; overflow-x: auto; -webkit-overflow-scrolling: touch; }
@media (max-width: 860px) {
  body:not(.detail-body) { padding-left: 12px !important; padding-right: 12px !important; }
}


/* Deterministic plain-CSS popover placement — never anchored to experimental CSS anchor API */
.sp-row { position: relative; }
.sp-row > .sp { position: static; }
.sp-row .sp-pop { left: 0; right: auto; top: calc(100% + 8px); width: 286px; max-width: min(286px, calc(100vw - 32px)); }
.g-top-src .sp-row .sp-pop { left: auto; right: 0; }
.sp.sp-right .sp-pop { left: auto; right: 0; }
.sb-step .sp-row .sp-pop { left: auto; right: 0; width: 236px; }

.grp-sec-head { position: relative; }
.fam-subhead { position: relative; }
.dtile, .sm-card { position: relative; }
.sb-step { position: relative; }

.grp-sec-head .ut, .fam-subhead .ut, .dtile .ut, .sm-card .ut { position: static; }
.grp-sec-head .ut-pop { left: 14px; right: auto; width: min(540px, calc(100% - 28px)); top: calc(100% + 6px); }
.fam-subhead .ut-pop { left: 10px; right: auto; width: min(460px, calc(100% - 20px)); top: calc(100% - 2px); }
.dtile .ut-pop, .sm-card .ut-pop { left: 8px; right: 8px; width: auto; top: calc(100% + 6px); }
.sb-step .ut-block { position: static; }
.sb-step .sb-desc-box > .ut-pop { left: 10px; right: 10px; width: auto; top: auto; bottom: 44px; max-height: 235px; overflow-y: auto; }

@media (max-width: 640px) {
  .sp-row .sp-pop, .grp-sec-head .ut-pop, .fam-subhead .ut-pop, .dtile .ut-pop, .sm-card .ut-pop, .sb-step .sb-desc-box > .ut-pop {
    position: fixed !important;
    left: 12px !important; right: 12px !important; bottom: 14px !important; top: auto !important;
    width: auto !important; max-width: none !important; max-height: 52vh; overflow-y: auto;
  }
}


/* Final targeted container-docked tooltip & mobile containment rules */
.g-top-head .sp-row .sp-pop, .grp-topline > .sp-row .sp-pop { left: auto; right: 0; }
.sm-card .sp-row, .sb-step .sp-row { position: static; }
.sm-card .sp-row .sp-pop { left: 8px; right: 8px; width: auto; top: calc(100% + 6px); }
.sb-step .sp-row .sp-pop { left: 8px; right: 8px; width: auto; top: auto; bottom: 42px; max-height: 200px; overflow-y: auto; }
.ux-block { position: relative; }
.ux-block .ux-src-row .sp-pop { left: 0; right: auto; width: min(300px, calc(100vw - 32px)); top: calc(100% + 6px); }
.fam-subhead .ut-pop { top: calc(100% + 4px); }

@media (max-width: 640px) {
  /* Mobile nav menus pinned to viewport margins so they always stay onscreen */
  .gn-menu {
    position: fixed !important; left: 10px !important; right: 10px !important;
    top: 68px !important; width: auto !important; max-height: calc(100vh - 96px) !important; overflow-y: auto;
  }
  /* Stack gallery phone cards cleanly one per row centered on phone screens */
  body:not(.detail-body) main .grid { flex-direction: column; align-items: center; gap: 22px; }
  body:not(.detail-body) main .grid > .card { width: auto; max-width: 100%; margin: 0; }
}
@media (max-width: 560px) {
  body.detail-body .detail .slot { width: 340px !important; height: 703px !important; margin: 0 auto !important; }
  body.detail-body .detail .slot > .phone { transform: scale(0.8) !important; transform-origin: top left !important; }
}
@media (max-width: 384px) {
  body.detail-body .detail .slot { width: 300px !important; height: 621px !important; }
  body.detail-body .detail .slot > .phone { transform: scale(0.708) !important; transform-origin: top left !important; }
}


.step-chip, .sb-spec-badge { white-space: nowrap; flex-shrink: 0; }
@media (max-width: 640px) {
  .gn-bar { display: grid; grid-template-columns: repeat(6, minmax(0, 1fr)); gap: 2px; padding: 5px 4px; }
  .gn-links, .gn-tail { display: contents; }
  .gn-dd, .gn-hover-host { min-width: 0; position: static; }
  .gn-btn { width: 100%; justify-content: center; padding: 7px 2px; font-size: 11.5px; gap: 3px; border-radius: 9px; }
  .gn-btn .gn-ico { width: 14px; height: 14px; }
  .gn-btn .gn-chev { display: none; }
}


/* Full-width layout across all pages */
.wrap, .wrap-wide { max-width: none !important; width: 100% !important; margin-left: 0 !important; margin-right: 0 !important; padding-left: 22px !important; padding-right: 22px !important; }
body:not(.detail-body) { padding-left: 20px !important; padding-right: 20px !important; }
body.detail-body { padding: 14px 20px 48px !important; }
.detail { width: 100% !important; max-width: none !important; }
.detail__meta { flex: 1 1 520px !important; max-width: none !important; width: auto !important; }
.note, .sub, .sec-sub, .grp-brief, .dp-sub { max-width: none !important; }
.manual-layout { width: 100% !important; }

/* Two-line bilingual top nav buttons */
.gn-btn { flex-direction: column; align-items: center; justify-content: center; gap: 2px; padding: 5px 12px; line-height: 1.15; }
.gn-l1 { display: inline-flex; align-items: center; justify-content: center; gap: 5px; }
.gn-en { font-size: 9.5px; font-weight: 600; color: #9A8C80; letter-spacing: .01em; line-height: 1.1; }
.gn-btn.on .gn-en { color: rgba(255,255,255,.88); }
.gn-btn:hover .gn-en { color: #B5411D; }
.gn-btn.on:hover .gn-en { color: #FFFFFF; }
.sp-en-b { display: block; margin-top: 7px; padding-top: 6px; border-top: 1px solid rgba(255,255,255,.15); color: #E8DFD6; font-size: 11.5px; line-height: 1.5; }
.leg-en { display: block; font-size: 10.5px !important; color: #93857A !important; margin-top: 1px; }
.gn-menu-legend { width: 410px; }
.grp-en-sub { font-size: 11px; font-weight: 500; color: #8A7E73; line-height: 1.3; }
.g-en-sub { font-size: 13px; font-weight: 500; color: #7A6C60; margin: 2px 0 0; }
.en-inline { font-size: 15px; font-weight: 600; color: #7A6C60; margin-left: 6px; }
.kv th { width: auto !important; min-width: 128px; }

/* Sitemap thumbnail grid + view toggle */
.sm-grid { grid-template-columns: repeat(auto-fill, minmax(204px, 1fr)) !important; gap: 14px !important; }
.sm-card { padding: 10px 11px; display: flex; flex-direction: column; min-width: 0; }
.sm-thumb {
  display: block; width: 100%; aspect-ratio: 168 / 364;
  border-radius: 12px; overflow: hidden; background: #FAF7F4;
  border: 1px solid #ECE3DA; margin-bottom: 7px; position: relative;
}
.sm-thumb img { width: 100%; height: 100%; object-fit: cover; object-position: top center; display: block; transition: transform .2s ease; }
.sm-thumb:hover img { transform: scale(1.035); }
.sm-en { font-size: 11.5px; color: #6B5E54; line-height: 1.4; margin: 2px 0 4px; font-weight: 500; }
.smv-in { position: fixed; left: -9999px; top: 0; width: 1px; height: 1px; opacity: 0; }
.sm-view-bar {
  display: flex; flex-wrap: wrap; align-items: center; gap: 8px; margin: 0 0 16px;
  padding: 9px 12px; background: #FFFFFF; border: 1px solid #ECE3DA; border-radius: 12px; font-size: 12.5px; color: #5E554E;
}
.sm-view-bar label {
  cursor: pointer; padding: 5px 13px; border-radius: 999px; font-weight: 600; font-size: 12px;
  background: #F7F3EE; color: #5E554E; border: 1px solid #EAE0D5; user-select: none;
}
.sm-view-bar label:hover { background: #FFF0E6; color: #B5411D; }
#smview-thumbs:checked ~ .sm-view-body label[for="smview-thumbs"],
#smview-list:checked ~ .sm-view-body label[for="smview-list"] {
  background: #D9542B; color: #FFFFFF; border-color: #D9542B;
}
#smview-list:checked ~ .sm-view-body .sm-thumb { display: none; }
#smview-list:checked ~ .sm-view-body .sm-grid { grid-template-columns: repeat(auto-fill, minmax(320px, 1fr)) !important; gap: 9px !important; }
#smview-list:checked ~ .sm-view-body .sm-card { padding: 9px 12px; }

@media (max-width: 640px) {
  body:not(.detail-body) { padding-left: 10px !important; padding-right: 10px !important; }
  body.detail-body { padding: 12px 8px 40px !important; }
  .wrap, .wrap-wide { padding-left: 12px !important; padding-right: 12px !important; }
  .gn-btn { flex-direction: column; padding: 4px 2px; gap: 2px; }
  .gn-l1 { gap: 3px; }
  .gn-en { font-size: 8.5px; color: #8F8175; }
  .gn-menu { top: 82px !important; }
  .sm-grid { grid-template-columns: repeat(2, minmax(0, 1fr)) !important; gap: 10px !important; }
  #smview-list:checked ~ .sm-view-body .sm-grid { grid-template-columns: minmax(0, 1fr) !important; }
  .sg-hint { margin-left: 0 !important; }
}


.dtile-en { display: block; font-size: 10.5px; font-weight: 500; color: #8A7E73; margin-top: 2px; }
.grp-brief-en { flex: 0 0 100%; font-size: 11.5px; color: #8A7E73; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; line-height: 1.5; }
.d-en-sub { font-size: 14px; font-weight: 600; color: #7A6C60; margin: 2px 0 8px; line-height: 1.4; }

/* ==================== Persistent language switcher ==================== */
html { scroll-padding-top: 155px; }
html:not(.js-on) .gn-langbar { display: none; }
.gn-langbar {
  display: flex; align-items: center; justify-content: flex-end; gap: 8px;
  margin: 0 0 6px; padding: 4px 12px; font-size: 11.5px; line-height: 1.3; color: #6E6258;
  background: rgba(255, 252, 249, .96);
  backdrop-filter: blur(14px); -webkit-backdrop-filter: blur(14px);
  border: 1px solid #E7DDD3; border-radius: 14px;
  box-shadow: 0 4px 14px rgba(70, 45, 25, .05);
}
.gn-lang-cap { display: inline-flex; align-items: center; gap: 5px; font-weight: 700; color: #6E6258; white-space: nowrap; }
.gn-lang-cap svg { width: 14px; height: 14px; display: inline-block; }
.gn-lang-seg {
  display: inline-flex; align-items: center; gap: 2px;
  background: #F5EFE8; border: 1px solid #E4D9CE; border-radius: 999px; padding: 2px;
}
.gn-lang-btn {
  appearance: none; -webkit-appearance: none; border: 0; background: transparent; cursor: pointer;
  font-family: inherit; font-size: 11.5px; font-weight: 700; color: #5C5046;
  padding: 3px 11px; border-radius: 999px; line-height: 1.3; white-space: nowrap;
}
.gn-lang-btn:hover { background: #FFE9DC; color: #B5411D; }
.gn-lang-btn[aria-pressed="true"] { background: linear-gradient(135deg, #E0533A, #D9542B); color: #FFFFFF; box-shadow: 0 2px 6px rgba(217, 84, 43, .25); }
.gn-lang-status { color: #8C7D71; font-size: 11px; margin-right: 2px; white-space: nowrap; }

html[data-lang="zh"] .vs-visual-en,
html[data-lang="zh"] .vs-en-sub,
html[data-lang="zh"] .vs-en-p,
html[data-lang="zh"] .vs-vo-en,
html[data-lang="zh"] .vs-dlg-en,
html[data-lang="zh"] .vs-cap-en,
html[data-lang="zh"] .vs-hook p[lang="en"],
html[data-lang="zh"] .grp-brief-en,
html[data-lang="zh"] .d-en-sub,
html[data-lang="zh"] .sm-en,
html[data-lang="zh"] .sp-en-b,
html[data-lang="zh"] .lang-en-only,
html[data-lang="zh"] .gn-en { display: none !important; }

html[data-lang="en"] .lang-zh-only,
html[data-lang="en"] .vs-visual,
html[data-lang="en"] .vs-cap-zh,
html[data-lang="en"] .grp-brief-peek,
html[data-lang="en"] .gn-zh-lbl { display: none !important; }

html[data-lang="zh"] .vs-caps, html[data-lang="en"] .vs-caps { grid-template-columns: minmax(0, 1fr) !important; }
html[data-lang="zh"] .gn-btn, html[data-lang="en"] .gn-btn { justify-content: center; }

@media (min-width: 641px) {
  html[data-lang="zh"] .gn-btn, html[data-lang="en"] .gn-btn { flex-direction: row; align-items: center; gap: 6px; }
  html[data-lang="en"] .gn-btn .gn-en { font-size: 12.5px; color: inherit; }
  html[data-lang="en"] .gn-btn:hover .gn-en { color: #B5411D; }
  html[data-lang="en"] .gn-btn.on .gn-en, html[data-lang="en"] .gn-btn.on:hover .gn-en { color: #FFFFFF; }
}
@media (max-width: 640px) {
  .gn-langbar { justify-content: space-between; margin: 0 0 5px; padding: 3px 8px; }
  .gn-lang-status { display: none; }
  .gn-menu { top: calc(100% + 8px) !important; }
  html[data-lang="en"] .gn-btn .gn-en { font-size: 9.5px; color: #5E534A; white-space: nowrap; }
  html[data-lang="en"] .gn-btn.on .gn-en { color: #FFFFFF; }
}
html[data-lang="en"] .gn-btn .gn-num, html[data-lang="en"] .gn-cur-tag { display: none; }
html[data-lang="en"] .vs-en-sub { font-size: 12.5px; color: #33261E; margin-top: 0; }
html[data-lang="en"] .vs-vo-en { font-size: 12.5px; color: #33261E; margin-top: 0; line-height: 1.7; }
html[data-lang="en"] .vs-dlg-en { font-size: 12.5px; color: #33261E; }
html[data-lang="en"] .vs-scope .vs-en-p { margin-top: 4px; font-size: 12.5px; color: #5C4313; }
html[data-lang="en"] .grp-brief-en { white-space: normal; font-size: 12.5px; color: #5C5046; margin-top: 2px; }
html[data-lang="en"] .d-en-sub { font-size: 17px; color: #3A3028; margin: 2px 0 10px; }
html[data-lang="en"] .grp-en-sub { font-size: 12px; color: #5C5046; }

/* Whole-site bilingual mirror blocks (added by bilingual_pass.py) */
.bi-en { display: block; margin-top: 3px; color: #6E6258; font-size: 0.92em; line-height: 1.55; font-weight: 400; }
.bi-en-in { display: inline; color: inherit; opacity: .84; font-size: .94em; font-weight: inherit; }
.bi-sep { color: #A8988A; font-weight: 400; }
.bi-en a, .bi-en-in a { text-decoration: underline; }
html[data-lang="en"] .bi-en { color: inherit; font-size: inherit; line-height: inherit; font-weight: inherit; margin-top: 0; }
html[data-lang="en"] .bi-en-in { font-size: inherit; opacity: 1; }
html[data-lang="en"] .bi-sep { display: none !important; }
h1 > .bi-en, h2 > .bi-en, h3 > .bi-en, h4 > .bi-en, h5 > .bi-en { font-size: .78em; font-weight: 600; color: #7A6C60; margin-top: 2px; }
html[data-lang="en"] h1 > .bi-en, html[data-lang="en"] h2 > .bi-en, html[data-lang="en"] h3 > .bi-en, html[data-lang="en"] h4 > .bi-en, html[data-lang="en"] h5 > .bi-en { font-size: inherit; font-weight: inherit; color: inherit; margin-top: 0; }
th > .bi-en { font-weight: 400; font-size: .88em; }
p.name-en { margin: -2px 0 4px; font-size: 11px; line-height: 1.35; color: #8A7E73; }
html[data-lang="en"] p.name-en { font-size: 11.5px; color: #4B3E35; font-weight: 600; }
.pl-en-sub { font-size: 10.5px; color: #8C7E72; margin-top: 1px; }
@media (max-width: 1020px) { .gn-en { font-size: 9px; } }

/* Bilingual mirror word wrapping and flex/grid safety */
.bi-en, .bi-en-in { overflow-wrap: break-word; word-break: normal; white-space: normal !important; }
.bi-en { flex: 1 1 100%; min-width: 0 !important; max-width: 100% !important; }
.bi-en-in { min-width: 0; max-width: 100%; }
.bi-en .badge, .bi-en-in .badge, .bi-en .chip, .bi-en-in .chip { white-space: normal !important; max-width: 100%; }
.bi-en .actor-badge, .bi-en-in .actor-badge { display: inline-flex !important; margin: 2px 4px 2px 0 !important; max-width: 100%; }
.bi-en .badge.status, .bi-en-in .badge.status { display: inline-block; margin: 2px 4px 2px 0; }
"""
