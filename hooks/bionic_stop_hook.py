#!/usr/bin/env python3
"""Claude Code Stop hook: audit the last reply against the Bold + Caps Hybrid rule.

If the reply breaks the rule, block the stop once and tell the model exactly which
words to fix. Zero dependencies. Opt-in: nothing runs unless this hook is registered.

Safety:
  - Loop guard: if stop_hook_active is true we are already in a retry, so allow the stop.
  - Respects "bionic off" / "normal text" (latest toggle in the user's messages wins).
  - Env BIONIC_HOOK=off disables it. Env BIONIC_HOOK_LOG=<file> appends a one-line log.
  - Any internal error allows the stop (a broken hook must never trap a session).
"""
import json, os, re, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from bionic import check, word  # noqa: E402

OFF = re.compile(r"\b(bionic off|normal text)\b", re.I)
ON = re.compile(r"\bbionic on\b", re.I)
MAX_LISTED = 12


def text_of(content):
    if isinstance(content, str):
        return content
    return "\n".join(b.get("text", "") for b in content or [] if isinstance(b, dict) and b.get("type") == "text")


def read_turn(path):
    """Return (assistant_text_of_last_turn, mode_is_off) from a transcript jsonl."""
    reply, off = [], False
    with open(path, encoding="utf-8") as f:
        for raw in f:
            try:
                e = json.loads(raw)
            except ValueError:
                continue
            msg = e.get("message") or {}
            kind = e.get("type")
            if kind == "user":
                content = msg.get("content")
                only_results = isinstance(content, list) and content and all(
                    isinstance(b, dict) and b.get("type") == "tool_result" for b in content)
                if only_results:
                    continue
                t = text_of(content)
                if OFF.search(t):
                    off = True
                if ON.search(t):
                    off = False
                reply = []                      # a new real user message starts a new turn
            elif kind == "assistant":
                t = text_of(msg.get("content"))
                if t.strip():
                    reply.append(t)
    return "\n".join(reply), off


def fix_hint(problem):
    """Turn a checker message into 'wrong -> right' when we can compute the right form."""
    m = re.search(r"(?:wrong prefix length|prefix not uppercase): (\*\*[A-Za-z]+\*\*[A-Za-z'’]*)", problem)
    if m:
        b, t = re.match(r"\*\*([A-Za-z]+)\*\*(.*)", m.group(1)).groups()
        # the bold prefix was uppercased by the model; letters that move into the tail are lowercase
        return f"{m.group(1)} -> {word(b.lower() + t)}"
    m = re.search(r"whole word bold: \*\*([A-Za-z]+)\*\*", problem)
    if m:
        return f"**{m.group(1)}** -> {word(m.group(1).lower())}"
    m = re.search(r"not formatted: (\S+)", problem)
    if m:
        return f"{m.group(1)} -> {word(m.group(1))}"
    return problem


def log(line):
    p = os.environ.get("BIONIC_HOOK_LOG")
    if p:
        with open(p, "a", encoding="utf-8") as f:
            f.write(line + "\n")


def main():
    if os.environ.get("BIONIC_HOOK") == "off":
        return
    data = json.load(sys.stdin)
    if data.get("stop_hook_active"):
        log("skip: stop_hook_active (retry cap)")
        return
    reply, off = "", False
    if data.get("transcript_path"):
        try:
            reply, off = read_turn(data["transcript_path"])
        except OSError as exc:  # e.g. no transcript with --no-session-persistence
            log(f"transcript unreadable ({exc.__class__.__name__}); using last_assistant_message")
    if not reply and data.get("last_assistant_message"):
        reply = data["last_assistant_message"]
    if off or not reply.strip():
        log(f"skip: off={off} empty={not reply.strip()}")
        return
    problems = check(reply)
    if not problems:
        log("pass: 0 problems")
        return
    hints = [fix_hint(msg) for _, msg in problems[:MAX_LISTED]]
    more = f" (+{len(problems) - MAX_LISTED} more)" if len(problems) > MAX_LISTED else ""
    log(f"block: {len(problems)} problems")
    reason = (
        f"Your last reply broke the Bold + Caps Hybrid rule in {len(problems)} places{more}. "
        "Fixes (wrong -> right): " + "; ".join(hints) + ". "
        "Send the corrected reply once, formatted correctly, with no apology and no mention of this check."
    )
    print(json.dumps({"decision": "block", "reason": reason}))


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:  # never trap a session because of a hook bug
        log(f"error: {exc!r}")
    sys.exit(0)
