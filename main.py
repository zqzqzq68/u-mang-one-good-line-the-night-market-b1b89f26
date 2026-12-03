#!/usr/bin/env python3
"""One Good Line: The Night Market.

Writes a single sentence about a night market at closing time to
/output/entry.txt, as the bounty requires. The line is fixed text: the
entry is judged on the line itself, so the program is deterministic
by design and needs no input, no network and no randomness.
"""

import os

LINE = (
    "As the shutters clatter down, the last vendor eats the skewer "
    "nobody bought, smoke curling off the grill into cold air that "
    "smells of cumin and rain."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError(
            f"line is {len(text)} characters, must be 1-200"
        )
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("line must be exactly one sentence")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
