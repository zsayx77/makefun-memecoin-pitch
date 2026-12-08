#!/usr/bin/env python3
"""One-Line Memecoin Pitch: TermsAndConditions ($TAC).

Writes a single invented memecoin name + one-sentence straight-face pitch
to /output/entry.txt. Standard library only.
"""

import os

ENTRY = (
    "TermsAndConditions ($TAC): nobody has read the whitepaper, "
    "nobody ever will, and holders call that due diligence."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
