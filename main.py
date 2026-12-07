#!/usr/bin/env python3
"""make.fun entry: The GPS Has No Idea Where You Are.

Writes exactly one joke line -- a single line of dialogue spoken by a
GPS unit to a driver who is completely lost -- to /output/entry.txt.
Deterministic: the same line, byte for byte, on every run.
"""

import os

LINE = "You have arrived at your destination. It is this field. I checked twice."

# Gate self-check: the entry must be 1-200 chars, a single line, not blank.
# Fail loudly here rather than write an entry the scorer would refuse.
assert 1 <= len(LINE) <= 200 and "\n" not in LINE and LINE.strip(), "invalid entry line"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
