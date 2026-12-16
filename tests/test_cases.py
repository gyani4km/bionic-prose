#!/usr/bin/env python3
"""Golden tests: every case in spec/cases.json must convert to the expected text,
and (unless check_clean is false) the expected text must pass the auditor with 0 problems."""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
from bionic import convert, check

cases = json.load(open(os.path.join(ROOT, "spec", "cases.json"), encoding="utf-8"))
failed = 0
for c in cases:
    light = c.get("mode") == "light"
    got = convert(c["input"], light=light)
    ok = got == c["expected"]
    problems = check(c["expected"], light=light) if c.get("check_clean", True) else []
    twice = convert(got, light=light)
    if twice != got:
        ok = False
        print(f"  not idempotent: {got!r} -> {twice!r}")
    if not ok or problems:
        failed += 1
        print(f"FAIL {c['name']}")
        if not ok:
            print(f"  expected: {c['expected']!r}\n  got:      {got!r}")
        for no, msg in problems:
            print(f"  checker flagged expected text: line {no}: {msg}")
    else:
        print(f"ok   {c['name']}")
print(f"{len(cases) - failed}/{len(cases)} passed")
sys.exit(1 if failed else 0)
