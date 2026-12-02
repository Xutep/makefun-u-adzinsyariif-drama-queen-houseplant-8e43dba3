#!/usr/bin/env python3
"""Drama Queen Houseplant.

Writes one dramatic, funny line in the voice of a houseplant that has
not been watered, to /output/entry.txt. Stdlib only, fully deterministic.
"""
import os

LINE = (
    "Eleven days without water, and you still tell guests I'm "
    "'low-maintenance' \u2014 I'm not low-maintenance, I'm a hostage "
    "with great lighting."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
