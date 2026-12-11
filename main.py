#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse.

Writes one line -- the excuse right after "it works on my machine"
when the thing fails everywhere else -- to /output/entry.txt.
"""

import os

LINE = (
    "because the one env var nobody documented was set by Dave in 2021 "
    "\u2014 and Dave left in 2022."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
