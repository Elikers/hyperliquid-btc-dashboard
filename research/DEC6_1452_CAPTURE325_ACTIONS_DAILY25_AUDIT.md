# Capture #325 and daily #25 audit — 2026-12-06 14:52 Manila

## Actions inventory
All ten pages of the repository Actions runs API returned 948 unique executions: 378 schedule, 280 push, 288 pull_request and 2 workflow_dispatch. Fifteen failed executions were event-separated: 8 push and 7 pull_request; no scheduled failures in this inventory. There are 319 successful main/schedule capture runs and 15 successful main/schedule daily audits. Run #44898036259 (2026-11-21) is a push smoke with only two observations; #44897289838 is the first scheduled capture. Failed #44897739711 is a push execution.

## Capture #325
[Run #47618764356](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47618764356), main/schedule/success, 2026-12-06 06:36:34 UTC, source SHA a16c9f240a5dbcc8a9ef0a496c6d501281941e9b. All 16 job steps passed.

| Artifact | ID | Bytes | SHA-256 |
|---|---:|---:|---|
| Raw candles | 15974142998 | 153,982 | 1d38a1a89db5ee65c4ef5c0d9f8ead64be0df8b2dec15813c973ac6b5e242708 |
| Historical-only | 15974755992 | 4,871 | 30bb00909e5516e24bbf14944adb59289e4ed033bc695a277326b58e68d1b5a6 |
| Classic forward evidence | 15973809418 | 933 | 0f440a551add2270a5f647198ef3dd5f5fcb312e7500eb6f10666ca32a94d180 |
| Liquidity Lab | 15973599850 | 718 | c0baa5f4f484885b7c4c4d0326a574f6173035f064c6b1dc2457ae4e3e8b92e7 |

All archives passed ZIP CRC and JSON parsing; all SHA-256 values matched GitHub artifact metadata. Embedded forward-record hashes matched. Raw closed candles: 2,600/1,300/650 at 15m/30m/1h, zero duplicate timestamps, gaps, out-of-order records or invalid OHLCV. Cross-timeframe reconstruction: 1,300 complete 30m groups, 649 complete 1h groups plus one partial boundary, zero mismatches.

## Cadence
Across 318 intervals between 319 successful scheduled captures: min 38.05m, median 59.40m, P90 104.02m, P95 131.52m, max 164.67m. Every interval exceeded 15m; 149 exceeded 60m. Latest #324→#325 was 56.63m. Run gaps are not exact missed cron-slot counts.

## Daily paper audit #25
[Run #47585731885](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47585731885), genuine main/schedule/success. Artifact ID 15959838887, 2,959 B, SHA-256 b06d423f37c12f078789c9f16f8f3225581263388901c51c49289fad3e17dfe5; ZIP CRC and JSON parse passed.

25 read records; 2 duplicate observations; unique bars 25/25/23. Full-window expected/observed/missing: 96/25/71 (15m), 48/25/23 (30m), 24/22/2 (1h). Internal missing: 67/21/0; leading/trailing: 1+3, 0+2, 1+1. No candidates, open trades, closed trades or resolved outcomes. 7 bps one-way-per-side fee is illustrative, not measured. Performance sufficiency and all authorization/profitability flags false. Daily #26 scheduled 2026-12-06 23:28 UTC, not yet due at audit cutoff.

## Classic Macro-Off
Scores: 15m 4/7 bull, 1/7 bear; 30m 5/7 bull, 0/7 bear; 1h 4/7 bull, 2/7 bear. ADR14 3,940.0714 USDC; utilization 42.0551%. No EMA crossover; all frames blocked by outside EU/US session, weekend and no new EMA cross. No hypothetical trade/risk ladder.

Preserved baseline: EMA9/21, 5/7 of seven factors, ADR14, ATR14×1.5, 1R/2R/3R. Exact TradingView VWAP/session, confirmation RSI merge, DMI/ADX and ATR initialization remain unverified. Macro-On eight-factor and experimental BTC-only Lab remain separate.

## Merge / safety
PR #175, docs-only, merged as b2ff7323b6b44af22f30278ffab7dfc7f4848ecb after exact-head CI #47614388113 passed. Previous main CI #47600503419 passed; post-merge CI for the merge commit remains to be checked. No production code, workflows, cron, Pages or trading permissions changed. Research-only; no paid feeds, secrets, live Discord, wallet orders or automatic trading.
