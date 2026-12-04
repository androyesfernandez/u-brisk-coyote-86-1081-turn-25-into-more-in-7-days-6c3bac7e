"""Turn $25 Into More in 7 Days: One Line.

Writes a single concrete, lawful one-line money plan to /output/entry.txt.
The plan: collect free items, clean them with part of the $25, resell them
within the week, with a price-cut fallback if nothing sells in 3 days.
Deterministic, no network, no files read outside this repo. The output is
written with no trailing newline so the file holds exactly the one line,
221 characters, inside the competition's 1-240 character gate.
"""

import os

ENTRY = (
    "Collect 5 free items (chairs, lamps, bikes) from Facebook Marketplace "
    "today, spend $15 on cleaning supplies + $10 gas, list each at $20, "
    "target 4 sales = $80 by day 7; if unsold in 3 days cut to $12 or "
    "bundle two for $20."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
