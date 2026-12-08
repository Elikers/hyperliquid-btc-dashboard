# December 8, 2026 — 17:26 Manila autonomous QA refresh

Main commit: `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. GitHub Actions inventory: 1,101 total; newest 1,000 inspected across ten pages. Event counts in returned window: 421 schedule, 351 pull_request, 228 push. Outcomes: 992 success, 8 failure; all eight failures are non-scheduled (6 pull_request, 2 push, 0 schedule).

## Scheduled capture cadence

354 successful `Capture BTC research candles` runs on main/event=schedule in the returned 1,000-run window, latest #373 [run 48027343059](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48027343059), created 2026-12-08 09:14:21 UTC / 17:14:21 Manila. All 16 steps passed, including compileall, research unit tests, closed-candle collection, Macro-Off evaluation and four artifact uploads.

353 consecutive intervals: min 38.05m, median 59.87m, max 164.67m; 353/353 exceed 15m and 174 exceed 60m. Latest #372→#373 interval 67m43s. GitHub cron remains best-effort; 15-minute target is not met.

Historical provenance: #44898036259 (2026-11-21) is a push-triggered daily-audit smoke, not a scheduled success; #44897289838 is the first genuine scheduled capture. Push and pull_request events are excluded from scheduled capture counts.

## Capture #373 artifact verification

Downloaded all four actual ZIP archives. All ZIP CRC tests passed, JSON parsed, and independently computed SHA-256 matched GitHub artifact metadata:

- Raw `btc-research-candles-48027343059`, artifact 16152935961, 154,185 bytes, SHA-256 `ea5affa3d0efbce63135037745806cced7c2be8a4acf81918a75075b750196e1`.
- Historical-only `btc-historical-candles-48027343059`, artifact 16152656202, 4,786 bytes, SHA-256 `ae5877d7a986775ee5ad0a810d241c825f3a5666e23ceb848774145677a93fdd`.
- Lab `btc-liquidity-forward-48027343059`, artifact 16152277102, 708 bytes, SHA-256 `063c6e8000ce2ae9691074de43262a924ebe4723c06a9bf522ee46dfd288e403`.
- Compact evidence `btc-paper-evidence-48027343059`, artifact 16153236004, 889 bytes, SHA-256 `be51ead93c24fc09b89a3c51a8ca8456a63b400213abdb9ed2434d85649d2485`.

Closed candle counts: 15m/30m/1h = 2,600/1,300/650; duplicate timestamps 0, interval gaps 0, invalid OHLCV/negative volume 0. Capture #373 Classic Macro-Off evidence: 15m bull 6/7 no crossover; 30m bull 5/7 no crossover; 1h bull 4/7, bear 1/7, no crossover. ADR14 3,948.2857 USDC; utilization 36.0663%. No hypothetical candidate or risk ladder. All records research-only; original Viprasol verification, Discord eligibility and automatic trading false.

## Latest genuine daily audit

Latest available genuine scheduled daily run remains #27 [run 47951893541](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47951893541), main/event=schedule/success, created 2026-12-08 00:14:20 UTC. Daily #28 was not yet present at this cutoff. Its actual JSON ZIP `btc-paper-audit-47951893541`, artifact 16119761513, 3,237 bytes, passed CRC and JSON parsing; SHA-256 `3d0745525b8a191250fb5bd0fe7b0f8afafb66bb37f4c6b1d4b26048ca21a8d0` matched GitHub metadata.

24-hour closed-bar coverage: 15m 20/96 (76 missing; 20.83%), 30m 20/48 (28 missing; 41.67%), 1h 19/24 (5 missing; 79.17%). Read records 20; duplicate observations 1. Ledger-specific missing: 71/26/5. Hypothetical candidates: 2 (15m LONG, 30m LONG); unresolved 2, resolved 0. Forward bars 1 and 2 respectively; both `DATA_GAP`, no exit, no realized R. 1h candidates 0, which is not performance evidence. Illustrative fee assumption 7 bps one-way per side, not measured execution. Performance-sufficiency and profitability flags false; originalViprasolVerified, discordEligible, automaticTrading and profitableStrategyVerified false. Audit window ends 00:14 UTC and does not include capture #373.

Daily audit #27 reports 192 configured cron opportunities and 20 observed scheduled runs (20 success, 0 failure), ratio 10.42%; this is a run-count comparison using the current cron over the window, not exact missed-slot verification. Candle coverage is independently inadequate.

## Source and safety

Reviewed main `.github/workflows/btc-forward-capture.yml`, `research/classic_macro_off.py`, and `research/classic_decision.py`. Capture workflow runs compileall and research unit tests before sampling; all steps succeeded on #373. Macro-Off remains EMA9/21, seven factors, minimum 5/7, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor remains separate and NQ1! provenance-gated; BTC-only Lab remains separate. Pine parity remains unverified (VWAP/session anchoring, HTF RSI merge, DMI/ADX initialization, ATR warmup/risk parity). No deterministic production defect established; no production changes justified. Public Pages and source settings untouched. No paid feeds, secrets, Discord alerts, wallet orders or automatic trading.

## PR / CI

PR #203 remains open, unmerged, branch `docs/dec8-0331-postmerge-audit`, head `4069d455de15276e1542a9714de63bac5deb0bfa`. Exact-head research-safety run #48011749745 completed successfully (pull_request event). This refresh is documentation-only.
