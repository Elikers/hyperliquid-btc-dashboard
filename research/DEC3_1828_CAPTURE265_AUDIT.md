# Autonomous QA — 2026-12-03 18:28 Manila

## Verified repository state

- Main: `3c071c6faa9dccb2d853bd789adced550a5209bc`. The latest main commit is the previously merged capture #263 audit; this audit does not change production source.
- Read `PROJECT_STATE.md`, `DECISIONS.md`, `HANDOFF.md` and `research/VERIFICATION_STATUS.md` before inspecting live Actions, workflows and source.
- Existing documentation PR #153 is reused for this update. Its prior head CI passed 319 tests; this new revision must pass its own CI before merge.
- Capture #265's pre-sampling test step passed **319 tests** in 0.432s. All 16 workflow steps succeeded.
- No production source, capture cron, Pine input, Pages asset or trading permission was changed.

## Full Actions API inventory

Fetched all eight pages of `https://api.github.com/repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100` at the audit cutoff (2026-12-03 10:28:26 UTC): **759 runs**.

| Event | Runs |
|---|---:|
| schedule | 307 |
| push | 264 |
| pull_request | 186 |
| workflow_dispatch | 2 |

There are 15 historical failed runs: **8 push and 7 pull_request; zero scheduled failures**. Target workflows:

- Capture BTC research candles: **260 successful main/event=schedule runs**, zero scheduled failures.
- BTC paper research daily audit: **12 successful main/event=schedule runs**, zero scheduled failures.

