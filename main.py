#!/usr/bin/env python3
"""The Dinner Table Argument Line — writes one sharp, funny sentence
arguing an unpopular food opinion to /output/entry.txt."""
import os

LINE = "Dessert is the only course anyone remembers, so the main dish is just an expensive intermission."

def main():
    # Gate, checked before writing: UTF-8, 1-180 characters, not only
    # whitespace, a single line, at most 25 words.
    assert 1 <= len(LINE) <= 180, len(LINE)
    assert LINE.strip(), "empty line"
    assert "\n" not in LINE.strip(), "must be a single line"
    assert len(LINE.split()) <= 25, len(LINE.split())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
