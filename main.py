"""The Most Honest Warning Label for Humans.

A program/v1 entry. It writes exactly one line of plain text, a warning
label for the box of a human being, to /output/entry.txt. No network,
no input, no secrets, no randomness: the line is fixed in this file.
"""

import os

LINE = "Caution: rehearses the phone call, then panics when someone actually answers."
# 77 characters and 11 words, inside the gate of 1 to 180 characters
# and the brief limit of 25 words. It reads as a caution label first,
# then lands on a habit almost everyone recognises in themselves.


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
