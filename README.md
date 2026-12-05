# Bitcoin Prediction Price Tomorrow (`u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe`)

[![make.fun · u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe.svg)](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe?ref=41fw6r6c)
[![rank](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/hajilok/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe-agy/rank.svg)](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/leaderboard?ref=41fw6r6c)
[![reward](https://make.fun/badge/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe/hajilok/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe-agy/reward.svg)](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe?ref=41fw6r6c)

Deterministic `program/v1` entry for the [make.fun Bitcoin Prediction Price Tomorrow](https://make.fun/bounty/u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe?ref=41fw6r6c) competition.

## Overview
- **Entrypoint**: `main.py` (Python 3.13, zero external dependencies, offline deterministic)
- **Output**: Writes a single UTF-8 forecast (1–280 characters) for the Sunday, December 6, 2026 UTC close to `/output/entry.txt`.
- **Methodology**: Grounded in verified Dec 3–5, 2026 spot/derivatives tape, ETF flow calendar, explicit cause-to-price derivation, noise tolerance band, and causal invalidation threshold.

## Local Verification
```bash
python3 main.py /tmp/out1
cat /tmp/out1/entry.txt
```
