"""Writes one funny line: the umbrella's excuse for vanishing in the rain."""

import os

LINE = (
    "I didn't vanish; I'm still in the cafe stand. "
    "You walked out into the rain holding a stranger's umbrella "
    "and thanked it for my work."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
