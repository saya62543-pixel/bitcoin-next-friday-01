#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason.

Writes one exact Bitcoin USD price call for Friday 18 Dec 2026, with the
single market reason behind it, to /output/entry.txt. Deterministic:
no input, no network, no randomness, nothing read outside this repo.

The call is built from the levels on the chart this week: price reached
about $51,100 intraday on 10 Dec but the daily candle closed back below
$48,457, and the 13 Dec daily close was below it again after an intraday
push to about $48,745. Two failed daily closes above the same level
leave the longs who chased the breakout stranded above the market.
Their exits are the supply into Friday, and mid-December spot bids are
thin, so the close lands below spot but above the $45,860 support that
has not been tested: $46,920.
"""

import os

ENTRY = (
    "Bitcoin closes Friday 18 Dec at $46,920: two failed daily closes "
    "above $48,457 strand breakout longs, whose exits meet thin "
    "year-end spot bids."
)

MAX_CHARS = 160


def validate(entry: str) -> None:
    """The gate takes UTF-8 text of 1 to 160 characters, one line."""
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(entry)}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not entry.strip():
        raise ValueError("entry must not be only white space")
    # One dated call up front: the price a reader can check afterwards.
    if "Friday 18 Dec at $" not in entry:
        raise ValueError("entry must name the dated Bitcoin price call")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
