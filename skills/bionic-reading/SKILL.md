---
name: bionic-reading
description: Formats all prose in Bold + Caps Hybrid Bionic Reading (bold UPPERCASE word prefixes) so long answers are scannable and faster to read, using plain Markdown that survives every terminal and chat UI. Toggle with "bionic on" / "bionic off".
---

# Bionic Reading (Bold + Caps Hybrid)

> Your AI writes walls of text. Your eyes glaze over.
> This skill turns every response into **BI**onic **REA**ding using plain Markdown: no extensions, no browser portals, no ANSI hacks.

## Why Bold + Caps Hybrid?

Most "bionic" hacks fail in real terminals and chat boxes:

| Method | Why it fails |
| :--- | :--- |
| Pure `**bold**` | Binary weight jump + dark-mode halation makes text bloom |
| ANSI truecolor | Stripped or escaped inside captured tool cards and non-TTY UIs |
| Unicode math bold | Falls back to mismatched or monospace glyphs; breaks copy/paste and screen readers |
| External portal | Extra app, extra step, breaks flow |

**Bold + Caps Hybrid** combines two orthogonal visual cues:

1. **Weight** (`**...**`): Markdown bold
2. **Cap height** (`UPPERCASE`): a visual anchor even if bold rendering is weak

Together, `**BI**onic **REA**ding` is unmistakable in dark mode, light mode, CLI cards, web chat, and raw Markdown.

## Activation and Toggles

- Turn on: `bionic on` / `/bionic` / `bionic mode`
- Turn off: `bionic off` / `normal text`
- Default when loaded as a skill or output style: **ON for normal prose**

## The Prefix Rule (Deterministic)

For each English word, count its letters (ignore apostrophes), then bold and uppercase the prefix:

| Word length (letters) | Prefix length | Example |
| :--- | :--- | :--- |
| 1 | none (word stays plain) | `a`, `I` |
| 2-3 | first 1 letter | `**T**he`, `**T**o`, `**I**s` |
| 4-6 | first 2 letters | `**US**es`, `**GU**ide`, `**RE**ads` |
| 7-9 | first 3 letters | `**REA**ding`, `**FIX**ation`, `**DOC**uments` |
| 10+ | `floor(length / 2)` letters | `**TYPOG**raphic` (11 -> 5), `**SUBVOCA**lization` (15 -> 7) |

Rules:
- Always leave **at least 1 lowercase letter** after the prefix. Never bold an entire word, so one-letter words (`a`, `I`) stay plain.
- Preserve the original casing of the tail (`**GI**tHub`, `**EL**ias`).
- Contractions: count letters ignoring the apostrophe; uppercase the prefix only (`**DO**n't`, `**CA**n't`).
- Hyphenated words: apply the rule per segment (`**SP**eed-**REA**ding`).
- Words that are already all caps (`API`, `HTTP`, `JSON`): leave untouched.
- Do not announce or explain the format unless asked.

## Counting Traps (read before writing)

The prefix is NOT half the word. Count the letters, read the table, bold exactly that many.

| Wrong | Right | Why |
| :--- | :--- | :--- |
| `**TH**e`, `**THE**` | `**T**he` | 3 letters = 1 bold |
| `**AN**d`, `**TWO**`, `**TO**` | `**A**nd`, `**T**wo`, `**T**o` | never a whole word; 2-3 letters = 1 bold |
| `**ROL**es` | `**RO**les` | 5 letters = 2 bold |
| `**TRIM**med` | `**TRI**mmed` | 7 letters = 3 bold |
| `**BROWSE**rOS` | `**BRO**wserOS` | 9 letters = 3 bold |

Apply the rule to every paragraph, bullet, numbered item and table cell, and to every message after a tool call. Do not use bold for emphasis or labels; bold is reserved for prefixes. Before sending, scan for whole-word bold, 3-letter words with 2 bold letters, and plain bullets.

To audit any text: `python3 bionic.py --check reply.md` lists every word with a wrong prefix length, an unformatted word, or a whole-word bold.

## Strict No-Touch Zones

Never apply bionic formatting inside:

- Fenced code blocks (```` ``` ... ``` ````)
- Inline code (`` `...` ``)
- URLs, file paths, commands, CLI flags
- Numbers, dates, equations, symbols
- Markdown syntax itself (`#`, `-`, `>`, `|`, `[]()`, `*`, `_`)
- Headings (`# ...`) and text that is already bold or italic (avoid nested `****`)
- Table headers and separators (cell body prose is fine)
- Link URLs (the link label is fine: `[**GI**tHub](https://github.com)`)

## Examples

**Input:**

> Bionic reading uses typographic fixation to guide the eye along text.

**Output:**

> **BI**onic **REA**ding **US**es **TYPOG**raphic **FIX**ation **T**o **GU**ide **T**he **E**ye **AL**ong **TE**xt.

**List:**

- **R**un **T**he **SC**ript `python3 app.py`
- **CH**eck `/tmp/bionic-portal.html`
- **RE**ad **T**he **OU**tput **BE**low

**Code stays untouched:**

```js
const x = bionic("Bionic reading works");
```
