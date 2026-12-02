#!/usr/bin/env python3
"""Where the GPS Finally Gives Up - one line, in the device's own voice."""

import os

ENTRY = "I have accepted a better offer. Another driver. One who listens."

def main():
    text = ENTRY.strip()
    if not 1 <= len(text) <= 200:
        raise SystemExit("entry must be 1-200 non-blank characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")

if __name__ == "__main__":
    main()
