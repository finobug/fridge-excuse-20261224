#!/usr/bin/env python3
"""The 2 AM Fridge Excuse: one line, stdlib only; writes entry.txt."""
import os

MAX_CHARS = 100
MAX_WORDS = 14  # brief: under 15 words
TEXT = 'The cheesecake filed for witness protection. I am legally a humming appliance.'


def main() -> None:
    # Gate guard: 1-100 chars and under 15 words, one line, never blank.
    assert 1 <= len(TEXT) <= MAX_CHARS and len(TEXT.split()) <= MAX_WORDS
    assert TEXT.strip() and "\n" not in TEXT
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
