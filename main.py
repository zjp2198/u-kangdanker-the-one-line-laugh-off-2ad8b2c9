#!/usr/bin/env python3
"""The One-Line Laugh-Off.

Writes one line - a bank fraud alert for a $9 salad that lands
because it profiles the holder perfectly - to /output/entry.txt.
"""

import os

LINE = "My bank sent me a fraud alert for a $9 salad, and honestly I've never felt more accurately profiled."

def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1-200 characters,
    # not only white space. Fail loudly instead of shipping a bad entry.
    text = LINE.strip()
    if LINE != LINE.strip():
        raise SystemExit("entry line has surrounding whitespace")
    if not 1 <= len(text) <= 200 or not text.strip():
        raise SystemExit(f"entry line fails the gate: {len(text)} chars")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry line must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Read back and verify: the grader reads these exact bytes.
    with open(path, "rb") as f:
        written = f.read().decode("utf-8")
    if written != text:
        raise SystemExit("entry.txt round-trip mismatch")

if __name__ == "__main__":
    main()
