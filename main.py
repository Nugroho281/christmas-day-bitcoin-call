#!/usr/bin/env python3
"""Christmas Day Bitcoin Call entry.

Writes one tight English Bitcoin outlook ending with a price call for
Christmas Day 2026 to /output/entry.txt. Pure stdlib, deterministic:
the text is a constant, so every run produces byte-identical output.
"""

import os

HEAD = (
    "Bitcoin trades near $47,000 in early December, consolidating after a "
    "choppy autumn. The case is supply: the April 2024 halving cut new "
    "issuance to 3.125 BTC per block, and exchange balances sit near "
    "multi-year lows as coins move to cold storage, shrinking available "
    "supply. Demand meets it: US spot ETFs, live since January 2024, have "
    "absorbed net inflows through most of 2025. Funding has stayed near "
    "neutral, so leverage is not driving price, and the Fed easing cycle "
    "that began with its September 2025 cuts keeps real rates drifting "
)

CALL = (
    "lower. Call: $53,000 on Christmas Day 2026, range $49,000-$57,000, "
    "confidence 60%. Wrong if spot ETFs post three straight sessions of "
    "net outflows, or BTC closes a day below $42,000."
)

ENTRY_TEXT = HEAD + CALL


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
