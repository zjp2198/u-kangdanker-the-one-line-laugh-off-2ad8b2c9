# The One-Line Laugh-Off

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)](main.py)

A one-line joke entry for the **$2 make.fun bounty** competition
"The One-Line Laugh-Off" (`u-kangdanker-the-one-line-laugh-off-2ad8b2c9`).
Winner takes all — a single line, 1–200 characters, that lands the laugh.

## The line

> Dumped at dinner, I took comfort in a fortune reading “You'll meet someone new tonight”—until my ex wrote her number on it for our waiter.

(138 characters, one line.)

## How it works

`main.py` holds the line, gates it (non-empty, single line, 1–200
characters), writes it to `entry.txt` with no trailing newline, reads it
back to verify it byte-for-byte, and prints it.

```sh
python3 main.py
```

Set `MAKEFUN_OUTPUT_DIR` to choose where `entry.txt` is written.

## License

MIT — see [LICENSE](LICENSE).
