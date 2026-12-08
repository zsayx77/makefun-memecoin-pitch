#!/usr/bin/env python3
"""One-Line Memecoin Pitch: TermsAndConditions ($TAC).

Writes a single invented memecoin name + one-sentence straight-face pitch
to /output/entry.txt. Standard library only.

The competition gate requires /output/entry.txt to be UTF-8 text of
1 to 160 characters, not only white space, so the entry is validated
against that gate here before anything is written: a bad entry fails
loudly instead of being submitted invalid.
"""

import os
import sys

ENTRY = (
    "TermsAndConditions ($TAC): nobody has read the whitepaper, "
    "nobody ever will, and holders call that due diligence."
)

MIN_CHARS = 1
MAX_CHARS = 160


def main():
    text = ENTRY
    if not (MIN_CHARS <= len(text) <= MAX_CHARS) or not text.strip():
        sys.exit(
            "entry fails the gate: %d characters, need %d-%d non-blank"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
