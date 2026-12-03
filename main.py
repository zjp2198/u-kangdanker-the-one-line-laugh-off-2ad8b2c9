#!/usr/bin/env python3
"""The One-Line Laugh-Off — make.fun $2 bounty entry.

Writes the one-line joke to entry.txt, reads it back to verify,
and prints the line.
"""

import os
import sys

LINE = "Right after dumping me over lo mein, my ex handed the waiter my fortune—“you’ll meet someone new tonight”—with her number on the back."


def main() -> int:
    if not LINE:
        print("error: entry line is empty", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: entry line must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(LINE) <= 200:
        print("error: entry line must be 1-200 characters, got %d" % len(LINE), file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

    with open(path, "r", encoding="utf-8", newline="") as f:
        back = f.read()
    if back != LINE:
        print("error: entry.txt read-back mismatch", file=sys.stderr)
        return 1

    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
