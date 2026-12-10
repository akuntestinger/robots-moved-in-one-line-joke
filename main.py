#!/usr/bin/env python3
"""Entry for "The Robots Moved In: One-Line Joke Contest" (make.fun).

Writes exactly one single-line joke to /output/entry.txt.
Deterministic, stdlib only, no network.
"""

import os

JOKE = "My robot leaves the dishes 'soaking' overnight - it's officially one of us."

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    # Write exactly the joke: no trailing newline, nothing else.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
