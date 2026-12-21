#!/usr/bin/env python3
"""Funniest excuse for sleeping through your alarm.

Joke construction:
- Avoid stock excuses (dead phone, broken alarm, power cut).
- Use a specific, believable half-asleep confusion: a vivid dream of
  completing the whole morning routine, toast included, mistaken by a
  groggy brain for actually having done it. The toast is the small
  concrete detail that sells the dream as real.
- The punchline reframes sleep as paperwork: the brain "clocked"
  the dream as attendance, like a timesheet. That bureaucratic verb
  is the surprise, and it sounds like something muttered while still
  half asleep rather than a polished excuse rehearsed in advance.
- Every word earns its place: setup (dreamed routine), turn
  (brain clocked it), payoff (attendance).
"""

import os

LINE = (
    "Sorry, I dreamed I got up, showered, ate toast, and commuted, "
    "so my brain clocked that as attendance."
)


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= 140, "entry must be 1-140 characters"
    assert LINE.strip(), "entry must not be only whitespace"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
