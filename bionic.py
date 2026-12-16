#!/usr/bin/env python3
"""Convert text to Bold + Caps Hybrid Bionic Reading (Markdown). Zero dependencies.

Usage:  echo "Your text here" | python3 bionic.py
        python3 bionic.py file.md > file.bionic.md
"""
import re, sys

def cut(n):
    return 1 if n <= 3 else 2 if n <= 6 else 3 if n <= 9 else n // 2

def word(w):
    letters = [i for i, c in enumerate(w) if c.isalpha()]
    n = len(letters)
    if n < 2 or w.isupper():          # one-letter words and acronyms stay plain
        return w
    k = letters[cut(n) - 1] + 1
    return f"**{w[:k].upper()}**{w[k:]}"

TOKEN = re.compile(r"`[^`]*`|https?://\S+|\[[^\]]*\]\([^)]*\)|\*\*[^*]+\*\*|[\w.~-]*/[\w./~-]+|[A-Za-z]+(?:'[A-Za-z]+)*")

def convert(text):
    out, fenced = [], False
    for line in text.split("\n"):
        if line.lstrip().startswith("```"):
            fenced = not fenced
            out.append(line)
        elif fenced or line.lstrip().startswith("#"):
            out.append(line)
        else:
            out.append(TOKEN.sub(lambda m: word(m.group()) if re.fullmatch(r"[A-Za-z]+(?:'[A-Za-z]+)*", m.group()) else m.group(), line))
    return "\n".join(out)

CHECK = re.compile(
    r"`[^`]*`|https?://\S+|\[[^\]]*\]\([^)]*\)|[\w.~-]*/[\w./~-]+"
    r"|\*\*(?P<b>[A-Za-z]+)\*\*(?P<t>[A-Za-z]*(?:'[A-Za-z]+)*)"
    r"|\*\*[^*]+\*\*|(?P<p>[A-Za-z]+(?:'[A-Za-z]+)*)")

def check(text):
    """Audit already-formatted text. Returns a list of (line_no, problem) tuples."""
    problems, fenced = [], False
    for no, line in enumerate(text.split("\n"), 1):
        if line.lstrip().startswith("```"):
            fenced = not fenced
            continue
        if fenced or line.lstrip().startswith("#"):
            continue
        for m in CHECK.finditer(line):
            if m.group("b") is not None:
                b, t = m.group("b"), m.group("t")
                n = len(b) + len(re.sub(r"[^A-Za-z]", "", t))
                if not t:                      # whole word bold: emphasis or an error
                    problems.append((no, f"whole word bold: **{b}** (fine only if it is deliberate emphasis)"))
                elif not b.isupper():
                    problems.append((no, f"prefix not uppercase: **{b}**{t}"))
                elif len(b) != cut(n):
                    problems.append((no, f"wrong prefix length: **{b}**{t} has {n} letters, expected {cut(n)} bold, got {len(b)}"))
            elif m.group("p") is not None:
                w = m.group("p")
                letters = len(re.sub(r"[^A-Za-z]", "", w))
                if letters >= 2 and not w.isupper():
                    problems.append((no, f"not formatted: {w}"))
    return problems

if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--check"]
    src = open(args[0]).read() if args else sys.stdin.read()
    if "--check" in sys.argv:
        found = check(src)
        for no, msg in found:
            print(f"line {no}: {msg}")
        print(f"{len(found)} problem(s)")
        sys.exit(1 if found else 0)
    sys.stdout.write(convert(src))
