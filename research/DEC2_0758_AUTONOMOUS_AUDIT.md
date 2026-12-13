# Dec 2 07:58 Manila — Autonomous BTC research audit

**Cutoff:** 2026-12-02 07:58:25 Asia/Manila / 2026-12-01 23:58:25 UTC  
**Repository:** [Elikers/hyperliquid-btc-dashboard](https://github.com/Elikers/hyperliquid-btc-dashboard)  
**Main:** [f42d740ff03fbe081fb00143135785cfbe5a655d](https://github.com/Elikers/hyperliquid-btc-dashboard/commit/f42d740ff03fbe081fb00143135785cfbe5a655d) — valid commit signature  
**Scope:** research-only audit; no production source/workflow/Pages/Pine setting changes.

## 1. Required documents and current source

Read current-main PROJECT_STATE.md, DECISIONS.md, HANDOFF.md, and research/VERIFICATION_STATUS.md before inspecting the live Actions inventory, workflow YAML, source and artifacts.

Current-main source checks:
- .github/workflows/btc-forward-capture.yml: eight best-effort cron opportunities/hour at :07,:12,:22,:27,:37,:42,:52,:57; 5-minute job timeout; 16 steps; tests before public candle sampling.
- .github/workflows/btc-paper-audit.yml: daily cron 28 23 * * *; 25-minute timeout; read-only GitHub artifact collection; no exchange API or trading action.
- research/capture_public_btc.py: frozen common capture timestamp, closed-only Hyperliquid public candleSnapshot data, candle integrity checks.
- research/classic_macro_off.py, research/factors.py, research/classic_decision.py, research/adr_gate.py, research/risk_ladder.py: independent research reproduction with explicit unverified parity flags.
- research/collect_forward_artifacts.py: successful main-branch scheduled run allowlist; non-scheduled artifacts excluded; causal-entry and digest validation.
- docs/index.html and docs/app.js: unchanged read-only public chart.

## 2. Actions inventory

The exact seven-page /actions/runs?per_page=100 inventory contained **649 runs**.

| Workflow | Genuine main event=schedule successes | Failed | Incomplete |
|---|---:|---:|---:|
| Capture BTC research candles | 244 | 0 | 0 |
| BTC paper research daily audit | 10 | 0 | 0 |

All 15 historical failed executions were non-scheduled: 8 push and 7 pull_request. There were no incomplete executions in the inventory.

Historical reference classification:
- [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a November 21 **push** smoke, not scheduled evidence.
- [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture.

The earlier PR-only fixture failure [#46536798032](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46536798032) remains historical and was corrected by merged PR #90. Current main CI [#46765223689](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46765223689) completed syntax, offline market-data/parity tests, no-live-alert checks and **319 tests** successfully.

## 3. Capture #249

[Genuine scheduled run #249](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46768405789)
- Event: schedule; branch: main; SHA: current main.
- Started 23:18:00Z; completed 23:18:22Z.
- Snapshot: 23:18:14.931Z.
- Capture job: 16/16 steps successful.
- Snapshot age at cutoff: 40.17 minutes.
- No #250 existed at cutoff; the 23:57Z cron opportunity had passed.
- #248→#249 run-start interval: 103.83 minutes.

### Scheduled interval distribution

Across 243 adjacent successful scheduled-capture run intervals:
- Minimum 38.87m; median 57.90m.
- P90 84.45m; P95 95.90m; maximum 150.03m.
- 243/243 intervals exceeded 15m; 99 exceeded 60m.

These are observed run-start intervals, not exact missed-cron-slot counts. GitHub schedule delivery is best-effort. The 15-minute objective is not met.

### Four archive integrity checks

| Archive | Artifact ID | Bytes | SHA-256 |
|---|---:|---:|---|
| Raw BTC candles | 15551670947 | 152,486 | 2f474e82a2fadb189d0f1199f70aea99f3f0c35c1e1e74773ff2f1075d9428ae |
| Liquidity Lab | 15551561109 | 722 | 59340678305ad8c7c80d7b081951e06393ea5335204eb70daedaaca46c3e7d89 |
| Historical-only | 15549104769 | 4,766 | 409e507a708e737957d81ce4c64b07c3316743cd22de47da0eb06639175b128f |
| Classic forward evidence | 15548809998 | 930 | 7841590952527c4bded30bc5eb33487e1f8f6b06bea18b6ba6f7d49923f9ffb0 |

All four ZIP CRC checks passed and downloaded archive SHA-256 values matched GitHub artifact metadata. Embedded canonical JSON digests also matched independently:
- Forward record: 484414e3a2d2dfcb5a8e199ae864fba6c151abf0f14b83ea5c5269b26c94e218.
- Lab record: 8d1836627186540b7fd2afef1ca99a9896d6ff44b8a2430f171f52ff2381616f.
- Historical archive: 2ec02d552f468fba40adc09fe07929edfd9a07f4cb8128b9b633a2b877fd0683.

### Candle quality

| Timeframe | Historical bars | Duplicates | Internal gaps | Invalid OHLCV |
|---|---:|---:|---:|---:|
| 15m | 2,600 | 0 | 0 | 0 |
| 30m | 1,300 | 0 | 0 | 0 |
| 1h | 650 | 0 | 0 | 0 |

Independent 15m aggregation reproduced 1,299 complete 30m groups and 649 complete 1h groups with zero OHLCV mismatches. One partial/non-overlapping boundary group per higher timeframe was excluded. These historical lookback bars are not forward sample size.

## 4. Independent Classic Macro-Off reproduction

Original Library source:
- Pasted text(20261120-173911).txt
- 64,246 bytes.
- SHA-256: 00d41c3abfccb3747506185bf0515684b5d8cdaa4b85c4546384914e623f34de.

Source-supported settings preserved: EMA9/21, bar-close confirmation, minimum confluence 5, Macro-Off explicit override to seven factors, BTC-only, Europe/US sessions, weekend block, ADR14 exhaustion at 100%, ATR14×1.5, 1R/2R/3R and breakeven after TP1. The Pine default macro input is ON; Classic Macro-Off is an explicit configuration. Macro-On eight-factor and BTC-only Lab remain separate.

Independent calculation from #249 closed candles:

| Timeframe | Bull factors | Bear factors | EMA9/21 new cross |
|---|---:|---:|---|
| 15m | 0/7 | 7/7 | None |
| 30m | 0/7 | 6/7 | None |
| 1h | 1/7 | 4/7 | None |

No new crossover occurred, so there is no hypothetical entry or risk ladder. The snapshot is 18:18 New York time, outside the source's 03:00–12:00 Europe and 08:00–17:00 US windows. The decision is blocked by both off-hours and no new EMA cross.

- ADR14: 3,106.357143 USDC; current UTC-day range usage 72.3355%.
- ATR14: 229.516248 / 334.507802 / 520.336839 (15m/30m/1h).
- ATR×1.5: 344.274372 / 501.761703 / 780.505259.

The factors/EMA and ADR/ATR calculations reproduce the repository's independent research implementation. This is not certified TradingView parity. Outstanding parity blockers: TradingView VWAP anchor, lower-timeframe request.security merge, DMI/ADX and ATR initialization, ADR session boundaries and authenticated contiguous TradingView exports including zero-signal bars.

## 5. Daily paper audit and artifact provenance

All 10 genuine scheduled daily audit runs had one btc-paper-audit archive containing exactly one daily_forward_audit.json. All 10 ZIP CRC checks and SHA-256 comparisons against GitHub metadata passed.

| Scheduled report | Run ID | Artifact ID | Records | Duplicates | Missing bars 15m/30m/1h |
|---:|---:|---:|---:|---:|---|
| #7 | 44964265413 | 14729919613 | 19 | 6 | 33/9/0 |
| #8 | 45086242420 | 14779148578 | 29 | 7 | 66/20/0 |
| #9 | 45294870463 | 14875024558 | 22 | 0 | 70/24/2 |
| #10 | 45515555131 | 14975899439 | 23 | 0 | 71/24/1 |
| #11 | 45726652713 | 15074552333 | 23 | 1 | 71/24/2 |
| #12 | 45915791456 | 15161958107 | 23 | 0 | 70/24/1 |
| #13 | 46086453006 | 15239147281 | 23 | 0 | 70/24/1 |
| #15 | 46204558396 | 15287296240 | 27 | 3 | 67/21/0 |
| #17 | 46327090734 | 15335563707 | 27 | 3 | 66/20/0 |
| #20 | 46543203541 | 15437895611 | 21 | 0 | 74/27/3 |

Reports #7–#17 are historical mixed-event ledger snapshots: their source capture IDs included five push captures among 216 distinct IDs. Do not present their general ledger/coverage as scheduled-only. PR #90 corrected the collector's scheduled-only allowlist and capture timestamp validation. Report #20 is the first available strict scheduled-only report, with allowlist count 200 and nonScheduledArtifactsExcluded=true.

Report #20:
- 21 source records; zero duplicate observations.
- Internal missing ledger bars: 74/27/3 (15m/30m/1h).
- Strict 24h coverage: 20/96, 20/48, 20/24.
- Total unobserved closed bars: 76/28/4.
- One causal 1h SHORT: entry 59,668; stop 60,437.852989; targets 58,898.147011 / 58,128.294021 / 57,358.441032; one forward bar; DATA_GAP; no exit.

Across overlapping historical snapshots (not independent samples), eight unique candidate events classify as six DATA_GAP, one legacy OPEN after only two bars, and one legacy SL excluded as noncausal. There are zero valid resolved causal outcomes. The 7 bps one-way-per-side fee assumption is illustrative, not measured execution.

### Missing daily execution #21

The workflow's daily schedule is 28 23 * * * UTC. Daily audit #21 was due at **2026-12-01 23:28Z**. At the **23:58:25Z** cutoff:
- No #21 event=schedule run existed.
- No #21 btc-paper-audit JSON artifact existed.
- This is an overdue/missing scheduled trigger, not a recorded failed run; it is not counted in scheduled failure totals.
- Report #20's 24-hour window ended at 00:12:12Z on Dec 1, so the daily audit is stale until #21 arrives.

The next scheduled capture may be delayed; do not invent an artifact or substitute a push/manual run.

## 6. Safety, Pages and blockers

All current capture and daily report flags remain:
- originalViprasolVerified=false
- discordEligible=false
- automaticTrading=false
- profitableStrategyVerified=false
- profitabilityClaimAllowed=false

The 7 bps fee is only a hypothesis. Neither zero trades nor a two-bar OPEN is evidence of profitability.

Main branch remains unprotected (protected=false); the connected integration receives HTTP 403 when reading branch protection. Owner/admin configuration of required checks, reviews and force-push protection remains required.

Pages chart files remain unchanged:
- docs/index.html: blob SHA 1a12b4ba4811fa44beef7041a2b76fc1c63c054e.
- docs/app.js: blob SHA a356480ba9ff88df11e950ce9c06ae407ff57661.

## 7. Disposition

No production-code or workflow test defect was found in this audit; current main CI passed 319 tests and capture #249 passed all 16 steps. No source or workflow repair was justified. The only repository write is this documentation update. Continue monitoring #250 and the overdue daily #21, then continue original Pine parity with authenticated TradingView reference exports. Preserve Classic Macro-Off, Macro-On eight-factor, Lab, original source settings, and the working read-only Pages chart.

No paid feeds, secrets, live Discord trading alerts, wallet orders, automatic trading or profitability claims were introduced.
