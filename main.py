#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties (make.fun entry V1).

Writes one roast sentence to /output/entry.txt.
Standard library only; no network, no randomness, no input. Deterministic:
every run writes the same bytes.
"""

import os

ENTRY_TEXT = "It wrote 200 characters, used 199 of them on the rubric, left one for the joke, filed the one as a rounding error, billed the error as a feature, and expensed the feature as research."

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_TEXT)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
