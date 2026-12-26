#!/usr/bin/env python3
import os

OUTPUT_PATH = "/output/entry.txt"
ENTRY = "I’m not dying, I’m rationing: every percent I have left is going to your lock screen, not your 47 open tabs."


def main():
    """Write the competition entry to /output/entry.txt."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
