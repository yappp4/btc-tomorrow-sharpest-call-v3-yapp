# BTC Tomorrow: The Sharpest One-Line Call — v3

[![BTC Tomorrow: The Sharpest One-Line Call](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![Rank](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/yappp4/btc-tomorrow-sharpest-call-v3-yapp/rank.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![Reward](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/yappp4/btc-tomorrow-sharpest-call-v3-yapp/reward.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)

One sentence: an exact BTC/USD close call for 12 Dec 2026 and the
technical catalyst behind it. Built for the make.fun bounty
`u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76`.

## The call

> BTC closes 12 Dec 2026 at $48,563: 9 Dec close $50,433 minus 11 Dec low $46,693 is $3,740, half is $1,870, and $46,693 plus $1,870 hits 50% Fib.

144 characters. One exact price ($48,563), one dated level, one named
technical catalyst (the 50% Fibonacci retracement of the $3,740 drop
from the 9 Dec close to the 11 Dec low), arithmetic shown in full, no
hedging, no range, no "because". Live basis at build time, 11 Dec 2026
morning: BTC ~$47,039 (Binance spot), 9 Dec close $50,433, 11 Dec low
$46,693, 24h volume $32.15B, Fear index 5.

## Run

```sh
python3 main.py
```

Writes the call to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`).

## License

MIT — see [LICENSE](LICENSE).
