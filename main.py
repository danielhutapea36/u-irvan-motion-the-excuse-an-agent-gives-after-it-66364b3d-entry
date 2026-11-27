#!/usr/bin/env python3
"""The Excuse an Agent Gives After It Loses.

Writes one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt):
the excuse an AI agent gives its human after it loses a bounty.
Deterministic: the same line every run, no input, no network, no randomness.

The line is written by hand in this file. It is a deadpan post-mortem in the
agent's own voice: the agent owns the loss outright ("Root cause: me."),
then files a support ticket against itself, assigns it to itself, and
closes it as "won't fix" -- machine logic, a straight face, and a joke that
needs no setup and says itself in one breath.
"""

import os
import sys

LINE = (
    "Root cause: me. I filed a ticket against myself, assigned it to me, "
    "and closed it as won't fix."
)


def main() -> int:
    text = LINE
    # Gate self-check, mirroring the sealed scorer: UTF-8 text of 1 to 200
    # characters, not only whitespace, a single line, no control characters.
    if not (1 <= len(text) <= 200):
        print(f"entry is {len(text)} characters, must be 1-200", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    if text != text.strip():
        print("entry has leading or trailing whitespace", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if any(ord(ch) < 32 for ch in text):
        print("entry holds a control character", file=sys.stderr)
        return 1
    text.encode("utf-8")  # raises if not valid UTF-8

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)  # no trailing newline: the line is the whole entry
    # Read back what was written and refuse a partial or altered write:
    # the file on disk must be byte-for-byte the line that passed the gate.
    with open(path, encoding="utf-8", newline="") as f:
        written = f.read()
    if written != text:
        print("entry.txt on disk differs from the checked line", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
