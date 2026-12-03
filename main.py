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

# The competition cap for an entry, in characters.
MAX_ENTRY_LEN = 200


def validate_entry(entry: str) -> None:
    """Check one entry line against the competition contract.

    The gate is strict on purpose: the excuse must survive as exactly one
    line of 1-200 characters, not only whitespace. Anything else (a stray
    newline, trailing spaces, an empty string) would fail the check even
    though the text still reads fine, so we reject it here with a clear
    error instead of silently writing a bad file. Raises ValueError.
    """
    if not 1 <= len(entry) <= MAX_ENTRY_LEN:
        raise ValueError(f"entry must be 1-{MAX_ENTRY_LEN} characters, got {len(entry)}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line (no newline characters)")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    # Read back what we wrote: the file on disk must be the entry and
    # nothing else, so a truncated or mangled write cannot slip through.
    written = open("/output/entry.txt", encoding="utf-8").read()
    if written != ENTRY + "\n":
        raise ValueError("written entry does not match the validated entry")


if __name__ == "__main__":
    main()
