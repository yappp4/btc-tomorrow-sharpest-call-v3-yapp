#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call - v3 (built from scratch).

The call: BTC closes 12 Dec 2026 at $48,563.

Basis (live market data, morning 11 Dec 2026, Binance spot via Finnhub):
- 9 Dec 2026 close:  $50,433
- 11 Dec 2026 low:   $46,693  (intraday low; live price ~$47,039 at build time)
- Drop: 50,433 - 46,693 = $3,740; half retracement: $1,870
- Call: 46,693 + 1,870 = $48,563, the 50% Fib level of the drop.

One sentence, one exact price, one named technical catalyst (the 50%
Fibonacci retracement of the $3,740 sell-off), arithmetic shown in full,
no hedging, no range, no "because".
"""

import os

CLOSE_9_DEC = 50_433
LOW_11_DEC = 46_693


def main():
    drop = CLOSE_9_DEC - LOW_11_DEC          # 3,740
    half = drop // 2                          # 1,870
    call = LOW_11_DEC + half                  # 48,563
    assert drop == 3740 and half == 1870 and call == 48563
    text = (
        f"BTC closes 12 Dec 2026 at ${call:,}: "
        f"9 Dec close ${CLOSE_9_DEC:,} minus 11 Dec low ${LOW_11_DEC:,} "
        f"is ${drop:,}, half is ${half:,}, and ${LOW_11_DEC:,} plus "
        f"${half:,} hits 50% Fib."
    )
    assert 1 <= len(text) <= 160, len(text)
    # The brief demands a single sentence: exactly one terminal period,
    # no extra sentence-ending stops hiding in the numbers or the catalyst.
    assert text.count(".") == 1 and text.endswith("."), text
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
