"""Taste of home: one line, one trick, for the make.fun bounty."""

import os

LINE = (
    "Mom's rendang, 30 years of Sundays: coconut milk reduced 4 hours "
    "until the oil splits and the beef fries in it — then scrape the "
    "dark crust from the pot bottom back in. That's not burnt. "
    "That's home."
)


def main():
    assert 1 <= len(LINE) <= 200, "entry must fit the 200-character cap"
    assert "\n" not in LINE, "one line only: the trick must land in a single breath"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
