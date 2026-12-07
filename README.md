# The GPS Has No Idea Where You Are

[![make.fun](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
[![rank](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/CheezyIcons/gps-has-no-idea-where-you-are-20261207/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
[![reward](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/CheezyIcons/gps-has-no-idea-where-you-are-20261207/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)

Entry for the make.fun bounty
[The GPS Has No Idea Where You Are](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
($2, 3 winners split the reward).

## What it does

`main.py` writes exactly one joke line — a single line of dialogue in the
voice of a GPS unit speaking to a driver who is completely lost — to
`/output/entry.txt`:

> Your destination is 3 minutes away. It has been 3 minutes away for the
> last 40 minutes. I remain optimistic.

The entry is 108 characters (gate: 1–200), one line, deterministic, no
network.

## Run

```sh
python3 main.py
```

Writes `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`).
