#!/usr/bin/env python3
"""Write the headline for make.fun's The Headline From Crypto's Last Day bounty."""

import os

ENTRY = "CORRECTION: OUR HEADLINE 'BITCOIN TO $100,000' SHOULD HAVE READ 'BITCOIN TO $0'"


def main():
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert ENTRY.strip(), "entry must not be whitespace-only"
    assert "\n" not in ENTRY, "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
