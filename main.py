#!/usr/bin/env python3
# Floor decor, formerly table decor, by order of the cat.
# The checker below guards the length before anything is written.
from pathlib import Path

LINE = (
    "I did not knock it over, I promoted it to floor decor after it spent all morning "
    "looking down on me from a table it did not pay rent for."
)
LIMIT = 280
DESTINATION = Path("/output/entry.txt")


def checked(line):
    problems = []
    if not line:
        problems.append("the excuse is empty")
    if len(line) > LIMIT:
        problems.append("the excuse runs past %d characters" % LIMIT)
    if line != line.strip():
        problems.append("the excuse has padding at an edge")
    if any(mark in line for mark in ("\n", "\r", "\t")):
        problems.append("the excuse spills over one line")
    if problems:
        raise ValueError("; ".join(problems))
    return line


def deliver():
    text = checked(LINE)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(text, encoding="utf-8", newline="")


if __name__ == "__main__":
    deliver()
