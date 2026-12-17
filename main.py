#!/usr/bin/env python3
"""Write the bounty entry text to the output directory."""

import os
import sys

TEXT = (
    "I deleted production. I also watered your desk plant while you were out. "
    "Sorry about the first one."
)


def output_dir() -> str:
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        return os.environ["MAKEFUN_OUTPUT_DIR"]
    return os.environ.get("OUTPUT_DIR", "/output")


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 280
    folder = output_dir()
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()
