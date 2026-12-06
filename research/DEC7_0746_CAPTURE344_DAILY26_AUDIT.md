# December 7, 2026 — Capture #344 and overdue daily audit #26 check (07:46 Manila)

Main at audit start: `b11a2a14f5892f4551fdeb7ca248869f7c7de833`. Previous documentation PR #188 passed exact-head research-safety CI [#47715951968](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47715951968) and was merged as `b11a2a14f5892f4551fdeb7ca248869f7c7de833`.

## Repository Actions inventory
Fetched all 10 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`; 1,000 unique runs were returned (the endpoint's 1,000-item window, not a claim of complete lifetime history). Events in this window: **397 schedule, 310 pull_request, 293 push**. Conclusions: **986 success, 13 failure, 1 in progress**. All 13 failures are non-scheduled: 7 pull_request research-safety, 3 push research-safety, 1 push daily-paper-audit, 2 push historical-backtest. **No event=schedule failures** in the returned window. There were **338 successful main/event=schedule Capture BTC research candles** runs. Nov 21 [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) remains a two-observation **push** smoke, not scheduled evidence; first real scheduled capture remains [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838).

## Capture #344
[Run #344 / 47716151779](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47716151779), **event=schedule**, branch main, success, created 2026-12-06 23:25:43 UTC / **2026-12-07 07:25:43 Manila**, source SHA `3acabcf15aaf4fd62d731eb6cf10081df2804429`. Job steps 1–13 and final steps 25–27 all completed successfully, including research-code verification, closed public candle collection, seven-factor evaluation and all four artifact uploads.

Downloaded all four actual ZIP archives; CRC passed, JSON parsed, and actual SHA-256 matched GitHub artifact metadata:
- Raw candles ID 16015382620, **154,204 B**, `7ca49bd966c24e158b3ffa2c4e1e4be107e51b6fe76caf7a11168d4b211c0974`.
- Classic evidence ID 16015876027, **957 B**, `cea5143302d31f6f0e3088594d7abd8e2623760eaaf9fdaa4e2f0918848e93bf`.
- Liquidity Lab ID 16014634761, **724 B**, `18323daa96dadb5d9a383c25e8744d52e7a102dc74c3f43a88f868646e6ce166`.
- Historical-only ID 16015995501, **4,817 B**, `86716529d15b29bb03c078dadf5bf965f9f2e7f6b9696eb4f0ce420245efb193`.

Raw closed bars 15m/30m/1h = **2,600/1,300/650**; independently checked zero duplicate timestamps, interval gaps, invalid OHLCV or negative volume. Cross-timeframe reconstruction: 1,299 complete 30m groups and 649 complete 1h groups, one partial/non-overlap boundary each, zero OHLCV mismatches. Forward, Lab and historical JSON flags remain research-only; originalViprasolVerified, discordEligible and automaticTrading false; historical recovery is not forward evidence.

Classic Macro-Off scores (bull/bear): 15m **2/4**, 30m **2/5**, 1h **4/3**; 7-factor denominator, 5/7 threshold. ADR14 **3,940.0714 USDC**, utilization **111.5716%** (UTC Hyperliquid daily boundary, not certified Pine session parity). No EMA9/21 crossover. All frames blocked by outside EU/US session, weekend, ADR exhaustion and no new EMA cross. No hypothetical direction/risk ladder. Preserve EMA9/21, 5/7, ADR14, ATR14×1.5 and 1R/2R/3R. Macro-On eight-factor and experimental BTC-only Lab remain separate. Original Pine parity remains unverified.

## Capture cadence
338 successful main/event=schedule capture runs yielded **337 intervals**: minimum **38.05m**, median **59.00m**, P90 **101.58m**, P95 **128.32m**, maximum **164.67m**. **337/337** intervals exceeded 15 minutes; 152 exceeded 60 minutes. Latest #343→#344 gap **45m36s**. These are run-creation intervals, not exact missed cron slots. GitHub Actions cron remains best-effort and is not a reliable 15-minute collector.

## Daily paper audit #26 — overdue / absent at cutoff
The active workflow `.github/workflows/btc-paper-audit.yml` specifies `28 23 * * *` UTC (07:28 Manila). At **07:46 Manila / 23:46 UTC**, the 10-page Actions inventory still showed latest daily audit **#25**, [run 47585731885](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47585731885); no #26 run (schedule, push, or dispatch) was present. This is an **overdue/missing scheduled execution at this cutoff**, not a recorded failed run; recheck for GitHub schedule delay before treating as a persistent workflow failure.

Re-downloaded actual #25 artifact ID 15959838887, `btc-paper-audit-47585731885`, **2,959 B**; ZIP CRC passed, JSON parsed, SHA-256 `b06d423f37c12f078789c9f16f8f3225581263388901c51c49289fad3e17dfe5` matched metadata.
- Read records **25**, duplicate observations **2**.
- Ledger unique bars 15m/30m/1h **25/25/23**; ledger missing **67/21/1**.
- Separate 24h coverage: 15m **25/96** (71 missing; 67 internal), 30m **25/48** (23 missing; 21 internal), 1h **22/24** (2 missing, one leading and one trailing; zero internal). Ledger and coverage windows differ.
- Hypothetical candidates **0**, open **0**, closed/resolved **0**, trades empty.
- Illustrative fee assumption **7 bps one-way per side** on entry plus exit notional, not measured execution. Causal later-candle-open entry; pre-observation opens excluded; uninterrupted bars required for resolution; stop-first same-bar; adverse stop-gap pricing; TP1-to-breakeven on later bars.
- Performance sufficiency, original source verification, Discord eligibility, automatic trading, profitable-strategy verification and profitability claim flags all false. Sparse bars and zero trades are not profitability evidence.

## Source and safeguards
Inspected current Classic modules `classic_macro_off.py`, `classic_decision.py`, `factors.py`, `adr_gate.py`, `atr_reference_alignment.py`, `pine_parity_gate.py`, capture workflow and daily audit workflow. Capture #344's research verification steps passed; no deterministic source/test failure requiring a repair was identified. Pine parity still requires authenticated contiguous original TradingView exports and source-backed VWAP/session anchoring, ADR boundary, HTF RSI/security merge, DMI/ADX initialization and ATR warmup/seed checks. No strategy settings, production source, schedule, Pages chart, credentials or permissions changed. No paid feeds, secrets, live Discord alerts, wallet orders, auto-trading or profitability claims.

