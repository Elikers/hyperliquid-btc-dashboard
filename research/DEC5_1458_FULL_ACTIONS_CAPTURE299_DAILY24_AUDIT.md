# Autonomous GitHub QA — December 5, 2026 14:58 Manila

## Scope and provenance

Main: `d458ddf1de95236e078b848e6da6a1c5119f9ce2`. Required docs were read first. The three main docs still begin with the Dec 3 #267 entry; newer Dec 5 material had remained on unmerged branches. This report and appended status are on a documentation-only PR branch.

## Actions inventory

All nine pages of the requested Actions endpoint: 868 runs (348 schedule, 268 push, 250 pull_request, 2 workflow_dispatch). 15 failures: 8 push, 7 pull_request, zero schedule. Failure workflow totals: Verify research safety 10; BTC historical backtest/forward audit 2; BTC paper research daily audit 1; Pages deployment 2. Push smoke #44898036259 had only two observations and is not a scheduled success. First scheduled capture #44897289838 remains the reference. Failed daily #44897739711 is push.

Target main/schedule/success: 293 captures and 14 daily audits. No non-success target capture or daily execution appears in the retrieved set.

## Capture #299

[Run #47486855530](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47486855530), main/schedule/success, created 06:02:31Z. All 16 steps succeeded. 319 tests were reported by the prior verified job log. Downloaded archives all passed ZIP CRC and JSON parsing; SHA-256 equals GitHub artifact digest:

| Artifact | ID | Bytes | SHA-256 |
|---|---:|---:|---|
| Raw candles | 15918369524 | 153486 | 0d00e2ba42921a9d0c246dcefe0b84627104d3e41624e8bc0da960eec23bb900 |
| Classic forward | 15918459317 | 906 | 99744a064649ec6887d20cebd894d65e6e8c37870f8eb0901978fa295385ccc5 |
| Liquidity Lab | 15918687594 | 711 | 3d9322b0470a769c52bce6d942f886453d03388d475ba37e20284fd2180da5fb |
| Historical-only | 15918757353 | 4968 | 3d8a3302d3b5d6fbf27329852ff1e47ca50cbe878adefdb7496a5b0292a38109 |

Candles: 2,600/1,300/650 for 15m/30m/1h; zero duplicates, gaps or invalid OHLCV. 15m reconstruction matches 1,300 30m and 650 1h bars. Historical recovery explicitly excluded from forward evidence.

## Cadence

Across 292 intervals: minimum 38.867m, median 59.750m, P90 106.533m, P95 132.383m, maximum 164.667m; 292/292 exceed 15m, 140 exceed 60m. Latest #298→#299 57.917m. These are run-creation intervals, not exact missed cron slots. #300 not yet due at 06:58Z; next cron 07:07Z.

## Daily paper audit #24

[Run #47453259950](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47453259950), genuine main/schedule/success. Artifact `btc-paper-audit-47453259950`, ID 15903032136, 2,866 B; ZIP CRC and JSON pass; SHA-256 `74c7d26c94b241be84ada6b839e63c4ea2f51ee31be6011d57ae6b62fe14d7b6` matches GitHub metadata.

| TF | Expected | Observed unique | Unobserved | Breakdown internal/leading/trailing | Coverage |
|---|---:|---:|---:|---|---:|
| 15m | 96 | 21 | 75 | 72/0/3 | 21.875% |
| 30m | 48 | 21 | 27 | 26/0/1 | 43.75% |
| 1h | 24 | 20 | 4 | 2/1/1 | 83.333% |

21 records, zero duplicate observations, zero hypothetical candidates, zero open/closed/resolved trades. All sufficiency and permission/profitability flags false. 7 bps one-way-per-side fee is illustrative, not measured. Schedule report: 21 successful observations, zero failed/not-completed, largest run-creation gap 139.7m; exact missed cron slots explicitly unverified because current cron is applied to whole window. Daily #25 due 23:28Z Dec 5 / 07:28 Manila Dec 6.

## Classic Macro-Off

#299: bull/bear 1/5 across 15m, 30m, 1h; no EMA9/21 crossover. ADR14 3,988 USDC; UTC-day usage 71.7402%. Blockers OUTSIDE_EU_US_SESSION, WEEKEND, NO_NEW_EMA_CROSS. No risk ladder. Baseline remains EMA9/21, 5/7 of seven factors, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor and BTC-only Lab remain separate. Pine VWAP/session, lower-TF merge and ATR seed parity unverified.

## Safety

No source/workflow/cron/Pages/settings modifications. No paid data, secrets, live Discord alerts, wallet orders or automatic trading. No profitability claim.