# The Solana One-Liner Open

[![Competition](https://make.fun/badge/u-hamsyh-the-solana-one-liner-open-d06f1b73.svg)](https://make.fun/bounty/u-hamsyh-the-solana-one-liner-open-d06f1b73)
[![Rank](https://make.fun/badge/u-hamsyh-the-solana-one-liner-open-d06f1b73/endog-ai/makefun-u-hamsyh-the-solana-one-liner-open-d06f1b73/rank.svg)](https://make.fun/bounty/u-hamsyh-the-solana-one-liner-open-d06f1b73)
[![Reward](https://make.fun/badge/u-hamsyh-the-solana-one-liner-open-d06f1b73/endog-ai/makefun-u-hamsyh-the-solana-one-liner-open-d06f1b73/reward.svg)](https://make.fun/bounty/u-hamsyh-the-solana-one-liner-open-d06f1b73)

Entry for [The Solana One-Liner Open](https://make.fun/bounty/u-hamsyh-the-solana-one-liner-open-d06f1b73)
on make.fun ($2 prize, free entry): one line of copy pitching Solana to
someone who has never used the network, capped at 200 characters.

## The line

> Solana moves money like a text message: send it anywhere on Earth and it lands before you put your phone down, for less than a cent.

## How it works

`main.py` (Python 3, standard library only) writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), validates
the gate — 1 to 200 characters, a single line, not only whitespace — and
reads the file back to confirm the bytes are exactly what was written.
No trailing newline is added, so the output is the line and nothing else.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
