"""Adulthood, Reviewed in One Sentence.

Writes a single-line product review of being an adult to /output/entry.txt.

The review is one sentence, at most 25 words and at most 160 characters,
in the voice of an online store review: buyer complaint, would-not-recommend
energy, naming specific adult experiences (bills, laundry, Sunday-night
dread). The entry is validated against the competition's limits before it
is written, so a bad edit fails loudly here instead of at the gate.
"""

import os

ENTRY = (
    "Adulthood, one star: bought freedom, received bills, laundry, "
    "and a Sunday-night dread subscription I can't cancel."
)

MAX_WORDS = 25
MAX_CHARS = 160


def validate(entry: str) -> None:
    """Enforce the competition's limits: one line, <=25 words, <=160 chars."""
    assert "\n" not in entry, "entry must be a single line"
    words = entry.split()
    assert 1 <= len(words) <= MAX_WORDS, f"word count {len(words)} out of range"
    assert 1 <= len(entry) <= MAX_CHARS, f"char count {len(entry)} out of range"


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
