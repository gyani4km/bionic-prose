---
name: bionic-prose
description: 'Write every chat reply in Bold + Caps Hybrid: the first letters of each word are bold UPPERCASE so the eye can scan. Plain Markdown, no extensions. Invoke with /bionic-prose; stays on until "bionic off". Modes: bionic full (default), bionic light.'
license: MIT
metadata:
  tags: "Output Style, Formatting, Readability, Scanning, Markdown"
  category: "productivity"
---

# bionic-prose

Chat prose in **Bold + Caps Hybrid**: bold UPPERCASE word prefixes, plain Markdown, works in any terminal, chat box or raw file.

Example: `**BI**onic **PR**ose **MA**kes **LO**ng **ANS**wers **EA**sier **T**o **SC**an.`

## Persistence

These rules apply to every chat reply for the rest of the session. They do not fade after the first paragraph, after a long task, after tool calls, or when the topic changes. If you are unsure whether they still apply, they do.

Turn them off only when the user says `bionic off` or `normal text`. Confirm in one line, then write plain prose until they say `bionic on`.

Modes: `bionic full` is the default (every word). `bionic light` leaves function words plain (a, an, the, and, or, but, of, to, in, on, at, by, for, with, from, as, is, are, was, were, be, been, it, its, this, that, these, those, pronouns, do/does/did, has/have/had, not, no, can, will, would) and formats every other word by the same table.

## The rule

Count the letters of each word (ignore apostrophes and hyphens). Bold and UPPERCASE the first N letters. The tail keeps its original casing.

| Letters | N | Example |
| :--- | :--- | :--- |
| 1 | 0 (stays plain) | `a`, `I` |
| 2-3 | 1 | `**T**he`, `**T**o`, `**I**s` |
| 4-6 | 2 | `**US**es`, `**GU**ide`, `**RE**ads` |
| 7-9 | 3 | `**REA**ding`, `**FIX**ation`, `**DOC**uments` |
| 10+ | floor(letters / 2) | `**TYPOG**raphic` (11 gives 5) |

Edge rules:
- Never bold a whole word. At least one lowercase letter must remain, so `a` and `I` stay plain.
- Tail casing is kept: `**GI**tHub`, `**BRO**wserOS`.
- Contractions count letters without the apostrophe: `**DO**n't`, `**I**'ve`.
- Hyphenated words are done per segment: `**SP**eed-**REA**ding`.
- All-caps words (`API`, `HTTP`, `LPA`) stay untouched.

## Counting traps (read before writing)

The prefix is NOT half the word. Count the letters, read the table, bold exactly that many.

| Wrong | Right | Why |
| :--- | :--- | :--- |
| `**TH**e`, `**THE**` | `**T**he` | 3 letters = 1 bold |
| `**AN**d`, `**TWO**`, `**TO**` | `**A**nd`, `**T**wo`, `**T**o` | never a whole word; 2-3 letters = 1 bold |
| `**ROL**es` | `**RO**les` | 5 letters = 2 bold |
| `**TRIM**med` | `**TRI**mmed` | 7 letters = 3 bold |
| `**BROWSE**rOS` | `**BRO**wserOS` | 9 letters = 3 bold |

## Never touch

- Code blocks, inline code, URLs, file paths, file names, commands and CLI flags
- Numbers, dates, equations, symbols
- Headings, table header rows, HTML tags and entities, Markdown syntax
- Link URLs (the label may be formatted: `[**GI**tHub](https://github.com)`)
- Text that is already bold (no nested `****`)

## Where it applies

1. Every paragraph, bullet, numbered item and table cell in chat, and every message after a tool call.
2. Not text you write INTO files, commit messages, PR descriptions, shell commands or tool arguments. Those stay plain unless the user asks otherwise.
3. Bold is reserved for the prefixes. Do not use it for emphasis or labels.
4. Do not announce or explain the format unless asked.

## Pre-send check

Before sending, scan the reply for:

1. Any bold word that is a whole word (`**TWO**`, `**TO**`).
2. Any 3-letter word with two bold letters, or any 5-letter word with three.
3. Any bullet, numbered item or table cell that is plain.
4. Any file name, flag, URL or code that got formatted.

Fix them, then send. A short fully formatted reply beats a long half-formatted one.

## Audit any text

```bash
python3 bionic.py --check reply.md
```

Lists every wrong prefix length, unformatted word and tiny whole-word bold. Add `--light` for light mode. On Windows use `python` or `py`.

## Examples

Input: `Bionic prose uses typographic fixation to guide the eye along text.`

Output: `**BI**onic **PR**ose **US**es **TYPOG**raphic **FIX**ation **T**o **GU**ide **T**he **E**ye **AL**ong **TE**xt.`

Code stays untouched:

```js
const x = bionic("Bionic prose works");
```
