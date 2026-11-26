#!/usr/bin/env python3
"""Midnight Fridge Roast — make.fun entry.

Writes one line: a roast of a smart fridge that locks itself at midnight.
"""

import os

ENTRY = (
    "My fridge locks at midnight and says the leftovers are asleep "
    "\u2014 my snacks have a bedtime now, and I'm the only one in this "
    "house who doesn't."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
