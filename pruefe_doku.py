#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
pruefe_doku.py -- keeps the promise that DESIGN.md paragraph 6 makes.

DESIGN.md says: "demo prints the table from paragraph 6 character for character."
Until 2026-09-05 that was the only load-bearing claim of this repository which
nothing checked -- the CI called demo and compared the output to nothing. Right
beside it, README.md claimed the same output was also identical to CONCEPT.md
paragraph 1; it never was, and nobody noticed.

This script reads the quoted blocks out of the documents, runs demo and compares.
It finds the blocks by their heading, not by line numbers -- line numbers move,
and a checker that hangs on them eventually checks the wrong place.

Line endings are normalised to LF. On Windows Python prints CRLF while the files
are LF; without normalisation this checker would be red on the development
machine and green in CI. That is the difference between character accuracy and
byte accuracy, and the first one is what is meant.

Call:
    python3 pruefe_doku.py

Exit 0 = all quotes match. Exit 1 = at least one deviation.
"""

import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def read_lines(name):
    with open(os.path.join(HERE, name), "r", encoding="utf-8") as f:
        return f.read().replace("\r\n", "\n").split("\n")


def block_after(lines, marker, file):
    """The first ```-block after the line containing 'marker'."""
    start = None
    for i, z in enumerate(lines):
        if marker in z:
            start = i
            break
    if start is None:
        raise LookupError("%s: marker not found: %r" % (file, marker))

    open_fence = None
    for i in range(start, len(lines)):
        if lines[i].startswith("```"):
            open_fence = i
            break
    if open_fence is None:
        raise LookupError("%s: no code block after %r" % (file, marker))

    for i in range(open_fence + 1, len(lines)):
        if lines[i].startswith("```"):
            return lines[open_fence + 1:i], open_fence + 2   # 1-based line number
    raise LookupError("%s: code block after %r is never closed" % (file, marker))


def demo_output():
    r = subprocess.run(
        [sys.executable, os.path.join(HERE, "karenz.py"), "demo"],
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
    )
    if r.returncode != 0:
        raise RuntimeError("karenz.py demo ended with %d" % r.returncode)
    text = r.stdout.decode("utf-8").replace("\r\n", "\n")
    return text.rstrip("\n").split("\n")


def report(name, expected, observed, origin):
    if expected == observed:
        print("  OK      %s (%s, %d lines)" % (name, origin, len(expected)))
        return 0
    print("  DEVIATION  %s (%s)" % (name, origin))
    for i in range(max(len(expected), len(observed))):
        a = expected[i] if i < len(expected) else "<missing>"
        b = observed[i] if i < len(observed) else "<missing>"
        if a != b:
            print("      line %d" % (i + 1))
            print("        document : %r" % a)
            print("        program  : %r" % b)
    return 1


def main():
    print("=" * 46)
    print(" Documentation against output")
    print(" %s" % HERE)
    print("=" * 46)
    print("")

    output = demo_output()
    findings = 0

    # DESIGN.md paragraph 6: the full transcript, promised character for character.
    lines = read_lines("DESIGN.md")
    blk, no = block_after(lines, "Expected complete output", "DESIGN.md")
    findings += report("DESIGN.md par. 6, complete output",
                       blk, output, "DESIGN.md:%d" % no)

    # README.md: the same block, but shortened -- prompt line, blank line, then
    # the five data lines. Compared against the start of the real output.
    lines = read_lines("README.md")
    blk, no = block_after(lines, "python3 karenz.py demo", "README.md")
    while blk and (blk[0].startswith("$") or blk[0] == ""):
        blk = blk[1:]
        no += 1
    findings += report("README.md, demo excerpt",
                       blk, output[:len(blk)], "README.md:%d" % no)

    print("")
    print("=" * 46)
    if findings == 0:
        print(" ALL GREEN -- the quotes match the run")
        print("=" * 46)
        return 0
    print(" %d DEVIATION(S) -- document and program have drifted apart" % findings)
    print(" Repairing means: pull the document up to the run, not the checker.")
    print("=" * 46)
    return 1


if __name__ == "__main__":
    sys.exit(main())
