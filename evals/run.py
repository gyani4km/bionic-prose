#!/usr/bin/env python3
"""Run the eval prompts through `claude -p` under several setups and save the replies.

THIS CALLS THE MODEL AND USES YOUR QUOTA. It prints the number of calls and refuses to run without --yes.

Setups:
  none        no formatting instructions (baseline)
  skill       SKILL.md appended to the system prompt
  style       the output style text appended to the system prompt
  style+hook  the output style text plus the Stop hook (the reply after the hook's correction is "final")

Usage:
  python evals/run.py --limit 3 --setups none,style --yes
  python evals/run.py --dry-run
Then:  python evals/score.py evals/results
"""
import argparse, json, os, re, subprocess, sys, tempfile, time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def body(path):
    text = open(os.path.join(ROOT, path), encoding="utf-8").read().replace("\r\n", "\n")
    return re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S).strip()


def command(setup, prompt, model):
    cmd = ["claude", "-p", prompt, "--output-format", "stream-json", "--verbose",
           "--no-session-persistence", "--tools", "", "--setting-sources", "project"]
    if model:
        cmd += ["--model", model]
    if setup == "skill":
        cmd += ["--append-system-prompt", body("skills/bionic-prose/SKILL.md")]
    elif setup in ("style", "style+hook"):
        cmd += ["--append-system-prompt", body(".claude/output-styles/bionic-prose.md")]
    if setup == "style+hook":
        hook = os.path.join(ROOT, "hooks", "bionic_stop_hook.py").replace("\\", "/")
        settings = {"hooks": {"Stop": [{"hooks": [{"type": "command", "command": f'{sys.executable} "{hook}"'}]}]}}
        cmd += ["--settings", json.dumps(settings)]
    return cmd


def assistant_texts(stdout):
    texts = []
    for line in stdout.splitlines():
        try:
            e = json.loads(line)
        except ValueError:
            continue
        if e.get("type") == "assistant":
            t = "".join(b.get("text", "") for b in e["message"].get("content", []) if b.get("type") == "text")
            if t.strip():
                texts.append(t)
    return texts


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--setups", default="none,skill,style,style+hook")
    ap.add_argument("--limit", type=int, default=0, help="only the first N prompts (0 = all)")
    ap.add_argument("--model", default="")
    ap.add_argument("--out", default=os.path.join(HERE, "results"))
    ap.add_argument("--timeout", type=int, default=240)
    ap.add_argument("--yes", action="store_true", help="really call the model (uses quota)")
    ap.add_argument("--dry-run", action="store_true", help="print the plan and one command, call nothing")
    a = ap.parse_args()

    prompts = json.load(open(os.path.join(HERE, "prompts.json"), encoding="utf-8"))["prompts"]
    if a.limit:
        prompts = prompts[:a.limit]
    setups = [s.strip() for s in a.setups.split(",") if s.strip()]
    calls = len(prompts) * len(setups)
    print(f"{len(prompts)} prompts x {len(setups)} setups = {calls} model calls")
    if a.dry_run or not a.yes:
        print("example command:", " ".join(repr(x) if " " in x else x for x in command(setups[0], prompts[0]["prompt"], a.model))[:300], "...")
        print("Nothing was run. Add --yes to call the model.")
        return
    os.makedirs(a.out, exist_ok=True)
    workdir = tempfile.mkdtemp(prefix="bionic-eval-")           # empty project: no CLAUDE.md, no settings
    for setup in setups:
        path = os.path.join(a.out, setup.replace("+", "_") + ".jsonl")
        with open(path, "w", encoding="utf-8") as f:
            for p in prompts:
                t0 = time.time()
                try:
                    r = subprocess.run(command(setup, p["prompt"], a.model), capture_output=True, text=True,
                                       encoding="utf-8", timeout=a.timeout, cwd=workdir)
                    texts = assistant_texts(r.stdout)
                    err = "" if texts else (r.stdout[-300:] + r.stderr[-300:])
                except subprocess.TimeoutExpired:
                    texts, err = [], "timeout"
                row = {"id": p["id"], "category": p["category"], "setup": setup, "first": texts[0] if texts else "",
                       "final": texts[-1] if texts else "", "messages": len(texts), "seconds": round(time.time() - t0, 1), "error": err}
                f.write(json.dumps(row, ensure_ascii=False) + "\n")
                f.flush()
                print(f"{setup:11} {p['id']:12} messages={len(texts)} {'ERROR ' + err[:80] if err else 'ok'}")
    print("done. Score with: python evals/score.py", a.out)


if __name__ == "__main__":
    main()
