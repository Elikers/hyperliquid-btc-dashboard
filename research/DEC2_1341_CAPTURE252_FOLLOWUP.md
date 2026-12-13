# Dec 2, 2026 — Capture #252 verified follow-up

Cutoff: **2026-12-02 05:41 UTC**. Repository: [Elikers/hyperliquid-btc-dashboard](https://github.com/Elikers/hyperliquid-btc-dashboard).

## Main and CI

- PR [#127](https://github.com/Elikers/hyperliquid-btc-dashboard/pull/127) merged.
- Current main: [ab44de94b444b1981e89815bb82ff581d3944a27](https://github.com/Elikers/hyperliquid-btc-dashboard/commit/ab44de94b444b1981e89815bb82ff581d3944a27), signature verified.
- Post-merge main CI [#46818861375](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46818861375) passed syntax/safety checks and 319 tests. PR #127 changed documentation only.

## Capture #252

[Run #46818245947](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46818245947) is a genuine main-branch event=schedule success:
- Started 05:35:41Z; snapshot 05:35:48.354Z; completed 05:35:59Z.
- All 16 steps succeeded; log confirms 319 tests passed.
- #251 started 03:22:42Z, so #251→#252 was a **132.98-minute** run-start interval.

The next scheduled run arrived after the prior audit's 05:33:14Z cutoff. This is one new observation, not restored 15-minute cadence. The raw API history still has only 247 successful main schedule capture runs and 246 adjacent intervals; 246/246 exceed 15 minutes.

## Inventory

Seven-page Actions inventory: 676 total runs.
- Capture: 247/247 successful main event=schedule runs.
- Daily audit: 11/11 successful main event=schedule runs.
- Scheduled failures/incomplete: zero.
- Historical failures: 8 push and 7 pull_request, none scheduled.
- Historical references remain distinct: #44898036259 is the Nov 21 push smoke; #44897289838 is the first genuine scheduled capture.

Across 246 capture intervals: minimum 38.87m, median 58.08m, p90 85.30m, p95 104.30m, maximum 150.03m; 246 exceed 15m, 102 exceed 60m, 20 exceed 90m and 8 exceed 120m.

## #252 artifact integrity

All four archives passed ZIP CRC and SHA-256 comparison against GitHub metadata. Embedded forward, Lab and historical JSON hashes were independently recomputed and matched.

| Artifact | ID | SHA-256 |
|---|---:|---|
| Raw candles | 15573988878 | 8741dcbd6668ba265825400496c47513f62677aef793b3157c5aa26caed964ec |
| Classic forward | 15574700381 | ca43066305060ed723f516e6c29444a127215e1e144c87db3fc50a03387990e9 |
| Liquidity Lab | 15573588444 | 00ca3f6428e8a086f8fc4d1a9c75ccf4821a5aaf77ac839ac3a15c35ccfd7a40 |
| Historical-only | 15572474993 | fdae48c6346dd44ad0166f091d83c3577da3ec9d58cfaf6c3b3814897d2de2c8 |

Raw candle checks:
- 15m/30m/1h bars: 2,600 / 1,300 / 650.
- Duplicate timestamps: zero.
- Internal gaps: zero.
- Invalid OHLCV: zero.
- 15m→30m reconstruction: 1,300 complete groups, zero mismatches.
- 15m→1h reconstruction: 649 complete groups, zero mismatches.

These are historical lookback bars, not a continuous forward sample. The compact forward record contains only one latest observation per timeframe.

## Independent Classic Macro-Off

Original Pine v6 source remains 64,246 bytes with SHA-256 `00d41c3abfccb3747506185bf0515684b5d8cdaa4b85c4546384914e623f34de`.

Independent calculation matches the archived #252 forward record:

| Timeframe | Bull | Bear | New EMA9/21 crossover |
|---|---:|---:|---|
| 15m | 5/7 | 0/7 | No |
| 30m | 4/7 | 1/7 | No |
| 1h | 2/7 | 3/7 | No |

All three bars were outside the configured New York session windows. ADR14 = **3,115.142857 USDC**, UTC-day range use = **24.7501%**. ATR14 = **210.556992 / 311.230879 / 481.770724**; ATR×1.5 = **315.835489 / 466.846318 / 722.656086** for 15m/30m/1h. No entry or risk ladder was generated.

This is independent reproduction of the research implementation, not certified TradingView parity. Macro-On eight-factor and experimental Lab remain separate. Original source settings were not changed.

## Daily audit and safety

Daily #21 remains latest; #22 is due at 2026-12-02 23:28Z. Daily #21 still has 12 scheduled-only source records, 12/96 15m, 12/48 30m and 12/24 1h coverage, and zero candidates/open/closed/resolved causal trades. 7 bps one-way-per-side fee is illustrative, not measured. No profitability claim.

All source verification, Discord eligibility, automatic trading and profitability flags remain false. Main branch protection remains unavailable through this integration (rulesets empty; branch-protection GET 403). No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading were introduced.
