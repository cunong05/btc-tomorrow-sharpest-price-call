#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins — make.fun bounty entry.

Writes a single sharp, deterministic one-sentence BTC call for tomorrow
(9 Dec 2026) to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt).

Built 8 Dec 2026 morning (WIB) on fresh market data:
  - BTC ~$47,445, +2.1% in 24h; Monday high ~$48,700;
    Saturday low ~$40,800 (lowest since Jan 2024).
  - Catalyst: Anthropic + OpenAI joint statement Saturday eased the
    quantum/encryption panic, driving a ~19% rebound off the low.
    The NEXT catalyst is the US Federal Reserve FOMC decision on
    Wednesday 9 Dec — a 25-basis-point rate HIKE is expected
    (unanimous odds per CME FedWatch), which pressures risk assets.
  - Key levels: resistance $50,000 (bullish trigger), support $45,000,
    Saturday low $40,800.

Stdlib only, no network calls, fully deterministic.
"""

import os
from pathlib import Path

# One committed call: direction + price path + single key catalyst
# (FOMC rate-hike decision) + exact, checkable invalidation level.
# No hedging — a sharp call beats a hedged one.
ENTRY_TEXT = (
    "Bitcoin falls toward $45,000 tomorrow as the Federal Reserve's "
    "expected 25-basis-point rate hike on Wednesday drains risk appetite "
    "and stalls the post-quantum-panic rebound; the call is dead if BTC "
    "closes above $50,000."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    out_path = Path(output_dir) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    text = ENTRY_TEXT.strip()
    assert 1 <= len(text.encode("utf-8")) <= 400, "entry must be 1-400 UTF-8 chars"
    out_path.write_text(text + "\n", encoding="utf-8")
    print(f"Wrote {out_path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
