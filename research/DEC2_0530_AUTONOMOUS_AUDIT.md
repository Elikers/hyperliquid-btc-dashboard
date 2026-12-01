# Connected-GitHub autonomous QA — 2026-12-02 05:30 Manila

**Cutoff:** 2026-12-01 21:30:30 UTC / 2026-12-02 05:30:30 Asia/Manila. This is an audit record, not a trading-performance report.

## Repository and CI

- Current `main`: `cfe0badcc47394dc8ef8899b815c5560d9e2dc34`; GitHub reports its commit signature as verified.
- PR [#115](https://github.com/Elikers/hyperliquid-btc-dashboard/pull/115) is merged. Its PR CI [#46748062331](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46748062331) and main CI [#46748169099](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46748169099) succeeded. Main CI log confirms **319 tests passed**; syntax and no-live-alert checks passed.
- The requested `/actions/runs?per_page=100` API was paginated across seven pages: **641 total runs**.
- Main-branch genuine `event=schedule` capture runs: **242 success, 0 failed, 0 incomplete**. Genuine scheduled daily audits: **10 success, 0 failed, 0 incomplete**.
- The 15 historical failed executions are non-scheduled: **8 push + 7 pull_request**. No scheduled failure was found.
- [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a Nov 21 **push** daily-audit smoke, not a scheduled success. [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture.

## Capture cadence

Latest genuine scheduled capture: [#247 / #46726807425](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46726807425), main `event=schedule`, started 2026-12-01 19:29:01 UTC, completed 19:29:16 UTC, frozen candle snapshot **19:29:07.334 UTC**. Its 16 job steps and 319 pre-sampling tests passed.

At the audit cutoff, that snapshot was **121.48 minutes old**. No #248 existed. Sixteen configured cron opportunities (19:37 through 21:27 UTC) had passed without a corresponding capture run record. This does not establish the exact cause or exact missed slots; GitHub scheduled execution is best-effort.

Across 241 adjacent main scheduled-capture start intervals:

| Metric | Minutes |
|---|---:|
| Minimum | 38.87 |
| Median | 57.67 |
| P90 | 84.28 |
| P95 | 90.67 |
| Maximum | 150.03 |
| Intervals over 15m | 241/241 |
| Over 60m / 90m / 120m | 97 / 15 / 5 |

The configured cron remains `7,12,22,27,37,42,52,57 * * * *` (eight best-effort opportunities/hour), not a 15-minute service guarantee.

## Capture #247 artifacts and candle integrity

All four archives were downloaded again. ZIP CRC tests passed and SHA-256 matched GitHub artifact metadata:

| Artifact | ID | SHA-256 |
|---|---:|---|
| Raw BTC candles | 15528603228 | `679efc595ce1e97299aee0144a4428c1455638d75ff9d6f820fc1e4d5f6f13c4` |
| Classic forward | 15529784433 | `839bef12082b62a370a8a832cc3f9910973b452ee9537083967944ec1e2cb952` |
| Liquidity Lab | 15529779585 | `45bd5e736e52f5c81bc869bdd36172cb9ec7c42f91bbca6a124d9f0a4dda1a6d` |
| Historical-only | 15529539818 | `ea373c031d9f9244dc9c0ce22d2a535a6b93cc623cc53905f3d7d6f8ae1bfbb3` |

Raw closed-candle history:

| Timeframe | Bars | Duplicate timestamps | Internal gaps | Invalid OHLCV |
|---|---:|---:|---:|---:|
| 15m | 2,600 | 0 | 0 | 0 |
| 30m | 1,300 | 0 | 0 | 0 |
| 1h | 650 | 0 | 0 | 0 |

Independent cross-timeframe reconstruction matched **1,299 complete 30m groups** and **649 complete 1h groups**, with zero OHLCV mismatches; one leading partial higher-timeframe group is excluded. These are historical lookback candles, not prospective sample size.

## Classic Macro-Off independent calculation

Original Library Pine v6 file `Pasted text(20261120-173911).txt` was re-materialized: 64,246 bytes, SHA-256 `00d41c3abfccb3747506185bf0515684b5d8cdaa4b85c4546384914e623f34de`.

The source-supported Macro-Off override remains: closed-bar EMA9/21 crossover; seven technical factors with 5/7; 15m RSI14 confirmation; New York Europe/US windows and weekend gate; ADR14 exhaustion at 100%; ATR14×1.5; 1R/2R/3R targets; breakeven after TP1. The original Pine default Macro-On setting is not rewritten.

Independent calculation from #247:

| Timeframe | Bull | Bear | New EMA crossover |
|---|---:|---:|---|
| 15m | 4/7 | 1/7 | None |
| 30m | 4/7 | 2/7 | None |
| 1h | 5/7 | 1/7 | None |

No new crossover occurred; no hypothetical direction or risk ladder was generated. ADR14 was **3,106.3571 USDC**, with **72.3355%** of the UTC-day range used. Independently recalculated ATR14 was 264.477602 / 384.5309996 / 555.829033 for 15m/30m/1h; ATR×1.5 was 396.716404 / 576.796499 / 833.743550.

This is independent reproduction of the research implementation, **not certified TradingView parity**. Outstanding differences/evidence needs include `ta.vwap(hlc3)` session anchoring versus the UTC-day approximation, Pine DMI/ADX and ATR warmup/initialization, lower-timeframe `request.security` merge, confirmation RSI alignment, ADR daily/session boundaries, the historical +0.297805 USDC stop discrepancy, and authenticated contiguous TradingView exports including zero-signal bars.

## Scheduled daily paper audits

All ten genuine main `event=schedule` daily-audit runs and all ten `btc-paper-audit-*` JSON ZIPs were rechecked. Every archive contained exactly `daily_forward_audit.json`; ZIP CRC and SHA-256 matched GitHub artifact metadata. None was truncated at the configured artifact limit.

| Run | Artifact ID | Records | Duplicates | Missing ledger bars 15m/30m/1h | 24h coverage 15m/30m/1h |
|---:|---:|---:|---:|---|---|
| #7 | 14729919613 | 19 | 6 | 33/9/0 | 19/96, 18/48, 14/24 |
| #8 | 14779148578 | 29 | 7 | 66/20/0 | 28/96, 27/48, 23/24 |
| #9 | 14875024558 | 22 | 0 | 70/24/2 | 22/96, 22/48, 21/24 |
| #10 | 14975899439 | 23 | 0 | 71/24/1 | 22/96, 22/48, 22/24 |
| #11 | 15074552333 | 23 | 1 | 71/24/2 | 22/96, 22/48, 21/24 |
| #12 | 15161958107 | 23 | 0 | 70/24/1 | 22/96, 22/48, 22/24 |
| #13 | 15239147281 | 23 | 0 | 70/24/1 | 23/96, 22/48, 22/24 |
| #15 | 15287296240 | 27 | 3 | 67/21/0 | 27/96, 26/48, 23/24 |
| #17 | 15335563707 | 27 | 3 | 66/20/0 | 27/96, 26/48, 23/24 |
| #20 | 15437895611 | 21 | 0 | 74/27/3 | 20/96, 20/48, 20/24 |

Older v1 ledgers contain six `DATA_GAP` observations, one `OPEN` after only two observed bars, and one legacy `SL` after one bar without causal-entry proof; that SL is excluded from valid causal results. The newer v2 causal-open reports #15 and #17 contain no candidates. Latest report #20 contains one causal 1h SHORT, entry **59,668 USDC**, one forward bar observed, outcome **DATA_GAP**, no exit, and zero resolved outcomes.

Latest #20 has 21 source records, zero duplicate observations, 74/27/3 missing ledger bars, and 20/96, 20/48, 20/24 strict rolling-24h observed/expected bars. Its schedule subreport records 21 successful scheduled captures out of 192 configured cron opportunities in that rolling window, zero failed/incomplete runs, and a largest run-creation gap of 104.3 minutes. This ratio uses the current cron across the whole window and is not exact per-slot success or a verified missed-slot count.

The paper ledger uses **7 bps one-way per side** on entry plus exit notional as an illustrative fee hypothesis, not measured execution costs. Latest #20 reports `successfulScheduledRunAllowlistCount=200`, `nonScheduledArtifactsExcluded=true`, `truncatedAtArtifactLimit=false`, and `hasEnoughSamplesForProfitClaim=false`. All reports keep original-source verification, Discord eligibility, automatic trading, profitable-strategy verification and profitability-claim flags false. There are **zero valid resolved causal outcomes**.

Daily audit #21 is scheduled for **2026-12-01 23:28 UTC / 2026-12-02 07:28 Manila**; it was not yet due at this cutoff.

## Remaining blockers and safety

- Branch metadata says `main.protected=false`; repository rulesets list is empty. The detailed branch-protection endpoint returned HTTP 403, `Resource not accessible by integration`. Owner/admin configuration is required for branch protection and required CI checks.
- The read-only `docs/**` Pages chart and current source settings were inspected and left unchanged. Macro-On eight-factor and experimental BTC-only Lab remain separate from Classic Macro-Off.
- No source/workflow/strategy fix was justified by current CI or evidence. No paid feeds, secrets, live Discord trade alerts, wallet orders, automatic trading or profitability claim were introduced.
