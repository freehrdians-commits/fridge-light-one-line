#!/usr/bin/env python3
"""Your Fridge Light Saw Everything at 3 A.M. — one-line entry."""

import os

LINE = (
    "I lit your 3 a.m. cold lasagna, eaten 'just to level it,' "
    "and at breakfast the cat gets blamed — he can't open "
    "Tupperware, but he also can't testify."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
