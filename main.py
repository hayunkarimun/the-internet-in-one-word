#!/usr/bin/env python3
"""The Internet in One Word — @hayunkarimun entry.

One word for the whole internet: a vortex. You open it to check one
thing and it pulls you in — three hours later you emerge wondering
where the evening went. It sucks in time, attention, money and
common sense, and it never lets go.
"""

import os

WORD = "Vortex"


def validate(word: str) -> str:
    """A valid entry is one word: letters only, 1-30 chars, no spaces."""
    cleaned = word.strip()
    assert cleaned, "word must not be empty"
    assert cleaned.isalpha(), "entry must be a single word (letters only)"
    assert 1 <= len(cleaned) <= 30, "word must be 1-30 characters"
    return cleaned


def main() -> None:
    word = validate(WORD)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(word)


if __name__ == "__main__":
    main()
