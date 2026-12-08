#!/usr/bin/env python3
"""Entry for make.fun's "Christmas Day Bitcoin Call" bounty.

Writes a short English Bitcoin outlook ending in one Christmas Day 2026
price call (headline price + range + confidence) to /output/entry.txt.
Gate: 1-800 characters, UTF-8, not only whitespace.
"""

import os

ENTRY = (
    "Bitcoin enters December consolidating after its autumn push, with spot ETF "
    "flows the swing factor: sustained net inflows above $500M a week have "
    "historically pulled price higher within a month, while outflows do the "
    "reverse. Post-halving supply (April 2024) stays tight - miner selling is "
    "capped and exchange balances sit near multi-year lows - so thin December "
    "liquidity amplifies moves both ways. The macro tailwind is a Fed expected "
    "to keep cutting into 2027, but a hot CPI print or a leveraged long flush "
    "could still open a 10% air pocket before Christmas. Call: BTC closes "
    "Christmas Day 2026 at $118,000, range $102,000-$132,000, confidence 55%. "
    "Wrong if: ETF flows turn net negative for two straight weeks or BTC loses "
    "$95,000 on a daily close."
)


def write_entry(path: str, text: str) -> str:
    """Write text to path (creating parent dirs) and return the path."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    return path


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(os.path.join(out_dir, "entry.txt"), ENTRY)


if __name__ == "__main__":
    main()
