# December 10, 2026 — 05:59 Manila: Capture #402 audit

## December 10, 2026 — 05:59 Manila audit (capture #402)

Production main remains `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. This is a documentation-only update on PR #204; no production source, workflow, Pages, strategy, permission, alert, or wallet changes.

- Full Actions API: all 13 populated pages, **1,205/1,205 unique runs**; 467 schedule, 429 pull_request, 307 push, 2 workflow_dispatch; 1,190 success and 15 failure. All 15 failures are non-scheduled (7 pull_request, 8 push); zero scheduled failures. Capture workflow had no failed runs; daily-audit's only failure is historical push run #44897739711.
- Genuine scheduled capture: [#402 / 48413908897](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48413908897), main, event=schedule, production SHA, all 16 job steps successful. Created 2026-12-09 21:52:01 UTC / Dec 10 05:52:01 Manila.
- Downloaded all four actual capture ZIPs and compared computed SHA-256 and byte size with GitHub artifact metadata; all ZIP CRCs and JSON parsing passed: raw 154,299 B / `1e5167860a72a87d8f351d8f486680162f18f76b351346dd5bd80316a2074a06`; historical-only 4,751 B / `42de52db339b95e29541941095ec839a1634cc4943a6d91e61757c0743a698db`; liquidity Lab 734 B / `5c35627fc26f7f470a6fb57d53d0f29afde3993b9f63783fc1b6c9e5b6cf2c43`; compact Classic evidence 944 B / `e215f1b5510e152c3c14177cc3180606554507666f677aaa7a18cf1c9c3e63c2`.
- Raw closed candles: 15m/30m/1h = **2,600/1,300/650**; all ordered, unique, zero interval gaps and zero invalid OHLCV. Reconstructed 1,299 complete 30m groups and 649 complete 1h groups; zero OHLCV mismatches. Historical-only recovery remains excluded from forward evidence.
- Capture cadence: **396** successful main/event=schedule capture runs and **395/395** intervals exceed 15m; min 38.05m, median 59.90m, P90 101.58m, P95 125.72m, max 164.67m; 196 intervals exceed 60m. Latest #401→#402 = 66.40m. GitHub cron remains best-effort and does not meet the 15-minute objective.
- Scheduled daily audit inventory: **18** successful main/event=schedule runs (#7–#13, #15, #17, #20–#28); four intervening numbered runs (#14, #16, #18, #19) were push-triggered and are excluded. No scheduled daily failures. Latest actual report remains [#28 / 48195253198](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48195253198); #29 is not yet due (workflow cron 23:28 UTC / 07:28 Manila).
- Re-downloaded daily #28 archive (3,350 B); ZIP CRC, JSON parse, size and SHA-256 matched metadata: `c1480afa51f6f5b5c7180dce6a3f96ba6c8f0b2895ae644290cb0789236cc59f`. JSON: 22 read records, zero duplicate observations; 15m/30m/1h observed 22/22/22, ledger missing 69/24/1; 24h coverage 22/96, 22/48, 22/24 (22.92%, 45.83%, 91.67%). One 15m LONG remains DATA_GAP after one forward bar; one 1h SHORT resolved SL after two forward bars (-1R gross, -1.0732236R illustrative net); no 30m candidate. Fee hypothesis 7 bps one-way per side, not measured execution. All performance-sufficiency, profitability, Pine-parity, Discord and automatic-trading flags remain false.
- Classic Macro-Off #402: bull/bear scores 15m 1/6, 30m 4/2, 1h 7/0; no EMA9/21 crossover on any timeframe. ADR14 3,916.1429 USDC; utilization 107.9889%; entries blocked by ADR_EXHAUSTED and NO_NEW_EMA_CROSS. Preserve 7 factors / 5-of-7, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor NQ1! path and BTC-only experimental Lab remain separate. Pine parity remains unverified.
- Historical trigger references remain distinct: first genuine scheduled capture #44897289838; November 21 push smoke #44898036259 is not scheduled evidence.

Research-only boundary unchanged: no paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. Do not infer profitability from sparse bars or zero trades.


## Artifact checks

All five downloaded ZIPs (four capture artifacts plus daily #28) passed ZIP CRC and parsed as valid JSON. Their byte sizes and SHA-256 values matched GitHub's artifact metadata. Raw candle validation and cross-timeframe aggregation checks were independently recomputed from the downloaded JSON.

## Current decision

No deterministic production source/test defect was reproduced. The scheduled workflows are succeeding, but capture cadence remains materially slower than the 15-minute research objective. Do not change production scheduling or introduce a paid/always-on service without separate review. Continue independent original Viprasol Classic Macro-Off parity; Macro-On and experimental Lab remain separate.
