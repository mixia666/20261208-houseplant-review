#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You.

Writes the one-line review to /output/entry.txt (and prints it).
Deterministic, standard library only, no network, no randomness.
"""

import os

REVIEW = (
    "You water me like a rumor \u2014 rarely, and only when guests are coming. "
    "I grew anyway: out of spite, leaning toward the one window you haven't buried in laundry."
)


def main() -> None:
    text = REVIEW.strip()
    assert 1 <= len(text) <= 199, f"entry must be 1-199 chars, got {len(text)}"
    assert text.strip() == text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)
    print(f"({len(text)} characters)")


if __name__ == "__main__":
    main()
