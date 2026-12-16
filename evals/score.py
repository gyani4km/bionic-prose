#!/usr/bin/env python3
"""Score eval results with the same auditor the Stop hook uses. No model calls.

Usage:  python evals/score.py evals/results        # score saved runs
        python evals/score.py --self-test          # prove the scorer on built-in good/bad samples
"""
import glob, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from bionic import stats  # noqa: E402


def score_rows(rows, key):
    words = errors = clean = n = 0
    for r in rows:
        text = r.get(key, "")
        if not text.strip():
            continue
        s = stats(text)
        words += s["words"]; errors += s["errors"]; clean += 1 if s["errors"] == 0 else 0; n += 1
    acc = 100.0 * (words - errors) / words if words else 0.0
    return {"replies": n, "words": words, "errors": errors, "word_accuracy": acc, "clean_replies": 100.0 * clean / n if n else 0.0}


def table(results):
    out = ["| Setup | Replies | Word accuracy | Fully clean replies | Errors / 100 words |", "| :--- | ---: | ---: | ---: | ---: |"]
    for name, s in results:
        per100 = 100.0 * s["errors"] / s["words"] if s["words"] else 0.0
        out.append(f"| {name} | {s['replies']} | {s['word_accuracy']:.1f}% | {s['clean_replies']:.0f}% | {per100:.1f} |")
    return "\n".join(out)


def self_test():
    good = "**T**he **LI**st **I**s **DO**ne **TO**day."
    bad = "**TH**e **LI**st is **TWO** **DO**ne."
    rows = [{"first": good, "final": good}, {"first": bad, "final": good}]
    first, final = score_rows(rows, "first"), score_rows(rows, "final")
    ok = first["errors"] == 3 and first["clean_replies"] == 50.0 and final["errors"] == 0 and final["word_accuracy"] == 100.0
    print(table([("self-test first reply", first), ("self-test final reply", final)]))
    print("self-test:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


def main():
    if "--self-test" in sys.argv:
        sys.exit(self_test())
    d = next((a for a in sys.argv[1:] if not a.startswith("--")), os.path.join(ROOT, "evals", "results"))
    files = sorted(glob.glob(os.path.join(d, "*.jsonl")))
    if not files:
        sys.exit(f"no results in {d}. Run evals/run.py first.")
    first_rows, final_rows = [], []
    for f in files:
        name = os.path.basename(f)[:-6].replace("_", "+")
        rows = [json.loads(l) for l in open(f, encoding="utf-8") if l.strip()]
        first_rows.append((name, score_rows(rows, "first")))
        final_rows.append((name, score_rows(rows, "final")))
    print("First reply (what you see first):\n" + table(first_rows))
    print("\nFinal reply (after the hook's correction, if any):\n" + table(final_rows))


if __name__ == "__main__":
    main()
