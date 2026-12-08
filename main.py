#!/usr/bin/env python3
"""Prediction: Solana's lowest price in the next 24 hours.

Writes one line to /output/entry.txt: a single predicted lowest SOL price
in USD, followed by a short reason. Deterministic, stdlib-only, no network.
"""

import os

ENTRY = (
    "SOL's lowest price in the next 24 hours will be $54.25 "
    "— the downtrend keeps printing lower lows, and the Dec 5 low "
    "of $53.02 is the next magnet."
)


def main() -> None:
    # Gate: the entry must be one line of 1-180 UTF-8 characters.
    line = ENTRY.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 180, f"entry length {len(line)} out of range"
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
