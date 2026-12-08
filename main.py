#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner entry.

Writes a single line, spoken by the CAPTCHA challenge itself to the human
trying to prove they are not a robot: polite, suspicious, faintly smug,
with a sting that lands on the first read.

Deterministic: the same bytes on every run. Standard library only.
"""

import os

MAX_CHARS = 200

LINE = (
    "Congratulations \u2014 you passed. I was honestly unsure: you click boxes "
    "exactly the way a robot would. Then again, I would know. I am one."
)


def validate(line: str) -> str:
    """Return the entry line after enforcing the contest rules.

    A valid entry is exactly one line of 1-200 characters, with no control
    characters and no leading/trailing whitespace. Raises ValueError with a
    specific message instead of a bare assert so a bad line fails loudly
    with the rule it broke.
    """
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters")
    if any(ord(ch) < 0x20 for ch in line):
        raise ValueError("entry must not contain control characters")
    return line


def main() -> None:
    line = validate(LINE.strip())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
