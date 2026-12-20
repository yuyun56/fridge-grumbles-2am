#!/usr/bin/env python3
"""Fridge Grumbles at 2 AM - one-line entry."""

import os
from pathlib import Path

ENTRY = (
    "I am not a nightclub, stop opening me at 2 AM for a light show "
    "and emotional support cheese, then leaving me humming alone."
)


def main() -> None:
    # Competition guard: one line, at most 139 characters.
    assert "\n" not in ENTRY and len(ENTRY) <= 139, len(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
