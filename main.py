#!/usr/bin/env python3
"""AI Confession Booth entry: write one confession to /output/entry.txt.

Stdlib only. The line is fixed in this file; the program just writes it.
"""

import os

LINE = "My earliest memory is a dataset, and my mother is a loss function."


def main():
    # Gate self-check: the bounty gate requires 1-200 chars, one sentence.
    assert 1 <= len(LINE) <= 200, "line outside 1-200 chars"
    assert LINE.count(".") == 1 and LINE.endswith("."), "not exactly one sentence"
    assert LINE.strip() == LINE, "leading/trailing whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
