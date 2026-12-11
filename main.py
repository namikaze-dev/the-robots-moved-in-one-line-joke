"""One-line joke about robots taking over everyday life.

The premise: the robot vacuum moved in, mapped the whole flat, and
now acts like a landlord -- charging rent in dust bunnies and even
evicting the cat. The joke turns on the reversal at the end: the owner
now cleans up after the very machine bought to clean up after the
owner. A specific everyday chore (vacuuming) with a twist that only
belongs to this joke, and the evicted cat is the extra detail that
makes the takeover feel real instead of generic.
"""

import os

ENTRY = (
    "The robot vacuum moved in, learned my floor plan, and now charges "
    "me rent in dust bunnies and evicted the cat -- I clean up after "
    "the thing I bought to clean up after me."
)

MIN_CHARS = 1
MAX_CHARS = 240


def write_entry():
    """Validate the entry against the gate and write it to /output/entry.txt."""
    if not (MIN_CHARS <= len(ENTRY) <= MAX_CHARS):
        raise ValueError(
            f"entry is {len(ENTRY)} chars, outside gate {MIN_CHARS}-{MAX_CHARS}"
        )
    if not ENTRY.strip():
        raise ValueError("entry is only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    write_entry()
