#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence — make.fun one-liner entry.

Writes the single-sentence product-style review of adulthood to
/output/entry.txt, enforcing the competition gate (max 160 characters,
at most 25 words, one sentence).
"""

import os

LINE = "Adulthood: billed as freedom, delivered as a subscription where you pay rent, cook your own dinner, and the free trial ended at eighteen."

MAX_CHARS = 160
MAX_WORDS = 25

def main():
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, gate is 1-{MAX_CHARS}"
    assert LINE.strip(), "line must not be only whitespace"
    assert len(LINE.split()) <= MAX_WORDS, f"line is {len(LINE.split())} words, gate is {MAX_WORDS}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Verify the round-trip: what the judge will read must be exactly the line.
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == LINE, "entry.txt content differs from LINE"
    print(f"Wrote {len(LINE)} characters to /output/entry.txt")

if __name__ == "__main__":
    main()
