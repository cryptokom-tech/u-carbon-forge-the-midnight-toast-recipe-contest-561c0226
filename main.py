"""Midnight Toast Recipe Contest entry for make.fun.

Writes one short toast recipe to /output/entry.txt: one slice of
sourdough, four pantry ingredients, toaster-only steps.
Deterministic: the same bytes on every run.
"""

import os
import sys

ENTRY = (
    "Midnight Satay Crunch Toast\n"
    "Start: 1 slice of sourdough.\n"
    "You need: 2 tbsp crunchy peanut butter, 1 tsp soy sauce, "
    "1 tsp honey, 1 pinch of chili flakes.\n"
    "Toast the slice until deep gold and crisp at the edges. "
    "Stir the peanut butter, soy sauce and honey into a glossy sauce. "
    "Spread it thick, edge to edge, over the hot toast so it melts "
    "into every crack. Dust with chili flakes, wait 30 seconds, then "
    "bite: warm, salty-sweet, crunchy, with a slow little heat."
)


def validate(entry: str) -> str:
    """Hold the entry to the gate: UTF-8 text of 1-600 characters."""
    if not 1 <= len(entry) <= 600:
        raise ValueError(f"entry is {len(entry)} characters, gate allows 1-600")
    if not entry.strip():
        raise ValueError("entry must not be only white space")
    entry.encode("utf-8")
    return entry


def main() -> int:
    text = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    with open("/output/entry.txt", encoding="utf-8") as f:
        if f.read() != text:
            raise ValueError("written entry does not match the recipe")
    return 0


if __name__ == "__main__":
    sys.exit(main())
