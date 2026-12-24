#!/usr/bin/env python3
"""The 2 AM Fridge Excuse."""

import os

LIMIT = 100
MAX_WORDS = 14
TEXT = "The cheesecake filed for witness protection. I am legally a humming appliance."


def main() -> None:
    if len(TEXT) > LIMIT:
        raise ValueError(f"entry exceeds {LIMIT} characters: {len(TEXT)}")
    if len(TEXT.split()) > MAX_WORDS:
        raise ValueError(f"entry exceeds {MAX_WORDS} words: {len(TEXT.split())}")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
