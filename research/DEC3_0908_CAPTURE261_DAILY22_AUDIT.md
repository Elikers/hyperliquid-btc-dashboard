# December 3, 2026 — Capture #261 and daily audit #22 verification

Audit cutoff: 2026-12-03 09:08:03 Asia/Manila (01:08:03 UTC).

## Main and Actions

Main was ac196ba34c1ffe3a1a2c51395832833f3c3d9954, GitHub signature valid. PR #147 is merged. Main safety run #47002217937 is a successful push check, not a scheduled capture.

Eight Actions pages returned 732 runs: 299 schedule, 260 push, 171 pull_request and 2 workflow_dispatch. Fifteen historical failures: 8 push and 7 pull_request; no scheduled failure. Target successful scheduled counts: 256 capture and 11 daily audit. #44898036259 is the Nov 21 push smoke with two source records; #44897289838 is the first genuine scheduled capture.

## Capture #261

[Run #47004007193](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47004007193) is main/event=schedule, created 00:31:40Z and completed 00:32:01Z. All 16 steps succeeded; pre-sampling verification and 319 unit tests passed.

| Artifact | ID | SHA-256 |
|---|---:|---|
| Raw candles | 15669484546 | 18fb80758bb5d3dbbfb51556226bf0ba2089f04feafcc3197e66e9069ac63a29 |
| Historical-only | 15669749214 | f55bc53aa0385a0209b20cfc940145f8b1eab7d43d0fb1c1e7d8b56f5ec283bd |
| Classic forward | 15671690067 | 190519f768f1c6f01085c9e886c3598736acbec51a8a308890eb2da031630887 |
| Liquidity Lab | 15671635128 | ecb08c62bde51ffdfaf8b18bc91e6b8e07349b7fa4b29888939068472af0f841 |

All four downloaded archives passed ZIP CRC and SHA-256 metadata checks. Classic and Lab embedded record hashes matched independently.

| Timeframe | Bars | Duplicates | Non-step gaps | Invalid OHLCV |
|---|---:|---:|---:|---:|
| 15m | 2,600 | 0 | 0 | 0 |
| 30m | 1,300 | 0 | 0 | 0 |
| 1h | 650 | 0 | 0 | 0 |

Independent aggregation matched 1,300 complete 30m and 649 complete 1h groups with zero mismatches; one leading 1h group is partial due to bounded lookback. Historical-only 96/48/24 bars are excluded from forward evidence.

## Cadence

Across 255 intervals between 256 successful scheduled captures: min 38.867m, median 58.967m, p90 90.667m, p95 119.617m, max 150.033m. All 255 intervals exceed 15m; 111 exceed 60m. #260→#261 was 119.617m. #261 was 36.38m old at cutoff. Run-creation gaps do not establish exact missed cron slots. The configured eight cron opportunities/hour remain best-effort, not a 15-minute guarantee.

## Classic Macro-Off independent reproduction

The #261 compact record reports 15m 1/7 bull and 4/7 bear; 30m 2/7 bull and 4/7 bear; 1h 0/7 bull and 6/7 bear. No new EMA9/21 crossover and no hypothetical entry/risk ladder. ADR14 is 3,047.142857 USDC for 15m/30m and 3,115.142857 USDC for 1h. UTC-day range usage is 10.994%, 10.994%, 63.657%. Independently recalculated ATR14×1.5 is 311.483202, 451.007938 and 669.588245 USDC. Settings remain EMA9/21, Macro-Off 5/7 of seven, ADR14, ATR14×1.5 and 1R/2R/3R. This is formula reproduction, not TradingView parity certification. Macro-On eight-factor and experimental Lab stay separate.

## Daily audit #22 — overdue, not failed

The daily workflow cron is 28 23 * * * UTC. Its Dec 2 23:28Z opportunity (Dec 3 07:28 Manila) had no run #22 by the 01:08:03Z cutoff. This is an absent execution, not a failed run. Latest is [#21 / run #46783924807](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46783924807).

Downloaded #21 artifact 15557529030 (2,656 bytes); ZIP CRC passed and SHA-256 matched metadata: 1d8675853619898c19d31277687a0b1baccacf73c1bbf76e498405deb7c50d37. JSON reports 12 records, 0 duplicates, missing bars 79/34/12, coverage 12/96, 12/48 and 12/24 (12.5%/25%/50%), zero candidates/open/closed/resolved trades, and no truncation. Schedule health reports 12/192 configured opportunities, 12 successful runs, zero failures/not-completed, max run gap 150.03m; exact missed cron slots not verified.

Ten available scheduled JSON archives (#7–#13, #15, #17, #21) were re-downloaded and passed CRC/SHA checks. #20's archive was not re-downloaded in this pass (prior metadata verification retained). Rolling ledger findings remain six legacy DATA_GAP, one OPEN after two bars, one noncausal SL discarded, and zero valid resolved causal outcomes. Reports overlap and are not independent samples. 7 bps one-way-per-side is illustrative, not measured execution cost. All original-source, Discord, automatic-trading and profitability flags false.

## Disposition

No deterministic production-code defect was found. No strategy, workflow, original Pine setting, Macro-On, Lab, Pages asset or trading permission changed. Preserve research-only status. Remaining blockers: unreliable GitHub cadence, daily #22 absent at cutoff, insufficient continuous forward evidence, exact Pine parity and branch-protection API permission. No paid feeds, secrets, live alerts, wallet orders or automatic trading.