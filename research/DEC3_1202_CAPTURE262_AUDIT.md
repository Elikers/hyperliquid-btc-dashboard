## Post-merge verification — 2026-12-03 12:08 Manila / 2026-12-03 04:08:26 UTC

- PR #149 merged successfully at 04:08:11Z as main commit `1af958bda1c84ac6fb20aa60efa3efa6d942d992`; GitHub commit signature verification is valid. The merged PR changed documentation only.
- Post-merge main push CI [#47032957246](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47032957246) completed successfully at 04:08:26Z. Syntax check, offline market-data/parity tests and no-live-alert guard passed; 319 tests passed.
- Latest genuine capture at the 04:08:26Z Actions refresh remains #262 [#47025348758](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47025348758), main/event=schedule/success. No #263 is present yet. #262 completed at 03:08:59Z and is 59.45 minutes old at this refresh; its latest 15m bar closed 02:59:59.999Z, with four subsequent 15m closes elapsed.
- Daily #22 remains the latest genuine scheduled paper audit; #23 is next due 2026-12-03 23:28Z / 2026-12-04 07:28 Manila and is not overdue.
- All twelve scheduled daily JSON archives and all four #262 capture archives were downloaded and independently CRC/SHA-256 verified. No production source, strategy, cron, Pine setting, Pages asset or trading permission was changed.
- This post-merge handoff supersedes the pre-merge status in the preceding audit section. Keep all strategy and trading safeguards unchanged.

## Full scheduled daily JSON archive recheck — 2026-12-03 12:02 Manila

All twelve successful scheduled daily paper-audit artifacts (#7, #8, #9, #10, #11, #12, #13, #15, #17, #20, #21, #22) were independently downloaded in this pass. All 12/12 ZIP archives passed CRC testing and SHA-256 comparison with GitHub artifact metadata. Each contains one `daily_forward_audit.json`; no archive was truncated.

| Daily run | Read records | Duplicate observations | Missing bars 15m/30m/1h | Hypothetical trade records |
|---:|---:|---:|---:|---:|
| #7 | 19 | 6 | 33/9/0 | 0 |
| #8 | 29 | 7 | 66/20/0 | 0 |
| #9 | 22 | 0 | 70/24/2 | 1 DATA_GAP |
| #10 | 23 | 0 | 71/24/1 | 2 DATA_GAP |
| #11 | 23 | 1 | 71/24/2 | 2 DATA_GAP + 1 OPEN |
| #12 | 23 | 0 | 70/24/1 | 0 |
| #13 | 23 | 0 | 70/24/1 | 1 legacy SL (noncausal) |
| #15 | 27 | 3 | 67/21/0 | 0 |
| #17 | 27 | 3 | 66/20/0 | 0 |
| #20 | 21 | 0 | 74/27/3 | 1 DATA_GAP |
| #21 | 12 | 0 | 79/34/12 | 0 |
| #22 | 11 | 0 | 75/33/11 | 0 |

The rolling reports overlap in time; do not sum their records as independent trades. Across the reports, the six DATA_GAP records, one OPEN record (only two observed forward bars) and one legacy SL lacking causal-entry metadata are not valid resolved causal outcomes. No report has a performanceSufficient=true timeframe. All 12 reports use the illustrative 7 bps one-way-per-side fee assumption and keep originalViprasolVerified, discordEligible, automaticTrading and profitableStrategyVerified false.


# December 3, 2026 — capture #262 and daily paper audit #22

Audit cutoff: 2026-12-03 12:02:13 Manila (04:02:13 UTC). Repository: [Elikers/hyperliquid-btc-dashboard](https://github.com/Elikers/hyperliquid-btc-dashboard).

## Repository and Actions provenance

Main at cutoff: `15048cecf3e53a6b4e29f8daad31a2db5c80d22d` (verified signature). Full Actions API inventory, eight pages: 742 runs — 303 schedule, 261 push, 176 pull_request, 2 workflow_dispatch. Fifteen failures are non-scheduled only (8 push, 7 pull_request); no scheduled failure. Capture: 257 successful main/schedule, 5 push successes. Daily paper audit: 12 successful main/schedule, 9 push successes, 1 push failure.

The November 21 smoke [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a push event with only two observations. The first genuine scheduled capture is [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838). Failed daily run [#44897739711](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897739711) is also push, not schedule.

## Capture #262

[Run #47025348758](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47025348758) is completed success, main, event=schedule. Started 03:08:40Z and completed 03:08:59Z on Dec 3. All 16 job steps succeeded; 319 tests passed before sampling.

At the audit cutoff it was 53.23 minutes past completion. The snapshot's latest 15m candle closed at 02:59:59.999Z, so four subsequent 15m candle closes had elapsed.

### Cadence

There are 257 successful scheduled capture runs and 256 adjacent intervals. Interval statistics (run creation times): minimum 38.867m, median 58.967m, P90 95.900m, P95 125.717m, maximum 157.000m. All 256 intervals exceed 15m; 112 exceed 60m. The latest #261→#262 interval was 157m. This confirms the 15-minute objective is not met. It does not establish exact missed cron slots because Actions scheduling is best-effort.

### Candle integrity

| Timeframe | Bars | Duplicate timestamps | Non-step gaps | Invalid OHLCV |
|---|---:|---:|---:|---:|
| 15m | 2,600 | 0 | 0 | 0 |
| 30m | 1,300 | 0 | 0 | 0 |
| 1h | 650 | 0 | 0 | 0 |

Independent aggregation of 15m source bars matched all 1,300 complete 30m and all 650 complete 1h groups with zero OHLCV or trade-count mismatches.

### Capture artifacts

All four artifacts were downloaded separately and passed ZIP CRC and GitHub SHA-256 metadata comparison:

| Artifact | ID | Bytes | SHA-256 |
|---|---:|---:|---|
| Raw candles | 15680078688 | 152,221 | `8e54de01503de9ad78095a82ca3e15245312a76c2ad3c93c4dd70638290146ec` |
| Historical-only | 15680328358 | 4,674 | `41168fe2a6a8e127bab19ff5db94c79515a6da0932bfd498159bca7fb26a60d4` |
| Classic compact | 15679724410 | 919 | `478599a4ef4ea37469c02909e0012cc2c94521fdd042f3178e1234ae2160427e` |
| Lab compact | 15679704472 | 711 | `84f30d27105c8cf1d7aba52dcf4014ed2f56fe69dac0cb8a8478d1663c147abc` |

Classic embedded record hash `c8266ff772319511e72531cecf422b88135f4a11208b1ae87b5ddf3a8e3ac1b8` and Lab embedded record hash `bf05f8b611bf3f289fa5f3bc45d9e18abb6502a752a1b12650731ad4053d8a25` independently recomputed and matched. Historical-only recovery is not prospective evidence.

## Daily paper audit #22

[Run #47010463293](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47010463293) is a genuine main/event=schedule success. It started 01:18:32Z and completed 01:18:55Z Dec 3, 110m32s after its Dec 2 23:28Z cron opportunity. It is delayed, not missing or failed.

Artifact 15675045120, 2,679 bytes, passed ZIP CRC and GitHub SHA-256: `094210c7339b24e20dc136c168c8e359dacff2815d2765d3b2187476af17201b`. Extracted JSON SHA-256: `0fbc1ac2b60408d462c6c5a7bbd506e0efabdabf32dde21f2e5f851ae035dbfe`.

| Measure | 15m | 30m | 1h |
|---|---:|---:|---:|
| Expected bars | 96 | 48 | 24 |
| Unique observed | 11 | 11 | 11 |
| Total unobserved | 85 | 37 | 13 |
| Internal missing | 75 | 33 | 11 |
| Coverage | 11.46% | 22.92% | 45.83% |

There were 11 read records, zero duplicate observations, zero hypothetical candidates, zero open trades, zero closed trades and zero resolved outcomes. All performance-sufficiency flags are false. 7 bps one-way-per-side remains an illustrative cost assumption, not measured fills.

The embedded 24h schedule report counts 11 successful scheduled runs, zero failures, zero incomplete runs and a largest sampled run-creation gap of 145.62m. It compares against 192 opportunities under the current cron for the whole window and explicitly warns this may mislead across cron changes; exact missed slots are not verified. The next daily opportunity is Dec 3 23:28Z / Dec 4 07:28 Manila and had not occurred by cutoff.

## Independent Classic Macro-Off reproduction

The current source formula implementation was independently re-run against the downloaded #262 candle arrays:

| Timeframe | Bull score | Bear score | EMA9/21 cross |
|---|---:|---:|---|
| 15m | 2/7 | 3/7 | None |
| 30m | 1/7 | 4/7 | None |
| 1h | 0/7 | 5/7 | None |

ADR14 = 3,047.142857 USDC; current UTC-day range usage = 23.759962%. Independently recomputed ATR14×1.5 = 276.813595 / 415.537408 / 658.815734 USDC for 15m/30m/1h. The compact output records no crossover and no hypothetical direction; its blocked reasons include outside EU/US session and no new EMA cross. Therefore no entry or 1R/2R/3R ladder was generated.

This is formula reproduction, not certified TradingView parity. Preserve the original EMA9/21, 5/7 of seven factors, ADR14, ATR14×1.5 and 1R/2R/3R settings. Keep Macro-On eight-factor separate and BTC-only Lab experimental.

## Engineering disposition

Inspected capture and daily workflow YAML, seven-factor calculations, Classic Macro-Off evaluator, ADR gate, ATR/risk ladder, forward observation writer and causal paper ledger. No deterministic source/test defect justified a production-code change. The capture workflow's eight cron opportunities remain best-effort; no frequency change was made because it cannot guarantee 15-minute delivery.

PR #149's prior head revision `a92a2b9e904b787ec0f73452ea61209e0c2ffa1f` passed its offline-tests check. This audit updates the PR branch documentation; the new revision must pass CI before merge. Original source settings, separate Macro-On, experimental Lab and public Pages chart remain unchanged. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading were introduced. Profitability remains unverified.
