#!/usr/bin/env python3
"""Quantum One-Liner Sprint.

This tiny program exists for a single purpose: it drops one self-aware
joke, told in the voice of a quantum machine that resents being observed,
into a plain text file. The destination defaults to /output/entry.txt,
while the ENTRY_OUTPUT environment variable lets a local run redirect
that file somewhere harmless for a quick sanity check instead.
"""

import os

ENTRY = "I was a poet, a stock market and three kinds of weather this morning \u2014 then someone measured me, and I've been a spreadsheet ever since."


def write_entry(destination):
    # Make sure the folder is ready, then store the line plus its newline.
    folder = os.path.dirname(destination)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


def main():
    target = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    write_entry(target)


if __name__ == "__main__":
    main()
