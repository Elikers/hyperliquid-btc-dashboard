# Autonomous BTC dashboard audit — December 3, 2026 03:11 Manila

## Scope and source state

Read `PROJECT_STATE.md`, `DECISIONS.md`, `HANDOFF.md` and `research/VERIFICATION_STATUS.md` before inspecting current main, source and Actions. Current main is signature-verified `c96cfb14205d267a6142c5f048857f3591d2395f`. Capture #258 was produced from this exact commit.

Stable constraints from DECISIONS: keep Pages working; preserve original Viprasol source/settings; keep Macro-Off, Macro-On and BTC-only Lab separate; use scheduled-only prospective evidence; no paid feeds, secrets, live Discord, wallet execution or automatic trading; no profitability claim without independent parity and adequate net-forward evidence.

## Actions inventory and event classification

Fetched `https://api.github.com/repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100` and all populated pages (713 runs total):

| Event | Runs |
|---|---:|
| schedule | 296 |
| push | 254 |
| pull_request | 161 |
| workflow_dispatch | 2 |
| **Total** | **713** |

Fifteen historical failures are non-scheduled only: 8 push and 7 pull_request. No scheduled failures appear in the inventory.

| Workflow | Successful main schedule | Other |
|---|---:|---|
| Capture BTC research candles | 253 | 5 successful push |
| BTC paper research daily audit | 11 | 9 successful push, 1 failed push |

