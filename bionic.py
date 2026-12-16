#!/usr/bin/env python3
"""Convert text to Bold + Caps Hybrid prose (Markdown). Zero dependencies.

Usage:  echo "Your text here" | python3 bionic.py
        python3 bionic.py file.md > file.bionic.md
        python3 bionic.py --light file.md      # light mode: function words stay plain
        python3 bionic.py --check reply.md     # audit already formatted text (add --light for light mode)
"""
import re, sys

APOS = "['’]"
WORD_RE = rf"[A-Za-z]+(?:{APOS}[A-Za-z]+)*"
EXTS = "py|md|js|ts|tsx|jsx|json|html|css|sh|txt|yml|yaml|png|jpg|gif|csv|toml|mdc|ps1|exe|cfg|ini|log|lock|xml|svg|pdf"

# Things that must never be touched, tried before any word.
PROTECT = (
    r"`[^`]*`"                                   # inline code
    r"|https?://\S+"                             # URLs
    r"|\[[^\]]*\]\([^)]*\)"                      # markdown links
    r"|<!--.*?-->|</?[A-Za-z][^<>\n]*>"          # HTML comments and tags
    r"|&#?\w+;"                                  # HTML entities
    r"|[\w.~-]*/[\w./~-]+"                       # paths
    rf"|(?<![\w.])\.?[\w-]+\.(?:{EXTS})\b"       # file names: bionic.py, SKILL.md
    r"|(?<![\w.])\.[A-Za-z][\w-]*"               # dot names: .claude, .gitignore
    r"|(?<!\w)--?[A-Za-z][\w-]*"                 # CLI flags: --check, -v
)
DONE = rf"\*\*[A-Za-z]+\*\*(?:[A-Za-z]|{APOS}(?=[A-Za-z]))+"   # already formatted word: **BI**onic
PAIR = r"\*\*[^*]+\*\*"                                      # existing bold span
OPEN = r"\*\*[^*]*$"                                         # bold that continues on the next line

LIGHT_SKIP = frozenset("a an the and or but nor so yet of to in on at by for with from as is are was were be been am it its this that these those i you he she we they me him her us them my your his our their do does did has have had not no can will would".split())

SEPARATOR = re.compile(r"^\s*\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)*\|?\s*$")


def cut(n):
    return 1 if n <= 3 else 2 if n <= 6 else 3 if n <= 9 else n // 2


def word(w, light=False):
    if light and w.lower() in LIGHT_SKIP:   # light mode: function words stay plain
        return w
    letters = [i for i, c in enumerate(w) if c.isalpha()]
    n = len(letters)
    if n < 2 or w.isupper():          # one-letter words and acronyms stay plain
        return w
    k = letters[cut(n) - 1] + 1
    return f"**{w[:k].upper()}**{w[k:]}"


def is_table_header(lines, i):
    """A table row directly followed by a separator row is a header: never formatted."""
    return (lines[i].lstrip().startswith("|") and i + 1 < len(lines)
            and lines[i + 1].lstrip().startswith("|") and bool(SEPARATOR.match(lines[i + 1])))


def skip_line(lines, i, fenced):
    s = lines[i].lstrip()
    return fenced or s.startswith("#") or is_table_header(lines, i)


TOKEN = re.compile(rf"{PROTECT}|{DONE}|{PAIR}|(?P<open>{OPEN})|(?P<w>{WORD_RE})")


def convert(text, light=False):
    out, fenced, in_bold = [], False, False
    lines = text.split("\n")
    for i, line in enumerate(lines):
        if line.lstrip().startswith("```"):
            fenced = not fenced
            out.append(line)
            continue
        if skip_line(lines, i, fenced):
            out.append(line)
            continue
        prefix = ""
        if in_bold:                                  # inside a bold span from an earlier line
            j = line.find("**")
            if j < 0:
                out.append(line)
                continue
            prefix, line, in_bold = line[:j + 2], line[j + 2:], False

        def sub(m):
            nonlocal in_bold
            if m.group("open") is not None:
                in_bold = True
                return m.group()
            return word(m.group("w"), light) if m.group("w") else m.group()

        out.append(prefix + TOKEN.sub(sub, line))
    return "\n".join(out)


