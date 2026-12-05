# Full Actions, Capture #299 and Daily #24 Audit — 2026-12-05 14:20 Manila

## Scope and provenance

Main SHA: `d458ddf1de95236e078b848e6da6a1c5119f9ce2`. Required continuity documents read before inspection: PROJECT_STATE.md, DECISIONS.md, HANDOFF.md and research/VERIFICATION_STATUS.md.

All nine pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100` were retrieved and deduplicated: **866 runs**. Events: 348 schedule, 268 push, 248 pull_request, 2 workflow_dispatch. Fifteen failures: 8 push and 7 pull_request; zero scheduled failures. This is a full inventory, not merely current-main commit-scoped runs.

Genuine main/event=schedule/success counts: 293 capture runs and 14 daily paper audits. November 21 provenance: #44898036259 was a push smoke with two observations only; #44897289838 was the first scheduled capture; #44897739711 was a failed push, not schedule.

## Capture #299

[Run #47486855530](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47486855530), created 06:02:31Z, main/schedule/success, head SHA matches main. All 16 steps passed. The job log confirms compileall and 319 tests passed in 0.625s; collection, evaluation, evidence generation and all uploads succeeded.

### Downloaded archive integrity

| Artifact | ID | Size | SHA-256 | ZIP CRC |
|---|---:|---:|---|---|
| Historical-only | 15918757353 | 4,968 B | 3d8a3302d3b5d6fbf27329852ff1e47ca50cbe878adefdb7496a5b0292a38109 | pass |
| Liquidity Lab | 15918687594 | 711 B | 3d9322b0470a769c52bce6d942f886453d03388d475ba37e20284fd2180da5fb | pass |
| Classic paper evidence | 15918459317 | 906 B | 99744a064649ec6887d20cebd894d65e6e8c37870f8eb0901978fa295385ccc5 | pass |
| Raw candles | 15918369524 | 153,486 B | 0d00e2ba42921a9d0c246dcefe0b84627104d3e41624e8bc0da960eec23bb900 | pass |

All hashes independently recomputed from downloaded ZIP bytes and matched GitHub metadata. All JSON members parsed. Raw candle counts: 2,600 / 1,300 / 650 for 15m / 30m / 1h. Zero duplicate timestamps, interval gaps or invalid OHLCV; values are numeric strings in the JSON and were converted before validation. Cross-timeframe reconstruction matched 1,300 complete 30m and 650 complete 1h bars with zero mismatches.

### Capture cadence

Across 293 scheduled successes: 292 run-creation intervals; min 38.867m, median 59.750m, P90 104.300m, P95 131.517m, max 164.667m. All 292 exceed 15m; 140 exceed 60m. Latest #298→#299 57.917m. The best-effort cron is 7,12,22,27,37,42,52,57 UTC. These are run-creation intervals, not exact missed cron slots. The 15-minute goal remains unmet.

## Daily paper audit #24

[Run #47453259950](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47453259950), main/schedule/success. Downloaded artifact `btc-paper-audit-47453259950`, ID 15903032136, 2,866 B. ZIP CRC passed, SHA-256 matched GitHub metadata: `74c7d26c94b241be84ada6b839e63c4ea2f51ee31be6011d57ae6b62fe14d7b6`. JSON parsed.

| Timeframe | Expected | Observed unique | Missing | Internal | Leading | Trailing | Coverage |
|---|---:|---:|---:|---:|---:|---:|---:|
| 15m | 96 | 21 | 75 | 72 | 0 | 3 | 21.875% |
| 30m | 48 | 21 | 27 | 26 | 0 | 1 | 43.75% |
| 1h | 24 | 20 | 4 | 2 | 1 | 1 | 83.33% |

Ledger: 21 read records, zero duplicate observations, zero hypothetical candidates, zero open, zero closed and zero resolved outcomes. All performance-sufficiency flags false. Fee hypothesis is 7 bps one-way per side, illustrative only. Schedule report: 21 successful observations in 24h, 192 configured opportunities under current cron, largest run-creation gap 139.7m; exact missed slots unverified. Daily #25 due 2025-12-05 23:28Z (Dec 6 07:28 Manila), not yet due at audit cutoff.

## Classic Macro-Off

#299 scores: 15m/30m/1h bull 1/7, bear 5/7; no new EMA9/21 crossover. ADR14 3,988 USDC; UTC-day usage 71.7402%. Blocked by OUTSIDE_EU_US_SESSION, WEEKEND, NO_NEW_EMA_CROSS. No hypothetical direction or risk ladder. Settings remain EMA9/21, 5/7 of seven factors, ADR14, ATR14×1.5, 1R/2R/3R. Exact Pine factor/session/VWAP/lower-timeframe/ATR parity remains unverified. Macro-On eight-factor remains separate and blocked by NQ1! provenance; BTC-only Lab remains experimental and separate.

## Disposition

No safe deterministic production source defect was identified. No production source, schedule, Pages asset, strategy setting or permission changed. Zero trades and sparse observations are not evidence of profitability. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading.
