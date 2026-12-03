#!/usr/bin/env python3
"""The One-Line Laugh-Off -- one-line joke entry generator.

Writes the entry line to ``entry.txt``, checks it against the
competition gate (a single line, 1-200 characters, non-empty),
reads the file back to verify it byte-for-byte, and prints the line.
"""

import os
import sys

ENTRY = "The fortune cookie at my breakup dinner said 'you will meet someone new tonight' — it was talking to our waiter."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    sys.exit(1)


def main():
    line = ENTRY

    # Gate: the entry must be a single non-empty line of 1-200 characters.
    if not line:
        fail("entry is empty")
    if "\n" in line or "\r" in line:
        fail("entry must be a single line")
    if not 1 <= len(line) <= 200:
        fail(f"entry must be 1-200 characters, got {len(line)}")

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)

    # Read back and verify: what is on disk must be exactly the line.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != line:
        fail("read-back verification failed: entry.txt does not match the entry")

    print(line)


if __name__ == "__main__":
    main()
