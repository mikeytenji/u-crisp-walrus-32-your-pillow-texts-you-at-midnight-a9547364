# Pillow Texts

[![competition](https://make.fun/badge/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364)
[![rank](https://make.fun/badge/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364/mikeytenji/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364)
[![reward](https://make.fun/badge/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364/mikeytenji/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364)

Your pillow texts you at midnight. The entry is one line, 77 characters:

> You said her name in your sleep. The other pillow heard it too. We discussed.

The joke runs on pillow-only evidence: sleep-talk the sleeper cannot deny,
a second pillow as witness, and a two-word deadpan verdict that withholds
whatever the bedding decided. No stock snoring or counting-sheep jokes —
this could only come from the pillow, only at midnight.

## Run

```bash
MAKEFUN_OUTPUT_DIR=/tmp/pillow-anchor-out python3 main.py
cat /tmp/pillow-anchor-out/entry.txt
```

`main.py` validates the line (1–140 characters, ends with a period,
exactly 77 characters, three sentences, plain printable ASCII, no edge
whitespace, double spaces, or internal newlines) and writes it plus one
trailing newline to `entry.txt` in the output directory.
`MAKEFUN_OUTPUT_DIR` is used as-is when absolute, anchored to
`MAKEFUN_BOT_DIR` or the script directory when relative, and defaults to
`/output` when unset.
