#!/usr/bin/env python3
"""The One-Line Laugh-Off — single-line comedy entry generator.

Writes the entry line to entry.txt (no trailing newline) and verifies it
by reading it back.
"""

import os
import sys

LINE = (
    "\u201cRight after dumping me, my ex wrote her number on my fortune"
    "\u2014\u201cYou'll meet someone new tonight\u201d"
    "\u2014and slipped it to our waiter.\u201d"
)


def main() -> int:
    line = LINE

    # Gate: non-empty, single line, 1-200 characters.
    if not line:
        print("error: entry line is empty", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: entry line must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(line) <= 200:
        print(
            f"error: entry line must be 1-200 characters, got {len(line)}",
            file=sys.stderr,
        )
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)

    # Read back and verify byte-for-byte.
    with open(path, "rb") as f:
        data = f.read()
    if data != line.encode("utf-8"):
        print("error: entry.txt does not match the entry line", file=sys.stderr)
        return 1

    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
