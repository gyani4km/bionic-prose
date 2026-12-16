# HANDOFF: bionic-prose (v2)

Start any new agent with: **"Read HANDOFF.md, then continue with the Open items."** Also read `AGENTS.md` and `CLAUDE.md`.

## Goal

Make the Bold + Caps Hybrid kit the most correct, best-proven and best-packaged version of this idea, modeled on the polish and reach of `ayghri/i-have-adhd` (skill + rules + before/after + pre-send check + plugin manifests + evals + tests). Owner: `gyani4km`. License: MIT (decided). Name: **bionic-prose** (decided: "Bionic Reading" is a live US trademark, reg. 5557651, so the project moved away from it).

## State (2026-12-16)

- Public repo `gyani4km/bionic-reading` still has the OLD v1 on `main` (Pages live). All v2 work is on local branch `v2`, **not pushed, repo not renamed**. Gate 4 (user approval before anything public changes) is pending.
- Local clone: the folder you cloned into. Plan and gates: `projects/01-bionic-reading-v2/PLAN.md` in the workspace. Scratch/sample copy: `...\sample\`.
- `~/.claude` has the OLD v1 skill and "Bionic Reading" output style installed (user approved earlier). The new v2 install into `~/.claude` has not been done.
- `python tests/run_all.py` prints ALL PASSED (Python engine 22/22, web page engine 22/22, hook 7/7, docs 8/8, eval scorer self-test).

## What v2 contains

| Path | Purpose |
| :--- | :--- |
| `bionic.py` | Engine: `convert`, `audit`, `stats`, `--check`, `--light`. UTF-8/CRLF safe. HTML, file names, flags, table headers, multi-line bold handled. Idempotent. |
| `index.html` | Offline page, same engine in JS, Full/Light, theme, file drop, download. |
| `spec/cases.json` | Golden cases both engines must pass. |
| `tests/` | `run_all.py`, `test_cases.py`, `test_html.js`, `test_hook.py`, `test_docs.py`. |
| `hooks/bionic_stop_hook.py` | Opt-in Stop hook: loop guard, `bionic off` aware, never traps a session. |
| `skills/bionic-prose/SKILL.md`, `.claude/output-styles/bionic-prose.md` | Rules, persistence, counting traps, cheat sheet, pre-send check. |
| `install.sh` | Skill + style + CLI; `--hook` copies hook files and PRINTS the settings snippet, never edits settings. |
| `.claude-plugin/` | `plugin.json`, `marketplace.json`, `icon.png`. Passes `claude plugin validate` (warnings only). |
| `evals/` | 30 prompts, `run.py` (calls the model, needs `--yes`), `score.py`. |
| `docs/launch.md` | Drafts only, with `[ ]` placeholders for measured numbers. |

## Bugs the tests found (all fixed)

Windows crash on emoji; HTML tags/entities formatted; web page differed from CLI on 3 cases; double formatting of already formatted text (`**BI****ON**ic`, `**I**'**V**e`); bold spanning lines formatted inside; wrong fix hints (`**T**He`); my own hand-counting slips in docs (`**PRO**se`, `**AN**swers`, `**T**oday`). Lesson: never hand-write formatted examples.

## Open items

1. **Gate 4:** show the user the v2 diff, get approval, then: rename the GitHub repo to `bionic-prose` (GitHub redirects the old URL), push `v2` and merge to `main`, check Pages at `https://gyani4km.github.io/bionic-prose/`. Use BrowserOS neo (signed in as `gyani4km`; `gh` is not installed).
2. **Real eval run** needs the user to run `claude auth login` first (the CLI session expired: "OAuth session expired"). Start small: `python evals/run.py --limit 3 --setups none,style --yes`, show the number, then more. Fill the `[ ]` placeholders in `docs/launch.md` and consider a results table in the README.
3. **Live hook behavior is unproven.** A Stop hook probably fires after the reply is shown, so the user sees the wrong reply, then the corrected one. Prove it with a real `claude -p` run (`--output-format stream-json --verbose`) in a temp project whose `.claude/settings.json` registers the hook; do not touch the user's real settings.
4. Test the plugin install end to end (`/plugin install bionic-prose --marketplace gyani4km/bionic-prose`) after the repo is renamed; then drop the "not yet tested" note in the README.
5. Cursor, Windsurf, ChatGPT: untested, labeled as such. Test or leave labeled.
6. Reinstall v2 into `~/.claude` (`./install.sh`) after Gate 4, with the user's OK, and remove the old v1 files (`skills/bionic-reading`, `output-styles/bionic-reading.md`).
7. Optional: bookmarklet, translations, social preview image, release tag.

## Known limits

Link labels are not formatted; italic inside bold is not handled; `python3` on this Windows machine is a Store stub (use `python`); `gh` not installed; the user's CLAUDE.md job-hunt section is unrelated to this project.

## Decisions log

Name: rename to `bionic-prose`. Hook: build opt-in, never edit settings without a separate yes. Eval: small real run first. License: keep MIT. "ultracode": unknown feature, not needed.
