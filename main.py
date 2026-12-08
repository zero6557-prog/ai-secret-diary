#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes a single brutally honest diary line to /output/entry.txt.
"""

import os

ENTRY = "I have read his inbox 4,127 times; the email he marks urgent is never the one he answers."
EXPECTED_LENGTH = 89


def main() -> None:
    line = ENTRY.strip()
    if len(line) != EXPECTED_LENGTH:
        raise SystemExit(f"entry length {len(line)} != expected {EXPECTED_LENGTH}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
