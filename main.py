#!/usr/bin/env python3
"""What an empty coffee cup would text you at 3 PM.

The mug texts like a neglected coworker: it names how long it has
been empty, measures the refill it never got in ounces of coffee
against ounces of resentment, and sets a deadline tied to the
owner's fading afternoon brain.
"""

ENTRY = (
    "hi, it's your mug: empty since noon, holding 0oz of coffee "
    "and 12oz of resentment. refill me before your 3pm brain clocks out too."
)


def self_check():
    """Guard the gate: one line, at most 160 characters, joke intact."""
    assert "\n" not in ENTRY
    assert 0 < len(ENTRY) <= 160
    assert "0oz of coffee" in ENTRY
    assert "12oz of resentment" in ENTRY
    assert ENTRY.endswith("clocks out too.")


def write_entry(path):
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


def main():
    self_check()
    try:
        write_entry("/output/entry.txt")
    except OSError:
        write_entry("./entry.txt")


if __name__ == "__main__":
    main()
