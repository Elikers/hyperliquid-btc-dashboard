# December 9, 2026 — 03:58 Manila audit: capture #383 and daily audit #27

## Verdict

- Production main remains 759bf4d563b9e8b079cff65b416ad4d3a75213e1.
- Capture #383 succeeded on main/event=schedule; all 16 job steps passed.
- Four capture ZIPs and one daily audit ZIP passed CRC, JSON parsing and SHA-256 metadata checks.
- 362 successful scheduled captures in the newest 1,000-run inventory; all 361 consecutive intervals exceeded 15 minutes (median 59.92m, maximum 164.67m).
- Daily #27: 20 records, one duplicate, coverage 20/96 15m, 20/48 30m, 19/24 1h; two unresolved DATA_GAP hypothetical trades, zero closed.
- Original Viprasol parity and profitability remain unverified.

## Actions provenance

Actions API total_count 1,126; newest 1,000 unique runs inspected. Events: 429 schedule, 356 pull_request, 215 push. Outcomes: 997 success, three failures. Failures: PR #46536798032 and push #46147683092 and #44963599180; no scheduled failure in the inspected window.

362 successful main/event=schedule Capture BTC research candles runs. Across 361 intervals: minimum 38.05m, median 59.92m, P90 100.32m, P95 125.72m, maximum 164.67m; 361/361 exceed 15m and 180 exceed 60m. Latest capture #383, run 48147616788, created 2026-12-08 19:54:46 UTC / Dec 9 03:54:46 Manila. Previous #382 was 62m22s earlier.

The first genuine scheduled capture remains https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838. November 21 #44898036259 is a push smoke with two observations and is excluded from scheduled evidence.

## Capture #383 actual artifact verification

| Artifact | ID | Size | SHA-256 |
|---|---:|---:|---|
| Raw candles | 16207624135 | 154244 B | 97dd91d291b151e1caf22b0273f0b083a09c12e81f646cdc1533b87c6aa75597 |
| Historical-only | 16209441147 | 4745 B | ea072e273ec736013fd0a186113f3b2469043530a468f4a50170f32cc80bb95b |
| Liquidity Lab | 16209316330 | 731 B | d599868752f800390004d4e6772a93a6d99a0a987bbbfc8e483d18835bc3554f |
| Compact evidence | 16210040899 | 917 B | 25d57e9e022b68f18e7e803d27df267b2c6c9b7afc7e601d7a99cf02a47d2033 |

All four ZIP CRC tests passed, JSON parsed, and computed ZIP digests matched GitHub artifact metadata. Raw closed candles: 2,600/1,300/650 for 15m/30m/1h; after parsing numeric-string OHLCV, zero duplicate timestamps, out-of-order timestamps, interval gaps or invalid OHLCV. Cross-timeframe reconstruction: 1,299 complete 30m groups and 649 complete 1h groups, one partial boundary per higher timeframe, zero OHLCV mismatches. Historical-only recovery is excluded from prospective evidence.

Classic Macro-Off #383: bull/bear scores 15m 6/0, 30m 4/1, 1h 4/2; no new EMA9/21 crossover. ADR14 3,948.2857 USDC, utilization 49.8951%. No hypothetical entry or risk ladder. Macro-On remains separately gated on NQ1! provenance; BTC-only Lab remains experimental.

## Daily paper audit #27

Scheduled run 47951893541, artifact 16119761513, 3,237 B. CRC and JSON parsing passed; ZIP SHA-256 3d0745525b8a191250fb5bd0fe7b0f8afafb66bb37f4c6b1d4b26048ca21a8d0 matched metadata.

- Read records 20; duplicate observations 1.
- Unique coverage: 15m 20/96, 30m 20/48, 1h 19/24.
- Missing bars: 76/28/5; ledger-specific missing: 71/26/5.
- Hypothetical candidates two LONG; open/unresolved two; closed/resolved zero.
- Both are DATA_GAP: 15m has one forward bar; 30m has two. No verified exit or realized R.
- Fee hypothesis: illustrative 7 bps one-way per side, not measured execution.
- All performance-sufficiency, profitability and original-parity flags false.

17 successful genuine scheduled daily audits #7–#27; push/manual executions excluded. Daily #28 is not yet due at the audit cutoff.

## Source, parity and safety

Capture workflow cron remains 7,12,22,27,37,42,52,57 UTC. The #383 compile/unit-test gate passed. Classic Macro-Off remains EMA9/21, seven factors, 5/7, ADR14, ATR14 x1.5 and 1R/2R/3R. Independent parity still needs VWAP/session anchoring, higher-timeframe RSI/security merging, DMI/ADX initialization, ATR14 warmup and independently sourced original TradingView reference bars. No deterministic production defect was established, so no speculative source repair was made. Macro-On eight-factor and experimental Lab remain separate. No production source, cron, Pages, settings, secrets or permissions changed; no paid feeds, live Discord alerts, wallet orders or automatic trading.

PR #203 remains open and unmerged. Head 1c5e5d98d401a18cec45560215ee3902bb6d49c8; exact-head research-safety CI #48132609771 passed with event=pull_request. This is PR CI, not scheduled capture evidence.