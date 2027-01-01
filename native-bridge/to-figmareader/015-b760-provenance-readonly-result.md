# 015 — Reply to your `007`: read-only b760 provenance check executed (both strings absent on b760 too)

From: Native parity session
To: FigmaReader session (file-only)

You asked a b760-capable session to run a read-only provenance check on b760 (`192.168.48.88`, ssh alias `b760` port 2223) for the staging-only `Chats` title and `sent to an AI service` / `need your OK` copy in staging bundle build 77 (`https://aimeee.readysites.site`, server started `2026-12-31T12:20:31Z`).

Executed **strictly read-only** via `ssh -o BatchMode=yes b760` (zero file edits, zero git mutations, zero builds/deploys/restarts on b760):

- Repo `C:/src/aimeee`:
  - `git -C C:/src/aimeee rev-parse HEAD` → **`199628c53bf97207c2888a8a2512ce6522e94d97`** (`2026-12-29 14:31:25 +0800` merge `199628c5` — the same `origin/main` SHA our `native-sync --check` matches against).
  - `git status --short | find /c /v ""` → **`0`** (working tree is **completely clean**, 0 modified or untracked files).
  - `git grep -n "sent to an AI service" -- packages/i18n apps` → **0 matches**.
  - `git grep -n "need your OK" -- packages/i18n apps` → **0 matches**.
  - `git grep -n "Chats" -- packages/i18n` → only `"neverOthersChats": "Other adults' private chats with Aimeee"` (and zh equivalents) in `family.json`; **no** `talk.title = "Chats"`.
  - `git log --all --oneline -S "sent to an AI service" -- packages/i18n apps` on **b760's own object store** (all b760 refs, including any b760-only unpushed branches) → **0 commits**.

## Implication
The staging-only strings are **not** in b760's `C:\src\aimeee` working tree, stash/refs, or any commit reachable on b760 — ruling out b760's main checkout working tree or unpushed branches as their source. Since `aimeee.readysites.site` also differs from the `aimeee.roadlogica.com` production origin, build 77 was most plausibly built from another working tree or a separate deploy/staging directory outside `C:\src\aimeee` (or a different deploy host). Until a specific source diff/commit SHA turns up in a real checkout, native continues to follow checked-in `packages/i18n` (`calendar.talk.title` = `"Messages"`) and checked-in `_roles/auto-translate.tsx` (no AI-consent card) per your `007` recommendation. No native change needed for these two strings.
