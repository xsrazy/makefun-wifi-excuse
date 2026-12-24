#!/usr/bin/env python3
"""Write the winning one-line Wi-Fi excuse to /output/entry.txt."""

import os

LINE = "I dropped your call to give your doorbell camera enough bandwidth to film absolutely nothing."
OUTPUT_PATH = "/output/entry.txt"


def validate_line(line: str) -> str:
    """Return the line unchanged after checking the single-line rules."""
    if not 1 <= len(line) <= 160:
        raise ValueError("entry must be 1-160 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not have surrounding whitespace")
    return line


def main() -> None:
    line = validate_line(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
