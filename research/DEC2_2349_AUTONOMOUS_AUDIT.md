# Autonomous BTC Dashboard QA — 2026-12-02 23:49 Manila / 15:49:09 UTC

## Executive status

- Current `main`: signature-verified `e1ad51606825d0125a7489e0e5f86babab0e798d`. It is the documentation-only PR #140 follow-up; no strategy source, workflow, Pine setting, Pages asset or trading permission changed.
- Latest PR/main CI: [PR #140 check #46909884021](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46909884021) and [main push check #46909958103](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46909958103) both succeeded; both logs report 319 tests passed.
- Latest genuine scheduled capture remains #256 [run #46908162264](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46908162264), started 14:54:43Z and completed 14:55:03Z on main, 16/16 steps successful. At 15:49:09Z it is 54m26s old; no #257 appears in the complete Actions inventory after seven configured cron opportunities. Next configured opportunity is 15:52Z. Do not infer exact missed cron slots.
- No scheduled workflow failures. The 15 historical failed executions are non-scheduled only: 8 push and 7 pull_request.
- All four #256 capture archives and all eleven scheduled daily `btc-paper-audit-*` archives were downloaded and independently checked. Every ZIP CRC and GitHub artifact SHA-256 matched.
- Independent raw-candle Classic Macro-Off calculations reproduce the #256 compact observation. No EMA9/21 crossover occurred on any timeframe; no candidate or risk ladder was generated. TradingView Pine parity and profitability remain unverified.

## Actions inventory and event provenance

The exact paginated `actions/runs?per_page=100` inventory contains 708 unique executions:

| Event | Runs |
|---|---:|
| schedule | 294 |
| push | 253 |
| pull_request | 159 |
| workflow_dispatch | 2 |
| **Total** | **708** |

- `Capture BTC research candles`: 251 successful main-branch `event=schedule` runs, 5 successful push runs, 0 scheduled failures.
- `BTC paper research daily audit`: 11 successful main-branch scheduled runs (#7–#21, with gaps in run numbering), 9 successful push runs and 1 failed push run; 0 scheduled failures.
- [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a November 21 **push** smoke audit, not a scheduled daily execution. Its 2-record artifact includes one scheduled source capture (#44897289838) and one push source capture (#44895884495), with no candidates/trades. Two records and zero trades do not establish performance.
- [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture. Keep these two event classifications separate.

### Capture cadence

Across 250 adjacent successful main-branch scheduled capture intervals:

| Metric | Minutes |
|---|---:|
| Minimum | 38.87 |
| Median | 58.525 |
| P90 | 87.72 |
| P95 | 119.02 |
| Maximum | 150.03 |
| Intervals over 15 minutes | 250/250 |
| Intervals over 60 minutes | 106/250 |

#255→#256 was 142.08 minutes. The workflow's eight cron opportunities/hour are best-effort, not a dependable 15-minute service.

## Capture #256 archive integrity

All four archives from [run #46908162264](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46908162264) passed ZIP CRC and SHA-256 comparison against GitHub metadata:

| Artifact | Artifact ID | SHA-256 prefix |
|---|---:|---|
| Raw research candles | 15616094701 | `5b0d2c8b1a34…` |
| Historical-only recovery | 15617088983 | `be50b6dae994…` |
| Liquidity Lab forward | 15616454340 | `27673dccab51…` |
| Classic compact forward | 15618498071 | `089bdc9714e9…` |

Raw candle validation:

| Timeframe | Bars | Duplicate timestamps | Internal gaps | Invalid OHLCV |
|---|---:|---:|---:|---:|
| 15m | 2,600 | 0 | 0 | 0 |
| 30m | 1,300 | 0 | 0 | 0 |
| 1h | 650 | 0 | 0 | 0 |

Independent aggregation from 15m matched 1,299 complete 30m groups and 649 complete 1h groups with zero OHLCV or trade-count mismatches. One leading bounded-lookback group is partial at each higher timeframe. Embedded Classic, Lab and historical-only JSON digests also recomputed correctly. The separate historical-only archive contains 96/48/24 bars and is excluded from prospective evidence.

## Daily paper audit — 11 scheduled JSON artifacts

All eleven scheduled daily archives were downloaded; all 11/11 ZIP CRC checks and SHA-256 comparisons passed. Each archive contains exactly one `daily_forward_audit.json`.

| Daily run | Records | Duplicates | Internal missing 15m/30m/1h | Trade findings |
|---:|---:|---:|---|---|
| #7 | 19 | 6 | 33/9/0 | none |
| #8 | 29 | 7 | 66/20/0 | none |
| #9 | 22 | 0 | 70/24/2 | 1 DATA_GAP |
| #10 | 23 | 0 | 71/24/1 | 2 DATA_GAP |
| #11 | 23 | 1 | 71/24/2 | 2 DATA_GAP; 1 legacy OPEN after 2 forward bars |
| #12 | 23 | 0 | 70/24/1 | none |
| #13 | 23 | 0 | 70/24/1 | 1 legacy SL without causal-entry metadata; exclude from valid causal performance |
| #15 | 27 | 3 | 67/21/0 | none |
| #17 | 27 | 3 | 66/20/0 | none |
| #20 | 21 | 0 | 74/27/3 | 1 causal 1h SHORT, then DATA_GAP after 1 forward bar |
| #21 | 12 | 0 | 79/34/12 | none |

Across the 11 rolling reports, 249 unique source run IDs were independently compared with the current Actions inventory: 244 are successful main-branch scheduled captures and 5 are push captures. The five push IDs are `44895884495`, `44956151280`, `44959978832`, `44966844586` and `46232902907`. They occur in older reports #7–#17 and must not be counted as scheduled prospective evidence. Strict reports #20 and #21 use scheduled sources only.

Latest daily report #21 [run #46783924807](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46783924807), artifact 15557529030:

- 12 records, 0 duplicate observations.
- Expected/observed closed bars: 15m 12/96, 30m 12/48, 1h 12/24.
- Internal missing bars: 79/34/12; total unobserved including leading edge: 84/36/12.
- 0 candidates, 0 open trades, 0 closed trades and 0 resolved causal outcomes.
- All 12 source IDs verify as successful main-branch scheduled capture runs.
- The 7 bps one-way-per-side cost remains illustrative, not measured execution. All original-source verification, profitability, Discord and automatic-trading flags are false.
- Daily #22 is scheduled for 2026-12-02 23:28Z (2026-12-03 07:28 Manila); it is not due at this audit time.

An OPEN trade after two bars, zero trades, or a sparse sample is not profitability evidence.

## Independent Classic Macro-Off reproduction

The current research code was inspected: `classic_macro_off.py`, `classic_decision.py`, `factors.py`, `adr_gate.py`, `risk_ladder.py`, `forward_observation.py`, `forward_paper_ledger.py`, and the capture/audit workflows.

Independent calculations from #256 raw candles match the compact artifact:

| Timeframe | Bull | Bear | New EMA9/21 crossover |
|---|---:|---:|---|
| 15m | 1/7 | 5/7 | none |
| 30m | 0/7 | 6/7 | none |
| 1h | 0/7 | 5/7 | none |

- ADR14: 3,115.142857 USDC.
- ADR used: 48.954416% on 15m/30m; 39.580849% on 1h.
- ATR14×1.5: 321.904797 / 454.034334 / 654.281699 USDC (15m/30m/1h).
- No new crossover, so no hypothetical entry or 1R/2R/3R ladder was emitted.

Preserve the source-supported Classic Macro-Off baseline: EMA9/21 closed-bar crossover, seven factors/minimum 5/7, ADR14, ATR14×1.5, 1R/2R/3R and breakeven after TP1. This is an independent reproduction of the repository's research formulas, not certified TradingView Pine parity. VWAP anchoring, lower-timeframe `request.security` merging, indicator initialization and ADR session boundaries remain parity blockers. Keep Macro-On eight-factor and experimental Lab separate.

## Historical failure triage

All 15 failures in the current Actions inventory are non-scheduled.

- [#46536798032](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46536798032): an out-of-window capture timestamp regression test failed. Current `collect_forward_artifacts.py` filters to `after < capturedAtUtc <= now`; the regression test remains in the 319-test suite.
- [#46147683092](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46147683092): historical backtest hit a missing `Counter` import. Current source imports `Counter`, and `test_backtest_with_no_candidates_builds_empty_next_open_summaries` exercises that path. The full dedicated historical workflow has not been rerun after the fix.
- [#44963599180](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44963599180): an older backtest workflow passed a doubled backslash to `instant_paper_comparison`. Current `btc-backtest-forward.yml` uses a single shell continuation. The full workflow has not been rerun after this correction.
- [#44897739711](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897739711): an artifact-storage redirect returned HTTP 401. Current `collect_forward_artifacts.py` strips the GitHub bearer token on allowlisted HTTPS storage redirects.

Current main PR/push CI passes 319 tests. No new deterministic source or test failure justified a production-code change in this audit.

## Permissions and safety

- Branch API reports `main.protected=false`; rulesets list is empty. Branch-protection GET returns HTTP 403 through the connected GitHub integration, so administrator-capable access is still required to enable protection.
- `docs/index.html` and `docs/app.js` blobs are unchanged.
- No paid feeds, secrets, live Discord alerts, wallet orders, automatic trading or profitability claims were introduced.
- No source settings or workflow schedules were changed.

