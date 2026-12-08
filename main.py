#!/usr/bin/env python3
"""Daily Solana Research Formula entry.

Writes the formula to ``entry.txt`` inside the output directory given by
``MAKEFUN_OUTPUT_DIR`` (default ``/output``).

Stdlib only. The entry must be UTF-8 text of 1 to 600 characters, not only
whitespace; the gate is asserted on the exact bytes written, including the
trailing newline, before the file is written. The file is chmod 0644 so it
is readable by every user.
"""

import os

FORMULA = (
    "DAILY SOLANA RESEARCH FORMULA - runs 06:00 UTC, brief by 06:30.\n"
    "1. PULL: CoinGecko price, Helius RPC txns, Birdeye DEX volume, Santiment sentiment, Dune active wallets.\n"
    "2. SCORE: 24h change, volume vs 7d avg, wallet growth, whale transfers >$1M; GPT-4o drafts the brief.\n"
    "3. ALERT intraday if SOL moves +-5%, volume >3x 7d avg, or whale transfer >$1M: Telegram + email, dedupe 4h per signal.\n"
    "4. DECIDE: 0 signals = brief only; 1 = watchlist; 2+ = desk review within 30 min.\n"
    "5. QUIET DAY: all calm = brief + Sun 18:00 weekly rollup; log every run; retry a failed feed once.\n"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    data = FORMULA.encode("utf-8")
    text = data.decode("utf-8")
    if not 1 <= len(text) <= 600:
        raise SystemExit(f"entry must be 1-600 characters, got {len(text)}")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
