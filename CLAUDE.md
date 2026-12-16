# CLAUDE.md: bionic-prose

Read `HANDOFF.md` for project state and `AGENTS.md` for the repo map. Run `python tests/run_all.py` before any commit; it must print ALL PASSED.

## Rules for work in this repo

- Chat replies may use the Bold + Caps Hybrid format. Files, commit messages and PR descriptions stay plain.
- Never hand-write formatted examples. Generate them with `bionic.py` and keep `tests/test_docs.py` green. Hand counting has failed before (`**PRO**se` instead of `**PR**ose`).
- Algorithm changes go into BOTH `bionic.py` and `index.html`, plus a case in `spec/cases.json`.
- Never edit the user's `~/.claude/settings.json`. The Stop hook is opt-in and only the user adds it.
- Do not push, rename the repo or change visibility without the user's explicit approval.

## Format

| Letters | Bold + caps prefix |
| :--- | :--- |
| 1 | none |
| 2-3 | 1 |
| 4-6 | 2 |
| 7-9 | 3 |
| 10+ | floor(len / 2) |

Never bold a whole word. Never touch code, URLs, paths, file names, flags, numbers, headings, table header rows, HTML or Markdown syntax. Toggles: `bionic on`, `bionic off`, `bionic light`, `bionic full`.
