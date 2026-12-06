#!/usr/bin/env python3
"""Write one hot take on AI coding agents to /output/entry.txt.

Pure standard library, deterministic: the same line on every run.
"""

import os

TAKE = (
    "An agent that writes a thousand lines an hour doesn't remove "
    "the bottleneck \u2014 it moves it to the engineer who still has "
    "to read every line."
)

OUTPUT_PATH = "/output/entry.txt"


def write_take(path, take):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(take + "\n")


def main():
    write_take(OUTPUT_PATH, TAKE)


if __name__ == "__main__":
    main()
