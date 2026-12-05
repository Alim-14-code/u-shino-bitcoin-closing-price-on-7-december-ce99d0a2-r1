#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December.

Writes one exact Bitcoin price call plus one sentence of concrete
reasoning to /output/entry.txt (gate: 1-240 UTF-8 characters, not
only whitespace).
"""

import os

ENTRY = "Bitcoin closes 7 December at $42,910. The $42,275 flush low is retested and holds on spot bids, but the failed $44,600 bounce caps the recovery, so the close settles just above the retest."

# Grounding (checked 6 Dec 2026 ~03:51 WIB, CoinGecko): BTC $43,193 (-10.6% 24h),
# down from the ~$44,600 recovery high after the 5 Dec flush low near $42,275.
# The $42,910 close follows the named mechanism: retest holds, bounce capped.


def main() -> None:
    assert 1 <= len(ENTRY) <= 240, f"entry length {len(ENTRY)} out of gate"
    assert ENTRY.strip() == ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
