# Autonomous BTC dashboard audit — 2026-12-03 08:15 Manila / 2026-12-03 00:15:01 UTC

## Outcome

Capture #260 remains the latest successful scheduled market collection. It is a genuine main-branch `event=schedule` execution and its four artifacts passed integrity checks. No #261 appeared by the audit cutoff. More importantly, daily audit #22 was due at 23:28 UTC on Dec 2 and was still absent 47 minutes later. This is a missing scheduled execution, not a recorded failed workflow run.

## Repository and Actions

- Main at audit start: `425dd3a7f13c482f7d9ea3959390e75d7f193533`.
- Fetched the requested Actions endpoint and paginated all eight pages: 729 runs — 298 schedule, 259 push, 170 pull_request, 2 workflow_dispatch.
- Fifteen historical failures: 8 push and 7 pull_request; none are scheduled failures.
- Capture workflow: 255 successful completed main/event=schedule executions.
- Daily paper audit: 11 successful completed main/event=schedule executions (#7–#13, #15, #17, #20, #21); no #22 run.
- Failed daily #44897739711 is a push failure, not a scheduled failure.
- Historical controls: #44898036259 is the Nov 21 push smoke; #44897289838 is the first genuine scheduled capture. The smoke artifact has two source records, one schedule and one push, zero trades, and insufficient-sample flags. It is not profitability evidence.

## Capture #260

[GitHub Actions run #46985930682](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46985930682) is main/event=schedule, created 2026-12-02 22:32:03Z and completed 22:32:22Z. All 16 job steps succeeded, including compile/test, collection, factor evaluation and artifact uploads.

Four artifacts downloaded:
- Raw candles, ID 15662146198, 152,211 bytes, SHA-256 `15d7a834d3302bbaacab596b7ab57f1647619a96e54a275241020ff9ca55e74b`.
- Historical-only candles, ID 15662221167, 4,668 bytes, SHA-256 `282146926ee5838cfcc3429e6ea257c1c38564e36a6eca52ee7f6be4b4817462`.
- Classic forward evidence, ID 15663725565, 924 bytes, SHA-256 `1ecfeeccb1d7f68f5fd7684a586aea1b048bcfa606e4fe3fe1edcb6d06ae999a`.
- Liquidity Lab, ID 15662501100, 722 bytes, SHA-256 `02be1e8b8c38dc35135274d12290981658902da7a287a3d864de68c4b72a9462`.

All four ZIP CRC checks and GitHub artifact digests passed. The raw archive contains 2,600 15m, 1,300 30m and 650 1h candles. Each timeframe has zero duplicate timestamps, internal gaps or invalid OHLCV. Independent aggregation matched all 1,300 complete 30m groups and 649 complete 1h groups with zero OHLCV/trade-count mismatches. Compact Classic and Lab record hashes also matched.

Latest 15m candle close is 22:29:59.999Z Dec 2. At 00:15:01Z Dec 3, seven later 15m closes had elapsed without a new capture.

## Collection cadence

Across 255 successful scheduled captures there are 254 adjacent intervals:
- Minimum 38.867 min; median 58.967 min; P90 90.667 min; P95 125.150 min; maximum 150.033 min.
- 254/254 exceed 15 minutes; 110 exceed 60 minutes.
- #259→#260 run-creation interval: 101.583 minutes.
- #260 completion age at cutoff: 102.65 minutes.

The 15-minute collection objective remains unmet. These are run-creation intervals, not proof of exact missed cron slots. Eight configured GitHub opportunities/hour remain best-effort, not a continuous service. No cron change was made.

## Daily paper audit

All eleven scheduled `btc-paper-audit-*` JSON archives (#7–#13, #15, #17, #20, #21) were re-downloaded, along with the November 21 push smoke artifact. All twelve ZIPs passed CRC and GitHub SHA-256 comparisons. Each scheduled archive contains one `daily_forward_audit.json`.

Latest #21, run [#46783924807](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46783924807), has 12 read records, zero duplicate observations, expected 96/48/24 bars, observed 12/12/12, internal missing 79/34/12, coverage 12.5%/25%/50%, zero candidates and zero open/closed/resolved trades. Performance sufficiency is false for all timeframes.

Across the rolling reports:
- Six DATA_GAP candidates.
- One legacy OPEN after two forward bars.
- One legacy SL lacking causal-entry metadata.
- One causal 1h SHORT with one forward bar before DATA_GAP.
- Zero valid resolved causal outcomes.
- 249 read records across overlapping report windows; 20 within-report duplicate observations. Do not sum rolling records as unique samples.

The cost assumption is 7 bps one-way per side. It is illustrative, not measured spread, slippage or funding. Every report keeps original-source, profitability, Discord and automatic-trading flags false.

Daily workflow schedule is `28 23 * * *` UTC. Daily #22 was due 2026-12-02 23:28Z (2026-12-03 07:28 Manila) but no matching scheduled run appeared in the 729-run inventory by 2026-12-03 00:15:01Z. This is 47 minutes overdue. The run is absent, not failed: the historical failure inventory still contains only eight push and seven pull_request failures. Do not substitute push/pull_request or dispatch runs.

## Independent Classic Macro-Off calculation

Using #260 raw candles and the checked-in research implementation:
- EMA9/21: no new crossover on 15m, 30m or 1h.
- Scores: 15m 0/7 bull and 5/7 bear; 30m 0/7 and 5/7; 1h 0/7 and 6/7.
- ADR14: 3,115.142857 USDC; UTC-day range usage 57.461249%.
- ATR14×1.5: 317.527021 / 458.624486 / 686.386366 USDC (15m/30m/1h).
- No hypothetical entry or 1R/2R/3R ladder was generated.

Original Macro-Off settings remain EMA9/21 closed-bar crossover, seven factors with minimum 5/7, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and BTC-only experimental Lab remain separate. Exact TradingView parity, fee-adjusted profitability and causal forward performance remain unverified.

## Failures, scope and next actions

The 15 historical failed Actions runs remain non-scheduled. No deterministic current production-code defect justified a code repair. This update changes documentation only; source, capture workflow, Pine settings, Pages assets and trading permissions are unchanged.

Next:
1. Verify capture #261 and later real main/event=schedule executions.
2. Watch for a genuine scheduled daily #22 execution; do not relabel the missing run as a failure.
3. Continue full-bar Classic Macro-Off parity without changing source settings.
4. Preserve separate Macro-On and Lab evidence.
5. Keep paid feeds, secrets, live Discord trade alerts, wallet orders and automatic trading disabled.
