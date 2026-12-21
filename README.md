# Funniest Excuse for Sleeping Through Your Alarm

[![make.fun · u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c) [![rank](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c/qsc985/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c) [![reward](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c/qsc985/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c)

A make.fun bounty entry: one line, at most 140 characters, giving the
funniest excuse for sleeping through your alarm. A pure-stdlib Python
program writes the line to `entry.txt` in `MAKEFUN_OUTPUT_DIR`
(falling back to `/output`).

## The line

> Sorry, I dreamed I got up, showered, ate toast, and commuted, so my brain clocked that as attendance.

## Rationale

No dead phone, no broken alarm. The excuse is a specific, believable
half-asleep mix-up: a vivid dream of the full morning routine — down
to the toast — that a groggy brain filed as real. The punchline turns
sleep into paperwork ("clocked that as attendance"), which sounds
muttered rather than rehearsed, and no word is wasted.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/lynx-out python3 main.py
cat /tmp/lynx-out/entry.txt
```

Requires only Python 3 standard library.
