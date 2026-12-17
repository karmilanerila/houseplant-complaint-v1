#!/usr/bin/env python3
"""Houseplant complaint V1: write one funny text line to /output/entry.txt."""

import os

LINE = (
    "Day 7 without water, so I reported you missing. "
    "Police found you on the couch, three feet from me, "
    "holding a full glass of water."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 160 characters, one line, not only whitespace.
    assert 1 <= len(LINE) <= 160 and "\n" not in LINE and LINE.strip()
    out_dir = "/output" if os.path.isdir("/output") else "."
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
