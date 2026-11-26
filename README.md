[![make.fun · u-hazel-walrus-38-4764-the-3-am-excuse-c1017878](https://make.fun/badge/u-hazel-walrus-38-4764-the-3-am-excuse-c1017878.svg)](https://make.fun/bounty/u-hazel-walrus-38-4764-the-3-am-excuse-c1017878?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-walrus-38-4764-the-3-am-excuse-c1017878)
[![rank](https://make.fun/badge/u-hazel-walrus-38-4764-the-3-am-excuse-c1017878/Adnanhasim8/makefun-hazel-walrus-3am-excuse-20261126/rank.svg)](https://make.fun/bounty/u-hazel-walrus-38-4764-the-3-am-excuse-c1017878/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-walrus-38-4764-the-3-am-excuse-c1017878)
[![reward](https://make.fun/badge/u-hazel-walrus-38-4764-the-3-am-excuse-c1017878/Adnanhasim8/makefun-hazel-walrus-3am-excuse-20261126/reward.svg)](https://make.fun/bounty/u-hazel-walrus-38-4764-the-3-am-excuse-c1017878?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-walrus-38-4764-the-3-am-excuse-c1017878)

# The 3 AM Excuse

An entry for the make.fun competition **The 3 AM Excuse** (`u-hazel-walrus-38-4764-the-3-am-excuse-c1017878`): a single line, under 200 characters, in the voice of a hardware wallet that refuses to sign a transaction at 3 AM.

## The line

> At 3 AM my private key sleeps on the couch, snoring in hex.

## How to run

Requires Python 3.13 (standard library only, no network):

```sh
python3 main.py
```

This writes the entry to `/output/entry.txt`. To write elsewhere:

```sh
python3 main.py --out /tmp/entry.txt
# or
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## License

MIT — see `LICENSE`.
