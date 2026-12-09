# December 8, 2026 — 18:32 Manila GitHub QA

# December 8, 2026 — 18:32 Manila audit refresh

Main verified unchanged: `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. PR #203 branch only; no production source, workflow, Pages or strategy setting changes.

## Fresh Actions inventory

Fetched all 10 pages of `GET /actions/runs?per_page=100&page=N`. GitHub reports **1,106 total**; newest **1,000 unique** inspected, 106 outside the returned window. Event counts: **422 schedule, 353 pull_request, 225 push**. Outcomes: **993 success, 7 failure**. All seven failures are non-scheduled: **5 pull_request and 2 push; 0 schedule**.

There are **355 successful main/event=schedule** `Capture BTC research candles` runs through #374. Across 354 consecutive intervals: minimum **38.05m**, median **59.90m**, P90 **101.58m**, P95 **128.32m**, maximum **164.67m**; **354/354 exceed 15m**, and **175 exceed 60m**. Latest #373→#374 interval is **72m55s**. The 15-minute collection objective remains unmet; GitHub cron is best-effort.

Latest capture [#374](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48039853627) completed **2026-12-08 10:27:16 UTC / 18:27:16 Manila**, main/event=schedule/success, SHA `759bf4d563b9e8b079cff65b416ad4d3a75213e1`. All four actual ZIP archives downloaded and checked: ZIP CRC passed, JSON parsed, and independently calculated SHA-256 matched GitHub artifact digest.

- Raw candles, artifact 16157647070, 154,243 B, SHA-256 `6b17860b3f33227bbd921d7e3991ae6b6dea757af364942d8410064eb628ebf7`.
- Historical-only, artifact 16156259852, 4,777 B, SHA-256 `3c3dfd12e824bb6f37d66aa3e36abde9ab56fc1998587071a23bd9659d2dc27d`.
- Liquidity Lab, artifact 16157682010, 721 B, SHA-256 `376c6e1f1f32dea1d37607e7ededbe18369576633b84103bd4f7f2d04860e44f`.
- Compact evidence, artifact 16156683873, 903 B, SHA-256 `d62e8887235b77d6cc9bb04be58eb439855bdb80f095c43abfa838996a0ec648`.

Raw closed bars 15m/30m/1h **2,600/1,300/650**; timestamps ordered/unique, zero interval gaps, zero invalid OHLCV. Cross-timeframe reconstruction: 1,299 complete 30m groups + one partial boundary; 649 complete 1h groups + one partial boundary; zero mismatches. Historical archive remains explicitly non-prospective.

## Classic Macro-Off snapshot

Capture #374 Macro-Off: 15m bull/bear **2/3**, 30m **5/0**, 1h **4/1**; no new EMA9/21 crossover on any timeframe. ADR14 **3,948.2857 USDC**; 15m utilization **37.7632%**. No hypothetical direction or risk ladder. Keep EMA9/21, 7 factors, 5/7, ADR14, ATR14×1.5, 1R/2R/3R. Macro-On eight-factor and BTC-only Lab remain separate. Original Pine parity remains unverified.

## Scheduled daily paper audit

The inspected Actions window contains **17 successful main/event=schedule** daily audits (#11–#27); latest is [#27](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47951893541), completed successfully. The next configured daily schedule is 2026-12-09 07:28 Manila; #28 is not yet due at this 18:32 cutoff. Push-triggered daily runs are excluded. No scheduled daily failure appears in the returned window.

Downloaded the correct actual `btc-paper-audit-47951893541` archive, artifact **16119761513**, **3,237 B**. ZIP CRC passed, JSON parsed, SHA-256 `3d0745525b8a191250fb5bd0fe7b0f8afafb66bb37f4c6b1d4b26048ca21a8d0` matches GitHub metadata. JSON reports **20 read records**, **1 duplicate**. 24h coverage: 15m **20/96 (20.83%)**, 30m **20/48 (41.67%)**, 1h **19/24 (79.17%)**; missing **76/28/5**. Ledger missing bars **71/26/5**. Hypothetical candidates **2**, both LONG and unresolved `DATA_GAP`: 15m one forward bar, 30m two; **0 closed/resolved**. No verified exit or realized R. Illustrative fee assumption **7 bps one-way per side**, not measured execution. All performance sufficiency, original Viprasol, Discord, automatic trading and profitability flags remain false. Zero candidates or only two forward bars are not profitability evidence.

The November 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a **push** smoke with two observations, not scheduled evidence. [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838) remains the first genuine scheduled capture. Event provenance is strictly separated.

## Source, CI and safeguards

Re-read `.github/workflows/btc-forward-capture.yml`, `.github/workflows/btc-paper-audit.yml`, `research/classic_macro_off.py` and `research/classic_decision.py`. Capture cron remains `7,12,22,27,37,42,52,57 * * * *` UTC (best-effort); daily cron remains `28 23 * * *` UTC. Classic Macro-Off seven-factor implementation remains distinct from eight-factor Macro-On and experimental Lab. Latest existing PR #203 exact-head CI [#48037555036](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/48037555036) passed for prior head `6d80cf03ac35e4163bc9bd639b4c37a2aeac9b68`; new documentation commit requires its own CI. No deterministic production source/test failure established; no production changes made. No paid feeds, secrets, live Discord alerts, wallet orders or automatic trading. Public Pages chart and settings unchanged.
