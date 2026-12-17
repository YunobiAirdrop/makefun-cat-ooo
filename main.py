"""Cat's Out-of-Office entry.

Writes one short funny line: the out-of-office auto-reply Kevin the cat
sets up while his owner Priya is on vacation in Lisbon. One concrete
incident (the rented sunbeam), precise figures, deadpan close.
The line is exactly 192 characters, inside the 1-200 gate, written
with no trailing newline so the judged text is the line alone.
"""

import os

LINE = (
    "Priya is in Lisbon until the 23rd, so I, Kevin the cat, am covering "
    "her inbox. I've rented her 4:12 p.m. sunbeam to three neighbour cats "
    "for 11 sardines; you're behind two pigeons. No refunds."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
