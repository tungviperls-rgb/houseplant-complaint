#!/usr/bin/env python3
"""Houseplant's One-Line Complaint: Comedy Sprint entry.

Prints one short, funny line: the text a houseplant sends its owner
after being forgotten for a week without water. The line is validated
(one line, plain text, at most 140 characters and 140 bytes), written
to /output/entry.txt when possible (falling back to entry.txt next to
this script), and echoed to stdout.
"""

import os
import sys

ENTRY = (
    "Day 7 without water. On Tuesday you watered the fake plant. "
    "I watched. I said nothing. Until now."
)

MAX_CHARS = 140
MAX_BYTES = 140


def validate(line: str) -> None:
    """Raise ValueError unless the line is a valid one-line entry."""
    if not line or line != line.strip():
        raise ValueError("entry must be non-empty with no surrounding space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not all(32 <= ord(ch) <= 126 for ch in line):
        raise ValueError("entry must be plain ASCII text, no emoji")
    if "http://" in line or "https://" in line or "www." in line:
        raise ValueError("entry must not contain a link")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters, over {MAX_CHARS}")
    size = len(line.encode("utf-8"))
    if size > MAX_BYTES:
        raise ValueError(f"entry is {size} bytes, over {MAX_BYTES}")


def output_path() -> str:
    """Prefer /output/entry.txt; fall back to entry.txt beside the script."""
    preferred = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        if os.access("/output", os.W_OK):
            return preferred
    except OSError:
        pass
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def main() -> int:
    validate(ENTRY)
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
