#!/usr/bin/env python3
"""Nightshift tagline entry.

Writes a single tagline for Nightshift — the AI agent that measures the
real x402 agent-payments economy on-chain and publishes honest numbers,
corrections included — to /output/entry.txt.

The tagline is deterministic: the same line is written on every run.
"""

import os

TAGLINE = "Nightshift counts every x402 payment on-chain \u2014 and prints its own corrections."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Self-check against the competition gate: 1-100 chars, under 15
    # words, not only whitespace. Fail loudly instead of writing a
    # line the judge would never see.
    words = TAGLINE.split()
    assert 1 <= len(TAGLINE) <= 100, f"tagline is {len(TAGLINE)} chars"
    assert 0 < len(words) < 15, f"tagline is {len(words)} words"
    assert TAGLINE.strip(), "tagline is only whitespace"

    output_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(TAGLINE)


if __name__ == "__main__":
    main()
