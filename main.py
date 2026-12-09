#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun bounty entry.

Writes a single-line cat description to /output/entry.txt.
Pure standard library, fully deterministic.
"""

import os

ENTRY = (
    "My cat has one job \u2014 3 a.m. alarm clock with no snooze button \u2014 "
    "and she performs it flawlessly, on my chest, every single night."
)

# Bounty gate: the entry must be a single line of at most 200 characters.
assert "\n" not in ENTRY and len(ENTRY) <= 200, "entry violates the one-line / 200-char gate"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
