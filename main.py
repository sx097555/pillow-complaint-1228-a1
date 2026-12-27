#!/usr/bin/env python3
"""Write the pillow's one-line complaint to /output/entry.txt."""

import os

ENTRY = (
    "For someone who says they need more support, you punch me flat, "
    "drool on me, then flip me over for getting warm."
)


def main() -> None:
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
