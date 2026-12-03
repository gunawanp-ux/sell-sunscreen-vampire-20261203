#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — make.fun one-line entry.

Writes the entry line to /output/entry.txt, enforcing the competition gate:
1-199 characters, a single line, not only whitespace.
"""

import os

LINE = "Sun's out, fangs out \u2014 one dab of SPF 50 and you can finally join brunch instead of watching it through a window."

MAX_CHARS = 199
MIN_CHARS = 1


def main():
    line = LINE.strip()
    assert len(line) >= MIN_CHARS, "entry must be at least 1 character"
    assert "\n" not in line, "entry must be a single line"
    assert len(line) <= MAX_CHARS, (
        f"entry is {len(line)} characters, over the {MAX_CHARS} limit"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(f"Wrote {len(line)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
