#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line.

Writes a single one-line ice pitch to a penguin to /output/entry.txt.
Stdlib only, deterministic, no network access.
"""

import os

LINE = (
    "Sir, the ice under your feet is free \u2014 this cube is hand-chipped, "
    "single-origin, and personally insulted by a walrus, "
    "so the whole rookery will want your supplier's number."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
