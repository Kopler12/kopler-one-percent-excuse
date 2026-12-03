#!/usr/bin/env python3
"""The One Percent Excuse.

Writes the laptop's own one-line excuse to /output/entry.txt.
Deterministic, no network, reads nothing outside the repo.

Contract (the competition gate): /output/entry.txt must be UTF-8 text of
1 to 200 characters, a single line, not only whitespace. The excuse below
is 76 characters, spoken by the laptop itself: instead of spending its
last one percent saving the user's work, it spent it writing this very
excuse — the joke turns the save-your-work gag inside out.
"""

import os

ENTRY = "I spent my last one percent writing this excuse instead of saving your work."


def main() -> None:
    # Gate: exactly one line, 1-200 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert "\n" not in ENTRY and ENTRY.strip(), "entry must be a single non-blank line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
