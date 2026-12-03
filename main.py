#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You — make.fun entry program.

Writes the review to /output/entry.txt, where the harness reads it.
Deterministic: the same text on every run. No network, no randomness,
no input files — the review is fixed in this file.
"""

import os

ENTRY = "One star: he locks the door on my 3am zoomies, sleeps on my warm laptop, and still expects me to purr on command."

# Gate (sealed scorer): /output/entry.txt must be UTF-8 text of 1 to 120
# characters, not only white space. Fail loudly here rather than ship an
# invalid entry: the review above is 113 characters, 23 words.
assert 1 <= len(ENTRY) <= 120, "entry outside the 1-120 character gate"
assert ENTRY.strip(), "entry must not be only white space"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
