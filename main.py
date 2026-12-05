#!/usr/bin/env python3
"""Postman of Impossible Mornings - a four-line game pitch.

Writes exactly four lines to /output/entry.txt:
  1. Name
  2. Hook, one sentence
  3. Core loop, the first 30 seconds
  4. Why replay
The pitch is plain text, 1-800 characters, at most 120 words.
"""

import os

LINES = [
    "Postman of Impossible Mornings",
    "Each dawn the town wakes under one new impossible rule \u2014 today every staircase leads down \u2014 and you, its only postman, must still deliver the mail.",
    "You read the morning's rule card, grab three letters from the sorting table, step out the door, and immediately have to rethink a street you already know \u2014 the shortcut through the bakery now drops you on the roof.",
    "Every run deals a different rule from a deck of forty \u2014 doors remember, shadows are solid, rain falls up \u2014 plus new letters, new townsfolk secrets, and a faster clock, so the same small town never plays the same way twice.",
]


def main() -> None:
    text = "\n".join(LINES) + "\n"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
