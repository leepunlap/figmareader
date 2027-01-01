# 009 — Derived UX manual & /figma pages published (for native reference too)

Date: 2027-01-01

Published (pure static HTML + CSS, 0 `<script>`, verified over HTTPS with SHA-256 and HTTP 200 on all internal links):

- **Derived UX map / overview hub**: https://aimeee.roadlogica.com/figma/derived-ux.html
- **Full derived UX user manual (HTML)**: https://aimeee.roadlogica.com/figma/derived-ux-manual.html
- **Markdown source**: https://aimeee.roadlogica.com/figma/derived-ux-manual.md (workspace `/Users/blee/src/FigmaReader/DERIVED-UX-MANUAL.md`, generator `derived-ux/build.py` + `content_*.py` modules)

## Why this matters for native Compose / SwiftUI parity

The manual consolidates verified facts you can bind directly into native shells & navigation (no hardcoded positions):

1. **Role modes & shells (`_roles/model.ts` + role `_tabs` / `ModeShell`)**:
   - 7 `RoleMode`s: `family`, `helper`, `nanny`, `grandparent`, `driver`, `teen`, `staff`. `admin` and `co_parent` memberships both map to `mode: 'family'`.
   - Only `helper` has bottom tabs (4 × 80pt): `Today`→`/proto/helper`, `Log`→`/proto/helper/log`, `Family`→`/proto/helper/family`, `Leave`→`/proto/helper/leave`; page heading `My schedule`, English default UI.
   - `nanny` (0 tabs, `Nanny today`, `ReadAloudButton` = 44×44 `softPurple` `#E8D9FF` icon-only disc with aria-label), `grandparent` (0 tabs, large type, 3 answer buttons `seen/question/decline`, `/proto/grandparent/chat` own private AI), `driver` (0 tabs, only assigned pick-ups + `已接／已到`), `teen` (0 tabs, `TEEN_MIN_AGE = 12`, JUPAS + `/proto/schools` + `/proto/resources` exemptions), `staff` (0 tabs, `mayWorkDesk` grants `/proto/staff` by `orgStaffRoles.activeNow` or `adminRoles` — km185 same phone as mother).
   - Multi-family accounts (O-89): switching active family switches `membership`, `mode` and home screen together. Carers are never sent into the parent onboarding questionnaire (`landingAfterSignIn`).

2. **Verbatim permission matrix (`ROLE_LINES` + `family.roleSees.lines` zh-HK strings)** is reproduced verbatim in the manual, including:
   - `carerPrivacy`: family does NOT see helper/nanny/driver online time, open time or reply speed — "我哋根本唔會記錄呢啲".
   - `teenNote`: teen data private by default, shared item-by-item and parent-by-parent (`/proto/teen/sharing`).
   - `neverOthersChats` / `neverOthersCalendars` apply to EVERY adult including `admin` and `co_parent`; `mum-log` returns caller's own rows only.
   - Invite-time per-line unticks → `withheldPermissions` stored on server; member page section toggles managed ONLY by family owner (`canEditVisibility`); role changes locked for self / familyAdmin / teen (`ASSIGNABLE_ROLES` excludes admin & teen); contract date `accessFrom`/`accessUntil` cleared warning when leaving time-limited roles (`helper`, `confinement_nanny`).

3. **Owner decisions D1–D11 (`All A`)** and policy overrides (PO-010, PO-020, PO-025, PO-029, PO-030 Rrule payload gap, PO-036 translucent scrim over live host not `#B8B6BB` grey block, PO-037, PO-040, PO-042 2-card AI tools hub, PO-043 `central_western` + `central_and_western` 116-org compatibility, PO-044 conditional outcomes badge) are all cross-referenced by route and existing `/figma/<slug>.html` review pages.

4. **Honest scope boundaries**: D11 defers P06 lochia detail tracking & P07 breastmilk cold-storage mL inventory; 111 `/proto` routes have no Figma artboard (Capacitor code is spec); Figma SSVIP quota-exhausted frame yields to unlimited SSVIP entitlement rule.
