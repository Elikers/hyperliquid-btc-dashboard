# Capture #294 and daily paper audit #24 — 2026-12-05 09:16 Manila

## Repository and Actions

- Main: `d458ddf1de95236e078b848e6da6a1c5119f9ce2`.
- Full Actions inventory: 854 runs; 342 schedule, 268 push, 242 pull_request, 2 workflow_dispatch.
- 15 failures: 8 push, 7 pull_request; no scheduled failures.
- 288 successful main/event=schedule captures and 14 successful main/event=schedule daily audits.
- #44898036259 remains a two-observation push smoke; #44897289838 remains first scheduled capture.

## Capture #294

[GitHub run #47455032286](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47455032286) — main/schedule/success, created 00:31:49Z. Job #145466197474 completed all steps.

| Artifact | ID | Bytes | SHA-256 |
|---|---:|---:|---|
| Raw candles | 15904527068 | 153,498 | `3c1abe9cbd5696f119efc1d770efa2910021be43344376c08fb9af08efd45037` |
| Historical-only | 15903814817 | 4,971 | `0e77a74b574b11a88d409ef7b570e91fbd41e6d9534cedd7a09f9fe7376f4aa2` |
| Classic forward | 15903899441 | 968 | `cbb8749874bf95abd2ecf5800d6a2bd1fd5f2baf555245c05e6e3d06c3b6a55b` |
| Liquidity Lab | 15903799732 | 730 | `e7ef707ff9be4bf1d90b3514bd908f31bf9d96ec49c82bb86109944dd9c44122` |

All four archives passed ZIP CRC, JSON parsing and SHA-256 comparison against GitHub artifact metadata. Raw bars: 2,600/1,300/650 (15m/30m/1h); zero duplicates, interval gaps or invalid OHLCV. Cross-timeframe reconstruction: 1,300 complete 30m groups, 649 complete 1h groups, one partial hourly boundary, zero mismatches.

Capture cadence across 288 successful scheduled captures: 287 intervals, min 38.867m, median 59.750m, P90 110.967m, P95 132.383m, max 164.667m; 287/287 exceed 15m, 137 exceed 60m. Latest interval #293→#294: 61.483m. These are run-creation intervals, not exact missed cron slots.

Classic Macro-Off scores: bull/bear 1/5 (15m), 1/5 (30m), 0/7 (1h); no EMA9/21 crossover. ADR14 3,988 USDC on 15m/30m, 3,485.785714 USDC on 1h; utilization 36.2337%/36.2337%/341.8455%. No qualifying direction or risk ladder. Macro-On eight-factor and Lab remain separate. Pine VWAP/session, lower-timeframe merge, ADR boundary and ATR seed parity remain unverified.

## Daily paper audit #24

[GitHub run #47453259950](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47453259950) — genuine main/schedule/success. Artifact ID 15903032136, 2,866 bytes, SHA-256 `74c7d26c94b241be84ada6b839e63c4ea2f51ee31be6011d57ae6b62fe14d7b6`; CRC and JSON passed.

| Metric | 15m | 30m | 1h |
|---|---:|---:|---:|
| Expected bars | 96 | 48 | 24 |
| Observed unique | 21 | 21 | 20 |
| Unobserved | 75 | 27 | 4 |
| Coverage | 21.875% | 43.75% | 83.333% |
| Internal missing | 72 | 26 | 3 |
| Leading missing | 0 | 0 | 1 |
| Trailing missing | 3 | 1 | 1 |

21 read records, zero duplicates. No continuous coverage. Zero candidates, open/closed/unresolved/resolved trades. All performance flags false. 7 bps one-way per side is illustrative, not measured execution. Schedule subreport: 21 observed successful runs against 192 opportunities under current cron assumption; largest observed run-creation gap 139.7m. The report warns this is not exact missed-slot evidence.

No profitability conclusion is possible from zero trades or incomplete observations. No production code, source setting, workflow, cron, Pages asset or trading permission changed. No paid feed, secret, live alert, wallet order or automatic trading introduced.
