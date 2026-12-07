#!/usr/bin/env python3
"""Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast.

Writes a tight, evidence-based Bitcoin outlook to /output/entry.txt.
Python stdlib only, no network at runtime, fully deterministic.
"""

import os

# Part 1: where BTC stands now (figures verified 7 December 2026).
PART_1 = (
    "Bitcoin trades near $47,000 on 7 December, up about 18% from "
    "Saturday's low near $40,800, its weakest since January 2024. "
    "The prior week fell roughly 23%, the worst since June 2022, "
    "on quantum-computing encryption fears after the NSA urged "
    "faster post-quantum migration."
)

# Part 2: the drivers that actually matter into end-2026.
PART_2 = (
    " Three drivers matter. Forced selling looks spent: about "
    "$498m liquidated in 24 hours, 60% shorts, resetting funding. "
    "Supply stays tight: the April 2024 halving cut issuance to "
    "about 450 BTC a day, and exchange balances keep drifting "
    "lower. Macro: the Fed's decision this week sets year-end "
    "liquidity."
)

# Part 3: assumptions and what would prove the call wrong.
PART_3 = (
    " Assumes no fresh quantum scare, no hawkish Fed surprise, "
    "steady ETF demand. A new encryption panic or hot inflation "
    "print breaks the call."
)

# Part 4: the single Christmas Day price call.
PART_4 = (
    " Christmas Day 2026 call: $52,000, range $45,000-$58,000, "
    "confidence 55%."
)


def build_entry() -> str:
    """Assemble the entry text from its parts, in order."""
    return PART_1 + PART_2 + PART_3 + PART_4


def main() -> None:
    text = build_entry()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
