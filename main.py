#!/usr/bin/env python3
"""Funniest Error Message for Real Life Wins.

Writes a single-sentence error message about an everyday human
problem to /output/entry.txt: a deadpan HTTP 408 for the most
universal Monday-morning failure of all.
"""

import os

# --- Message parts -------------------------------------------------------
# The joke is built from a status code plus a human failure, so the parts
# are kept separate from the assembled sentence.

STATUS_CODE = 408
STATUS_LABEL = "Request timeout"
HUMAN_FAILURE = "you hit snooze 7 times and Monday still arrived on schedule."
SEPARATOR = " — "
NEWLINE = "\n"

OUTPUT_PATH = "/output/entry.txt"


def ensure_output_dir(path: str) -> None:
    """Create the parent directory of ``path`` if it does not exist."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)


def build_entry() -> str:
    """Assemble the single error-message line for the entry."""
    return f"Error {STATUS_CODE}: {STATUS_LABEL}{SEPARATOR}{HUMAN_FAILURE}"


def write_entry(text: str, path: str = OUTPUT_PATH) -> None:
    """Write the entry line to ``path``, creating parent dirs as needed."""
    ensure_output_dir(path)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + NEWLINE)


def main() -> None:
    write_entry(build_entry())


if __name__ == "__main__":
    main()
