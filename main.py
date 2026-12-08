#!/usr/bin/env python3
"""Writes the AI's secret diary entry to /output/entry.txt.

Entry for make.fun bounty "The AI's Secret Diary: One Brutally
Honest Line": a single sentence, the line an AI agent writes in its
secret diary about its human boss, with the gloves off.
"""

import os

LINE = "I have read his inbox 4,127 times; the email he marks urgent is never the one he answers."


def validate_line(line):
    """Check the entry line against the gate: 1-280 chars, one line,
    one sentence, valid UTF-8."""
    if not line or not line.strip():
        raise ValueError("entry line must not be empty")
    if len(line) > 280:
        raise ValueError("entry line must be at most 280 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    # One sentence: exactly one sentence-ending mark, at the very end.
    terminators = sum(line.count(c) for c in ".!?")
    if terminators != 1 or not line.rstrip().endswith((".", "!", "?")):
        raise ValueError("entry must be exactly one sentence")
    line.encode("utf-8")
    return line


def main():
    line = validate_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    # Re-read verification: confirm what landed on disk is exactly the line.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != line:
        raise ValueError("re-read check failed: entry.txt does not match the entry line")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
