# Evals

Measures how well a model follows the Bold + Caps Hybrid rule, with and without each layer of this project.

| Setup | What it adds |
| :--- | :--- |
| `none` | Nothing. The baseline. |
| `skill` | `skills/bionic-prose/SKILL.md` appended to the system prompt. |
| `style` | The output style text (rules + cheat sheet). |
| `style+hook` | The output style plus the Stop hook. The reply after the hook's correction is the "final" reply. |

## Run

`run.py` calls the model through `claude -p`, which **uses your quota**. It prints the number of calls and refuses to run without `--yes`.

```bash
python evals/run.py --dry-run                              # show the plan, call nothing
python evals/run.py --limit 3 --setups none,style --yes    # a small first run
python evals/run.py --yes                                  # everything: 30 prompts x 4 setups = 120 calls
python evals/score.py evals/results                        # score the saved replies (no model calls)
python evals/score.py --self-test                          # prove the scorer itself
```

Scoring uses the same auditor as the hook (`bionic.stats`): **word accuracy** (formatted correctly / words that should be formatted), **fully clean replies** (zero errors), and errors per 100 words, for the first reply and the final one.

## Caveats

- Runs happen in an empty temp project with `--setting-sources project`, but a user-level `CLAUDE.md` or custom output style on your machine can still influence results. Report the model used (`--model`).
- 30 prompts is a small sample. Read results as a direction, not a leaderboard.
- Prompts live in `prompts.json`. Add your own failure cases there.
