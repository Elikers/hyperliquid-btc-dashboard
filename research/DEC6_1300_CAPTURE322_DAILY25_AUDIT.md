# Capture #322 and daily #25 audit — 2026-12-06 13:00 Manila

## Provenance and Actions

- Actions inventory: 943 unique runs from all 10 pages. 375 schedule, 280 push, 286 pull_request, 2 workflow_dispatch. 15 failures (8 push, 7 pull_request); zero scheduled failures.
- 317 successful main/event=schedule capture runs; 15 successful main/event=schedule daily audits.
- #44898036259 is a Nov 21 push smoke with two observations only; #44897289838 is the first genuine scheduled capture; #44897739711 is a failed push, not schedule.
- Latest capture #322: [run #47609451438](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47609451438), event=schedule, main, success, 2026-12-06 04:41:35Z, SHA a16c9f240a5dbcc8a9ef0a496c6d501281941e9b. All 16 steps passed.
- Main research-safety CI [#47600503419](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47600503419) passed on current main.

## Artifact integrity — capture #322

All four ZIPs were downloaded. ZIP CRC and JSON parsing passed; SHA-256 matched the Actions artifact metadata.

| Artifact | ID | Bytes | SHA-256 |
|---|---:|---:|---|
| Raw candles | 15970950205 | 153,961 | aa1c7229404aaccdbaf0abb13d9d8ff1a210fb475ef7e734485e82d3ffa49506 |
| Historical-only | 15969923514 | 4,883 | a57aa0e69fcd967df952cb8ab00e12c57271f41d0c2fdd4dc16ecae376d5e400 |
| Classic forward evidence | 15970960177 | 934 | 25c52210fa724afaecec877039dca2759b3132c00c8f8c0f07166bdfce5868f6 |
| Liquidity Lab | 15969834357 | 724 | 088e46e7be9c1413cb564708e20557930598e47773f83f65dcf569bd90c47d45 |

Embedded record checksums recomputed correctly: Classic 77f91cb1c2fdf8a4e289b29aa66dc81da9b10293334869d7d3a4bdf7096a0cd9; Lab 7b00cc7747ea8ca840d47ee5f5268501fc1eeb559f27cdc65219b1f735f60786.

Candle counts 15m/30m/1h = 2,600/1,300/650. Each timeframe: zero duplicate timestamps, zero internal interval gaps, zero invalid OHLCV. Cross-timeframe reconstruction: 1,300 complete 30m groups, 649 complete 1h groups plus one partial/non-overlap boundary, zero mismatches.

## Capture cadence

Across 316 intervals between 317 successful scheduled main captures: min 38.05m, median 59.49m, P90 104.02m, P95 131.52m, max 164.67m. All 316 intervals exceeded 15m; 149 exceeded 60m. Latest #321→#322 gap 65.33m. These are run-creation gaps, not exact missed cron slots. Eight configured UTC opportunities/hour are best-effort; 15-minute target remains unmet.

## Daily paper audit #25

Latest genuine scheduled daily audit remains [#25 / run #47585731885](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47585731885); #26 was not due at the cutoff (23:28 Manila). Downloaded artifact ID 15959838887, 2,959 bytes; ZIP CRC passed, JSON parsed, SHA-256 b06d423f37c12f078789c9f16f8f3225581263388901c51c49289fad3e17dfe5 matched metadata.

- 25 read records; 2 duplicate observations.
- Ledger unique bars 25/25/23 (15m/30m/1h).
- Full-window expected/observed/missing: 96/25/71, 48/25/23, 24/22/2.
- Internal gaps: 67/21/0; leading/trailing: 1+3, 0+2, 1+1. Ledger missingClosedBars 67/21/1 is internal-gap count, distinct from full-window hourly missing=2.
- Candidates/open/closed/resolved: 0/0/0/0. No performance sufficiency.
- Fees: illustrative 7 bps one-way per side on entry and exit notional, not measured costs. Causal entry at first later observed candle open; gaps may yield DATA_GAP; conservative stop-first handling.
- All original-Viprasol verification, profitability, Discord and automatic-trading flags false.

## Classic Macro-Off and parity

Capture #322 scores (bull/bear): 15m 5/0, 30m 5/0, 1h 4/2. No new EMA9/21 cross. ADR14 3,940.0714 USDC; UTC-day utilization 42.0551%. All frames blocked by outside EU/US session, weekend and no new EMA cross; no direction/risk ladder.

Original configuration preserved: macro OFF, EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5, 1R/2R/3R. Generic candidate output separately retains an eight-factor/macro-unverified diagnostic; do not conflate it with Classic Macro-Off. Pine VWAP/session anchor, 15m confirmation RSI merge, DMI/ADX and ATR initialization/warmup remain unverified. Independent original Pine export remains absent, so parity gate remains blocked. Macro-On and experimental BTC-only Lab remain separate.

No production source, workflow, schedule, Pages chart, settings or permissions changed. No paid feeds, secrets, live alerts, wallet orders or automatic trading. Profitability unverified.
