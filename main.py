#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged.

Writes a single-sentence excuse for arriving late to a meeting to
/output/entry.txt. Deterministic: one hardcoded line, no network, no
randomness, no input. The line is 113 characters / 115 bytes, one
sentence, with the twist ("negotiating its return in a park standoff")
landing at the end.
"""

import os

ENTRY = (
    "Sorry I'm late \u2014 a goose stole my laptop bag and I spent forty "
    "minutes negotiating its return in a park standoff."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