CHECK = re.compile(
    rf"{PROTECT}"
    rf"|\*\*(?P<b>[A-Za-z]+)\*\*(?P<t>[A-Za-z]*(?:{APOS}[A-Za-z]+)*)"
    rf"|{PAIR}|(?P<open>{OPEN})|(?P<p>{WORD_RE})")


def _scan(text, light=False):
    """Scan formatted text. Returns (errors, warnings, words): lists of (line_no, message) and the
    number of words that should be formatted (formatted ones plus unformatted ones).

    Errors: wrong prefix length, lowercase prefix, unformatted word, or a tiny word (3 letters or
    fewer) that is bold from end to end. Warnings: longer whole-word bold, which is usually
    deliberate emphasis such as **Disable** and is not a violation of the prefix rule."""
    errors, warnings, words = [], [], 0
    fenced, in_bold = False, False
    lines = text.split("\n")
    for i, line in enumerate(lines):
        no = i + 1
        if line.lstrip().startswith("```"):
            fenced = not fenced
            continue
        if skip_line(lines, i, fenced):
            continue
        if in_bold:
            j = line.find("**")
            if j < 0:
                continue
            line, in_bold = line[j + 2:], False
        for m in CHECK.finditer(line):
            if m.group("open") is not None:
                in_bold = True
            elif m.group("b") is not None:
                b, t = m.group("b"), m.group("t")
                words += 1
                n = len(b) + len(re.sub(r"[^A-Za-z]", "", t))
                if not t:                      # whole word bold
                    msg = f"whole word bold: **{b}**"
                    (errors if n <= 3 else warnings).append((no, msg))
                elif not b.isupper():
                    errors.append((no, f"prefix not uppercase: **{b}**{t}"))
                elif len(b) != cut(n):
                    errors.append((no, f"wrong prefix length: **{b}**{t} has {n} letters, expected {cut(n)} bold, got {len(b)}"))
            elif m.group("p") is not None:
                w = m.group("p")
                if light and w.lower() in LIGHT_SKIP:
                    continue
                if len(re.sub(r"[^A-Za-z]", "", w)) >= 2 and not w.isupper():
                    words += 1
                    errors.append((no, f"not formatted: {w}"))
    return errors, warnings, words


def audit(text, light=False):
    """Returns (errors, warnings), each a list of (line_no, message)."""
    e, w, _ = _scan(text, light)
    return e, w


def stats(text, light=False):
    """Returns {"words": n, "errors": n, "warnings": n} for scoring."""
    e, w, n = _scan(text, light)
    return {"words": n, "errors": len(e), "warnings": len(w)}


def check(text, light=False):
    """Errors only (what the Stop hook acts on)."""
    return audit(text, light)[0]


if __name__ == "__main__":
    # Always UTF-8 and keep line endings as they are, so emoji and CRLF files survive on Windows.
    sys.stdout.reconfigure(encoding="utf-8", newline="")
    sys.stdin.reconfigure(encoding="utf-8", newline="")
    light = "--light" in sys.argv
    args = [a for a in sys.argv[1:] if a not in ("--check", "--light")]
    src = open(args[0], encoding="utf-8", newline="").read() if args else sys.stdin.read()
    if "--check" in sys.argv:
        errs, warns = audit(src, light)
        for no, msg in errs:
            print(f"line {no}: {msg}")
        for no, msg in warns:
            print(f"line {no}: warning: {msg} (emphasis; bold is meant for prefixes)")
        print(f"{len(errs)} problem(s), {len(warns)} warning(s)")
        sys.exit(1 if errs else 0)
    sys.stdout.write(convert(src, light))
