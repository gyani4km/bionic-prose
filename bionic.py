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

if __name__ == "__main__":
    src = open(sys.argv[1]).read() if len(sys.argv) > 1 else sys.stdin.read()
    sys.stdout.write(convert(src))
