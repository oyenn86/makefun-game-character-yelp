#!/usr/bin/env python3
"""Your Game Character's One-Line Yelp Review of How You Play — make.fun entry.

Writes one line to /output/entry.txt: a one-star Yelp review written by a
game character about the player who controls them. No trailing newline;
133 characters, inside the 199-character gate.

How the joke is built — every part earns its place:
- "★☆☆☆☆ One star.": the verdict lands before the complaint, Yelp-style.
- "hoarded 400 potions 'for emergencies' and used zero of them": exactly
  one concrete player habit, with numbers that make it about this player
  only — 400 hoarded, zero used.
- "while I died 214 times": the cost of the habit, counted in the
  character's own deaths.
- "I am the emergency.": the sting — the character flips the player's own
  logic back at them. The emergency was standing there all along.
"""

import os

# The line is assembled from its parts so each joke beat is visible.
RATING = "★☆☆☆☆ One star. "
HABIT = (
    "My player has hoarded 400 potions 'for emergencies' "
    "and used zero of them while I died 214 times. "
)
STING = "I am the emergency."

LINE = RATING + HABIT + STING

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 199


def validate(text: str) -> None:
    """Gate checks: one line, 1-199 chars, not only whitespace.

    One habit only: a second habit would split the joke and weaken the
    sting, so the validator's job is just the gate, not the comedy.
    """
    assert 1 <= len(text) <= MAX_CHARS, "line must be 1-199 characters"
    assert "\n" not in text and "\r" not in text, "line must be a single line"
    assert text.strip(), "line must not be only whitespace"


def main() -> None:
    text = LINE
    # A fixed constant: every run writes byte-identical output.
    validate(text)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
