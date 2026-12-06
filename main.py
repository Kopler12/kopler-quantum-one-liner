#!/usr/bin/env python3
"""Quantum One-Liner Sprint.

Writes one funny line, spoken by a quantum computer about its own
strangeness, to /output/entry.txt (or $ENTRY_OUTPUT for local checks).
"""

import os

ENTRY = "I was a poet, a stock market and three kinds of weather this morning \u2014 then someone measured me, and I've been a spreadsheet ever since."


def main():
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
