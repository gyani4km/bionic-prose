# Agent guide: bionic-prose

Read this after you locate or download the repo. It tells you how to install, verify and change it.

## What this is

A zero-dependency kit that makes an AI write chat replies in **Bold + Caps Hybrid**: the first N letters of each word are bold UPPERCASE, in plain Markdown. N depends only on letter count (1: none, 2-3: 1, 4-6: 2, 7-9: 3, 10+: floor(len/2)).

## Install for the user (Claude Code)

1. Plugin route (skill, stays on until `bionic off`):
   `/plugin install bionic-prose --marketplace gyani4km/bionic-prose`
2. Script route (skill + output style + CLI), from a clone or piped:
   `curl -fsSL https://raw.githubusercontent.com/gyani4km/bionic-prose/main/install.sh | bash`
3. Tell the user to restart Claude Code, run `/output-style`, and pick "Bionic Prose".

Rules for agents doing the install:
- Never edit the user's `settings.json` yourself. The opt-in Stop hook is installed with `./install.sh --hook`, which only copies files and prints the snippet. The user adds it.
- Ask before writing outside the repo (for example into `~/.claude`).

## Other tools

No plugin format is verified for Cursor, Windsurf, ChatGPT or others yet. Use the master prompt in `README.md` as a rules file or custom instruction, and label it untested.

## Verify

```bash
python tests/run_all.py        # all suites, exit 0 only if all pass
python bionic.py --check reply.md   # audit formatted text (add --light for light mode)
```

On Windows use `python` or `py` (the `python3` alias may be a Store stub).

## Repo map

| Area | Location | Purpose |
| :--- | :--- | :--- |
| Skill | `skills/bionic-prose/SKILL.md` | Canonical behavior. Change this first. |
| Output style | `.claude/output-styles/bionic-prose.md` | Same rules plus cheat sheet, for `/output-style`. |
| Engine (CLI) | `bionic.py` | `convert`, `audit`, `--check`, `--light`. |
| Engine (web) | `index.html` | Same algorithm in JS. Must stay identical to `bionic.py`. |
| Spec | `spec/cases.json` | Golden cases both engines must pass. |
| Hook | `hooks/bionic_stop_hook.py` | Opt-in Stop hook that audits each reply. |
| Tests | `tests/` | `run_all.py` runs everything. |
| Evals | `evals/` | Compliance measurement (needs model calls). |
| Plugin | `.claude-plugin/` | Claude Code plugin and marketplace manifests. |

## Source-of-truth rules

- Change the skill first, then mirror to the output style. Keep both and the README master prompt consistent.
- Any change to the algorithm goes into BOTH `bionic.py` and `index.html`, plus a case in `spec/cases.json`.
- Examples in docs are generated or tested. Never hand-write formatted examples: run them through `bionic.py` and `tests/test_docs.py`.
- Formatted text in chat only. Files, commit messages and PR descriptions stay plain.
