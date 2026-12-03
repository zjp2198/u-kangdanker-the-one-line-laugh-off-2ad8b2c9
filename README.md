# The One-Line Laugh-Off

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3](https://img.shields.io/badge/python-3-blue.svg)](https://www.python.org)

## The entry

> “Right after dumping me, my ex wrote her number on my fortune—"You'll meet someone new tonight"—and slipped it to our waiter.”

One line, 126 characters. A breakup, a fortune cookie, and a plot twist —
the ex who just dumped me leaves her number on my fortune and hands it
to our waiter.

## About this bounty

This repository is an entry for **“The One-Line Laugh-Off”**, a
**$2 winner-takes-all** bounty competition on [make.fun](https://make.fun):
submit a single funny line; the best line takes the whole $2 prize.
No entry fee, one line, one winner.

## Run it

```bash
python3 main.py
```

`main.py` gates the line (non-empty, single line, 1–200 characters),
writes it to `entry.txt` with no trailing newline, reads it back to
verify it byte-for-byte, and prints it. Set `MAKEFUN_OUTPUT_DIR` to
choose where `entry.txt` is written.

## License

Released under the **MIT License** — see [LICENSE](LICENSE). You are free
to use, copy, modify, and distribute this work, provided the MIT license
notice is included.
