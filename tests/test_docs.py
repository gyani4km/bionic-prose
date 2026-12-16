#!/usr/bin/env python3
"""Docs tests: every formatted example we publish must be correct, and examples must match the converter."""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
from bionic import convert, check

def read(rel):
    return open(os.path.join(ROOT, rel), encoding="utf-8", newline="").read().replace("\r\n", "\n")

results = []
def expect(name, cond, detail=""):
    results.append(cond)
    print(("ok   " if cond else "FAIL ") + name + (f"\n       {detail}" if not cond else ""))

style = read(".claude/output-styles/bionic-prose.md")
skill = read("skills/bionic-prose/SKILL.md")

# 1. The cheat sheet in the output style must be error-free.
cheat = "\n".join(re.sub(r"^- [0-9-]+ letters: ", "", l) for l in style.split("\n") if re.match(r"^- [0-9-]+ letters:", l))
errs = check(cheat)
expect("output style cheat sheet is correct", len(cheat.split()) > 100 and not errs, str(errs[:3]))

# 2. The SKILL.md example output equals what the converter produces for its input.
m_in = re.search(r"^Input: `(.+)`$", skill, re.M)
m_out = re.search(r"^Output: `(.+)`$", skill, re.M)
expect("SKILL.md example matches converter", bool(m_in and m_out) and convert(m_in.group(1)) == m_out.group(1),
       f"converter gave: {convert(m_in.group(1)) if m_in else None}")

# 3. Every 'Right' form in the counting-traps table is correct.
section = skill.split("## Counting traps")[1].split("## Never touch")[0]
rights = []
for row in section.split("\n"):
    cells = [c.strip() for c in row.strip().strip("|").split("|")]
    if len(cells) >= 3 and cells[0].startswith("`") and "**" in cells[1]:
        rights += re.findall(r"`([^`]+)`", cells[1])
errs = check(" ".join(rights))
expect(f"counting-traps 'Right' forms are correct ({len(rights)} forms)", len(rights) >= 5 and not errs, str(errs[:3]))

# 4. The rule-table examples in SKILL.md are correct.
ex = " ".join(re.findall(r"`(\*\*[^`]+)`", section.split("| Wrong")[0] + skill.split("## The rule")[1].split("Edge rules")[0]))
errs = check(ex)
expect("SKILL.md rule-table examples are correct", len(ex) > 40 and not errs, str(errs[:3]))

# 4b. The one-line pitch example at the top of SKILL.md.
m = re.search(r"^Example: `(.+)`$", skill, re.M)
errs = check(m.group(1)) if m else ["pitch example line not found"]
expect("SKILL.md pitch example is correct", bool(m) and not errs, str(errs[:3]))

# 5. examples/demo.md: the rendered section equals the converter output for the plain input.
demo = read("examples/demo.md")
plain = re.search(r"## Plain input\n\n```text\n(.*?)\n```", demo, re.S)
rendered = re.search(r"## Rendered output\n\n(.*?)\n\nNote that", demo, re.S)
expect("demo.md rendered output matches converter", bool(plain and rendered) and convert(plain.group(1)) == rendered.group(1),
       "regenerate with: python scripts/build_demo.py")

# 6. README before/after/light lines equal what the converter produces.
readme = read("README.md")
bl = re.search(r"\*\*Before\*\*\n\n> (.+)\n", readme)
af = re.search(r"\*\*After\*\* \(full mode\)\n\n> (.+)\n", readme)
lt = re.search(r"less bold to look at:\n\n> (.+)\n", readme)
expect("README after/light examples match converter",
       bool(bl and af and lt) and convert(bl.group(1)) == af.group(1) and convert(bl.group(1), light=True) == lt.group(1),
       "regenerate the README examples with the converter")

# 7. Formatted forms inside the README master prompt are correct.
prompt = readme.split("## Master prompt")[1].split("```text")[1].split("```")[0]
forms = re.findall(r"\*\*[A-Za-z]+\*\*[A-Za-z']*", prompt)
errs = check(" ".join(forms))
expect(f"README master prompt forms are correct ({len(forms)} forms)", len(forms) >= 4 and not errs, str(errs[:3]))

print(f"{sum(results)}/{len(results)} passed")
sys.exit(0 if all(results) else 1)
