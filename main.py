#!/usr/bin/env python3
"""The 3 AM Excuse — one line from a hardware wallet that won't sign at 3 AM.

Writes the entry to /output/entry.txt (or --out / $MAKEFUN_OUTPUT_DIR).
Python 3.13 standard library only; no network at run time.
"""

import argparse
import os
import sys

ENTRY = "At 3 AM my private key sleeps on the couch, snoring in hex."


def main() -> int:
    parser = argparse.ArgumentParser(description="Write the 3 AM excuse entry.")
    parser.add_argument(
        "--out",
        default=None,
        help="output file (default: $MAKEFUN_OUTPUT_DIR/entry.txt or /output/entry.txt)",
    )
    args = parser.parse_args()

    if args.out:
        path = args.out
    else:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        path = os.path.join(out_dir, "entry.txt")

    # Gate assertions: the entry must be exactly one line, 1-199 chars, non-empty.
    assert ENTRY, "entry must not be empty"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 199, "entry must be 1-199 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"

    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