The failed daily run [#44897739711](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897739711) is a push failure, not a scheduled failure.

November 21 provenance remains distinct:
- [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is the push smoke daily audit with only two observations.
- [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture.

## Latest genuine scheduled capture #265

[Run #47086120886](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47086120886) is **main / event=schedule / success**. Created 2026-12-03 10:26:49 UTC and completed 10:27:17 UTC. The job completed all 16 steps, including code verification, public closed-candle collection, seven-factor research, Classic/Lab observation generation and all artifact uploads. The test log explicitly reports `Ran 319 tests in 0.432s` and `OK`.

### Four artifacts independently downloaded

All ZIP CRC checks passed and the downloaded ZIP SHA-256 values match GitHub artifact metadata:

| Artifact | ID | Bytes | SHA-256 |
|---|---:|---:|---|
| Historical-only candle recovery | 15709521080 | 4,750 | `4fe19163782f2de63f67c2cb925bc33171c40b9a39e88e89776a782666326766` |
| Raw research candles | 15708902433 | 152,420 | `0ed505eeeb870582ba18d48ab67c58b69ff38b8687635864dc6fa50f85088bc0` |
| Classic forward evidence | 15708717737 | 925 | `674bb6a1b27576f9e5548e8e4d24698c0f541107dfcb6a49c7955304bbcacd21` |
| Liquidity Lab forward | 15707739158 | 729 | `cef0249a7206a91e064e6e43f1c2c9351e15a98627a5337fcc7cc093cc56b231` |

The Classic and Lab compact records' embedded SHA-256 checksums independently recomputed and matched. The historical archive explicitly marks itself historical-only, with `recoveredCandlesAreForwardObservations=false`, `originalViprasolVerified=false`, `discordEligible=false` and `automaticTrading=false`.

### Raw candle integrity

| Timeframe | Bars | Duplicate timestamps | Step gaps | Invalid OHLCV |
|---|---:|---:|---:|---:|
| 15m | 2,600 | 0 | 0 | 0 |
| 30m | 1,300 | 0 | 0 | 0 |
| 1h | 650 | 0 | 0 | 0 |

The raw lookback spans 2026-11-06 to the latest closed bars at 2026-12-03 10:14:59.999 UTC (15m) and 09:59:59.999 UTC (30m/1h). These are bounded historical snapshots, not thousands of newly collected prospective observations.

Independently aggregated 15m candles matched all **1,299 complete 30m groups** and **649 complete 1h groups**, with zero OHLCV or volume mismatches. Two boundary groups per higher timeframe are partial and excluded. The source's cross-timeframe integrity gate also passed.

### Capture cadence

There are 260 successful scheduled capture runs and 259 adjacent run-creation intervals:

| Metric | Minutes |
|---|---:|
| Minimum | 38.867 |
| Median | 59.033 |
| P90 | 103.833 |
| P95 | 131.517 |
| Maximum | 164.667 |
| Intervals above 15m | 259/259 |
| Intervals above 60m | 115/259 |

The latest #264→#265 interval was **164.667 minutes**. This is the largest observed interval in the current 259-interval series. The 15-minute objective remains unmet. These are successful-run creation gaps, not proof of exact missed cron slots. The configured cron remains `7,12,22,27,37,42,52,57 * * * *`; GitHub Actions schedules are best-effort.

At the cutoff, #265 was 1m09s past completion. Its latest 15m candle closed at 10:14:59.999 UTC; the next 15m close at 10:29:59.999 UTC had not yet occurred. Do not classify #266 as missing at this cutoff.

## Daily paper research audit — all 12 scheduled JSON artifacts

The 12 genuine scheduled daily reports (#7–#13, #15, #17, #20–#22) were re-downloaded. Every archive passed ZIP CRC and GitHub SHA-256 comparison, contains exactly one parseable `daily_forward_audit.json`, and is not truncated.

| Daily run | Reads | Duplicate observations | Missing bars 15m/30m/1h | Trade records |
|---:|---:|---:|---:|---|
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

Reports overlap in time; these counts must not be summed as independent trades. Rolling history contains six DATA_GAP records, one OPEN after only two forward bars, and one legacy SL without causal-entry metadata. None is a valid resolved causal outcome. Within-report duplicate observations total 20 across these reports; the latest #22 itself has zero duplicates.

### Latest daily report #22

[Daily #22](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47010463293) is a genuine main/event=schedule success. It remains the latest daily audit at this cutoff; #23's configured opportunity is 2026-12-03 23:28 UTC / 2026-12-04 07:28 Manila and is not due yet.

Daily #22:
- 11 reads; 0 duplicate observations.
- Expected closed bars 96/48/24; unique observed 11/11/11.
- Total unobserved 85/37/13; internal missing 75/33/11.
- Coverage 11.46% / 22.92% / 45.83%; continuous coverage false on every timeframe.
- Zero hypothetical candidates, open trades, closed trades or resolved outcomes; `performanceSufficient=false` for all timeframes.
- 7 bps one-way-per-side is an illustrative cost assumption, not measured fills.
- `originalViprasolVerified`, `discordEligible`, `automaticTrading`, `profitableStrategyVerified` and `profitabilityClaimAllowed` remain false.

Two observations and zero trades are not evidence of profitability.

## Independent Classic Macro-Off reproduction from #265

Inspected the current capture/daily workflow YAML, `classic_macro_off.py`, `factors.py`, `classic_decision.py`, `adr_gate.py`, `risk_ladder.py`, `forward_paper_ledger.py` and regression tests.

The seven-factor calculations were independently reproduced from the downloaded raw candles using the source's EMA, Wilder RMA/RSI, DMI/ADX, MACD, UTC-day VWAP, volume SMA and 15m confirmation formulas:

| Timeframe | Bull | Bear | New EMA9/21 crossover |
|---|---:|---:|---|
| 15m | 1/7 | 6/7 | None |
| 30m | 0/7 | 7/7 | None |
| 1h | 0/7 | 7/7 | None |

ADR14 independently recalculated as **3,047.142857 USDC**. Current UTC-day range was **7,738 USDC**, or **253.942804%** of ADR14.

Wilder ATR14 × 1.5 independently recalculated:
- 15m: **1,115.145620 USDC**
- 30m: **1,168.917950 USDC**
- 1h: **1,375.812635 USDC**

No EMA crossover occurred. All three Macro-Off timeframes were blocked by `ADR_EXHAUSTED` and `NO_NEW_EMA_CROSS`; no hypothetical entry or 1R/2R/3R ladder was produced.

The separate eight-factor Macro-On path remains blocked by unverified NQ1!/TradingView parity. The experimental BTC-only Lab remains separate, uses its own seven-factor research output, and produced no candidate. Original settings remain unchanged: EMA9/21 crossover, seven factors with 5/7 threshold, ADR14, ATR14 × 1.5, 1R/2R/3R and breakeven after TP1.

Exact TradingView parity remains unverified, especially VWAP/session anchoring, lower-timeframe `request.security` merging, DMI/ADX and ATR initialization, ADR day boundaries and authenticated contiguous reference exports.

## Disposition

No deterministic production-code or test defect was found. Capture #265 passed all 319 pre-sampling tests and all workflow steps; no production repair was justified. Documentation-only PR #153 is updated with this audit; its new revision must pass CI before merge.

No paid feed, secret, live Discord trade alert, wallet order, automatic trading or profitability claim was introduced. Public Pages chart, original source settings, Classic Macro-Off, separate Macro-On and experimental Lab remain unchanged.


## Post-merge verification — 2026-12-03 18:33 Manila / 2026-12-03 10:33:12 UTC

- Documentation PR #153 [capture #265 audit](https://github.com/Elikers/hyperliquid-btc-dashboard/pull/153) merged successfully at 10:33:00Z as main commit `d1593a01c32e0bafdb7627fb82c59f169cec0166`.
- PR revision CI [#47087077454](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47087077454) passed the offline-tests job. Post-merge main push CI [#47087160154](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47087160154) also completed successfully.
- The merge contains documentation only: PROJECT_STATE.md, HANDOFF.md, research/VERIFICATION_STATUS.md and two audit reports. No production source, workflow, cron, original Pine setting, Pages asset or trading permission changed.
- Capture #265 [#47086120886](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47086120886) remains the latest genuine capture at the 10:28:26Z data cutoff. Its four artifacts and all twelve scheduled daily JSON archives were independently downloaded and integrity-verified. The 15-minute collection objective remains unmet; daily #23 is not due until 23:28Z.
- Main push CI passed after the documentation merge. Do not interpret this push CI as a scheduled capture or daily paper audit.

