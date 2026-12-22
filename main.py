#!/usr/bin/env python3
"""Christmas Tree's Complaint — one-line entry for make.fun.

Writes exactly one line (1-200 characters) to /output/entry.txt:
the Christmas tree's complaint on Christmas morning.
"""

import os

LINE = (
    "You hung a crooked star on me on Dec 1, never filled my water bowl, "
    "let the cat climb me at 3 a.m., then your kid tore it all open at 6 "
    "and thanked Santa."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
