# December 10, 2026 — 05:59 Manila autonomous audit

## Repository and Actions

Production main: `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. The complete requested Actions API was retrieved across 13 populated pages: **1,205 unique runs**, 467 schedule, 429 pull_request, 307 push, 2 workflow_dispatch; 1,190 successes and 15 failures. All failures are non-scheduled (7 pull_request, 8 push); zero scheduled failures. The capture workflow has no failures. The only failed daily-audit execution is historical push run [#44897739711](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897739711), whose artifact-collection step failed; logs were not accessible via the connected fetch endpoint, so cause is unconfirmed.

Historical provenance: [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first real scheduled capture. [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a November 21 push smoke, not schedule evidence.

## Capture #402

[Run #402 / 48413908897](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48413908897) is main/event=schedule on the production SHA; all 16 job steps succeeded. Four actual archives were downloaded; each passed ZIP CRC, JSON parsing, exact size and SHA-256 comparison with GitHub metadata:

| Archive | Size | SHA-256 |
|---|---:|---|
| Raw candles | 154,299 B | `1e5167860a72a87d8f351d8f486680162f18f76b351346dd5bd80316a2074a06` |
| Historical-only | 4,751 B | `42de52db339b95e29541941095ec839a1634cc4943a6d91e61757c0743a698db` |
| Liquidity Lab | 734 B | `5c35627fc26f7f470a6fb57d53d0f29afde3993b9f63783fc1b6c9e5b6cf2c43` |
| Classic evidence | 944 B | `e215f1b5510e152c3c14177cc3180606554507666f677aaa7a18cf1c9c3e63c2` |

Raw 15m/30m/1h counts: **2,600/1,300/650**. Independently checked ordering, timestamp uniqueness, expected intervals, OHLC bounds, finite values and nonnegative volume: zero duplicates, gaps or invalid candles. Reconstructed 1,299 complete 30m and 649 complete 1h aggregates with zero OHLCV mismatches. Historical-only candles are not forward observations.

There are **396** successful main/event=schedule capture runs and **395** consecutive intervals; all 395 exceed 15 minutes. Minimum 38.05m, median 59.90m, P90 101.58m, P95 125.72m, maximum 164.67m; 196 intervals exceed 60m. Latest #401→#402 is 66.40m. The 15-minute objective remains unmet; cron is best-effort.

Classic Macro-Off #402: 15m bull/bear 1/6, 30m 4/2, 1h 7/0. No EMA9/21 crossover. ADR14 3,916.1429 USDC, utilization 107.9889%; ADR_EXHAUSTED and NO_NEW_EMA_CROSS blocked entries. Source settings remain EMA9/21, 7 factors, 5/7 threshold, ADR14, ATR14×1.5, 1R/2R/3R. Pine parity remains unverified. Macro-On eight-factor NQ1! and BTC-only experimental Lab remain separate.

## All 18 scheduled daily audits

Genuine scheduled main runs: #7–#13, #15, #17, #20–#28. Runs #14, #16, #18 and #19 were push-triggered. All 18 actual `btc-paper-audit-*` ZIPs were downloaded. **18/18** passed ZIP CRC, JSON parsing, byte-size comparison and SHA-256 comparison against GitHub artifact metadata; none was expired or missing.

Across overlapping 24-hour reports, not independent samples:

- 385 read-record appearances; 25 duplicate-observation appearances.
- Missing-bar appearances: 1,234 (15m), 435 (30m), 54 (1h).
- 12 hypothetical candidates: nine DATA_GAP, one OPEN, two resolved SL; no TP outcomes.
- Every report assumes 7 bps one-way cost per side; it is not measured execution.
- All reports keep originalViprasolVerified, discordEligible, automaticTrading, profitableStrategyVerified and profitabilityClaimAllowed false.

Latest [daily #28 / 48195253198](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48195253198): 22 read records, zero duplicates; 15m/30m/1h observed 22/22/22 and ledger missing 69/24/1. Coverage is 22/96 (22.92%), 22/48 (45.83%), 22/24 (91.67%). One 15m LONG remains DATA_GAP after one forward bar; one 1h SHORT resolved SL after two forward bars (-1R gross, -1.0732236R illustrative net); no 30m candidate. Daily #29 is not due yet (cron 23:28 UTC / 07:28 Manila).

## Source and safeguards

Reviewed both workflows and `classic_macro_off.py`, `classic_decision.py`, `forward_observation.py`, and `risk_ladder.py`. The scheduled capture uses best-effort minute slots 7,12,22,27,37,42,52,57 UTC; no dependable 15-minute guarantee. Daily replay deduplicates observations, excludes pre-observation bars from executable entries, marks gaps unresolved, uses stop-first OHLC resolution and applies the illustrative fee model. No reproducible current-main code/test defect was found. No production source or schedule changes were made.

No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. Do not infer profitability from two bars, sparse samples, or zero trades. Production main and Pages remain untouched.
