#!/usr/bin/env python3
"""Hook tests with fake transcripts: bad reply blocks, good passes, retry cap, toggle, no crash."""
import json, os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
HOOK = os.path.join(os.path.dirname(HERE), "hooks", "bionic_stop_hook.py")


def transcript(user, assistant):
    rows = [
        {"type": "user", "message": {"role": "user", "content": user}},
        {"type": "assistant", "message": {"role": "assistant", "content": [{"type": "text", "text": assistant}]}},
    ]
    f = tempfile.NamedTemporaryFile("w", suffix=".jsonl", delete=False, encoding="utf-8")
    f.write("\n".join(json.dumps(r) for r in rows))
    f.close()
    return f.name


def run(payload):
    p = subprocess.run([sys.executable, "-I", HOOK], input=json.dumps(payload), capture_output=True, text=True, encoding="utf-8")
    return p.returncode, p.stdout.strip()


GOOD = "**T**he **LI**st **I**s **DO**ne."
BAD = "**TH**e **LI**st **I**s **TWO**."          # THe (3 letters, 2 bold) and TWO (tiny whole word bold)
results = []


def expect(name, cond, detail=""):
    results.append(cond)
    print(("ok   " if cond else "FAIL ") + name + (f"  [{detail}]" if not cond else ""))


rc, out = run({"transcript_path": transcript("hi", BAD), "stop_hook_active": False})
d = json.loads(out) if out else {}
expect("bad reply blocks", rc == 0 and d.get("decision") == "block", out)
expect("block reason gives exact fixes", "**TH**e -> **T**he" in d.get("reason", "") and "**TWO** -> **T**wo" in d.get("reason", ""), d.get("reason", ""))

rc, out = run({"transcript_path": transcript("hi", GOOD), "stop_hook_active": False})
expect("good reply passes silently", rc == 0 and out == "", out)

rc, out = run({"transcript_path": transcript("hi", BAD), "stop_hook_active": True})
expect("retry cap: stop_hook_active allows stop", rc == 0 and out == "", out)

rc, out = run({"transcript_path": transcript("bionic off", BAD), "stop_hook_active": False})
expect("'bionic off' disables the check", rc == 0 and out == "", out)

rc, out = run({"transcript_path": "Z:/does/not/exist.jsonl", "stop_hook_active": False})
expect("missing transcript never traps the session", rc == 0 and out == "", out)

rc, out = run({"last_assistant_message": BAD, "stop_hook_active": False})
expect("works from last_assistant_message too", rc == 0 and json.loads(out).get("decision") == "block", out)

rc, out = run({"transcript_path": "Z:/does/not/exist.jsonl", "last_assistant_message": BAD, "stop_hook_active": False})
expect("missing transcript still audits last_assistant_message", rc == 0 and json.loads(out).get("decision") == "block", out)

print(f"{sum(results)}/{len(results)} passed")
sys.exit(0 if all(results) else 1)
