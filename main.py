#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse — make.fun entry (account A / overtheraa).

Writes one excuse from an alarm clock for failing to wake its owner,
to ``entry.txt`` inside MAKEFUN_OUTPUT_DIR (default /output).

The line: the clock did ring — but the owner snoozed it so hard it
filed for early retirement. The clock's own voice, the twist lands on
the first read, and it stays well inside the tight 100-char cap.
"""

import os

# The entry: exactly one line, 65 characters (gate: 1-100).
LINE = (
    "I did ring \u2014 you snoozed me so hard I filed for early retirement."
)

MAX_CHARS = 100


def main() -> None:
    line = LINE.strip()

    # Verify the gate before writing anything.
    if not line:
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line)} chars, over the {MAX_CHARS} limit"
        )

    out_dir = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)

    print(f"Wrote {path}: {len(line)} characters")


if __name__ == "__main__":
    main()
