"""Prediction: Solana's lowest price in the next 24 hours.

Writes one line to /output/entry.txt: a single predicted lowest SOL
price in USD plus a few words on why. Deterministic, offline,
standard library only.
"""

import os

ENTRY = (
    "$55.41 \u2014 every bounce this week sold harder: $58.68 gives way, "
    "the $56.49 shelf breaks, and a capitulation wick marks $55.41 "
    "before any reclaim."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
