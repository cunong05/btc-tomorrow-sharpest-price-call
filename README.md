# BTC Tomorrow: Sharpest Price Call Wins

[![Competition](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![Rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/cunong05/btc-tomorrow-sharpest-price-call/rank.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![Reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/cunong05/btc-tomorrow-sharpest-price-call/reward.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

A make.fun bounty entry: one sharp, deterministic one-sentence BTC price call
for tomorrow (9 Dec 2026) — committed direction, a single key catalyst, and
an exact, checkable invalidation level. No hedging: a sharp call beats a
hedged one.

## The call

> Bitcoin falls toward $45,000 tomorrow as the Federal Reserve's expected
> 25-basis-point rate hike on Wednesday drains risk appetite and stalls the
> post-quantum-panic rebound; the call is dead if BTC closes above $50,000.

Built on fresh data from the morning of 8 Dec 2026 (WIB): BTC ~$47,445
(+2.1% in 24h), Monday high ~$48,700, Saturday low ~$40,800 (lowest since
Jan 2024). The Anthropic + OpenAI joint statement on Saturday eased the
quantum/encryption panic and drove a ~19% rebound off the low — but the next
catalyst is the US Federal Reserve FOMC decision on Wednesday 9 Dec, where a
25-basis-point rate HIKE is expected (unanimous odds per CME FedWatch),
which pressures risk assets. Key levels: resistance $50,000, support
$45,000, Saturday low $40,800.

## Run

```sh
python3 main.py
```

Writes the call to `$MAKEFUN_OUTPUT_DIR/entry.txt` (or `/output/entry.txt`
by default). Stdlib only, no network calls, fully deterministic — running it
twice produces byte-identical output.
