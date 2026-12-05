# Capture #313 full Actions and artifact audit — 2026-12-06 03:36 Manila

## Scope and current main

- Read `PROJECT_STATE.md`, `DECISIONS.md`, `HANDOFF.md`, and `research/VERIFICATION_STATUS.md` before inspection.
- Main before this audit was `311df8ba9e573ce4e9c018874d097e2dad1472f5`. PR #165 documented capture #312, passed exact-head CI [#47559595594](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47559595594), and was merged as `b67f133ed382fae15734b25096da617e0fed462e`. Post-merge main push CI [#47560643561](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47560643561) was queued at cutoff; do not call it passed.
- Actions inventory from all ten pages: 908 unique runs (362 schedule, 272 push, 272 pull_request, 2 workflow_dispatch); 15 failures (8 push, 7 pull_request), zero scheduled failures.
- Successful main/event=schedule workflow counts: capture 307; daily paper audit 14; historical-only archive audit 14; single liquidity entry-swap historical Lab 14; prospective liquidity Lab ledger 13.
- Provenance anchors: #44898036259 is a push smoke daily audit with only two observations; #44897289838 is first scheduled capture; #44897739711 is a failed push, not scheduled.

## Capture #313

[GitHub Actions run #47560019779](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47560019779) is main/event=schedule/success, created 2026-12-05 19:30:51Z on SHA `311df8ba9e573ce4e9c018874d097e2dad1472f5`. All 16 steps succeeded, including 319-test pre-sampling gate and four uploads.

All four artifacts were downloaded. ZIP CRC, JSON parsing and SHA-256 versus GitHub metadata passed:

| Artifact | ID | Bytes | SHA-256 |
|---|---:|---:|---|
| Raw candles | 15950050877 | 153,896 | `437f6d580d91b41a407aa7bd8a6482bd6bd2882c4789816723a5067670e0480f` |
| Classic evidence | 15949981290 | 923 | `24c3724765d1075ff07708aceb915de3f82b8b81b19ab59d2ece83360b3926eb` |
| Historical-only | 15949946292 | 4,917 | `529aa43bb3ae55a06bf7bcfd41538322f4d5efbdbcf2e11b68ba491632f8ae7e` |
| Liquidity Lab | 15949622203 | 723 | `0fa403c6e60846c0030a44baaf4c7d36a3155e8e0c75b1f4387f3d06e213d6fb` |

Raw candle audit:

| Timeframe | Bars | Duplicate timestamps | Internal gaps | Invalid OHLCV |
|---|---:|---:|---:|---:|
| 15m | 2,600 | 0 | 0 | 0 |
| 30m | 1,300 | 0 | 0 | 0 |
| 1h | 650 | 0 | 0 | 0 |

All JSON parsed. Cross-timeframe reconstruction: 1,300 complete 30m groups; 649 complete hourly groups; one partial/non-overlap hourly group; zero mismatches. Latest 15m/30m closed end 19:29:59.999Z; latest 1h end 18:59:59.999Z.

## Capture cadence

Across 306 intervals between 307 successful main/event=schedule captures: minimum 38.867m, median 59.750m, P90 104.017m, P95 129.050m, maximum 164.667m. All 306 exceeded 15m; 147 exceeded 60m. Latest #312→#313 was 62.667m. These are run-creation intervals, not exact missed cron-slot proof. Cron remains eight best-effort opportunities/hour: `7,12,22,27,37,42,52,57 * * * *` UTC. Actual 15-minute collection remains unmet.

## Daily paper audit #24

[Run #47453259950](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47453259950) remains the latest genuine scheduled daily execution. Daily #25 is due 2026-12-05 23:28Z / Dec 6 07:28 Manila, after this audit cutoff.

Freshly downloaded artifact `btc-paper-audit-47453259950`, ID 15903032136, 2,866 bytes: ZIP CRC and JSON passed; SHA-256 `74c7d26c94b241be84ada6b839e63c4ea2f51ee31be6011d57ae6b62fe14d7b6` matched GitHub metadata.

- 21 read records; zero duplicate observations.
- Ledger missing bars 15m/30m/1h: 72/26/3.
- Full-window expected 96/48/24; unique observed 21/21/20; coverage missing 75/27/4; coverage 21.875%/43.75%/83.333%.
- Zero candidates, open, closed, unresolved or resolved trades.
- 7 bps one-way per side is an illustrative cost hypothesis, not measured execution cost.
- 21 successful scheduled runs were observed against 192 configured opportunities in the 24h audit window; exact missed slots are not verified.
- Profitability/performance/source verification, Discord and automatic trading flags remain false.

Fourteen successful main/event=schedule daily audits exist in the complete inventory. Push and manual runs are excluded. Sparse observations and zero trades are not evidence of profitability; overlapping rolling windows are not independent samples.

## Classic Macro-Off and separation

Capture #313 Classic: bull/bear scores 15m 2/3, 30m 1/5, 1h 3/3; denominator 7, threshold 5/7. No EMA9/21 new crossover. ADR14 3,988 USDC; UTC-day ADR utilization 128.8616%. All timeframes blocked by WEEKEND, ADR_EXHAUSTED and NO_NEW_EMA_CROSS. No hypothetical entry or ATR risk ladder.

Reviewed current research modules: `classic_macro_off.py`, `factors.py`, `classic_decision.py`, `adr_gate.py`, `risk_ladder.py`, `forward_observation.py`, `forward_paper_ledger.py`, `collect_forward_artifacts.py`, `capture_public_btc.py`, `pine_parity_gate.py`. Classic remains source-supported Macro-Off: EMA9/21 closed-bar crossover, seven factors, 5/7, ADR14, ATR14×1.5, 1R/2R/3R. Exact Pine parity remains unverified.

Macro-On eight-factor is separate and blocked by unverified NQ1!/TradingView provenance. BTC-only Liquidity Lab remains separate and experimental. Parity blockers include TradingView VWAP anchoring/session behavior, New York daily/session alignment, request.security confirmation RSI merge/lookahead, DMI/ADX and ATR initialization/warmup, and authenticated contiguous TradingView reference bars including zero-signal bars.

No production source, cron, Pages, strategy settings or permissions changed. No paid feeds, secrets, live Discord alerts, wallet orders, automatic trading or profitability claims.
