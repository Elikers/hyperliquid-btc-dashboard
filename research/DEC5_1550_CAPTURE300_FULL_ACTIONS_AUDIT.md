# Autonomous GitHub QA — December 5, 2026 15:50 Manila

## Repository and inventory

Main remains `d458ddf1de95236e078b848e6da6a1c5119f9ce2`. This update is on documentation PR #160, not merged main. All nine pages of the requested Actions endpoint were retrieved and deduplicated: 870 runs (349 schedule, 268 push, 251 pull_request, 2 workflow_dispatch). Fifteen failures: eight push and seven pull_request; zero scheduled failures. There are 294 successful main/event=schedule captures and 14 successful main/event=schedule daily audits. #44898036259 is the Nov 21 push smoke with two observations, not a scheduled daily audit; #44897289838 is the first scheduled capture; #44897739711 is a failed push.

## Capture #300

[Run #47492841002](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47492841002), main/schedule/success, created 07:12:19Z. All 16 steps succeeded. Job log: 319 tests in 0.600s, OK.

| Artifact | ID | Bytes | SHA-256 |
|---|---:|---:|---|
| Raw candles | 15921591266 | 153576 | 93978e01ad7342e6bf23d63d53b528aeb4634aaa539891051a44479ceedcbdb9 |
| Paper evidence | 15921561347 | 916 | aed3145b88c757548d26ff7842880fcf316f23c6d51b51530cb046ec776aa4bb |
| Historical-only | 15921451234 | 4961 | 63c24d54764ed9b1d2365db1b679fb70240d931a18ae233f2abbeea061691be6 |
| Liquidity Lab | 15921446240 | 706 | c0912f879a15fd3b6f0c775d312d6a51446dc4824610bf9407640e3b019e52ce |

All four archives downloaded; ZIP CRC passed; all JSON members parsed; locally computed SHA-256 matched GitHub artifact metadata. Candle counts 2,600/1,300/650 for 15m/30m/1h. Embedded cross-timeframe reconstruction passed for 1,300 30m and 650 1h groups, zero mismatches. Historical-only candles are not forward evidence.

## Cadence

Across 293 inter-run intervals: min 38.867m, median 59.775m, P90 106.533m, P95 132.383m, max 164.667m. 293/293 exceed 15m; 141 exceed 60m. Latest #299→#300 is 69.8m. These are run-creation intervals, not exact missed cron slots. No next run was due by 07:50Z cutoff.

## Daily paper audit #24

[Run #47453259950](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47453259950), genuine main/schedule/success. Artifact `btc-paper-audit-47453259950`, ID 15903032136, 2,866 B; ZIP CRC passed, JSON parsed, SHA-256 `74c7d26c94b241be84ada6b839e63c4ea2f51ee31be6011d57ae6b62fe14d7b6` matches GitHub.

| TF | Expected | Observed | Missing | Breakdown internal/leading/trailing | Coverage |
|---|---:|---:|---:|---|---:|
| 15m | 96 | 21 | 75 | 72/0/3 | 21.875% |
| 30m | 48 | 21 | 27 | 26/0/1 | 43.75% |
| 1h | 24 | 20 | 4 | 2/1/1 | 83.333% |

21 records, zero duplicate observations, empty trade array, zero candidates/open/closed/resolved trades. All sufficiency and authorization/profitability flags false. 7 bps per side is illustrative, not measured. Schedule subreport: 21 successful, zero failed/not-completed, largest run-creation gap 139.7m; exact missed slots unverified. Daily #25 not due until 23:28Z Dec 5 / 07:28 Manila Dec 6.

## Classic Macro-Off

#300's Classic Macro-Off object is explicitly seven-factor, threshold 5, source setting `macroFactorOnInput=false`. Scores bull/bear: 15m 5/1, 30m 4/2, 1h 2/4. ADR14 3,988 USDC; UTC-day utilization 71.7402%. No EMA9/21 crossover; all timeframes blocked OUTSIDE_EU_US_SESSION, WEEKEND and NO_NEW_EMA_CROSS. No entry or ATR14×1.5 / 1R/2R/3R ladder. Macro-On eight-factor and BTC-only Lab remain separate. VWAP/session, Pine lower-timeframe merging and ATR initialization parity remain unverified.

## Safety and next checks

No source, workflow, cron, Pages or trading permission changed. No paid feeds, secrets, live alerts, wallet orders or automatic trading. No profitability claim. Next: inspect the next due capture and daily #25 after its scheduled run; retain the 15m cadence as an unresolved reliability defect.
