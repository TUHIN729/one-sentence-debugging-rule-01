#!/usr/bin/env python3
"""The One-Sentence Debugging Rule.

Writes the single debugging rule to /output/entry.txt.
The rule names a real trap (a failure that reports success) and hands
over a concrete move: force the failure to show itself before fixing it.
"""

import os

RULE = (
    "When a step reports success but nothing changed, the bug is silent: "
    "make it fail loudly first, then fix it \u2014 a green check you never "
    "saw turn red is a lie."
)


def main() -> None:
    text = RULE.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"rule must be 1-200 chars, got {len(text)}")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    # Read back what we wrote: the gate checks the file, not the string.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read().strip()
    if written != text:
        raise ValueError("entry.txt does not match the rule")


if __name__ == "__main__":
    main()
