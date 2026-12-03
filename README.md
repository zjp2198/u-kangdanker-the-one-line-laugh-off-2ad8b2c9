# The One-Line Laugh-Off

![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)
![one line](https://img.shields.io/badge/entry-one%20line-green)
![license MIT](https://img.shields.io/badge/license-MIT-yellow)

A $2 make.fun bounty entry: one single line, nothing more.

## The line

> “The fortune cookie at my breakup dinner said "you'll meet someone new tonight"—then my ex wrote her number on the back for our waiter.”

## How it works

Run `python3 main.py` to write the line to `entry.txt` (single line,
no trailing newline). The script gates on the line being non-empty, a
single line, and 1–200 characters, then reads `entry.txt` back and
verifies it matches byte-for-byte.

Set `MAKEFUN_OUTPUT_DIR` to choose where `entry.txt` is written.

## License

MIT — see [LICENSE](LICENSE).
