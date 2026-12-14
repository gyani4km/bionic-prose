# HANDOFF: bionic-reading project

Paste this file (or point your agent at it) to continue from where the previous session stopped.
Start any new agent with: **"Read HANDOFF.md, then continue with the Next Steps."**

## Goal

Ship `bionic-reading`: a zero-dependency skill that makes an AI write all prose in **Bold + Caps Hybrid Bionic Reading** (bold UPPERCASE word prefixes, plain Markdown), plus whatever lets users run it quickly anywhere. The user wants it public on their GitHub (owner: `gyani4km`) and "viral-ready".

## Current state (as of 2026-12-15, end of local session)

- Repo: `gyani4km/bionic-reading` on GitHub, **PUBLIC**, branch `main`. Local clone: `G:\Claude Code\New folder\bionic-reading`.
- GitHub Pages is **live** (deploy from `main` / root): https://gyani4km.github.io/bionic-reading/ . Preview and the copy button were verified in a real browser; the clipboard held the correct Markdown.
- The real raw-URL install was verified: `curl -fsSL https://raw.githubusercontent.com/gyani4km/bionic-reading/main/install.sh | bash` (into a temp `CLAUDE_HOME`, not the user's real `~/.claude`).
- Done this session: committed `HANDOFF.md` and `CLAUDE.md`, labeled Cursor/Windsurf/ChatGPT steps untested, made the copy button robust (clipboard fallback plus error message), added `docs/converter.png` and a live-page link to the README, replaced the `python3 <(curl ...)` one-liner (it fails on Windows) with a two-step form.
- Tooling: `gh` is not installed on this machine; git works. GitHub settings were changed through BrowserOS neo (already signed in as `gyani4km`).

### Repo contents

| Path | Purpose |
| :--- | :--- |
| `skills/bionic-reading/SKILL.md` | The skill: rule table, no-touch zones, examples |
| `.claude/output-styles/bionic-reading.md` | Claude Code output style (`/output-style` -> "Bionic Reading") |
| `install.sh` | Copies skill to `~/.claude/skills/bionic-reading/` and style to `~/.claude/output-styles/`; works from a clone or via `curl ... \| bash`; honors `CLAUDE_HOME`, `BIONIC_REPO`, `BIONIC_BRANCH` |
| `bionic.py` | Zero-dependency CLI converter (`echo "text" \| python3 bionic.py`) |
| `index.html` | Single-file, offline browser converter (paste text, copy Markdown); same logic as `bionic.py` (verified identical output on a test sample) |
| `examples/demo.md` | 2-paragraph technical sample rendered in the format, plus the raw prompt |
| `README.md` | Hook, before/after, why-it-beats-alternatives table, install commands, master prompt, toggles |
| `LICENSE` | MIT, copyright `gyani4km` |

## The format spec (authoritative)

For each English word, count letters (ignore apostrophes), then **bold + UPPERCASE the prefix only**; tail keeps its original casing:

| Letters | Prefix length |
| :--- | :--- |
| 1 | none (word stays plain, because a whole word must never be bold) |
| 2-3 | 1 |
| 4-6 | 2 |
| 7-9 | 3 |
| 10+ | floor(length / 2) |

Details: always leave at least 1 lowercase letter in the tail; hyphenated words are done per segment (`**SP**eed-**REA**ding`); contractions count letters without the apostrophe (`**DO**n't`); all-caps acronyms (`API`) are untouched.

**Never touch:** fenced code, inline code, URLs, file paths, commands, CLI flags, numbers, dates, headings, Markdown syntax. Link labels may be formatted, link URLs may not.

Toggles: `bionic on` / `bionic off` (also `normal text`). Default is ON.

### Deviations from the user's pasted spec (intentional, mention if asked)

- The user's example list had wrong prefixes (`**RU**n`, `**REA**d`, `**BEL**ow`); the repo uses the correct ones (`**R**un`, `**RE**ad`, `**BE**low`).
- One-letter words (`a`, `I`) stay plain, to satisfy "never bold a whole word".
- `GitHub` becomes `**GI**tHub` (tail casing preserved as written).

## Conversation history (summary)

1. **Benchmark 1:** four rendering tests on one test paragraph (Markdown bold, ANSI truecolor, Unicode sans-serif bold, HTML/CSS portal). Findings: ANSI colors don't render in captured tool output; Unicode bold looks inconsistent; the HTML portal was best but only in a real browser.
2. **Benchmark 2:** visibility-first variants (caps-only, inline-code chips, bold+caps hybrid, high-contrast portal). `xdg-open` does not exist in the cloud container, so nothing could open there.
3. User supplied the `bionic-reading` SKILL.md draft (Bold + Caps Hybrid) and asked the assistant to apply it to all normal prose. **The assistant has been formatting its chat replies in this style since then** (prose only, never code or headings). Keep doing this while the user hasn't said `bionic off`.
4. User asked to scaffold the repo (SKILL.md, README, output style, demo, install.sh); done and tested locally (install script tested against a temp dir).
5. User asked to upload to GitHub and make it usable anywhere. Added `index.html`, `bionic.py`, `LICENSE`, replaced placeholders. Pushing was blocked until the user updated the Claude GitHub App (All repositories, repo creation); the cloud session still could only create **private** repos, so the repo was created private and pushed.
6. User said "use browser os" twice; first interpreted as "make it work in a browser" (hence `index.html`). **Resolved:** in the local session the user said "use browser os to control github", so they meant the BrowserOS browser tool.
7. User moved from the cloud session to a local one so the agent could use a real browser.
8. Local session: repo made public (user approved), Pages enabled, installs and page tested, docs refreshed.

## Known caveats

- Install steps for **Cursor, Windsurf and ChatGPT** in the README were written from general knowledge and **never tested**. Cursor rules may need `.mdc` frontmatter such as `alwaysApply: true`.
- Public raw-URL installs (`curl ... | bash`) and the planned GitHub Pages page (`https://gyani4km.github.io/bionic-reading/`) only work after the repo is **public** and Pages is enabled (Settings -> Pages -> deploy from `main` / root).
- The task referenced an `i-have-adhd` skills repo as a style model; it was never seen, so the layout follows the user's spec only.
- Cloud-session limits that may not apply locally: `gh` token was reported invalid, repo creation only private, `xdg-open`/browser unavailable.
- No Claude chat memory carries over; this file is the memory.

## Next steps

Done: public, `HANDOFF.md` and `CLAUDE.md` committed, Pages live and tested, curl install verified, untested steps labeled, screenshot added.

Still open:
1. Run the installer into the real `~/.claude` (writes persistent config, ask the user first), restart Claude Code, then check `/output-style` -> "Bionic Reading". Only the user can run `/output-style`.
2. Test the Cursor / Windsurf / ChatGPT instructions for real, then drop the "untested" labels (Cursor may need `.mdc` frontmatter such as `alwaysApply: true`).
3. Replace `docs/converter.png` with a tighter crop or a before/after GIF; the current capture is mostly empty dark space.
4. Optional: social preview image (Settings -> General), repo description and topics, a tagged release.
