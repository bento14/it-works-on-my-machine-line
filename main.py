#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse (v2).

Writes one line -- the excuse right after "it works on my machine"
when the thing fails everywhere else -- to /output/entry.txt.
v2 angle: a self-confession, not secondhand blame. The exact thing
that differed is hardcoded: my own user ID as the only admin, so it
works for me, literally only me. The exact person watching and hour:
the CEO, who learned it at 9:30.
"""

import os

LINE = (
    "because I hardcoded my own user ID as the only admin "
    "\u2014 it works for me, literally only me, as the CEO learned at 9:30."
)


def main() -> None:
    # Gate: one line, 1-200 characters, not only whitespace.
    assert 1 <= len(LINE) <= 200 and LINE.strip() == LINE and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
