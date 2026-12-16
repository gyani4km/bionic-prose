# Contributing

Thanks for helping. The bar here is correctness you can prove.

## Before you open a PR

```bash
python tests/run_all.py     # must print ALL PASSED
```

## Rules

1. **Algorithm changes go in both engines.** `bionic.py` and the engine block in `index.html` must stay identical, and every change needs a case in `spec/cases.json`.
2. **Never hand-write formatted examples.** Generate them with `bionic.py`. Hand counting fails (`**PRO**se` for `**PR**ose` slipped in once). `tests/test_docs.py` checks the published examples.
3. **Unverified claims get labeled.** If you add an install path for another tool, test it or mark it untested.
4. **No dependencies.** Runtime code uses the Python standard library and plain browser JS only. `scripts/make_icon.py` may use Pillow because it only regenerates an asset.
5. **Do not edit user settings from install scripts.** Print the snippet instead.

## Reporting a formatting bug

Open an issue with the input text, the output you got and the output you expected. If you can, add the case to `spec/cases.json`.

## AI-assisted contributions

Allowed. Say so in the PR description, and make sure the tests pass locally rather than assuming they do.
