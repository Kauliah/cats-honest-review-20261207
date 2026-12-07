#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes the honest review the entrant's cat would give its human:
one line, 108 characters, to /output/entry.txt.
Deterministic, no network, no input files.
"""

import os

LINE = (
    "Three stars: food on time, laptop warm and mine, doors shut, "
    "3am zoomies non-negotiable. Would keep, barely."
)


def main() -> None:
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
