# Capture #306 — Full Actions and paper-audit verification

**Audit cutoff:** 2026-12-05 22:30 Asia/Manila / 14:30 UTC  
**Main:** `d458ddf1de95236e078b848e6da6a1c5119f9ce2`  
**Capture:** [#47526582613](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47526582613)  
**Daily audit:** [#47453259950](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47453259950)

## Actions provenance

Nine populated pages of the repository Actions API were retrieved (page 10 empty): 889 unique executions; 355 schedule, 268 push, 264 pull_request, 2 workflow_dispatch. Fifteen historical failures: eight push and seven pull_request; zero scheduled failures. There are 300 successful main/event=schedule captures and 14 successful main/event=schedule daily audits. Push, pull_request and workflow_dispatch executions are excluded from scheduled success.

The November 21 reference [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a push smoke with two observations, not scheduled. [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture. Failed [#44897739711](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897739711) is push, not a scheduled failure.

## Capture #306

Main / schedule / success, created 2026-12-05 13:43:54Z. All 16 steps passed, including compile/test gate, closed-candle collection, Classic evaluation, separate Lab observation and uploads.

All four downloaded artifacts passed ZIP CRC, JSON parsing and GitHub artifact SHA-256 metadata comparison:

| Artifact | ID | Bytes | SHA-256 |
|---|---:|---:|---|
| Historical-only | 15935511550 | 4,981 | `88a6fc52bfeb923b0c56ec5fab8e3b47e88c8bafd0c3fd0d6e5503fc438134a7` |
| Liquidity Lab | 15935496523 | 723 | `ccd742a459e4477fcffa7933b578ec7ebe711c959eb147ee27f0b6bfbe85b6b6` |
| Classic paper evidence | 15935322174 | 938 | `a6a76477d3eb78e6b0c08c18120d32ca180ab7cceabc0182cde7c38263b72d35` |
| Raw candles | 15935297208 | 153,849 | `97f207dc5b8a318c426a6e8b7147f56e0f2fa1503f9cff1c1e1aaa2a6fac6e61` |

Raw closed bars: 15m/30m/1h = 2,600/1,300/650. Zero duplicate timestamps, interval gaps or invalid OHLCV. Independent 15m reconstruction reproduced 1,300 complete 30m groups and 649 complete 1h groups with zero OHLCV/volume mismatches; one partial boundary group was excluded.

### Collection cadence

Across 299 intervals between 300 successful scheduled captures:

- Minimum 38.867 min; median 59.867 min.
- P90 104.300 min; P95 131.517 min; maximum 164.667 min.
- 299/299 intervals exceeded 15 minutes; 146 exceeded 60 minutes.
- Latest #305→#306: 74.167 minutes.

These are run-creation intervals, not exact missed cron-slot accounting. The 15-minute collection target remains unmet.

## Daily paper audit #24

Artifact `btc-paper-audit-47453259950`, ID 15903032136, 2,866 bytes. Fresh download passed ZIP CRC and JSON parsing; SHA-256 matched GitHub metadata: `74c7d26c94b241be84ada6b839e63c4ea2f51ee31be6011d57ae6b62fe14d7b6`.

- 21 read records; zero duplicate observations.
- Expected/observed: 15m 96/21, 30m 48/21, 1h 24/20.
- Total missing bars: 75/27/4; internal: 72/26/2; trailing: 3/1/1.
- Coverage: 21.875%, 43.75%, 83.33%.
- Zero hypothetical candidates, open trades, closed trades or resolved outcomes.
- One-way cost hypothesis: 7 bps per side, illustrative and not measured.
- `performanceSufficient`, `originalViprasolVerified`, `discordEligible`, `automaticTrading`, `profitableStrategyVerified` and `profitabilityClaimAllowed` remain false.

Daily #25 is scheduled for 2026-12-05 23:28 UTC / Dec 6 07:28 Manila, after this audit cutoff. Rolling 24-hour audits overlap and cannot be summed as independent samples.

## Classic Macro-Off

#306 compact forward evidence:

| Timeframe | Bull | Bear | ADR utilization |
|---|---:|---:|---:|
| 15m | 0/7 | 6/7 | 128.8616% |
| 30m | 1/7 | 6/7 | 128.8616% |
| 1h | 0/7 | 7/7 | 119.6590% |

ADR14 = 3,988 USDC. All timeframes blocked by `WEEKEND`, `ADR_EXHAUSTED` and `NO_NEW_EMA_CROSS`; no hypothetical direction or 1R/2R/3R ladder. Baseline remains EMA9/21, seven factors at 5/7, ADR14, ATR14×1.5, targets 1R/2R/3R. Macro-On eight-factor and experimental BTC-only Lab remain separate.

Original Pine parity remains unverified: VWAP anchor/session alignment, Pine session semantics, lower-timeframe `request.security` merge, DMI/ADX and ATR initialization, ADR day boundary and authenticated TradingView zero-signal reference bars remain open.

## Safety and disposition

No deterministic production defect justified a source edit. Public Pages, source settings and workflow schedules were not changed. No paid feeds, secrets, live Discord trading alerts, wallet orders, automatic trading or profitability claim introduced.
