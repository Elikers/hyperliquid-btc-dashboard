# December 11, 2026 — 08:00 Manila capture #419 audit

# December 11, 2026 — 08:00 Manila live QA checkpoint

Verified production main: `759bf4d563b9e8b079cff65b416ad4d3a75213e1` (last main commit 2026-12-07 19:32:02 UTC). The four required project documents were read from main before this audit. This update is on the existing documentation-only PR #205 branch; production main and GitHub Pages remain unchanged.

## Complete Actions inventory

Fetched all 13 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`. GitHub reported **1,269 total**, all **1,269 unique** runs inspected. Events: **488 schedule, 472 pull_request, 307 push, 2 workflow_dispatch**. Outcomes after capture #419 completed: **1,254 success, 15 failure**. All 15 failures are non-scheduled: **7 pull_request, 8 push, 0 schedule**. Historical failure families: seven PR-triggered research-safety checks; three push-triggered research-safety checks; two push-triggered historical backtests; one push-triggered daily audit; two push-triggered Pages deployments. Representative causes remain the PR boundary-window unit-test failure, missing `Counter` import, stray literal backslash CLI argument, and push daily-audit HTTP 401. These do not represent scheduled collector failures.

There are **413 successful main/event=schedule** `Capture BTC research candles` runs, #2–#419. Across **412 consecutive intervals**, minimum **38.05m**, median **60.36m**, maximum **164.67m**; **412/412** exceed 15 minutes and **212** exceed 60 minutes. Latest #418→#419 is **64.68m**. The 15-minute target remains unmet despite zero scheduled execution failures. November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is a **push** smoke and is excluded; [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) is the first genuine scheduled capture.

## Capture #419 — actual artifact verification

[Run #419 / 48677551770](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48677551770) completed successfully on **main**, **event=schedule**, SHA above. Created 2026-12-10 23:59:58 UTC / December 11 07:59:58 Manila; completed 08:00:17 Manila. All 16 substantive job steps passed, including compile/unit tests, public candle collection, seven-factor evaluation, compact evidence generation, historical archive and uploads.

Downloaded all four actual capture ZIPs. ZIP CRC, JSON parsing, exact byte size and computed SHA-256 all passed against GitHub artifact metadata:

- Raw candles artifact **16469533545**, **154,119 B**, SHA-256 `f3477f8f5209b15c008ce15f05bc2f0cfe908f53c3b3d117d54f5b8d6eb42b1e`.
- Historical-only artifact **16470610845**, **4,828 B**, SHA-256 `286a3b1b932c2eb1ce2539fa0861af04cbadfe9b69ba08ecb83665486db94dca`.
- Liquidity Lab artifact **16469538566**, **710 B**, SHA-256 `04abb6e1ef14e5346397ba7722323166bc1e1289f9fa28e063443629895dea1b`.
- Compact forward evidence artifact **16469253886**, **898 B**, SHA-256 `dc155366dcf9021f23f8a69e02542030eede1e232b92cdcde742a3dffd68dcd2`.

Raw closed candle counts are 15m/30m/1h **2,600/1,300/650**. Each has unique ordered timestamps, zero interval gaps, and zero invalid OHLCV/negative volume. Historical-only archive contains **96/48/24** bars and explicitly sets `historicalOnly=true` and `recoveredCandlesAreForwardObservations=false`; it is not prospective evidence.

Compact Classic Macro-Off evidence: all three timeframes closed through 2026-12-10 23:59:59 UTC; bull/bear **0/6** on each timeframe; no new EMA9/21 crossover; no hypothetical direction or risk ladder. ADR14 **3,982.50 USDC**, utilization **94.4382%**. Reasons include outside EU/US session and no new EMA cross. Original Pine parity remains false.

## Scheduled daily paper audit

The complete Actions inventory contains **19 successful main/event=schedule** daily audits, #7–#29. No scheduled daily-audit failure appears. **Daily #30 is absent** from the complete run inventory at the 08:00 Manila cutoff, although its configured cron `28 23 * * *` UTC corresponds to 07:28 Manila. Treat this as an absent/late scheduled execution, **not a failed run**; there is no corresponding failed Actions execution. Follow-up should verify whether it appears later.

Downloaded and revalidated actual daily #29 `btc-paper-audit-48440157938` (artifact **16351732326**, **2,801 B**); CRC and JSON parsing passed, SHA-256 matched metadata: `29f860b73dc98a538117e16b64ed441d647f9727ceb2ab1d4925df4a581b0924`.

JSON reports **17 read records**, **0 duplicate observations**, empty trades array, and **0 hypothetical candidates / 0 open / 0 closed / 0 resolved trades**. Explicit 24h closed coverage: 15m **17/96** (79 missing; 17.71%), 30m **17/48** (31 missing; 35.42%), 1h **16/24** (8 missing; 66.67%). Ledger-specific missing counters are **77/30/7** due to distinct inclusion boundaries; retain both representations. Fee hypothesis is **7 bps one-way per side**, not measured execution. `performanceSufficient`, `profitableStrategyVerified`, `profitabilityClaimAllowed`, original-parity, Discord and automatic-trading flags are false. Zero trades and sparse coverage are not profitability evidence. The audit reports 17 observed scheduled runs against 192 configured opportunities and a maximum run-creation gap of 127.12 minutes; exact missed cron slots are unverified.

## Source and safety

Re-read the active capture and daily workflow definitions and inspected `research/classic_macro_off.py`, `research/classic_decision.py`, `research/forward_observation.py`, `research/capture_public_btc.py`, `research/evaluate_public_snapshot.py` and forward-observation tests. Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC; daily cron remains `28 23 * * *` UTC. The current capture passed its full research compile/test job. No reproducible production source/test defect was established; no production source, cron, Pages, strategy settings, secrets, Discord, wallet or trading permissions changed.

Classic Macro-Off remains EMA9/21, seven factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor/NQ1! provenance gating and experimental BTC Lab remain separate. Remaining parity work: VWAP/session anchoring, HTF RSI bar merge, DMI/ADX initialization, ATR warmup and independent original Pine reference comparisons. Original Viprasol parity and profitability remain unverified.


Detailed artifact metadata and provenance are recorded above. Actual ZIPs were downloaded to the audit runtime; all five archives (four capture #419 artifacts plus daily #29) passed CRC and SHA-256 checks. No artifact binary is committed to the repository.
