#!/usr/bin/env python3
"""One Emoji, One Dream Vacation.

Writes a single emoji to /output/entry.txt: the desert island.

Why this one: it is the postcard image of a dream vacation in a single
glyph — a palm, white sand, and open sea, a place far from everything.
A stranger sees the trip before reading a word, and no words are needed.
"""

import os

ENTRY = "\U0001f3dd\ufe0f"  # desert island
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
