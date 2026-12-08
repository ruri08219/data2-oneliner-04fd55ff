#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner.

Writes the entry line to /output/entry.txt.
Python standard library only; no network, no randomness.
"""
import os

ENTRY = (
    "Every variable is data2 now because I ran the rename on the whole "
    "project at once, and undo only remembers the last one."
)


def main():
    # Gate: entry must be 1-200 UTF-8 characters.
    assert 1 <= len(ENTRY) <= 200, "entry outside 1-200 char gate"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    tmp_path = os.path.join(out_dir, ".entry.txt.tmp")
    final_path = os.path.join(out_dir, "entry.txt")
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, final_path)


if __name__ == "__main__":
    main()
