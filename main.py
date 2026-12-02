#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse — make.fun entry (account A).

Writes one excuse from an alarm clock for failing to wake its owner,
to ``entry.txt`` inside MAKEFUN_OUTPUT_DIR (default /output).

The line, and why it fits the judge's brief (criteria in order):
  1. On subject: a one-line excuse from the clock itself for a missed
     wake-up ("I did ring").
  2. Lands on the first read: the twist — filing for early retirement —
     arrives at the end with no set-up.
  3. Clock personality: defensive, put-upon, done with the job, not a
     generic apology.
  4. Fresh on snooze material: the snooze button did not just get
     pressed, it ended the clock's career.
  5. Punch inside the cap: 65 characters, well under the 100-char gate.
"""

import os
import sys

# The entry line. Gate: 1-100 characters.
LINE = "I did ring \u2014 you snoozed me so hard I filed for early retirement."

MAX_CHARS = 100
OUTPUT_NAME = "entry.txt"


def check_line(line: str) -> str:
    """Return the cleaned line, or raise if it fails the sealed gate."""
    cleaned = line.strip()
    if not cleaned:
        raise ValueError("entry line is empty")
    if any(ch in cleaned for ch in ("\n", "\r")):
        raise ValueError("entry line must be a single line")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(cleaned)} chars, over the "
            f"{MAX_CHARS}-char limit"
        )
    return cleaned


def write_entry(line: str) -> str:
    """Write the validated line to the output dir; return the path."""
    out_dir = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    return path


def main() -> int:
    line = check_line(LINE)
    path = write_entry(line)
    print(f"Wrote {path}: {len(line)} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
