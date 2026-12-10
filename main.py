#!/usr/bin/env python3
"""Funniest Error Message for Real Life Wins.

Writes a single-sentence error message about an everyday human
problem to /output/entry.txt: a deadpan HTTP 408 for the most
universal Monday-morning failure of all.
"""

import os

ENTRY = "Error 408: Request timeout — you hit snooze 7 times and Monday still arrived on schedule."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
