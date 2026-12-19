#!/usr/bin/env python3
"""Houseplant's One-Line Complaint: Comedy Sprint entry (v3).

Prints one short, funny line: the text a houseplant sends its owner
after being forgotten for a week without water. The line is validated
(one line, plain ASCII text, at most 155 characters and 155 bytes --
the contest gate is 160, kept with a 5-unit safety margin on both
counts), written to /output/entry.txt when possible (falling back to
entry.txt next to this script), read back to verify it landed intact,
and echoed to stdout.
"""

import os
import sys

ENTRY = (
    "You brought home a new plant, named him Kevin, and said "
    "'meet your brother.' Day 7, no water. He's next."
)

GATE = 160
MAX_CHARS = GATE - 5
MAX_BYTES = GATE - 5


def validate(line: str) -> None:
    """Raise ValueError unless the line is a valid one-line entry."""
    if not line or line != line.strip():
        raise ValueError("entry must be non-empty with no surrounding space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if "  " in line or "\t" in line:
        raise ValueError("entry must use single spaces, no tabs")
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


def write_entry(path: str) -> None:
    """Write the entry to path and read it back to verify it landed."""
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    with open(path, encoding="utf-8") as handle:
        if handle.read() != ENTRY + "\n":
            raise ValueError("written entry does not match the validated line")


def main() -> int:
    validate(ENTRY)
    path = output_path()
    try:
        write_entry(path)
    except OSError:
        # /output looked writable but the write failed (full disk, race):
        # fall back to entry.txt beside the script instead of crashing.
        fallback = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "entry.txt"
        )
        if fallback == path:
            raise
        write_entry(fallback)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
