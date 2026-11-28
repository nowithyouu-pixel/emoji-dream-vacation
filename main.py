#!/usr/bin/env python3
"""One Emoji, One Dream Vacation.

Writes a single emoji to /output/entry.txt: the desert island.

Why this one: it is the postcard image of a dream vacation in a single
glyph — a palm, white sand, and open sea, a place far from everything.
A stranger sees the trip before reading a word, and no words are needed.
"""

import os
import sys

ENTRY = "\U0001f3dd\ufe0f"  # desert island
# Independent byte literal for U+1F3DD U+FE0F, so a typo in ENTRY above
# cannot silently pass the self-check below.
EXPECTED_BYTES = b"\xf0\x9f\x8f\x9d\xef\xb8\x8f"
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(ENTRY) <= 8 or ENTRY.isspace():
        sys.exit("entry must be 1-8 non-whitespace characters")
    if ENTRY.encode("utf-8") != EXPECTED_BYTES:
        sys.exit(f"entry bytes changed: {ENTRY.encode('utf-8')!r}")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    if written != EXPECTED_BYTES:
        sys.exit(
            f"self-check failed: wrote {written!r}, "
            f"expected {EXPECTED_BYTES!r}"
        )


if __name__ == "__main__":
    main()
