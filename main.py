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
    # Enforce the competition's gate in-code, so a future edit that breaks
    # it fails loudly instead of silently submitting an invalid entry.
    if not (1 <= len(LINE) <= 140) or "\n" in LINE or not LINE.strip():
        raise SystemExit("entry line fails the 1-140 char single-line gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
