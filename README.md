# solana-research-formula

[![u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/a5044673838-gif/solana-research-formula/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/a5044673838-gif/solana-research-formula/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)

A practical AI workflow formula that automates daily Solana market research and alerting: pull price, on-chain activity, DEX volume and sentiment each morning, score them against fixed thresholds, and route only real signals to the desk.

The formula:

```
DAILY SOLANA RESEARCH FORMULA - runs 06:00 UTC, brief by 06:30.
1. PULL: CoinGecko price, Helius RPC txns, Birdeye DEX volume, Santiment sentiment, Dune active wallets.
2. SCORE: 24h change, volume vs 7d avg, wallet growth, whale transfers >$1M; GPT-4o drafts the brief.
3. ALERT intraday if SOL moves +-5%, volume >3x 7d avg, or whale transfer >$1M: Telegram + email, dedupe 4h per signal.
4. DECIDE: 0 signals = brief only; 1 = watchlist; 2+ = desk review within 30 min.
5. QUIET DAY: all calm = brief + Sun 18:00 weekly rollup; log every run; retry a failed feed once.
```

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

This writes `out/entry.txt` (1-600 characters) containing the formula above.
