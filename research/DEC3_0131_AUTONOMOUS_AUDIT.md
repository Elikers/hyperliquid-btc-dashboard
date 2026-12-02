# ELIKERS BTC Dashboard — Autonomous QA audit

**Audit cutoff:** 2026-12-03 01:31:35 Asia/Manila (2026-12-02 17:31:35 UTC)

## Executive status

- Main: signature-verified `c96cfb14205d267a6142c5f048857f3591d2395f`, parent `e1ad51606825d0125a7489e0e5f86babab0e798d`.
- Latest scheduled capture: #257, successful; #258 not yet visible.
- 15-minute capture target: unmet; all 251 measured intervals exceed 15 minutes.
- Scheduled target workflow failures: zero.
- Capture #257 archives: 4/4 ZIP CRC, GitHub SHA-256 and embedded digest checks passed.
- Scheduled daily audit archives: 11/11 ZIP CRC and GitHub SHA-256 checks passed.
- Valid resolved causal hypothetical outcomes: zero.
- Original Viprasol TradingView parity and profitability: unverified.
- No production repair justified; this update is documentation-only.

## 1. Main, PR and CI

Main commit `c96cfb14205d267a6142c5f048857f3591d2395f` has GitHub commit verification `verified=true`, reason `valid`. It is a documentation-only successor to `e1ad51606825d0125a7489e0e5f86babab0e798d`.

