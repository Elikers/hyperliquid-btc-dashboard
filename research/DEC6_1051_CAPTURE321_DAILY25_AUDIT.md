# December 6, 2026 — Capture #321 and Daily #25 Audit

## Scope and provenance
Connected GitHub audit at 2026-12-06 10:51 Manila / 2026-12-06 02:51 UTC. Read the four required project documents before inspecting main, workflows, source and Actions. Main after merging documentation PR #172: `7f625017065f50e1cf1eec9284b80c53039691de`. PR #172 was documentation-only; exact-head CI #47598183778 passed before merge. New merge's post-merge CI is pending verification.

## Actions inventory
All 10 pages of the requested API were retrieved: 938 unique runs; 373 schedule, 278 push, 285 pull_request, 2 workflow_dispatch. Fifteen failures (8 push, 7 pull_request), no scheduled failures. Successful main/schedule: 315 capture runs, 15 daily paper audits. Push smoke #44898036259 (two observations) is not scheduled; first genuine scheduled capture #44897289838. Failed #44897739711 is push.

## Capture #321
[Run #47599204670](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47599204670), main/schedule/success, 02:37:47Z, source SHA `cc3109d6757dca779c0dcd78deb9d898f49a3ce6`. All 16 steps passed.

| Artifact | ID | Bytes | SHA-256 |
|---|---:|---:|---|
| Raw candles | 15965879257 | 154,021 | `165e29e131bdaca90356cc1263751be07e4c50e38773ed5665dd18e97594cdbc` |
| Historical-only | 15966357826 | 4,886 | `cffa65fc586b14316c39ec183f29d5c20c4c7946724824a3fda49e8eaf431721` |
| Classic evidence | 15966298175 | 955 | `959f9d45f94327d8bf4448bc52eb1e58864e8c9d1d9c8a2a2df47ed053f33f6e` |
| Liquidity Lab | 15966118688 | 725 | `09e36d1755fca75289852918bbfe1fc67c0140ee6ad1892448475e328373d39d` |

All four archives passed ZIP CRC, JSON parsing and SHA-256 metadata comparison. Both embedded forward checksums recomputed exactly.

Candle files: 2,600/1,300/650 bars (15m/30m/1h); zero duplicate timestamps, internal gaps or invalid OHLCV. Cross-timeframe reconstruction: 1,300 complete 30m groups, 649 complete 1h groups, one partial/non-overlap 1h boundary, zero mismatches.

## Collection cadence
314 intervals across 315 successful scheduled captures: min 38.05m, median 59.58m, P90 104.02m, P95 131.52m, max 164.67m. All 314 exceeded 15m; 148 exceeded 60m. Latest #320→#321 56.85m. Run-creation gaps do not prove exact missed cron slots. Fifteen-minute target remains unmet.

## Daily paper audit #25
[Run #47585731885](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47585731885); artifact ID 15959838887, 2,959 B, SHA-256 `b06d423f37c12f078789c9f16f8f3225581263388901c51c49289fad3e17dfe5`. Fresh download passed ZIP CRC, JSON parsing and metadata hash comparison.

25 read records; 2 duplicate observations. Full-window expected/observed/missing: 15m 96/25/71, 30m 48/25/23, 1h 24/22/2. Internal missing: 67/21/0; leading/trailing boundary gaps: 1+3, 0+2, 1+1. Ledger's 1h missingClosedBars=1 counts internal gaps, not full-window boundaries. Zero candidates/open/closed/resolved trades; performance sufficiency false. 7 bps one-way-per-side fee is illustrative, not measured. All safety/profitability flags false. Zero trades and sparse coverage are not evidence of profitability.

## Classic Macro-Off
15m bull/bear 5/0; 30m 4/1; 1h 4/2. ADR14 3,940.0714 USDC; utilization 23.7559% (15m/30m), 20.4819% (1h). No new EMA crossover; all frames blocked by outside EU/US session, weekend and no new EMA cross. No risk ladder.

Preserved baseline: EMA9/21, 5/7 of seven factors, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor and experimental BTC-only Lab remain separate. Pine VWAP/session, confirmation RSI merge, DMI/ADX and ATR parity remain unverified. No production code change was justified.

## Safety
No source, workflow, cron, Pages, strategy or permission changes. No paid feeds, secrets, live Discord alerts, wallet orders, automatic trading or profitability claims.
