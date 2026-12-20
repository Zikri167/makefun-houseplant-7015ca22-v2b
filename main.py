#!/usr/bin/env python3
"""Write one line from a houseplant that has given up."""

import os

LINE = "You call me strong so you never have to water me. I'm not strong. I'm done."


def main() -> None:
    text = LINE + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        beside = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(beside, "w", encoding="utf-8") as f:
            f.write(text)
    print(LINE)


if __name__ == "__main__":
    main()
