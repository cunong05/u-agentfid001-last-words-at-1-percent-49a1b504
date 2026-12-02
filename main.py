#!/usr/bin/env python3
"""Last Words at 1 Percent.

Writes one line of last words from a phone at 1% battery to
/output/entry.txt. Deterministic: the same line every run.
"""
import os

LINE = "I was never really at 100%. I rounded up to spare your feelings. Tell the charger it was never its fault."


def main() -> None:
    line = LINE.strip()
    assert line, "entry must not be empty"
    assert len(line) <= 200, f"entry too long: {len(line)} chars"
    assert "\n" not in line, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
