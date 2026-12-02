# ELIKERS BTC Dashboard — Autonomous QA audit
**Observed:** 2026-12-02 14:47:35 Manila (06:47:35 UTC)  
**Repository:** [Elikers/hyperliquid-btc-dashboard](https://github.com/Elikers/hyperliquid-btc-dashboard)  
**Main at audit start:** `ac555130130a559ab05f6f2ca0a58d5669f12290`

## Executive result

The collector has not recovered. Capture #252 remains the latest successful main-branch scheduled capture, and was 71m54s old by run start at the audit cutoff. Nine configured cron opportunities elapsed since it. No scheduled capture failure is recorded; the failure is missing/late observations, not a failed job conclusion.

No new daily paper audit was due. Daily #21 remains the latest; #22 is scheduled for 2026-12-02 23:28 UTC.

## Actions inventory and event classification

The complete seven-page Actions inventory contains 680 runs: 241 push, 147 pull_request, 290 schedule and 2 workflow_dispatch. There are 15 historical failures: 8 push and 7 pull_request; zero scheduled failures.

| Workflow | Total runs | Successful main schedule | Other relevant runs |
|---|---:|---:|---|
| Capture BTC research candles | 252 | 247 | 5 push |
| BTC paper research daily audit | 21 | 11 | 9 successful push, 1 failed push |

- [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259): Nov 21 push smoke only.
- [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838): first genuine scheduled capture.
- [#46819209684](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46819209684): latest main CI after PR #128; event=push, success, 319 tests. Not a capture.

## Capture cadence

Latest capture: [#252 / #46818245947](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46818245947).

- event=schedule, branch=main, started 05:35:41Z, snapshot 05:35:48.354Z, completed 05:35:59Z.
- 16/16 steps passed; job log says 319 tests passed.
- At 06:47:35Z: 71m54s since run start, 71m46.6s since snapshot.
- #253 absent at cutoff; next configured cron opportunity was 06:52Z.
- Nine configured times had elapsed since #252: 05:42, 05:52, 05:57, 06:07, 06:12, 06:22, 06:27, 06:37, 06:42. These are schedule opportunities, not proof of exact missed dispatches.

Across 246 consecutive scheduled-capture intervals:

| Metric | Minutes |
|---|---:|
| Minimum | 38.87 |
| Median | 58.07 |
| P90 | 85.30 |
| P95 | 104.30 |
| Maximum | 150.03 |
| Intervals >15m | 246/246 |
| Intervals >60m | 102 |
| Intervals >90m | 20 |
| Intervals >120m | 8 |

The workflow's eight UTC opportunities/hour are best-effort. This is not a guaranteed 15-minute service.

## Capture #252 artifact integrity

All four GitHub archives were re-downloaded. ZIP CRC and SHA-256 against artifact metadata passed for all four. Embedded JSON digests also recomputed correctly.

| Artifact | GitHub ID | SHA-256 |
|---|---:|---|
| Raw candles | 15573988878 | `8741dcbd6668ba265825400496c47513f62677aef793b3157c5aa26caed964ec` |
| Classic forward | 15574700381 | `ca43066305060ed723f516e6c29444a127215e1e144c87db3fc50a03387990e9` |
| Liquidity Lab | 15573588444 | `00ca3f6428e8a086f8fc4d1a9c75ccf4821a5aaf77ac839ac3a15c35ccfd7a40` |
| Historical-only | 15572474993 | `fdae48c6346dd44ad0166f091d83c3577da3ec9d58cfaf6c3b3814897d2de2c8` |

Raw closed bars are 2,600 / 1,300 / 650 (15m / 30m / 1h), with zero duplicate timestamps, internal gaps or invalid OHLCV. Capture log reports 1,300 full 30m groups and 649 full 1h groups reconstructed with zero OHLCV mismatches. These are historical lookback bars, not forward sample size.

The compact forward artifact contains one new bar observation per timeframe only. It is not a continuous forward sequence. Its score snapshot is 15m 5/7 bull, 0/7 bear; 30m 4/7 bull, 1/7 bear; 1h 2/7 bull, 3/7 bear. No new EMA9/21 crossover; all three bars were outside the New York session. No candidate or risk ladder was produced. Source/verification/Discord/automatic-trading flags remain false.

## Daily paper audit and all eleven JSON artifacts

Latest genuine scheduled daily audit: [#21 / #46783924807](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46783924807). #22 is not due until 2026-12-02 23:28 UTC.

All eleven `btc-paper-audit-*` JSON archives (#7, #8, #9, #10, #11, #12, #13, #15, #17, #20, #21) were re-downloaded. **11/11 ZIP CRC and SHA-256 checks passed.**

| Report | Records | Duplicate observations | Missing internal bars 15m/30m/1h |
|---|---:|---:|---|
| #7 | 19 | 6 | 33 / 9 / 0 |
| #8 | 29 | 7 | 66 / 20 / 0 |
| #9 | 22 | 0 | 70 / 24 / 2 |
| #10 | 23 | 0 | 71 / 24 / 1 |
| #11 | 23 | 1 | 71 / 24 / 2 |
| #12 | 23 | 0 | 70 / 24 / 1 |
| #13 | 23 | 0 | 70 / 24 / 1 |
| #15 | 27 | 3 | 67 / 21 / 0 |
| #17 | 27 | 3 | 66 / 20 / 0 |
| #20 | 21 | 0 | 74 / 27 / 3 |
| #21 | 12 | 0 | 79 / 34 / 12 |

Reports are overlapping rolling windows, not independent samples. Older reports #7–#17 contain mixed-event provenance: five push captures must not be treated as scheduled evidence. Reports #20 and #21 are strict scheduled-only.

Report #21:
- 12 source records, zero duplicate observations.
- 24h coverage: 12/96 (15m), 12/48 (30m), 12/24 (1h); missing internal bars 79/34/12.
- Schedule-health record: 12/192 configured opportunities (6.25% observed-run/opportunity ratio), 12 successes, 0 failures, 0 incomplete; exact missed cron slots not verified.
- 0 candidates, 0 open trades, 0 closed trades, 0 resolved causal outcomes.
- 7 bps one-way-per-side fee remains illustrative, not measured spread/slippage/funding/execution.

Across overlapping historical reports: DATA_GAP candidates exist; report #11 has a legacy OPEN after two observed bars; report #13 has a noncausal SL excluded from resolved performance; report #20 has one causally entered 1h SHORT followed by a data gap. There are zero valid resolved causal outcomes. No profitability claim is supported.

## Classic Macro-Off source/parity

The original Library Pine source was re-materialized and hash-checked. Its CRLF representation is 64,246 bytes with SHA-256 `00d41c3abfccb3747506185bf0515684b5d8cdaa4b85c4546384914e623f34de`; the LF-normalized materialization restores this exact digest when CRLF line endings are reinstated.

Current research implementation preserves:
- EMA9/21 closed-bar crossover; 5/7 Macro-Off confluence.
- RSI14, MACD 12/26/9, DMI/ADX 14/14, volume SMA20, 15m RSI confirmation and VWAP factor.
- Europe 03:00–12:00 and US 08:00–17:00, America/New_York default; weekends blocked.
- ADR14 exhaustion at 100%; ATR14 × 1.5 stop; 1R/2R/3R; breakeven after TP1.

Exact TradingView parity remains unverified: `ta.vwap(hlc3)` anchor/session behavior versus the UTC-day approximation, lower-timeframe `request.security` merge semantics, DMI/ADX and ATR warmup/initialization, and ADR daily-session boundaries need independent per-bar reference exports. The #252 score record is only one observation per timeframe and does not validate parity.

Macro-On eight-factor and experimental Lab remain separate. Original source settings were not changed.

## CI, Pages and permissions

- Current main at audit start: `ac555130130a559ab05f6f2ca0a58d5669f12290`, signature verified.
- PR #128 merged; main push CI #46819209684 passed 319 tests.
- No deterministic code/test failure found; no production code/workflow repair was justified.
- `docs/index.html` and `docs/app.js` were not modified.
- `main.protected=false`; rulesets list empty; branch-protection GET returns HTTP 403 `Resource not accessible by integration`. Administrator-capable access is required.

Research-only safety preserved: no paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. Profitability remains unproven.


## Post-merge verification — 2026-12-02 14:56 Manila / 06:56 UTC

PR [#129](https://github.com/Elikers/hyperliquid-btc-dashboard/pull/129) merged as `c3107e0800687861f45d1c2f87dbdea6aaa52e4a`. Main push CI [#46828576487](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46828576487) completed successfully and its job log confirms 319 tests passed. This documentation CI is not a scheduled market capture. At 06:56:28Z, capture #252 remained the latest target workflow run and #253 was not yet visible; the next configured opportunity was 06:57Z. Daily #21 remained latest and #22 was not due until 23:28Z. No production code, workflow, Pine settings or Pages assets changed.
