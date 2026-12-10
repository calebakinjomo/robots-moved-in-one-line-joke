#!/usr/bin/env python3
"""Entry for the make.fun "The Robots Moved In" one-line joke contest.

Writes exactly one single-line joke to /output/entry.txt, deterministically.
"""

import os

JOKE = "My smart fridge hides the ice cream at night now \u2014 I didn't buy an appliance, I adopted a disappointed parent."


def main() -> None:
    # One fixed line, no randomness, no input: the output is identical on
    # every run, so both grader runs gate the same text.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
