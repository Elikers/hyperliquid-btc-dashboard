# ELIKERS BTC Dashboard — December 7, 2026, 21:27 Manila

## Executive result

- Main at audit start: `ad38b459ec33ade507bbb5535b6744985bf0b230`.
- Latest genuine scheduled main capture: [#355 / 47823531551](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47823531551), successful, created 20:46:26 Manila.
- All four capture archives downloaded, ZIP CRC-tested, JSON-parsed, and SHA-256 matched GitHub artifact metadata.
- Latest real scheduled daily audit remains #26; #27 is not yet due.
- 15-minute collection target remains unmet.

## Actions inventory

Fetched all ten pages of the requested Actions runs endpoint. GitHub total_count 1,041; 1,000 unique runs returned, 41 outside the window excluded. Events: 412 schedule, 323 pull_request, 265 push. Conclusions: 987 success, 13 failure. Failures: 7 pull_request safety, 3 push safety, 1 push daily audit, 2 push historical backtest; no scheduled failures in the returned window.

349 successful main/event=schedule captures (#2 through #355). Across 348 intervals: min 38.05m, median 59.18m, P90 101.58m, P95 125.72m, max 164.67m; all 348 exceed 15m, 161 exceed 60m. Recent gaps: #351→352 89m30s; #352→353 76m51s; #353→354 55m32s; #354→355 62m54s. The November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is push smoke with two observations only; first genuine scheduled capture is [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838).

## Capture #355 artifacts

Run #355 is main/event=schedule, source SHA `ad38b459ec33ade507bbb5535b6744985bf0b230`. All substantive steps and uploads succeeded.

| Artifact | ID | Bytes | SHA-256 |
|---|---:|---:|---|
| Raw candles | 16061136304 | 154,195 | `aae6caf4c1204291009f15301399d688a4912d7d4bbaee89d7231ac92db2fad8` |
| Historical-only | 16061096476 | 4,847 | `79c2de40c703ecb49a842827c7c7804126bfa162916f9a65b06ddbd053831550` |
| Classic evidence | 16060881853 | 929 | `a0aedb12486390e8f7f23e6260a3e948120938c78e3a99129d5909d598d2fa17` |
| Liquidity Lab | 16059679399 | 735 | `fc0561d9c725a8ea93c65d5702c982641150b313911d00ba92364c054cc658cc` |

All CRCs and JSON parsing passed; all hashes match GitHub digests. Raw closed bars 15m/30m/1h = 2,600/1,300/650; zero duplicates, interval gaps, out-of-order timestamps or invalid OHLCV. Historical-only archive has 96/48/24 bars and is excluded from forward evidence. Lab is separate and marks future outcomes unknown.

Classic Macro-Off: bull/bear scores 15m 0/7, 30m 1/5, 1h 4/2. No new EMA9/21 crossover, direction or risk ladder. ADR14 4,046.428571 USDC; utilization 70.6796%. Verification, Discord, automatic trading and profitability flags false.

## Daily paper audit #26

[Run #26 / 47720147425](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47720147425) is a genuine main/event=schedule success. 16 such daily audit runs appear in the 1,000-run window, all successful. #27 is not yet due (23:28 UTC / 07:28 Manila).

Actual artifact ID 16017022981, 2,977 B, SHA-256 `18d371c631b3cbcdd7f9fa902444c59a049913e1d00b806c87ee1a222fb0a6dc`; CRC, parse and digest passed. 26 read records, 2 duplicate observations. Unique ledger bars 26/26/24; ledger missing 67/21/0. Separate 24h coverage 26/96, 25/48, 23/24 (27.08%, 52.08%, 95.83%); missing 70/23/1. Candidates/open/closed/resolved 0/0/0/0; performanceSufficient false. Cost hypothesis 7 bps one-way per side, illustrative only. Causal later-candle entry, stop-first same-bar, adverse gap, TP1 breakeven and data-gap restrictions retained. No profitability inference.

## Source and constraints

Inspected capture and daily-audit workflows and Classic decision/factor/ADR/ATR/parity modules. Cron remains capture `7,12,22,27,37,42,52,57 * * * *` UTC and daily audit `28 23 * * *` UTC. Preserve Classic Macro-Off EMA9/21, 5/7 of seven, ADR14, ATR14×1.5, 1R/2R/3R; Macro-On eight-factor and Lab stay separate. Original Pine parity remains unverified pending authenticated TradingView exports and VWAP/session, ADR boundary, HTF RSI, DMI/ADX and ATR warmup comparisons. No deterministic code/test failure found; no production changes made. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.
