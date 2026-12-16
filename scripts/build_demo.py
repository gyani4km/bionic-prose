#!/usr/bin/env python3
"""Regenerate examples/demo.md from the plain input below, using the real converter.
Never edit the rendered section by hand: tests/test_docs.py checks it against the converter."""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from bionic import convert

PLAIN = (
    "The service reads incoming events from a message queue, validates each payload against the `events.v2` schema, "
    "and writes accepted records to a partitioned table.\n\n"
    "Latency stays low because the consumer batches writes and retries transient errors with exponential backoff. "
    "If the error rate exceeds the configured threshold, the pipeline pauses and alerts the on-call engineer."
)

doc = f"""# Demo: a technical sample in Bold + Caps Hybrid

## Plain input

```text
{PLAIN}
```

## Rendered output

{convert(PLAIN)}

Note that `events.v2` (inline code) and the one-letter word "a" are left untouched.

## Light mode (function words stay plain)

{convert(PLAIN, light=True)}

## Raw prompt used

```text
bionic on

Rewrite the two paragraphs below in Bold + Caps Hybrid using the bionic-prose skill. Keep inline code untouched.

<paragraph 1>
<paragraph 2>
```

Replace `<paragraph 1>` and `<paragraph 2>` with the plain input above.
"""
open(os.path.join(ROOT, "examples", "demo.md"), "w", encoding="utf-8", newline="\n").write(doc)
print("wrote examples/demo.md")
