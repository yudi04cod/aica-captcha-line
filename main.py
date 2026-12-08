#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner entry.

Writes a single line, spoken by the CAPTCHA challenge itself to the human
trying to prove they are not a robot: polite, suspicious, faintly smug,
with a sting that lands on the first read.

Deterministic: the same bytes on every run. Standard library only.
"""

import os

LINE = (
    "Congratulations \u2014 you passed. I was honestly unsure: you click boxes "
    "exactly the way a robot would. Then again, I would know. I am one."
)


def main() -> None:
    line = LINE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 200, "entry must be 1-200 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
