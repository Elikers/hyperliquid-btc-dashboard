# Dec 4 06:01 Manila — Full Actions and artifact audit



## Fresh autonomous audit — 2026-12-04 06:01 Manila / 2026-12-03 22:01:36 UTC

- Current main verified from `GET /commits/main`: `d458ddf1de95236e078b848e6da6a1c5119f9ce2`. The four durable docs were read before live inspection. Main remains unchanged; this audit is documentation-only.
- Retrieved all eight pages of `GET /repos/Elikers/hyperliquid-btc-dashboard/actions/runs?per_page=100`: 783 total runs: 312 schedule, 268 push, 201 pull_request, 2 workflow_dispatch. Fifteen failures: 8 push, 7 pull_request, zero schedule failures. Target main/event=schedule successes: 265 Capture BTC research candles and 12 BTC paper research daily audits.
- Provenance controls: #44898036259 (2026-11-21) is a push smoke with two observations, not a scheduled daily audit; #44897289838 is the first genuine scheduled capture. Failed #44897739711 is a push failure, not scheduled failure.

### Latest capture #270

- [Run #47203349323](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47203349323): main / event=schedule / success, created 2026-12-03 21:08:00Z, completed 21:08:21Z, main SHA `d458ddf1de95236e078b848e6da6a1c5119f9ce2`. All 16 reported job steps succeeded; job log confirms 319 tests passed in 0.619s and 2,600/1,300/650 closed candles collected.
- Four capture artifacts freshly downloaded; ZIP CRC passed and SHA-256 matched GitHub artifact metadata: raw ID 15772198300, 152,706 bytes, `623ae3c98fc8633bee553301161d9a97ba6356415a38cce081eec86b68a57c2c`; historical-only ID 15772728028, 4,918 bytes, `ae335a7bf502464c2a344bb274501922dac299200bfc3acc34cf9d1d41a164f0`; Classic forward ID 15772612969, 916 bytes, `c6e8d55684cc3decba82ea18034e501f5b47b6fec1c4e17bdc2ed587d482ac14`; Lab ID 15772827855, 719 bytes, `0aa8f334c1fd2142a148f7a25947c13e666b19b2dac9fc6da3b86c96e3428a59`.
- Raw JSON independently checked: 15m/30m/1h = 2,600/1,300/650; zero duplicate timestamps, interval gaps or invalid OHLCV. 1,300 complete 30m and 650 complete 1h groups reconstruct from 15m with zero mismatches. Embedded Classic forward checksum independently matches.
- Latest capture #269→#270 interval 122.05 minutes. Across 264 intervals between 265 genuine scheduled captures: min 38.867m, median 59.183m, P90 111.833m, P95 132.383m, max 164.667m; 264/264 exceed 15m and 120 exceed 60m. These are run-creation intervals, not exact missed cron-slot evidence. At cutoff #270 was 53.6 minutes old; #271 had not appeared. The configured cron remains best-effort, not a guaranteed 15-minute service.

### Daily paper audit

- Latest genuine scheduled daily run remains #22 [run #47010463293](https://github.com/Elikers/hyperliquid-btc-dashboard/actions/runs/47010463293). #23 is not due until 2026-12-03 23:28Z / Dec 4 07:28 Manila.
- Daily artifact ID 15675045120, 2,679 bytes, freshly downloaded; ZIP CRC passed and SHA-256 matched metadata: `094210c7339b24e20dc136c168c8e359dacff2815d2765d3b2187476af17201b`. JSON parsed: 11 unique observations, zero duplicate observations; expected 96/48/24 bars, observed 11/11/11, internal missing 75/33/11, coverage 11.46%/22.92%/45.83%; zero candidates, open trades, closed trades or resolved outcomes; all performance sufficiency flags false.
- Fees remain an illustrative 7 bps one-way per side, not measured execution cost. Entry/exit assumptions remain causal and conservative (later observed entry, stop-first ambiguous OHLC bars, adverse stop-gap pricing, DATA_GAP when continuity breaks). Sparse sample, two-bar OPEN records and zero trades are not evidence of profitability or lack thereof.

### Classic parity and scope

- #270 Classic Macro-Off: EMA9/21 new crossover absent on all frames; bull/bear scores 15m 2/4, 30m 2/4, 1h 1/6; ADR14 3,047.142857 USDC and UTC-day utilization 288.9264%; all frames blocked by `ADR_EXHAUSTED` and `NO_NEW_EMA_CROSS`, so no hypothetical direction or 1R/2R/3R ladder.
- Source reviewed: `classic_macro_off.py`, `factors.py`, `adr_gate.py`, `risk_ladder.py`, `pine_parity_gate.py`, and `schedule_reliability.py`. Macro-Off remains source-supported via `macroFactorOnInput=false`, but Pine VWAP/session anchoring, lower-timeframe request.security merge, ATR initialization and full original reference export remain unverified. Macro-On eight-factor stays separate and NQ1! provenance-blocked; BTC-only Lab remains separate and experimental. No source settings changed.
- No deterministic production code/test failure found; no production repair justified. Research-only boundaries unchanged: no paid feed, secrets, live Discord alerts, wallet orders, automatic trading or profitability claim.

Full audit: `research/DEC4_0601_ACTIONS_AUDIT.md`.
