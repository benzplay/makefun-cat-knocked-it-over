#!/usr/bin/env python3
"""Knocked it over? The cat explains, and the cat is not sorry."""
import os

ENTRY = (
    "I did not knock it over, I promoted it to floor decor after it spent all morning "
    "looking down on me from a table it did not pay rent for."
)
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 280


def validate(text):
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry length out of range")
    if text != text.strip() or not text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("entry must be one line")
    return text


def main():
    entry = validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)


if __name__ == "__main__":
    main()
