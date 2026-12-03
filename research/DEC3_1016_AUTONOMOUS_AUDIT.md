# Autonomous GitHub QA — 2026-12-03 10:16 Manila / 02:16:07 UTC

## Repository and CI
- Main: `15048cecf3e53a6b4e29f8daad31a2db5c80d22d`, GitHub branch metadata reports a valid signature. PR #148 is merged. Post-merge `Verify research safety` push run [#47010314514](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47010314514) completed successfully.
- Full Actions inventory: 737 runs; 302 schedule, 261 push, 172 pull_request, 2 workflow_dispatch. Fifteen failures: 8 push and 7 pull_request; zero scheduled failures.
- Target workflow classification: Capture BTC research candles = 256 successful schedule + 5 successful push. BTC paper research daily audit = 12 successful schedule + 9 successful push + 1 failed push. The failed daily run #44897739711 is push, not schedule.
- Historical references remain distinct: #44898036259 is the Nov 21 push smoke with two source observations; #44897289838 is the first genuine scheduled capture.

## Capture #261
- [Run #47004007193](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47004007193): main/event=schedule, created 2026-12-03 00:31:40Z, completed 00:32:01Z. All 16 job steps passed, including research compile/tests, public candle collection, Classic/Lab evaluation and four artifact uploads.
- Four archives independently downloaded; ZIP CRC and GitHub artifact SHA-256 all matched: raw artifact 15669484546, 152,341 B, `18fb80758bb5d3dbbfb51556226bf0ba2089f04feafcc3197e66e9069ac63a29`; historical-only 15669749214, 4,688 B, `f55bc53aa0385a0209b20cfc940145f8b1eab7d43d0fb1c1e7d8b56f5ec283bd`; Classic 15671690067, 950 B, `190519f768f1c6f01085c9e886c3598736acbec51a8a308890eb2da031630887`; Lab 15671635128, 722 B, `ecb08c62bde51ffdfaf8b18bc91e6b8e07349b7fa4b29888939068472af0f841`.
- Raw candles: 15m/30m/1h = 2,600/1,300/650; zero duplicate timestamps, internal gaps or invalid OHLCV. Independent aggregation reproduced all 1,300 complete 30m groups and 649 complete 1h groups with zero OHLCV/trade-count mismatches; two 1h boundary groups were partial.
- Capture #260→#261 creation interval 119.617m. Across 255 adjacent successful scheduled-capture intervals: min 38.867m, median 58.967m, P90 93.033m, P95 125.150m, max 150.033m; all 255 exceed 15m and 111 exceed 60m. #262 absent at cutoff; #261 was 104m after completion. The 15-minute objective remains unmet.

## Daily paper audit #22 — important correction to prior handoff
- [Run #47010463293](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47010463293) is a real main/event=schedule success, created 2026-12-03 01:18:32Z and completed 01:18:55Z. The configured daily cron is `28 23 * * *` UTC, so this execution arrived 110m32s after the Dec 2 23:28Z opportunity. At 00:15Z it was absent; by this audit it had arrived. Do not continue calling #22 missing/overdue.
- All 12 successful scheduled daily `btc-paper-audit-*` archives (#7–#13, #15, #17, #20–#22) were downloaded and inspected. Every ZIP CRC passed and every computed SHA-256 matched GitHub artifact metadata (12/12).
- #22 artifact 15675045120, 2,679 B, SHA-256 `094210c7339b24e20dc136c168c8e359dacff2815d2765d3b2187476af17201b`. JSON: 11 read records, 0 duplicate observations; missing internal closed bars 75/33/11 for 15m/30m/1h. Expected 96/48/24, observed 11/11/11, total unobserved 85/37/13; coverage 11.46%/22.92%/45.83%. Continuous coverage false for all timeframes.
- #22: zero hypothetical candidates, zero open/closed/resolved trades, empty trades array, all performanceSufficient=false. Cost hypothesis remains 7 bps one-way per side, illustrative rather than measured fills. originalViprasolVerified, discordEligible, automaticTrading and profitableStrategyVerified are all false.
- Rolling overlapping reports #7–#22 contain six DATA_GAP records, one OPEN after two forward bars and one legacy SL record lacking causal-entry metadata; they are not eight independent trades or a portfolio result. Reports overlap. No valid resolved causal outcome is established. The two-observation Nov 21 push smoke and zero trades do not demonstrate profitability.
- #22 schedule-health payload records 11 successful scheduled captures in its rolling 24h window, zero failures/incomplete, largest run-creation gap 145.62m, and explicitly says exact missed cron slots are unverified. This does not establish continuous candle coverage.

## Classic Macro-Off
- Independently inspected `classic_macro_off.py`, `factors.py`, `classic_decision.py`, `adr_gate.py`, `risk_ladder.py`, `evaluate_public_snapshot.py`, `forward_paper_ledger.py` and Classic unit tests.
- #261 independent output: 15m 1/7 bull–4/7 bear; 30m 2/7–4/7; 1h 0/7–6/7. No EMA9/21 crossover; no candidate or 1R/2R/3R ladder.
- ADR14 3,047.142857 USDC on 15m/30m and 3,115.142857 USDC on 1h; UTC-day range usage 10.993905% / 10.993905% / 63.656792%. Independently reproduced ATR14×1.5: 311.483202 / 451.007938 / 669.588245 USDC.
- Macro-Off EMA9/21, 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R remain unchanged. Macro-On eight-factor and BTC-only experimental Lab remain separate. Exact TradingView parity remains unverified (VWAP/session anchor, request.security merge, DMI/ADX and ATR initialization, ADR session boundaries, and missing authenticated contiguous TradingView exports).

## Safety and blockers
- Branch metadata reports `main.protected=false`; branch protection is not enabled.
- No deterministic production-code failure justified a source change. No strategy, cron, Pine setting, Pages asset or trading permission changed.
- No paid feed, secret, live Discord alert, wallet order, automatic trading or profitability claim was introduced.
