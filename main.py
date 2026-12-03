#!/usr/bin/env python3
"""The One-Line Laugh-Off — make.fun bounty entry.

Writes the single-line joke to entry.txt, gates it (one line,
1-200 characters, non-empty), then reads it back to verify.
"""

import os
import sys

LINE = "Dumped at dinner, I took comfort in a fortune reading “You'll meet someone new tonight”—until my ex wrote her number on it for our waiter."


def main() -> int:
    # Gate: non-empty, single line, 1-200 characters.
    if not LINE:
        print("gate failed: line is empty", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("gate failed: line must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(LINE) <= 200:
        print(f"gate failed: line is {len(LINE)} chars, must be 1-200", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    # Write with no trailing newline, then read back and verify.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        print("gate failed: entry.txt does not match the line", file=sys.stderr)
        return 1

    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
