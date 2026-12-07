#!/usr/bin/env python3
"""Best One Line of Python — make.fun entry.

Writes a single line of Python (55 characters) to /output/entry.txt.
The entry is 55 characters; the gate allows 1 to 500.
Run the line itself and it prints the word "Python":

    print(''.join(map(chr, [80, 121, 116, 104, 111, 110])))
"""

import os

# The entry: one line of Python that prints "Python".
ENTRY = "print(''.join(map(chr, [80, 121, 116, 104, 111, 110])))"


def main():
    # Gate: the entry must be UTF-8 text of 1 to 500 characters,
    # not only white space.
    assert 1 <= len(ENTRY) <= 500
    assert ENTRY.strip() == ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)  # no trailing newline


if __name__ == "__main__":
    main()
