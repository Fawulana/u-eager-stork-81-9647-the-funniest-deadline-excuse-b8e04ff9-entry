#!/usr/bin/env python3
"""The Funniest Deadline Excuse — writes one excuse line to /output/entry.txt.

Deterministic, offline, stdlib-only. The line is a single fixed string:
no randomness, no time or date dependence, no network.
"""

import os

EXCUSE = "I finished it — then my toddler renamed the file 'poop' and emailed it to my boss."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
