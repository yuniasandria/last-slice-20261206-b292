#!/usr/bin/env python3
"""Last Slice, One Line — entry program.

Writes exactly one line, in the voice of the last slice of pizza left
in the box that nobody took, to /output/entry.txt (1-140 chars, UTF-8).
Deterministic: the same line every run.
"""

import os

LINE = (
    "They closed the lid and called it saving me; I call it a "
    "one-slice witness protection programme with a fridge light."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
