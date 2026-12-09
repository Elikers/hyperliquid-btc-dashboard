# December 8, 2026 — 14:47 Manila audit

## Verified progress
- Current main: `759bf4d563b9e8b079cff65b416ad4d3a75213e1`.
- Scheduled capture #371 / 48004101422 succeeded on main; all capture steps passed.
- Four actual capture ZIPs and the daily #27 JSON ZIP were downloaded, CRC-tested, parsed and SHA-256 matched against GitHub artifact metadata.
- Raw candle counts 15m/30m/1h: 2,600/1,300/650; no duplicate timestamps, interval gaps or invalid OHLCV.
- Daily #27: 20 read records, 1 duplicate; 24h coverage 20/96, 20/48, 19/24; missing 76/28/5; ledger missing 71/26/5; two hypothetical LONGs remain DATA_GAP (one and two forward bars); zero resolved.
- Fees: illustrative 7 bps one-way per side. All performance/profitability flags false.
- Macro-Off #371: 15m 5/7 no crossover; 30m 5/7 raw LONG blocked outside session; 1h 4/7 no crossover. ADR14 3,948.2857 USDC; 30.7982% utilization.
- Actions inventory: 1,097 total, first 1,000 unique inspected; 422 schedule, 350 pull_request, 228 push; 992 success, 8 failures (6 PR, 2 push, 0 schedule). 355 successful main/schedule captures in returned window; 354/354 intervals >15m, median 59.75m, max 164.67m.
- 17 successful main/schedule daily audits (#7–#27) in returned window.

## Historical provenance
- #44898036259 (2026-11-21) is a push smoke with two observations, not scheduled evidence.
- #44897289838 is the first genuine scheduled capture.

## Preserved boundaries
Classic Macro-Off remains EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and BTC-only Lab remain separate. Pine parity and profitability unverified. No production source, schedule, Pages, credentials, Discord alerts, wallet orders or automatic trading changed.