[PR #142](https://github.com/Elikers/hyperliquid-btc-dashboard/pull/142) remains open, base `main`, and changes only `PROJECT_STATE.md`, `HANDOFF.md`, `research/VERIFICATION_STATUS.md` and a research report. Its previous head `d14e47c738cbabbc8172166fc4280b11d397c3d8` passed [PR check #46931658931](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46931658931): syntax, offline market-data/parity tests, no-live-alert guard and 319 unit tests. This check predates the present documentation refresh; the refreshed PR must pass its new check before merge.

## 2. Complete Actions inventory

The exact requested `actions/runs?per_page=100` endpoint was fetched, then all eight pages were paginated. The inventory contained 712 runs:

| Event | Runs |
|---|---:|
| schedule | 295 |
| push | 254 |
| pull_request | 161 |
| workflow_dispatch | 2 |
| **Total** | **712** |

There are 15 historical failed executions: eight push and seven pull_request; none is a scheduled failure.

Target workflow classification:

| Workflow | Successful schedule on main | Push executions |
|---|---:|---:|
| Capture BTC research candles | 252 | 5 successful |
| BTC paper research daily audit | 11 | 9 successful, 1 failed |

The failed daily audit is push run [#44897739711](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897739711), not schedule. Historical references remain distinct: [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is the Nov 21 push smoke; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture. The #44898036259 push-smoke artifact `btc-paper-audit-44898036259` (artifact 14704572593, SHA-256 `13753408abba1b3c671cbaeac2fb4919b2158744d6184dca7df2c2637dd1fa58`) was also re-downloaded and CRC-checked: it contains only two source records, one scheduled capture #44897289838 and one push capture #44895884495, zero trades, and `hasEnoughSamplesForProfitClaim=false`. It is a smoke test only, not scheduled-audit success or profitability evidence.

Historical failures, all non-scheduled:

- Push: `46147683092`, `44963599180`, `44897739711`, `44894718022`, `44893501442`, `44893487622`, `44890019678`, `44890002483`.
- Pull request: `46536798032`, `44961487475`, `44956803305`, `44956743245`, `44956075345`, `44954306734`, `44895687785`.

Known root-cause triage: #46536798032 exposed the out-of-window timestamp regression, now guarded by the capture-time filter and regression test; #46147683092 had the historical missing `Counter` import, now present in current source but the dedicated backtest workflow has not been rerun end-to-end; #44897739711 failed on HTTP 401 after an artifact-storage redirect, now addressed by a safe HTTPS host allowlist and bearer-token stripping. The other historical failures are not current scheduled failures.

## 3. Scheduled capture cadence

Latest scheduled capture is [#257 / run #46929635207](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46929635207), workflow `Capture BTC research candles`, event `schedule`, branch `main`. It was created 16:53:47Z and completed 16:54:04Z on Dec 2. Its pre-sampling gate ran `Ran 319 tests ... OK`; all 16 substantive steps completed successfully.

At 17:31:35Z, #257 was 37m48s old by run creation. No #258 was present after the configured 17:27Z opportunity; the next configured opportunity was 17:37Z. No exact missed-slot attribution is made.

Across 251 adjacent successful scheduled-capture intervals:

| Statistic | Minutes |
|---|---:|
| Minimum | 38.87 |
| Median | 58.60 |
| P90 | 88.00 |
| P95 | 119.07 |
| Maximum | 150.03 |
| Above 15 minutes | 251/251 |
| Above 60 minutes | 107 |
| Above 90 minutes | 25 |
| Above 120 minutes | 12 |

All observed run-start intervals exceed the 15-minute target. This is a best-effort GitHub schedule reliability problem, not a failed scheduled Python execution.

## 4. Capture #257 artifact integrity

All four actual ZIP archives were downloaded. ZIP CRC checks passed and the computed archive SHA-256 exactly matched GitHub artifact metadata:

| Artifact | ID | SHA-256 |
|---|---:|---|
| Raw research candles | 15633321773 | `32b50be006bddda6d7bd2181622bfa124220bdc8f7a0f54b54d47fab4475f5f9` |
| Historical-only candles | 15634275132 | `27d42d520fd407e7fa04ae3e645150f7eccd33a434dcc385107563a46731da55` |
| Classic compact forward | 15634140404 | `82052884a8c67a28835e07a776fde21083bbcb47bd8deb25984241c9be860bb3` |
| Liquidity Lab forward | 15633516564 | `c10e91444f8350d11aa3225b5f138fe87f0b6255595f04a2dbd556febb6d4172` |

Embedded SHA-256 values for `forward_observation.json`, `liquidity_lab_forward_observation.json` and `historical_candles_only.json` were independently recomputed and matched.

Raw candle validation:

| Timeframe | Bars | Duplicate timestamps | Internal gaps | Invalid OHLCV |
|---|---:|---:|---:|---:|
| 15m | 2,600 | 0 | 0 | 0 |
| 30m | 1,300 | 0 | 0 | 0 |
| 1h | 650 | 0 | 0 | 0 |

Independent 15m aggregation matched 1,299 complete 30m groups and 649 complete 1h groups with zero OHLCV mismatches. One leading bounded-lookback partial group and one trailing higher-timeframe group that was not yet closed were excluded. The 96/48/24-bar historical-only archive is not prospective evidence.

## 5. Daily paper-audit JSON archives

All eleven scheduled `btc-paper-audit-*` archives were re-downloaded. Each ZIP passed CRC and its SHA-256 matched current GitHub artifact metadata.

| Report | Run ID | Artifact ID | Records | Duplicates | Internal missing 15m/30m/1h | Hypothetical outcomes |
|---:|---:|---:|---:|---:|---|---|
| #7 | 44964265413 | 14729919613 | 19 | 6 | 33/9/0 | 0 |
| #8 | 45086242420 | 14779148578 | 29 | 7 | 66/20/0 | 0 |
| #9 | 45294870463 | 14875024558 | 22 | 0 | 70/24/2 | 1 DATA_GAP |
| #10 | 45515555131 | 14975899439 | 23 | 0 | 71/24/1 | 2 DATA_GAP |
| #11 | 45726652713 | 15074552333 | 23 | 1 | 71/24/2 | 2 DATA_GAP; 1 OPEN |
| #12 | 45915791456 | 15161958107 | 23 | 0 | 70/24/1 | 0 |
| #13 | 46086453006 | 15239147281 | 23 | 0 | 70/24/1 | 1 legacy SL, noncausal |
| #15 | 46204558396 | 15287296240 | 27 | 3 | 67/21/0 | 0 |
| #17 | 46327090734 | 15335563707 | 27 | 3 | 66/20/0 | 0 |
| #20 | 46543203541 | 15437895611 | 21 | 0 | 74/27/3 | 1 DATA_GAP |
| #21 | 46783924807 | 15557529030 | 12 | 0 | 79/34/12 | 0 |

Latest #21 has 12/96 15m, 12/48 30m and 12/24 1h unique closed bars. Total unobserved bars are 84/36/12, including five leading 15m and two leading 30m bars; internal missing counts are 79/34/12. Coverage is 12.5%, 25% and 50%, respectively. It has zero candidates, open trades, closed trades or resolved outcomes.

Reports #20 and #21 have 21/21 and 12/12 source run IDs independently verified as completed successful main-branch `event=schedule` capture runs. Older rolling reports include five verified push source IDs; these are not counted as scheduled prospective provenance.

Across overlapping reports there are six DATA_GAP candidates, one legacy OPEN after only two observed forward bars, one noncausal legacy SL (exit candle opened before first observation), and zero valid resolved causal outcomes. Rolling reports overlap and are not independent trade samples. A two-bar OPEN or zero trades is not evidence of profitability.

Fee assumption: 7 bps one-way per side on entry plus exit notional. It is illustrative, not measured spread, slippage, funding or fills. All flags remain false: originalViprasolVerified, discordEligible, automaticTrading, profitableStrategyVerified and profitabilityClaimAllowed. `sourceRunsMayBeDelayed` remains true.

Daily #22 is scheduled for 2026-12-02 23:28Z / 2026-12-03 07:28 Manila. It is not overdue at the 17:31:35Z cutoff.

## 6. Independent Classic Macro-Off reproduction

The original Library Pine v6 source was re-materialized: 64,246 bytes, SHA-256 `00d41c3abfccb3747506185bf0515684b5d8cdaa4b85c4546384914e623f34de`. The source default is Macro-On (`macroFactorOnInput=true`); Macro-Off requires the explicit input `false`. The original source confirms EMA9/21, bar-close confirmation, minimum score default 5 (clamped to 7 factors when Macro-Off), ADR14 with 100% exhaustion, ATR14×1.5, three R targets and breakeven after TP1.

An independent implementation of the current seven-factor formulas using the raw #257 candles reproduced the compact forward evidence:

| Timeframe | Bull score | Bear score | New EMA9/21 crossover |
|---|---:|---:|---|
| 15m | 3/7 | 2/7 | None |
| 30m | 0/7 | 6/7 | None |
| 1h | 1/7 | 5/7 | None |

ADR14 = 3,115.142857 USDC; UTC-day range used = 49.307530%. ATR14×1.5 = 383.947085 / 499.478150 / 687.663812 USDC for 15m/30m/1h. No new crossover occurred, so no hypothetical entry or 1R/2R/3R ladder was emitted.

This is formula reproduction, not TradingView parity certification. Unresolved parity points: `ta.vwap(hlc3)` anchoring, lower-timeframe `request.security` barmerge, DMI/ADX and ATR initialization, daily-session ADR boundaries, and independent authenticated contiguous TradingView exports including zero-signal bars. Macro-On eight-factor remains separate and blocked by unverified NQ1! provenance. BTC-only Lab remains a separate experiment.

## 7. Current source and safety review

- `.github/workflows/btc-forward-capture.yml`: eight best-effort cron opportunities/hour (`7,12,22,27,37,42,52,57`), read-only contents permission, no live alerts, common frozen observation timestamp, public Hyperliquid `candleSnapshot`, closed-candle integrity gate.
- `.github/workflows/btc-paper-audit.yml`: daily 23:28 UTC, read-only Actions/contents access, safety tests before GitHub artifact reads, `btc-paper-audit-*` output only.
- `research/evaluate_public_snapshot.py` evaluates the default Macro-On research pipeline, Classic Macro-Off and BTC-only Lab separately; cross-timeframe OHLCV reconstruction must pass before scoring.
- `research/forward_paper_ledger.py` verifies compact-record digests, deduplicates repeated closed bars, uses only first executable candle opens at/after observation, quarantines later gaps, and never treats OPEN or DATA_GAP as realized outcomes.
- Capture #257's pre-sampling test gate and PR #142's previous head both ran 319 tests successfully. No current deterministic source/test defect was found; changing cron or strategy thresholds would not fix the observed GitHub schedule reliability.

## 8. Permissions and unchanged assets

- `main.protected=false`; `/rulesets` returns an empty list; branch-protection GET returns HTTP 403 `Resource not accessible by integration`. Administrator-capable GitHub access is required to configure protection.
- `docs/index.html` blob remains `1a12b4ba4811fa44beef7041a2b76fc1c63c054e`; `docs/app.js` remains `a356480ba9ff88df11e950ce9c06ae407ff57661`.
- No paid feed, secret, live Discord alert, wallet order, automatic trading or profitability claim was introduced.

## 9. Next priorities

1. Verify capture #258 and subsequent actual run intervals.
2. Inspect daily #22 only after its 23:28Z scheduled execution.
3. Continue independent Classic Macro-Off full-bar parity without changing original settings.
4. Preserve Macro-On eight-factor, Classic Macro-Off, experimental Lab and the read-only Pages chart as separate paths.
5. Rerun the dedicated historical-backtest workflow on current main when a supported safe dispatch path is available.
6. Resolve branch-protection access with administrator-capable permissions.

**Disposition:** repository and artifacts are intact; scheduled jobs are successful when they run, but the actual cadence is not 15 minutes. The paper sample has no valid resolved causal outcomes. TradingView parity and profitability remain unverified.

