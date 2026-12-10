# December 10, 2026 — 07:59 Manila GitHub audit

## Scope and provenance
- Repository: Elikers/hyperliquid-btc-dashboard
- Production main: 759bf4d563b9e8b079cff65b416ad4d3a75213e1
- Full Actions API: 13 pages, 1,212 unique runs.
- First scheduled capture: #44897289838.
- November 21 #44898036259 is a push smoke and excluded from scheduled evidence.

## Actions inventory
- 1,197 successes; 15 failures.
- Events: 469 schedule, 434 pull_request, 307 push, 2 workflow_dispatch.
- Failures: 7 pull_request, 8 push, zero schedule.
- Failed run IDs: 46536798032, 46147683092, 44963599180, 44961487475, 44956803305, 44956743245, 44956075345, 44954306734, 44897739711, 44895687785, 44894718022, 44893501442, 44893487622, 44890019678, 44890002483.

## Capture cadence
- 398 successful main/event=schedule captures, run numbers #2–#404.
- 397 intervals: min 38.05m, median 59.90m, P90 101.58m, P95 125.72m, max 164.67m.
- 397/397 exceeded 15 minutes; 197 exceeded 60 minutes.
- Latest #403→#404: 57m41s.

## Capture #404
Run: https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48434507317. ID 48434507317, genuine schedule, main, production SHA, success, 16/16 steps.

| Artifact | ID | Bytes | SHA-256 |
|---|---:|---:|---|
| btc-research-candles-48434507317 | 16349257959 | 154307 | e4888b456245de35127661847afe69e3f37aca6d31233ea025c419bd6d521aa0 |
| btc-historical-candles-48434507317 | 16349865449 | 4765 | cb8125b23c04c69b4ea27b3bf80c931d86cf47b371a832da4d166f9c7bec091c |
| btc-liquidity-forward-48434507317 | 16349910355 | 735 | dc29900de562aae2c0ceb645ce75bed01d796ed6d9e5cd17ae765dc7d94793ba |
| btc-paper-evidence-48434507317 | 16349965325 | 954 | 89adbc485e6b654e79f41e5e895ed5c10900eb039a89b6fb5cceecd7281cd49f |

All four ZIP CRC checks passed; JSON parsed; sizes and SHA-256 matched GitHub artifact metadata. Raw 15m/30m/1h counts 2600/1300/650; zero duplicates, interval gaps or invalid OHLCV. Forward evidence bull/bear 15m 5/0, 30m 5/1, 1h 6/0; ADR14 3916.14 USDC, utilization 107.9889%; no EMA crossover; entries blocked by ADR exhaustion and session/no-crossover gates.

## Daily paper audit
The workflow is active, scheduled 23:28 UTC daily. The inventory contains 18 successful main/event=schedule runs: #7–#13, #15, #17, #20–#28. Push runs #14, #16, #18, #19 are excluded. Zero scheduled failures. Daily #29 is not present at the 07:59 Manila cutoff, approximately 31 minutes after its configured time; classify as overdue/not yet observed, not a failed run.

Latest #28: https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48195253198. Artifact 16232692305. Re-downloaded 3,350-byte ZIP; CRC passed, JSON parsed, SHA-256 c1480afa51f6f5b5c7180dce6a3f96ba6c8f0b2895ae644290cb0789236cc59f matches metadata. 22 records, zero duplicates; observed bars 22 per timeframe; ledger missing 69/24/1; coverage 22.92%/45.83%/91.67%; 24h unobserved bars 74/26/2. One 15m LONG DATA_GAP after one forward bar; one 1h SHORT SL after two forward bars (-1R gross, -1.0732R illustrative net); no 30m candidate. Fee assumption 7 bps one-way per side. All performance/profitability flags false.

## Strategy and safety
Classic Macro-Off: EMA9/21, seven factors, 5/7, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor NQ1! provenance gate remains separate; BTC Lab remains experimental. Pine parity and profitability remain unverified. No production source/workflow/Pages/settings changes, paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.

## CI and documentation
Prior PR #204 head 244923e10ed4d0b3c752be8bd0bd1efb5528ef87 passed exact-head research-safety CI in run #48426486610. This new documentation head requires fresh exact-head CI.