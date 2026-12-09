# December 9, 2026 — 09:44 Manila autonomous Actions and artifact audit

Production main: `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. Audit cutoff: 2026-12-09 09:44:47 Manila / 01:44:47 UTC. This is a documentation-only evidence update on PR #203; production source, workflow schedules, Pages and strategy settings are unchanged.

## Required documents and repository state

Read `PROJECT_STATE.md`, `DECISIONS.md`, `HANDOFF.md` and `research/VERIFICATION_STATUS.md` from main before source/workflow inspection. Main's project-state and handoff documents still reflected the 08:59/#388/#28 audit. PR #203 branch already contained that prior refresh. Latest exact-head CI for PR #203's prior head `99c5a2d0a7bed3684206bd16ae4f129db17ed912` passed: [run #48201291887](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48201291887). This new documentation commit will require its own CI result.

## Ten-page Actions API inventory

Fetched all 10 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`. GitHub reports **1,146 total**; **1,000 unique newest runs** were inspected, leaving **146 outside the returned window**. Event counts: **435 schedule, 362 pull_request, 203 push**. Conclusions: **998 success, 2 failure**. The two observed failures are non-scheduled: PR research-safety #46536798032 and push historical-backtest #46147683092. No scheduled failure appears in this returned window.

The two known historical failures were inspected in job logs:
- PR #46536798032: one of 318 offline tests failed, `test_excludes_capture_timestamp_outside_24h_window`; expected artifactCount 0, got 1. It was a PR-branch run, not main schedule evidence. Subsequent main scheduled capture and daily audit test gates pass.
- Push #46147683092: all 315 unit tests passed; historical backtest then failed with `NameError: Counter is not defined`. Current main `research/backtest_real_btc_snapshot.py` imports `Counter` from `collections`, confirming the scoped correction is present.

Historical provenance remains explicit: [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a successful **push** smoke on November 21, not scheduled evidence; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine **schedule** capture. Push and pull_request executions are excluded from scheduled success counts.

## Scheduled capture cadence

The returned inventory contains **366 successful main/event=schedule** `Capture BTC research candles` executions, #20–#388; the first-ever scheduled reference #44897289838 predates this 1,000-run window. Across **365 intervals**: minimum **38.05m**, median **59.88m**, P90 **100.32m**, P95 **125.72m**, maximum **164.67m**; **365/365 exceed 15 minutes**, and **181 exceed 60 minutes**. Latest #387→#388 was **58m53s**. Capture #388 [run 48197617095](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48197617095) was created 2026-12-09 00:37:03 UTC / 08:37:03 Manila. At cutoff it was **67m44s old**; no #389 appeared in the returned inventory. The 15-minute objective remains unmet. GitHub cron is best-effort, not a 15-minute service guarantee.

Current main capture workflow retains `7,12,22,27,37,42,52,57 * * * *` UTC. Current daily audit workflow schedules at `28 23 * * *` UTC. No scheduler change was made.

## Capture #388 — actual artifact integrity

Run #388 is a completed main/event=schedule success; all capture job steps, including compilation and research unit tests, passed. Downloaded and independently checked four actual capture ZIP archives plus the historical-only archive. All five passed ZIP CRC, JSON parsing and SHA-256 comparison with GitHub artifact metadata:

| Artifact | Bytes | SHA-256 |
|---|---:|---|
| Raw capture | 154,256 | `b701f0ab504e2f8e342f17637b7db93f0760ea5171228fe7a3ad0db296c268e6` |
| Historical-only | 4,724 | `c8cddaf79f4bfe00db25f054493227db31ce170f97e1d5f525f1095109471821` |
| Liquidity Lab | 715 | `478bf407bd3739eca5682da0d7fa2f8ac8b14b8d7e91a0b1f798e7c30e3bae0e` |
| Classic compact evidence | 948 | `b0d317e2f9a68a73f0d625edf659ddefb55b9dca25d4855c526f6008818038dc` |

Raw closed candles: 15m/30m/1h **2,600/1,300/650**, all ordered, unique, with zero interval gaps and zero invalid OHLCV. Independent 15m reconstruction: **1,300 complete 30m groups**, **649 complete + one partial 1h boundary**, zero OHLCV mismatches. Historical-only recovered candles are explicitly not forward observations.

The distinct Classic Macro-Off evidence object reports bull/bear scores: 15m **4/1**, 30m **5/0**, 1h **4/1**, with 7-factor denominator and 5/7 threshold. No new EMA crossover; no candidate or risk ladder. ADR14 is 3,916.14 USDC on 15m/30m and 3,948.29 USDC on 1h. The separate Macro-On eight-factor path remains provenance-blocked for NQ1!; BTC-only Lab remains isolated.

## Scheduled daily paper audits — all 17 actual archives

The current inventory contains **17 successful main/event=schedule** daily audits, run numbers #8–#28 (run-number gaps are not silently counted as schedule successes). All 17 actual `btc-paper-audit-*` ZIPs were downloaded. Every ZIP passed CRC, its JSON parsed, and its computed SHA-256 matched GitHub artifact metadata.

Across these overlapping rolling-24h snapshots, the aggregate is **366 read records** and **19 duplicate observations**. Mean unique observations per audit: **21.5 (15m), 21.5 (30m), 20.5 (1h)**. Mean missing bars per snapshot: **70.6, 25.1, 3.2** respectively. These are repeated rolling-window snapshots, not independent samples; do not sum them as unique candles or unique trades.

Across the 17 snapshot trade arrays there are **12 trade-record appearances**: 9 DATA_GAP, 2 SL and 1 OPEN. These appearances may repeat the same candidate in adjacent daily snapshots and are not a count of 12 distinct trades. Every audit retains the illustrative **7 bps one-way per side** cost hypothesis; it is not measured execution cost. All 17 archives keep original-source verification, profitable-strategy verification, profitability-claim permission, Discord eligibility and automatic trading false.

Latest actual scheduled audit #28 [run 48195253198](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48195253198), created 2026-12-09 00:21:19 UTC / 08:21:19 Manila:
- 22 read records, 0 duplicate observations.
- 24h coverage: 15m **22/96** (74 missing, 22.92%); 30m **22/48** (26 missing, 45.83%); 1h **22/24** (2 missing, 91.67%). Ledger-specific missing counts are 69/24/1 because ledger and coverage windows differ.
- Two hypothetical candidates: 15m LONG remains DATA_GAP after one forward bar; 1h SHORT resolved at stop after two forward bars, gross **-1R**, illustrative net **-1.0732R**.
- One resolved, one unresolved; no verified profitable result. The fee-adjusted figure is hypothetical under the 7 bps-per-side assumption.

Daily #27 [run 47951893541](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47951893541) had 20 read records, one duplicate and two unresolved DATA_GAP candidates. Earlier snapshots include additional stop and gap outcomes; adjacent snapshots overlap.

## Classic Macro-Off parity and safety

Inspected current `classic_macro_off.py`, `classic_decision.py`, `pine_parity_gate.py`, capture workflow and daily audit workflow. Classic Macro-Off remains EMA9/21 crossover, seven factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and experimental BTC-only Lab remain separate. Current source still explicitly marks original Viprasol verification false; parity blockers include VWAP/session anchoring, HTF RSI/security merge, DMI/ADX initialization, ATR warmup and independent original Pine reference authentication.

No deterministic current-main defect requiring another source repair was established: the missing Counter import is present, and current scheduled compile/test gates pass. No production code, workflows, cron, Pages, source settings, secrets, paid feeds, Discord alerts, wallet orders or trading permissions changed. No profitability claim is supported.
