# bionic-reading

**Your AI writes walls of text. Make it bionic.**

A zero-dependency skill that makes your AI format every answer in **Bold + Caps Hybrid** Bionic Reading, using plain Markdown that renders everywhere.

![Browser converter, dark mode](docs/converter.png)

[Try it in your browser](https://gyani4km.github.io/bionic-reading/): paste text, copy Markdown, no install.

## Before / After

| Before | After |
| :--- | :--- |
| Bionic reading uses typographic fixation to guide the eye along text, reducing visual clutter during rapid scanning of dense technical documents. | **BI**onic **REA**ding **US**es **TYPOG**raphic **FIX**ation **T**o **GU**ide **T**he **E**ye **AL**ong **TE**xt, **RED**ucing **VI**sual **CLU**tter **DU**ring **RA**pid **SCA**nning **O**f **DE**nse **TEC**hnical **DOC**uments. |

## Why Bold + Caps Hybrid?

| Method | Where it breaks |
| :--- | :--- |
| Pure `**bold**` | Binary weight jump; blooms in dark mode |
| ANSI truecolor | Stripped or escaped in tool cards and non-TTY UIs |
| Unicode math bold | Mismatched glyphs, broken copy/paste and screen readers |
| Browser portal | Extra app, extra step |
| **Bold + Caps Hybrid** | Two cues (weight + cap height), so it still reads when one is weak |

## Install

**Claude Code** (skill + output style):

```bash
curl -fsSL https://raw.githubusercontent.com/gyani4km/bionic-reading/main/install.sh | bash
```

Then run `/output-style` and pick **Bionic Reading**. Or clone the repo and run `./install.sh`.

> The Cursor, Windsurf and ChatGPT steps below are **untested**. Cursor may need `.mdc` frontmatter such as `alwaysApply: true`. Reports and fixes welcome.

**Cursor** (project rule, untested):

```bash
mkdir -p .cursor/rules && curl -fsSL https://raw.githubusercontent.com/gyani4km/bionic-reading/main/skills/bionic-reading/SKILL.md -o .cursor/rules/bionic-reading.mdc
```

**Windsurf** (project rule, untested):

```bash
mkdir -p .windsurf/rules && curl -fsSL https://raw.githubusercontent.com/gyani4km/bionic-reading/main/skills/bionic-reading/SKILL.md -o .windsurf/rules/bionic-reading.md
```

**ChatGPT** (untested): paste the master prompt below into Custom Instructions.

## Use it anywhere

- **Browser, no install:** open [`index.html`](index.html) locally, or use the hosted page at https://gyani4km.github.io/bionic-reading/. Paste text, copy the Markdown. It runs fully offline in your browser.
- **Any terminal with Python 3:**

```bash
curl -fsSL https://raw.githubusercontent.com/gyani4km/bionic-reading/main/bionic.py -o bionic.py
echo "Your text here" | python3 bionic.py
```

On Windows use `python` or `py` instead of `python3`.

- **Any chat:** paste the master prompt below.

**Audit any text** (catches wrong prefix lengths, whole-word bold and unformatted words):

```bash
python3 bionic.py --check reply.md
```

## Master prompt

```text
Write all normal prose in Bold + Caps Hybrid Bionic Reading. Bold and UPPERCASE the prefix of every word; keep the tail as written.
Prefix length by letters (ignore apostrophes): 1 letter = leave plain; 2-3 = first 1; 4-6 = first 2; 7-9 = first 3; 10+ = floor(length/2). It is NOT half the word: "the" = **T**he, "roles" = **RO**les, "trimmed" = **TRI**mmed.
Never bold a whole word. Apply it to every paragraph, bullet and table cell, and keep applying it after tool calls. Hyphenated words: per segment. Contractions: **DO**n't. Leave all-caps acronyms (API, HTTP) untouched.
Never touch code blocks, inline code, URLs, paths, commands, numbers, headings, or Markdown syntax.
Do not announce or explain the format. "bionic off" = plain prose until "bionic on".
```

## Toggles

- `bionic on`: formatting on (default)
- `bionic off`: plain prose

## The rule

| Letters | Bold + caps prefix |
| :--- | :--- |
| 1 | none (stays plain) |
| 2-3 | 1 |
| 4-6 | 2 |
| 7-9 | 3 |
| 10+ | floor(half) |

See [`examples/demo.md`](examples/demo.md) for a full technical sample and the prompt used.
