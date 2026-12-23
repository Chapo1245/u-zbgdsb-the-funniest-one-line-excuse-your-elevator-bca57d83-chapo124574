"""One-line elevator excuse entry.

Writes the excuse to /output/entry.txt, falling back to ./entry.txt
when /output is not writable (local smoke tests).
"""

import os

LINE = (
    "Mind the gap: I stopped between 12 and 13 because 13's kid "
    "licks my alarm button every single ride, and I refuse to ding "
    "for that tongue again."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, "entry must be 1-160 characters"
    assert "\n" not in LINE, "entry must stay on one line"
    target = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
