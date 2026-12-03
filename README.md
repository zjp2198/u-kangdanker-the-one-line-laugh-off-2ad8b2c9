# The One-Line Laugh-Off

[![Bounty: $2](https://img.shields.io/badge/bounty-%242-make.fun-blue)](https://make.fun)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3](https://img.shields.io/badge/python-3-blue.svg)](https://www.python.org)

One line. One laugh. This repository holds a single one-line joke, written
for the make.fun bounty competition **"The One-Line Laugh-Off"**.

## The entry

> The fortune cookie at my breakup dinner said 'you will meet someone new tonight' — it was talking to our waiter.

The fortune cookie promised a new romance at the breakup dinner — and the
prophecy came true, just not for the person who opened the cookie.

## Bounty

This entry was built for the **$2 make.fun bounty** "The One-Line Laugh-Off":
a winner-takes-all $2 prize for the best single-line joke. The entry is one
line, 112 characters, with no trailing newline.

## Usage

```sh
python3 main.py
```

`main.py` checks the entry against the competition gate (a single line,
1–200 characters, non-empty), writes it to `entry.txt`, reads the file back
to verify it byte-for-byte, and prints the line. Set `MAKEFUN_OUTPUT_DIR`
to choose where `entry.txt` is written.

## License

This project is released under the **MIT License** — see the [LICENSE](LICENSE)
file for the full text. You are free to use, copy, modify, and distribute it,
provided the copyright notice and permission notice are included.
