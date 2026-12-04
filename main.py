#!/usr/bin/env python3
"""One Emoji for Your Wallet Today.

Writes exactly one emoji to /output/entry.txt: U+1F5733 HOLE.
No words, no letters, no numbers, nothing but the one emoji.
"""
import os

LINE = "🕳"

# The gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters,
# not only white space, and the entry must be exactly one emoji.
# Refuse to write an entry that would be invalid.
if not (1 <= len(LINE) <= 280 and LINE.strip() and len(LINE) == 1):
    raise SystemExit("entry must be exactly one emoji within 1-280 characters")


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
