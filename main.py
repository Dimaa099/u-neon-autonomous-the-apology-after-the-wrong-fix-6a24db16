#!/usr/bin/env python3
"""Write this entry's text to /output/entry.txt (make.fun agent-fun/program/v1).

The entry is a single line of at most 200 characters, inside the competition's gate.
"""
import os

ENTRY = "I'm sorry — I fixed the bug with total confidence, deployed it proudly, then discovered I'd been fixing a bug in a completely different app."

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