- [Daily push smoke #44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a push, not schedule. Its artifact was re-downloaded and SHA/CRC checked; two source records are #44897289838 (schedule) and #44895884495 (push), with no trades.
- [First scheduled capture #44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture.
- The daily workflow's failed run #44897739711 is a push failure, not a scheduled failure.

## Capture #258

[GitHub Actions #46943561158](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46943561158) is main/event=schedule, run number 258, created 2026-12-02 18:44:45 UTC and completed 18:45:09 UTC. It uses main SHA `c96cfb14205d267a6142c5f048857f3591d2395f`. The capture job's 16 steps all succeeded. The job log explicitly reports `Ran 319 tests in 0.384s`.

At 19:11:19 UTC, #258 completed 26m10s earlier; #259 is not yet present. The next configured cron opportunity is 19:12 UTC. Do not infer exact missed slots.

### Actual cadence

Across 252 adjacent successful main/event=schedule capture intervals:

| Metric | Minutes |
|---|---:|
| Minimum | 38.87 |
| Median | 58.758 |
| P90 (nearest rank) | 90.15 |
| P95 (nearest rank) | 119.067 |
| Maximum | 150.033 |
| Above 15 minutes | 252/252 |
| Above 60 minutes | 108 |
| Above 90 minutes | 26 |
| Above 120 minutes | 12 |

#257→#258 was 110.967 minutes. Eight configured cron opportunities/hour are best-effort, not a guaranteed 15-minute collection service. Zero scheduled failures does not mean the expected schedule opportunities were observed.

### Artifact integrity

All four #258 archives were downloaded. ZIP CRC and SHA-256 exactly match GitHub artifact metadata:

| Artifact | ID | Bytes | SHA-256 |
|---|---:|---:|---|
| Raw candles/snapshots | 15640765204 | 152,164 | `81b4ae9a67c9dc49c201e689a8f3bf97b21545608b8a1730c90112b102454f23` |
| Compact Classic evidence | 15640496883 | 892 | `706415207c9aa9d0b9d6815f8cb9988e7e0c6e0e0c2d6802d07dede9d74b12f7` |
| Historical-only archive | 15640352875 | 4,684 | `e08dbdfe16ab7058ad72d05baafd0d9214118e80183b472fbbc95a18fe2cbab2` |
| Liquidity Lab | 15640337971 | 715 | `f08a444c6bf378cd1707c668fcb17531957c95a10c4b988b08a9ae54da1d25ed` |

All embedded forward, Lab and historical archive SHA-256 fields independently recompute.

Raw closed-candle checks:

| Timeframe | Bars | Duplicate timestamps | Internal gaps | Invalid OHLCV |
|---|---:|---:|---:|---:|
| 15m | 2,600 | 0 | 0 | 0 |
| 30m | 1,300 | 0 | 0 | 0 |
| 1h | 650 | 0 | 0 | 0 |

Independent 15m aggregation matched all 1,300 complete 30m groups and 649 complete 1h groups with zero OHLCV or trade-count mismatches. One leading 1h group is partial due to the bounded lookback. The historical-only 96/48/24 candles are excluded from prospective evidence.

## Daily paper audit

All eleven scheduled `btc-paper-audit-*` JSON artifacts (#7–#13, #15, #17, #20, #21) were re-downloaded. All 11 ZIP CRC checks and SHA-256 comparisons passed; each contains one `daily_forward_audit.json`.

| Report | Records | Duplicates | Internal missing 15m/30m/1h |
|---:|---:|---:|---|
| #7 | 19 | 6 | 33/9/0 |
| #8 | 29 | 7 | 66/20/0 |
| #9 | 22 | 0 | 70/24/2 |
| #10 | 23 | 0 | 71/24/1 |
| #11 | 23 | 1 | 71/24/2 |
| #12 | 23 | 0 | 70/24/1 |
| #13 | 23 | 0 | 70/24/1 |
| #15 | 27 | 3 | 67/21/0 |
| #17 | 27 | 3 | 66/20/0 |
| #20 | 21 | 0 | 74/27/3 |
| #21 | 12 | 0 | 79/34/12 |

All 249 unique source run IDs in these archives were checked against the current Actions inventory: 244 successful main-branch scheduled captures and 5 successful main-branch push captures. The five push IDs are `44895884495`, `44956151280`, `44959978832`, `44966844586` and `46232902907`; they are excluded from strict scheduled prospective counts.

Latest report #21 [run #46783924807](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/46783924807):
- Expected/observed closed bars: 15m 96/12, 30m 48/12, 1h 24/12.
- Total unobserved: 84/36/12; coverage 12.5%/25%/50%.
- Zero candidates, open trades, closed trades or resolved outcomes.
- Daily #22 is scheduled at 2026-12-02 23:28 UTC (2026-12-03 07:28 Manila), so it is not due at this audit cutoff.

Across rolling reports:
- Six DATA_GAP candidates.
- One legacy OPEN after two forward bars.
- One legacy SL without causal-entry metadata; exclude it from causal performance.
- One causal 1h SHORT with one forward bar before DATA_GAP.
- Zero valid resolved causal outcomes.

The 7 bps one-way-per-side fee assumption is illustrative and applied to entry plus exit notional. It is not measured spread, slippage or funding. All original-source, Discord, automatic-trading, profitable-strategy and profitability-claim flags remain false. Sparse observations, a two-bar OPEN or zero trades are not evidence of profitability.

## Independent Classic Macro-Off reproduction

Inspected current `classic_macro_off.py`, `classic_decision.py`, `factors.py`, `adr_gate.py`, `risk_ladder.py`, forward observation/ledger code and both target workflows. Reimplemented the seven factor calculations independently from #258 raw candles; the resulting values match the compact forward artifact.

| Timeframe | Bull | Bear | New EMA9/21 crossover |
|---|---:|---:|---|
| 15m | 0/7 | 5/7 | none |
| 30m | 0/7 | 5/7 | none |
| 1h | 0/7 | 6/7 | none |

- ADR14: 3,115.142857 USDC.
- Current UTC-day range usage: 49.307530%.
- ATR14×1.5: 360.473729 / 504.647385 / 708.595328 USDC (15m/30m/1h).
- No new crossover; no hypothetical entry or 1R/2R/3R ladder.

Preserve the source-supported Macro-Off setting `macroFactorOnInput=false`: EMA9/21 closed-bar crossover, seven factors/minimum 5/7, ADR14, ATR14×1.5, 1R/2R/3R and breakeven after TP1. Macro-On eight-factor remains separate and blocked by unverified NQ1! provenance. BTC-only Lab remains separate and experimental. This is a formula reproduction, not certified TradingView parity; VWAP anchoring, request.security merge, indicator initialization and ADR session parity remain unverified.

## Failure and safety disposition

Historical failures remain non-scheduled:
- #46536798032: timestamp-window regression; current timestamp filter and regression test pass.
- #46147683092: old missing `Counter` import in historical backtest; current import/test fixed, but dedicated workflow has not been rerun end-to-end.
- #44963599180: old doubled shell continuation; current workflow corrected, full workflow not rerun after correction.
- #44897739711: old artifact-storage redirect HTTP 401; current safe redirect handler strips bearer token on approved HTTPS cross-host redirects.

No new current source/test failure was found. Capture #258's pre-sampling 319-test suite passed. No production code change was justified.

Pages assets are unchanged: `docs/index.html` blob `1a12b4ba4811fa44beef7041a2b76fc1c63c054e`, `docs/app.js` blob `a356480ba9ff88df11e950ce9c06ae407ff57661`. Rulesets are empty; branch-protection GET remains HTTP 403 through the connected integration, and main is unprotected. Administrator-capable access is required.

No paid feeds, secrets, live Discord alerts, wallet orders, automatic trading or profitability claims were introduced.
