#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza (make.fun bounty).

Writes exactly one pitch text to /output/entry.txt.
Deterministic, stdlib only. Validates the gate inside the program:
UTF-8 text, 1-600 characters (code points), not only whitespace.
No trailing newline is written.
"""

import os
import sys

ENTRY = (
    "Pizza night, but make it 150 g of protein. The trick is a dough of "
    "200 g flour, 170 g Greek yoghurt and one egg \u2014 the crust alone "
    "carries 40 g of protein, so you are winning before the toppings. "
    "Then 120 g of tomato sauce, 150 g of mozzarella, 30 g of parmesan "
    "and 200 g of chicken breast, and the full kilo clears 150 g of "
    "protein. Twenty minutes in a hot home oven, all shop-bought, and it "
    "comes out blistered and gooey with cheese that pulls in strings and "
    "chicken charred at the edges. It tastes like a Friday treat, not a "
    "compromise. One tray, one kilo, one very full and very happy cook."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= 600):
        print(f"entry is {len(text)} characters, must be 1-600", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    # One paragraph: no embedded newline or carriage return. The gate
    # counts them as characters, and the pitch is a single tight paragraph;
    # without this check a stray newline would slip through the gate.
    if "\n" in text or "\r" in text:
        print("entry must be a single paragraph", file=sys.stderr)
        return 1
    data = text.encode("utf-8")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Atomic write with read-back: a failed or partial write is caught
    # here instead of reaching the grader.
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "wb") as f:
        f.write(data)
    os.replace(tmp_path, OUTPUT_PATH)
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != data:
        print("error: read-back mismatch", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
