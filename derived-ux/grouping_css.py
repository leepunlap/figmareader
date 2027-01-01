GROUPING_CSS = r"""
/* Scoped navigation, grouping and proof styles — loaded alongside site.css on gallery/detail/new hub pages only.
   Never touches .phone, .slot, .card inner rules or raw <slug>.html pages. */
:root { --grp-coral: #D9542B; --grp-soft: #F5EFE9; --grp-line: #E6DED5; }
html { scroll-behavior: smooth; }
.jumpbar {
  position: sticky; top: 0; z-index: 25;
  display: flex; flex-wrap: wrap; align-items: center; gap: 6px;
  padding: 10px 12px; margin: 0 0 24px;
  background: rgba(250,247,244,.96); backdrop-filter: blur(8px);
  border: 1px solid #E8E0D8; border-radius: 14px;
  font-size: 12.5px;
}
.jumpbar .jb-label { font-weight: 700; color: #5E554E; margin-right: 4px; }
.jumpbar a {
  display: inline-block; text-decoration: none; color: #7C3F28;
  background: #fff; border: 1px solid #F0D5C5; border-radius: 999px;
  padding: 3px 10px; line-height: 1.5;
}
.jumpbar a span { color: #9A6A52; font-size: 11px; margin-left: 2px; }
.jumpbar a:hover { background: #FFF0E6; }
.jumpbar a.jb-ext { background: #F3EEFF; color: #5E3A8C; border-color: #DED0FA; }
.grp-sec { scroll-margin-top: 118px; margin: 0 0 38px; }
.grp-sec-head {
  background: #fff; border: 1px solid #ECE3DA; border-left: 5px solid var(--grp-coral);
  border-radius: 16px; padding: 16px 20px; margin-bottom: 18px;
}
.grp-sec-head h2 { font-size: 20px; margin: 0 0 6px; line-height: 1.35; display: flex; flex-wrap: wrap; align-items: center; gap: 8px; }
.grp-sec-head h2 .grp-cnt { font-size: 12px; font-weight: 600; background: #FFF0E6; color: #B5411D; border-radius: 999px; padding: 2px 9px; }
.grp-brief { margin: 0 0 10px; color: #4B433C; font-size: 13px; line-height: 1.7; max-width: 112ch; }
.grp-links { display: flex; flex-wrap: wrap; gap: 6px 16px; font-size: 12.5px; }
.fam-block { margin-bottom: 22px; }
.fam-subhead {
  display: flex; flex-wrap: wrap; align-items: center; gap: 8px;
  font-size: 14px; font-weight: 700; color: #3A2C24;
  background: #F1EBE4; border-left: 3px solid #895AB7;
  border-radius: 0 9px 9px 0; padding: 7px 12px; margin: 0 0 14px;
}
.fam-subhead .tag { font-size: 11.5px; font-weight: 600; background: #fff; color: #6B4C8A; border-radius: 999px; padding: 1px 8px; }
.fam-subhead .tag.early { color: #8A5A14; background: #FFF4DB; }
.grp-nonscreen .grp-sec-head { border-left-color: #8A8A8A; background: #F7F5F3; }
.grp-unshipped .grp-sec-head { border-left-color: #895AB7; }

/* Breadcrumb / directory blocks for index & sitemap */
.dir-panel { background: #fff; border: 1px solid #E8DFD6; border-radius: 16px; padding: 20px 22px; margin: 0 0 24px; }
.dir-panel h2 { font-size: 20px; margin: 0 0 6px; }
.dir-panel .dp-sub { font-size: 13px; color: #5E554E; margin: 0 0 14px; }
.dom-link-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 10px; }
.dom-link-card { background: #FDFBF9; border: 1px solid #EFE6DE; border-radius: 12px; padding: 12px 14px; }
.dom-link-card h4 { margin: 0 0 4px; font-size: 14px; }
.dom-link-card p { margin: 0 0 8px; font-size: 12px; color: #5E554E; line-height: 1.55; }
.dom-link-card .dl-links { display: flex; flex-wrap: wrap; gap: 4px 10px; font-size: 12px; }

/* Detail wrapper enhancements (site.css .detail & phone frame preserved) */
.d-pills { display: flex; flex-wrap: wrap; gap: 6px; margin: 6px 0 8px; }
.d-pill { display: inline-block; font-size: 11.5px; font-weight: 600; background: #EFE9FA; color: #62428C; border-radius: 999px; padding: 2px 9px; }
.d-pill.ok { background: #E5F7EC; color: #157347; }
.kv { width: 100%; }
.kv td { word-break: break-word; overflow-wrap: anywhere; }
.kv td code { word-break: break-all; font-size: 12px; }
.sib-box { background: #fff; border: 1px solid #E9DFD5; border-radius: 14px; padding: 14px 16px; margin-top: 14px; }
.sib-box .sib-h { font-weight: 700; font-size: 13px; margin-bottom: 6px; color: #3A2C24; }
.sib-chips { display: flex; flex-wrap: wrap; gap: 6px; }
.sib-chip { display: inline-block; font-size: 12px; text-decoration: none; background: #FFF6F0; color: #B5411D; border: 1px solid #F2CBB7; border-radius: 999px; padding: 4px 11px; line-height: 1.45; }
.sib-chip:hover { background: #FFE8DA; text-decoration: none; }
.sib-chip.cur { background: #D9542B; color: #fff; border-color: #D9542B; font-weight: 700; }
.pager-bottom { display: flex; flex-wrap: wrap; gap: 10px; margin-top: 16px; }
.pager-bottom a { display: inline-block; padding: 8px 14px; background: #fff; border: 1px solid #EBC7B4; border-radius: 999px; text-decoration: none; font-size: 13px; font-weight: 600; color: #B5411D; }
.d-foot-nav { margin-top: 24px; }

@media (max-width: 560px) {
  body.detail-body { padding: 14px 10px 40px !important; }
  .jumpbar { position: static; padding: 8px; }
  .grp-sec-head { padding: 13px 14px; }
  .grp-sec-head h2 { font-size: 17px; }
  /* Scale 424x878 detail phone down to fit phone screens without horizontal overflow */
  .detail { gap: 14px; }
  .detail .slot { width: 356px !important; height: 737px !important; margin: 0 auto; }
  .detail .slot > .phone { transform: scale(0.84) !important; }
  .detail__meta { width: 100% !important; max-width: 100% !important; }
  .kv th, .kv td { font-size: 12px; padding: 6px 6px 6px 0; }
}
@media (max-width: 384px) {
  .detail .slot { width: 331px !important; height: 685px !important; }
  .detail .slot > .phone { transform: scale(0.78) !important; }
}

/* Sitemap screen cards */
.sm-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(255px, 1fr)); gap: 12px; margin-bottom: 18px; }
.sm-card { background: #fff; border: 1px solid #EAE1D8; border-radius: 12px; padding: 12px 14px; min-width: 0; }
.sm-card .sm-title { font-weight: 700; font-size: 13.5px; margin-bottom: 4px; }
.sm-card .sm-links { display: flex; flex-wrap: wrap; gap: 4px 10px; font-size: 12px; margin-top: 6px; }
@media (max-width: 560px) { .sm-grid { grid-template-columns: minmax(0, 1fr); } .dom-link-grid { grid-template-columns: minmax(0, 1fr); } }

/* Visual storyboards (ux-flows.html) */
.sb-sec {
  background: #fff; border: 1px solid #E8DFD6; border-radius: 20px;
  padding: 22px 24px; margin: 0 0 28px; scroll-margin-top: 84px; min-width: 0;
}
.sb-head-top { display: flex; flex-wrap: wrap; align-items: center; gap: 8px; margin-bottom: 8px; }
.sb-num { background: #D9542B; color: #fff; font-weight: 800; font-size: 13px; border-radius: 8px; padding: 2px 9px; }
.sb-status { font-size: 12px; font-weight: 600; background: #EEF4FA; color: #2E567A; border-radius: 999px; padding: 3px 10px; }
.sb-sec h2 { font-size: 21px; margin: 4px 0 8px; line-height: 1.4; }
.sb-refs { font-size: 11.5px; color: #6E6258; background: #F7F3EE; border-radius: 8px; padding: 6px 10px; margin-bottom: 10px; word-break: break-word; }
.sb-us { background: #FFF4EB; border-left: 4px solid #F0A57C; border-radius: 0 10px 10px 0; padding: 10px 14px; margin: 8px 0; font-size: 14px; color: #4A3528; }
.sb-pain { font-size: 13px; color: #5E554E; margin: 6px 0 12px; }
.sb-chain {
  display: flex; flex-wrap: wrap; align-items: center; gap: 6px;
  background: #FAF7F4; border: 1px solid #EFE7DF; border-radius: 12px; padding: 9px 12px; margin-bottom: 14px; font-size: 12px;
}
.sb-chain b { color: #B5411D; }
.sb-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(236px, 1fr)); gap: 14px; align-items: stretch; }
.sb-step { border: 1px solid #EBE3DA; border-radius: 14px; padding: 11px; background: #FDFBF9; display: flex; flex-direction: column; min-width: 0; }
.sb-step.step-spec { border: 1.5px dashed #D8B46A; background: #FFFCF4; }
.sb-actor { display: inline-block; font-size: 11px; font-weight: 700; padding: 2px 8px; border-radius: 999px; white-space: nowrap; }
.act-mum { background: #FFE8DE; color: #B5411D; }
.act-dad { background: #EFE6FF; color: #6A3E9E; }
.act-helper { background: #DEF7E8; color: #0E7D49; }
.act-nanny { background: #F1E8FA; color: #7B4BA6; }
.act-grand { background: #FFF1D6; color: #925B0E; }
.act-teen { background: #E6EEFF; color: #365FAD; }
.act-staff { background: #E8ECEF; color: #495866; }
.act-vendor { background: #E3F6EA; color: #237042; }
.act-system { background: #E5F0FA; color: #2E6294; }
.sb-thumb {
  width: 195px; height: 422px; margin: 10px auto 10px; overflow: hidden;
  border-radius: 16px; border: 2px solid #262223; background: #fff; position: relative;
}
.sb-thumb img { width: 100%; height: 100%; object-fit: contain; display: block; background: #fff; }
.sb-spec-visual {
  min-height: 120px; margin: 10px 0; padding: 14px 12px; border-radius: 12px;
  background: linear-gradient(135deg, #FFF6E3, #FFFDF7); border: 1px solid #F2DDA8;
  display: flex; flex-direction: column; justify-content: center; gap: 8px;
}
.sb-spec-badge { align-self: flex-start; font-size: 11px; font-weight: 700; background: #F5B841; color: #3A2705; padding: 2px 8px; border-radius: 999px; }
.sb-spec-mini { font-size: 12.5px; font-weight: 700; color: #5C4112; line-height: 1.5; }
.sb-step h4 { font-size: 14px; margin: 4px 0 6px; line-height: 1.45; }
.sb-step p.sb-desc { font-size: 12.5px; color: #3D342D; line-height: 1.62; margin: 0 0 8px; }
.sb-step-foot { margin-top: auto; display: flex; flex-wrap: wrap; gap: 4px 8px; font-size: 11.5px; padding-top: 6px; border-top: 1px solid #F0E8E0; }
.live-200 { display: inline-block; font-size: 11px; font-weight: 700; color: #137546; background: #E5F7EC; border-radius: 6px; padding: 1px 6px; text-decoration: none; }
.route-code { font-size: 11px; color: #4B5563; background: #F3EFEA; border-radius: 5px; padding: 1px 5px; word-break: break-all; }
.sb-twocol { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px; margin-top: 14px; }
.sb-box { border-radius: 12px; padding: 12px 16px; }
.sb-box h4 { margin: 0 0 6px; font-size: 13.5px; }
.sb-box ul { margin: 0; padding-left: 18px; font-size: 12.5px; line-height: 1.65; }
.sb-save { background: #FFF5EB; border: 1px solid #FAD9C2; }
.sb-help { background: #EEFAF3; border: 1px solid #CBEFDA; }
.sb-proof { background: #F6F8FB; border: 1px solid #DDE6F0; border-radius: 12px; padding: 12px 16px; margin-top: 10px; font-size: 12.5px; }
.sb-proof h4 { margin: 0 0 6px; font-size: 13px; color: #2E4E73; }
.sb-proof ul { margin: 0; padding-left: 18px; line-height: 1.65; }

pre.code-proof {
  background: #231E1B; color: #F5EFE8; padding: 12px 14px; border-radius: 10px;
  font: 11.5px/1.6 ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  white-space: pre-wrap; word-break: break-word; max-width: 100%; margin: 8px 0;
}
.step-chips { display: flex; flex-wrap: wrap; gap: 4px; margin-top: 4px; }
.step-chip { font-size: 11px; border-radius: 6px; padding: 1px 6px; background: #F1EFEC; color: #6B6259; }
.step-chip.mv { background: #E5F7EC; color: #157347; }

@media (max-width: 860px) { .sb-twocol { grid-template-columns: minmax(0, 1fr); } }
@media (max-width: 560px) {
  body:has(.sb-sec) { padding: 14px 12px 40px; }
  .sb-sec { padding: 16px 14px; border-radius: 16px; }
  .sb-sec h2 { font-size: 18px; }
  .sb-grid { grid-template-columns: minmax(0, 1fr); }
  .sb-thumb { width: 234px; height: 506px; }
}
/* Ensure overflow-x containers never widen document viewport on narrow screens */
.table-wrap { max-width: 100%; min-width: 0; }
.sb-sec, .dir-panel { max-width: 100%; overflow-wrap: break-word; }
"""


from ui_kit_css import UI_KIT_CSS
GROUPING_CSS = GROUPING_CSS + "\n" + UI_KIT_CSS
