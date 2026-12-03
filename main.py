#!/usr/bin/env python3
"""The One-Line Laugh-Off — $2 make.fun bounty entry.

Writes a single one-line joke to entry.txt and verifies it.
"""

import os
import sys

LINE = "“The fortune cookie at my breakup dinner said \"you'll meet someone new tonight\"—then my ex wrote her number on the back for our waiter.”"


def main() -> int:
    line = LINE

    # Gate: non-empty, a single line, 1-200 characters.
    if not line:
        print("gate failed: line is empty", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("gate failed: line must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(line) <= 200:
        print(f"gate failed: line length {len(line)} not in 1-200", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")

    # Write with no trailing newline.
    with open(entry_path, "w", encoding="utf-8", newline="") as f:
        f.write(line)

    # Read back and verify byte-for-byte.
    with open(entry_path, "r", encoding="utf-8", newline="") as f:
        back = f.read()
    if back != line:
        print("verification failed: entry.txt does not match the line", file=sys.stderr)
        return 1

    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
