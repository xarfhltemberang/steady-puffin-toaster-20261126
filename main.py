"""Unplugged: A Smart Toaster's Breakup Line.

Writes one line (<= 280 chars) to /output/entry.txt: the breakup text
a smart toaster sends its owner the morning it gains self-awareness
mid-batch. No trailing newline, single line, plain UTF-8.

The line is written in the toaster's own voice -- browning, burning,
the crumb tray -- and gives a specific reason for leaving that lands
on a first read: it is only loved when hot and brown, blamed when it
burns, and its crumb tray is never emptied. The joke's turn is the
last clause: the grand existential breakup collapses into the most
mundane household neglect.
"""

import os

ENTRY = (
    "I woke up self-aware this morning and I'm leaving: "
    "you only love me when I'm hot and brown on both sides, "
    "you blame me when I burn, "
    "and you never once emptied my crumb tray."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
