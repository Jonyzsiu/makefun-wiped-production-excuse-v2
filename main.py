#!/usr/bin/env python3
"""The Excuse You Blurt Out After Wiping Production.

Writes the excuse, one sentence, to /output/entry.txt.
The sentence is a fixed literal: no network, no clock, no randomness,
so every run writes the same bytes.
"""

import os

# One literal, split for readability: the terminal tab claimed localhost,
# production looked exactly like staging, and the rest is history.
EXCUSE = (
    "I swear the tab said localhost — I only typed DROP DATABASE prod; "
    "because it looked exactly like staging."
)


def main():
    # The grader reads /output/entry.txt; honour its override when set.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
