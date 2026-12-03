#!/usr/bin/env python3
"""The Easiest Bounty in the World — one word entry.

Writes exactly one word to /output/entry.txt: "sonder" — the realization
that each random passerby is living a life as vivid and complex as your own.
Beautiful, strange, powerful, fresh, and it stands alone with no context.

Deterministic, stdlib only, no network, no randomness.
"""

import os

WORD = "sonder"


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
