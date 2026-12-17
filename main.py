#!/usr/bin/env python3
"""Grandma's Funniest One-Liner — writes one grandma text to entry.txt.

The whole entry is a single line: Grandma already knows about the
engagement, has known for months, and is quietly stage-managing the
family's surprise. Standard library only, deterministic, no network.
"""

import os

# Refined after a first run: lead with the news the way a real text
# would, keep "sweetie" as the voice marker, and end on the sharpest
# detail so the turn is the last thing read. 90 characters, and no
# trailing newline is written, so the file is exactly the line.
LINE = (
    "Your cousin is engaged, sweetie. Act surprised Sunday; "
    "I bought the toaster back in March."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
