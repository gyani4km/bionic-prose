#!/usr/bin/env python3
"""Run every test suite. Exit 0 only if all pass.  Usage: python tests/run_all.py"""
import os, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
suites = [
    ("golden cases (Python engine)", [sys.executable, os.path.join(HERE, "test_cases.py")]),
    ("stop hook", [sys.executable, os.path.join(HERE, "test_hook.py")]),
    ("docs and examples", [sys.executable, os.path.join(HERE, "test_docs.py")]),
    ("eval scorer self-test", [sys.executable, os.path.join(os.path.dirname(HERE), "evals", "score.py"), "--self-test"]),
]
if shutil.which("node"):
    suites.insert(1, ("golden cases (web page engine)", ["node", os.path.join(HERE, "test_html.js")]))
else:
    print("note: node not found, skipping the web page engine tests\n")

failed = []
for name, cmd in suites:
    p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    last = (p.stdout.strip().splitlines() or ["(no output)"])[-1]
    print(f"{'PASS' if p.returncode == 0 else 'FAIL'}  {name}: {last}")
    if p.returncode != 0:
        failed.append(name)
        print(p.stdout)
        print(p.stderr)
print("\nALL PASSED" if not failed else f"\nFAILED: {', '.join(failed)}")
sys.exit(1 if failed else 0)
