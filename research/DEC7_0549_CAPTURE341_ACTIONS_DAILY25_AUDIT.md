# December 7, 2026 — Capture #341 and refreshed Actions audit

Audited 05:49 Manila (2026-12-06 21:49 UTC). Main now includes documentation PR #186 merge commit `7478e25a5a9c62dbad8c995f7ed07b3ae4e07817`; PR #186 exact-head CI [#47699097059](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47699097059) passed before merge. Latest genuine scheduled capture #341 ran on prior main `bd22607f18f6cc496ff148007aa160eea668bc44`.

## Actions inventory and provenance

Fetched all 10 pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100&page=N`, deduplicated by run ID: **997 unique runs** at the audit cutoff; events: **394 schedule, 293 push, 308 pull_request, 2 workflow_dispatch**. Conclusions/statuses: **981 success, 15 failure, 1 in progress**. All 15 failures are push/pull_request (8 push, 7 PR); **0 scheduled failures**. Successful main/event=schedule counts: **335 Capture BTC research candles**, **15 BTC paper research daily audit**.

Nov 21 push smoke [#44898036259](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44898036259) is not scheduled evidence and contained only two observations. First genuine scheduled capture remains [#44897289838](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897289838). Failed [#44897739711](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/44897739711) is a push event, not scheduled.

## Latest scheduled capture #341

[Run #341 / 47702116244](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47702116244), event=schedule, branch=main, completed success, created **2026-12-06 21:09:34 UTC (2026-12-07 05:09:34 Manila)**, source SHA `bd22607f18f6cc496ff148007aa160eea668bc44`. All 16 substantive capture steps passed: compile/unit verification, closed public candle collection, seven-factor evaluation, Classic evidence, separate liquidity Lab, historical-only archive and four artifact uploads.

Downloaded all four actual ZIPs. ZIP CRC and JSON parsing passed; actual archive SHA-256 matched GitHub artifact metadata:
- Historical-only ID 16009850918, **4,796 B**, `aff212a6bf28b8c4b42f276532e5513238ce5b0321fb166bdeb0fc67d246c060`.
- Liquidity Lab ID 16009133603, **713 B**, `6fff993f883e10096e161a32081e5abc613299896a1f505fbab12ffab3ae8c0b`.
- Classic evidence ID 16008934556, **912 B**, `df64ea37febf7ec1d3c59ea04bae7cfa149c734edc6123dfbe2b440c45de98e8`.
- Raw candles ID 16008829900, **154,039 B**, `4d4ee5420a06b00395be48ade632a962b6f66ce76a24d6f6712de7bfc752779a`.

Raw 15m/30m/1h counts **2,600/1,300/650**; independent checks found zero duplicate timestamps, interval gaps, invalid OHLCV or negative volume. Classic and Lab embedded record hashes independently recomputed and matched. Historical archive is explicitly `historicalOnly=true`, `recoveredCandlesAreForwardObservations=false`, `profitabilityClaimAllowed=false`.

Classic Macro-Off evidence scores: 15m bull/bear **6/0**, 30m **5/1**, 1h **6/0**, threshold 5/7. ADR14 **3,940.0714 USDC**, UTC-day utilization **111.5716%**. All frames blocked by WEEKEND, ADR_EXHAUSTED and NO_NEW_EMA_CROSS; no hypothetical direction or risk ladder. The separate eight-factor research candidate output remains Macro-On and blocked for unverified NQ1! provenance; do not conflate it with Classic Macro-Off. Macro-On and BTC-only Lab remain separate.

## Capture cadence

Across **334 intervals** between 335 successful main/event=schedule captures: minimum **38.05m**, median **59.03m**, P90 **102.20m**, P95 **129.05m**, maximum **164.67m**. All **334/334** intervals exceeded 15 minutes; **152** exceeded 60 minutes. Latest #340→#341 run-creation gap **54.68m**. These are run-creation intervals, not exact missed-cron-slot counts. The 15-minute target remains unmet; GitHub Actions cron is best-effort.

## Daily paper audit #25

Latest completed genuine scheduled daily audit remains [#25 / run 47585731885](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47585731885), event=schedule, main, success. Downloaded its actual 2,959-byte ZIP again; CRC and JSON parsing passed; SHA-256 `b06d423f37c12f078789c9f16f8f3225581263388901c51c49289fad3e17dfe5` matched GitHub artifact metadata.

- Read records **25**; duplicate observations **2**.
- Ledger unique bars 15m/30m/1h **25/25/23**; ledger missingClosedBars **67/21/1**.
- Separate 24h coverage expected/observed/missing: 15m **96/25/71**, 30m **48/25/23**, 1h **24/22/2**. Internal gaps **67/21/0**; hourly leading/trailing gaps **1+1**. Ledger and coverage windows differ; do not conflate counts.
- Hypothetical candidates **0**, open **0**, closed **0**, resolved **0**; `trades=[]`.
- Illustrative fee assumption **7 bps one-way per side** on entry plus exit notional, not measured execution. Causal later-candle-open entry, pre-observation opens excluded, uninterrupted bars required for resolution, stop-first same-bar handling, adverse stop-gap pricing, TP1-to-breakeven on later bars.
- Performance sufficiency, original-source verification, Discord eligibility, automatic trading and profitability flags remain false. Sparse observations and zero trades are not profitability evidence.

Daily audit cron is `28 23 * * *` UTC = **07:28 Manila Dec 7**. At 05:49 Manila, daily #26 was not yet due. Recheck after its real scheduled opportunity and count only main/event=schedule.

## Classic parity and safeguards

Re-inspected the capture workflow, daily audit workflow, `classic_macro_off.py`, `classic_decision.py`, `factors.py`, `adr_gate.py`, `atr_reference_alignment.py` and `pine_parity_gate.py`. Preserve EMA9/21 closed-bar crossover, seven factors with 5/7 threshold, ADR14, ATR14×1.5 and 1R/2R/3R. Original Pine parity remains unverified without authenticated contiguous TradingView exports. VWAP/session anchoring, higher-timeframe RSI merge, DMI/ADX initialization and ATR warmup/seed remain blockers. No synthetic reference or settings changes.

No deterministic capture source/test failure was identified. No production code, schedule, Pages chart, strategy settings, credentials, paid feeds, live Discord alerts, wallet orders, automatic trading or permissions changed. No profitability claim is made.
