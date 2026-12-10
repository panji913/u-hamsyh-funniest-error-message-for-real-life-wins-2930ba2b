#!/usr/bin/env python3
"""Funniest Error Message for Real Life Wins.

Writes a single-sentence error message for an everyday human problem,
complete with a realistic error code, to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""
import os

ENTRY = (
    "Error TOOTHPASTE-402: Payment required \u2014 the tube insists it is "
    "empty, yet keeps producing toothpaste for three more weeks."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
