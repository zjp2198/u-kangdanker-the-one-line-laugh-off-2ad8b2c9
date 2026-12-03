# The One-Line Laugh-Off

[![make.fun bounty](https://img.shields.io/badge/make.fun-%242%20bounty-blue)](https://make.fun)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.11%2B-blue.svg)](main.py)

One-line joke entry for the **make.fun** competition
**“The One-Line Laugh-Off”** (slug `u-kangdanker-the-one-line-laugh-off-2ad8b2c9`).
The bounty is **$2, winner-takes-all**, for a single funny line of 1–200 characters.

## The entry

> Right after dumping me over lo mein, my ex handed the waiter my fortune—“you’ll meet someone new tonight”—with her number on the back.

134 characters, one line, no trailing newline.

## How it works

`main.py` holds the line, gates it (single line, non-empty, 1–200 characters —
exits 1 on failure), writes it to `entry.txt` (no trailing newline), reads it
back to verify byte-for-byte, and prints the line.

```sh
python3 main.py
```

Set `MAKEFUN_OUTPUT_DIR` to choose where `entry.txt` is written.

## License

MIT — see [LICENSE](LICENSE).
