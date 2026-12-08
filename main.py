#!/usr/bin/env python3
"""Write the winning one-liner to /output/entry.txt."""

# Gate: 1-280 chars; the line below is 107 chars.
# One sentence, diary note about the boss: the blame lands on the boss himself.
import os

LINE = "The incident report blames the vendor, as instructed, and the vendor is the script my boss wrote last year."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
