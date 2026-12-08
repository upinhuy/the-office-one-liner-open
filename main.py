#!/usr/bin/env python3
"""The Office One-Liner Open — entry program.

Writes one short joke about office life to /output/entry.txt.
Python 3.13, standard library only, no network access, no secrets.
"""

import os

JOKE = "I set my status to Do Not Disturb, and my manager booked a 30-minute meeting to discuss my Do Not Disturb."


def write_entry(path="/output/entry.txt"):
    """Write the single joke text to the given path."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)


def main():
    write_entry()


if __name__ == "__main__":
    main()
