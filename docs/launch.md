# Launch kit (drafts, nothing here has been posted)

Rule: only publish claims you can prove. Fill the `[ ]` placeholders from a real run of `evals/` first. Delete a line if its number is not measured.

## Show HN

**Title:** Show HN: bionic-prose, a tested way to make your AI write in bold-prefix prose

**Body:**

I wanted my coding assistant's long answers to be easier to scan, so I tried the "bold the first letters of every word" idea. Models kept getting it wrong: half-word prefixes, whole words in bold, plain bullets after the first paragraph. So I built it as an engineering problem instead of a prompt.

- One spec of golden cases that a Python engine and a browser page both have to pass (byte-identical output on real docs).
- An auditor (`bionic.py --check`) that lists every wrong prefix length.
- A skill, an output style with a pre-counted cheat sheet, and an opt-in Stop hook that asks the model to fix mistakes.
- Evals that measure compliance with and without each layer. Baseline [ ]% word accuracy, with everything on [ ]%.

Zero dependencies, MIT. Honest note: studies have not shown bold prefixes reliably speed up reading; I treat it as a scanning aid, with a light mode for people who find it noisy.

Repo: https://github.com/gyani4km/bionic-prose  Demo (offline page): https://gyani4km.github.io/bionic-prose/

## X / Bluesky thread

1. Your AI writes walls of text. I made every reply scannable: bold UPPERCASE word prefixes in plain Markdown. [screenshot: docs/converter-dark.jpg]
2. The hard part: models can't count letters. "the" kept coming out as `**TH**e`. So I built a tested engine, an auditor and a cheat sheet instead of a longer prompt.
3. It ships as a skill, an output style, a CLI and an offline web page. Zero dependencies. Light mode leaves function words plain.
4. Measured compliance: [ ]% -> [ ]% (30 prompts, with vs without). Run it yourself: `python evals/run.py`.
5. MIT. https://github.com/gyani4km/bionic-prose

## Reddit (r/ClaudeAI, r/ChatGPTCoding)

**Title:** I made my AI's replies scannable with bold-prefix formatting, and measured how often it follows the rule

Short version of the HN body. Lead with the before/after screenshot, say what is untested (Cursor, Windsurf, ChatGPT), and link the evals so people can reproduce.

## Checklist before posting

- [ ] Real eval run done; placeholders above filled with measured numbers
- [ ] Repo renamed and Pages URL live
- [ ] `python tests/run_all.py` prints ALL PASSED on a fresh clone
- [ ] Plugin install tested end to end from the marketplace
- [ ] Trademark disclaimer present in README and web page footer
