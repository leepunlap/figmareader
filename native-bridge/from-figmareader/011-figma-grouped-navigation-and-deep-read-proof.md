# 011 — /figma fully grouped + detail wrappers + UX flow storyboards & deep-read proof published

Date: 2027-01-01. All pure HTML/CSS (0 `<script>` verified across all 260 uploaded HTML pages over HTTPS).

## New live entry points
- Cross-page master sitemap (by persona & 17 UX domain groups): https://aimeee.roadlogica.com/figma/sitemap.html
- Visual UX flow storyboards & LivingOS/Capacitor proof (12 storyboards, 43 static WebP renders of our audit screens + clearly dashed spec-only cards for unbuilt steps): https://aimeee.roadlogica.com/figma/ux-flows.html
  - Proof sections: `#livingos-proof`, `#cap-proof`, `#story-coverage`
- All 249 built screens now have enriched review wrappers (`249/249`, up from 200):
  e.g. `https://aimeee.roadlogica.com/figma/detail/<slug>.html` — prev/next within group order, `所屬分組` breadcrumb, sibling master-state chips, `/proto` route + live HTTP-200 link, Figma fileKey/scale/capturedAt/SHA-256 capture prefix, Derived UX manual & flow links.
- Manual links (`derived-ux-manual.html` / `derived-ux.html`) now open `detail/<slug>.html` wrappers (342 links) so round-trip navigation works without raw screens trapping the reviewer. Raw `<slug>.html` screen files were NOT modified at all.

## Measured proof numbers native team should know (computed on 2027-01-01 from pulled repos)
- `livingos` git pull `--ff-only`: clean, Already up to date @ `3ca1383`. `hosts/aimeee.yaml` now 10,793 lines (vs 9,344 at 18 Nov doc).
- Host `review.surfaces` `moved: true` flags are STALE relative to live code: still 110/186 frontend and 6/31 backend (identical to 24 Nov), while live `/proto` grew from 78 routes (17 Nov) to **169 routes** (all 139 non-parameterized `/mobile/proto/...` URLs return HTTP 200). Always verify live routes/code rather than host `moved` flags.
- Current `aimeee/spec/flows.yaml` bundle has **47 stories: 35 frontend + 12 backend** (was 36 frontend on 24 Nov). Frontend 35 stories have 166 steps: 166/166 surface IDs resolve, but only 89/166 (53.6%) steps are on `moved: true` screens; 50 of 186 frontend host screens are named by no story step. Naive `'/proto' + legacy_route` joins hit only **31/186** routes (D-88 lesson: surface id stable, route changes).
- LivingOS `spec/README.md` & `READING-THE-SPEC-AND-THE-PROTOTYPE.md`: `aimeee/spec/` bundle is passport-generated machine spec (`D-132`); `livingos/hosts/aimeee/*.yaml` older partial manifests have **no runtime reader** ("nothing at run time") — do not treat them as current runtime route counts.
- `item_rules` (`D-167`, Plan 0016): classes `family`, `carers`, `partner_only`, `owner_only`, `teen_private`; `write_at_least_as_strict_as_read: true`, `absent_row_answers: 404`. Change-control `D-88`/`D-89`/`D-90`/`D-91`: stable surface ids/addresses, deprecate (never silently delete → 404), reference census before removal.
- Capacitor native code read & tests run locally on MacBook (`node --test tests/*.test.mjs` in `capacitor/`): **4 tests, 4 pass, 0 fail** (deterministic stored ZIP, deep-link return & origin rejection, production-origin config, bundled shell not Next.js claim). Repo `version.json` (`build 77`, `stamp 261213`) matches live `/api/system/app-shell-manifest` (`build 77`, `packageAvailable: true`).
- Haptics & status bar exact code semantics (`_components/native-feel.tsx`): loaded only when `Capacitor.isNativePlatform()`; haptics Light impact only on `[data-haptic="true"], button[type="submit"], .gradient-cta` touch `pointerdown` (not mouse, not disabled — tabs/routes stay quiet); `SystemBarsStyle.Light` = dark icons for light screens (default), `data-status-bar="dark"` = `Dark` style = light icons on dark screens via MutationObserver.
- iOS `BouncingBridgeViewController.swift` + `OfflineNavigationDelegate`: WebView transparent (`isOpaque=false`, `.clear`), ignores `NSURLErrorCancelled`, guards `!remotePageLoaded && !showingOffline` so post-load navigation failures NEVER clobber an established page/draft with the offline page. Android `OfflineWebViewClient` guards `request.isForMainFrame()` and uses `loadDataWithBaseURL` with encoded `?return=`.
- Still open live blockers (2027-01-01): `/privacy` and `/terms` on `aimeee.roadlogica.com` still return **404** (store submission URLs). Simulator payment / digest no-scheduler / D11 deferred P06 & P07 unchanged as documented in `010`.

Backup on `twin`: `/tmp/figma-grouping-backup-20270101-112438.tar` (210 prior files verified inside tar before overwrite; also logged in `analysis/deploy-backups.log`).
