# CLAUDE.md: bionic-reading

Read `HANDOFF.md` first for project state, the authoritative format spec and open next steps.

## What this repo is

A zero-dependency skill, output style, CLI (`bionic.py`) and offline web page (`index.html`) for **Bold + Caps Hybrid Bionic Reading**: bold UPPERCASE word prefixes in plain Markdown.

## Format rules (apply to prose written in this repo)

| Letters | Prefix |
| :--- | :--- |
| 1 | none |
| 2-3 | 1 |
| 4-6 | 2 |
| 7-9 | 3 |
| 10+ | floor(length / 2) |

- Never bold a whole word; keep at least 1 tail letter. Tail keeps original casing.
- Hyphenated words per segment; contractions ignore the apostrophe; all-caps acronyms untouched.
- Never touch code, inline code, URLs, paths, commands, numbers, headings or Markdown syntax.
- `bionic off` / `bionic on` toggle it. Default is on for chat prose only, never for files in this repo unless the user asks.

## Keep in sync

`bionic.py` and `index.html` implement the same algorithm. Any change to one must be mirrored in the other and checked with the same test sample.
