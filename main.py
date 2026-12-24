#!/usr/bin/env python3
"""Suitcase one-liner, rewritten by hand on 2026-12-24.

The suitcase's complaint is saved to entry.txt inside
$MAKEFUN_OUTPUT_DIR (grader: /output), after a gate check
on blankness and length.
"""
import os
import sys

COMPLAINT = (
    "You packed for a weekend, bought a ceramic owl, sat on me in "
    "the airport, and I've been unopened by the door for a week like "
    "evidence."
)
CEILING = 160


def check(text):
    if not text.strip():
        return "complaint is blank"
    if len(text) > CEILING:
        return f"complaint is {len(text)} chars, ceiling {CEILING}"
    return None


def save(text):
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(base, exist_ok=True)
    full = os.path.join(base, "entry.txt")
    blob = (text + "\n").encode("utf-8")
    with open(full, "wb") as fh:
        fh.write(blob)
    os.chmod(full, 0o644)
    with open(full, "rb") as fh:
        if fh.read() != blob:
            return "saved complaint failed readback"
    print(f"saved suitcase line, {len(text)} characters")
    return None


def run():
    error = check(COMPLAINT) or save(COMPLAINT)
    if error:
        print(error, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(run())
