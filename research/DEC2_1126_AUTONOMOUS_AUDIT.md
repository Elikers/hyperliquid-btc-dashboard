# Autonomous BTC dashboard audit — 2026-12-02 11:26 Manila / 03:26:14 UTC

## Scope and provenance

Re-read `PROJECT_STATE.md`, `DECISIONS.md`, `HANDOFF.md` and `research/VERIFICATION_STATUS.md` before live inspection. Inspected the current main commit, source/workflows, all seven pages of the exact GitHub Actions runs endpoint `/actions/runs?per_page=100`, the latest capture artifacts, all 11 genuine scheduled daily-audit JSON archives, and the original Library Pine v6 source. This report is documentation-only.

Current main at the audit cutoff is [`c58fed7d0f4fd5aa5a845d8419aa274d2959aad0`](https://github.com/Elikers/hyperliquid-btc-dashboard/commit/c58fed7d0f4fd5aa5a845d8419aa274d2959aad0). GitHub commit signature verification is valid. PR [#121](https://github.com/Elikers/hyperliquid-btc-dashboard/pull/121) is merged. Post-merge main CI [#46793414201](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46793414201) passed syntax, offline market-data/parity and no-live-alert checks; its log confirms **319 tests passed**.

## Exact Actions inventory and event provenance

The exact requested API endpoint returned **660 workflow runs** across seven pages (100,100,100,100,100,100,60). Target workflow totals:

| Workflow | Total runs | Genuine main `event=schedule` | Other events |
|---|---:|---:|---|
| Capture BTC research candles | 251 | **246 success / 0 failed / 0 incomplete** | 5 push successes |
| BTC paper research daily audit | 21 | **11 success / 0 failed / 0 incomplete** | 9 push successes, 1 push failure |

Across all workflows there are **15 completed failures**: 8 push and 7 pull_request; zero scheduled failures and zero incomplete runs. The daily-audit push failure is historical run [#44897739711](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897739711); it is not a scheduled failure.

Required reference classification, independently checked from each run object:

- [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259): **BTC paper research daily audit, event=push, success** (Nov 21 smoke). Do not count it as a scheduled daily audit.
- [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838): **Capture BTC research candles, event=schedule, success** (first genuine scheduled capture).

### Historical daily-ledger provenance correction

The nine older scheduled daily reports (#7–#17, excluding run numbers that were push-triggered) reference **216 distinct source capture run IDs**. All 216 were found in the complete Actions inventory and all are main-branch capture runs, but their event mix is **211 schedule + 5 push**. The five push source runs are:

`44895884495`, `44956151280`, `44959978832`, `44966844586`, `46232902907`.

Therefore, reports #7–#17 are historical mixed-event snapshots and their old ledger/coverage must not be called scheduled-only. This is distinct from the daily-audit run event itself. Reports #20 and #21 are strict scheduled-only: #20 has `nonScheduledArtifactsExcluded=true` and 21 source IDs independently found as successful main schedule captures; #21 has the same exclusion flag and 12/12 source IDs independently verified as successful main schedule captures. Neither report is artifact-limit truncated.

## Latest capture #251

[Run #46802113802](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46802113802) is a completed successful main-branch `event=schedule` run on the current main SHA. It started **03:22:42Z**, completed **03:22:57Z**, and froze the common candle snapshot at **03:22:49.605Z**. All **16/16** job steps succeeded. The pre-sampling job log confirms `python -m compileall -q research` and **319 tests passed**.

At the 03:26:14Z cutoff the snapshot was **3.41 minutes old**. The next configured :27Z opportunity had not yet arrived; no #252 was expected yet at this cutoff.

### Capture cadence

The #250→#251 run-start interval is **142.50 minutes**. Across 246 genuine scheduled captures (245 adjacent intervals):

| Statistic | Minutes |
|---|---:|
| Minimum | 38.87 |
| Median | 58.07 |
| P90 | 84.73 |
| P95 | 103.83 |
| Maximum | 150.03 |
| Intervals >15m | **245/245** |
| Intervals >60m | 101 |
| Intervals >90m | 19 |
| Intervals >120m | 7 |

The intended 15-minute observation objective remains unmet. These are observed scheduled run-start gaps, not exact missed-cron-slot attribution. The current cron (`7,12,22,27,37,42,52,57 * * * *`) is eight best-effort GitHub opportunities per hour, not a guaranteed collector service.

### Four #251 capture archives

All four artifacts were downloaded from GitHub, ZIP CRC-tested, and SHA-256 compared against the GitHub artifact metadata. All four passed. Embedded canonical JSON digests for forward, Lab and historical records independently recomputed and matched.

| Artifact | GitHub ID | ZIP bytes | SHA-256 |
|---|---:|---:|---|
| `btc-research-candles-46802113802` | 15567595077 | 152,495 | `088ec414f9383af5aef1a7c5b4b90f3192f831a0239d8a5d5a63d8696bfa7e4c` |
| `btc-liquidity-forward-46802113802` | 15567181039 | 724 | `f4790420f38a22efe150745c411cff25de72a955b28d75dbb9ba65c465635488` |
| `btc-paper-evidence-46802113802` | 15566851469 | 932 | `03a822210d36283aef5e473edf65d297a6432064cb9e452c73e1df4321f2a346` |
| `btc-historical-candles-46802113802` | 15566574644 | 4,760 | `f4fd75a265cd4c76bd99b9001e29bba60c43651559625fc49dbe1a7d4f677d95` |

The raw archive contains eight expected files; all JSON files parse. Raw closed-candle integrity:

| Timeframe | Bars | Duplicate timestamps | Internal gaps | Invalid OHLCV |
|---|---:|---:|---:|---:|
| 15m | 2,600 | 0 | 0 | 0 |
| 30m | 1,300 | 0 | 0 | 0 |
| 1h | 650 | 0 | 0 | 0 |

The series are sorted and consecutive. Independent 15m aggregation matched **1,299 complete 30m groups** and **649 complete 1h groups**, with zero OHLCV mismatches; one bounded-lookback leading partial group per higher timeframe was excluded. These 2,600/1,300/650 bars are historical lookback, not prospective forward sample size.

The historical archive explicitly marks `historicalOnly=true` and `recoveredCandlesAreForwardObservations=false`. The separate Lab record is prospectively observed, but `futureOutcomeKnown=false`, `discordEligible=false`, `automaticTrading=false`, and `profitabilityClaimAllowed=false`.

## Independent original Viprasol Classic Macro-Off reproduction

Re-materialized the original Library Pine v6 source `Pasted text(20261120-173911).txt`: **64,246 bytes**, SHA-256 `00d41c3abfccb3747506185bf0515684b5d8cdaa4b85c4546384914e623f34de`. Source identity is unchanged.

The original Pine defaults `macroFactorOnInput=true`; Classic Macro-Off is an explicit research override (`false`), not a source edit. Original settings remain:

- EMA fast 9 / slow 21; closed-bar crossover required.
- Confluence gate enabled; minimum score input 5, effective **5/7** with Macro-Off.
- BTC-only guard enabled; RSI14 confirmation on 15m.
- Europe 03:00–12:00 and US 08:00–17:00, `America/New_York`; weekend entries blocked.
- ADR filter enabled, 14 completed days, block at 100% of ADR.
- ATR14 stop multiplier 1.5; three targets at 1R/2R/3R; breakeven after TP1.

I independently recalculated EMA9/21, RSI14, MACD, DMI/ADX14, volume SMA20, UTC-day VWAP approximation, 15m confirmation RSI, ATR14 and ADR14 from the downloaded #251 raw candles. Seven-factor scores matched the archived Classic observation exactly:

| Timeframe | Bull | Bear | New EMA9/21 crossover |
|---|---:|---:|---|
| 15m | 1/7 | 6/7 | None |
| 30m | 2/7 | 5/7 | None |
| 1h | 1/7 | 4/7 | None |

No new closed-bar crossover occurred. The snapshot was **22:22:49 New York time**, outside both configured session windows. No hypothetical direction or risk ladder was generated.

| Measure | 15m | 30m | 1h |
|---|---:|---:|---:|
| Independent Wilder ATR14 | 225.821603 | 312.631256 | 485.083207 |
| ATR14 × 1.5 | 338.732404 | 468.946884 | 727.624810 |

ADR14 independently recalculated to **3,115.142857 USDC**. The Dec 2 UTC-day range was **548 USDC**, or **17.5915%** of ADR. These calculations reproduce the repository research implementation, not certified TradingView parity.

Outstanding parity blockers remain: VWAP/session anchoring, lower-timeframe `request.security` RSI merging, DMI/ADX initialization, ATR initialization/warmup, ADR daily-session boundaries, the previously recorded **+0.297805 USDC** screenshot stop discrepancy, and missing authenticated contiguous TradingView 15m/30m/1h exports including zero-signal bars. Do not tune source settings to one screenshot. Macro-On eight-factor remains separate; experimental BTC-only Lab remains separate.

## All 11 genuine scheduled daily paper-audit artifacts

Each of the 11 scheduled `btc-paper-audit-*` archives was downloaded. Every ZIP CRC passed, every SHA-256 matched GitHub metadata, and each archive contains exactly one parseable `daily_forward_audit.json`.

| Daily run | Run ID | Artifact ID | Records | Duplicates | Missing bars 15m/30m/1h | Hypothetical outcomes |
|---:|---:|---:|---:|---:|---|---|
| #7 | 44964265413 | 14729919613 | 19 | 6 | 33/9/0 | none |
| #8 | 45086242420 | 14779148578 | 29 | 7 | 66/20/0 | none |
| #9 | 45294870463 | 14875024558 | 22 | 0 | 70/24/2 | 1 DATA_GAP (15m) |
| #10 | 45515555131 | 14975899439 | 23 | 0 | 71/24/1 | 2 DATA_GAP (15m) |
| #11 | 45726652713 | 15074552333 | 23 | 1 | 71/24/2 | 2 DATA_GAP; 1 OPEN (1h, 2 bars) |
| #12 | 45915791456 | 15161958107 | 23 | 0 | 70/24/1 | none |
| #13 | 46086453006 | 15239147281 | 23 | 0 | 70/24/1 | 1 legacy SL (noncausal; exclude) |
| #15 | 46204558396 | 15287296240 | 27 | 3 | 67/21/0 | none |
| #17 | 46327090734 | 15335563707 | 27 | 3 | 66/20/0 | none |
| #20 | 46543203541 | 15437895611 | 21 | 0 | 74/27/3 | 1 DATA_GAP (1h) |
| #21 | 46783924807 | 15557529030 | 12 | 0 | 79/34/12 | none |

All reports use an illustrative **7 bps one-way cost per side**, applied to entry plus exit notional; it is not measured spread, slippage, funding or execution cost. Every report keeps `originalViprasolVerified=false`, `discordEligible=false`, `automaticTrading=false`, `profitableStrategyVerified=false`, and `profitabilityClaimAllowed=false`. Every timeframe reports `performanceSufficient=false`.

Across overlapping report windows there are eight unique historical candidate events: six DATA_GAP, one legacy OPEN after only two observed bars, and one legacy SL whose exit candle opened **before** the first observation (noncausal; exclude). There are **zero valid resolved causal outcomes**. The two-bar OPEN and zero-trade reports are not profitability evidence.

### Latest daily report #21

[Run #46783924807](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46783924807) is a genuine successful main-branch `event=schedule` execution. It started **01:02:14Z**, completed **01:02:39Z**, about **94m14s after** the configured Dec 1 23:28Z cron time. The job log confirms compileall and **319 tests passed**.

Artifact **15557529030**, `btc-paper-audit-46783924807`, is 2,656 bytes with SHA-256 `1d8675853619898c19d31277687a0b1baccacf73c1bbf76e498405deb7c50d37`; ZIP CRC and SHA checks passed. The report has 12 source records, zero duplicate observations, 12 unique closed bars per timeframe, and all 12 source run IDs independently verified as completed successful main-branch scheduled captures. It states `successfulScheduledRunAllowlistCount=200`, `nonScheduledArtifactsExcluded=true`, and `truncatedAtArtifactLimit=false`.

| Timeframe | Expected 24h bars | Observed | Unobserved | Internal gaps | Coverage |
|---|---:|---:|---:|---:|---:|
| 15m | 96 | 12 | 84 | 79 | 12.5% |
| 30m | 48 | 12 | 36 | 34 | 25.0% |
| 1h | 24 | 12 | 12 | 12 | 50.0% |

Continuous coverage is false on every timeframe. There are zero hypothetical candidates, zero open/closed trades and zero resolved outcomes. The schedule-health section records 12 successful runs against 192 configured opportunities (6.25% run/opportunity ratio), largest observed run gap 150.03m, latest 102.20m, and `exactMissedCronSlotsVerified=false`. The post-rollout pilot is `READY_FOR_MANUAL_EVIDENCE_REVIEW`, with `doesNotClaimImprovedReliability=true`; it is not a cadence-success claim.

Daily audit #22 is scheduled for **2026-12-02 23:28Z** (Dec 3 07:28 Manila), still in the future at this audit cutoff. No missing or failed #22 execution is inferred.

## Source, dashboard, safety and blockers

- Inspected current capture and daily-audit workflow YAML, capture client, seven-factor engine, Classic decision gates, ADR14/ATR14/risk ladder, causal paper ledger, regression tests, and `docs/**` chart. Capture uses public Hyperliquid candleSnapshot only; no credentials or execution endpoint. Daily audit is read-only and checks event provenance before prospective ledger inclusion.
- The original Macro-On eight-factor path, Classic Macro-Off path, and experimental Lab remain separate. The Pine source, source settings, capture/audit workflow YAML, `docs/index.html`, and `docs/app.js` were not changed.
- Pages blobs remain `docs/index.html` `1a12b4ba4811fa44beef7041a2b76fc1c63c054e` and `docs/app.js` `a356480ba9ff88df11e950ce9c06ae407ff57661`. Public market-only chart: https://elikers.github.io/hyperliquid-btc-dashboard/
- Main remains unprotected. `/rulesets` returned an empty list; the branch-protection endpoint returned HTTP 403 `Resource not accessible by integration`. Repository metadata reports admin permission, but this connection cannot inspect/configure branch protection. Owner/admin action is required; no protection setting was changed.
- No new deterministic source/test failure was found. Capture #251, daily audit #21 and main CI each passed 319 tests. No production-code or workflow change was justified.

## Next steps

1. Monitor the next genuine scheduled capture (#252) and keep measuring actual run intervals and closed-bar coverage.
2. Inspect daily audit #22 only after its genuine scheduled completion and artifact upload.
3. Continue independent original Pine parity without changing settings; keep Macro-Off, Macro-On and Lab separate.
4. Manually review the completed redundant-schedule pilot without promoting its status to a reliability claim.
5. Obtain branch protection through an admin-capable GitHub connection.

No paid feeds, secrets, live Discord trading alerts, wallet orders, automatic trading or unverified profitability claims were introduced.
## Post-PR-CI schedule refresh — 2026-12-02 11:32:47 Manila / 03:32:47 UTC

- PR #122's pull_request safety run [#46803301051](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46803301051) completed successfully: syntax, offline market-data/parity, no-live-alert checks and **319 tests passed**. It is a pull_request CI run, not a scheduled collector execution.
- Refreshed the exact latest-100 Actions endpoint after CI completion. Inventory is now **661** runs (the additional entry is PR #122 CI). Latest genuine capture remains #251 / [#46802113802](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46802113802); no #252 was present at 03:32:47Z, after the configured :27Z opportunity had passed. #251's snapshot age was **9.96 minutes**; next configured :37Z opportunity was still in the future. This is an observed no-new-run refresh, not a verified exact missed-slot attribution or a recorded failed workflow. Scheduled workflow totals remain 246/246 captures and 11/11 daily audits successful, with zero scheduled failures/incomplete.
- Daily audit #22 remains not due until 2026-12-02 23:28Z. No daily failure is inferred.
- No production code, workflow, source setting or Pages change was made.


## Post-merge verification — 2026-12-02 11:33:52 Manila / 03:33:52 UTC

- PR #122 merged; final-head PR CI [#46803419628](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46803419628) and post-merge main CI [#46803461931](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46803461931) both passed syntax, offline market-data/parity, no-live-alert checks and **319 tests**.
- Current main is signature-verified at [`44eea028a5463be87fc765aa2919facf6eebb347`](https://github.com/Elikers/hyperliquid-btc-dashboard/commit/44eea028a5463be87fc765aa2919facf6eebb347). The merge changed only the three research docs and the audit report.
- Exact seven-page Actions inventory is now 665 runs. Genuine main scheduled capture remains 246/246 success; scheduled daily audit remains 11/11 success; zero scheduled failures/incomplete. The five new inventory entries are four pull_request CI runs and one main push CI run. All 15 historical failures remain non-scheduled (8 push, 7 pull_request).
- Latest capture remains #251; no #252 was visible at 03:33:52Z after the :27Z opportunity. Snapshot age 11.04m; next :37Z opportunity still future. This is not exact missed-slot attribution or a failed scheduled run. Daily #22 remains not due until 23:28Z.
- No production source, workflow, Pine settings or Pages files changed.
