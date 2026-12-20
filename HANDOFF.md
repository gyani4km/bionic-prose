# HANDOFF: bionic-prose (v2)

Start any new agent with: **"Read HANDOFF.md, then continue with the Open items."** Also read `AGENTS.md` and `CLAUDE.md`.

## Goal

Make the Bold + Caps Hybrid kit the most correct, best-proven and best-packaged version of this idea, modeled on the polish and reach of `ayghri/i-have-adhd` (skill + rules + before/after + pre-send check + plugin manifests + evals + tests). Owner: `gyani4km`. License: MIT (decided). Name: **bionic-prose** (decided: "Bionic Reading" is a live US trademark, reg. 5557651, so the project moved away from it).

## State (2026-12-16, after Gate 4)

- Repo renamed to `gyani4km/bionic-prose` (old URL redirects). v2 is merged to `main` and pushed (commit `e0f6dbb`). Pages live at https://gyani4km.github.io/bionic-prose/ (old `/bionic-reading/` Pages URL now 404s).
- Verified after push: raw `install.sh` and `bionic.py` return 200; `curl | bash` into a temp `CLAUDE_HOME` installs files identical to the repo; Pages title is the new one.
- v2 installed into the real `~/.claude` (2026-12-16, user approved); old v1 files removed. `settings.json` untouched.
- Stop hook crash with a missing transcript fixed in `fc0b14e` (2026-12-17).
- 2026-12-20: marketplace install tested end to end in a temp config dir (`/plugin marketplace add gyani4km/bionic-prose`, then `/plugin install bionic-prose@bionic-prose`): installs, 1 skill, about 68 always-on tokens, no hook bundled. The old README line `/plugin install bionic-prose --marketplace ...` was wrong syntax and is fixed.
- 2026-12-20: live hook test (`claude -p`, temp project, hook via `--settings`, no style): first reply plain, hook blocked it (72 problems), Claude rewrote it, the rewrite had 4 problems (two 9-letter words with 4 bold letters, two bold "A"), then the retry cap stopped. So the hook works and corrects most of a reply in one retry, not all. The user sees the wrong reply first, then the corrected one. Claude Code labels the block as "Stop hook error" in its notice; the hook itself did not crash.
- Not done: no release tag; nothing posted; `docs/launch.md` placeholders still empty.
- `python tests/run_all.py` prints ALL PASSED.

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

1. (Done 2026-12-16) Gate 4: rename, push, Pages check.
2. **Real eval run** needs the user to run `claude auth login` first (the CLI session expired: "OAuth session expired"). Start small: `python evals/run.py --limit 3 --setups none,style --yes`, show the number, then more. Fill the `[ ]` placeholders in `docs/launch.md` and consider a results table in the README.
3. (Partly done 2026-12-20: hook works live, see State; one retry leaves a few errors.) Original note: **Live hook behavior is unproven.** A Stop hook probably fires after the reply is shown, so the user sees the wrong reply, then the corrected one. Prove it with a real `claude -p` run (`--output-format stream-json --verbose`) in a temp project whose `.claude/settings.json` registers the hook; do not touch the user's real settings.
4. (Done 2026-12-20) Plugin install tested end to end; README fixed.
5. Cursor, Windsurf, ChatGPT: untested, labeled as such. Test or leave labeled.
6. Reinstall v2 into `~/.claude` (`./install.sh`) after Gate 4, with the user's OK, and remove the old v1 files (`skills/bionic-reading`, `output-styles/bionic-reading.md`).
7. Optional: bookmarklet, translations, social preview image, release tag.

## Known limits

Link labels are not formatted; italic inside bold is not handled; `python3` on this Windows machine is a Store stub (use `python`); `gh` not installed; the user's CLAUDE.md job-hunt section is unrelated to this project.

## Decisions log

Name: rename to `bionic-prose`. Hook: build opt-in, never edit settings without a separate yes. Eval: small real run first. License: keep MIT. "ultracode": unknown feature, not needed.
