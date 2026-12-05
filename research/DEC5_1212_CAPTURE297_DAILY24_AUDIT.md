# December 5, 2026 — Scheduled capture #297 and daily audit #24

Audit cutoff: 2026-12-05 04:12 UTC (12:12 Manila).

## Scope and provenance

Main: `d458ddf1de95236e078b848e6da6a1c5119f9ce2`.

The connected GitHub tool supports commit-scoped workflow runs by event, not the exact repository-wide paginated Actions endpoint. This report therefore uses only the current-main `event=schedule` results. It does not claim an all-repository run total or historical failure count. The returned schedule inventory contains 29 successful capture runs (#268–#279, #281–#297) and daily audit #24. #280 was absent from the returned current-main result; no conclusion about its cause is made.

November 21 references: #44898036259 is a push smoke with only two observations, not a scheduled run; #44897289838 is the first genuine scheduled capture. Push and pull_request runs are excluded from prospective evidence.

## Capture #297

[GitHub run #47476535694](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47476535694) is main/event=schedule on the verified main SHA. All 16 job steps passed. Log confirms 319 tests passed in 0.388s, followed by closed-candle collection, evaluation and successful uploads.

Four downloaded ZIP archives passed CRC checks, JSON parsing and independent SHA-256 comparison with GitHub artifact metadata:

| Artifact | Bytes | SHA-256 |
|---|---:|---|
| Raw candles | 153,430 | `7e530fa8edafa019184e9952beec6220c00f8508753642f436dc8f56cc251b88` |
| Historical-only | 4,955 | `d790688706d957a1dc6acefa9b7097b6f6388de9386ce7457cf3ced498e349f1` |
| Classic forward | 906 | `ab136c8e826f1fae3c4c98c7bc2ab4a7c821bed8054cf0b2dc3f24d205709b97` |
| Liquidity Lab | 717 | `c2ebef3e4246e22f3881220ba11259842b5bb049c9655dd92055d3b2feba4569` |

Raw closed candle checks:

| Timeframe | Bars | Duplicates | Missing intervals | Invalid OHLCV |
|---|---:|---:|---:|---:|
| 15m | 2,600 | 0 | 0 | 0 |
| 30m | 1,300 | 0 | 0 | 0 |
| 1h | 650 | 0 | 0 | 0 |

Independent aggregation reconstructed 1,300 complete 30m groups and 650 complete 1h groups from 15m bars, with zero mismatches.

## Recent cadence

Adjacent artifact-upload timestamps:
- #295: 02:03:34Z
- #296: 03:00:22Z
- #297: 04:03:26Z

Intervals: 56m48s and 63m04s. Both exceed 15 minutes. This short sample does not establish full-history percentiles or exact missed cron slots. The 15-minute objective remains unmet.

## Daily paper audit #24

[GitHub run #47453259950](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47453259950) is the latest genuine main/schedule daily audit returned.

Downloaded `btc-paper-audit-47453259950`, 2,866 bytes. ZIP CRC passed, JSON parsed, SHA-256 matched metadata: `74c7d26c94b241be84ada6b839e63c4ea2f51ee31be6011d57ae6b62fe14d7b6`.

| Metric | 15m | 30m | 1h |
|---|---:|---:|---:|
| Expected bars | 96 | 48 | 24 |
| Observed unique bars | 21 | 21 | 20 |
| Total unobserved | 75 | 27 | 4 |
| Internal missing | 72 | 26 | 2 |
| Leading missing | 0 | 0 | 1 |
| Trailing missing | 3 | 1 | 1 |
| Coverage | 21.875% | 43.75% | 83.333% |

21 read observations, zero duplicate observations. Zero candidates, open trades, closed trades and resolved outcomes. Fee assumption is 7 bps per side, illustrative only. Original-source verification, Discord, automatic trading, profitable-strategy and profitability-claim flags are false. Daily #25 is not due until December 5 23:28 UTC / 19:28 Manila.

## Classic Macro-Off

Capture #297: 15m bull/bear 1/5; 30m 0/6; 1h 0/6. No new EMA9/21 crossover. All timeframes blocked by outside-session and no-new-crossover gates. ADR14 3,988 USDC; UTC-day utilization 71.7402%. No candidate or risk ladder.

Preserved settings: EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14 × 1.5, 1R/2R/3R. Macro-On eight-factor and experimental BTC-only Lab remain isolated. Pine VWAP/session anchoring, lower-timeframe merging, ADR boundary and ATR initialization parity remain unverified.

## Disposition

Current source modules and capture workflow were inspected. CI's 319 offline tests passed. No deterministic code defect justified production edits. No production source, schedule, Pages asset, strategy setting or trading permission changed. No paid feeds, secrets, live alerts, wallet orders or automatic trading. Sparse observations and zero trades do not establish profitability.
