#!/usr/bin/env python3
"""The Dinner Table Argument Line — writes one sharp, funny sentence
arguing an unpopular food opinion to /output/entry.txt."""
import os

LINE = "Dessert is the only course anyone remembers, so the main dish is just an expensive intermission."

def validate(text):
    # Gate, checked before writing: UTF-8, 1-180 characters, not only
    # whitespace, a single line, at most 25 words. Also reject stray
    # carriage returns and padding the scorer would see verbatim, and
    # confirm the text survives a UTF-8 encode/decode round-trip.
    assert 1 <= len(text) <= 180, len(text)
    assert text.strip(), "empty line"
    assert text == text.strip(), "no leading/trailing whitespace"
    assert "\n" not in text and "\r" not in text, "must be a single line"
    assert 1 <= len(text.split()) <= 25, len(text.split())
    assert text.encode("utf-8").decode("utf-8") == text

def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back what actually landed on disk and re-run the full gate on
    # it, so a truncated or re-encoded write fails loudly instead of
    # silently submitting a different entry than the one validated.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "written entry differs from validated line"
    validate(written)

if __name__ == "__main__":
    main()
