# December 7, 2026 — Capture #339 and full Actions audit

## Provenance
- All 10 Actions API pages fetched; 990 unique run IDs.
- Events: 392 schedule, 290 push, 306 pull_request, 2 workflow_dispatch.
- 975 success, 15 failures; all failures are push/pull_request; no scheduled failures in this inventory.
- 333 successful main/event=schedule capture runs; 15 successful main/event=schedule daily paper audits.
- Nov 21 #44898036259 is push smoke (two observations), not schedule. First genuine scheduled capture: #44897289838.

## Capture #339
- [Run #47690904483](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47690904483), run #339, event=schedule, main, created 2026-12-06 19:21:06 UTC / 2026-12-07 03:21:06 Manila.
- Source SHA: c8b63b30e3d96b8a3af6bcbec39f4896f545a30f; job success.
- Four downloaded ZIPs all passed ZIP CRC and JSON parsing; actual SHA-256 matched GitHub artifact metadata:
  - raw ID 16004448871, 154088 B, c9c828d26deeb4218915e67e9b65ef1dd348b4eaa1f33056ec5a713452ac863d
  - Classic ID 16005580282, 930 B, 9d330bea1c462866787cf0ac3b1904f366ac877001213adffa524678c813d85c
  - Lab ID 16004778361, 721 B, a8dc5e2b215645c27b6241e5076ed6dc9316314f7492ae5726304d1d9708ee7a
  - historical-only ID 16005565807, 4828 B, 59a55ce2d193578e37a564f9e01b416fdb99f5db0c2b6dd7730e335998dc3836
- Candle counts 15m/30m/1h 2600/1300/650; zero duplicates, gaps or invalid OHLCV. Cross-timeframe reconstruction: 1299 complete 30m, 649 complete 1h, one partial/non-overlap boundary each, zero OHLCV mismatches.
- Classic Macro-Off bull/bear scores: 15m 2/4, 30m 3/3, 1h 5/1; 5/7 threshold. ADR14 3940.0714 USDC; utilization 111.5716%. All blocked WEEKEND, ADR_EXHAUSTED, NO_NEW_EMA_CROSS. No risk ladder.
- Classic/Lab embedded checksums matched. Historical flags explicitly historicalOnly=true, recoveredCandlesAreForwardObservations=false, profitabilityClaimAllowed=false.

## Capture cadence
332 intervals: min 38.05m, median 59.11m, P90 102.20m, P95 129.05m, max 164.67m. 332/332 >15m; 152 >60m. #338→#339 62.27m. Run-creation gaps are not exact missed cron slots. 15-minute goal unmet.

## Daily #25
- [Run #47585731885](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47585731885), genuine scheduled main success.
- Downloaded 2959-byte archive, CRC/JSON passed; SHA-256 b06d423f37c12f078789c9f16f8f3225581263388901c51c49289fad3e17dfe5 matched metadata.
- Read records 25; duplicate observations 2; ledger unique 15m/30m/1h 25/25/23; ledger missing 67/21/1.
- 24h coverage expected/observed/missing: 15m 96/25/71, 30m 48/25/23, 1h 24/22/2; internal gaps 67/21/0; hourly leading/trailing 1+1.
- Hypothetical candidates/open/closed/resolved 0; trades=[].
- Fees hypothesis 7 bps one-way per side, illustrative only. Causal later observed candle-open entry; pre-observation opens excluded; stop-first same-candle; adverse gap pricing; TP1-to-breakeven later.
- Performance sufficiency, original parity, Discord, auto-trading and profitability flags false.
- Daily cron 28 23 UTC = 07:28 Manila Dec 7. At 03:41 Manila it was not yet due; no missing run inferred.

## Parity and safety
Source inspected: classic_macro_off.py, classic_decision.py, factors.py, adr_gate.py, atr_reference_alignment.py, pine_parity_gate.py and Classic tests. Preserve EMA9/21, 5/7 of seven, ADR14, ATR14×1.5, 1R/2R/3R. Pine parity unverified pending authenticated TradingView exports; VWAP/session, HTF RSI merge, DMI/ADX initialization and ATR seed/warmup unresolved. Macro-On eight-factor and experimental BTC-only Lab stay separate.

No source/settings/schedule/Pages/permissions changed. No paid feeds, secrets, live alerts, wallet orders or automatic trading. No profitability claim.
