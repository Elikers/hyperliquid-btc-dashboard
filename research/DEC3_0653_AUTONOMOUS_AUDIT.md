# Autonomous BTC dashboard audit — 2026-12-03 06:53 Manila / 2026-12-02 22:53 UTC

## Outcome

A new genuine scheduled main-branch capture, #260, succeeded. The raw BTC candle archive and all three companion archives were downloaded and independently checked. The latest scheduled daily paper audit remains #21; #22 was not yet due at the cutoff.

## Repository and Actions

- Main at audit start: `425dd3a7f13c482f7d9ea3959390e75d7f193533`; run #260 used this exact main SHA.
- Paginated the requested Actions API over eight pages: 728 runs total — 298 schedule, 259 push, 169 pull_request, 2 workflow_dispatch.
- Fifteen historical failures: 8 push and 7 pull_request; none were scheduled.
- Capture BTC research candles: 255 successful completed main/event=schedule executions.
- BTC paper research daily audit: 11 successful completed main/event=schedule executions (#7–#13, #15, #17, #20, #21). No #22 at cutoff.
- Failed daily run #44897739711 is a push failure, not schedule.
- Historical controls: #44898036259 is the Nov 21 push smoke; #44897289838 is the first genuine scheduled capture. The smoke's artifact was re-downloaded: two records from one schedule and one push source, zero trades, `hasEnoughSamplesForProfitClaim=false`. It is not performance evidence.

## Capture #260

[GitHub Actions run #46985930682](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46985930682) is main/event=schedule, created 2026-12-02 22:32:03Z and completed 22:32:22Z. All job steps succeeded; the log confirms 319 unit tests passed in 0.571s, 2,600/1,300/650 candles, 1,300 complete 30m aggregation groups and 649 complete 1h groups with zero mismatches. Macro-Off scores: 15m 0/7 bull, 5/7 bear; 30m 0/7, 5/7; 1h 0/7, 6/7. No EMA9/21 crossover.

Four artifacts were downloaded and checked. All ZIP CRC checks and GitHub artifact SHA-256 digests matched:
- Raw `btc-research-candles-46985930682`, ID 15662146198, 152,211 bytes, SHA-256 `15d7a834d3302bbaacab596b7ab57f1647619a96e54a275241020ff9ca55e74b`.
- Historical-only, ID 15662221167, 4,668 bytes, SHA-256 `282146926ee5838cfcc3429e6ea257c1c38564e36a6eca52ee7f6be4b4817462`.
- Compact Classic forward, ID 15663725565, 924 bytes, SHA-256 `1ecfeeccb1d7f68f5fd7684a586aea1b048bcfa606e4fe3fe1edcb6d06ae999a`.
- Liquidity Lab forward, ID 15662501100, 722 bytes, SHA-256 `02be1e8b8c38dc35135274d12290981658902da7a287a3d864de68c4b72a9462`.

Raw 15m/30m/1h candle counts are 2,600/1,300/650. Each timeframe has zero duplicate timestamps, internal interval gaps or invalid OHLCV. Independent 15m aggregation matched all 1,300 30m groups and 649 complete 1h groups with zero mismatches; two incomplete hourly boundary groups are excluded. The compact Classic and Lab embedded record SHA-256 values were independently recomputed and matched. Historical-only 96/48/24 candles are explicitly not forward observations.

Latest 15m candle ends 22:29:59.999Z. By the 22:53Z audit cutoff the 22:44:59.999Z 15m close had elapsed without a later capture. The 22:59Z 30m close and 22:59Z hourly close were not yet due.

## Capture cadence

There are 254 intervals across 255 successful scheduled captures:
- minimum 38.867 min; median 58.983 min; P90 90.667 min; P95 125.150 min; maximum 150.033 min.
- 254/254 exceed 15 minutes; 110 exceed 60 minutes.
- #259→#260 was 101.583 minutes.

The 15-minute collection objective remains unmet. These are run-creation intervals, not proof of exact missed cron slots. The configured eight GitHub cron opportunities/hour are best-effort, not a continuous service. No cron or production source change was made.

## Daily paper audit

All eleven scheduled `btc-paper-audit-*` JSON archives (#7–#13, #15, #17, #20, #21) were downloaded. Each ZIP passed CRC and each SHA-256 matched GitHub artifact metadata. Each archive contains one `daily_forward_audit.json`.

Latest #21, run [#46783924807](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46783924807), has 12 read records, zero duplicate observations, expected 96/48/24 bars, observed 12/12/12, internal missing 79/34/12, coverage 12.5%/25%/50%, zero candidates, zero open/closed/resolved trades and `performanceSufficient=false` for all timeframes.

Across rolling reports there are six DATA_GAP candidates, one legacy OPEN after two forward bars, one legacy SL lacking causal-entry metadata, and one causal 1h SHORT with one forward bar before DATA_GAP. No valid resolved causal outcome supports a performance conclusion. The 7 bps one-way-per-side cost is illustrative, not measured execution. Every report keeps original-source, Discord, automatic-trading and profitability flags false; all timeframe performance-sufficiency flags are false. Overlapping report windows mean read-record totals must not be summed as unique samples.

Daily #22 is scheduled for 2026-12-02 23:28Z / 2026-12-03 07:28 Manila, after this audit cutoff. Do not count it as missing or failed yet.

## Independent Classic Macro-Off calculation

Using #260 raw candles:
- EMA9/21: no new crossover on 15m, 30m or 1h.
- Scores: 15m 0/7 bull and 5/7 bear; 30m 0/7 and 5/7; 1h 0/7 and 6/7.
- ADR14: 3,115.142857 USDC; current UTC-day range usage 57.461249%.
- Independently calculated ATR14×1.5: 317.527021 / 458.624486 / 686.386366 USDC (15m/30m/1h).
- No entry or 1R/2R/3R ladder was produced.

The original source-supported Macro-Off configuration remains EMA9/21 crossover, minimum 5/7 of seven factors, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and BTC-only experimental Lab remain separate. The original Pine settings are unchanged. TradingView exact parity, fee-adjusted profitability and causal forward performance remain unverified.

## Failures, scope and next actions

The 15 historical failures remain non-scheduled; current #260 capture passed compile/test, candle validation and artifact uploads. No deterministic new source/test defect justified a repair. Preserve docs/ Pages, original settings, Macro-On and Lab separation. Branch protection remains reported disabled in prior connected checks; no new admin permission was obtained here.

Next: check the next scheduled capture, inspect daily #22 only after its genuine schedule run, continue full-bar Classic Macro-Off parity, and keep all alerts/wallet orders/automatic trading disabled. No paid feeds, secrets, live Discord trade alerts, wallet orders or auto-trading were introduced.
