#!/usr/bin/env python3
"""Write a one-line Yelp review from a long-suffering wallet."""

from pathlib import Path

LINE = (
    "★★☆☆☆ Eight months of $79 meal kits, yet he orders $23 pizza "
    "because 'the kale looked tired'; I'm not a wallet, I'm an unpaid "
    "therapist with a zipper—would not recommend, will return."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
