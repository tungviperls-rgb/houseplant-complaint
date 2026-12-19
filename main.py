#!/usr/bin/env python3
"""Houseplant's One-Line Complaint: Comedy Sprint (v4).

Prints exactly one line: the text a houseplant sends its owner after
a week without water. Also writes the line to /output/entry.txt when
that directory is available, mirroring the previous entry's behaviour.
"""

import os

ENTRY = (
    "You refilled the cat's bowl twice today. Day 7, no water. "
    "I watched from the windowsill. He's thriving. I'm decor."
)


def main() -> None:
    print(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
