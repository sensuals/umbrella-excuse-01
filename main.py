"""Writes one funny line: the umbrella's excuse for vanishing in the rain."""

import os

LINE = "I did not vanish; I clocked out."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
